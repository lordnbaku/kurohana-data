"""
audit_runner.py  –  full audit of verified_panel_2009_2026.xlsx
Produces panel/audit_results.xlsx

Tasks:
  1. Internal formula + sanity checks (all rows)
  2. Source URL verification (all single-source + 25 % stratified sample of verified-twice / restated)
  3. Blank-cell proposed fills
  4. Basis checks (group vs bank, net vs gross)
"""

import io, json, math, os, re, sys, tempfile, time, warnings
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

import numpy as np
import pandas as pd
import requests
import xlsxwriter

import pickle

try:
    import pdfplumber
    HAS_PDF = True
except ImportError:
    HAS_PDF = False
    print("pdfplumber not available – PDF pages will not be read")

URL_CACHE_FILE = Path("/tmp/audit_url_cache.pkl")

warnings.filterwarnings("ignore")

REPO_ROOT = Path(__file__).resolve().parent.parent
XL_PATH   = REPO_ROOT / "panel" / "verified_panel_2009_2026.xlsx"
OUT_PATH  = REPO_ROOT / "panel" / "audit_results.xlsx"

TOLERANCE = 0.011          # 0.011 % for ratio/index checks (rounded stored values)
MC_TOL    = 0.5            # NGN bn tolerance for MC (rounding in shares/price)
LN_TOL    = 0.0005         # tolerance for natural-log checks
SESSION   = requests.Session()
SESSION.headers.update({"User-Agent": "Mozilla/5.0 (audit bot; research use)"})
TIMEOUT   = 30             # seconds per HTTP request

# ---------------------------------------------------------------------------
# 0.  Load data
# ---------------------------------------------------------------------------
print("Loading workbook …")
data_df    = pd.read_excel(XL_PATH, sheet_name="Data")
sources_df = pd.read_excel(XL_PATH, sheet_name="Sources")

# Column shortcuts
TA   = "TA (NGN bn)"
TLV  = "TLV (NGN bn)"
OPEX = "OPEX (NGN bn)"
OI   = "OI (NGN bn)"
CIR  = "CIR (%)"
OPEF = "OPEFF (index (0-100))"
SP   = "SP (NGN)"
SOUT = "SOUT (bn shares)"
MC   = "MC (NGN bn)"
GDPP = "GDPPC (NGN (current LCU))"
LnGD = "LnGDPPC (ln NGN)"
NPLR = "NPLR (%)"
TCAR = "TCAR (%)"

def year_band(y):
    if y <= 2013: return "2009-13"
    if y <= 2019: return "2014-19"
    if y <= 2023: return "2020-23"
    return "2024-26"

data_df["year_band"]    = data_df["Year"].apply(year_band)
sources_df["year_band"] = sources_df["Year"].apply(year_band)

# ---------------------------------------------------------------------------
# 1.  INTERNAL CHECKS
# ---------------------------------------------------------------------------
print("Running internal formula and sanity checks …")

formula_errors = []  # each entry = dict

def ferr(row, variable, computed, stored, note):
    formula_errors.append({
        "Bank"      : row["Bank"],
        "Bank_ID"   : row["Bank_ID"],
        "Year"      : row["Year"],
        "Variable"  : variable,
        "Stored"    : stored,
        "Computed"  : round(computed, 6) if computed is not None else None,
        "Diff"      : round(abs(computed - stored), 6) if (computed is not None and stored is not None) else None,
        "Note"      : note,
    })

