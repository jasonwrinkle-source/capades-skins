# Kincapades builder (revised 2026-12-20 per Chatterine-Research review).
# Seeded provenance declared in the artifact; no existing skin file copied.
import json,os,csv
from fractions import Fraction
from topics_data import T
OUT=os.path.dirname(os.path.abspath(__file__))

# Topic-level sources (fallback). Pole-level overrides in POLE_SRC carry the
# direct evidence; poles without a located pole-specific passage are labelled
# source-informed-inference in evidence.tsv, never holder-voice.
SRC={
"blood":("Blood-is-thicker proverb history / family loyalty critique","https://mrbquotes.com/quotes/blood-is-thicker-than-water","norm statement only: family ties outweigh; misuse as lever against boundary. A proverb establishes a norm, not a mechanism"),
"chosen":("Chosen family scoping review, Tandfonline (25 studies)","https://www.tandfonline.com/doi/abs/10.1080/13691058.2026.2729255","abstract: relational/material/structural support; refuge from rejection"),
"fictive":("Fictive kinship overview; compadrazgo","https://en.wikipedia.org/wiki/Fictive_kinship","godparents/compadrazgo; chosen/voluntary kin definitions"),
"solo":("de Vaus & Qu, Nature of living alone in Australia, AIFS (2008 survey)","https://aifs.gov.au/research/research-reports/nature-living-alone-australia","context only, nonexclusive responses: privacy 83, independence 82, freedom 82 (sum 247); reasons for solo living do not establish absence of kin claims, so no pole statistic"),
"dna":("Grethel et al. 2023, Family Relations 72:2022-2038, unexpected paternity interviews n=27","https://www.worcesteracts.org/sites/default/files/events/Family%20Relations%20-%202022%20-%20Grethel%20-%20Discovery%20of%20unexpected%20paternity%20after%20direct%E2%80%90to%E2%80%90consumer%20DNA%20testing%20and%20its%20impact.pdf","abstract themes shock/identity reconstruction/new connections"),
"inlaw":("Orbuch et al. 2013, Family Relations 62:255-268; Fiori et al. 2021","http://pmc.ncbi.nlm.nih.gov/articles/PMC5006754/","in-law closeness/interference and marital stability over 16 years"),
"step":("Papernow stepfamily research summary","https://coparentnavigator.com/library/stepparents-job-description","connection not correction; insider/outsider; Ahrons binuclear family"),
"parenthood":("Pew Research Center 2023 family survey (context)","https://www.pewresearch.org/social-trends/2023/09/14/public-has-mixed-views-on-the-modern-american-family/","context in original direction only: 26% of US adults (n=5,073) called having children extremely/very important to a fulfilling life; the remainder do not thereby affirm children optional, so no pole statistic"),
"childfree":("Pew Research Center, Experiences of U.S. Adults Who Don't Have Children, 25 Jul 2024","https://www.pewresearch.org/social-trends/2024/07/25/the-experiences-of-u-s-adults-who-dont-have-children/","younger group n=770 ages 18-49 without children, unlikely to have them; older group n=2,542 ages 50+ without children (different base, not pooled)"),
"onlychild":("Only-child parents research summary, Phys.org 2025","https://phys.org/news/2025-12-countless-families-child-wont-selfish.html","balance/environment/sibling experience; outcomes little difference"),
"adoption":("Grotevant et al. 2013, Minnesota Texas Adoption Research Project, Child Dev Perspect 7:193-198","https://pmc.ncbi.nlm.nih.gov/articles/PMC3743089/","abstract: contact satisfaction, less unresolved grief, identity"),
"disclosure":("Rowland & Metcalfe 2013, Int J Nursing Studies 50:870-880; ASRM donor disclosure fact sheet","https://www.reproductivefacts.org/news-and-publications/fact-sheets-and-infographics/gamete-and-embryo-donation-deciding-whether-to-tell/","early disclosure, secrecy tension, right to know, DNA discovery"),
"kinshipcare":("Grandparents raising grandchildren research update, Hazelden Betty Ford / Census 2016","https://www.hazeldenbettyford.org/research-studies/addiction-research/grandparents-raising-grandchildren","stability/feeling loved; stressors"),
"communal":("Kenkel et al. 2017 alloparenting review; cooperative breeding","https://pmc.ncbi.nlm.nih.gov/articles/PMC5768312/","alloparenting; cooperative breeding; kibbutz note via communal childcare history search"),
"parenting":("Baumrind/Maccoby-Martin parenting styles research summary","https://www.nature.com/nature-index/topics/l4/parenting-styles-and-child-behavioral-outcomes","authoritative warmth+structure vs authoritarian/permissive outcomes"),
"grandparent":("Allomothering / grandmother hypothesis; kinship care sources","https://en.wikipedia.org/wiki/Allomothering_in_humans","grandmothers as allomothers; food provisioning and childcare"),
"filial":("Filial piety / filial support obligations, Ageing & Society 2022, 42:2556-2587","https://cris.unibo.it/bitstream/11585/832772/4/Older%20parents%20and%20filial%20support%20obligations.pdf","delayed reciprocity; xiao respect/support/care; residential autonomy preference"),
"sibling":("Reczek et al., Pathways to Adult Sibling Estrangement, J Marriage & Family (39 interviews)","https://onlinelibrary.wiley.com/doi/10.1111/jomf.70116","parental partisanship/favouritism, absent foundations, risk containment"),
"multigen":("Pew Research Center, Multigenerational households, 24 Mar 2022 (Census CPS)","https://www.pewresearch.org/social-trends/2022/03/24/the-demographics-of-multigenerational-households","context prevalence only (18% of US population, 59.7m in 2021), not a preference measure, so no pole statistic; finances/caregiving reasons, rewarding vs stressful"),
"money":("JG Wentworth lending survey 2025 via StudyFinds; Bankrate 2021","https://studyfinds.com/who-americans-borrow-money-from-most-why-it-backfires/","context only: conflict reported among those with a family/friend money transaction; conflict is not a never-lend preference, so no pole statistic"),
"eldercare":("Filial obligations Italy qualitative study, Ageing & Society 2022","https://cris.unibo.it/bitstream/11585/832772/4/Older%20parents%20and%20filial%20support%20obligations.pdf","delayed reciprocity, paid caregiver acceptability varies, gender bias in care attribution"),
"caregiving":("AARP & National Alliance for Caregiving, Caregiving in the U.S. 2025","https://www.aarp.org/states/maryland/caregiving-report/","caregiver strain; sandwich care; financial/health strain (context counts kept out of pole slots)"),
"estrangement":("Estrangement research summary: YouGov 2025; Pillemer Cornell 2020; NLSY79","https://therapygroupdc.com/therapist-dc-blog/family-estrangement-why-do-adult-children-cut-ties/","context only: being estranged can be imposed and does not measure endorsement of a right to cut contact, so no pole statistic; manipulation/abuse/betrayal reasons"),
"reconciliation":("Reconciliation research summary citing Coleman/Pillemer","https://www.onpathcounseling.com/blog/when-your-adult-child-cuts-you-off","amends predictor, weight lifted, pressure backfires, forgiveness before contact"),
"holiday":("LifeStance Health 2025 holiday survey via summary; APA Healthy Minds","https://gangatu.com/blog/why-you-dread-thanksgiving/","context only: a gathering feeling obligatory need not be a kin event or an opt-out decision, so no pole statistic"),
"inheritance":("Francesconi, Pollak & Tabasso, Unequal Bequests, NBER WP21692 (HRS); Kiplinger-Morning Consult","https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2564946","context only, different bases/times and unequal does not imply equity motive; instrument/base for the equal-intent figure not established, so no pole statistic"),
"grief":("Sekowski & Prigerson 2022 continuing bonds; Boelen et al. 2006","https://psycnet.apa.org/record/2022-02094-001","symbolic vs concrete continuing bonds and grief outcomes; experience of bonds is Thana territory, Kin rates obligations after a death, so these reasons are inference here"),
"pets":("Brandes 2020, Trans-species custody battles and the reframing of kinship ties, Disparidades 75(1)","https://www.academia.edu/43107676/TRANS_SPECIES_CUSTODY_BATTLES_AND_THE_REFRAMING_OF_KINSHIP_TIES_BATALLAS_DE_CUSTODIA_TRANS_ESPECIE_Y_LA_REFORMULACI%C3%93N_DE_LAZOS_DE_FAMILIA","pets thought of as family members / surrogate kin; custody arguments over time, devotion, home"),
"surrogacy":("Teman & Berend 2018, Surrogate non-motherhood, Anthropology & Medicine; Smietana 2017","https://www.researchgate.net/publication/326140568_Surrogate_non-motherhood_Israeli_and_US_surrogates_speak_about_kinship_and_parenthood","surrogates' own voices on kinship, intent, fictive kin with intended parents"),
"disability":("Perceptions of people with intellectual disabilities on autonomy and decision-making, J Intellect Disabil Res (15 qualitative studies, 246 people)","http://pmc.ncbi.nlm.nih.gov/articles/PMC12872376/","autonomy often not prioritised; decisions made without input; person-centred support"),
"endoflife":("Advance directives and surrogate decision-making literature (NEJM 2010; Clinician.com summary of binding-guidance interviews)","https://www.nejm.org/doi/full/10.1056/NEJMsa0907901","directives associated with preference-consistent care; patients split on directive vs agent authority"),
"story":("APA Monitor 2026, What you need to know before sharing your child's life online (sharenting)","https://www.apa.org/monitor/2026/06/parents-children-sharing-online.html","community/connection motives; consent, privacy, autonomy and footprint risks"),
"hypothesis":("DESIGN HYPOTHESIS - no holder source found in searches; inference labelled, thin","","author inference, not holder voice"),
}

