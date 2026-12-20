import json,os,csv
from fractions import Fraction
from topics_data import T
OUT=os.path.dirname(os.path.abspath(__file__))
SRC={
"blood":("Blood-is-thicker proverb history / family loyalty critique","https://mrbquotes.com/quotes/blood-is-thicker-than-water","search result lines: family ties outweigh; misuse as lever against boundary"),
"chosen":("Chosen family scoping review, Tandfonline (25 studies)","https://www.tandfonline.com/doi/abs/10.1080/13691058.2026.2729255","abstract: relational/material/structural support; refuge from rejection"),
"fictive":("Fictive kinship overview; compadrazgo","https://en.wikipedia.org/wiki/Fictive_kinship","godparents/compadrazgo; chosen/voluntary kin definitions"),
"solo":("de Vaus & Qu, Nature of living alone in Australia, AIFS (2008 survey)","https://aifs.gov.au/research/research-reports/nature-living-alone-australia","privacy 83%, independence 82%, freedom 82%"),
"dna":("Grethel et al. 2023, Family Relations 72:2022-2038, unexpected paternity interviews n=27","https://www.worcesteracts.org/sites/default/files/events/Family%20Relations%20-%202022%20-%20Grethel%20-%20Discovery%20of%20unexpected%20paternity%20after%20direct%E2%80%90to%E2%80%90consumer%20DNA%20testing%20and%20its%20impact.pdf","abstract themes shock/identity reconstruction/new connections"),
"inlaw":("Orbuch et al. 2013, Family Relations 62:255-268; Fiori et al. 2021","http://pmc.ncbi.nlm.nih.gov/articles/PMC5006754/","in-law closeness/interference and marital stability over 16 years"),
"step":("Papernow stepfamily research summary","https://coparentnavigator.com/library/stepparents-job-description","connection not correction; insider/outsider; Ahrons binuclear family"),
"parenthood":("Pew Research Center 2023 family survey via Angelus News summary","https://angelusnews.com/news/traditional-family-america-survey","26% children extremely/very important to fulfilling life; n=5,073 Apr 10-16"),
"childfree":("Pew Research Center, Experiences of U.S. Adults Who Don't Have Children, 25 Jul 2024","https://www.pewresearch.org/social-trends/2024/07/25/the-experiences-of-u-s-adults-who-dont-have-children/","under-50 unlikely: just don't want 57%, focus other 44%, world 38%, afford 36%, environment 26%"),
"onlychild":("Only-child parents research summary, Phys.org 2025 (3,000+ parents)","https://phys.org/news/2025-12-countless-families-child-wont-selfish.html","balance/environment/sibling experience; outcomes little difference"),
"adoption":("Grotevant et al. 2013, Minnesota Texas Adoption Research Project, Child Dev Perspect 7:193-198","https://pmc.ncbi.nlm.nih.gov/articles/PMC3743089/","abstract: contact satisfaction, less unresolved grief, identity"),
"disclosure":("Rowland & Metcalfe 2013, Int J Nursing Studies 50:870-880; ASRM donor disclosure fact sheet","https://www.reproductivefacts.org/news-and-publications/fact-sheets-and-infographics/gamete-and-embryo-donation-deciding-whether-to-tell/","early disclosure, secrecy tension, right to know, DNA discovery"),
"kinshipcare":("Grandparents raising grandchildren research update, Hazelden Betty Ford / Census 2016","https://www.hazeldenbettyford.org/research-studies/addiction-research/grandparents-raising-grandchildren","2.5m grandparents responsible 2016; stability/feeling loved; stressors"),
"communal":("Kenkel et al. 2017 alloparenting review; cooperative breeding","https://pmc.ncbi.nlm.nih.gov/articles/PMC5768312/","alloparenting universal; communal/cooperative breeding; kibbutz note via communal childcare history search"),
"parenting":("Baumrind/Maccoby-Martin parenting styles research summary","https://www.nature.com/nature-index/topics/l4/parenting-styles-and-child-behavioral-outcomes","authoritative warmth+structure vs authoritarian/permissive outcomes"),
"grandparent":("Allomothering / grandmother hypothesis; kinship care sources","https://en.wikipedia.org/wiki/Allomothering_in_humans","grandmothers common allomothers; food provisioning and childcare"),
"filial":("Filial piety / filial support obligations, Ageing & Society 2022, 42:2556-2587","https://cris.unibo.it/bitstream/11585/832772/4/Older%20parents%20and%20filial%20support%20obligations.pdf","delayed reciprocity; xiao respect/support/care; residential autonomy preference"),
"sibling":("Reczek et al., Pathways to Adult Sibling Estrangement, J Marriage & Family (39 interviews)","https://onlinelibrary.wiley.com/doi/10.1111/jomf.70116","parental partisanship/favouritism, absent foundations, risk containment"),
"multigen":("Pew Research Center, Multigenerational households, 24 Mar 2022 (Census CPS)","https://www.pewresearch.org/social-trends/2022/03/24/the-demographics-of-multigenerational-households","18% US population 2021, 59.7m; finances/caregiving reasons, rewarding vs stressful"),
"money":("JG Wentworth lending survey 13 Jun 2025 n=1,267 via StudyFinds; Bankrate 2021","https://studyfinds.com/who-americans-borrow-money-from-most-why-it-backfires/","46.6% serious conflict, 75.1% less close, gift-not-loan advice"),
"eldercare":("Filial obligations Italy qualitative study, Ageing & Society 2022","https://cris.unibo.it/bitstream/11585/832772/4/Older%20parents%20and%20filial%20support%20obligations.pdf","delayed reciprocity, paid caregiver acceptability varies, gender bias in care attribution"),
"caregiving":("AARP & National Alliance for Caregiving, Caregiving in the U.S. 2025","https://www.aarp.org/states/maryland/caregiving-report/","63m caregivers, ~1 in 4 adults; sandwich ~1 in 3; financial/health strain"),
"estrangement":("Estrangement research summary: YouGov 2025 n=4,395; Pillemer Cornell 2020; NLSY79","https://therapygroupdc.com/therapist-dc-blog/family-estrangement-why-do-adult-children-cut-ties/","38% currently estranged from relative 2025; manipulation/abuse/betrayal reasons; reconnection 81% mothers"),
"reconciliation":("Reconciliation research summary citing Coleman/Pillemer","https://www.onpathcounseling.com/blog/when-your-adult-child-cuts-you-off","amends predictor, weight lifted, pressure backfires, forgiveness before contact"),
"holiday":("LifeStance Health 2025 holiday survey n=1,023 via summary; APA Healthy Minds","https://gangatu.com/blog/why-you-dread-thanksgiving/","75% at least one gathering obligation, 64% prefer skip some"),
"inheritance":("Francesconi, Pollak & Tabasso, Unequal Bequests, NBER WP21692 (HRS); Kiplinger-Morning Consult Jun 2026","https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2564946","one-third parents with wills plan unequal; equal intent 71% parents in Kiplinger survey"),
"grief":("Sekowski & Prigerson 2022 continuing bonds; Boelen et al. 2006","https://psycnet.apa.org/record/2022-02094-001","symbolic vs concrete continuing bonds and grief outcomes, n=244"),
"hypothesis":("DESIGN HYPOTHESIS — no holder source found in searches; inference labelled, thin","", "author inference, not holder voice"),
}
STATS={
(8,1):"26% of U.S. adults said having children is extremely or very important to living a fulfilling life (Pew Research Center survey, 10-16 Apr 2023, n=5,073, as reported).",
(9,0):"57% of U.S. adults under 50 without children who say they are unlikely to have them cite just not wanting children as a major reason (Pew Research Center, 2024, n=770 in that group).",
(3,0):"83% of Australians living alone ranked enhancing privacy as a reason, with independence and freedom each 82% (Living Alone in Australia Survey, 2008, via AIFS).",
(22,0):"18% of the U.S. population lived in multigenerational households in 2021, 59.7 million people (Pew Research Center analysis of Census CPS, 2022).",
(32,0):"38% of U.S. adults said they were currently estranged from at least one relative (YouGov, 2025, n=4,395).",
(36,1):"75% of U.S. adults felt at least one holiday gathering was more obligation than desire (LifeStance Health survey, 2025, n=1,023, as reported).",
(40,0):"71% of parents surveyed intended to leave the same amount to each child (Kiplinger-Morning Consult survey, Jun 2026, as reported).",
(40,1):"About one-third of parents with wills planned unequal bequests among children (Francesconi, Pollak & Tabasso, NBER WP21692, Health and Retirement Study data).",
(41,1):"46.6% of people who borrowed or lent money with family or friends said it caused serious conflict (JG Wentworth survey, 13 Jun 2025, n=1,267 U.S. participants).",
}
cats=[]
for i,t in enumerate(T):
    cat,name,q,pa,pb,skey,widget=t
    tid=f"xki{i+1:04d}"
    poles=[];research={}
    for pi,(key,label,reasons) in enumerate([pa,pb]):
        poles.append({"key":key,"label":label})
        research[key]={"reasons":"; ".join(reasons)+".","statistic":STATS.get((i,pi),"No reliable statistic found."),
        "move":f"Evidence that the rival way of handling {name.lower()} protects people they love without the cost they fear would move a holder of {label}.",
        "reasonList":[{"id":f"R:{tid}:{key}#{j+1}","text":r,"source":"research"} for j,r in enumerate(reasons)]}
    topic={"id":tid,"name":name,"question":q,"poles":poles,
      "hovertip":{"issue":q,"poles":[{"label":pa[1].split(" (")[0],"text":pa[2][0].capitalize()+"." if not pa[2][0][0].isupper() else pa[2][0]+"." },
                                     {"label":pb[1].split(" (")[0],"text":pb[2][0].capitalize()+"." if not pb[2][0][0].isupper() else pb[2][0]+"."}]},
      "research":research,"glyph":"M4 20c4-8 12-8 16 0M12 4a3 3 0 1 1 0 6 3 3 0 0 1 0-6",
      "glyphLabel":"kin tie arc","risk": name in ("Estrangement","Illness Disclosure","Family Secrets","Donor Conception Disclosure"),
      "widget":widget,"source":f"kin-research.md §3.{i+1}","archetype":None}
    if not cats or cats[-1]["name"]!=cat:
        cats.append({"id":"cat-"+cat.lower().replace(" ","-"),"name":cat,"subcategories":[{"id":"sub-"+cat.lower().replace(" ","-"),"name":cat,"topics":[]}]})
    cats[-1]["subcategories"][0]["topics"].append(topic)