for _, r in data_df.iterrows():
    bank, year = r["Bank"], r["Year"]

    # CIR = 100 × OPEX / OI
    if pd.notna(r[OPEX]) and pd.notna(r[OI]) and pd.notna(r[CIR]):
        if r[OI] == 0:
            ferr(r, "CIR", None, r[CIR], "OI = 0, CIR undefined")
        else:
            cir_calc = 100.0 * r[OPEX] / r[OI]
            if abs(cir_calc - r[CIR]) > TOLERANCE:
                ferr(r, "CIR", cir_calc, r[CIR], f"Formula mismatch: 100×{r[OPEX]}/{r[OI]}={cir_calc:.4f} ≠ stored {r[CIR]}")

    # OPEFF = 100 - CIR
    if pd.notna(r[CIR]) and pd.notna(r[OPEF]):
        opef_calc = 100.0 - r[CIR]
        if abs(opef_calc - r[OPEF]) > TOLERANCE:
            ferr(r, "OPEFF", opef_calc, r[OPEF], f"100-CIR={opef_calc:.4f} ≠ stored {r[OPEF]}")

    # MC = SP × SOUT
    if pd.notna(r[SP]) and pd.notna(r[SOUT]) and pd.notna(r[MC]):
        mc_calc = r[SP] * r[SOUT]
        if abs(mc_calc - r[MC]) > MC_TOL:
            ferr(r, "MC", mc_calc, r[MC], f"{r[SP]}×{r[SOUT]}={mc_calc:.3f} ≠ stored {r[MC]}")

    # LnGDPPC = ln(GDPPC)
    if pd.notna(r[GDPP]) and pd.notna(r[LnGD]):
        if r[GDPP] <= 0:
            ferr(r, "LnGDPPC", None, r[LnGD], "GDPPC ≤ 0")
        else:
            ln_calc = math.log(r[GDPP])
            if abs(ln_calc - r[LnGD]) > LN_TOL:
                ferr(r, "LnGDPPC", ln_calc, r[LnGD], f"ln({r[GDPP]})={ln_calc:.6f} ≠ stored {r[LnGD]}")

    # Impossible values
    for col, lo, hi in [(CIR,   -200, 200), (OPEF, -200, 200),
                        (NPLR,    0,  100), (TCAR,   0,  150)]:
        if pd.notna(r[col]):
            if not (lo <= r[col] <= hi):
                ferr(r, col, None, r[col], f"Value {r[col]} outside plausible range [{lo},{hi}]")

    if pd.notna(r[TA]) and r[TA] < 0:
        ferr(r, "TA", None, r[TA], "Negative total assets")
    if pd.notna(r[TLV]) and r[TLV] < 0:
        ferr(r, "TLV", None, r[TLV], "Negative net loans")

# Year-on-year jumps > 50 % in TA and TLV
for bank_id in data_df["Bank_ID"].unique():
    bdf = data_df[data_df["Bank_ID"] == bank_id].sort_values("Year")
    for col, label in [(TA, "TA"), (TLV, "TLV")]:
        prev_val = None
        prev_year = None
        for _, r in bdf.iterrows():
            cur_val = r[col]
            if pd.notna(cur_val) and prev_val is not None and prev_val > 0:
                pct_chg = abs(cur_val - prev_val) / prev_val * 100
                if pct_chg > 50:
                    formula_errors.append({
                        "Bank"    : r["Bank"],
                        "Bank_ID" : r["Bank_ID"],
                        "Year"    : r["Year"],
                        "Variable": label,
                        "Stored"  : cur_val,
                        "Computed": prev_val,
                        "Diff"    : round(pct_chg, 2),
                        "Note"    : f"YoY jump {pct_chg:.1f}% from {prev_year}={prev_val:.1f} to {r['Year']}={cur_val:.1f}",
                    })
            if pd.notna(cur_val):
                prev_val = cur_val
                prev_year = r["Year"]

fe_df = pd.DataFrame(formula_errors) if formula_errors else pd.DataFrame(
    columns=["Bank","Bank_ID","Year","Variable","Stored","Computed","Diff","Note"])
print(f"  Formula/sanity errors found: {len(fe_df)}")

# ---------------------------------------------------------------------------
# 2.  SOURCE VERIFICATION
# ---------------------------------------------------------------------------
print("Building verification work-list …")

# Single-source rows
single = sources_df[(sources_df["Status"] == "single source") &
                     sources_df["URL"].notna()].copy()

# 25 % stratified sample of verified-twice + restated
pool = sources_df[sources_df["Status"].isin(["verified twice","restated"]) &
                   sources_df["URL"].notna()].copy().reset_index(drop=True)