# Pole-level direct evidence: pole_key -> (grounding, source, url, locator_note)
H="holder-voice-source"; I="source-informed-inference"
POLE_SRC={
"blood-claims":(H,"WAMC/NPR, Give Thanks For Siblings (Suitor et al. adult sibling research)","https://www.wamc.org/2016-11-24/give-thanks-for-siblings-they-can-make-us-healthier-and-happier","sibling ties as longest-lasting family ties; shared childhood witness. Proverb norm cited separately in topic source, not as mechanism evidence"),
"blood-is-a-fact":(H,"Estrangement research summary (abuse/manipulation/betrayal reasons) + blood-loyalty critique","https://therapygroupdc.com/therapist-dc-blog/family-estrangement-why-do-adult-children-cut-ties/","holders cite harm and boundary violation, not blood, as decisive"),
"animal-kin":(H,"Continuing bonds between pet owners and pets, systematic narrative synthesis (Omega)","https://pmc.ncbi.nlm.nih.gov/articles/PMC11776356/","pet death grief comparable to human loss; pets seen as family members; disenfranchised grief"),
"animal-is-pet":(H,"Stonestreet & Morris, Pets Aren't Children (Colson Center, advocacy argument)","https://colsoncenter.org/breakpoint/pets-arent-children-fur-babies-and-the-worship-of-feelings","holder argument: pets are family only metaphorically; parental feeling without parental responsibility. Advocacy source, labelled as such"),
"children-expected":(I,"Pew Research Center 2023 family survey (context)","https://www.pewresearch.org/social-trends/2023/09/14/public-has-mixed-views-on-the-modern-american-family/","meaning/fulfilment framing; expectation-for-others is inference from that framing, labelled"),
"children-optional":(H,"Pew Research Center 2024, adults without children","https://www.pewresearch.org/social-trends/2024/07/25/the-experiences-of-u-s-adults-who-dont-have-children/","large shares in both age groups said a fulfilling life does not have much to do with having children (direction as published; no pooled percentage used)"),
"childfree-loss":(H,"Pew Research Center 2024, older group (ages 50+, n=2,542)","https://www.pewresearch.org/social-trends/2024/07/25/the-experiences-of-u-s-adults-who-dont-have-children/","comparable coverage for the other side: worry about who will provide care in old age; different base from the younger-group statistic, so no percentage in the pole slot"),
"closed-adoption":(H,"Closed adoption records: impact on birth mothers and adoptees (Lifetime Adoption case account); closed-model rationale","https://lifetimeadoption.com/adoptivefamilies-closed-adoption-birth-mothers-and-adoptees/","confidentiality/alias welcomed as protection from stigma; historical coercion named, not endorsed; stated no-contact preference"),
"parents-decide":(H,"Exploring infertile couples' decisions to disclose donor conception, Int J Fertil Steril 2020 (PMC)","https://pmc.ncbi.nlm.nih.gov/articles/PMC7604704/","non-disclosure categories: protect child from probable harms; maintain healthy family relationships; lack of compelling reason"),
"best-placement":(H,"Houston, Hayes & MacDonald 2018, Hearing the voices of kinship foster carers in Northern Ireland (54 carers)","https://pureadmin.qub.ac.uk/ws/portalfiles/portal/61988508/Hearing_the_Voice_of_the_Kinship_Foster_Carer_in_Northern_Ireland.pdf","respite/support needs most evident and unmet; stress at placement start"),
"assisted-is-kinmaking":(H,"Teman & Berend 2018, Israeli and US surrogates speak about kinship and parenthood","https://www.researchgate.net/publication/326140568_Surrogate_non-motherhood_Israeli_and_US_surrogates_speak_about_kinship_and_parenthood","surrogates: intent/genetics mark parenthood; fictive kin with intended parents; exceptional moral work"),
"assisted-commodifies":(H,"Smietana 2017, Affective de-commodifying, economic de-kinning (37 gay fathers, 20 surrogates)","https://ideas.repec.org/a/sae/socres/v22y2017i2p163-175.html","compensation de-kins surrogate, cements intended fathers' rights; founded on women's lower socio-economic status; gift narrative eases commodification"),
"separate-homes":(H,"de Vaus & Qu, AIFS living-alone research (privacy/independence/freedom reasons)","https://aifs.gov.au/research/research-reports/nature-living-alone-australia","privacy and freedom as stated goods; nonexclusive responses, no pole statistic"),
"obligation-transfers":(H,"Filial obligations Italy qualitative study, Ageing & Society 2022","https://cris.unibo.it/bitstream/11585/832772/4/Older%20parents%20and%20filial%20support%20obligations.pdf","paid caregiver acceptability varies by family; residential autonomy preference"),
"supported-independence":(H,"Autonomy and decision-making synthesis, J Intellect Disabil Res (246 people with intellectual disability)","http://pmc.ncbi.nlm.nih.gov/articles/PMC12872376/","'we know what's best for you' / loudest voice themes; autonomy not prioritised; person-centred approaches"),
"share-illness":(H,"van den Heuvel et al. 2019, How to inform relatives at risk of hereditary diseases (32 studies)","https://researchinformation.umcutrecht.nl/en/publications/how-to-inform-relatives-at-risk-of-hereditary-diseases-a-mixed-me/","probands generally feel responsible for informing at-risk relatives; preferences vary; professional support desired. Hereditary-warning setting, named"),
"private-illness":(H,"Fred Hutch, Why some patients keep their cancer secret; concealment of lung cancer diagnosis (Psychooncology 2015, n=117)","https://www.fredhutch.org/en/news/center-news/2016/08/why-some-cancer-patients-keep-diagnosis-secret-how-oncologists-guide-privacy.html","patient voices: not wanting illness to define them, not burdening/alarming others, controlling who knows how much and when. Speaker is the patient; setting is cancer diagnosis disclosure"),
"person-decides":(H,"Clinician.com summary of binding-guidance advance-directive interviews (74 patients)","https://www.clinician.com/articles/family-might-have-valid-reasons-to-override-patients-advance-directive","patients choosing directive authority: wishes strictly followed; not burdening family; emotion pulling decisions"),
"distance-holds":(H,"Reconciliation research summary citing Coleman/Pillemer","https://www.onpathcounseling.com/blog/when-your-adult-child-cuts-you-off","forgiveness without contact; pressure backfires; sense of self before contact"),
"privacy-held":(H,"Caughlin & Petronio 2004, Privacy in families (Handbook of Family Communication)","https://www.academia.edu/42096900/Privacy_in_Families","revealing and concealing both necessary; prosocial concealment, bonding/trust, distinct identity; revealing another's information as betrayal"),
"tell-truth":(H,"Caughlin & Petronio 2004; Rowland & Metcalfe 2013 disclosure review","https://www.academia.edu/42096900/Privacy_in_Families","dangerous secrets vs privacy distinguished; secrecy around origins, blame and misunderstanding"),
"story-is-personal":(H,"APA Monitor 2026 sharenting review (Steinberg consent framing)","https://www.apa.org/monitor/2026/06/parents-children-sharing-online.html","sharing without involving the child misses teaching consent; footprint the child never chose"),
"story-is-shared":(I,"APA Monitor 2026 sharenting review (community/connection motives)","https://www.apa.org/monitor/2026/06/parents-children-sharing-online.html","connection/validation motives documented; collective-ownership claim is inference, labelled"),
"obligations-continue":(I,"Continuing-bonds literature (experience) - obligation framing is Kin inference","https://psycnet.apa.org/record/2022-02094-001","Thana rates the experience of continuing bonds; Kin rates obligations to survivors/estate/ritual. Inference labelled, not double-scored grief"),
"obligations-close":(I,"Continuing-bonds literature (experience) - obligation framing is Kin inference","https://psycnet.apa.org/record/2022-02094-001","role-remaking after death; inference labelled"),
"equitable-inheritance":(I,"NBER WP21692 unequal bequests (context)","https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2564946","unequal division documented; equity motive is inference, labelled; no pole statistic"),
}
# Poles whose topic source directly supports the stated reasons.
HOLDER_POLES={"chosen-is-family","fictive-is-real","solo-is-complete","dna-reveals","inlaws-are-kin","inlaws-are-affiliates",
"step-is-distinct","childfree-positive","one-is-enough","open-adoption","tell-origins","kin-first","village-raises",
"gentle-autonomy","grandparents-central","obedience-owed","identical-treatment","multigen-home","care-is-duty","care-is-chosen",
"sandwich-unsustainable","limits-are-care","no-contact-right","repair-restores","forgive-family","forgiveness-earned",
"explicit-boundaries","opt-out","side-with-kin","partner-first","siblings-close","siblings-drift","never-lend","equal-inheritance"}

