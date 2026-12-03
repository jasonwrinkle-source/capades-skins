# Nous (Levin-centred redo, 2026-12-02): formats Key-results citations from the registry verified online (cites_verified.json:
# Crossref works/{doi} for articles, Open Library then Crossref for books; produced by fixes-work/nous/verifyfast.py, 43/43 OK).
import json, os, html, re
_h=os.path.dirname(os.path.abspath(__file__))
V=json.load(open(os.path.join(_h,"cites_verified.json")))
from cites_src import A, B, DISPLAY
MAN=json.load(open(os.path.join(_h,"manual.json")))
def _fmt(k):
    if k in MAN:
        r=dict(MAN[k]); r["authors"]=[]
    else:
        v=V[k]; assert v["status"]=="OK", (k, v["status"]); r=v["rec"]
    if k in A:
        au,yr,ti,doi=A[k]; au=DISPLAY.get(k,au+(" et al." if len(r.get("authors") or [])>2 else ""))
        y=r["year"]; ven=re.sub(r"\s+"," ",re.sub(r"<[^>]+>","",html.unescape(r.get("venue") or r.get("publisher") or ""))).strip(); loc=", ".join(x for x in [f"*{ven}*"+(f" {r['vol']}" if r.get("vol") else ""), r.get("page") or ""] if x)
        return f"{au} ({y}, {loc}) '{ti}' doi:{doi}"
    au,yr,ti=B[k]; au=DISPLAY.get(k,au)
    return f"{au} ({yr}) *{ti}*"
def K(*ks): return "; ".join(_fmt(k) for k in ks)

W={}
