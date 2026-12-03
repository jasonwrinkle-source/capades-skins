# Fast skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
# Activity skin (guide §4.3): single-shape ratings, one-word meter, scribe/sceneSetter genre and output "story".
import os
META = dict(name="Fastcapades", skin="fastcapades", file_prefix="fast", id_prefix="fas", date="2026", title="Fastcapades",
 key_results=True, shape="activity", s4labels=("Practises","Avoids"),
 domain="Fasting as a practice: religious fasts (Ramadan, Yom Kippur, Lent, the Orthodox calendar, the Eucharistic fast, Jain Paryushana); fasting unto death and protest (sallekhanā, VSED, hunger strikes, force-feeding, solidarity fasts); therapeutic, metabolic, intermittent, time-restricted and extended fasting and their evidence; vulnerable groups; how people fast; fasting culture and industry; and fasting in public life",
 meter="practice",
 about="A map of how people fast and why: Ramadan exemptions, pregnancy and diabetes, Yom Kippur and illness, how strict a Lent, the Orthodox calendar, Jain fasts and sallekhanā, VSED, hunger strikes and force-feeding, intermittent and time-restricted eating, fasting-mimicking diets, water fasts, longevity claims, eating disorders, apps, clinics, detox, GLP-1 medicines, laws on public fasting, athletes, surgery and blood tests. Rate how much you practise each way of fasting and meet people who fast differently. It maps practices; it gives no health advice.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). Activity skin: holders rate how strongly they practise or embrace each way of fasting. Health topics are mapped, never advised on: each trial finding sits next to its critique, official bodies are quoted in their own words (WHO, NICE, the British Dietetic Association, the American Society of Anesthesiologists, the IDF-DAR alliance, the World Medical Association, Beat), religious texts are quoted from the Qur'an (Khattab), Sunnah.com, Sefaria, the Code of Canon Law and the Greek Orthodox Archdiocese, and company claims (Zero, Prolon, Buchinger Wilhelmi) are labelled as claims. Sensitive topics (eating disorders, sallekhanā's legal status, hunger strikes and force-feeding, VSED, fasting in pregnancy and diabetes, laws on public fasting) are flagged. Survey figures come from Pew (2012), IFIC (2025) and Beat (2021); fast-moving items carry a *[Revision: …]* tag. Every Key-results citation was verified online; none is from memory.",
 scribe={"genre":"story","output":"story","explicitness":"none","panel":"story",
  "prompt":{"opening":"Write a story in which the holders on this map of fasting practice meet and talk about how and why they fast, and find where they can meet.",
   "rules":["Stay with the practices on the map; do not introduce topics that are not on it.",
            "Attribute every practice to its holder and show how strongly they keep it; never flatten, soften or invert it.",
            "Let each holder give the reasons for their practice and the statistic behind it, drawn from the skin's research, naming the survey, trial or text; say plainly when no reliable statistic exists.",
            "Quote religious bodies, health bodies and courts in their own published words; label company and influencer claims as claims.",
            "Map health questions without giving advice: pair each trial with its critique, and flag eating disorders, sallekhanā, hunger strikes and force-feeding, VSED, and fasting in pregnancy and diabetes as sensitive.",
            "Show the meeting points where holders already share a practice and the gaps where they part.",
            "End on the open question: what shared practice or evidence would let this group fast, or eat, together?"],
   "rigor":"At maximum depth, ground every practice in a concrete text, guideline, trial or ruling, and show what would change each holder's practice."},
  "phases":[]},
 sceneSetter={"genre":"story","output":"story","explicitness":"none","panel":"story",
  "prompt":{"opening":"Set a story where the holders meet over a real occasion: a public iftar, a Yom Kippur break-fast, a hospital ethics committee, a pre-Ramadan diabetes clinic, a fasting clinic's open day, a football club's Ramadan meeting or a Paryushana gathering. Choose the one that fits the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their practice.","Keep the story neutral and respectful of every tradition and every body: it frames the meeting and gives no health advice."],
   "rigor":"At maximum depth, ground the setting in a concrete fast, meal, guideline or ruling at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Fasting as a practice, in seven areas: religious fasts; fasting unto death and protest; fasting for health and its evidence; metabolic conditions and vulnerable groups; how people fast; fasting culture and industry; fasting in public life.

**Meter.** *Practice*: how strongly a holder practises or embraces each way of fasting (positive) or avoids it (negative). Activity skin: one rating set per topic plus intensity; no advocacy/receptivity split and no openness CSV (guide §4.3).

**What counts as a position.** A way of fasting, or of handling a fast, that believers, clinicians, researchers, companies, activists, courts or official bodies actually practise or publish. Trials and surveys are evidence about practices, not practices.

**Health topics are mapped, never advised on.** Each trial finding is paired with a critique (for example, the TREAT and Liu trials against popular claims; the AHA's 2024 abstract against its own stated limits; FMD trials against the inventor's stake). Official bodies are quoted in their own words. Company and influencer claims (Zero, Prolon, Buchinger Wilhelmi, popular books) are labelled as claims.

**Sensitive topics (flagged).** Eating disorders (§3.24–3.25), sallekhanā and its unresolved legal status (§3.9), VSED (§3.10), advance directives to stop eating in dementia (§3.43), hunger strikes and force-feeding (§3.11–3.12), fasting in pregnancy and diabetes (§3.2–3.3, 3.21), extended dry and water fasts (§3.19, 3.28), fasting in cancer (§3.18) and laws on public fasting (§3.37).

**Boundaries with neighbouring skins.**
- Fores keeps faith-internal doctrine of the Abrahamic faiths; Fast keeps their fasts as practice (Ramadan, Yom Kippur, Lent, the Eucharistic fast).
- Dharma keeps Dharmic doctrine and vegetarianism; Fast keeps Jain fasting and sallekhanā as practice and does not repeat Dharma's vegetarianism topic or any Pew report Dharma or Fores used.
- Bio keeps the biology of ageing; Fast keeps fasting for longevity as a practice.
- Polis keeps law as policy; Fast keeps the practice questions in public-fasting laws, force-feeding and sallekhanā.
- Dance keeps movement; Fast keeps exercising while fasting only.

**Final-QA additions (2026-12-02).** Three topics were added to the three thinnest categories, appended as §3.43–3.45 so earlier section numbers stay stable: advance directives to stop eating in dementia (Fasting unto Death and Protest), fasting later in life (Metabolic Conditions and Vulnerable Groups) and glucose monitors without diabetes (Fasting Culture and Industry). Each category now has 6 topics.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics (3 on 3, 13 on 2, 10 on 1; was 1, 14, 11 before the final-QA additions).

**Institutional archetypes.** Six: The Ramadan Diabetes Clinician (IDF-DAR), The Catholic Parish Priest (Code of Canon Law), The Medical Ethics Officer (WMA Malta), The Registered Dietitian (BDA), The Anaesthetist (ASA) and The Public-Health Officer (WHO).

**Key results.** Every pole in §3 ends with a *Key results:* line naming the texts that back it.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
SHAPES = {
 "fas-mosque-imam":f'<path d="M32 8a24 24 0 1 0 18 40A18 18 0 1 1 32 8z" {F}/>',
 "fas-observant-muslim-faster":f'<path d="M12 56V30h40v26M20 30V18h24v12M32 6v12" {F}/>',
 "fas-ramadan-diabetes-clinician":f'<path d="M44 14a18 18 0 1 0 0 36 14 14 0 1 1 0-36z" {F}/>',
 "fas-orthodox-posek":f'<path d="M14 12h36v40H14zM22 22h20M22 32h20M22 42h12" {F}/>',
 "fas-progressive-rabbi":f'<path d="M32 8v48M20 20c0-8 24-8 24 0M20 44c0 8 24 8 24 0" {F}/>',
 "fas-catholic-parish-priest":f'<path d="M32 6v52M20 18h24M24 30h16" {F}/>',
 "fas-orthodox-monastic":f'<path d="M32 6v52M22 16h20M18 26h28M24 44l16-6" {F}/>',
 "fas-charismatic-pastor":f'<path d="M32 54c-12 0-16-10-10-20 2 6 6 6 6 0 0-8 6-14 10-20 0 10 12 14 12 26 0 8-6 14-18 14z" {F}/>',
 "fas-jain-shravika":f'<path d="M32 8c10 10 10 30 0 48-10-18-10-38 0-48zM14 32h36" {F}/>',
 "fas-jain-youth-organiser":f'<path d="M32 10a8 8 0 1 0 0.1 0M18 56c2-14 26-14 28 0" {F}/>',
 "fas-hunger-striking-activist":f'<path d="M16 54V24h32v30M24 24V14h16v10M26 38h12" {F}/>',
 "fas-medical-ethics-officer":f'<path d="M32 8l20 8v14c0 12-8 20-20 26-12-6-20-14-20-26V16z" {F}/>',
 "fas-civil-liberties-advocate":f'<path d="M14 46h36M18 46V22l14-10 14 10v24M32 30v8" {F}/>',
 "fas-palliative-care-nurse":f'<path d="M32 56s-20-12-20-28a10 10 0 0 1 20-4 10 10 0 0 1 20 4c0 16-20 28-20 28z" {F}/>',
 "fas-intermittent-fasting-enthusiast":f'<path d="M32 32m-22 0a22 22 0 1 0 44 0a22 22 0 1 0-44 0M32 16v16l10 8" {F}/>',
 "fas-longevity-biohacker":f'<path d="M22 10c0 12 20 12 20 24S22 46 22 58M42 10c0 12-20 12-20 24s20 12 20 24" {F}/>',
 "fas-fasting-clinic-director":f'<path d="M12 54V22l20-12 20 12v32zM26 54V38h12v16" {F}/>',
 "fas-wellness-influencer":f'<path d="M20 20h24v20H20zM44 26l10-6v24l-10-6" {F}/>',
 "fas-registered-dietitian":f'<path d="M16 40c0-16 32-16 32 0M32 40v16M20 56h24" {F}/>',
 "fas-endocrinologist":f'<path d="M32 10l18 10v24L32 54 14 44V20z" {F}/>',
 "fas-eating-disorder-clinician":f'<path d="M32 32m-22 0a22 22 0 1 0 44 0a22 22 0 1 0-44 0M20 32h24" {F}/>',
 "fas-nutrition-trial-researcher":f'<path d="M28 28m-14 0a14 14 0 1 0 28 0a14 14 0 1 0-28 0M38 38l16 16" {F}/>',
 "fas-muslim-professional-athlete":f'<path d="M32 32m-22 0a22 22 0 1 0 44 0M10 32h44M32 10v44" {F}/>',
 "fas-anaesthetist":f'<path d="M20 52V22h24v30M26 12h12v10H26z" {F}/>',
 "fas-public-health-officer":f'<path d="M10 32h44M32 10v44M20 20l24 24M44 20L20 44" {F}/>',
 "fas-secular-non-faster":f'<path d="M14 20h36v28H14zM14 30h36" {F}/>',
}
GLYPH_EXTRA = {
 "moon":"M20 14A8 8 0 1 1 10 4a6 6 0 0 0 10 10z",
 "check":"M4 12l5 5L20 6",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
 "column":"M4 6l8-3 8 3zM6 6v13M10 6v13M14 6v13M18 6v13M3 21h18",
 "compass":"M12 3v3M12 6l-6 15M12 6l6 15M8 15h8",
 "dna":"M7 3c0 6 10 6 10 12S7 21 7 21M17 3c0 6-10 6-10 12s10 6 10 6M8 7h8M8 17h8",
 "flag":"M5 21V3M5 4h12l-3 4 3 4H5",
 "globe":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M3 12h18M12 3c-4 5-4 13 0 18M12 3c4 5 4 13 0 18",
 "heart":"M12 20s-7-4.5-9-9c-1.5-3.5 1-7 4.5-7 2 0 3.5 1 4.5 2.5C13 5 14.5 4 16.5 4 20 4 22.5 7.5 21 11c-2 4.5-9 9-9 9z",
 "hole":"M12 12m-3 0a3 3 0 1 0 6 0a3 3 0 1 0-6 0M3 12c2-5 16-5 18 0M3 12c2 5 16 5 18 0",
 "infinity":"M12 12c-2-3-6-4-8-2s0 6 3 5 3-2 5-3 3-4 6-5 5 3 3 5-6 1-8-2",
 "lambda":"M7 4l10 16M12 11l-5 9",
 "layers":"M12 4l9 4-9 4-9-4zM3 12l9 4 9-4M3 16l9 4 9-4",
 "link":"M9 15l6-6M7 11l-2 2a4 4 0 0 0 6 6l2-2M17 13l2-2a4 4 0 0 0-6-6l-2 2",
 "mask":"M4 6c5-2 11-2 16 0 0 8-3 14-8 14S4 14 4 6zM8 10h2M14 10h2M9 15c2 1 4 1 6 0",
 "people":"M8 8a3 3 0 1 0 0.1 0M16 8a3 3 0 1 0 0.1 0M3 20c0-4 3-6 5-6s5 2 5 6M11 20c0-4 3-6 5-6s5 2 5 6",
 "question":"M8 8a4 4 0 1 1 6 3c-1 1-2 2-2 4M12 19v1",
 "speech":"M4 4h16v11H9l-5 4z",
 "split":"M12 3v7M12 10l-7 10M12 10l7 10",
 "tree":"M12 22V12M12 12l-6-6M12 12l6-6M12 16l-4-3M12 16l4-3",
 "venn":"M9 12m-6 0a6 6 0 1 0 12 0a6 6 0 1 0-12 0M15 12m-6 0a6 6 0 1 0 12 0a6 6 0 1 0-12 0",
 "vote":"M4 12l5 5L20 6M3 21h18",
}