# No pole statistics: the Pew 2024 childfree figure is context only
# (kin-research.md section 5) -- lack of desire does not measure childlessness
# positively valued, so it does not belong in the xki0010 pole slot.
STATS={}

# Move lines: sensitive poles get non-pressuring lines; others vary by form.
MOVE_SPECIAL={
"no-contact-right":"Nothing in conversation need move this holder, and they must not be asked to justify the boundary. A change could only come from sustained safety and respect for the stated limit, assessed freely by them.",
"private-illness":"Privacy here is a position to respect, not a problem to solve. A holder might widen the circle if disclosure stopped costing identity, pity or control - that judgement is theirs, on their timing.",
"privacy-held":"A holder might share more where the person the information is about consents and controls its spread. Pressing for disclosure as proof of trust would confirm the need for the boundary.",
"closed-adoption":"A stated no-contact preference is not an opening bid. Movement, if any, belongs to the person who set it, through mediated channels they choose.",
"parents-decide":"Parents who delay disclosure cite protection and timing. Evidence that telling early, in age-appropriate form, protects the child they are trying to protect is the kind of reason that could move them.",
"distance-holds":"Respite, safety and a stronger self can be goods without reunion. A holder might reconsider only where accountability precedes contact and refusal remains costless.",
"explicit-boundaries":"Stated limits move when they are honoured without punishment. A holder relaxes a boundary that has repeatedly been respected, not one that is argued against.",
"opt-out":"A shorter, kinder visit that is genuinely optional could win back attendance. Obligation framed as love test would not.",
"person-decides":"A holder might grant a named person leeway where that person has shown they will follow the stated wishes under pressure, not override them.",
"supported-independence":"Support that demonstrably follows the person's own definition of a good life earns trust. Family care that overrides that definition confirms the position.",
"limits-are-care":"Reliable respite that actually arrives lets a caregiver soften a limit. Promises of help that never materialise harden it.",
"tell-origins":"A holder already favours telling; what could move them on timing is evidence about the child's readiness, not pressure to keep the secret.",
}
MOVE_FORMS=[
 "A holder of {label} could be moved by a lived case where {topic} was handled the other way and the people they care about were plainly better off.",
 "What would count for {label}: evidence that the rival handling of {topic} protects the same good they are protecting, at lower cost.",
 "Experience, more than argument, moves {label} - seeing {topic} done differently, over time, without the harm they fear.",
 "A holder of {label} might shift if the rival position on {topic} stopped requiring the sacrifice they most object to.",
 "Trust moves {label}: a specific person handling {topic} the other way, reliably, where this holder can see it.",
 "A holder of {label} could reconsider {topic} if the costs they predict failed to appear in a case close to their own.",
]
def move_line(i,name,key,label):
    if key in MOVE_SPECIAL: return MOVE_SPECIAL[key]
    return MOVE_FORMS[(i*2+ (0 if key==T[i][3][0] else 1))%len(MOVE_FORMS)].format(label=label.split(" (")[0].lower(),topic=name.lower())

