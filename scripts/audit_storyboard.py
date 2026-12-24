#!/usr/bin/env python3
"""
Ricks Clips Storyboard & Visual Pacing Auditor (Zero-Dependency CLI)
Calibrated on 20 multi-million-view Ricks Clips videos (34,860 frames).

Checks a Markdown storyboard (using the Master Shot Table or '### Beat/Shot' blocks) for:
1. Visual beat count & Average Shot Length (target ASL: 1.50s - 2.65s; corpus median 2.06s)
2. No lazy long holds (flags any individual shot > 3.8s)
3. First-5-second visual hook density (>= 3 distinct beats starting before 5.0s; no static wide landscape at 0.0s)
4. 97.7% Continuous Camera Motion (flags static/tripod shots lacking push/pull/pan/orbit/crane/track/tilt/zoom/POV)
5. Mandatory Act-3 Visual Mode Switch (X-ray cross-section, blueprint, corkboard, skull control room, or tabletop match-dissolve)
6. 'Silent Second Script' density (flip-counters, readable background prop signs, sight gags)
7. Ban on amateur CapCut spin/glitch/bounce presets & verification of 216 WPM / -14 LUFS / 78%-Y 1-3w caption / 0.0s hard-cut spec

Usage:
  python3 scripts/audit_storyboard.py path/to/storyboard.md
  cat storyboard.md | python3 scripts/audit_storyboard.py
  python3 scripts/audit_storyboard.py path/to/storyboard.md --json
"""

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

CAMERA_MOTION_KEYWORDS = re.compile(
    r"\b(?:push[- ]?in|pull[- ]?back|pull[- ]?out|dolly|whip[- ]?pan|pan|tilt|crane|orbit|arc|"
    r"track|tracking|swoop|drop|rise|zoom|follow|drift|glide|pov|fisheye|bullet[- ]?time|rack[- ]?focus)\b",
    re.I,
)

STATIC_BAD_KEYWORDS = re.compile(
    r"\b(?:static shot|locked[- ]off|tripod hold|no camera movement|still image|freeze hold)\b",
    re.I,
)

BAD_TRANSITION_KEYWORDS = re.compile(
    r"\b(?:glitch transition|spin transition|tiktok shake|bounce preset|star wipe|page curl|flashbang shake)\b",
    re.I,
)

ACT3_MODE_KEYWORDS = re.compile(
    r"\b(?:x[- ]?ray|cross[- ]?section|cutaway|blueprint|schematic|corkboard|control room|"
    r"inside[- ]the[- ]skull|tabletop|match[- ]?dissolve|split[- ]?screen|diagram|cad)\b",
    re.I,
)

DIEGETIC_SIGN_KEYWORDS = re.compile(
    r"\b(?:flip[- ]?counter|scoreboard|sign|plaque|poster|banner|chalkboard|calendar|label|"
    r"stamp|stamped|badge|clipboard|newspaper|blueprint|ticker)\b",
    re.I,
)


def parse_beats(md_text: str) -> list[dict]:
    """Parse markdown table rows: | 01 | 0.0-1.4 | ... | or heading blocks."""
    beats = []
    # 1. Try Markdown table rows with time ranges like 0.0-1.4 or 00:00.0–00:01.4
    row_pat = re.compile(
        r"^\|\s*(\d{1,2})\s*\|\s*"
        r"(?:(\d{1,2}):)?(\d{1,2}(?:\.\d+)?)\s*(?:s)?\s*[-–—]\s*(?:(\d{1,2}):)?(\d{1,2}(?:\.\d+)?)\s*(?:s)?\s*\|"
        r"(.+)\|\s*$",
        re.M,
    )
    for m in row_pat.finditer(md_text):
        b_num = int(m.group(1))
        m1 = int(m.group(2) or 0)
        s1 = float(m.group(3))
        m2 = int(m.group(4) or 0)
        s2 = float(m.group(5))
        t0 = round(m1 * 60 + s1, 2)
        t1 = round(m2 * 60 + s2, 2)
        rest_cols = [c.strip() for c in m.group(6).split("|")]
        beats.append({
            "beat": b_num,
            "t0": t0,
            "t1": t1,
            "dur": round(max(0.05, t1 - t0), 2),
            "vo": rest_cols[0] if len(rest_cols) > 0 else "",
            "camera": rest_cols[1] if len(rest_cols) > 1 else "",
            "staging": rest_cols[2] if len(rest_cols) > 2 else "",
            "transition": rest_cols[3] if len(rest_cols) > 3 else "",
            "prompt_sfx": " | ".join(rest_cols[4:]) if len(rest_cols) > 4 else "",
            "raw": m.group(0),
        })

    if beats:
        return beats

    # 2. Fallback: Heading format ### Beat 01 (0.0s - 1.4s)
    hdr_pat = re.compile(
        r"^#{2,4}\s*(?:Beat|Shot)\s*(\d{1,2})[^\n]*?"
        r"(?:(\d{1,2}):)?(\d{1,2}(?:\.\d+)?)\s*s?\s*[-–—]\s*(?:(\d{1,2}):)?(\d{1,2}(?:\.\d+)?)\s*s?.*$"
        r"([\s\S]*?)(?=^#{2,4}\s*(?:Beat|Shot)\s*\d|\Z)",
        re.M | re.I,
    )
    for m in hdr_pat.finditer(md_text):
        b_num = int(m.group(1))
        t0 = round(int(m.group(2) or 0) * 60 + float(m.group(3)), 2)
        t1 = round(int(m.group(4) or 0) * 60 + float(m.group(5)), 2)
        block = m.group(6).strip()
        beats.append({
            "beat": b_num,
            "t0": t0,
            "t1": t1,
            "dur": round(max(0.05, t1 - t0), 2),
            "vo": block,
            "camera": block,
            "staging": block,
            "transition": block,
            "prompt_sfx": block,
            "raw": block,
        })
    return beats


