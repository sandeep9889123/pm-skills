"""Run a deterministic, local, synthetic retrieval and citation fixture."""

import argparse
import json
import re
from pathlib import Path

FIXTURE = Path(__file__).with_name("fixtures") / "rag_reference.json"
TERMS = re.compile(r"[a-z0-9]+")
STOP_WORDS = {"a", "an", "for", "in", "of", "on", "the", "to"}


def terms(text):
    return set(TERMS.findall(text.casefold())) - STOP_WORDS


def retrieve(documents, query, tenant, roles):
    required = terms(query)
    if not required:
        return {"status": "ABSTAIN", "reason": "empty query", "citations": []}
    if not documents:
        return {"status": "ABSTAIN", "reason": "empty index", "citations": []}
    matches = []
    authorized_roles = set(roles)
    for document in documents:
        if document["tenant"] != tenant or not authorized_roles.issuperset(document["roles"]):
            continue
        if required.issubset(terms(f'{document["title"]} {document["text"]}')):
            matches.append(document)
    if not matches:
        return {"status": "ABSTAIN", "reason": "no supported authorized match", "citations": []}
    best = min(matches, key=lambda d: (len(terms(d["text"])), d["id"]))
    return {"status": "ANSWERED", "quote": best["text"],
            "citations": [{"document_id": best["id"], "revision": best["revision"]}]}


def run(fixture):
    cases, documents = fixture["cases"], fixture["documents"]
    if len({case["case_id"] for case in cases}) != len(cases):
        raise ValueError("synthetic cases must have unique IDs")
    if len({doc["id"] for doc in documents}) != len(documents):
        raise ValueError("synthetic documents must have unique IDs")
    results = []
    for case in cases:
        query_docs = [] if case.get("empty_index") else documents
        actual = retrieve(query_docs, case["query"], case["tenant"], case["roles"])
        match = actual == case["expected"]
        results.append({"case_id": case["case_id"], "mapped_spec_case": case["mapped_spec_case"],
                        "status": "PASS" if match else "FAIL", "actual": actual,
                        "expected": case["expected"]})
    return {"scope": "SYNTHETIC_EXTRACTIVE_FIXTURE", "results": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", type=Path, default=FIXTURE)
    args = parser.parse_args()
    try:
        report = run(json.loads(args.fixture.read_text(encoding="utf-8")))
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")
    raise SystemExit(int(any(row["status"] == "FAIL" for row in report["results"])))


if __name__ == "__main__":
    main()
