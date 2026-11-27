"""Build a source-linked feedback index from reviewed CSV or JSONL records."""

import argparse
import csv
import hashlib
import json
import unicodedata
from collections import defaultdict
from pathlib import Path


def intake(rows):
    occurrences, source_ids = [], set()
    by_theme = defaultdict(list)
    seen = {}
    for row in rows:
        fields = ("source", "source_id", "segment", "text", "evidence")
        values = {key: row.get(key) for key in fields}
        if any(not isinstance(value, str) or not value.strip() for value in values.values()):
            raise ValueError("source, source_id, segment, text, and evidence are required")
        values = {key: value.strip() for key, value in values.items()}
        key = values["source"], values["source_id"]
        if key in source_ids:
            raise ValueError(f"duplicate source identity: {key}")
        source_ids.add(key)
        themes = row.get("themes") or []
        if isinstance(themes, str):
            themes = themes.split("|")
        if not isinstance(themes, list) or not all(isinstance(t, str) for t in themes):
            raise ValueError("themes must be a list of labels or pipe-delimited text")
        norm = unicodedata.normalize("NFKC", values.pop("text")).casefold()
        normalized_text = " ".join(norm.split())
        digest = hashlib.sha256(normalized_text.encode("utf-8")).hexdigest()
        # Preserve different segments and keep every occurrence available for audit.
        group = values["segment"], digest
        position = len(occurrences) + 1
        canonical = seen.setdefault(group, position)
        entry = {"row": position, **values, "content_sha256": digest,
                 "possible_exact_duplicate_of": canonical if position != canonical else None}
        occurrences.append(entry)
        for theme in dict.fromkeys(t.strip() for t in themes if t.strip()):
            by_theme[theme].append((entry, group))
    return {
        "theme_origin": "Supplied labels. Counts are not population estimates.",
        "raw_records": len(occurrences),
        "exact_text_segment_groups": len(seen),
        "occurrences": occurrences,
        "themes": [
            {"theme": name, "raw_count": len(items),
             "exact_text_segment_groups": len({group for _, group in items}),
             "evidence": [{"row": item["row"], "reference": item["evidence"]} for item, _ in items]}
            for name, items in sorted(by_theme.items())
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        with args.input.open(encoding="utf-8", newline="") as stream:
            if args.input.suffix.lower() == ".csv":
                rows = list(csv.DictReader(stream))
            elif args.input.suffix.lower() == ".jsonl":
                rows = [json.loads(line) for line in stream if line.strip()]
            else:
                raise ValueError("expected .csv or .jsonl input")
        print(json.dumps(intake(rows), indent=2))
    except (AttributeError, OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    main()
