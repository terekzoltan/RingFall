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
            if (not isinstance(result, dict)
                    or set(result) != {"packet_type", "packet_id", "schema_version", "source_packet_id",
                                       "execution_status", "issuer_observable"}
                    or not isinstance(result["issuer_observable"], dict)
                    or set(result["issuer_observable"]) != {"summary"}):
                raise ValueError
            validate_packet_json(json.dumps(result), _SCHEMA)
    except (ValueError, KeyError, TypeError, RecursionError):
        raise BrainValidationError("invalid issuer-visible result") from None
    return ticks
