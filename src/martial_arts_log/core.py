"""Martial arts training log core: weekly block allocation by style, belt,
session length and sparring share, with load and readiness estimates."""
import math

STYLES = ("karate", "taekwondo", "kung_fu", "capoeira", "aikido")

# (key, base share of a session) — sparring share is set by the user and
# capped for beginners; the rest is renormalised to the session length.
BLOCKS = [
    ("blk_warmup", 12),
    ("blk_basics", 22),
    ("blk_forms", 16),
    ("blk_combinations", 18),
    ("blk_footwork", 10),
    ("blk_conditioning", 10),
    ("blk_flexibility", 7),
    ("blk_breathing", 5),
]

STYLE_TECHNIQUES = {
    "karate": ["tech_front_kick", "tech_punch_combo", "tech_block_counter"],
    "taekwondo": ["tech_roundhouse", "tech_side_kick", "tech_footwork_ladder"],
    "kung_fu": ["tech_stance_work", "tech_palm_strike", "tech_form_practice"],
    "capoeira": ["tech_ginga", "tech_au", "tech_kick_flow"],
    "aikido": ["tech_ukemi", "tech_wrist_lock", "tech_blending"],
}


def _clamp(v, lo, hi):
    try:
        v = float(v)
    except (TypeError, ValueError):
        v = lo
    return max(lo, min(hi, v))


def demo_input():
    return {"style": "karate", "sessions_per_week": 3, "minutes": 75,
            "belt_level": 2, "sparring_pct": 15}


def extreme_input():
    return {"style": "nope", "sessions_per_week": 99, "minutes": 9999,
            "belt_level": 99, "sparring_pct": 999}


def analyze(data):
    data = data or {}
    style = data.get("style") if data.get("style") in STYLES else "karate"
    sessions = int(_clamp(data.get("sessions_per_week", 3), 1, 7))
    minutes = int(_clamp(data.get("minutes", 60), 20, 180))
    belt = int(_clamp(data.get("belt_level", 1), 1, 5))
    sparring_cap = 10 if belt <= 1 else 25 if belt == 2 else 40
    sparring_pct = int(_clamp(data.get("sparring_pct", 10), 0, sparring_cap))

    sparring_min = round(minutes * sparring_pct / 100)
    rest = minutes - sparring_min
    total_share = sum(s for _, s in BLOCKS)
    # Largest-remainder allocation so blocks sum exactly to the session.
    raw = [(k, rest * s / total_share) for k, s in BLOCKS]
    alloc = {k: int(math.floor(v)) for k, v in raw}
    leftover = rest - sum(alloc.values())
    for k, _ in sorted(raw, key=lambda kv: kv[1] - math.floor(kv[1]), reverse=True)[:leftover]:
        alloc[k] += 1

    rows = [{"k": k, "v": f"{alloc[k]} min"} for k, _ in BLOCKS]
    if sparring_min > 0:
        rows.insert(6, {"k": "blk_sparring", "v": f"{sparring_min} min"})
    for tech in STYLE_TECHNIQUES[style]:
        rows.append({"k": tech, "v": f"{max(3, alloc['blk_basics'] // 3)} min"})
    hero = [alloc[k] for k, _ in BLOCKS]
    if sparring_min > 0:
        hero.insert(6, sparring_min)
    hero += [max(3, alloc["blk_basics"] // 3)] * len(STYLE_TECHNIQUES[style])

    weekly = sessions * minutes
    rounds = sessions * max(1, (alloc["blk_combinations"] + sparring_min) // 3)
    intensity = 0.7 + belt * 0.12 + sparring_pct / 100
    load = min(100, round(weekly / 6 * intensity))
    readiness = min(95, round(sessions * 11 + minutes / 4 + belt * 5))
    notes = ["note_instructor", "note_rest"]
    if sparring_min > 0:
        notes.append("note_gear")
    if belt <= 1 and sparring_pct >= sparring_cap:
        notes.append("note_sparring_cap")
    if sessions >= 6:
        notes.append("note_overload")
    return {
        "metrics": [
            {"k": "weekly_minutes", "v": str(weekly)},
            {"k": "rounds", "v": str(rounds)},
            {"k": "load_score", "v": f"{load}/100"},
            {"k": "readiness", "v": f"{readiness}%"},
        ],
        "rows": rows,
        "notes": notes,
        "hero": {"values": hero, "labels": [r["k"] for r in rows]},
        "style": style,
    }


def chart_svg():
    """Deterministic dojo-mat grid chart of the demo blocks."""
    r = analyze(demo_input())
    vals = r["hero"]["values"]
    mx = max(vals) if vals else 1
    sub = " · ".join(f"{m['k']} {m['v']}" for m in r["metrics"])
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 420">'
             f'<rect width="760" height="420" rx="24" fill="#06141a"/>'
             f'<text x="36" y="52" font-family="sans-serif" font-size="26" font-weight="700" fill="#ecfeff">ARA 1758 — Martial Arts Training Log</text>'
             f'<text x="36" y="90" font-family="sans-serif" font-size="16" fill="#9fc6d4">{sub}</text>']
    cols = 3
    cw, ch = 216, 78
    for i, v in enumerate(vals):
        x = 52 + (i % cols) * (cw + 14)
        y = 120 + (i // cols) * (ch + 14)
        op = 0.25 + 0.7 * v / mx
        parts.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="#22d3ee" fill-opacity="{op:.2f}" stroke="#22d3ee" stroke-width="2"/>')
        parts.append(f'<text x="{x + cw // 2}" y="{y + ch // 2 + 8}" font-family="sans-serif" font-size="24" font-weight="700" fill="#ecfeff" text-anchor="middle">{v} min</text>')
    parts.append(f'<text x="36" y="392" font-family="sans-serif" font-size="15" fill="#9fc6d4">cell = training block minutes · sparring capped by belt</text></svg>')
    return "".join(parts) + "\n"
