#!/usr/bin/env python3
"""Generate adaptive dark/light SVG cards for TanishkMalik01's GitHub profile."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import subprocess
import urllib.request
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
GITHUB_USER = os.environ.get("GITHUB_PROFILE_USER", "TanishkMalik01")

THEMES = {
    "dark": {
        "bg": "#141210",
        "card": "#1A1613",
        "inset": "#1E1915",
        "border": "#332A22",
        "divider": "#2A221B",
        "grid_dot": "#261F19",
        "pill_bg": "#1E1915",
        "pill_border": "#3B3026",
        "text": "#F6EFE6",
        "text_sub": "#C4B6A6",
        "muted": "#8E8072",
        "accent": "#E59A4C",
        "accent_soft": "#2A2016",
        "accent_text": "#E59A4C",
        "heat": ["#221D18", "#5A391B", "#945721", "#CA7D34", "#F2AD5E"],
        "lang_palette": ["#E59A4C", "#C9724B", "#A89977", "#6F967B", "#8D7366", "#5E554D"],
    },
    "light": {
        "bg": "#FAF7F0",
        "card": "#FFFFFF",
        "inset": "#FFFFFF",
        "border": "#DFD5C4",
        "divider": "#ECE4D6",
        "grid_dot": "#E7DEC9",
        "pill_bg": "#F2EBE0",
        "pill_border": "#DDD1BE",
        "text": "#1C1814",
        "text_sub": "#52483D",
        "muted": "#7D7062",
        "accent": "#9E500A",
        "accent_soft": "#F4E8D7",
        "accent_text": "#9E500A",
        "heat": ["#EFEAE0", "#E8CDA9", "#D39552", "#AE5D14", "#703604"],
        "lang_palette": ["#9E500A", "#B55233", "#7F7356", "#467054", "#6E564B", "#8C8277"],
    },
}

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
          }
        }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        name
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name }
          }
        }
      }
    }
    pullRequests(states: MERGED) {
      totalCount
    }
  }
}
"""

FONT_SANS = "system-ui, -apple-system, 'Segoe UI', sans-serif"
FONT_MONO = "ui-monospace, 'JetBrains Mono', monospace"

LEVEL_INDEX = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}


def fetch_github_stats(login: str) -> dict:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": login}}).encode("utf-8")
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "profile-card-generator",
            },
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if "errors" in data:
            raise RuntimeError(f"GraphQL error: {data['errors']}")
        return data["data"]["user"]

    out = subprocess.check_output(
        ["gh", "api", "graphql", "-f", f"query={GRAPHQL_QUERY}", "-f", f"login={login}"],
        text=True,
    )
    return json.loads(out)["data"]["user"]


def render_pill(x: int, y: int, label: str, t: dict, highlight: bool = False) -> tuple[str, int]:
    width = max(56, len(label) * 7 + 22)
    fill = t["accent_soft"] if highlight else t["pill_bg"]
    stroke = t["accent"] if highlight else t["pill_border"]
    txt_fill = t["accent_text"] if highlight else t["text"]
    svg = (
        f'<rect x="{x}" y="{y}" width="{width}" height="24" rx="6" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
        f'<text x="{x + width / 2:.1f}" y="{y + 16}" text-anchor="middle" '
        f'fill="{txt_fill}" font-family="{FONT_MONO}" font-size="10.5">{escape(label)}</text>'
    )
    return svg, width


