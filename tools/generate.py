#!/usr/bin/env python3
"""
Octopus Entity SEO — generator.

Reads a config.json describing a person, and generates:
  1. person-schema.json  — a ready-to-paste JSON-LD Person schema
  2. hub-page.html       — a filled hub page built from templates/hub-page.html

Usage:
    cp config.example.json config.json   # then fill it in
    python3 generate.py                  # reads ./config.json, writes ./output/
    python3 generate.py my.json out/     # custom config path and output dir
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "templates" / "hub-page.html"


def build_schema(cfg: dict) -> dict:
    """Build the Person schema dict from the config, mirroring the field
    structure used on the real case-study hub page."""
    schema = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": cfg["name_en"],
        "alternateName": cfg.get("name_native", ""),
        "url": cfg["url"],
        "image": cfg.get("image", ""),
        "jobTitle": cfg.get("job_title", ""),
        "description": cfg.get("description", ""),
        "nationality": cfg.get("nationality", ""),
        "homeLocation": {"@type": "Place", "name": cfg.get("home_location", "")},
        "knowsAbout": cfg.get("knows_about", []),
        "founder": [
            {"@type": "Organization", "name": o["name"], "url": o["url"]}
            for o in cfg.get("founder", [])
        ],
        "sameAs": cfg.get("same_as", []),
    }
    if cfg.get("owner_of"):
        schema["ownerOf"] = [
            {"@type": "Organization", "name": o["name"], "url": o["url"]}
            for o in cfg["owner_of"]
        ]
    return schema


def esc(text: str) -> str:
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def build_hub_page(cfg: dict, schema: dict) -> str:
    html = TEMPLATE.read_text(encoding="utf-8")

    bio_html = "\n".join(f"    <p>{esc(p)}</p>" for p in cfg.get("bio", []))

    works = cfg.get("founder", []) + cfg.get("owner_of", [])
    works_html = "\n".join(
        '    <div class="card">\n'
        f'      <h3>{esc(o["name"])}</h3>\n'
        f'      <a href="{esc(o["url"])}" rel="me noopener">{esc(o["url"])}</a>\n'
        "    </div>"
        for o in works
    )

    links_html = "\n".join(
        '    <div class="card">\n'
        f'      <h3>{esc(link["label"])}</h3>\n'
        f'      <p>{esc(link.get("note", ""))}</p>\n'
        f'      <a href="{esc(link["url"])}" rel="me noopener">{esc(link["url"])}</a>\n'
        "    </div>"
        for link in cfg.get("links", [])
    )

    schema_json = json.dumps(schema, ensure_ascii=False, indent=2)

    replacements = {
        "{{NAME_EN}}": esc(cfg["name_en"]),
        "{{NAME_NATIVE}}": esc(cfg.get("name_native", "")),
        "{{JOB_TITLE}}": esc(cfg.get("job_title", "")),
        "{{DESCRIPTION}}": esc(cfg.get("description", "")),
        "{{URL}}": esc(cfg["url"]),
        "{{IMAGE}}": esc(cfg.get("image", "")),
        "{{BIO_HTML}}": bio_html,
        "{{WORKS_HTML}}": works_html,
        "{{LINKS_HTML}}": links_html,
        "{{SCHEMA_JSON}}": schema_json,
    }
    for token, value in replacements.items():
        html = html.replace(token, value)
    return html


def main() -> None:
    config_path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "config.json"
    out_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "output"

    cfg = json.loads(config_path.read_text(encoding="utf-8"))
    schema = build_schema(cfg)

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "person-schema.json").write_text(
        json.dumps(schema, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (out_dir / "hub-page.html").write_text(build_hub_page(cfg, schema), encoding="utf-8")
    print(f"Done: {out_dir / 'person-schema.json'}")
    print(f"Done: {out_dir / 'hub-page.html'}")


if __name__ == "__main__":
    main()