np.random.seed(42)
parts = []
for (bid, yb), grp in pool.groupby(["Bank_ID","year_band"]):
    n = max(1, math.ceil(len(grp) * 0.25))
    parts.append(grp.sample(n=min(n, len(grp)), random_state=42))
vt_sample = pd.concat(parts, ignore_index=True)

to_verify = pd.concat([single, vt_sample], ignore_index=True)
print(f"  Total cells to verify: {len(to_verify)}  "
      f"(single-source={len(single)}, sample={len(vt_sample)})")

# --- Helper: fetch a URL, return (content_bytes, content_type, status_code, error_msg)
def fetch_url(url, timeout=TIMEOUT):
    try:
        r = SESSION.get(url, timeout=timeout, stream=True,
                        allow_redirects=True)
        ctype = r.headers.get("content-type", "")
        if "pdf" in ctype.lower() or url.lower().endswith(".pdf"):
            content = b"".join(list(r.iter_content(1024*512))[:40])  # first 20 MB max
        else:
            content = r.content[:2_000_000]
        return content, ctype, r.status_code, None
    except Exception as ex:
        return None, None, None, str(ex)

# --- Helper: extract text from a PDF page
def pdf_page_text(pdf_bytes, page_num):
    """page_num is 1-based PDF page number.  Returns text or empty string."""
    if not HAS_PDF or pdf_bytes is None:
        return ""
    try:
        with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
            if page_num is None or math.isnan(page_num):
                # try first few pages
                pages_to_try = pdf.pages[:5]
            else:
                idx = int(page_num) - 1
                if idx < 0 or idx >= len(pdf.pages):
                    return ""
                pages_to_try = [pdf.pages[idx]]
            texts = []
            for p in pages_to_try:
                try:
                    t = p.extract_text()
                    if t:
                        texts.append(t)
                except Exception:
                    pass
            return "\n".join(texts)
    except Exception:
        return ""

# --- Helper: verify a World Bank GDPPC value
_wb_cache = {}
def get_wb_gdppc():
    """Fetch all Nigeria GDPPC values from WB API."""
    global _wb_cache
    if _wb_cache:
        return _wb_cache
    url = ("https://api.worldbank.org/v2/country/NGA/indicator/"
           "NY.GDP.PCAP.CN?format=json&per_page=100")
    content, ctype, status, err = fetch_url(url, timeout=30)
    if err or status != 200:
        return {}
    try:
        data = json.loads(content)
        for item in data[1]:
            if item["value"] is not None:
                _wb_cache[int(item["date"])] = float(item["value"])
    except Exception as ex:
        print(f"  WB API parse error: {ex}")
    return _wb_cache

# --- Helper: normalise a number string
def clean_num(s):
    """Remove commas/spaces and try to parse as float."""
    if s is None:
        return None
    s2 = re.sub(r"[,\s]", "", str(s))
    try:
        return float(s2)
    except ValueError:
        return None