def build_hero(t: dict, mode: str, public_repos: int) -> str:
    pills_data = [
        ("Rust 2024", True),
        ("Python · ML", False),
        ("Qt / QML", False),
        ("BlueZ · PipeWire", False),
    ]
    px = 28
    pills_svg = []
    for label, hl in pills_data:
        chunk, w = render_pill(px, 148, label, t, highlight=hl)
        pills_svg.append(chunk)
        px += w + 8

    pattern_id = f"dotgrid-{mode}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="206" viewBox="0 0 920 206" fill="none">
  <defs>
    <pattern id="{pattern_id}" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{t['grid_dot']}"/>
    </pattern>
  </defs>
  <rect x="1" y="1" width="918" height="204" rx="12" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="2" y="40" width="916" height="164" rx="10" fill="url(#{pattern_id})" opacity="0.7"/>
  <line x1="1" y1="40" x2="919" y2="40" stroke="{t['divider']}" stroke-width="1"/>

  <circle cx="28" cy="21" r="4" fill="{t['accent']}"/>
  <text x="42" y="25" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="11" letter-spacing="1.4">TANISHK MALIK // CACHYOS · HYPRLAND · WAYLAND</text>
  <text x="892" y="25" text-anchor="end" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.1">{public_repos} PUBLIC REPOS · OPEN SOURCE</text>

  <text x="28" y="95" fill="{t['text']}" font-family="{FONT_SANS}" font-size="38" font-weight="700" letter-spacing="-1">Tanishk Malik</text>
  <text x="28" y="125" fill="{t['text_sub']}" font-family="{FONT_SANS}" font-size="15.5" font-weight="400">Linux hardware utilities, Wayland desktop shells, and clinical ML.</text>

  {''.join(pills_svg)}

  <rect x="568" y="56" width="324" height="130" rx="9" fill="{t['inset']}" stroke="{t['border']}" stroke-width="1"/>
  <line x1="568" y1="86" x2="892" y2="86" stroke="{t['divider']}" stroke-width="1"/>
  <text x="584" y="75" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="0.9">SESSION // ENVIRONMENT</text>
  <circle cx="854" cy="71" r="3" fill="{t['border']}"/>
  <circle cx="866" cy="71" r="3" fill="{t['border']}"/>
  <circle cx="878" cy="71" r="3" fill="{t['accent']}"/>

  <text x="584" y="109" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="11">system</text>
  <text x="658" y="109" fill="{t['text']}" font-family="{FONT_MONO}" font-size="11">CachyOS · Wayland</text>

  <text x="584" y="130" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="11">desktop</text>
  <text x="658" y="130" fill="{t['accent_text']}" font-family="{FONT_MONO}" font-size="11">Hyprland + Quickshell</text>

  <text x="584" y="151" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="11">theming</text>
  <text x="658" y="151" fill="{t['text']}" font-family="{FONT_MONO}" font-size="11">Matugen · GTK · KDE · Zen</text>

  <text x="584" y="172" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="11">building</text>
  <text x="658" y="172" fill="{t['text']}" font-family="{FONT_MONO}" font-size="11">RFCOMM · XAI · Rust CLI</text>
