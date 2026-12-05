#!/usr/bin/env python3
"""Generate assets/commit-pulse.svg from the user's real GitHub contributions."""

from __future__ import annotations

import datetime as dt
import json
import math
import os
import urllib.request
from pathlib import Path

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          firstDay
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
"""

PALETTE = [
    (66, 133, 244),   # #4285F4
    (36, 193, 224),   # #24C1E0
    (52, 168, 83),    # #34A853
    (251, 188, 4),    # #FBBC04
    (234, 67, 53),    # #EA4335
    (161, 66, 244),   # #A142F4
]

RAINBOW_STOPS = [
    ("0%", "#4285F4"),
    ("8.3%", "#24C1E0"),
    ("16.7%", "#34A853"),
    ("25.0%", "#FBBC04"),
    ("33.3%", "#EA4335"),
    ("41.7%", "#A142F4"),
    ("50.0%", "#4285F4"),
    ("58.3%", "#24C1E0"),
    ("66.7%", "#34A853"),
    ("75.0%", "#FBBC04"),
    ("83.3%", "#EA4335"),
    ("91.7%", "#A142F4"),
    ("100.0%", "#4285F4"),
]


def fetch_calendar(username: str, token: str) -> dict:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "code-xi-commit-pulse",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    if body.get("errors"):
        raise RuntimeError(f"GitHub GraphQL error: {body['errors']}")
    return body["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def interp_color(t: float) -> str:
    seg = t * (len(PALETTE) - 1)
    idx = min(int(seg), len(PALETTE) - 2)
    frac = seg - idx
    c1, c2 = PALETTE[idx], PALETTE[idx + 1]
    r = round(c1[0] + (c2[0] - c1[0]) * frac)
    g = round(c1[1] + (c2[1] - c1[1]) * frac)
    b = round(c1[2] + (c2[2] - c1[2]) * frac)
    return f"#{r:02X}{g:02X}{b:02X}"


def fmt_date(iso_date: str) -> str:
    return dt.date.fromisoformat(iso_date).strftime("%b %d")


def sliding_rainbow_var(gid: str, period: int, dur: str, stops_x1: list[int], kt: str, ks: str) -> str:
    stops_xml = "\n      ".join(f'<stop offset="{off}" stop-color="{col}"/>' for off, col in RAINBOW_STOPS)
    x1_vals = ";".join(str(v) for v in stops_x1)
    x2_vals = ";".join(str(v + 2 * period) for v in stops_x1)
    return (
        f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" '
        f'x1="{stops_x1[0]}" y1="0" x2="{stops_x1[0] + 2 * period}" y2="0">\n'
        f"      {stops_xml}\n"
        f'      <animate attributeName="x1" values="{x1_vals}" dur="{dur}" calcMode="spline" '
        f'keyTimes="{kt}" keySplines="{ks}" repeatCount="indefinite"/>\n'
        f'      <animate attributeName="x2" values="{x2_vals}" dur="{dur}" calcMode="spline" '
        f'keyTimes="{kt}" keySplines="{ks}" repeatCount="indefinite"/>\n'
        f"    </linearGradient>"
    )


def render_svg(calendar: dict) -> str:
    weeks = calendar["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    total_commits = calendar["totalContributions"]
    active_days = sum(1 for d in days if d["contributionCount"] > 0)
    max_day = max((d["contributionCount"] for d in days), default=0)
    max_week = max((sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks), default=0)

    last60 = days[-60:]
    dates = [d["date"] for d in last60]
    counts = [d["contributionCount"] for d in last60]
    n = len(counts)

    ema = []
    val = 0.0
    for c in counts:
        val = 0.30 * math.sqrt(c) + 0.70 * val
        ema.append(val)

    max_ema = max(ema) if max(ema) > 0 else 1.0
    max_sqrt = math.sqrt(max(counts)) if max(counts) > 0 else 1.0

    x0, x1 = 44.0, 796.0
    y_top, y_base = 66.0, 186.0
    h = y_base - y_top
    dx = (x1 - x0) / max(1, n - 1)

    pts = []
    bars = []
    for i, (c, e) in enumerate(zip(counts, ema)):
        x = x0 + i * dx
        y = y_base - (e / max_ema) * (h * 0.88)
        pts.append((round(x, 1), round(y, 1)))
        if c > 0:
            bh = max(4.0, (math.sqrt(c) / max_sqrt) * (h * 0.90))
            by = y_base - bh
            col = interp_color(i / max(1, n - 1))
            op = 0.32 if c >= 30 else 0.22 if c >= 10 else 0.14
            bars.append((round(x - 4.0, 1), round(by, 1), 8.0, round(bh, 1), col, op))

    def clamp_y(y_val: float) -> float:
        return round(min(y_base, max(y_top, y_val)), 1)

    spline_d = f"M {pts[0][0]},{pts[0][1]}"
    for i in range(n - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[i + 2] if i + 2 < n else pts[i + 1]
        c1x = round(p1[0] + (p2[0] - p0[0]) / 6.0, 1)
        c1y = clamp_y(p1[1] + (p2[1] - p0[1]) / 6.0)
        c2x = round(p2[0] - (p3[0] - p1[0]) / 6.0, 1)
        c2y = clamp_y(p2[1] - (p3[1] - p1[1]) / 6.0)
        spline_d += f" C {c1x},{c1y} {c2x},{c2y} {p2[0]},{p2[1]}"
    area_d = spline_d + f" L {pts[-1][0]},{y_base} L {pts[0][0]},{y_base} Z"

    bar_rects = "\n    ".join(
        f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="2.5" fill="{col}" opacity="{op}"/>'
        for bx, by, bw, bh, col, op in bars
    )

    # Top-2 peaks separated by >= 10 days so badges never collide
    peak_markup = []
    if n > 0 and max(counts) > 0:
        p1_idx = max(range(n), key=lambda i: counts[i])
        p2_candidates = [i for i in range(n) if abs(i - p1_idx) >= 10 and counts[i] > 0]
        p2_idx = max(p2_candidates, key=lambda i: counts[i]) if p2_candidates else None

        peaks = [(p1_idx, "#A142F4", "#7B1FA2", "0s")]
        if p2_idx is not None:
            peaks.append((p2_idx, "#4285F4", "#1A73E8", "1.2s"))

        for idx, stroke_col, text_col, beg in peaks:
            px, py = pts[idx]
            pill_cx = max(80.0, min(760.0, px))
            pill_y = max(48.0, min(y_base - 30.0, py - 30.0))
            label = f"{counts[idx]} · {fmt_date(dates[idx])}"
            peak_markup.append(
                f'  <circle cx="{px}" cy="{py}" r="8" fill="none" stroke="{stroke_col}" stroke-width="1.4" opacity="0.65">\n'
                f'    <animate attributeName="r" values="4;13;4" dur="2.4s" begin="{beg}" repeatCount="indefinite"/>\n'
                f'    <animate attributeName="opacity" values="0.85;0;0.85" dur="2.4s" begin="{beg}" repeatCount="indefinite"/>\n'
                f"  </circle>\n"
                f'  <circle cx="{px}" cy="{py}" r="3.6" fill="{text_col}"/>\n'
                f'  <rect x="{round(pill_cx - 36.0, 1)}" y="{round(pill_y, 1)}" width="72" height="19" rx="6" fill="#FFFFFF" stroke="{stroke_col}"/>\n'
                f'  <text x="{round(pill_cx, 1)}" y="{round(pill_y + 13.0, 1)}" text-anchor="middle" '
                f'font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10" font-weight="700" fill="{text_col}">{label}</text>'
            )

    tick_indices = [0, round((n - 1) / 3), round(2 * (n - 1) / 3), n - 1]
    ticks_xml = []
    for pos, tidx in enumerate(tick_indices):
        tx = pts[tidx][0]
        anchor = "start" if pos == 0 else "end" if pos == len(tick_indices) - 1 else "middle"
        ticks_xml.append(
            f'  <text x="{tx}" y="208" text-anchor="{anchor}" '
            f'font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10" fill="#5F6368">{fmt_date(dates[tidx])}</text>'
        )

    gradient = sliding_rainbow_var(
        "pulse-rainbow-wide",
        840,
        "6.6s",
        [-840, -480, -180, 0],
        "0;0.38;0.74;1",
        "0.45 0.05 0.25 0.98;0.55 0.08 0.35 0.95;0.35 0.05 0.65 0.95",
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 232" role="img" aria-label="Commit Pulse 60-Day Momentum">
  <defs>
    {gradient}
    <linearGradient id="pulse-fade-mask-g" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.01"/>
    </linearGradient>
    <mask id="pulse-area-mask">
      <rect x="40" y="54" width="760" height="134" fill="url(#pulse-fade-mask-g)"/>
    </mask>
    <linearGradient id="pulse-scan" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#4285F4" stop-opacity="0"/>
      <stop offset="50%" stop-color="#24C1E0" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#A142F4" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="pulse-cardclip">
      <rect x="1" y="1" width="838" height="230" rx="20"/>
    </clipPath>
    <clipPath id="pulse-plotclip">
      <rect x="40" y="54" width="760" height="134" rx="4"/>
    </clipPath>
  </defs>

  <rect x="1" y="1" width="838" height="230" rx="20" fill="#FFFFFF" stroke="#E8EAED"/>
  <g clip-path="url(#pulse-cardclip)">
    <rect x="1" y="1" width="838" height="2.5" fill="url(#pulse-rainbow-wide)"/>
  </g>

  <g transform="translate(31, 30)">
    <path d="M 0,-7 Q 0,0 7,0 Q 0,0 0,7 Q 0,0 -7,0 Q 0,0 0,-7 Z" fill="url(#pulse-rainbow-wide)"/>
  </g>
  <text x="45" y="34.5" font-family="&quot;Google Sans&quot;, &quot;Product Sans&quot;, -apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, sans-serif" font-size="13" font-weight="700" fill="#202124">Commit Pulse · 60-Day Momentum</text>
  <text x="814" y="34" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" fill="#5F6368">{total_commits} COMMITS / YR · {active_days} ACTIVE DAYS · PEAK {max_day}/DAY · MAX WK {max_week}</text>

  <line x1="40" y1="80" x2="800" y2="80" stroke="#F1F3F4" stroke-dasharray="3 4"/>
  <line x1="40" y1="115" x2="800" y2="115" stroke="#F1F3F4" stroke-dasharray="3 4"/>
  <line x1="40" y1="150" x2="800" y2="150" stroke="#F1F3F4" stroke-dasharray="3 4"/>
  <line x1="40" y1="186" x2="800" y2="186" stroke="#DADCE0"/>

  <g clip-path="url(#pulse-plotclip)">
    <rect x="-110" y="54" width="110" height="134" fill="url(#pulse-scan)">
      <animate attributeName="x" values="-110;840" dur="6.0s" calcMode="spline" keyTimes="0;1" keySplines="0.45 0.05 0.55 0.95" repeatCount="indefinite"/>
    </rect>
    {bar_rects}
    <path d="{area_d}" fill="url(#pulse-rainbow-wide)" mask="url(#pulse-area-mask)"/>
    <path id="pulse-spline" d="{spline_d}" fill="none" stroke="url(#pulse-rainbow-wide)" stroke-width="3.2" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400">
      <animate attributeName="stroke-dashoffset" from="1400" to="0" dur="1.8s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.2 0.8 0.2 1"/>
    </path>
    <circle r="4.5" fill="#FFFFFF" stroke="url(#pulse-rainbow-wide)" stroke-width="2.4">
      <animateMotion dur="5.4s" calcMode="spline" keyPoints="0;0.45;0.82;1" keyTimes="0;0.4;0.75;1" keySplines="0.35 0.05 0.25 0.98;0.55 0.05 0.25 0.98;0.3 0.05 0.6 1" repeatCount="indefinite" path="{spline_d}"/>
    </circle>
  </g>

{chr(10).join(peak_markup)}

{chr(10).join(ticks_xml)}
</svg>
'''


def main() -> None:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("GITHUB_TOKEN environment variable is required")
    username = os.environ.get("GITHUB_USERNAME", "2422725977")
    calendar = fetch_calendar(username, token)
    svg = render_svg(calendar)
    out_path = Path(__file__).resolve().parent.parent / "assets" / "commit-pulse.svg"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(svg, encoding="utf-8")
    print(f"Wrote {out_path} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
