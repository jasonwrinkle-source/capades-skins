"""Build interest-inventory layer files (post-comparison synthesis work, NOT frozen independent work).
Format follows capades-skins AGENTS.md: plain-affinity topics {id,name,type:"single"}, samples as archetypes,
ratings plain numbers -100..100. Archetype ratings are authored by rule (category affinity + named favourites),
not derived from data."""
import json, sys, importlib, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
R.mkdir(parents=True, exist_ok=True)
NOSTAT = "No reliable statistic found."

def scribe(noun, things):
    return {
      "genre": "discussion", "output": "discussion",
      "explicitness": {"label": "Depth", "levels": ["Overview", "Engaged", "Thorough", "Rigorous", "Dissertation defense"],
        "help": f"Depth 1 (Overview) is a light survey of the recorded interests. Depth 5 (Dissertation defense) is a full treatment of every shared and unshared interest in {noun}."},
      "panel": {
        "modeSingle": f"One profile creates a portrait of an interest in {noun} — what draws this person in, and what they would explore next. For a plan to do things together, use Scene Setter.",
        "modeMulti": f"Scribe turns your selected profiles into a discussion of the {things} you share, the ones only one of you loves, and what each could show the other.",
        "introSingle": "One profile selected: Scribe will write an interest portrait.",
        "introMulti": f"Multiple profiles selected: Scribe will write a discussion of your shared and complementary interests in {noun}.",
        "detailsPlaceholder": f"The map provides your interests. Describe the occasion, or specific {things} to emphasize or avoid.",
        "detailsHelp": "Don’t re-enter your interests here. Scribe already uses the selected hypermap data.",
        "lengthHelp": "Discussions can target a word count, paragraphs, pages, or chapters. Enter one number or a range; blank defaults to 1 page.",
        "downloadIntro": "Generated from the selected profile data, with marked aversions respected.",
        "summary": f"A discussion of interests in {noun} — for a real plan, use Scene Setter."},
      "prompt": {"opening": f"Write a warm, informed discussion of the recorded interests in {noun}.",
        "rules": ["Describe every interest fairly; an aversion is a real rating, not a failing.", "Never invent facts or statistics about the activities named."],
        "rigor": "At maximum depth, ground each activity in what it actually involves and where people do it, without inventing figures."},
      "phases": {"warmup": "Getting started", "main": "Exploring together", "cooldown": "Looking back", "cooldownStyles": ["quiet recap", "swapping recommendations", "planning the next one"],
        "legend": "Discussion phases", "help": "Enabled phases are added to the generated prompt as a Discussion structure section, in getting-started, exploring and looking-back order."}}

def scene(noun, things):
    return {
      "genre": "moderation", "output": "moderation-plan",
      "panel": {
        "subtitleSuffix": "everyone’s aversions stay out of every plan.",
        "detailsLabel": "Plan details <small>Optional</small>",
        "detailsPlaceholder": f"The map provides your interests. Describe the group, the time available, or specific {things} to include or avoid.",
        "detailsHelp": "Don’t re-enter your interests here. Scene Setter already uses the selected hypermap data, and the ground rules below still control the plan.",
        "playGuideLegend": "Plan length", "playGuideHelp": "Length for the AI plan prompt only: a word count, paragraphs, or pages. Enter only what you need.",
        "negotiationLegend": "Agreement length", "negotiationHelp": "Length for the standalone agreement document only. One page (or 500 words) is compact.",
        "phasesLegend": "Plan phases", "phasesHelp": "Enabled phases are added to the generated plan prompt as a Plan structure section.",
        "outputsTitle": "Documents", "outputsIntro": "Two separate outputs. Take either one on its own.",
        "negotiationTitle": "Shared agreement", "negotiationDesc": "The completed checklist as a finished, standalone document — not an AI prompt.",
        "playGuideTitle": "Activity plan", "playGuideDesc": "The AI plan prompt, with the shared agreement embedded as its binding layer.",
        "copyNegotiationGuide": "Copy agreement", "downloadNegotiationGuide": "Download agreement (.txt)",
        "copyPlayGuide": "Copy plan prompt", "downloadPlayGuide": "Download plan prompt (.txt)",
        "aiNote": "<strong>How this differs from Scribe:</strong> this workspace turns shared interests into a practical plan, and keeps everyone’s aversions binding.",
        "playGuideTextPlaceholder": "Your generated plan will stream here in real time…",
        "openNegotiationTip": f"Build a shared agreement and an AI-ready plan of {things} from two or more selected profiles.",
        "viewNavTip": f"Plan {things} to do together from shared interests.",
        "legendRow": f"<b>Scene Setter</b> — Planning real {things} together: a shared checklist and a practical plan."},
      "groundRules": ["Respect every recorded aversion; do not schedule what anyone rated below zero.", "Prefer interests two or more people share; offer one-person interests as optional.", "Do not invent prices, statistics or opening times; tell people to check them."],
      "prompt": {"opening": f"Create a practical plan of {things} for the selected people.", "rules": ["Use the shared agreement as binding; use the interest data as source material.", "Never invent facts or figures."],
        "rigor": "At full detail, give each activity a concrete first step and say what to check before going."},
      "phases": {"warmup": "Getting started", "main": "Doing it", "cooldown": "Afterwards", "cooldownStyles": ["quiet recap", "swapping recommendations", "planning the next one"],
        "legend": "Plan phases", "help": "Enabled phases are added to the generated plan prompt as a Plan structure section."}}

