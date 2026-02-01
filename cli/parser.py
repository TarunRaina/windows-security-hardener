# cli/parser.py
import argparse
from colorama import init, Fore, Style  # type: ignore
from core.engine import handle_scan, handle_enforce, handle_rollback

init(autoreset=True)


def run_cli() -> None:
    parser = argparse.ArgumentParser(
        prog="windows-security-hardener",
        description="Windows Security Hardener - CLI",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # scan
    scan_parser = subparsers.add_parser("scan", help="Scan system and report configuration")
    scan_parser.set_defaults(func=handle_scan)

    # enforce
    enforce_parser = subparsers.add_parser(
        "enforce",
        help="Enforce a security baseline at a given level",
    )
    enforce_parser.add_argument(
        "--level",
        type=int,
        choices=[1, 2, 3],
        required=True,
        help="Compliance level (1, 2, or 3)",
    )
    enforce_parser.set_defaults(func=handle_enforce)

    # rollback
    rollback_parser = subparsers.add_parser(
        "rollback",
        help="Rollback changes using the latest backup",
    )
    rollback_parser.set_defaults(func=handle_rollback)

    args = parser.parse_args()
    args.func(args)
