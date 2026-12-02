"""Validator for interest-inventory layer files (post-comparison synthesis work).
run01's tools/validate.py checks the run01 creation-guide format (stance sliders, receptivity CSVs,
emblems) and does not apply to plain-affinity inventory files, so this checks AGENTS.md rules directly."""
import json, re, sys, pathlib
HERE = pathlib.Path(__file__).parent
REPO = HERE.parents[3]
ORDER = ["skin","name","domain","meter","about","categories","samples","scribe","sceneSetter"]
def keyshape(o):
    if isinstance(o, dict): return {k: keyshape(v) for k, v in o.items()}
    if isinstance(o, list): return "list"
    return "leaf"
QUEST = json.load(open(REPO / "questcapades.json", encoding="utf-8"))
def run(path):
    raw = path.read_text(encoding="utf-8"); J = json.loads(raw); fails = []; warn = []
    def F(c, m): 
        if not c: fails.append(m)
    F(list(J.keys()) == ORDER, f"top-level order {list(J.keys())}")
    F("\\u" not in raw, "\\u escapes present")
    for bad in ("defaultLayout", "communities", "popularity", "prevalence"):
        F(bad not in J and f'"{bad}"' not in raw, f"forbidden field {bad}")
    F(J["meter"] == "interest", "meter is not 'interest'")
    pre = None; cats = J["categories"]
    F(6 <= len(cats) <= 10, f"{len(cats)} categories (family range 6-10)")
    ids = []; names = set()
    for c in cats:
        F(set(c) == {"id","name","about","topics"}, f"category keys {set(c)}")
        m = re.fullmatch(r"(x[a-z]{2})c(\d\d)", c["id"]); F(m, f"bad category id {c['id']}")
        if m: pre = pre or m.group(1); F(m.group(1) == pre, "mixed prefixes")
        for t in c["topics"]:
            F(t.get("type") == "single", f"{t['id']} not single")
            F(re.fullmatch(pre + r"\d{4}", t["id"]), f"bad topic id {t['id']}")
            F(t.get("question","").strip().endswith("?"), f"{t['id']} question missing or not a question")
            st = t.get("research",{}).get("self",{}).get("statistic")
            F(st == "No reliable statistic found.", f"{t['id']} statistic not the no-stat string")
            F(t["name"] not in names, f"duplicate topic name {t['name']}"); names.add(t["name"])
            ids.append(t["id"])
    nums = [int(i[-4:]) for i in ids]
    F(nums == list(range(nums[0], nums[0] + len(nums))), "topic ids not numbered straight through")
    S = J["samples"]; F(4 <= len(S) <= 8, f"{len(S)} samples (4-8)")
    central = {}
    for k, s in S.items():
        F(s["kind"] == "archetype", f"{k} kind")
        F(set(s) == {"name","count","about","links","payload","skin","kind"}, f"{k} sample keys")
        p = s["payload"]; r = p["ratings"]
        F(set(p) == {"app","version","noFlash","profileName","archetype","aboutMe","ratings","skin"}, f"{k} payload keys")
        F(p["app"] == "sexcapades" and p["version"] == 16 and p["noFlash"] is True, f"{k} payload constants")
        F(s["skin"] == J["skin"] == p["skin"], f"{k} skin mismatch")
        F(s["count"] == len(r), f"{k} count {s['count']} != {len(r)}")
        F(set(r) == set(ids), f"{k} does not rate exactly every topic")
        F(all(isinstance(v, int) and -100 <= v <= 100 for v in r.values()), f"{k} rating not int in -100..100")
        central[s["name"]] = sum(1 for v in r.values() if v >= 80)
    F(all(v <= 3 for v in central.values()), f"archetype 80+ cap exceeded {central}")
    unheld = [i for i in ids if max(s["payload"]["ratings"][i] for s in S.values()) < 56]
    flat = [i for i in ids if (max(s["payload"]["ratings"][i] for s in S.values()) - min(s["payload"]["ratings"][i] for s in S.values())) < 40]
    if unheld: warn.append(f"{len(unheld)} topics no archetype rates 56+: {unheld}")
    if flat: warn.append(f"{len(flat)} topics with archetype spread < 40: {flat}")
    F(keyshape(J["scribe"]) == keyshape(QUEST["scribe"]), "scribe block shape differs from Quest")
    F(keyshape(J["sceneSetter"]) == keyshape(QUEST["sceneSetter"]), "sceneSetter block shape differs from Quest")
    return len(ids), len(cats), len(S), central, fails, warn
if __name__ == "__main__":
    allok = True
    files = sorted(HERE.glob("*-inventory.json")) if len(sys.argv) < 2 else [HERE / a for a in sys.argv[1:]]
    for f in files:
        n, c, s, cen, fails, warn = run(f)
        allok &= not fails
        print(f"{f.name}: {n} topics, {c} categories, {s} archetypes, 80+ per archetype {sorted(cen.values())}; {'0 FAIL' if not fails else str(len(fails))+' FAIL'}")
        for x in fails: print("   FAIL", x)
        for x in warn: print("   WARN", x)
    sys.exit(0 if allok else 1)