def build(mod):
    D = mod.SKIN
    pre, skin = D["prefix"], D["skin"]
    cats, topics, n = [], [], D.get("start", 5001)
    catidx = {}
    for ci, (cname, cabout, cmove, tlist) in enumerate(D["categories"]):
        cid = f"{pre}c{51+ci:02d}"; ts = []
        for (tname, q, why) in tlist:
            tid = f"{pre}{n:04d}"; n += 1
            t = {"id": tid, "name": tname, "type": "single", "risk": False, "question": q,
                 "research": {"self": {"reasons": why, "statistic": NOSTAT, "move": cmove}}}
            ts.append(t); topics.append((ci, t))
        cats.append({"id": cid, "name": cname, "about": cabout, "topics": ts})
    byname = {t["name"]: (ci, t["id"]) for ci, t in topics}
    samples = {}
    allr = []
    for ai, (aname, aabout, ame, aff, loves, hates) in enumerate(D["archetypes"]):
        ratings = {}
        for k, (ci, t) in enumerate(topics):
            base = aff.get(ci, 0)
            jitter = ((ai * 37 + k * 11) % 21) - 10   # deterministic spread, -10..10
            v = max(-70, min(75, base + jitter))
            ratings[t["id"]] = v
        for nm in loves:
            ratings[byname[nm][1]] = 85 + (len(nm) % 11)
        for nm in hates:
            ratings[byname[nm][1]] = -40 - (len(nm) % 21)
        allr.append(ratings)
    # second pass: every topic gets at least one keen holder (60-69): the archetype with the
    # highest affinity for that topic's category, unless that archetype named it as an aversion.
    for k, (ci, t) in enumerate(topics):
        if max(r[t["id"]] for r in allr) < 56:
            order = sorted(range(len(allr)), key=lambda a: -D["archetypes"][a][3].get(ci, 0))
            for a in order:
                if t["name"] not in D["archetypes"][a][5]:
                    allr[a][t["id"]] = 60 + (k % 10); break
    for ai, (aname, aabout, ame, aff, loves, hates) in enumerate(D["archetypes"]):
        ratings = allr[ai]
        key = f"{skin}-{ai+1}"
        samples[key] = {"name": aname, "count": len(ratings), "about": aabout, "links": [],
            "payload": {"app": "sexcapades", "version": 16, "noFlash": True, "profileName": aname, "archetype": aname,
                        "aboutMe": ame, "ratings": ratings, "skin": skin}, "skin": skin, "kind": "archetype"}
    J = {"skin": skin, "name": D["name"], "domain": D["domain"], "meter": "interest", "about": D["about"],
         "categories": cats, "samples": samples, "scribe": scribe(D["noun"], D["things"]), "sceneSetter": scene(D["noun"], D["things"])}
    out = R / f"{D['short']}-inventory.json"
    out.write_text(json.dumps(J, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # notes
    L = [f"# {D['name']}: interest inventory layer — notes", "",
         "**Status: post-comparison synthesis work, not frozen independent work.** Built 2026-12-02 on the owner's instruction to build the interest inventory layers from scratch, after the both-layers decision. It is a proposal file in `comparison/inventory/`; it does not replace or edit the frozen independent skin or the production skin.", "",
         f"- **File:** `{D['short']}-inventory.json` (skin `{skin}`, meter `interest`).",
         f"- **Topics:** {len(topics)} in {len(cats)} categories; all `type: \"single\"` (plain affinity: one number, negative = aversion), per AGENTS.md.",
         f"- **Archetypes:** {len(samples)} samples, `kind: \"archetype\"`, every topic rated.",
         f"- **Ids:** prefix `{pre}` as on the stance map; topics numbered from `{pre}{D.get('start',5001):04d}` and categories from `{pre}c51` so they cannot collide with stance-map ids. This is a proposal; the owner and YoBiche decide final ids at wiring time.",
         "- **Rating semantics:** interest or enthusiasm for doing, following or visiting something — not agreement with a position. Topic questions ask how much you enjoy or want to do an activity, worded neutrally.",
         "- **Evidence:** each topic names a real, checkable activity, source or institution in its `reasons`. No statistics were used; every `statistic` field reads 'No reliable statistic found.' No figures were invented.",
         "- **Archetype ratings are authored by rule** (a per-category affinity, a small deterministic spread, two or three named favourites at 85+, one or two named aversions, and a second pass that gives each otherwise-unheld topic one keen holder at 60–69: the archetype with the highest affinity for its category). They are illustrations of interest profiles, not survey-calibrated.",
         "- **Left out, per AGENTS.md:** `defaultLayout`, community links, popularity or prevalence data. Glyphs and emblems were not drawn; topics have no `glyph` field yet.",
         "- **Scribe and Scene Setter** follow the Quest block shape with prose rewritten for an interest map.", "",
         "## Categories", ""]
    for ci, (cname, cabout, cmove, tlist) in enumerate(D["categories"]):
        L.append(f"- **{cname}** ({len(tlist)}): " + "; ".join(t[0] for t in tlist))
    L += ["", "## Archetypes", ""] + [f"- **{a[0]}** — {a[1]}" for a in D["archetypes"]]
    if D.get("note"): L += ["", "## Scope note", "", D["note"]]
    (R / f"{D['short']}-inventory-notes.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    return len(topics), len(cats), len(samples)

if __name__ == "__main__":
    for m in sys.argv[1:]:
        print(m, build(importlib.import_module(m)))
