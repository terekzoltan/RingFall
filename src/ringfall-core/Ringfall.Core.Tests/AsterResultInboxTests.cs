using System.Diagnostics;
using System.Text;
using System.Text.Json;
using Ringfall.Core.Actions;
using Ringfall.Core.Formal;

namespace Ringfall.Core.Tests;

[TestClass]
public sealed class AsterResultInboxTests
{
    private static readonly string Root = FindRoot();
    private readonly List<string> _created = [];

    private static string FindRoot()
    {
        for (var dir = new DirectoryInfo(AppContext.BaseDirectory); dir is not null; dir = dir.Parent)
            if (Directory.Exists(Path.Combine(dir.FullName, "src", "ringfall-contracts"))) return dir.FullName;
        throw new DirectoryNotFoundException();
    }

    private const string Work = """
        {"packet_id":"draft_A1_work_order_heat_alarm_inspection","packet_type":"WorkOrderRequest","schema_version":"0.1",
         "issuer_id":"A1","issuer_layer":"L1","issued_at_tick":0,"source_context_id":"ctx_A1_aster_heat_t000",
         "evidence_refs":["obs-a1-t000-aster-r2-heat-alarm","event:event-t000-aster-r2-heat-alarm"],
         "target_crew_id":"crew_aster_repair_02","target_location":"Aster/Grid-Spine-03","task_type":"inspect_and_patch","priority":"high"}
        """;
    private const string Tool = """
        {"packet_id":"draft_A1_tool_heat_alarm_check","packet_type":"ToolActionRequest","schema_version":"0.1",
         "issuer_id":"A1","issuer_layer":"L1","issued_at_tick":0,"source_context_id":"ctx_A1_aster_heat_t000",
         "evidence_refs":["obs-a1-t000-aster-r2-heat-alarm","event:event-t000-aster-r2-heat-alarm"],
         "tool_id":"local_grid_panel","action":"query_heat_alarm","mode":"dry_run"}
        """;

    // Use Core's actual receipt writer on a controlled execution. No external solver is claimed by this test.
    private (string Id, string Output) Publish(string packet)
    {
        var preflight = AsterF1GatedExecution.Prepare(
            File.ReadAllBytes(Path.Combine(AppContext.BaseDirectory, "Fixtures", "aster-minimal-world-state.json")),
            Encoding.UTF8.GetBytes(packet),
            File.ReadAllBytes(Path.Combine(Root, "src/ringfall-brain/examples/aster-a1-pulse.example.json")),
            File.ReadAllBytes(Path.Combine(Root, "src/ringfall-brain/examples/aster-a1-context.example.json")));
        var execution = preflight.Input.Candidate switch
        {
            AsterL1ToolActionCandidate tool => AsterL1ActionExecutor.Execute(preflight.Input.State, tool),
            AsterL1WorkOrderCandidate work => AsterL1ActionExecutor.Execute(preflight.Input.State, work),
            _ => throw new AssertFailedException()
        };
        var id = Guid.NewGuid().ToString("N");
        var root = Path.Combine(Path.GetTempPath(), "opencode");
        var run = Directory.CreateDirectory(Path.Combine(root, "ringfall-gate-v1-" + id));
        _created.Add(run.FullName);
        var output = Path.Combine(root, "ringfall-inbox-test-" + id);
        AsterF1GatedExecution.PublishBundle(preflight, "{}"u8.ToArray(), execution, output);
        _created.Add(output);
        AsterF1GatedExecution.EmitPublished(output, Path.Combine(run.FullName, "publication.json"), id, "test", _ => {});
        using var published = JsonDocument.Parse(File.ReadAllBytes(Path.Combine(run.FullName, "publication.json")));
        return (id + "=" + published.RootElement.GetProperty("manifest_sha256").GetString(), output);
    }

    [TestCleanup]
    public void Cleanup()
    {
        foreach (var path in _created) Directory.Delete(path, true);
    }