ARCH=[
("kin-hearth-keeper","The Hearth Keeper",[85,-60,-20,-80,40,75,30,20,85,-75,-40,70,-30,-20,80,-40,-30,70,80,85,80,60,75,60,90,80,70,75,80,50,60,-60,-85,85,80,-50,85,85,-60,80,75,60,70,80,85,75,60,90],35,0,"Blood, ritual and duty hold the family; continuity is love made durable."),
("kin-chosen-builder","The Chosen-Family Builder",[-50,90,85,20,-20,30,80,70,20,40,50,-20,80,85,60,70,85,-60,60,-70,-60,-20,40,30,30,-10,-40,20,40,70,-20,85,40,50,40,80,-40,-70,60,50,-20,30,-80,60,30,10,-40,-30],65,10,"Family is who shows up with housing, food and acceptance."),
("kin-solo","The Solo Kin",[-70,10,-30,95,-40,-60,-20,40,-60,85,70,-70,20,60,-30,10,-50,-40,-50,-90,-80,20,-80,-70,-70,-60,-80,-40,-50,40,70,90,60,-60,-50,90,-90,-80,80,-60,40,-80,30,-30,-60,-70,70,-80],25,0,"A kin-light life, deliberately kept, is complete; privacy is a good."),
("kin-boundary-keeper","The Boundary Keeper",[-85,70,40,70,-30,-70,20,30,0,60,40,-50,70,90,10,30,20,-85,-20,-95,-85,50,-70,-40,-85,-70,-70,60,-60,80,80,95,95,-80,-70,95,-85,-90,70,-40,60,-90,-90,40,-40,-50,85,-60],30,0,"No-contact and explicit limits protect a self family tried to override."),
("kin-childfree-aunt","The Childfree Auntie",[-20,85,95,50,-10,40,70,80,-70,95,60,-80,75,85,70,60,90,-70,70,-60,-70,10,20,20,40,0,-50,40,60,70,0,90,50,60,50,85,-50,-60,50,60,-30,40,-70,70,40,0,20,-70],70,15,"No children of her own; fictive kin to many, by explicit promise."),
("kin-sandwich","The Sandwich Caregiver",[60,40,50,-40,20,60,50,30,70,-30,-10,30,40,50,85,0,70,20,85,50,40,70,60,50,85,70,60,85,75,60,40,70,-40,70,60,40,60,50,0,70,50,30,20,80,70,60,40,60],55,20,"Carrying children and parents at once; honours care, demands relief."),
("kin-communal-raiser","The Communal Raiser",[-30,80,85,0,-20,50,80,60,50,20,0,40,85,80,75,50,95,-50,90,-50,-40,-30,85,60,70,60,40,50,70,70,20,60,20,70,60,60,50,-40,30,70,-40,70,-60,70,60,30,-20,0],75,20,"It takes a village, by design and by human history."),
("kin-reconciler","The Reconciler",[50,60,60,-20,60,60,60,50,60,0,20,20,90,90,70,20,60,-30,70,20,30,60,50,40,70,50,30,60,60,80,50,60,-20,95,90,50,70,40,20,80,70,50,-50,95,90,80,60,50],85,45,"Repair, grief-keeping and truth-telling can hold both blood and chosen."),
]
def rhe(fr):
    # round half even exact
    n=fr.numerator//fr.denominator; rem=fr-n
    if rem>Fraction(1,2): return n+1
    if rem< Fraction(1,2): return n
    return n if n%2==0 else n+1
