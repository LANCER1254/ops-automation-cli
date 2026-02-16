"""
Main entry point for Ops Automation CLI.
"""

import argparse
from ops_automation.logger import setup_logger

LOGGER = setup_logger()


def main() -> None:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Ops Automation CLI Toolkit"
    )

    parser.add_argument(
        "--version",
        action="store_true",
        help="Show version information"
    )

    args = parser.parse_args()

    if args.version:
        LOGGER.info("Ops Automation CLI v0.1.0")
        print("Ops Automation CLI v0.1.0")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
