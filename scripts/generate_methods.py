#!/usr/bin/env python3


from __future__ import annotations

import argparse
import json
from pathlib import Path

from common import (
    DEFAULT_SCHEMA,
    GENERATED_MARKER,
    METHODS,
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


def method_file(method: dict) -> str:
    struct_name = pascal(method["name"])
    returns = method.get("returns", ["serde_json::Value"])
    out = [
        "use serde::Serialize;\n",
        "\n",
        GENERATED_MARKER,
        "#[derive(Debug, Clone, Serialize)]\n",
        f"pub struct {struct_name} {{\n",
    ]
    for field in method.get("fields", []):
        out.append(field_line(field, for_request=True))
    out.extend(
        [
            "}\n\n",
            f"impl {struct_name} {{\n",
            f"    pub const METHOD: &'static str = \"{method['name']}\";\n",
            f"    pub const RETURNS: &'static [&'static str] = &{json.dumps(returns)};\n",
            "}\n",
        ]
    )
    return "".join(out)


def generate_methods(schema: dict, *, check: bool = False) -> bool:
    """Generate method files. Returns True if any files changed."""
    methods = normalize_items(schema.get("methods"))

    files: dict[Path, str] = {}
    method_modules: list[str] = []

    for method in methods:
        stem = snake(method["name"])
        method_modules.append(rust_module_name(method["name"]))
        files[METHODS / f"{stem}.rs"] = method_file(method)

    files[METHODS / "mod.rs"] = module_file(sorted(method_modules))

    stale = generated_files(METHODS) - set(files)

    changed = False
    for path in stale:
        changed = True
        if not check:
            path.unlink()

    for path, content in files.items():
        changed = write_file(path, content, check=check) or changed

    return changed


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Rust method files from Bot API schema")
    parser.add_argument("schema", nargs="?", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument("--check", action="store_true", help="fail if generated files would change")
    args = parser.parse_args()

    schema = load_schema(args.schema)
    changed = generate_methods(schema, check=args.check)

    if args.check and changed:
        raise SystemExit("generated method files are out of date")


if __name__ == "__main__":
    main()