</svg>
"""


def build_telemetry(t: dict, user: dict) -> str:
    calendar = user["contributionsCollection"]["contributionCalendar"]
    total_contribs = int(calendar["totalContributions"])
    weeks = calendar["weeks"][-24:]  # recent 24 weeks fit crisply

    # Count last 30 days and active commit days
    all_days = [d for w in calendar["weeks"] for d in w["contributionDays"]]
    recent_30 = sum(d["contributionCount"] for d in all_days[-30:])
    active_days = sum(1 for d in all_days if d["contributionCount"] > 0)
    public_repos = int(user["repositories"]["totalCount"])
    merged_prs = int(user["pullRequests"]["totalCount"])

    heat_cells = []
    start_x, start_y = 28, 54
    cell, gap = 14, 4
    for wi, week in enumerate(weeks):
        for di, day in enumerate(week["contributionDays"]):
            lvl = LEVEL_INDEX.get(day["contributionLevel"], 0)
            cx = start_x + wi * (cell + gap)
            cy = start_y + di * (cell + gap)
            heat_cells.append(
                f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" rx="3" fill="{t["heat"][lvl]}"/>'
            )

    legend_boxes = []
    lx = 374
    for color in t["heat"]:
        legend_boxes.append(f'<rect x="{lx}" y="187" width="10" height="10" rx="2" fill="{color}"/>')
        lx += 13

    # Language totals across owned non-fork public repositories
    lang_bytes: dict[str, int] = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            lang_bytes[name] = lang_bytes.get(name, 0) + int(edge["size"])

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)
    top_langs = sorted_langs[:5]
    other_bytes = sum(v for _, v in sorted_langs[5:])
    if other_bytes > 0:
        top_langs.append(("Other", other_bytes))

    # Stacked horizontal language bar
    bar_x, bar_y, bar_w, bar_h = 524, 58, 368, 10
    clip_id = f"barclip-{t['bg'][1:]}"
    bar_rects = []
    cur_x = float(bar_x)
    for idx, (lang, sz) in enumerate(top_langs):
        seg_w = max(4.0, (sz / total_bytes) * bar_w)
        if idx == len(top_langs) - 1:
            seg_w = max(0.0, (bar_x + bar_w) - cur_x)
        color = t["lang_palette"][idx % len(t["lang_palette"])]
        bar_rects.append(
            f'<rect x="{cur_x:.2f}" y="{bar_y}" width="{seg_w:.2f}" height="{bar_h}" fill="{color}"/>'
        )
        cur_x += seg_w

    # 2-column legend for languages
    legend_rows = []
    for idx, (lang, sz) in enumerate(top_langs):
        pct = (sz / total_bytes) * 100.0
        col = idx % 2
        row = idx // 2
        rx = 524 + col * 190
        ry = 94 + row * 28
        color = t["lang_palette"][idx % len(t["lang_palette"])]
        legend_rows.append(
            f'<rect x="{rx}" y="{ry - 9}" width="10" height="10" rx="2.5" fill="{color}"/>'
            f'<text x="{rx + 18}" y="{ry}" fill="{t["text"]}" font-family="{FONT_SANS}" font-size="12" font-weight="500">{escape(lang)}</text>'
            f'<text x="{rx + 172}" y="{ry}" text-anchor="end" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="11">{pct:.1f}%</text>'
        )

    today_str = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="214" viewBox="0 0 920 214" fill="none">
  <defs>
    <clipPath id="{clip_id}">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5"/>
    </clipPath>
  </defs>
  <rect x="1" y="1" width="918" height="212" rx="12" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <line x1="494" y1="20" x2="494" y2="194" stroke="{t['divider']}" stroke-width="1"/>

  <text x="28" y="34" fill="{t['accent_text']}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.2">GITHUB ACTIVITY // LAST 24 WEEKS</text>
  <text x="466" y="34" text-anchor="end" fill="{t['text']}" font-family="{FONT_MONO}" font-size="11">{total_contribs} contribs (1y)</text>

  {''.join(heat_cells)}

  <text x="28" y="196" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10.5">30d: <tspan fill="{t['text']}">{recent_30}</tspan> · active days: <tspan fill="{t['text']}">{active_days}</tspan> · merged PRs: <tspan fill="{t['text']}">{merged_prs}</tspan></text>
  <text x="366" y="196" text-anchor="end" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10">Less</text>
  {''.join(legend_boxes)}
  <text x="444" y="196" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10">More</text>

  <text x="524" y="34" fill="{t['accent_text']}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.2">CODEBASE MIX // {public_repos} OWNED REPOS</text>
  <g clip-path="url(#{clip_id})">
    {''.join(bar_rects)}
  </g>

  {''.join(legend_rows)}

  <text x="524" y="196" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10">Auto-synced via GitHub Actions · {today_str} UTC</text>
</svg>
"""


def build_project_card(
    t: dict,
    index: str,
    category: str,
    badge: str,
    title: str,
    line1: str,
    line2: str,
    spec: str,
    pills: list[str],
    cta: str,
) -> str:
    px = 24
    pills_svg = []
    for idx, label in enumerate(pills):
        chunk, w = render_pill(px, 146, label, t, highlight=(idx == 0))
        pills_svg.append(chunk)
        px += w + 7

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="452" height="190" viewBox="0 0 452 190" fill="none">
  <rect x="1" y="1" width="450" height="188" rx="11" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <line x1="1" y1="36" x2="451" y2="36" stroke="{t['divider']}" stroke-width="1"/>

  <text x="24" y="23" fill="{t['accent_text']}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.1">{escape(index)} // {escape(category)}</text>
  <rect x="374" y="9" width="54" height="18" rx="4" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1"/>
  <text x="401" y="21.5" text-anchor="middle" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="9.5">{escape(badge)}</text>

  <text x="24" y="68" fill="{t['text']}" font-family="{FONT_SANS}" font-size="20" font-weight="700" letter-spacing="-0.4">{escape(title)}</text>
  <text x="24" y="92" fill="{t['text_sub']}" font-family="{FONT_SANS}" font-size="13">{escape(line1)}</text>
  <text x="24" y="110" fill="{t['text_sub']}" font-family="{FONT_SANS}" font-size="13">{escape(line2)}</text>

  <text x="24" y="132" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10.5">{escape(spec)}</text>

  {''.join(pills_svg)}
  <text x="428" y="162" text-anchor="end" fill="{t['accent_text']}" font-family="{FONT_MONO}" font-size="10.5">{escape(cta)}</text>
