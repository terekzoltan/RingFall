using System.Text.Json;
using System.Text.Json.Nodes;
using Ringfall.Core.Scenarios;
using Ringfall.Core.State;

namespace Ringfall.Core.Actions;

// Trusted, single-threaded DEV host adapter for the three-turn Aster trial.
public sealed class AsterLocalSession(string initialStateJson)
{
    public sealed record Submission(string PacketId, string IssuerId, int ProcessingTick, string CoreDecision);
    public sealed record Delivery(string IssuerId, int ProcessingTick, AsterResultInbox.IssuerResult Result);

    private static readonly JsonSerializerOptions PacketOptions = new() { PropertyNamingPolicy = JsonNamingPolicy.SnakeCaseLower };
    private readonly WorldState _state = InitialStateLoader.LoadFromJson(initialStateJson);
    private readonly Dictionary<string, Delivery> _pending = new(StringComparer.Ordinal);
    private readonly HashSet<string> _submitted = new(StringComparer.Ordinal);
    private int _nextTick;

    public Submission Submit(JsonElement packet)
    {
        var issuerId = _nextTick switch
        {
            0 or 2 => "A1",
            1 => "A2",
            _ => throw new InvalidOperationException("dev_trial_complete")
        };
        var actor = _state.Actors.Single(actor => actor.ActorId == issuerId);
        var bound = JsonObject.Create(packet) ?? throw new InvalidDataException("dev_request_required");
        bound["issuer_id"] = actor.ActorId;
        bound["issuer_layer"] = actor.Layer;
        bound["issued_at_tick"] = _nextTick;
        var candidate = bound.Deserialize<AsterL1ToolActionCandidate>(PacketOptions)
            ?? throw new InvalidDataException("dev_request_required");
        if (candidate is not { PacketType: "ToolActionRequest", SchemaVersion: "0.1", ToolId: "local_grid_panel",
                Action: "dry_run_reroute", Mode: "dry_run" } || string.IsNullOrWhiteSpace(candidate.PacketId))
            throw new InvalidDataException("unsupported_dev_request");
        if (_submitted.Contains(candidate.PacketId))
            throw new InvalidDataException("duplicate_dev_request");

        var outcome = AsterL1ActionExecutor.Execute(_state, candidate);
        if (!ReferenceEquals(_state, outcome.FinalState) || outcome.StateDiff is not null
            || outcome.ActionTrace is not { } trace || outcome.ExecutionResult is not { } result)
            throw new InvalidOperationException("unexpected_dev_execution");

        var tick = _nextTick;
        _pending.Add(result.SourcePacketId, new Delivery(trace.IssuerId, tick,
            new AsterResultInbox.IssuerResult(result.PacketId, result.SourcePacketId, result.ExecutionStatus,
                new AsterResultInbox.Observable(result.IssuerObservable.Summary))));
        _submitted.Add(candidate.PacketId);
        _nextTick++;
        return new Submission(result.SourcePacketId, trace.IssuerId, tick, outcome.Decision.Status.ToString().ToLowerInvariant());
    }

    public Delivery? Read(string recipientId, string packetId)
    {
        if (!_pending.TryGetValue(packetId, out var delivery) || delivery.IssuerId != recipientId)
            return null;
        _pending.Remove(packetId);
        return delivery;
    }
}