def audit_storyboard(md_text: str) -> dict:
    beats = parse_beats(md_text)
    if not beats:
        return {
            "score": 0,
            "passed": False,
            "issues": ["No timestamped visual beats found. Use the Master Shot Table (`| 01 | 0.0-1.3 | ... |`)."],
            "prescriptions": ["Format every shot in a markdown table with explicit start-end timestamps (`0.0–1.3`)."],
        }

    n_beats = len(beats)
    total_dur = round(beats[-1]["t1"] - beats[0]["t0"], 2)
    durs = [b["dur"] for b in beats]
    asl = round(statistics.mean(durs), 2)
    med_dur = round(statistics.median(durs), 2)
    max_dur = max(durs)
    min_dur = min(durs)

    # Count VO words across beats if VO column is distinct
    vo_words = 0
    for b in beats:
        if b["vo"] != b["raw"]:
            vo_words += len(re.findall(r"[A-Za-z0-9']+", b["vo"]))
    implied_wpm = round(vo_words / total_dur * 60, 1) if total_dur > 0 and vo_words > 20 else None

    shots_in_first_5s = sum(1 for b in beats if b["t0"] < 4.95)
    long_shots = [b["beat"] for b in beats if b["dur"] > 3.8]
    motionless_shots = [
        b["beat"] for b in beats
        if STATIC_BAD_KEYWORDS.search(b["raw"]) or not CAMERA_MOTION_KEYWORDS.search(b["camera"] + " " + b["prompt_sfx"])
    ]
    bad_transitions = BAD_TRANSITION_KEYWORDS.findall(md_text)
    has_act3_switch = bool(ACT3_MODE_KEYWORDS.search(md_text))
    sign_mentions = len(DIEGETIC_SIGN_KEYWORDS.findall(md_text))
    has_zero_sec_cut = bool(re.search(r"0\.0s|hard cut to black|0ms|snap[- ]?cut", md_text, re.I))
    has_caption_spec = bool(re.search(r"78%|1[–-]3 words|pop[- ]?caption|#FFFFFF", md_text, re.I))
    has_style_dna = bool(re.search(r"white spherical|sphere head|rubber[- ]?hose|cel[- ]?shaded", md_text, re.I))

    score = 100
    issues = []
    prescriptions = []

    # 1. Beat Count & ASL Corridor (25 pts)
    if n_beats < 15:
        score -= 20
        issues.append(f"Only {n_beats} visual beats found (20-video corpus range: 16-37 beats; 60s stories need 27-35 beats).")
        prescriptions.append("Slice multi-clause sentences into ~2.0-second visual beats (~6-9 spoken words per shot).")
    if not (1.40 <= asl <= 2.75):
        score -= 15
        issues.append(f"Average Shot Length is {asl}s (corpus mean is 2.13s, median 2.06s; target 1.6s-2.5s).")
        prescriptions.append("Re-time shots so visual framing changes every 1.7-2.4 seconds.")
    if long_shots:
        score -= min(12, 4 * len(long_shots))
        issues.append(f"Shots holding longer than 3.8s detected at Beat(s) {long_shots} (max={max_dur}s).")
        prescriptions.append(f"Split Beat(s) {long_shots} into Setup -> Macro Prop -> Reaction sub-beats.")

    # 2. 5-Second Visual Hook (20 pts)
    if shots_in_first_5s < 3:
        score -= 12
        issues.append(f"Only {shots_in_first_5s} shot(s) in first 5.0 seconds (corpus averages 3.65 shots in 0.0s-5.0s).")
        prescriptions.append("Use the 3-Shot 5-Second Hook: 0.0-1.3s Mid-Verb Prop -> 1.3-2.9s Arena Pullback -> 2.9-4.6s Foil/Scoreboard.")
    b1_text = (beats[0]["camera"] + " " + beats[0]["staging"]).lower()
    if "establishing wide" in b1_text or "wide landscape" in b1_text:
        score -= 10
        issues.append("Beat 01 opens on an establishing wide landscape instead of an immediate foreground mid-verb prop/action.")
        prescriptions.append("Start Beat 01 (0.0s) tight on hands/prop already mid-action; save the wide reveal for Beat 02.")

    # 3. 97.7% Active Camera Motion (15 pts)
    if motionless_shots:
        penalty = min(15, 3 * len(motionless_shots))
        score -= penalty
        issues.append(f"Missing explicit 3D camera movement (or static shot) in Beat(s): {motionless_shots[:8]}.")
        prescriptions.append("Assign an active 3D camera move (push-in, pull-back, crane drop, whip-pan, orbit, tracking, POV) to every beat.")

    # 4. Silent Second Script & Diegetic Typography (15 pts)
    if sign_mentions < 3:
        score -= 10
        issues.append(f"Low diegetic prop/scoreboard density ({sign_mentions} sign/counter cues; aim for >=4 signs, flip-counters, or Easter-egg labels).")
        prescriptions.append("Add mechanical flip-counters ('DAYS SINCE...'), ironic store names, and background historical labels.")

    # 5. Act-3 Visual Mode Switch (15 pts)
    if not has_act3_switch:
        score -= 15
        issues.append("Missing Act-3 Visual Mode Switch (no X-ray cross-section, CAD blueprint, skull control room, or tabletop diagram found).")
        prescriptions.append("Switch visual mode at the Act-3 'You see...' hinge into a 3D cutaway, blue CAD schematic, or macro tabletop demo.")

    # 6. Transitions, Style DNA, WPM & Loop Post Spec (10 pts)
    if bad_transitions:
        score -= 10
        issues.append(f"Banned amateur transition preset(s) detected: {list(set(bad_transitions))}.")
        prescriptions.append("Replace cheesy presets with 4-frame micro-dissolves, hard impact cuts, match-dissolves, or pupil/object portal zooms.")
    if not has_style_dna:
        score -= 5
        issues.append("Missing explicit Rick-Verse Hybrid 2.5D/3D Style DNA (matte #FFFFFF sphere heads + rubber-hose limbs + cel-shaded 3D world).")
    if not has_zero_sec_cut or not has_caption_spec:
        score -= 5
        issues.append("Missing explicit 78%-Y 1-3w white pop-caption spec or 0.0s hard-cut loop specification.")
    if implied_wpm and not (180 <= implied_wpm <= 250):
        score -= 6
        issues.append(f"Implied spoken speed is {implied_wpm} WPM (corpus corridor is 200-233 WPM, mean 216.1 WPM).")
        prescriptions.append("Adjust total timeline duration to match ~216 WPM (3.6 words/second) with zero breath gaps.")

    score = max(0, min(100, score))
    passed = (
        score >= 90
        and n_beats >= 15
        and 1.40 <= asl <= 2.75
        and has_act3_switch
        and not bad_transitions
    )

    return {
        "score": score,
        "passed": passed,
        "telemetry": {
            "total_beats": n_beats,
            "total_duration_sec": total_dur,
            "vo_words_counted": vo_words,
            "implied_wpm": implied_wpm,
            "avg_shot_len_sec": asl,
            "median_shot_len_sec": med_dur,
            "min_max_shot_sec": [min_dur, max_dur],
            "shots_in_first_5s": shots_in_first_5s,
            "motionless_beats": motionless_shots,
            "diegetic_sign_cues": sign_mentions,
            "has_act3_mode_switch": has_act3_switch,
            "has_hybrid_style_dna": has_style_dna,
            "has_0s_loop_cut": has_zero_sec_cut,
        },
        "issues": issues,
        "prescriptions": prescriptions,
    }