# --- Helper: find a value in page text, returning (found_num, snippet)
def find_value_in_text(text, stored_val, unit, as_printed):
    """
    Returns (found_num_in_stored_unit, snippet) or (None, None).
    Tries multiple scale conversions (thousands, millions, billions) so it
    works regardless of whether the PDF is "in millions" or "in thousands".
    """
    if not text or stored_val is None or not pd.notna(stored_val):
        return None, None

    unit_lc = str(unit).lower() if pd.notna(unit) else ""
    is_ratio  = any(x in unit_lc for x in ["%", "ratio", "index", "ln"])
    is_gdppc  = "lcu" in unit_lc or ("ngn" in unit_lc and "bn" not in unit_lc
                                       and "m" not in unit_lc and "thou" not in unit_lc)
    is_pent_m = "ngn m" in unit_lc or "million" in unit_lc   # PENT in NGN m

    # Scales to try when stored unit is "NGN bn":
    # PDF might show thousands → mult 1e-6, millions → mult 1e-3, bn → mult 1.0
    if is_ratio or is_gdppc:
        scales = [(1.0, "as-is")]
    elif is_pent_m:
        # stored in NGN m; PDF typically also NGN m or NGN thousands
        scales = [(1.0, "millions"), (1e-3, "thousands→millions")]
    else:
        # Stored in NGN bn – try all three PDF scales
        scales = [(1e-6, "thousands"), (1e-3, "millions"), (1.0, "billions")]

    tol = max(abs(stored_val) * 0.001, 0.001)
    txt_nc = text.replace(",","")

    # 1. Extract candidate numbers from as_printed
    if pd.notna(as_printed):
        nums_in_ap = re.findall(r"[\d,]+(?:\.\d+)?", str(as_printed))
        candidates = [clean_num(n) for n in nums_in_ap
                      if clean_num(n) is not None and clean_num(n) > 0.001]
        for raw_num in candidates:
            for mult, scale_name in scales:
                converted = raw_num * mult
                if abs(converted - stored_val) <= tol:
                    raw_str = re.sub(r",", "", f"{raw_num:,.0f}"
                                     if raw_num >= 1 and raw_num == int(raw_num)
                                     else f"{raw_num:.6f}".rstrip("0"))
                    if len(raw_str) >= 2 and raw_str in txt_nc:
                        pos = txt_nc.find(raw_str)
                        snippet = text[max(0,pos-80):pos+80].replace("\n"," ")
                        return round(converted, 6), f"[scale={scale_name}] {snippet}"

    # 2. Fallback: try to find stored_val expressed at each PDF scale
    for mult, scale_name in scales:
        raw_expected = stored_val / mult
        for fmt in [f"{raw_expected:,.3f}", f"{raw_expected:,.0f}",
                    f"{raw_expected:.6f}", f"{raw_expected:.3f}"]:
            clean_fmt = re.sub(r"[,\s]", "", fmt)
            if len(clean_fmt) >= 3 and clean_fmt in txt_nc:
                pos = txt_nc.find(clean_fmt)
                snippet = text[max(0,pos-80):pos+80].replace("\n"," ")
                return round(stored_val, 6), f"[scale={scale_name},fallback] {snippet}"

    return None, None

# ---------------------------------------------------------------------------
# 2a.  Fetch and verify  –  use a thread pool for HTTP calls
# ---------------------------------------------------------------------------

# Pre-fetch the WB API (single request covers all GDPPC rows)
print("  Fetching World Bank GDPPC data …")
wb_data = get_wb_gdppc()
print(f"  Got {len(wb_data)} WB GDPPC years")

# Cache: url → (bytes, ctype, status, err)
# Load from disk if available (saves re-downloading on repeat runs)
if URL_CACHE_FILE.exists():
    with open(URL_CACHE_FILE, "rb") as fh:
        url_cache = pickle.load(fh)
    print(f"  Loaded {len(url_cache)} cached URLs from disk")
else:
    url_cache = {}

def get_cached(url):
    if url not in url_cache:
        url_cache[url] = fetch_url(url)
    return url_cache[url]

# Build the unique set of non-WB URLs to fetch
non_wb = to_verify[~to_verify["URL"].str.contains("worldbank", na=False)]
unique_urls = non_wb["URL"].dropna().unique()
urls_to_fetch = [u for u in unique_urls if u not in url_cache]
print(f"  Need to fetch {len(urls_to_fetch)} new non-WB URLs (up to 10 concurrent) …")

def fetch_and_cache(url):
    result = fetch_url(url)
    return url, result

completed = 0
with ThreadPoolExecutor(max_workers=10) as ex:
    futures = {ex.submit(fetch_and_cache, u): u for u in urls_to_fetch}
    for f in as_completed(futures):
        url, result = f.result()
        url_cache[url] = result
        completed += 1
        if completed % 20 == 0:
            print(f"    … {completed}/{len(urls_to_fetch)} fetched")

# Save cache to disk
with open(URL_CACHE_FILE, "wb") as fh:
    pickle.dump(url_cache, fh)

print(f"  All {len(unique_urls)} non-WB URLs ready.")

