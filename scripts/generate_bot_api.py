#!/usr/bin/env python3


from __future__ import annotations

import argparse
from pathlib import Path

from common import DEFAULT_SCHEMA, load_schema
from generate_enums import generate_enums
from generate_methods import generate_methods
from generate_python import generate
from generate_types import generate_types


GENERATORS = {
    "methods": generate_methods,
    "types": generate_types,
    "enums": generate_enums,
    "python": generate,
}


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate Rust files from the Telegram Bot API schema"
    )
    parser.add_argument("schema", nargs="?", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if generated files would change",
    )
    parser.add_argument(
        "--only",
        choices=list(GENERATORS),
        nargs="+",
        help="run only the specified generators (default: all)",
    )
    args = parser.parse_args()

    schema = load_schema(args.schema)

    targets = args.only or list(GENERATORS)
    changed = False
    for name in targets:
        changed = GENERATORS[name](schema, check=args.check) or changed

    if args.check and changed:
        raise SystemExit("generated files are out of date")


if __name__ == "__main__":
    main()
