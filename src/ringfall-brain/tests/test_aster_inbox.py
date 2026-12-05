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