</svg>
"""


def build_workstation(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="110" viewBox="0 0 920 110" fill="none">
  <rect x="1" y="1" width="918" height="108" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <line x1="230" y1="16" x2="230" y2="94" stroke="{t['divider']}" stroke-width="1"/>
  <line x1="460" y1="16" x2="460" y2="94" stroke="{t['divider']}" stroke-width="1"/>
  <line x1="690" y1="16" x2="690" y2="94" stroke="{t['divider']}" stroke-width="1"/>

  <text x="24" y="34" fill="{t['accent_text']}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.2">01 // COMPOSITOR</text>
  <text x="24" y="59" fill="{t['text']}" font-family="{FONT_SANS}" font-size="15.5" font-weight="600">Hyprland + Quickshell</text>
  <text x="24" y="81" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10.5">QML · Wayland · Desktop UI</text>

  <text x="254" y="34" fill="{t['accent_text']}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.2">02 // AUDIO &amp; BT</text>
  <text x="254" y="59" fill="{t['text']}" font-family="{FONT_SANS}" font-size="15.5" font-weight="600">BlueZ 5 + PipeWire</text>
  <text x="254" y="81" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10.5">RFCOMM · L2CAP SDP · pactl</text>

  <text x="484" y="34" fill="{t['accent_text']}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.2">03 // ML &amp; XAI</text>
  <text x="484" y="59" fill="{t['text']}" font-family="{FONT_SANS}" font-size="15.5" font-weight="600">XGBoost + SHAP</text>
  <text x="484" y="81" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10.5">5hmC · LASSO · Streamlit</text>

  <text x="714" y="34" fill="{t['accent_text']}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.2">04 // TOOLCHAIN</text>
  <text x="714" y="59" fill="{t['text']}" font-family="{FONT_SANS}" font-size="15.5" font-weight="600">Rust + Matugen</text>
  <text x="714" y="81" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10.5">Cargo · VSCodium · Kitty</text>
</svg>
"""


PROJECTS = [
    (
        "proj-buds",
        "01",
        "HARDWARE · AUDIO",
        "MIT",
        "OnePlus-Buds-Linux",
        "Clean-room Bluetooth RFCOMM control studio,",
        "CLI, and PipeWire per-app stereo ear splitter.",
        "L2CAP SDP · 0xAA LEB128 · Three.js 3D",
        ["Python", "PipeWire", "Three.js"],
        "Repo + 3D ↗",
    ),
    (
        "proj-cfdna",
        "02",
        "CLINICAL ML · XAI",
        "MIT",
        "cfdna-cancer-detection",
        "Multi-cancer liquid biopsy screening and 5-class",
        "Tissue-of-Origin model on plasma cfDNA 5hmC.",
        "GEO GSE89570 · L1 LASSO · SHAP Plots",
        ["XGBoost", "SHAP", "Streamlit"],
        "Explore ↗",
    ),
    (
        "proj-rust",
        "03",
        "SYSTEMS · RUST 2024",
        "CLI",
        "rust-todo & Rustlings",
        "JSON-backed CLI task runner alongside worked",
        "Rust ownership, traits, and concurrency tracks.",
        "clap · serde_json · anyhow · todos.json",
        ["Rust 2024", "clap", "serde"],
        "View Rust ↗",
    ),
    (
        "proj-desktop",
        "04",
        "WAYLAND · QUICKSHELL",
        "PR #193",
        "ii-presets & ii-p3drovfx",
        "Material 3 presets (Olive, Nokia, Batman),",
        "Matugen app theming, and GPU render-loop fixes.",
        "GTK · KDE · VSCodium · Vesktop · Zen",
        ["QML", "Hyprland", "Matugen"],
        "Presets ↗",
    ),
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--telemetry-only", action="store_true")
    args = parser.parse_args()

    ASSETS.mkdir(parents=True, exist_ok=True)
    user = fetch_github_stats(GITHUB_USER)
    public_repos = int(user["repositories"]["totalCount"])

    for mode, theme in THEMES.items():
        (ASSETS / f"telemetry-{mode}.svg").write_text(build_telemetry(theme, user), encoding="utf-8")
        if args.telemetry_only:
            continue
        (ASSETS / f"hero-{mode}.svg").write_text(build_hero(theme, mode, public_repos), encoding="utf-8")
        (ASSETS / f"workstation-{mode}.svg").write_text(build_workstation(theme), encoding="utf-8")
        for slug, idx, cat, badge, title, l1, l2, spec, pills, cta in PROJECTS:
            (ASSETS / f"{slug}-{mode}.svg").write_text(
                build_project_card(theme, idx, cat, badge, title, l1, l2, spec, pills, cta),
                encoding="utf-8",
            )


if __name__ == "__main__":
    main()
