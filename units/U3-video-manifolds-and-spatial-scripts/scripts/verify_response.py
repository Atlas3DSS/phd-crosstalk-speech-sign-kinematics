#!/usr/bin/env python3
"""Deterministic S=0 verifier for a single Track C Speech/Sign/Kinematics crosstalk unit (SSK-001..SSK-004)."""
from __future__ import annotations
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FORBIDDEN_TOKEN_SHA256_16 = {
    "24b534982b90c6f3",
    "5446380a7df92be0",
    "a8824e7688d77859",
    "9a0a306be64d36fe",
    "a527c85c5106636b",
    "8381d59624505832",
    "2469f2f2b5a2ef40",
    "d38a40dd8da33230",
    "a21e11cf2428fc72",
    "b62f580747d996e4",
    "76e6619a91dfdb56",
    "6c75189518f5fd03",
    "7a36bf07519a2319",
    "2c7a92cb7e394033",
    "43c46b9167528623",
    "25fcc7018bc44681",
    "6761bca9dc5f3303",
    "ef77165974a42e40",
    "5bfd8eeac26f2ee9",
}
FORBIDDEN_PREFIX_LENS = (5, 11, 12, 13, 15, 16, 24)
FORBIDDEN_PATTERNS = [
    r"(?<![A-Za-z0-9.-])/home/[a-zA-Z0-9._-]+",
    r"(?<![A-Za-z0-9.-])/Users/[a-zA-Z0-9._-]+",
    r"C:\\Users\\[a-zA-Z0-9._-]+",
    r"\bslp-auslan-voice\b",
]
FORBIDDEN_STYLE = [
    r"\brock-solid\b",
    r"\btrivially\b",
    r"This isn't .+ — it's ",
    r"And here's the kicker:",
    r"Sounds obvious, right\?",
    r"\bwalk(?:ing|ed|s)?\s+(?:the\s+|our\s+)?(?:4|four\s+)?dogs?\b",
    r"\b(?:4|four|two|three|cross)[\s-]+dogs?\b",
]
EXPECTED_M97 = (
    "We stress-test contemporary systems directly. We learn from the past. We thank the present. "
    "And we break apparent compactness upon surviving foundational theorems."
)

def word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9_'-]+", text))

def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def extract_numeric_tokens(s: str) -> list[str]:
    clean = s.replace("`", "").replace("–", "-")
    return [
        re.sub(r"\s+", " ", m.group(0).strip())
        for m in re.finditer(
            r"(?:<=|>=|<|>|\+-)?\s*-?\d+(?:,\d{3})*(?:\.\d+)?(?:\s*(?:%|(?:pp|ms|s|x|KB|MB|Hz|bpw|fps|bits|clicks|nats)\b))?",
            clean,
        )
        if m.group(0).strip()
    ]

def normalize_gate_text(s: str) -> str:
    t = s.replace("`", "").replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", " ", t).strip()

def check_gfm_tables(p: Path, text: str, errors: list[str]) -> None:
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and lines[i].rstrip().endswith("|"):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith("|") and lines[j].rstrip().endswith("|"):
                j += 1
            block = lines[i:j]
            if len(block) >= 2 and re.match(r"^\s*\|[\s:\-\|]+\|\s*$", block[1]):
                ncols = len(block[0].strip().strip("|").split("|"))
                for off, row in enumerate(block):
                    rc = len(row.strip().strip("|").split("|"))
                    if rc != ncols:
                        errors.append(f"GFM_COLUMN_MISMATCH in {p.relative_to(ROOT)}:{i+off+1}: got {rc}, expected {ncols}")
            i = j
        else:
            i += 1