samples={}
for aid,aname,scores,openness,bonus,about in ARCH:
    ratings={}
    for i,t in enumerate(T):
        a=scores[i]; b=max(-100,min(100,round(-a*0.75)+bonus))
        if abs(b)==abs(a): b=b-1 if b>0 else b+1
        op=max(5,min(95,openness+((i*7)%21)-10))
        adv={t[3][0]:a,t[4][0]:b}; adv["intensity"]=a if abs(a)>=abs(b) else b
        rec={k:rhe(Fraction(op,100)*v) for k,v in adv.items() if k!="intensity"}
        rec["intensity"]=max(rec.values(),key=abs) if rec else 0
        # intensity signed largest
        rec["intensity"]=sorted(rec.values(),key=lambda x:abs(x))[-1]
        ratings[f"xki{i+1:04d}"]={"advocacy":adv,"receptivity":rec}
    samples[aid]={"name":aname,"kind":"archetype","count":len(ratings),"about":about,"skin":"kincapades","stack":aname,"stackKey":aid,"date":"2026","emblem":f"images/emblems/{aid}.svg",
      "payload":{"app":"sexcapades","version":16,"noFlash":True,"profileName":aname,"archetype":aname,"aboutMe":about,"skin":"kincapades","ratings":ratings}}
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="24" r="10" fill="none" stroke="#333" stroke-width="3"/><path d="M10 54c6-14 38-14 44 0" fill="none" stroke="#333" stroke-width="3"/></svg>'
    open(os.path.join(OUT,"emblems",aid+".svg"),"w").write(svg)