def format_report(res: dict) -> str:
    verdict = "PASS (RICKS CLIPS DIRECTOR GRADE)" if res.get("passed") else "NEEDS DIRECTORIAL REVISION"
    lines = [f"Verdict : {verdict}  |  Score: {res['score']}/100"]
    t = res.get("telemetry")
    if t:
        lines.append(
            f"Timing  : {t['total_beats']} beats over {t['total_duration_sec']}s | "
            f"ASL={t['avg_shot_len_sec']}s (median {t['median_shot_len_sec']}s, range {t['min_max_shot_sec']}s) | "
            f"0-5s shots={t['shots_in_first_5s']} | WPM={t['implied_wpm']}"
        )
        lines.append(
            f"Layers  : Motionless beats={len(t['motionless_beats'])} | Sign/counter cues={t['diegetic_sign_cues']} | "
            f"Act-3 X-Ray/Blueprint={t['has_act3_mode_switch']} | Style DNA={t['has_hybrid_style_dna']} | 0.0s Cut={t['has_0s_loop_cut']}"
        )
    if res.get("issues"):
        lines.append("Issues:")
        for i in res["issues"]:
            lines.append(f"  - {i}")
    if res.get("prescriptions"):
        lines.append("Director Fixes:")
        for p in res["prescriptions"]:
            lines.append(f"  * {p}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Ricks Clips visual storyboards against 20-video telemetry.")
    parser.add_argument("input_file", nargs="?", help="Storyboard markdown file (or stdin).")
    parser.add_argument("--json", action="store_true", help="Output JSON.")
    args = parser.parse_args()

    text = Path(args.input_file).read_text(encoding="utf-8") if args.input_file else sys.stdin.read()
    res = audit_storyboard(text)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(format_report(res))
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
