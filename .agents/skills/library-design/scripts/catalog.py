"""Read-only search for the Food & Drink / Portfolio & Photography agent catalog."""
import argparse
from collections import Counter
import json
import os
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

CATALOG = "https://food-reference-library-uli.uligolub.chatgpt.site/references.json"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # A Sites credential is scoped to the original origin.
        return None


def load_catalog(path):
    if path == "-":
        rows = json.load(sys.stdin)
    elif path:
        rows = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    else:
        headers = {"Accept": "application/json"}
        token = os.environ.get("LIBRARY_SITES_TOKEN")
        if token:
            headers["OAI-Sites-Authorization"] = "Bearer " + token
        with build_opener(NoRedirect()).open(Request(CATALOG, headers=headers), timeout=20) as response:
            rows = json.load(response)
    if not isinstance(rows, list):
        raise ValueError("Expected the top-level array from the Agent catalog.")
    for i, row in enumerate(rows):
        if not isinstance(row, dict) or not all(isinstance(row.get(k), str) and row[k] for k in ("name", "url")):
            raise ValueError(f"Entry {i + 1} needs a name and URL.")
        for key in ("styles", "categories"):
            values = row.get(key)
            if values is not None and not (isinstance(values, list) and all(isinstance(s, str) for s in values)):
                raise ValueError(f"Entry {i + 1} has invalid {key}.")
    return rows


def tags(row, key):
    return {s.casefold() for s in row.get(key) or []}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", metavar="PATH", help="Read an authorized JSON export, or - for stdin.")
    parser.add_argument("--inventory", action="store_true", help="List current categories, styles and counts.")
    parser.add_argument("--category", help="Exact category from inventory, e.g. food or photography.")
    parser.add_argument("--style", action="append", default=[], help="Exact tag, case-insensitive. Repeat to require all.")
    parser.add_argument("--query", default="", help="Substring of the site name or URL.")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    try:
        rows = load_catalog(args.file)
    except HTTPError as exc:
        advice = " Open Agent catalog in your signed-in session and use --file with its JSON export." if exc.code in (401, 403) else ""
        parser.exit(1, f"Catalog returned HTTP {exc.code}.{advice}\n")
    except (ValueError, URLError, OSError) as exc:
        parser.exit(1, f"Could not read the agent catalog ({exc}). Use --file with its JSON export.\n")

    if args.inventory:
        result = {"total": len(rows)}
        for key in ("categories", "styles"):
            result[key] = dict(sorted(Counter(s for row in rows for s in row.get(key) or []).items()))
    else:
        styles = {s.casefold() for s in args.style}
        query = args.query.strip().casefold()
        matches = []
        for row in rows:
            if args.category and args.category.casefold() not in tags(row, "categories"):
                continue
            if not styles.issubset(tags(row, "styles")):
                continue
            if query not in row["name"].casefold() and query not in row["url"].casefold():
                continue
            matches.append({k: row.get(k) for k in ("name", "url", "preview", "source", "styles", "categories")})
        result = {"matched": len(matches), "entries": matches[:args.limit]}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