about=("Kincapades maps family, kinship and care ties: who counts as kin, what kin owe each other, and where those claims end. "
"Meter 'claim' rates how strongly you affirm that a kin tie claims you (advocacy), not how much you like relatives. "
"Scope: blood, chosen, fictive, step and solo kinship; making or not making children; raising; elder and disability care; estrangement, reconciliation and grief. "
"Exclusions: romantic partnership as such (Sex), friendship as such (Philo proposal), household management as such (Oikos), and any crisis, medical, legal or safeguarding instruction. "
"Consent and privacy guard, encoded: a rating never authorizes contact, disclosure of family information, caregiving, money or presence; it records a stance only. "
"A current instruction from a person overrides any stored rating or profile, and no-contact and non-disclosure choices must be honoured as stated. "
"Seeded provenance: author saw the whole-cloth guides, registry context and commissioning rulings before building; no existing skin file was copied. Not clean-room.")
skin={"name":"Kincapades","skin":"kincapades","domain":"family, kinship and care ties","meter":"claim","about":about,"categories":cats,"samples":samples,
"scribe":{"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion","prompt":{"opening":"Write an informed indaba discussion between the kinship stances recorded on this map.",
"rules":["Explore principles, practical rationale, trade-offs and implications of each stance in depth, without introducing unlisted topics.",
"Attribute every position to its holder with the strength of claim they affirm; never flatten or invert an affirmed stance.",
"List the reasons and statistics backing each position from the research; do not invent backing.",
"Name meeting points and gaps, and close with the open question of what would let this group agree.",
"Consent guard: a rating never authorizes contact, disclosure, caregiving, money or presence; a current instruction overrides any stored rating, and no-contact or non-disclosure choices are honoured as stated. Do not give crisis, medical, legal or safeguarding instructions."],
"rigor":"At maximum depth, length and rigor, write at dissertation-defense standard: state each position precisely, raise the strongest objections, answer them, and defend conclusions against a skeptical examiner."},"phases":[]},
"sceneSetter":{"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion","prompt":{"opening":"Set a scene for a conversation about who counts as kin and what kin owe each other, using only the topics on this map.",
"rules":["Explore principles, rationale and trade-offs in depth without introducing unlisted topics.","Attribute every position to its holder with claim strength; do not flatten or invert stances.","Use reasons and statistics from the research; do not invent backing.","Consent guard: ratings never authorize contact, disclosure, caregiving, money or presence; current instructions override stored ratings."],
"rigor":"At maximum depth and rigor, set the scene so each stance can be examined at dissertation-defense standard."},"phases":[]}}
json.dump(skin,open(os.path.join(OUT,"kincapades.json"),"w"),indent=1,ensure_ascii=False)
# evidence.tsv
with open(os.path.join(OUT,"evidence.tsv"),"w",newline="") as f:
    w=csv.writer(f,delimiter="\t"); w.writerow(["topic_id","topic","pole_key","reason_id","reason","grounding","source","locator_url","locator_note","statistic"])
    for i,t in enumerate(T):
        for pi,pole in enumerate([t[3],t[4]]):
            s=SRC[t[5]]
            for j,r in enumerate(pole[2]):
                w.writerow([f"xki{i+1:04d}",t[1],pole[0],f"R:xki{i+1:04d}:{pole[0]}#{j+1}",r,
                  "design-hypothesis" if t[5]=="hypothesis" else "holder-voice-source",s[0],s[1],s[2],STATS.get((i,pi),"No reliable statistic found.")])
print(len(T),"topics",sum(len(t[3][2])+len(t[4][2]) for t in T),"reasons")
for aid,aname,scores,op,bonus,about in ARCH:
    negs=sum(1 for a in scores if a<0)+sum(1 for a in scores if round(-a*0.75)+bonus<0)
    print(aname,"neg placements",negs,"/",2*len(T),"meanA",round(sum(scores)/len(scores),1))