def grounding_for(t,pole):
    key=pole[0]
    if key in POLE_SRC:
        g,src,url,note=POLE_SRC[key]; return g,src,url,note
    s=SRC[t[5]]
    if t[5]=="hypothesis": return "design-hypothesis",s[0],s[1],s[2]
    if key in HOLDER_POLES: return H,s[0],s[1],s[2]
    return I,s[0],s[1],s[2]+" | pole-specific passage not located; inference labelled, debt named"

cats=[]
for i,t in enumerate(T):
    cat,name,q,pa,pb,skey,widget=t
    tid=f"xki{i+1:04d}"
    poles=[];research={}
    for pi,pole in enumerate([pa,pb]):
        key,label,reasons=pole
        poles.append({"key":key,"label":label})
        g,src,url,note=grounding_for(t,pole)
        research[key]={"reasons":"; ".join(reasons)+".","statistic":STATS.get((i,pi),"No reliable statistic found."),
        "move":move_line(i,name,key,label),
        "reasonList":[{"id":f"R:{tid}:{key}#{j+1}","text":r,"source":g} for j,r in enumerate(reasons)]}
    topic={"id":tid,"name":name,"question":q,"poles":poles,
      "hovertip":{"issue":q,"poles":[{"label":pa[1].split(" (")[0],"text":pa[2][0].capitalize()+"." if not pa[2][0][0].isupper() else pa[2][0]+"."},
                                     {"label":pb[1].split(" (")[0],"text":pb[2][0].capitalize()+"." if not pb[2][0][0].isupper() else pb[2][0]+"."}]},
      "research":research,"glyph":f"M4 20c4-8 12-8 16 0M{4+(i%17)} {4+(i//17)*3}h6",
      "glyphLabel":cat+" kin tie arc "+str(i+1),"risk": name in ("Estrangement","Illness Disclosure","Family Privacy and Secrets","Donor Conception Disclosure"),
      "widget":widget,"source":f"kin-research.md section 3.{i+1}","archetype":None}
    if not cats or cats[-1]["name"]!=cat:
        cats.append({"id":"cat-"+cat.lower().replace(" ","-"),"name":cat,"subcategories":[{"id":"sub-"+cat.lower().replace(" ","-"),"name":cat,"topics":[]}]})
    cats[-1]["subcategories"][0]["topics"].append(topic)

