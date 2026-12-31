#!/usr/bin/env python3
"""Copy the totalis CLI's generated command reference into hyperliquid/cli/reference/.

hip4-backend renders one page per command from the CLI's command definitions
(clients/cli/docs/reference/, written by `npm run docs` there, and checked by its
tests). This copies those pages in and writes the reference group of the CLI
section in docs.json. The hand-written CLI pages (hyperliquid/cli/*.mdx) are listed
ahead of it in HAND_WRITTEN.

    python3 scripts/hyperliquid_cli.py --backend ../hip4-backend
    python3 scripts/hyperliquid_cli.py --backend ../hip4-backend --check   # exit 1 if stale
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS_JSON = ROOT / "docs.json"
TARGET = ROOT / "hyperliquid/cli/reference"
PRODUCT = "Hyperliquid"
GROUP = "CLI"
AFTER = "TypeScript SDK"
HAND_WRITTEN = [
    "hyperliquid/cli/overview",
    "hyperliquid/cli/install",
    "hyperliquid/cli/login-and-signers",
    "hyperliquid/cli/safety",
    "hyperliquid/cli/recipes",
    "hyperliquid/cli/mcp",
]


def section(navigation: list) -> dict:
    return {"group": GROUP, "pages": [*HAND_WRITTEN, {"group": "Command reference", "pages": navigation}]}


def with_section(docs: dict, navigation: list) -> dict:
    """docs.json with the CLI group in the Guides tab, after the SDK's."""
    product = next(p for p in docs["navigation"]["products"] if p["product"] == PRODUCT)
    guides = next(tab for tab in product["tabs"] if tab.get("tab") == "Guides")
    groups = [group for group in guides["groups"] if group.get("group") != GROUP]
    at = next(index for index, group in enumerate(groups) if group.get("group") == AFTER) + 1
    groups.insert(at, section(navigation))
    guides["groups"] = groups
    return docs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--backend", type=Path, required=True, help="a hip4-backend checkout")
    parser.add_argument("--check", action="store_true", help="fail if the copied pages or docs.json are stale")
    args = parser.parse_args()

    source = args.backend / "clients/cli/docs/reference"
    navigation = json.loads((source / "navigation.json").read_text())
    pages = {path.name: path.read_text() for path in sorted(source.glob("*.mdx"))}
    if not pages:
        print(f"no pages in {source}", file=sys.stderr)
        return 1

    docs_text = DOCS_JSON.read_text()
    new_docs = json.dumps(with_section(json.loads(docs_text), navigation), indent=2, ensure_ascii=False) + "\n"
    current = {path.name: path.read_text() for path in TARGET.glob("*.mdx")} if TARGET.exists() else {}

    if args.check:
        stale = sorted(set(current) ^ set(pages)) + sorted(name for name in pages if current.get(name) not in (None, pages[name]))
        if new_docs != docs_text:
            stale.append("docs.json")
        if stale:
            print("stale: " + ", ".join(stale) + "; run scripts/hyperliquid_cli.py --backend <hip4-backend>", file=sys.stderr)
            return 1
        return 0

    TARGET.mkdir(parents=True, exist_ok=True)
    for name in set(current) - set(pages):
        (TARGET / name).unlink()
    for name, text in pages.items():
        (TARGET / name).write_text(text)
    DOCS_JSON.write_text(new_docs)
    print(f"copied {len(pages)} pages to {TARGET.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