# Status summary
relevant = {u: url_cache[u] for u in unique_urls if u in url_cache}
ok   = sum(1 for v in relevant.values() if v[2] == 200)
err4 = sum(1 for v in relevant.values() if v[2] is not None and 400 <= v[2] < 500)
err5 = sum(1 for v in relevant.values() if v[2] is not None and v[2] >= 500)
errs = sum(1 for v in relevant.values() if v[2] is None)
print(f"  URL statuses: 200 OK={ok}  4xx={err4}  5xx={err5}  error={errs}")

# ---------------------------------------------------------------------------
# 2b.  Verify each source row
# ---------------------------------------------------------------------------
print("  Verifying source values …")

checked_rows = []

# Merge with Data to get the value stored in Data
data_lookup = {}
for _, r in data_df.iterrows():
    for col in [TA,TLV,"NPLR (%)","NPLV (NGN bn)","TCAR (%)","T1C (%)",
                OPEX,OI,CIR,OPEF,SP,SOUT,MC,"PENT (NGN m)",GDPP,LnGD]:
        varname = col.split(" (")[0].split(" ")[0]   # rough shorthand
        # Map column → variable name used in Sources
        colmap = {
            "TA":"TA","TLV":"TLV","NPLR":"NPLR","NPLV":"NPLV",
            "TCAR":"TCAR","T1C":"T1C","OPEX":"OPEX","OI":"OI",
            "CIR":"CIR","OPEFF":"OPEFF","SP":"SP","SOUT":"SOUT",
            "MC":"MC","PENT":"PENT","GDPPC":"GDPPC","LnGDPPC":"LnGDPPC",
        }
        for short, src_var in colmap.items():
            data_lookup[(r["Bank_ID"], int(r["Year"]), src_var)] = r[col] if col in data_df.columns else None

# Fix lookup – use the actual column names
col_to_var = {
    TA:"TA", TLV:"TLV", "NPLR (%)":"NPLR", "NPLV (NGN bn)":"NPLV",
    "TCAR (%)":"TCAR", "T1C (%)":"T1C",
    OPEX:"OPEX", OI:"OI", CIR:"CIR", OPEF:"OPEFF",
    SP:"SP", SOUT:"SOUT", MC:"MC", "PENT (NGN m)":"PENT",
    GDPP:"GDPPC", LnGD:"LnGDPPC",
}
data_lookup = {}
for _, r in data_df.iterrows():
    for col, var in col_to_var.items():
        data_lookup[(r["Bank_ID"], int(r["Year"]), var)] = r[col]

