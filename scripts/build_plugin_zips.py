#!/usr/bin/env python3
"""Build one upload-ready .zip per plugin for Claude on the web, the desktop app and Cowork.

Customize > Plugins > Add > Upload plugin accepts a .zip that holds exactly one
.claude-plugin/plugin.json, either at the archive root or inside a single top-level
folder. GitHub's "Download ZIP" of this repository holds every plugin, so it cannot be
uploaded as a plugin. This script packages each plugin folder on its own.

Usage:
  python3 scripts/build_plugin_zips.py                 # all plugins -> dist/
  python3 scripts/build_plugin_zips.py pm-strategy-consulting --out dist

Each archive contains one top-level folder named after the plugin. Entries are sorted
and timestamped deterministically so rebuilding the same commit gives the same bytes.
The script fails (exit 1) if a package breaks a documented install rule.
"""

import argparse
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXCLUDED_DIR_NAMES = {"__pycache__", ".git", ".github", "node_modules", ".pytest_cache"}
EXCLUDED_FILE_NAMES = {".DS_Store", "Thumbs.db"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo"}
MAX_FILES = 5000
MAX_UNCOMPRESSED_BYTES = 200 * 1024 * 1024
FIXED_TIMESTAMP = (1980, 1, 1, 0, 0, 0)


def plugin_dirs():
    return sorted(p for p in ROOT.glob("pm-*") if (p / ".claude-plugin" / "plugin.json").is_file())


def package_files(plugin_dir):
    files = []
    for path in sorted(plugin_dir.rglob("*")):
        rel = path.relative_to(plugin_dir)
        if any(part in EXCLUDED_DIR_NAMES for part in rel.parts):
            continue
        if path.is_dir() or path.name in EXCLUDED_FILE_NAMES or path.suffix in EXCLUDED_SUFFIXES:
            continue
        if path.is_symlink():
            raise ValueError("%s: symlinks are not packaged (%s)" % (plugin_dir.name, rel))
        files.append((path, rel))
    return files


def check_package(plugin_dir, files):
    """Return a list of install-rule violations for this plugin folder."""
    problems = []
    manifest = plugin_dir / ".claude-plugin" / "plugin.json"
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return ["%s: .claude-plugin/plugin.json is not valid JSON (%s)" % (plugin_dir.name, exc)]
    if data.get("name") != plugin_dir.name:
        problems.append("%s: manifest name %r does not match the folder" % (plugin_dir.name, data.get("name")))
    manifests = [rel for _, rel in files if rel.as_posix().endswith(".claude-plugin/plugin.json")]
    if manifests != [Path(".claude-plugin/plugin.json")]:
        problems.append("%s: expected exactly one .claude-plugin/plugin.json, found %s" % (plugin_dir.name, [m.as_posix() for m in manifests]))
    if (plugin_dir / "bin").exists():
        problems.append("%s: a top-level bin/ directory stops claude.ai and Cowork from installing the plugin" % plugin_dir.name)
    if len(files) > MAX_FILES:
        problems.append("%s: %d files exceeds the %d-file plugin limit" % (plugin_dir.name, len(files), MAX_FILES))
    total = sum(path.stat().st_size for path, _ in files)
    if total > MAX_UNCOMPRESSED_BYTES:
        problems.append("%s: %d bytes exceeds the 200 MB plugin limit" % (plugin_dir.name, total))
    return problems


def build(plugin_dir, out_dir):
    files = package_files(plugin_dir)
    problems = check_package(plugin_dir, files)
    if problems:
        return None, problems
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / ("%s.zip" % plugin_dir.name)
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path, rel in files:
            info = zipfile.ZipInfo("%s/%s" % (plugin_dir.name, rel.as_posix()), date_time=FIXED_TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    return target, []


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("plugins", nargs="*", help="plugin folder names (default: all)")
    parser.add_argument("--out", default="dist", help="output folder (default: dist)")
    args = parser.parse_args(argv)

    available = {p.name: p for p in plugin_dirs()}
    names = args.plugins or sorted(available)
    unknown = [n for n in names if n not in available]
    if unknown:
        print("Unknown plugin folder(s): %s" % ", ".join(unknown), file=sys.stderr)
        return 1

    out_dir = (ROOT / args.out) if not Path(args.out).is_absolute() else Path(args.out)
    failures = []
    for name in names:
        target, problems = build(available[name], out_dir)
        if problems:
            failures.extend(problems)
            continue
        print("built %s (%d bytes)" % (target.relative_to(ROOT) if target.is_relative_to(ROOT) else target, target.stat().st_size))
    for problem in failures:
        print("ERROR: %s" % problem, file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
