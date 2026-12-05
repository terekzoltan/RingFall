using System.Text.Json;
using Ringfall.Core.Actions;

internal static class Program
{
    public static int Main(string[] args)
    {
        if (args.Length is < 3 or > 34 || args[0] != "--actor" || string.IsNullOrWhiteSpace(args[1]))
        {
            Console.Error.WriteLine("usage: Ringfall.Inbox --actor ACTOR ID=MANIFEST_SHA256 [ID=MANIFEST_SHA256 ...]");
            return 2;
        }
        try
        {
            var inbox = new AsterResultInbox(args[1]);
            var ticks = args[2..].Select((invocation, tick) => new { tick, result = inbox.Advance(tick, invocation) }).ToArray();
            Console.WriteLine(JsonSerializer.Serialize(ticks, new JsonSerializerOptions { PropertyNamingPolicy = JsonNamingPolicy.SnakeCaseLower }));
            return 0;
        }
        catch (Exception error) when (error is InvalidDataException or IOException or UnauthorizedAccessException or JsonException
                                      or InvalidOperationException or KeyNotFoundException or ArgumentException)
        {
            Console.Error.WriteLine("inbox_input_rejected");
            return 2;
        }
    }
}