ARCH=[
('kin-hearth-keeper','The Hearth Keeper',[[85, -76], [-60, 53], [-20, 10], [-80, 74], [40, -48], [75, -50], [30, -22], [20, -24], [85, 35], [-70, 40], [-40, 37], [70, -58], [-20, 30], [-10, 45], [80, -56], [-40, 14], [-30, 31], [70, -55], [80, -47], [85, -72], [80, -55], [60, -58], [75, -46], [60, -52], [90, -80], [85, 40], [70, -57], [75, -42], [80, 35], [55, 45], [65, 40], [-35, 55], [-85, 70], [80, -55], [80, -53], [-50, 32], [85, -49], [85, -74], [-60, 49], [80, -76], [75, -47], [60, -48], [65, -40], [85, -30], [85, -59], [75, -69], [60, 25], [90, -75]],35,"Blood, ritual and duty hold the family; continuity is love made durable. He can still defend other people's optional parenthood and privacy."),
('kin-chosen-builder','The Chosen-Family Builder',[[-50, 54], [90, -58], [85, -63], [20, 6], [-20, 11], [30, -5], [80, -56], [70, -27], [10, 80], [45, -25], [50, -44], [-20, 34], [75, 35], [80, 30], [65, 60], [70, -37], [85, -67], [-60, 65], [60, -42], [-70, 50], [-60, 63], [-20, 17], [40, -6], [30, -27], [30, -6], [35, 70], [-40, 30], [20, 6], [-55, 95], [35, 85], [-30, 90], [90, -65], [55, -40], [35, 65], [40, -36], [80, -41], [-40, 36], [-70, 75], [60, -43], [50, -23], [-20, 12], [30, -2], [80, -35], [45, 40], [30, -4], [10, -3], [35, 80], [-30, 14]],65,'A disabled adult who builds chosen kin and defines care on their own terms: family is who shows up, and support must not confine.'),
('kin-solo','The Solo Kin',[[-70, 59], [35, -20], [-25, 55], [95, -70], [-40, 34], [-60, 29], [-20, 24], [40, -33], [-55, 85], [85, -65], [70, -47], [-70, 39], [25, 70], [45, 65], [-30, 10], [10, 0], [-50, 33], [-40, 44], [-50, 20], [-90, 74], [-80, 60], [20, -24], [-80, 71], [-70, 38], [-70, 59], [-40, 75], [-80, 75], [-40, 20], [-35, 85], [25, 92], [-45, 85], [92, -70], [65, -50], [-55, 80], [-50, 43], [90, -81], [-90, 78], [-80, 53], [80, -72], [-60, 53], [40, -35], [-80, 74], [90, -45], [-25, 60], [-60, 45], [-70, 43], [-35, 85], [-80, 46]],25,'A kin-light life, deliberately kept, is complete. She keeps a serious illness in a small circle while arranging her own care: privacy is a good, not a problem.'),
('kin-boundary-keeper','The Kin Boundary Keeper',[[-85, 48], [70, -43], [40, -33], [70, -39], [-30, 14], [-70, 57], [20, -28], [30, -12], [0, 75], [60, -40], [40, -22], [-50, 33], [65, 75], [85, 25], [20, 70], [30, -22], [20, -24], [-85, 75], [-20, 1], [-95, 78], [-85, 58], [50, -23], [-70, 42], [-40, 34], [-85, 48], [-70, 60], [-70, 49], [60, -32], [-60, 90], [-15, 88], [-70, 90], [95, -75], [95, -80], [-75, 90], [-80, 85], [95, -80], [-85, 78], [-90, 50], [70, -46], [-40, 30], [60, -54], [-90, 79], [85, -30], [-35, 55], [-40, 24], [-50, 53], [-45, 90], [-60, 49]],30,'Resists the kin claim itself when it overrides consent: no-contact and explicit limits protect a self family tried to override. Not a friendship-access boundary; a kin-duty boundary.'),
('kin-childfree-aunt','The Childfree Auntie',[[-20, 35], [85, -62], [95, -46], [50, -30], [-10, 11], [40, -7], [70, -42], [80, -31], [-25, 92], [95, -70], [65, -25], [-75, 65], [70, 45], [85, 20], [75, 55], [60, -36], [90, -38], [-70, 57], [70, -33], [-60, 43], [-70, 76], [10, 4], [20, 13], [20, -8], [40, -10], [25, 55], [-50, 63], [40, -22], [15, 80], [40, 75], [5, 80], [90, -60], [55, -35], [45, 60], [50, -23], [85, -58], [-50, 64], [-60, 45], [50, -16], [60, -36], [-30, 52], [40, -25], [70, -25], [35, 45], [40, -6], [0, 12], [30, 75], [-65, 85]],70,'No children of her own and defends that choice for others; fictive kin to many, by explicit promise.'),
('kin-sandwich','The Sandwich Caregiver',[[60, -17], [40, -15], [50, -4], [-40, 32], [20, 11], [60, -25], [50, -27], [30, 9], [55, 30], [-25, 35], [-10, 22], [30, 13], [40, -20], [50, -14], [85, 60], [0, 29], [70, -35], [20, 18], [85, -52], [50, -13], [40, -23], [70, -22], [60, -32], [50, -30], [85, -36], [80, 55], [55, 85], [80, 65], [70, 55], [60, 50], [60, 55], [95, -80], [-35, 45], [-40, 75], [30, 65], [40, 5], [60, -35], [50, -14], [0, 4], [70, -23], [50, -21], [30, 11], [55, -20], [75, 20], [70, -45], [60, -15], [40, -17], [60, -37]],55,'A kinship carer carrying a grandchild and ageing parents at once; honours care, demands respite, and does not owe reconciliation to get it.'),
('kin-communal-raiser','The Communal Raiser',[[-30, 42], [80, -49], [85, -33], [0, 6], [-20, 42], [50, -24], [80, -25], [60, -35], [35, 65], [25, -10], [0, 29], [40, -13], [80, 40], [75, 35], [80, 50], [50, -31], [95, -45], [-50, 51], [90, -60], [-50, 66], [-40, 45], [-30, 56], [85, -62], [60, -19], [70, -32], [60, 50], [40, 1], [50, -32], [45, 75], [65, 55], [55, 60], [85, -55], [25, 10], [65, 35], [60, -16], [60, -28], [50, -5], [-40, 42], [30, 3], [70, -45], [-40, 60], [70, -39], [60, -15], [65, 30], [60, -30], [30, 12], [70, 45], [0, 26]],75,'It takes a village, by design and by human history; care defined with the person, not only for them.'),
('kin-reconciler','The Reconciler',[[50, 1], [60, 15], [60, -10], [-20, 64], [60, -16], [60, 9], [60, -3], [50, 20], [50, 55], [15, 25], [20, 17], [20, 40], [90, 55], [90, 35], [75, 60], [20, 25], [60, 14], [-30, 49], [70, -1], [20, 30], [30, 14], [60, 11], [50, -7], [40, 22], [70, -13], [70, 55], [30, 13], [60, 4], [55, 70], [75, 60], [65, 70], [75, -35], [60, -45], [90, 40], [85, 60], [50, 17], [70, -14], [40, 3], [20, 38], [80, -20], [70, 7], [50, -11], [55, 75], [90, 35], [90, -32], [80, -4], [85, 55], [50, 14]],85,'Repair, truth-telling and privacy can hold together; she affirms the no-contact right even while hoping for return.'),
]

