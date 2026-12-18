#!/usr/bin/env python3
"""Browse, search, and fill in prompts from the sample prompt library.

Standard library only. Usage:
    python3 prompt_library.py list
    python3 prompt_library.py list --category "QA and review"
    python3 prompt_library.py categories
    python3 prompt_library.py show PV-003
    python3 prompt_library.py search caption
    python3 prompt_library.py fill PV-001 --var business_name="Sample Restaurant" --var tone="warm"
    python3 prompt_library.py validate
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

LIBRARY = Path(__file__).resolve().parent / "prompts" / "prompt_library.json"
REQUIRED = ["id", "category", "title", "goal", "inputs", "prompt", "qa_checks", "output_format"]
PLACEHOLDER = re.compile(r"\{([a-z_]+)\}")


def load() -> list[dict]:
    with open(LIBRARY, encoding="utf-8") as f:
        return json.load(f)["prompts"]


def find(prompts: list[dict], pid: str) -> dict | None:
    return next((p for p in prompts if p["id"].lower() == pid.lower()), None)


def cmd_list(prompts, args):
    rows = [p for p in prompts if not args.category or p["category"].lower() == args.category.lower()]
    for p in rows:
        print(f"{p['id']}  [{p['category']}]  {p['title']}")
    print(f"\n{len(rows)} prompt(s)")


def cmd_categories(prompts, args):
    counts: dict[str, int] = {}
    for p in prompts:
        counts[p["category"]] = counts.get(p["category"], 0) + 1
    for c, n in sorted(counts.items()):
        print(f"{c}: {n}")


def cmd_show(prompts, args):
    p = find(prompts, args.id)
    if not p:
        print(f"No prompt with id {args.id}")
        return 1
    print(f"{p['id']} - {p['title']}\nCategory: {p['category']}\nGoal: {p['goal']}")
    print("Inputs: " + ", ".join(p["inputs"]))
    print("\nPrompt:\n" + p["prompt"])
    print("\nQA checks:\n" + "\n".join(f"  - {c}" for c in p["qa_checks"]))
    print("\nOutput format: " + p["output_format"])
    return 0


def cmd_search(prompts, args):
    q = args.query.lower()
    hits = [p for p in prompts if q in json.dumps(p).lower()]
    for p in hits:
        print(f"{p['id']}  [{p['category']}]  {p['title']}")
    print(f"\n{len(hits)} match(es) for '{args.query}'")


def cmd_fill(prompts, args):
    p = find(prompts, args.id)
    if not p:
        print(f"No prompt with id {args.id}")
        return 1
    values = {}
    for item in args.var or []:
        if "=" not in item:
            print(f"Bad --var '{item}', use name=value")
            return 1
        k, v = item.split("=", 1)
        values[k.strip()] = v
    text = p["prompt"]
    for k, v in values.items():
        text = text.replace("{" + k + "}", v)
    missing = sorted(set(PLACEHOLDER.findall(text)))
    print(text)
    if missing:
        print("\n[Still needs: " + ", ".join(missing) + "]", file=sys.stderr)
    print("\nQA checks before using the output:\n" + "\n".join(f"  - {c}" for c in p["qa_checks"]), file=sys.stderr)
    return 0


def validate(prompts) -> list[str]:
    errors, seen = [], set()
    for i, p in enumerate(prompts):
        for field in REQUIRED:
            if not p.get(field):
                errors.append(f"prompt #{i + 1}: missing {field}")
        if p.get("id") in seen:
            errors.append(f"duplicate id {p.get('id')}")
        seen.add(p.get("id"))
        undeclared = set(PLACEHOLDER.findall(p.get("prompt", ""))) - set(p.get("inputs", []))
        if undeclared:
            errors.append(f"{p.get('id')}: placeholders not listed in inputs: {', '.join(sorted(undeclared))}")
    return errors


def cmd_validate(prompts, args):
    errors = validate(prompts)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: {len(prompts)} prompts, all required fields present, ids unique, placeholders declared.")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Sample prompt library browser")
    sub = parser.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("list"); s.add_argument("--category")
    sub.add_parser("categories")
    s = sub.add_parser("show"); s.add_argument("id")
    s = sub.add_parser("search"); s.add_argument("query")
    s = sub.add_parser("fill"); s.add_argument("id"); s.add_argument("--var", action="append")
    sub.add_parser("validate")
    args = parser.parse_args(argv)
    prompts = load()
    return {"list": cmd_list, "categories": cmd_categories, "show": cmd_show, "search": cmd_search,
            "fill": cmd_fill, "validate": cmd_validate}[args.cmd](prompts, args) or 0


if __name__ == "__main__":
    sys.exit(main())
