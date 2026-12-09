using System.Text.Json;
using Ringfall.Core.Actions;

internal static class Program
{
    private static readonly JsonSerializerOptions Output = new() { PropertyNamingPolicy = JsonNamingPolicy.SnakeCaseLower };

    public static int Main(string[] args)
    {
        if (args is ["--dev-session", var statePath])
            return RunDevSession(statePath);
        if (args.Length is < 3 or > 34 || args[0] != "--actor" || string.IsNullOrWhiteSpace(args[1]))
        {
            Console.Error.WriteLine("usage: Ringfall.Inbox --actor ACTOR ID=MANIFEST_SHA256 [ID=MANIFEST_SHA256 ...]");
            return 2;
        }
        try
        {
            var inbox = new AsterResultInbox(args[1]);
            var ticks = args[2..].Select((invocation, tick) => new { tick, result = inbox.Advance(tick, invocation) }).ToArray();
            Console.WriteLine(JsonSerializer.Serialize(ticks, Output));
            return 0;
        }
        catch (Exception error) when (error is InvalidDataException or IOException or UnauthorizedAccessException or JsonException
                                      or InvalidOperationException or KeyNotFoundException or ArgumentException)
        {
            Console.Error.WriteLine("inbox_input_rejected");
            return 2;
        }
    }

    private static int RunDevSession(string statePath)
    {
        try
        {
            using var input = JsonDocument.Parse(Console.In.ReadToEnd(), new JsonDocumentOptions { AllowDuplicateProperties = false });
            if (input.RootElement.ValueKind != JsonValueKind.Array || input.RootElement.GetArrayLength() is < 1 or > 3)
                throw new InvalidDataException("invalid_dev_batch");
            var session = new AsterLocalSession(File.ReadAllText(statePath));
            var submissions = input.RootElement.EnumerateArray().Select(session.Submit).ToArray();
            var reads = submissions.Reverse().Select(submission =>
            {
                var wrongRecipient = submission.IssuerId == "A1" ? "A2" : "A1";
                return new
                {
                    source_packet_id = submission.PacketId,
                    wrong_recipient = wrongRecipient,
                    wrong_issuer = session.Read(wrongRecipient, submission.PacketId),
                    delivery = session.Read(submission.IssuerId, submission.PacketId),
                    replay = session.Read(submission.IssuerId, submission.PacketId)
                };
            }).ToArray();
            Console.WriteLine(JsonSerializer.Serialize(new { submissions, reads }, Output));
            return 0;
        }
        catch (Exception error) when (error is InvalidDataException or IOException or UnauthorizedAccessException or JsonException
                                      or InvalidOperationException or ArgumentException or Ringfall.Core.Scenarios.InitialStateValidationException)
        {
            Console.Error.WriteLine("dev_session_input_rejected");
            return 2;
        }
    }
}