# Paired advocacy ratings above are rated pole by pole: the second pole is
# NOT derived from the first. Both-positive and both-negative placements are
# deliberate (e.g. defending optional parenthood for others while wanting
# children oneself; warning kin of hereditary risk while holding illness
# news private). Receptivity is derived from advocacy by openness, exact
# fractions, round-half-even.
EMBLEMS={
"kin-hearth-keeper":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M12 30L32 12l20 18" fill="none" stroke="#333" stroke-width="3"/><path d="M32 26c5 6 5 12 0 18-5-6-5-12 0-18z" fill="none" stroke="#333" stroke-width="3"/></svg>',
"kin-chosen-builder":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="24" cy="32" r="13" fill="none" stroke="#333" stroke-width="3"/><circle cx="42" cy="32" r="13" fill="none" stroke="#333" stroke-width="3"/></svg>',
"kin-solo":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="28" r="9" fill="none" stroke="#333" stroke-width="3"/><path d="M14 54c8-10 28-10 36 0" fill="none" stroke="#333" stroke-width="3"/><circle cx="52" cy="12" r="3" fill="#333"/></svg>',
"kin-boundary-keeper":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M32 8v48" stroke="#333" stroke-width="4"/><circle cx="18" cy="32" r="8" fill="none" stroke="#333" stroke-width="3"/><path d="M44 24l8 16M52 24l-8 16" stroke="#333" stroke-width="3"/></svg>',
"kin-childfree-aunt":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M32 56V28M32 36c-10 0-16-6-16-16 10 0 16 6 16 16zM32 30c0-10 6-16 16-16 0 10-6 16-16 16z" fill="none" stroke="#333" stroke-width="3"/></svg>',
"kin-sandwich":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M10 20h44M14 32h36M10 44h44" stroke="#333" stroke-width="4"/><circle cx="32" cy="32" r="4" fill="#333"/></svg>',
"kin-communal-raiser":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="7" fill="none" stroke="#333" stroke-width="3"/><circle cx="32" cy="12" r="4" fill="#333"/><circle cx="50" cy="24" r="4" fill="#333"/><circle cx="46" cy="46" r="4" fill="#333"/><circle cx="18" cy="46" r="4" fill="#333"/><circle cx="14" cy="24" r="4" fill="#333"/></svg>',
"kin-reconciler":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M10 44c8-18 16-24 22-24M54 44c-8-18-16-24-22-24" fill="none" stroke="#333" stroke-width="3"/><circle cx="32" cy="20" r="4" fill="#333"/></svg>',
}
def rhe(fr):
    n=fr.numerator//fr.denominator; rem=fr-n
    if rem>Fraction(1,2): return n+1
    if rem< Fraction(1,2): return n
    return n if n%2==0 else n+1
