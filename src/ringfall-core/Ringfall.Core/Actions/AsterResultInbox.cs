using System.Security.Cryptography;
using System.Text.Json;

namespace Ringfall.Core.Actions;

// An instance is a single host-owned actor stream. It consumes completed Core
// publications. It cannot execute a request or read a world snapshot.
public sealed class AsterResultInbox
{
    public sealed record Observable(string Summary);
    public sealed record IssuerResult(string PacketId, string SourcePacketId,
        string ExecutionStatus, Observable IssuerObservable)
    {
        public string PacketType => "ExecutionResult";
        public string SchemaVersion => "0.1";
    }

    private readonly string _actorId;
    private readonly Dictionary<string, string> _delivered = new(StringComparer.Ordinal);
    private int _lastTick = -1;

    public AsterResultInbox(string actorId)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(actorId);
        _actorId = actorId;
    }

    // The host chooses each delivery tick. A duplicate returns no second result.
    public IssuerResult? Advance(int tick, string publication)
    {
        var parts = publication.Split('=');
        if (tick < 0 || parts.Length != 2 || !Guid.TryParseExact(parts[0], "N", out var id)
            || id.ToString("N") != parts[0] || parts[1].Length != 64 || !parts[1].All(char.IsAsciiHexDigitLower))
            throw new InvalidDataException("invalid_tick_or_invocation");
        var invocation = parts[0];
        var expectedManifest = parts[1];
        var root = Path.GetFullPath(Path.Combine(Path.GetTempPath(), "opencode"));
        var receipt = Read(root, Path.Combine(root, "ringfall-gate-v1-" + invocation, "publication.json"));
        if (Text(receipt, "invocation_id") != invocation || Digest(receipt, "manifest_sha256") != expectedManifest)
            throw new InvalidDataException("receipt_mismatch");
        var destination = Text(receipt, "destination");
        if (!Path.IsPathFullyQualified(destination))
            throw new InvalidDataException("invalid_destination");
        var manifest = Read(root, Path.Combine(destination, "manifest.json"), expectedManifest);
        if (Text(manifest, "record_type") != "AsterF1GatedBundle" || Text(manifest, "version") != "1.0")
            throw new InvalidDataException("unsupported_publication");
        var hashes = manifest.GetProperty("artifact_sha256");
        var traceHash = Digest(hashes, "action-trace.json");
        var resultHash = Digest(hashes, "execution-result.json");
        var trace = Read(root, Path.Combine(destination, "action-trace.json"), traceHash);
        var result = Read(root, Path.Combine(destination, "execution-result.json"), resultHash);
        var packet = Text(manifest, "packet_id");
        if (Text(trace, "issuer_id") != _actorId || Text(trace, "issuer_layer") != "L1")
            throw new InvalidDataException("recipient_mismatch");
        var status = Text(result, "execution_status");
        if (Text(trace, "trace_type") != "ActionTrace" || Text(trace, "schema_version") != "0.1"
            || Text(result, "packet_type") != "ExecutionResult" || Text(result, "schema_version") != "0.1"
            || Text(trace, "source_packet_id") != packet || Text(result, "source_packet_id") != packet
            || Text(trace, "action_trace_id") != "action-trace:" + packet
            || Text(result, "packet_id") != "execution-result:" + packet || Text(trace, "execution_status") != status
            || status is not ("success" or "partial_success" or "failed" or "deferred" or "rejected"))
            throw new InvalidDataException("inconsistent_execution");

        var summary = Text(result.GetProperty("issuer_observable"), "summary");
        var visible = new IssuerResult(Text(result, "packet_id"), packet, status,
            new Observable(summary));
        // The preflight binds candidate and input state; the two artifact hashes bind the outcome.
        var fingerprint = Digest(manifest, "preflight_sha256") + traceHash + resultHash;
        lock (_delivered)
        {
            if (_delivered.TryGetValue(packet, out var previous))
            {
                if (previous != fingerprint) throw new InvalidDataException("conflicting_execution");
                return null;
            }
            if (tick <= _lastTick) throw new InvalidDataException("stale_delivery_tick");
            _delivered.Add(packet, fingerprint);
            _lastTick = tick;
            return visible;
        }
    }

    private static string Text(JsonElement item, string field)
        => item.GetProperty(field).GetString() is { Length: > 0 } value
            ? value : throw new InvalidDataException("missing_field");

    private static string Digest(JsonElement item, string field)
    {
        var value = Text(item, field);
        if (value.Length != 64 || !value.All(char.IsAsciiHexDigitLower))
            throw new InvalidDataException("invalid_digest");
        return value;
    }

    private static JsonElement Read(string root, string path, string? digest = null)
    {
        var full = Path.GetFullPath(path);
        var relative = Path.GetRelativePath(root, full);
        if (Path.IsPathRooted(relative) || relative == ".." ||
            relative.StartsWith(".." + Path.DirectorySeparatorChar, StringComparison.Ordinal))
            throw new InvalidDataException("outside_gate_root");
        var current = root;
        foreach (var part in new[] { "." }.Concat(relative.Split(Path.DirectorySeparatorChar)))
        {
            current = Path.Combine(current, part);
            if ((File.GetAttributes(current) & FileAttributes.ReparsePoint) != 0)
                throw new InvalidDataException("linked_input");
        }
        using var file = File.OpenRead(full);
        if (file.Length is <= 0 or > 1048576) throw new InvalidDataException("invalid_input_size");
        var bytes = new byte[(int)file.Length];
        file.ReadExactly(bytes);
        if (file.ReadByte() != -1) throw new InvalidDataException("unstable_input");
        if (digest is not null && Convert.ToHexStringLower(SHA256.HashData(bytes)) != digest)
            throw new InvalidDataException("digest_mismatch");
        using var doc = JsonDocument.Parse(bytes, new JsonDocumentOptions { MaxDepth = 32, AllowDuplicateProperties = false });
        return doc.RootElement.Clone();
    }
}
