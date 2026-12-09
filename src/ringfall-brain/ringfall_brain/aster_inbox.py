"""Host-side Python access to the Core's process-local Aster result inbox."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Sequence

from ringfall_brain.schemas.validator import BrainValidationError, validate_packet_json

_ROOT = Path(__file__).resolve().parents[3]
_PROJECT = _ROOT / "src/ringfall-core/Ringfall.Inbox/Ringfall.Inbox.csproj"
_SCHEMA = _ROOT / "src/ringfall-contracts/schemas/packets/execution-result.schema.json"
_TOOL_SCHEMA = _SCHEMA.with_name("tool-action-request.schema.json")
_DEV_STATE = _ROOT / "src/ringfall-core/Ringfall.Core.Tests/Fixtures/aster-minimal-world-state.json"


def read_inbox(actor: str, invocations: Sequence[str]) -> list[dict]:
    """The trusted local host selects its actor and already completed publication IDs."""
    if not actor.strip() or not 1 <= len(invocations) <= 32:
        raise ValueError("invalid actor or invocation count")
    try:
        build = subprocess.run(["dotnet", "build", str(_PROJECT), "--nologo", "--verbosity", "quiet"],
                               cwd=_ROOT, capture_output=True, timeout=120)
        if build.returncode:
            raise RuntimeError("Core inbox build failed")
        dll = _PROJECT.parent / "bin/Debug/net10.0/Ringfall.Inbox.dll"
        run = subprocess.run(["dotnet", str(dll), "--actor", actor, *invocations],
                             cwd=_ROOT, capture_output=True, timeout=30)
    except subprocess.SubprocessError as error:
        raise RuntimeError("Core inbox unavailable") from error
    if run.returncode:
        raise RuntimeError("Core rejected the inbox input")
    try:
        ticks = json.loads(run.stdout)
        if not isinstance(ticks, list) or len(ticks) != len(invocations):
            raise ValueError
        for index, item in enumerate(ticks):
            if (not isinstance(item, dict) or set(item) != {"tick", "result"}
                    or type(item["tick"]) is not int or item["tick"] != index):
                raise ValueError
            result = item["result"]
            if result is None:
                continue
            _validate_issuer_result(result)
    except (ValueError, KeyError, TypeError, RecursionError):
        raise BrainValidationError("invalid issuer-visible result") from None
    return ticks


def _validate_issuer_result(result: object) -> None:
    if (not isinstance(result, dict)
            or set(result) != {"packet_type", "packet_id", "schema_version", "source_packet_id",
                               "execution_status", "issuer_observable"}
            or not isinstance(result["issuer_observable"], dict)
            or set(result["issuer_observable"]) != {"summary"}):
        raise ValueError
    validate_packet_json(json.dumps(result), _SCHEMA)


def run_dev_session(requests: Sequence[object]) -> dict:
    """Validate the actual packets, then pass only valid requests to one trusted Core host."""
    if not 1 <= len(requests) <= 4:
        raise ValueError("invalid DEV request count")
    reports = []
    passed = []
    packets = []
    for request in requests:
        packet_id = request.get("packet_id") if isinstance(request, dict) else None
        report = {"packet_id": packet_id if isinstance(packet_id, str) else None,
                  "schema_validation": "failed", "core": None}
        reports.append(report)
        try:
            packet = validate_packet_json(json.dumps(request, allow_nan=False), _TOOL_SCHEMA)
        except BrainValidationError:
            continue
        report["schema_validation"] = "passed"
        packets.append(packet)
        passed.append(report)

    if not packets:
        return {"requests": reports, "reads": []}
    if len(packets) > 3:
        raise ValueError("DEV session accepts at most three schema-valid requests")
    host = _run_dev_host(packets)
    if len(host["submissions"]) != len(passed):
        raise RuntimeError("Core DEV submission count mismatch")
    for report, submission in zip(passed, host["submissions"], strict=True):
        if submission["packet_id"] != report["packet_id"]:
            raise RuntimeError("Core DEV submission identity mismatch")
        report["core"] = submission
    return {"requests": reports, "reads": host["reads"]}


def _run_dev_host(packets: list[dict]) -> dict:
    try:
        build = subprocess.run(["dotnet", "build", str(_PROJECT), "--no-restore", "--nologo", "--verbosity", "quiet"],
                               cwd=_ROOT, capture_output=True, timeout=120)
        if build.returncode:
            raise RuntimeError("Core DEV inbox build failed; restore the project first")
        dll = _PROJECT.parent / "bin/Debug/net10.0/Ringfall.Inbox.dll"
        run = subprocess.run(["dotnet", str(dll), "--dev-session", str(_DEV_STATE)], cwd=_ROOT, capture_output=True,
                             input=json.dumps(packets, allow_nan=False).encode("utf-8"), timeout=30)
    except subprocess.SubprocessError as error:
        raise RuntimeError("Core DEV inbox unavailable") from error
    if run.returncode:
        raise RuntimeError("Core rejected the DEV session input")
    try:
        host = json.loads(run.stdout)
        if (set(host) != {"submissions", "reads"} or not isinstance(host["submissions"], list)
                or not isinstance(host["reads"], list) or len(host["reads"]) != len(packets)):
            raise ValueError
        for submission in host["submissions"]:
            if set(submission) != {"packet_id", "issuer_id", "processing_tick", "core_decision"}:
                raise ValueError
        for read in host["reads"]:
            if (set(read) != {"source_packet_id", "wrong_recipient", "wrong_issuer", "delivery", "replay"}
                    or read["wrong_issuer"] is not None or read["replay"] is not None
                    or set(read["delivery"]) != {"issuer_id", "processing_tick", "result"}):
                raise ValueError
            _validate_issuer_result(read["delivery"]["result"])
        return host
    except (ValueError, KeyError, TypeError, RecursionError):
        raise RuntimeError("invalid Core DEV response") from None