for _, src_row in to_verify.iterrows():
    bank_id  = src_row["Bank_ID"]
    bank     = src_row["Bank"]
    year     = int(src_row["Year"])
    variable = src_row["Variable"]
    url      = src_row["URL"]
    page_num = src_row["Page (PDF page)"]
    as_print = src_row["Figure/line as printed"]
    unit     = src_row["Unit"]
    status   = src_row["Status"]
    src_val  = src_row["Value"]    # value as already in Sources (should equal Data)

    stored_data_val = data_lookup.get((bank_id, year, variable))

    base_rec = {
        "Bank"         : bank,
        "Bank_ID"      : bank_id,
        "Year"         : year,
        "Variable"     : variable,
        "Status_in_src": status,
        "Value_in_Data": stored_data_val,
        "Source_URL"   : url,
        "Page"         : page_num,
        "As_printed"   : as_print,
        "Value_found"  : None,
        "Exact_quote"  : None,
        "Verdict"      : "could not verify",
        "Note"         : "",
    }

    # ---- World Bank GDPPC ----
    if "worldbank" in str(url):
        wb_val = wb_data.get(year)
        if wb_val is not None and stored_data_val is not None:
            diff = abs(wb_val - stored_data_val)
            tol = max(abs(stored_data_val) * 0.001, 0.01)
            base_rec["Value_found"]  = wb_val
            base_rec["Exact_quote"]  = f"WB API NY.GDP.PCAP.CN {year}: {wb_val}"
            if diff <= tol:
                base_rec["Verdict"] = "match"
            else:
                base_rec["Verdict"] = "mismatch"
                base_rec["Note"]    = f"WB API={wb_val}, Data={stored_data_val}, diff={diff:.4f}"
        elif wb_val is None:
            base_rec["Verdict"] = "could not verify"
            base_rec["Note"]    = f"WB API has no value for year {year}"
        else:
            base_rec["Verdict"] = "could not verify"
            base_rec["Note"]    = "stored value is blank"
        checked_rows.append(base_rec)
        continue

    # ---- Other URLs ----
    content, ctype, status_code, err = url_cache.get(url, (None,None,None,"not fetched"))

    if err or content is None:
        base_rec["Verdict"] = "could not verify"
        base_rec["Note"]    = f"HTTP error: {err or status_code}"
        checked_rows.append(base_rec)
        continue

    if status_code == 404:
        base_rec["Verdict"] = "could not verify"
        base_rec["Note"]    = "404 Not Found"
        checked_rows.append(base_rec)
        continue

    if status_code != 200:
        base_rec["Verdict"] = "could not verify"
        base_rec["Note"]    = f"HTTP {status_code}"
        checked_rows.append(base_rec)
        continue

    # Extract text
    is_pdf = ("pdf" in str(ctype).lower() or
              str(url).lower().endswith(".pdf") or
              (content and content[:4] == b"%PDF"))

    if is_pdf:
        pn = page_num if (pd.notna(page_num) and page_num != "") else None
        try:
            pn_int = int(float(pn)) if pn is not None else None
        except (ValueError, TypeError):
            pn_int = None
        page_text = pdf_page_text(content, pn_int)
    else:
        try:
            page_text = content.decode("utf-8", errors="ignore")
        except Exception:
            page_text = ""

    if not page_text:
        base_rec["Verdict"] = "could not verify"
        base_rec["Note"]    = "Could not extract text from page (possibly image-based PDF)"
        checked_rows.append(base_rec)
        continue

    found_val, snippet = find_value_in_text(page_text, stored_data_val, unit, as_print)

    base_rec["Exact_quote"] = snippet
    base_rec["Value_found"] = found_val

    if found_val is not None and stored_data_val is not None:
        tol = max(abs(stored_data_val) * 0.001, 0.001)
        if abs(found_val - stored_data_val) <= tol:
            base_rec["Verdict"] = "match"
        else:
            base_rec["Verdict"] = "mismatch"
            base_rec["Note"]    = f"Found {found_val}, stored {stored_data_val}"
    elif found_val is None:
        base_rec["Verdict"] = "could not verify"
        base_rec["Note"]    = "Value not found in page text"

    checked_rows.append(base_rec)

checked_df = pd.DataFrame(checked_rows)
print(f"  Checked rows: {len(checked_df)}")
if len(checked_df):
    print("  Verdicts:", checked_df["Verdict"].value_counts().to_dict())

# ---------------------------------------------------------------------------
# 3.  PROPOSED FILLS  (blank cells we can verify from source)
# ---------------------------------------------------------------------------
print("Looking for proposed fills for blank cells …")

blank_rows = sources_df[sources_df["Status"] == "missing"].copy()
proposed_fills = []

# Focus on cells where a URL exists in a cross-check column or we can deduce
# For WB GDPPC: if stored value is None but WB has a value
wb_data_latest = get_wb_gdppc()
for _, r in data_df.iterrows():
    if pd.isna(r[GDPP]) and r["Year"] in wb_data_latest:
        wb_val = wb_data_latest[r["Year"]]
        proposed_fills.append({
            "Bank"    : r["Bank"],
            "Bank_ID" : r["Bank_ID"],
            "Year"    : r["Year"],
            "Variable": "GDPPC",
            "Proposed_value" : wb_val,
            "Unit"    : "NGN (current LCU)",
            "Source_URL": "https://api.worldbank.org/v2/country/NGA/indicator/NY.GDP.PCAP.CN?format=json",
            "Page"    : "n/a",
            "Exact_quote": f"WB API NY.GDP.PCAP.CN year {r['Year']}: {wb_val}",
        })
    if pd.isna(r[LnGD]) and pd.notna(r[GDPP]) and r[GDPP] > 0:
        proposed_fills.append({
            "Bank"    : r["Bank"],
            "Bank_ID" : r["Bank_ID"],
            "Year"    : r["Year"],
            "Variable": "LnGDPPC",
            "Proposed_value" : round(math.log(r[GDPP]), 6),
            "Unit"    : "ln NGN",
            "Source_URL": "derived from GDPPC",
            "Page"    : "n/a",
            "Exact_quote": f"ln({r[GDPP]}) = {math.log(r[GDPP]):.6f}",
        })

