#!/usr/bin/env python3
"""Validate the general Agent Skills collection against the official format."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

import yaml


ROOT = Path(__file__).resolve().parents[1]
EXCLUDED_COLLECTIONS = {"red-team"}
ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REFERENCE_RE = re.compile(r"(?:scripts|references|assets)/[A-Za-z0-9_.${}+/~-]+")


class DuplicateKeyLoader(yaml.SafeLoader):
    """SafeLoader that rejects duplicate mapping keys."""


def _construct_mapping(loader: DuplicateKeyLoader, node: yaml.MappingNode, deep: bool = False) -> dict[Any, Any]:
    mapping: dict[Any, Any] = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                f"found duplicate key {key!r}",
                key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


DuplicateKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)


def discover_skill_paths(root: Path) -> list[Path]:
    """Discover the README-declared general collection, excluding red-team explicitly."""
    names = []
    for line in (root / "README.md").read_text(encoding="utf-8").splitlines():
        match = re.match(r"^\|\s*\d+\s*\|\s*`([^`]+)`\s*\|", line)
        if match:
            names.append(match.group(1))
    paths: list[Path] = []
    for name in names:
        if name in EXCLUDED_COLLECTIONS:
            continue
        paths.append(root / name / "SKILL.md")
    return sorted(paths)


def _issue(path: Path, field: str, observed: object, requirement: str) -> str:
    return f"{path}: {field}: observed={observed!r}; requirement={requirement}"


def validate_file(path: Path, root: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        raw = path.read_bytes()
    except OSError as exc:
        return [_issue(path, "file", str(exc), "SKILL.md must be readable")], warnings
    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append(_issue(path, "encoding", "UTF-8 BOM", "UTF-8 without BOM"))
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return errors + [_issue(path, "encoding", str(exc), "valid UTF-8")], warnings
    if not text.startswith("---\n"):
        errors.append(_issue(path, "frontmatter", text[:20], "file starts with exact --- delimiter"))
        return errors, warnings
    match = re.search(r"^---\r?$", text[4:], re.MULTILINE)
    if not match:
        errors.append(_issue(path, "frontmatter", "missing closing delimiter", "YAML frontmatter followed by Markdown"))
        return errors, warnings
    frontmatter = text[4 : 4 + match.start()]
    try:
        data = yaml.load(frontmatter, Loader=DuplicateKeyLoader)
    except yaml.YAMLError as exc:
        errors.append(_issue(path, "frontmatter", " ".join(str(exc).split()), "valid YAML mapping"))
        return errors, warnings
    if not isinstance(data, dict):
        errors.append(_issue(path, "frontmatter", type(data).__name__, "YAML mapping"))
        return errors, warnings
    unknown = sorted(set(data) - ALLOWED_FIELDS)
    if unknown:
        warnings.append(_issue(path, "frontmatter keys", unknown, "only specified fields are portable; use metadata for extensions"))
    for field in ("name", "description"):
        if field not in data:
            errors.append(_issue(path, field, "<missing>", "required field"))
    name = data.get("name")
    if name is not None:
        if not isinstance(name, str):
            errors.append(_issue(path, "name", type(name).__name__, "string"))
        else:
            if not 1 <= len(name) <= 64:
                errors.append(_issue(path, "name", f"{len(name)} Unicode characters", "1-64 characters"))
            if not NAME_RE.fullmatch(name):
                errors.append(_issue(path, "name", name, "lowercase ASCII letters/digits with single hyphens only"))
            if name != path.parent.name:
                errors.append(_issue(path, "name", name, f"match parent directory {path.parent.name!r}"))
    description = data.get("description")
    if description is not None:
        if not isinstance(description, str):
            errors.append(_issue(path, "description", type(description).__name__, "string"))
        elif not 1 <= len(description) <= 1024:
            errors.append(_issue(path, "description", f"{len(description)} Unicode characters", "1-1024 characters"))
    for field, limit in (("license", None), ("compatibility", 500), ("allowed-tools", None)):
        if field in data:
            value = data[field]
            if not isinstance(value, str):
                errors.append(_issue(path, field, type(value).__name__, "string"))
            elif limit and not 1 <= len(value) <= limit:
                errors.append(_issue(path, field, f"{len(value)} Unicode characters", f"1-{limit} characters"))
    if "metadata" in data:
        metadata = data["metadata"]
        if not isinstance(metadata, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in metadata.items()):
            errors.append(_issue(path, "metadata", metadata, "mapping of string keys to string values"))
    for reference in sorted(set(REFERENCE_RE.findall(text))):
        target = path.parent / reference
        if not target.exists():
            errors.append(_issue(path, "local reference", reference, "referenced local file or directory exists"))
    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    paths = discover_skill_paths(root)
    errors: list[str] = []
    warnings: list[str] = []
    for path in paths:
        if path.parts and "red-team" in path.relative_to(root).parts:
            continue
        file_errors, file_warnings = validate_file(path, root)
        errors.extend(file_errors)
        warnings.extend(file_warnings)
    if len(paths) != 93:
        errors.append(_issue(root / "README.md", "general skill inventory", len(paths), "exactly 93 README-declared skills"))
    for line in sorted(warnings):
        print(f"WARN {line}")
    for line in sorted(errors):
        print(f"ERROR {line}")
    print(f"SUMMARY skills={len(paths)} warnings={len(warnings)} errors={len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
