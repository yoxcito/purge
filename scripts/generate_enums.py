#!/usr/bin/env python3


from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any, Iterable

from common import (
    DEFAULT_SCHEMA,
    ENUMS,
    GENERATED_MARKER,
    MANUAL_ENUM_MODULES,
    generated_files,
    load_schema,
    module_file,
    normalize_items,
    pascal,
    rust_module_name,
    snake,
    write_file,
)


def enum_file(item: dict[str, Any]) -> str:
    variants = item.get("variants", [])
    out = [
        GENERATED_MARKER,
        "#[derive(Debug, Clone, Copy, PartialEq, Eq)]\n",
        f"pub enum {pascal(item['name'])} {{\n",
    ]
    for variant in variants:
        out.append(f"    {pascal(str(variant))},\n")
    out.extend(
        [
            "}\n\n",
            f"impl {pascal(item['name'])} {{\n",
            "    pub fn as_api_str(self) -> &'static str {\n",
            "        match self {\n",
        ]
    )
    for variant in variants:
        out.append(f"            Self::{pascal(str(variant))} => \"{variant}\",\n")
    out.extend(["        }\n", "    }\n", "}\n"])
    return "".join(out)


def infer_enums(types: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    enums: list[dict[str, Any]] = []
    for item in types:
        variants: list[str] = []
        for subtype in item.get("subtypes", []):
            if isinstance(subtype, str):
                variants.append(subtype)
        if variants:
            enums.append({"name": f"{item['name']}Kind", "variants": variants})
    return enums


def generate_enums(schema: dict, *, check: bool = False) -> bool:
    """Generate enum files. Returns True if any files changed."""
    types = normalize_items(schema.get("types"))
    enums = normalize_items(schema.get("enums")) or infer_enums(types)

    files: dict[Path, str] = {}
    enum_modules: list[str] = []

    for item in enums:
        stem = snake(item["name"])
        if stem in MANUAL_ENUM_MODULES:
            stem = f"{stem}_generated"
            module = stem
        else:
            module = rust_module_name(item["name"])
        enum_modules.append(module)
        files[ENUMS / f"{stem}.rs"] = enum_file(item)

    files[ENUMS / "mod.rs"] = module_file(
        sorted(enum_modules),
        extra=MANUAL_ENUM_MODULES,
        register_modules=MANUAL_ENUM_MODULES,
    )

    stale = (
        generated_files(ENUMS) - {ENUMS / f"{name}.rs" for name in MANUAL_ENUM_MODULES}
    ) - set(files)

    changed = False
    for path in stale:
        changed = True
        if not check:
            path.unlink()

    for path, content in files.items():
        changed = write_file(path, content, check=check) or changed

    return changed


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Rust enum files from Bot API schema")
    parser.add_argument("schema", nargs="?", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument("--check", action="store_true", help="fail if generated files would change")
    args = parser.parse_args()

    schema = load_schema(args.schema)
    changed = generate_enums(schema, check=args.check)

    if args.check and changed:
        raise SystemExit("generated enum files are out of date")


if __name__ == "__main__":
    main()