samples={}
for aid,aname,pairs,openness,about in ARCH:
    assert len(pairs)==len(T), aid
    ratings={}
    for i,t in enumerate(T):
        a,b=pairs[i]
        op=max(5,min(95,openness+((i*7)%21)-10))
        # Tie rule (one rule, both rows): intensity is the greatest absolute
        # value; an exact tie takes the FIRST-listed pole, signed as stored.
        adv={t[3][0]:a,t[4][0]:b}; adv["intensity"]=a if abs(a)>=abs(b) else b
        rec={k:rhe(Fraction(op,100)*v) for k,v in adv.items() if k!="intensity"}
        rec["intensity"]=rec[t[3][0]] if abs(rec[t[3][0]])>=abs(rec[t[4][0]]) else rec[t[4][0]]
        ratings[f"xki{i+1:04d}"]={"advocacy":adv,"receptivity":rec}
    samples[aid]={"name":aname,"kind":"archetype","count":len(ratings),"about":about,"skin":"kincapades","stack":aname,"stackKey":aid,"date":"2026","emblem":f"emblems/{aid}.svg",
      "payload":{"app":"sexcapades","version":16,"noFlash":True,"profileName":aname,"archetype":aname,"aboutMe":about,"skin":"kincapades","ratings":ratings}}
    os.makedirs(os.path.join(OUT,"emblems"),exist_ok=True)
    open(os.path.join(OUT,"emblems",aid+".svg"),"w").write(EMBLEMS[aid])