def main() -> int:
    write_sums = "--write-sums" in sys.argv
    errors: list[str] = []

    req_files = ["README.md", "ACKNOWLEDGEMENTS.md", "LICENSE", "digest.json", "leaves/RIDGE_HOLE_SUPPORT_MASK.json"]
    for rf in req_files:
        if not (ROOT / rf).is_file():
            errors.append(f"MISSING_REQUIRED: {rf}")
    if errors:
        print("VERIFY_RESPONSE: FAIL\n  - " + "\n  - ".join(errors))
        return 1

    # Zero third-party PDFs redistributed (case-insensitive extension OR %PDF- magic bytes)
    for p in ROOT.rglob("*"):
        if not p.is_file() or "__pycache__" in p.parts:
            continue
        if p.suffix.lower() == ".pdf" or p.read_bytes()[:5] == b"%PDF-":
            errors.append(f"THIRD_PARTY_PDF_REDISTRIBUTED: {p.relative_to(ROOT)}")

    digest = json.loads((ROOT / "digest.json").read_text(encoding="utf-8"))
    if digest.get("certifies_zero_unknowns") is not False:
        errors.append("digest.json certifies_zero_unknowns must be false")
    if not str(digest.get("what_we_cannot_say", "")).strip():
        errors.append("digest.json missing what_we_cannot_say")

    # Essays & layers
    essays = digest.get("essays") or []
    layers = digest.get("layers") or []
    if len(essays) != 4:
        errors.append(f"EXPECTED_4_ESSAYS: got {len(essays)}")
    if len(layers) != 6:
        errors.append(f"EXPECTED_6_LAYERS: got {len(layers)}")
    if len({e.get("path") for e in essays}) != len(essays):
        errors.append("DUPLICATE_ESSAY_PATH")
    if len({l.get("path") for l in layers}) != len(layers):
        errors.append("DUPLICATE_LAYER_PATH")
    if [l.get("level") for l in layers] != ["L0", "L1", "L2", "L3", "L4", "L5"]:
        errors.append(f"LAYER_LEVEL_ORDER_INVALID: {[l.get('level') for l in layers]}")
    for l in layers:
        lv = str(l.get("level") or "")
        lp_s = str(l.get("path") or "")
        if not Path(lp_s).name.startswith(f"{lv}_"):
            errors.append(f"LAYER_PATH_LEVEL_MISMATCH: {lv} -> {lp_s}")

    # Validate essays ATTN strips and word caps
    essay4_text = ""
    for e in essays:
        ep = ROOT / e["path"]
        if not ep.is_file():
            errors.append(f"MISSING_ESSAY: {e['path']}")
            continue
        txt = ep.read_text(encoding="utf-8")
        if e.get("id") == "ESSAY_IV":
            essay4_text = txt
        wc = word_count(txt)
        if wc > 1500:
            errors.append(f"ESSAY_WORD_CAP_EXCEEDED: {e['path']} ({wc} > 1500)")
        m = re.search(r"## Attention-Window Summary \((\d+) words\)\n\n([^\n]+)", txt)
        if not m:
            errors.append(f"MISSING_ATTN_STRIP: {e['path']}")
        else:
            stated, actual = int(m.group(1)), word_count(m.group(2))
            if stated != actual or not (70 <= actual <= 140):
                errors.append(f"ATTN_STRIP_MISMATCH: {e['path']} stated={stated} actual={actual}")
        if "## What We Cannot Say" not in txt or "certifies_zero_unknowns: false" not in txt:
            errors.append(f"MISSING_EPISTEMIC_FOOTER: {e['path']}")

    # Validate layers (L0 <= 280 words, L1..L5 ATTN strip)
    for l in layers:
        lp = ROOT / l["path"]
        if not lp.is_file():
            errors.append(f"MISSING_LAYER: {l['path']}")
            continue
        txt = lp.read_text(encoding="utf-8")
        if l.get("level") == "L0":
            wc = word_count(txt)
            if wc > 280:
                errors.append(f"L0_WORD_CAP_EXCEEDED: {l['path']} ({wc} > 280)")
        else:
            m = re.search(r"## Attention-Window Summary \((\d+) words\)\n\n([^\n]+)", txt)
            if not m:
                errors.append(f"MISSING_ATTN_STRIP: {l['path']}")
            else:
                stated, actual = int(m.group(1)), word_count(m.group(2))
                if stated != actual or not (70 <= actual <= 140):
                    errors.append(f"ATTN_STRIP_MISMATCH: {l['path']} stated={stated} actual={actual}")
        if "## What We Cannot Say" not in txt or "certifies_zero_unknowns: false" not in txt:
            errors.append(f"MISSING_EPISTEMIC_FOOTER: {l['path']}")

    # Validate 5x7 Ridge/Hole support mask & 5 Bullion leaves
    mask = json.loads((ROOT / "leaves/RIDGE_HOLE_SUPPORT_MASK.json").read_text(encoding="utf-8"))
    if mask.get("certifies_zero_unknowns") is not False:
        errors.append("MASK certifies_zero_unknowns must be false")
    tangents = mask.get("tangents") or {}
    pillars = mask.get("pillars") or {}
    if len(tangents) != 7 or len(pillars) != 5:
        errors.append(f"MASK_SHAPE_INVALID: tangents={len(tangents)} pillars={len(pillars)}")
    for tid, tinfo in tangents.items():
        he = str((tinfo or {}).get("home_essay") or "").strip()
        if not he or not (ROOT / he).is_file():
            errors.append(f"MISSING_TANGENT_HOME_ESSAY: {tid} -> {he}")
    for pname, pinfo in pillars.items():
        lp = ROOT / pinfo["leaf_path"]
        if not lp.is_file():
            errors.append(f"MISSING_LEAF: {pinfo['leaf_path']}")
            continue
        pmask = pinfo.get("mask")
        if not isinstance(pmask, dict) or set(pmask.keys()) != set(tangents.keys()):
            errors.append(f"MASK_KEYS_MISMATCH: {pname}")
            continue
        ltxt = lp.read_text(encoding="utf-8")
        if word_count(ltxt) > 500:
            errors.append(f"LEAF_WORD_CAP_EXCEEDED: {pinfo['leaf_path']} ({word_count(ltxt)} > 500)")
        m_act = re.search(r"## Active Ridges\n(.*?)## Punched Holes", ltxt, re.S)
        m_hol = re.search(r"## Punched Holes\n(.*?)## What We Cannot Say", ltxt, re.S)
        if not m_act or not m_hol:
            errors.append(f"LEAF_SECTIONS_MISSING: {pinfo['leaf_path']}")
            continue
        act_txt, hol_txt = m_act.group(1), m_hol.group(1)
        for forb in pinfo.get("forbidden_in_active_ridges") or []:
            if re.search(rf"\b{re.escape(forb)}\b", act_txt, re.I):
                errors.append(f"RIDGE_HOLE_LEAK: '{forb}' inside active ridges of {pinfo['leaf_path']}")
        for tid, bit in pmask.items():
            if type(bit) is not int or bit not in (0, 1):
                errors.append(f"MASK_INVALID_BIT_TYPE_OR_VALUE: {pname}.{tid}={bit!r}")
                continue
            if bit == 1:
                m_sec = re.search(rf"### Ridge `{re.escape(tid)}`\n+([^\n#]+)", act_txt)
                if not m_sec or word_count(m_sec.group(1)) < 8:
                    errors.append(f"BLANK_OR_SHORT_RIDGE: {tid} in {pinfo['leaf_path']}")
            else:
                m_hl = re.search(rf"- `{re.escape(tid)}` \(`0`\):([^\n]+)", hol_txt)
                if not m_hl:
                    errors.append(f"MISSING_PUNCHED_HOLE: {tid} in {pinfo['leaf_path']}")
                elif word_count(m_hl.group(1)) > 24 or "routed to" not in m_hl.group(1).lower():
                    errors.append(f"SUBSTANTIVE_OR_UNROUTED_HOLE: {tid} in {pinfo['leaf_path']}")

    # Validate Prereg JSON + exact clause + field-specific ESSAY_IV <-> PREREG alignment
    prereg_rel = digest.get("preregistration") or ""
    prereg_p = ROOT / prereg_rel
    if not prereg_p.is_file():
        errors.append(f"MISSING_PREREG: {prereg_rel}")
    else:
        pr = json.loads(prereg_p.read_text(encoding="utf-8"))
        if pr.get("response_id") != digest.get("response_id"):
            errors.append(f"DIGEST_PREREG_RESPONSE_ID_MISMATCH: digest={digest.get('response_id')} prereg={pr.get('response_id')}")
        if pr.get("certifies_zero_unknowns") is not False:
            errors.append("PREREG certifies_zero_unknowns must be false")
        drc = pr.get("delta_reporting_contract") or {}
        if drc.get("zero_fabricated_numbers") is not True:
            errors.append("PREREG_ZERO_FABRICATED_NUMBERS_NOT_TRUE")
        m0 = drc.get("ville_e_value_stage0")
        alpha = drc.get("alpha_anytime")
        if type(m0) is not float or m0 != 1.0:
            errors.append(f"PREREG_BAD_M0: {m0!r}")
        if type(alpha) is not float or alpha != 0.05:
            errors.append(f"PREREG_BAD_ALPHA: {alpha!r}")
        tw = pr.get("target_work") or {}
        if type(tw.get("pdf_bytes")) is not int or tw.get("pdf_bytes", 0) < 10000:
            errors.append(f"PREREG_BAD_PDF_BYTES: {tw.get('pdf_bytes')}")
        if not re.fullmatch(r"[0-9a-f]{64}", str(tw.get("pdf_sha256", ""))) or str(tw.get("pdf_sha256")) == "0" * 64:
            errors.append("PREREG_BAD_PDF_SHA256")
        if type(tw.get("pdf_pages")) is not int or tw.get("pdf_pages", 0) < 10:
            errors.append(f"PREREG_BAD_PDF_PAGES: {tw.get('pdf_pages')}")
        cpdfs = tw.get("cluster_pdfs")
        if not isinstance(cpdfs, list) or len(cpdfs) < 1:
            errors.append("PREREG_CLUSTER_PDFS_MISSING")
        else:
            lead_slug = tw.get("lead_slug")
            lead_entry = next((c for c in cpdfs if c.get("slug") == lead_slug), None)
            if not lead_entry or (
                lead_entry.get("sha256") != tw.get("pdf_sha256")
                or lead_entry.get("bytes") != tw.get("pdf_bytes")
                or lead_entry.get("pages") != tw.get("pdf_pages")
                or lead_entry.get("url") != tw.get("pdf_url")
            ):
                errors.append("PREREG_LEAD_PDF_METADATA_MISMATCH_WITH_CLUSTER")

        gates = pr.get("locked_falsification_gates") or []
        gids = [g.get("gate_id") for g in gates]
        if gids != ["U1", "U2", "U3", "U4", "U5"]:
            errors.append(f"PREREG_GATE_IDS_INVALID: {gids}")
        seen_t, seen_a = set(), set()
        for g in gates:
            gid = g.get("gate_id", "?")
            for fld in ("chapter", "metric", "falsifies_target_if", "falsifies_atlas_if"):
                if not str(g.get(fld) or "").strip():
                    errors.append(f"PREREG_EMPTY_FIELD: {gid}.{fld}")
            ft = str(g.get("falsifies_target_if") or "").strip()
            fa = str(g.get("falsifies_atlas_if") or "").strip()
            if ft in seen_t:
                errors.append(f"PREREG_DUPLICATE_TARGET_GATE: {gid}")
            if fa in seen_a:
                errors.append(f"PREREG_DUPLICATE_ATLAS_GATE: {gid}")
            seen_t.add(ft)
            seen_a.add(fa)
            # Exact clause + numeric alignment AND strict uniqueness between ESSAY_IV and PREREG
            if essay4_text:
                matches_g = list(re.finditer(rf"- \*\*`{gid}`\s+(.*?)(?=\n- \*\*`U\d`|\n## |\Z)", essay4_text, re.S))
                if len(matches_g) != 1:
                    errors.append(f"ESSAY_IV_MISSING_OR_DUPLICATE_GATE: {gid} (count={len(matches_g)})")
                else:
                    sec = matches_g[0].group(1)
                    mts = re.findall(r"\*Falsifies target if:\*([^\n]+)", sec)
                    mas = re.findall(r"\*Falsifies Atlas if:\*([^\n]+)", sec)
                    if len(mts) != 1 or len(mas) != 1:
                        errors.append(f"ESSAY_IV_MISSING_OR_DUPLICATE_CLAUSES: {gid} (t={len(mts)}, a={len(mas)})")
                    else:
                        if normalize_gate_text(ft) != normalize_gate_text(mts[0]):
                            errors.append(f"ESSAY_IV_PREREG_CLAUSE_DRIFT ({gid}.falsifies_target_if)")
                        if normalize_gate_text(fa) != normalize_gate_text(mas[0]):
                            errors.append(f"ESSAY_IV_PREREG_CLAUSE_DRIFT ({gid}.falsifies_atlas_if)")
                        pt, et = extract_numeric_tokens(ft), extract_numeric_tokens(mts[0])
                        pa, ea = extract_numeric_tokens(fa), extract_numeric_tokens(mas[0])
                        if pt != et:
                            errors.append(f"ESSAY_IV_PREREG_FIELD_THRESHOLD_DRIFT ({gid}.falsifies_target_if): prereg={pt} vs essay={et}")
                        if pa != ea:
                            errors.append(f"ESSAY_IV_PREREG_FIELD_THRESHOLD_DRIFT ({gid}.falsifies_atlas_if): prereg={pa} vs essay={ea}")

    # M97 anchor in README.md + GFM tables + leaks + local links + style hygiene
    readme_txt = (ROOT / "README.md").read_text(encoding="utf-8")
    if EXPECTED_M97 not in readme_txt:
        errors.append("MISSING_M97_ANCHOR_IN_UNIT_README")
    if "BRINE-002" not in readme_txt:
        errors.append("MISSING_BRINE002_SOVEREIGNTY_IN_UNIT_README")

    leaks = 0
    style_violations = 0
    tracked = sorted(
        p for p in ROOT.rglob("*")
        if p.is_file() and p.name != "SHA256SUMS.txt" and "__pycache__" not in p.parts
    )
    for p in tracked:
        rel = p.relative_to(ROOT).as_posix()
        txt = p.read_text(encoding="utf-8", errors="replace")
        if p.suffix == ".md":
            check_gfm_tables(p, txt, errors)
            # Check relative markdown links
            for m in re.finditer(r"\[[^\]]+\]\(([^)#]+)", txt):
                href = m.group(1).strip()
                if href.startswith(("http://", "https://", "mailto:")):
                    continue
                target = (p.parent / href).resolve()
                if not target.exists():
                    errors.append(f"BROKEN_LINK: {rel} -> {href}")
            if re.search(r"\bfail(?:ed|ing|s)?\s+`?0/\d+", txt, re.I):
                errors.append(f"AMBIGUOUS_ZERO_OF_N_FAIL_PHRASE in {rel}")
        if p.suffix in (".md", ".json"):
            for sp in FORBIDDEN_STYLE:
                if re.search(sp, txt, flags=re.IGNORECASE):
                    style_violations += 1
                    errors.append(f"STYLE_VIOLATION ({sp}) in {rel}")
        if p.name != "verify_response.py":
            for fp in FORBIDDEN_PATTERNS:
                if re.search(fp, txt, re.I):
                    leaks += 1
                    errors.append(f"FORBIDDEN_LEAK ({fp}) in {rel}")
            for tok in set(re.findall(r"[A-Za-z0-9_-]{4,}", txt)):
                low = tok.lower()
                if hashlib.sha256(low.encode()).hexdigest()[:16] in FORBIDDEN_TOKEN_SHA256_16 or any(
                    len(low) >= pl and hashlib.sha256(low[:pl].encode()).hexdigest()[:16] in FORBIDDEN_TOKEN_SHA256_16
                    for pl in FORBIDDEN_PREFIX_LENS
                ):
                    leaks += 1
                    errors.append(f"FORBIDDEN_CODENAME_DIGEST in {rel}")

    sums_p = ROOT / "SHA256SUMS.txt"
    if write_sums:
        lines = [f"{sha256_file(p)}  {p.relative_to(ROOT).as_posix()}" for p in tracked]
        sums_p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    else:
        if not sums_p.is_file():
            errors.append("MISSING_SHA256SUMS")
        else:
            expected = {p.relative_to(ROOT).as_posix(): sha256_file(p) for p in tracked}
            seen_s = {}
            for ln in sums_p.read_text(encoding="utf-8").splitlines():
                if not ln.strip():
                    continue
                h, r = ln.split("  ", 1)
                seen_s[r] = h
            if seen_s != expected:
                errors.append("SHA256SUMS_MISMATCH")

    if errors:
        print("VERIFY_RESPONSE: FAIL")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(
        f"VERIFY_RESPONSE: PASS (essays={len(essays)}, layers={len(layers)}, leaves={len(pillars)}, "
        f"tangents={len(tangents)}, tracked_files={len(tracked)}, sha256sums=OK, leaks={leaks}, style_violations={style_violations})"
    )
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