fills_df = pd.DataFrame(proposed_fills) if proposed_fills else pd.DataFrame(
    columns=["Bank","Bank_ID","Year","Variable","Proposed_value","Unit","Source_URL","Page","Exact_quote"])
print(f"  Proposed fills: {len(fills_df)}")

# ---------------------------------------------------------------------------
# 4.  BASIS CHECKS  (group vs bank; net vs gross)
# ---------------------------------------------------------------------------
print("Running basis checks …")

basis_flags = []

basis_keywords = {
    # Only flag "bank only" when it's the primary basis, not just a secondary comparison
    "bank_only"    : r"\b(bank.?only basis|standalone basis|individual accounts only|not group|bank entity only)\b",
    "gross_loans"  : r"\b(gross loans|loans and advances \(gross\)|before impairment|to gross)\b",
    # Only flag subsidiary when it's explicitly NOT the group
    "subsidiary"   : r"\b(banking subsidiary|nigerian banking subsidiary|not group)\b",
    "unaudited_note": r"\b(unaudited)\b",
}

for _, src_row in sources_df[sources_df["Status"] != "missing"].iterrows():
    for flag, pat in basis_keywords.items():
        texts_to_check = [
            str(src_row.get("Primary document", "") or ""),
            str(src_row.get("Figure/line as printed", "") or ""),
            str(src_row.get("Notes / reason if blank", "") or ""),
            str(src_row.get("Cross-check document", "") or ""),
        ]
        combined = " ".join(texts_to_check).lower()
        if re.search(pat, combined, re.IGNORECASE):
            basis_flags.append({
                "Bank"      : src_row["Bank"],
                "Bank_ID"   : src_row["Bank_ID"],
                "Year"      : src_row["Year"],
                "Variable"  : src_row["Variable"],
                "Flag"      : flag,
                "Evidence"  : combined[:200],
                "URL"       : src_row.get("URL",""),
            })

basis_df = pd.DataFrame(basis_flags) if basis_flags else pd.DataFrame(
    columns=["Bank","Bank_ID","Year","Variable","Flag","Evidence","URL"])
print(f"  Basis flags: {len(basis_df)}")

# ---------------------------------------------------------------------------
# 5.  SUMMARY
# ---------------------------------------------------------------------------
print("Building summary …")

total_cells = len(to_verify)
verdicts = checked_df["Verdict"].value_counts() if len(checked_df) else pd.Series(dtype=int)
n_match  = verdicts.get("match", 0)
n_mismatch = verdicts.get("mismatch", 0)
n_cnv    = verdicts.get("could not verify", 0)
error_rate = (n_mismatch / max(n_match + n_mismatch, 1)) * 100

sum_rows = []
sum_rows.append({"Dimension":"OVERALL","Category":"Total cells checked","Count": total_cells})
sum_rows.append({"Dimension":"OVERALL","Category":"Match",             "Count": n_match})
sum_rows.append({"Dimension":"OVERALL","Category":"Mismatch",          "Count": n_mismatch})
sum_rows.append({"Dimension":"OVERALL","Category":"Could not verify",  "Count": n_cnv})
sum_rows.append({"Dimension":"OVERALL","Category":"Error rate (mismatches / verified)", "Count": round(error_rate,2)})
sum_rows.append({"Dimension":"OVERALL","Category":"Formula/sanity errors","Count": len(fe_df)})
sum_rows.append({"Dimension":"OVERALL","Category":"Basis flags","Count": len(basis_df)})
sum_rows.append({"Dimension":"OVERALL","Category":"Proposed fills","Count": len(fills_df)})

