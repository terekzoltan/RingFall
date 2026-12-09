from __future__ import annotations

import contextlib
import io
import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ringfall_brain.cli import main


class InboxProjectionTests(unittest.TestCase):
    def test_bad_v01_projection_returns_schema_failure_and_withholds_raw_output(self):
        for result in (
            {"packet_type": "ExecutionResult", "schema_version": "0.1", "packet_id": "result:1", "source_packet_id": "s1",
             "execution_status": "invalid-status", "issuer_observable": {"summary": "SENTINEL"}},
            {"packet_type": "ExecutionResult", "schema_version": "0.1", "packet_id": "result:1", "source_packet_id": "s1",
             "execution_status": "success", "issuer_observable": {"summary": "ok"}, "hidden_effects": ["SENTINEL"]},
        ):
            output = json.dumps([{"tick": 0, "result": result}]).encode()
            with (self.subTest(result=result), patch("ringfall_brain.aster_inbox.subprocess.run", side_effect=[
                subprocess.CompletedProcess([], 0, b"", b""), subprocess.CompletedProcess([], 0, output, b"")
            ]), contextlib.redirect_stdout(io.StringIO()) as stdout):
                self.assertEqual(main(["inbox", "--actor", "A1", "0"*32]), 2)
                self.assertEqual(json.loads(stdout.getvalue()), {"schema_valid": False, "status": "invalid_result"})

    def test_dev_cli_validates_original_requests_and_does_not_send_schema_failure_to_core(self):
        example = Path(__file__).resolve().parents[1] / "examples/aster-local-session.example.json"
        requests = json.loads(example.read_text(encoding="utf-8"))["requests"]
        submissions = [
            {"packet_id": packet["packet_id"], "issuer_id": actor, "processing_tick": tick, "core_decision": decision}
            for tick, (packet, actor, decision) in enumerate(zip(
                (requests[0], requests[1], requests[3]), ("A1", "A2", "A1"), ("allowed", "denied", "allowed"), strict=True))
        ]
        reads = []
        for submission in reversed(submissions):
            packet = submission["packet_id"]
            actor = submission["issuer_id"]
            reads.append({"source_packet_id": packet, "wrong_recipient": "A2" if actor == "A1" else "A1",
                          "wrong_issuer": None, "replay": None, "delivery": {
                              "issuer_id": actor, "processing_tick": submission["processing_tick"], "result": {
                                  "packet_type": "ExecutionResult", "schema_version": "0.1",
                                  "packet_id": f"execution-result:{packet}", "source_packet_id": packet,
                                  "execution_status": "success" if actor == "A1" else "rejected",
                                  "issuer_observable": {"summary": "Test result."}}}})
        with (patch("ringfall_brain.aster_inbox.subprocess.run", side_effect=[
            subprocess.CompletedProcess([], 0, b"", b""),
            subprocess.CompletedProcess([], 0, json.dumps({"submissions": submissions, "reads": reads}).encode(), b"")
        ]) as process, contextlib.redirect_stdout(io.StringIO()) as stdout):
            self.assertEqual(main(["aster-local-session", "--requests", str(example)]), 0)
        args, kwargs = process.call_args
        self.assertIn("--dev-session", args[0])
        self.assertEqual(json.loads(kwargs["input"]), [requests[0], requests[1], requests[3]])
        report = json.loads(stdout.getvalue())
        self.assertEqual([item["schema_validation"] for item in report["requests"]], ["passed", "passed", "failed", "passed"])
        self.assertIsNone(report["requests"][2]["core"])
        self.assertEqual(report["requests"][1]["core"]["core_decision"], "denied")
        self.assertEqual(report["reads"], reads)

    def test_schema_failure_alone_does_not_start_the_host(self):
        from ringfall_brain.aster_inbox import run_dev_session

        with patch("ringfall_brain.aster_inbox.subprocess.run") as process:
            self.assertEqual(run_dev_session([{"packet_id": "missing-fields"}]), {
                "requests": [{"packet_id": "missing-fields", "schema_validation": "failed", "core": None}], "reads": []})
        process.assert_not_called()
