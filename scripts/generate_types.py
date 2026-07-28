#!/usr/bin/env python3


from __future__ import annotations

import argparse
from pathlib import Path

from common import (
    DEFAULT_SCHEMA,
    GENERATED_MARKER,
    TYPES,
    field_line,
    generated_files,
    load_schema,
    module_file,
    normalize_items,
    pascal,
    rust_module_name,
    snake,
    write_file,
)


def type_file(item: dict) -> str:
    out = [
        "use serde::{Deserialize, Serialize};\n",
        "\n",
        GENERATED_MARKER,
        "#[derive(Debug, Clone, Serialize, Deserialize)]\n",
        f"pub struct {pascal(item['name'])} {{\n",
    ]
    for field in item.get("fields", []):
        out.append(field_line(field, for_request=False))
    out.append("}\n")
    return "".join(out)


def generate_types(schema: dict, *, check: bool = False) -> bool:
    """Generate type files. Returns True if any files changed."""
    types = normalize_items(schema.get("types"))

    files: dict[Path, str] = {}
    type_modules: list[str] = []

    for item in types:
        stem = snake(item["name"])
        type_modules.append(rust_module_name(item["name"]))
        files[TYPES / f"{stem}.rs"] = type_file(item)

    files[TYPES / "mod.rs"] = module_file(sorted(type_modules))

    stale = generated_files(TYPES) - set(files)

    changed = False
    for path in stale:
        changed = True
        if not check:
            path.unlink()

    for path, content in files.items():
        changed = write_file(path, content, check=check) or changed

    return changed


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Rust type files from Bot API schema")
    parser.add_argument("schema", nargs="?", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument("--check", action="store_true", help="fail if generated files would change")
    args = parser.parse_args()

    schema = load_schema(args.schema)
    changed = generate_types(schema, check=args.check)

    if args.check and changed:
        raise SystemExit("generated type files are out of date")


if __name__ == "__main__":
    main()