GUARD=("Consent and privacy guard, encoded in full in the artifact about text and both prompt templates: "
"a rating never authorizes contact, disclosure of family, health or genetic information, caregiving, money, presence, "
"reconciliation, forgiveness, or sharing photographs or family stories; it records a stance only. "
"A current instruction from a person overrides any stored rating or profile. No-contact and non-disclosure choices must be honoured as stated, "
"never treated as a problem to solve, and nobody must be pressed to justify a boundary or a privacy choice. "
"Do not identify, contact or infer the real stance of any real relative from a rating or archetype. "
"No crisis, medical, legal or safeguarding instructions anywhere in this skin.")
about=("Kincapades maps family, kinship and care ties: who counts as kin, what kin owe each other, and where those claims end. "
"Meter 'claim' rates how strongly you affirm a position on what a kin tie may claim and where that claim ends (advocacy), not how much you like relatives, contact frequency, or permission. "
"Affirming privacy, a childfree life or no contact is affirming a limit on the claim, not refusing to rate; topics distinguish defending a choice for others from wanting it for yourself. "
"Scope: blood, chosen, fictive, step and solo kinship; making or not making children; raising; elder and disability care; estrangement, kin status after rupture and obligations after a death. "
"Exclusions: romantic partnership as such (Sex), friendship as such (Philiacapades), household management and who provides care as logistics (Oikos), public repair as discourse (Discourse), conditions of forgiveness in general (Nomo), and the experience of continuing bonds (Thana). "
+GUARD+" "
"Seeded provenance: author saw the whole-cloth guides, registry context and commissioning rulings before building; no existing skin file was copied. Not clean-room.")
skin={"name":"Kincapades","skin":"kincapades","domain":"family, kinship and care ties","meter":"claim","about":about,"categories":cats,"samples":samples,
"scribe":{"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion","prompt":{"opening":"Write an informed indaba discussion between the kinship stances recorded on this map.",
"rules":["Explore principles, practical rationale, trade-offs and implications of each stance in depth, without introducing unlisted topics.",
"Attribute every position to its holder with the strength of claim they affirm; never flatten or invert an affirmed stance, including affirmative privacy, childfree and no-contact positions.",
"List the reasons and statistics backing each position from the research; do not invent backing, and present design-hypothesis or inference-labelled reasons as such, never as researched holder voice.",
"Name meeting points and gaps, and close with the open question of what would let this group agree.",
GUARD],
"rigor":"At maximum depth, length and rigor, write at dissertation-defense standard: state each position precisely, raise the strongest objections, answer them, and defend conclusions against a skeptical examiner."},"phases":[]},
"sceneSetter":{"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion","prompt":{"opening":"Set a scene for a conversation about who counts as kin and what kin owe each other, using only the topics on this map.",
"rules":["Explore principles, rationale and trade-offs in depth without introducing unlisted topics.",
"Attribute every position to its holder with claim strength; do not flatten or invert stances, including affirmative privacy, childfree and no-contact positions.",
"Use reasons and statistics from the research; do not invent backing, and present design-hypothesis or inference-labelled reasons as such, never as researched holder voice.",
GUARD],
"rigor":"At maximum depth and rigor, set the scene so each stance can be examined at dissertation-defense standard."},"phases":[]}}
json.dump(skin,open(os.path.join(OUT,"kincapades.json"),"w"),indent=1,ensure_ascii=False)
with open(os.path.join(OUT,"evidence.tsv"),"w",newline="") as f:
    w=csv.writer(f,delimiter="\t"); w.writerow(["topic_id","topic","pole_key","reason_id","reason","grounding","source","locator_url","locator_note","statistic"])
    for i,t in enumerate(T):
        for pi,pole in enumerate([t[3],t[4]]):
            g,src,url,note=grounding_for(t,pole)
            for j,r in enumerate(pole[2]):
                w.writerow([f"xki{i+1:04d}",t[1],pole[0],f"R:xki{i+1:04d}:{pole[0]}#{j+1}",r,g,src,url,note,STATS.get((i,pi),"No reliable statistic found.")])
print(len(T),"topics",sum(len(t[3][2])+len(t[4][2]) for t in T),"reasons")
for aid,aname,pairs,op,about in ARCH:
    negs=sum(1 for a,b in pairs for v in (a,b) if v<0); both=sum(1 for a,b in pairs if a>0 and b>0)
    print(aname,"neg placements",negs,"/",2*len(T),"both-positive topics",both)
