"""Command line entry point for the Ringfall brain skeleton."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Sequence

from ringfall_brain import __version__
from ringfall_brain.cognition.aster_action_emitter import (
    TOOL_ACTION_KEY,
    WORK_ORDER_KEY,
    build_aster_action_candidates,
    write_aster_action_candidates,
)
from ringfall_brain.config.model_policy_loader import (
    SUPPORTED_STEP_ONE_RUN_MODES,
    ModelPolicyError,
    load_model_policy,
)
from ringfall_brain.providers.mock_provider import build_avatar_pulse_packet, build_avatar_pulse_packet_json
from ringfall_brain.providers.openrouter_provider import OpenRouterConfigError, load_openrouter_config
from ringfall_brain.schemas.validator import BrainValidationError, validate_packet_json
from ringfall_brain.traces.artifacts import (
    TOOL_COGNITION_TRACE_KEY,
    TOOL_COST_EVENT_KEY,
    WORK_ORDER_COGNITION_TRACE_KEY,
    WORK_ORDER_COST_EVENT_KEY,
    build_aster_cognition_artifacts,
    build_mock_cognition_artifacts,
    write_aster_cognition_artifacts,
    write_mock_cognition_artifacts,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ringfall-brain",
        description="Ringfall brain CLI skeleton for local policy checks.",
    )
    parser.add_argument("--version", action="store_true", help="Print the Ringfall brain version and exit.")

    subparsers = parser.add_subparsers(dest="command")
    inbox = subparsers.add_parser("inbox", help="Read issued Aster results in a single Core inbox session.")
    inbox.add_argument("--actor", required=True, help="Actor selected by the local host.")
    inbox.add_argument("invocations", nargs="+", help="Trusted ID=manifest_sha256 pairs in delivery order.")
    session = subparsers.add_parser("aster-local-session", help="Run the bounded, trusted-host Aster DEV trial.")
    session.add_argument("--requests", required=True, help="JSON file containing the request batch.")

    mock_parser = subparsers.add_parser("mock", help="Deterministic mock commands.")
    mock_subparsers = mock_parser.add_subparsers(dest="mock_command")

    pulse_parser = mock_subparsers.add_parser("pulse", help="Emit and validate a mock AvatarPulsePacket.")
    pulse_parser.add_argument("--schema", required=True, help="Path to the AvatarPulsePacket JSON Schema file.")

    cognition_parser = mock_subparsers.add_parser("cognition", help="Emit and validate mock cognition trace/cost artifacts.")
    cognition_parser.add_argument("--packet-schema", required=True, help="Path to the AvatarPulsePacket JSON Schema file.")
    cognition_parser.add_argument("--cognition-schema", required=True, help="Path to the CognitionTrace JSON Schema file.")
    cognition_parser.add_argument("--cost-schema", required=True, help="Path to the CostEvent JSON Schema file.")
    cognition_parser.add_argument("--output-dir", help="Optional directory for explicit dev/mock artifact output.")

    aster_actions_parser = mock_subparsers.add_parser(
        "aster-actions",
        help="Emit strict deterministic Aster ToolAction and WorkOrder candidates.",
    )
    aster_actions_parser.add_argument("--context", required=True, help="Path to the accepted A4-D Aster context JSON.")
    aster_actions_parser.add_argument("--pulse", required=True, help="Path to the accepted A4-D Aster pulse JSON.")
    aster_actions_parser.add_argument("--pulse-schema", required=True, help="Path to the AvatarPulsePacket JSON Schema.")
    aster_actions_parser.add_argument("--tool-schema", required=True, help="Path to the ToolActionRequest JSON Schema.")
    aster_actions_parser.add_argument("--work-order-schema", required=True, help="Path to the WorkOrderRequest JSON Schema.")
    aster_actions_parser.add_argument("--output-dir", required=True, help="New or existing directory for candidate output.")

    aster_artifacts_parser = mock_subparsers.add_parser(
        "aster-artifacts",
        help="Write deterministic Aster proposal, cognition, and cost artifacts.",
    )
    aster_artifacts_parser.add_argument("--context", required=True, help="Path to the accepted A4-D Aster context JSON.")
    aster_artifacts_parser.add_argument("--pulse", required=True, help="Path to the accepted A4-D Aster pulse JSON.")
    aster_artifacts_parser.add_argument("--pulse-schema", required=True, help="Path to the AvatarPulsePacket JSON Schema.")
    aster_artifacts_parser.add_argument("--tool-schema", required=True, help="Path to the ToolActionRequest JSON Schema.")
    aster_artifacts_parser.add_argument("--work-order-schema", required=True, help="Path to the WorkOrderRequest JSON Schema.")
    aster_artifacts_parser.add_argument("--cognition-schema", required=True, help="Path to the CognitionTrace JSON Schema.")
    aster_artifacts_parser.add_argument("--cost-schema", required=True, help="Path to the CostEvent JSON Schema.")
    aster_artifacts_parser.add_argument("--output-dir", required=True, help="New or existing directory for artifact output.")

    provider_parser = subparsers.add_parser("provider", help="Provider shell commands.")
    provider_subparsers = provider_parser.add_subparsers(dest="provider_command")
    openrouter_parser = provider_subparsers.add_parser("openrouter", help="OpenRouter shell checks.")
    openrouter_subparsers = openrouter_parser.add_subparsers(dest="openrouter_command")
    openrouter_subparsers.add_parser("check-env", help="Check shell-only OpenRouter environment configuration.")

    policy_parser = subparsers.add_parser("policy", help="Policy inspection commands.")
    policy_subparsers = policy_parser.add_subparsers(dest="policy_command")

    check_parser = policy_subparsers.add_parser("check", help="Validate a model policy fixture.")
    check_parser.add_argument("--policy", required=True, help="Path to a JSON model policy fixture.")
    check_parser.add_argument(
        "--mode",
        required=True,
        choices=SUPPORTED_STEP_ONE_RUN_MODES,
        help="Explicit Step 1 CLI run mode.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.version:
        print(f"Ringfall Brain {__version__}")
        return 0

    if args.command == "inbox":
        from ringfall_brain.aster_inbox import read_inbox

        try:
            ticks = read_inbox(args.actor, args.invocations)
        except BrainValidationError:
            print(json.dumps({"schema_valid": False, "status": "invalid_result"}))
            return 2
        except (OSError, RuntimeError, ValueError):
            print("Core inbox input unavailable or rejected", file=sys.stderr)
            return 2
        print(json.dumps({"schema_valid": True, "ticks": ticks}, separators=(",", ":")))
        return 0

    if args.command == "aster-local-session":
        from ringfall_brain.aster_inbox import run_dev_session

        try:
            batch = _load_json_object(Path(args.requests), "Aster DEV batch")
            if set(batch) != {"requests"} or not isinstance(batch["requests"], list):
                raise ValueError("expected a requests array")
            result = run_dev_session(batch["requests"])
        except (OSError, RuntimeError, ValueError):
            print("Aster DEV session input unavailable or rejected", file=sys.stderr)
            return 2
        print(json.dumps(result, separators=(",", ":")))
        return 0

    if args.command == "mock" and args.mock_command == "pulse":
        raw_packet = build_avatar_pulse_packet_json()
        try:
            packet = validate_packet_json(raw_packet, Path(args.schema))
        except BrainValidationError as exc:
            print(f"Mock pulse failed: {exc}", file=sys.stderr)
            return 2

        print(f"Mock packet OK: packet_type={packet['packet_type']} packet_id={packet['packet_id']}")
        return 0

    if args.command == "mock" and args.mock_command == "cognition":
        try:
            artifacts = build_mock_cognition_artifacts(
                build_avatar_pulse_packet(),
                Path(args.packet_schema),
                Path(args.cognition_schema),
                Path(args.cost_schema),
            )
            written = []
            if args.output_dir:
                written = write_mock_cognition_artifacts(artifacts, Path(args.output_dir))
        except BrainValidationError as exc:
            print(f"Mock cognition failed: {exc}", file=sys.stderr)
            return 2
        except OSError as exc:
            print(f"Mock cognition failed: artifact output error: {exc}", file=sys.stderr)
            return 2

        summary = {
            "status": "ok",
            "packet_id": artifacts["packet"]["packet_id"],
            "cognition_id": artifacts["cognition_trace"]["cognition_id"],
            "cost_event_id": artifacts["cost_event"]["cost_event_id"],
            "run_mode": artifacts["cost_event"]["run_mode"],
            "schema_valid": artifacts["cognition_trace"]["schema_valid"] and artifacts["cost_event"]["schema_valid"],
            "written_files": [path.name for path in written],
        }
        print(json.dumps(summary, sort_keys=True, separators=(",", ":")))
        return 0

    if args.command == "mock" and args.mock_command == "aster-actions":
        try:
            candidates = build_aster_action_candidates(
                _load_json_object(Path(args.context), "A4-D context"),
                _load_json_object(Path(args.pulse), "A4-D pulse"),
                Path(args.pulse_schema),
                Path(args.tool_schema),
                Path(args.work_order_schema),
            )
            written = write_aster_action_candidates(
                candidates,
                Path(args.output_dir),
                Path(args.tool_schema),
                Path(args.work_order_schema),
            )
        except UnicodeDecodeError:
            print("Mock Aster actions failed: input file is not valid UTF-8", file=sys.stderr)
            return 2
        except (BrainValidationError, OSError) as exc:
            print(f"Mock Aster actions failed: {exc}", file=sys.stderr)
            return 2

        summary = {
            "candidate_only": True,
            "packet_ids": {
                TOOL_ACTION_KEY: candidates[TOOL_ACTION_KEY]["packet_id"],
                WORK_ORDER_KEY: candidates[WORK_ORDER_KEY]["packet_id"],
            },
            "schema_valid": True,
            "status": "ok",
            "written_files": [path.name for path in written],
        }
        print(json.dumps(summary, sort_keys=True, separators=(",", ":")))
        return 0

    if args.command == "mock" and args.mock_command == "aster-artifacts":
        try:
            candidates = build_aster_action_candidates(
                _load_json_object(Path(args.context), "A4-D context"),
                _load_json_object(Path(args.pulse), "A4-D pulse"),
                Path(args.pulse_schema),
                Path(args.tool_schema),
                Path(args.work_order_schema),
            )
            artifacts = build_aster_cognition_artifacts(
                candidates,
                Path(args.tool_schema),
                Path(args.work_order_schema),
                Path(args.cognition_schema),
                Path(args.cost_schema),
            )
            written = write_aster_cognition_artifacts(
                artifacts,
                Path(args.output_dir),
                Path(args.tool_schema),
                Path(args.work_order_schema),
                Path(args.cognition_schema),
                Path(args.cost_schema),
            )
        except (BrainValidationError, OSError) as exc:
            print(f"Mock Aster artifacts failed: {exc}", file=sys.stderr)
            return 2

        summary = {
            "candidate_only": True,
            "cognition_ids": {
                TOOL_COGNITION_TRACE_KEY: artifacts[TOOL_COGNITION_TRACE_KEY]["cognition_id"],
                WORK_ORDER_COGNITION_TRACE_KEY: artifacts[WORK_ORDER_COGNITION_TRACE_KEY]["cognition_id"],
            },
            "cost_event_ids": {
                TOOL_COST_EVENT_KEY: artifacts[TOOL_COST_EVENT_KEY]["cost_event_id"],
                WORK_ORDER_COST_EVENT_KEY: artifacts[WORK_ORDER_COST_EVENT_KEY]["cost_event_id"],
            },
            "packet_ids": {
                TOOL_ACTION_KEY: artifacts[TOOL_ACTION_KEY]["packet_id"],
                WORK_ORDER_KEY: artifacts[WORK_ORDER_KEY]["packet_id"],
            },
            "run_mode": "dev",
            "schema_valid": True,
            "status": "ok",
            "written_files": [path.name for path in written],
        }
        print(json.dumps(summary, sort_keys=True, separators=(",", ":")))
        return 0

    if args.command == "mock":
        print("mock subcommand required: choose pulse, cognition, aster-actions, or aster-artifacts", file=sys.stderr)
        return 2

    if args.command == "provider" and args.provider_command == "openrouter" and args.openrouter_command == "check-env":
        try:
            config = load_openrouter_config(os.environ)
        except OpenRouterConfigError as exc:
            print(f"OpenRouter env check failed: {exc}", file=sys.stderr)
            return 2

        print(json.dumps(config.as_public_dict(), sort_keys=True, separators=(",", ":")))
        return 0

    if args.command == "provider" and args.provider_command == "openrouter":
        print("openrouter subcommand required: choose check-env", file=sys.stderr)
        return 2

    if args.command == "provider":
        print("provider subcommand required: choose openrouter", file=sys.stderr)
        return 2

    if args.command == "policy" and args.policy_command == "check":
        try:
            policy = load_model_policy(Path(args.policy), args.mode)
        except ModelPolicyError as exc:
            print(f"Policy check failed: {exc}", file=sys.stderr)
            return 2

        lanes = ", ".join(sorted(policy.lanes))
        print(f"Policy OK: version={policy.version} mode={args.mode} lanes={lanes}")
        return 0

    if args.command == "policy":
        print("policy subcommand required: choose check", file=sys.stderr)
        return 2

    parser.print_help()
    return 0


def _load_json_object(path: Path, label: str) -> dict[str, object]:
    def reject_duplicate_names(pairs: list[tuple[str, object]]) -> dict[str, object]:
        result: dict[str, object] = {}
        for name, value in pairs:
            if name in result:
                raise BrainValidationError(f"{label} JSON objects must not contain duplicate names")
            result[name] = value
        return result

    try:
        raw_value = path.read_text(encoding="utf-8")
        value = json.loads(raw_value, object_pairs_hook=reject_duplicate_names)
    except FileNotFoundError as exc:
        raise BrainValidationError(f"{label} file not found: {path}") from exc
    except UnicodeDecodeError as exc:
        raise BrainValidationError(f"{label} file is not valid UTF-8") from exc
    except json.JSONDecodeError as exc:
        raise BrainValidationError(
            f"{label} JSON is invalid at line {exc.lineno}, column {exc.colno}"
        ) from exc
    except OSError as exc:
        raise BrainValidationError(f"{label} file cannot be read: {path}") from exc

    if not isinstance(value, dict):
        raise BrainValidationError(f"{label} must be a JSON object")
    return value


if __name__ == "__main__":
    raise SystemExit(main())
