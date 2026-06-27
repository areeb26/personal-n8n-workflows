#!/usr/bin/env python3
"""Import n8n workflow JSON exports from D:\\Download into this repo."""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SOURCE = Path(r"D:\Download")

CATEGORIES = {
    "linkedin-sales": ["linkedin", "sales", "outreach"],
    "facebook-social": ["facebook", "social-media", "content"],
    "appsumo-deals": ["appsumo", "deals", "google-sheets"],
    "youtube-video-ai": ["youtube", "video", "ai-content"],
    "lead-gen-scraping": ["scraping", "leads", "enrichment"],
    "misc": ["automation", "misc"],
}

RULES: list[tuple[str, str, int]] = [
    (r"linkedin|cold.?lead|re-engagement", "linkedin-sales", re.I),
    (r"fb|facebook|ai_trends", "facebook-social", re.I),
    (r"appsumo", "appsumo-deals", re.I),
    (r"youtube|faceless|shorts|veo3|sabrina", "youtube-video-ai", re.I),
    (r"google.?maps|scraper", "lead-gen-scraping", re.I),
]


def slugify(name: str) -> str:
    s = re.sub(r"[^\w\s-]", "", name.lower())
    s = re.sub(r"[\s_]+", "-", s).strip("-")
    return s[:80] or "workflow"


def categorize(fname: str, wname: str) -> str:
    text = f"{fname} {wname}".lower()
    for pat, cat, flags in RULES:
        if re.search(pat, text, flags):
            return cat
    return "misc"


def normalize_workflow(data: dict) -> dict | None:
    if not isinstance(data, dict):
        return None
    raw = data.get("rawWorkflow")
    if isinstance(raw, dict):
        wf = raw.copy()
        if data.get("name") and not wf.get("name"):
            wf["name"] = data["name"]
        return wf
    return data


def tag_objects(labels: list[str]) -> list[dict[str, str]]:
    return [{"name": label} for label in sorted(set(labels))]


def process_file(src: Path, seen_names: set[str]) -> tuple[dict | None, str | None]:
    try:
        with open(src, encoding="utf-8") as f:
            raw = json.load(f)
    except Exception as exc:
        return None, f"parse error: {exc}"

    wf = normalize_workflow(raw)
    if wf is None:
        return None, "not a workflow object"

    nodes = wf.get("nodes") or []
    if not nodes:
        return None, "no nodes"

    name = wf.get("name") or src.stem
    if name in seen_names:
        return None, "duplicate name"
    seen_names.add(name)

    category = categorize(src.name, name)
    labels = list(CATEGORIES[category])
    for tag in wf.get("tags") or []:
        tag_name = tag.get("name", tag) if isinstance(tag, dict) else tag
        if tag_name and tag_name not in labels:
            labels.append(str(tag_name))

    wf["tags"] = tag_objects(labels)

    dest_dir = REPO / category
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / f"{slugify(name)}.json"

    with open(dest, "w", encoding="utf-8") as f:
        json.dump(wf, f, indent=2, ensure_ascii=False)
        f.write("\n")

    return {
        "name": name,
        "file": dest.relative_to(REPO).as_posix(),
        "category": category,
        "labels": sorted(set(labels)),
        "nodes": len(nodes),
        "source": src.name,
    }, None


def build_readme(catalog: list[dict], errors: list[tuple[str, str]]) -> str:
    by_cat: dict[str, list[dict]] = {}
    for item in catalog:
        by_cat.setdefault(item["category"], []).append(item)

    lines = [
        "# Personal n8n Workflows",
        "",
        "n8n workflow exports organized by category with import-ready JSON and labels.",
        "",
        "## Import",
        "",
        "1. Open n8n → **Workflows** → **Import from File**",
        "2. Pick any `.json` file from the folders below",
        "3. Reconnect credentials after import",
        "",
        "## Re-import from D:\\Download",
        "",
        "```bash",
        "python scripts/import_n8n_workflows.py",
        "```",
        "",
        "## Categories",
        "",
    ]

    cat_titles = {
        "linkedin-sales": "LinkedIn & Sales",
        "facebook-social": "Facebook & Social",
        "appsumo-deals": "AppSumo Deals",
        "youtube-video-ai": "YouTube & AI Video",
        "lead-gen-scraping": "Lead Gen & Scraping",
        "misc": "Misc",
    }

    for cat in CATEGORIES:
        items = sorted(by_cat.get(cat, []), key=lambda x: x["name"].lower())
        if not items:
            continue
        lines.append(f"### {cat_titles[cat]} (`{cat}/`)")
        lines.append("")
        lines.append("| Workflow | Labels | Nodes | File |")
        lines.append("| --- | --- | ---: | --- |")
        for item in items:
            label_str = ", ".join(f"`{l}`" for l in item["labels"])
            safe_name = item["name"].replace("|", "\\|")
            lines.append(
                f"| {safe_name} | {label_str} | {item['nodes']} | `{item['file']}` |"
            )
        lines.append("")

    if errors:
        lines.append("## Skipped source files")
        lines.append("")
        for fname, reason in errors:
            lines.append(f"- `{fname}` — {reason}")
        lines.append("")

    lines.append(f"_Total: {len(catalog)} workflows._")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    seen: set[str] = set()
    catalog: list[dict] = []
    errors: list[tuple[str, str]] = []

    for src in sorted(SOURCE.glob("*.json")):
        info, err = process_file(src, seen)
        if info:
            catalog.append(info)
        elif err and "duplicate" not in err:
            errors.append((src.name, err))

    (REPO / "README.md").write_text(build_readme(catalog, errors), encoding="utf-8")
    print(f"Imported {len(catalog)} workflows")


if __name__ == "__main__":
    main()