if len(checked_df):
    for var, grp in checked_df.groupby("Variable"):
        v = grp["Verdict"].value_counts()
        sum_rows.append({"Dimension":"By variable","Category":var,
                         "Count": f"match={v.get('match',0)} mismatch={v.get('mismatch',0)} cnv={v.get('could not verify',0)}"})

    if "year_band" not in checked_df.columns:
        checked_df["year_band"] = checked_df["Year"].apply(year_band)
    for yb, grp in checked_df.groupby("year_band"):
        v = grp["Verdict"].value_counts()
        sum_rows.append({"Dimension":"By year band","Category":yb,
                         "Count": f"match={v.get('match',0)} mismatch={v.get('mismatch',0)} cnv={v.get('could not verify',0)}"})

    for bank, grp in checked_df.groupby("Bank_ID"):
        v = grp["Verdict"].value_counts()
        sum_rows.append({"Dimension":"By bank","Category":bank,
                         "Count": f"match={v.get('match',0)} mismatch={v.get('mismatch',0)} cnv={v.get('could not verify',0)}"})

summary_df = pd.DataFrame(sum_rows)

# ---------------------------------------------------------------------------
# 6.  WRITE OUTPUT
# ---------------------------------------------------------------------------
print(f"Writing {OUT_PATH} …")

with xlsxwriter.Workbook(str(OUT_PATH)) as wb:
    bold  = wb.add_format({"bold": True, "bg_color": "#D9EAD3"})
    red   = wb.add_format({"font_color": "red"})
    green = wb.add_format({"font_color": "green"})
    wrap  = wb.add_format({"text_wrap": True, "valign": "top"})
    hdr   = wb.add_format({"bold": True, "bg_color": "#4472C4", "font_color": "white"})

    def write_df(ws, df, freeze=True):
        for c, col in enumerate(df.columns):
            ws.write(0, c, col, hdr)
        for r_idx, (_, row) in enumerate(df.iterrows()):
            for c_idx, val in enumerate(row):
                if val is None or (isinstance(val, float) and math.isnan(val)):
                    ws.write(r_idx+1, c_idx, "")
                else:
                    ws.write(r_idx+1, c_idx, str(val) if isinstance(val, (dict,list)) else val)
        if freeze:
            ws.freeze_panes(1, 0)
        ws.autofit()

    # Checked sheet
    ws_chk = wb.add_worksheet("Checked")
    write_df(ws_chk, checked_df)

    # Formula errors sheet
    ws_fe = wb.add_worksheet("Formula_errors")
    write_df(ws_fe, fe_df)

    # Proposed fills
    ws_pf = wb.add_worksheet("Proposed_fills")
    write_df(ws_pf, fills_df)

    # Basis checks
    ws_basis = wb.add_worksheet("Basis_checks")
    write_df(ws_basis, basis_df)

    # Summary
    ws_sum = wb.add_worksheet("Summary")
    write_df(ws_sum, summary_df)

print(f"Done. Output: {OUT_PATH}")
print()
print("=== QUICK RESULTS ===")
print(f"Cells in verification scope: {total_cells}")
print(f"  Match:            {n_match}")
print(f"  Mismatch:         {n_mismatch}")
print(f"  Could not verify: {n_cnv}")
print(f"Error rate (mismatches / verified): {error_rate:.1f}%")
print(f"Formula/sanity errors: {len(fe_df)}")
print(f"Basis flags: {len(basis_df)}")
print(f"Proposed fills: {len(fills_df)}")

if len(fe_df):
    print("\n--- Formula errors ---")
    for _, r in fe_df.iterrows():
        print(f"  {r['Bank_ID']} {r['Year']} {r['Variable']}: {r['Note']}")

if n_mismatch and len(checked_df):
    print("\n--- Mismatches ---")
    for _, r in checked_df[checked_df["Verdict"]=="mismatch"].iterrows():
        print(f"  {r['Bank_ID']} {r['Year']} {r['Variable']}: {r['Note']}")
