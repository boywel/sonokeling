"""Command-line interface for Sonokeling."""

import argparse
import sys

from sonokeling.scanner import scan
from sonokeling.formatter import format_text, format_json


def parse_args(argv=None):
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        prog="sonokeling",
        description="Find and report duplicate files in a directory tree.",
    )
    parser.add_argument("directory", help="Directory to scan for duplicates")
    parser.add_argument(
        "--delete", action="store_true", help="Interactively delete duplicates"
    )
    parser.add_argument(
        "--json", action="store_true", help="Output results as JSON"
    )
    return parser.parse_args(argv)


def main(argv=None):
    """Entry point for the CLI."""
    args = parse_args(argv)
    print(f"\U0001f50d Scanning {args.directory}...")
    duplicates = scan(args.directory)

    if args.json:
        print(format_json(duplicates))
    else:
        for line in format_text(duplicates):
            print(line)