    [TestMethod]
    public void Two_ticks_deliver_distinct_results_once_and_keep_the_world_private()
    {
        var (work, output) = Publish(Work);
        var (tool, _) = Publish(Tool);
        var inbox = new AsterResultInbox("A1");
        Assert.Contains("true_effect_refs", File.ReadAllText(Path.Combine(output, "execution-result.json")));
        Assert.ThrowsExactly<InvalidDataException>(() => new AsterResultInbox("A2").Advance(0, work));
        var first = inbox.Advance(0, work);
        Assert.IsNotNull(first);
        Assert.AreEqual("success", first.ExecutionStatus);
        Assert.IsNull(inbox.Advance(0, work));
        Assert.IsNull(inbox.Advance(1, work));
        var second = inbox.Advance(1, tool);
        Assert.IsNotNull(second);
        Assert.AreNotEqual(first.SourcePacketId, second.SourcePacketId);
        Assert.AreEqual("deferred", second.ExecutionStatus);
        Assert.IsNull(inbox.Advance(2, work));

        var proc = new ProcessStartInfo("python") { WorkingDirectory = Root, RedirectStandardOutput = true, UseShellExecute = false };
        proc.Environment["PYTHONPATH"] = Path.Combine(Root, "src/ringfall-brain");
        foreach (var arg in new[] { "-B", "-m", "ringfall_brain.cli", "inbox", "--actor", "A1", work, tool, work })
            proc.ArgumentList.Add(arg);
        using var child = Process.Start(proc)!;
        var json = child.StandardOutput.ReadToEnd();
        child.WaitForExit();
        Assert.AreEqual(0, child.ExitCode);
        using var doc = JsonDocument.Parse(json);
        Assert.IsTrue(doc.RootElement.GetProperty("schema_valid").GetBoolean());
        var ticks = doc.RootElement.GetProperty("ticks");
        Assert.AreEqual("success", ticks[0].GetProperty("result").GetProperty("execution_status").GetString());
        Assert.AreEqual("deferred", ticks[1].GetProperty("result").GetProperty("execution_status").GetString());
        Assert.AreEqual(JsonValueKind.Null, ticks[2].GetProperty("result").ValueKind);
        Assert.IsFalse(json.Contains("true_effect_refs") || json.Contains("state-diff") || json.Contains("thermalDebt"));
    }

    [TestMethod]
    public void Conflicting_reuse_and_tampered_result_are_rejected_without_consuming_the_event()
    {
        var (original, output) = Publish(Work);
        var (changed, _) = Publish(Work.Replace("\"priority\":\"high\"", "\"priority\":\"medium\""));
        var resultPath = Path.Combine(output, "execution-result.json");
        var inbox = new AsterResultInbox("A1");
        Assert.ThrowsExactly<InvalidDataException>(() => inbox.Advance(0, original[..33] + new string('0', 64)));
        var saved = File.ReadAllBytes(resultPath);
        File.AppendAllText(resultPath, " ");
        Assert.ThrowsExactly<InvalidDataException>(() => inbox.Advance(0, original));
        File.WriteAllBytes(resultPath, saved);
        Assert.IsNotNull(inbox.Advance(0, original));
        Assert.ThrowsExactly<InvalidDataException>(() => inbox.Advance(1, changed));
        Assert.IsNull(inbox.Advance(1, original));
        Assert.ThrowsExactly<InvalidDataException>(() => inbox.Advance(2, "../elsewhere"));
    }

    [TestMethod]
    public void Dev_session_binds_actual_issuers_and_processing_ticks_and_delivers_only_once()
    {
        var stateJson = File.ReadAllText(Path.Combine(AppContext.BaseDirectory, "Fixtures", "aster-minimal-world-state.json"));
        var session = new AsterLocalSession(stateJson);
        var attempts = new[] { ("first", "A2", "L2"), ("second", "A1", "L1"), ("third", "A2", "system") };
        var expected = new[] { ("A1", "allowed", "success"), ("A2", "denied", "rejected"), ("A1", "allowed", "success") };

        for (var turn = 0; turn < attempts.Length; turn++)
        {
            var (packet, claimedIssuer, claimedLayer) = attempts[turn];
            using var request = JsonDocument.Parse($$"""
                {"packet_id":"{{packet}}","packet_type":"ToolActionRequest","schema_version":"0.1",
                 "issuer_id":"{{claimedIssuer}}","issuer_layer":"{{claimedLayer}}","issued_at_tick":99,
                 "source_context_id":"dev-check","tool_id":"local_grid_panel","action":"dry_run_reroute","mode":"dry_run",
                 "arguments":{"from_branch":"Aster-G3","to_branch":"Aster-G4","load_fraction":0.1}
                }
                """);
            Assert.AreEqual(new AsterLocalSession.Submission(packet, expected[turn].Item1, turn, expected[turn].Item2),
                session.Submit(request.RootElement));
            if (turn == 0)
                Assert.ThrowsExactly<InvalidDataException>(() => session.Submit(request.RootElement));
        }

        // Results carry the earlier processing ticks even when read in reverse order.
        for (var turn = attempts.Length - 1; turn >= 0; turn--)
        {
            var packet = attempts[turn].Item1;
            var (issuer, _, status) = expected[turn];
            Assert.IsNull(session.Read(issuer == "A1" ? "A2" : "A1", packet));
            var delivery = session.Read(issuer, packet);
            Assert.IsNotNull(delivery);
            Assert.AreEqual(turn, delivery.ProcessingTick);
            Assert.AreEqual(issuer, delivery.IssuerId);
            Assert.AreEqual(packet, delivery.Result.SourcePacketId);
            Assert.AreEqual("execution-result:" + packet, delivery.Result.PacketId);
            Assert.AreEqual(status, delivery.Result.ExecutionStatus);
            Assert.IsNull(session.Read(issuer, packet));
        }
    }
}
