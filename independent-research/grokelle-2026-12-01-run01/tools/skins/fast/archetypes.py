# Fast archetypes. Activity skin (guide §4.3): one per-pole rating set per topic (how strongly the holder practises or
# embraces each way of fasting, -100..100), serialised as "a,b,c" strings with no openness part; intensity is derived by build.
# Design rule (owner ruling 15): no archetype is the central (80+) holder of more than 3 topics; exactly one 80+ holder per topic.
from topics import T
A = {}
ORDER=["imm","mus","dar","rab","lib","cat","mon","pas","jai","jyd","hun","eth","civ","pal","ife","bio","cli","inf","rd","end","edc","tri","ath","ana","ph","sec"]
ID={k:"fas-"+v for k,v in dict(imm="mosque-imam",mus="observant-muslim-faster",dar="ramadan-diabetes-clinician",rab="orthodox-posek",
    lib="progressive-rabbi",cat="catholic-parish-priest",mon="orthodox-monastic",pas="charismatic-pastor",jai="jain-shravika",
    jyd="jain-youth-organiser",hun="hunger-striking-activist",eth="medical-ethics-officer",civ="civil-liberties-advocate",
    pal="palliative-care-nurse",ife="intermittent-fasting-enthusiast",bio="longevity-biohacker",cli="fasting-clinic-director",
    inf="wellness-influencer",rd="registered-dietitian",end="endocrinologist",edc="eating-disorder-clinician",
    tri="nutrition-trial-researcher",ath="muslim-professional-athlete",ana="anaesthetist",ph="public-health-officer",
    sec="secular-non-faster").items()}
M=[
 {"imm":(30,85,60),"mus":(60,75,30),"dar":(-20,70,60),"ath":(62,60,0),"end":(-30,60,40)}, #1 ramadan ill
 {"mus":(60,70,40),"imm":(20,75,50),"dar":(-30,60,85),"end":(-30,50,75),"rab":(-40,60,50)}, #2 pregnancy
 {"dar":(85,75,-80),"end":(70,70,-70),"imm":(40,70,-50),"mus":(50,40,56),"ph":(40,60,-60)}, #3 diabetes
 {"rab":(70,85,70),"lib":(60,50,65),"pal":(0,40,60)}, #4 yom kippur
 {"cat":(85,30,40),"mon":(20,78,-20),"pas":(10,20,75),"lib":(0,0,30),"sec":(-60,-70,-30)}, #5 lent
 {"mon":(88,60,-70),"cat":(0,0,30),"sec":(-50,-40,60)}, #6 orthodox calendar
 {"cat":(82,30,-40),"mon":(-20,70,-60),"pas":(-40,-40,75)}, #7 eucharistic fast
 {"jai":(78,70,-30),"jyd":(50,82,60),"sec":(-60,-40,30)}, #8 paryushana
 {"jai":(85,60,-90),"jyd":(50,70,-60),"civ":(-60,20,60),"eth":(-20,50,20),"pal":(10,40,-10)}, #9 sallekhana
 {"pal":(70,82,-30),"eth":(40,70,-20),"cat":(-60,-20,60),"civ":(65,40,-50),"rab":(-50,-10,55)}, #10 VSED
 {"hun":(88,60,-60),"civ":(60,65,-30),"eth":(30,60,10),"edc":(-40,20,58),"ph":(-10,30,40)}, #11 hunger strikes
 {"eth":(85,-50,-70),"hun":(78,-70,-90),"civ":(75,-40,-60),"rab":(-30,60,50),"cat":(-20,40,56),"ana":(50,20,-10)}, #12 force-feeding
 {"lib":(82,-20),"hun":(75,10),"pas":(70,0),"sec":(-20,65),"tri":(-10,50)}, #13 solidarity fasts
 {"tri":(-40,85,30),"ife":(75,40,-60),"inf":(78,0,-70),"sec":(-50,20,70),"rd":(-20,60,56),"bio":(70,30,-40)}, #14 IF weight
 {"end":(30,82,40),"ife":(70,60,-50),"bio":(75,50,-60),"rd":(10,40,60),"tri":(20,70,30)}, #15 TRE heart
 {"ife":(82,-30),"rd":(-10,65),"sec":(-60,60),"inf":(60,-20)}, #16 ADF 5:2
 {"bio":(85,-40),"tri":(-50,78),"rd":(-40,70),"inf":(70,-30),"cli":(30,40)}, #17 FMD
 {"tri":(10,85,10),"bio":(60,50,-30),"inf":(65,0,-40),"rd":(-30,40,60),"end":(-10,40,50)}, #18 cancer
 {"cli":(88,-60,-20),"inf":(50,70,-50),"rd":(-10,-60,70),"edc":(-40,-80,70),"bio":(60,40,-30)}, #19 water fasting
 {"bio":(90,-40),"tri":(-40,78),"inf":(75,-30),"rd":(-30,65),"cli":(60,0)}, #20 longevity
 {"end":(85,50,-20),"dar":(70,60,-40),"rd":(40,56,-30),"inf":(20,-40,70),"bio":(30,-30,60)}, #21 T2D
 {"sec":(-40,82),"ife":(78,-50),"rd":(-20,60),"inf":(70,-40)}, #22 breakfast
 {"inf":(85,-30,40),"tri":(-60,70,30),"end":(-40,40,65),"dar":(-20,20,60),"ife":(30,60,20)}, #23 women
 {"edc":(30,-70,88),"mus":(70,-20,20),"cat":(60,-30,30),"inf":(20,56,-20),"rd":(20,-50,70)}, #24 teens
 {"edc":(85,-20),"rab":(30,60),"dar":(20,50),"ife":(-40,30),"rd":(70,20)}, #25 eating disorders
 {"ife":(85,40,70,-50),"inf":(60,70,20,-40),"bio":(50,60,30,-30),"sec":(-50,-60,-50,75),"rd":(-10,-30,-10,60)}, #26 window
 {"mus":(85,-60,-70),"imm":(78,-50,-60),"jai":(75,-60,-70),"ife":(-30,75,-40),"cat":(20,56,0),"inf":(-20,40,62)}, #27 what breaks a fast
 {"jai":(82,60,-40),"mus":(78,40,-60),"cli":(-40,75,-80),"inf":(20,50,56),"rd":(-30,30,-80)}, #28 dry vs water
 {"cli":(20,-40,85),"mus":(78,60,-10),"imm":(75,50,0),"lib":(10,70,0),"rab":(0,60,10)}, #29 breaking the fast
 {"ath":(30,40,85),"ife":(70,-20,10),"tri":(10,60,20),"sec":(-40,56,0),"inf":(60,-30,0)}, #30 exercise
 {"pas":(85,40),"mon":(30,78),"jai":(20,75),"cat":(60,50)}, #31 partial fasts
 {"rd":(-50,80),"edc":(-70,78),"ife":(78,-40),"inf":(70,-50),"sec":(-30,40)}, #32 apps
 {"inf":(85,-60),"tri":(-60,75),"rd":(-50,75),"ife":(60,10),"bio":(60,0)}, #33 influencers
 {"cli":(85,-50),"rd":(-30,60),"tri":(-20,60),"inf":(70,-20),"bio":(60,0)}, #34 retreats
 {"rd":(-60,82),"inf":(75,-50),"tri":(-50,75),"cli":(40,0)}, #35 detox
 {"ph":(82,-40,30),"end":(75,-30,40),"cli":(-30,70,20),"inf":(-20,60,40),"bio":(30,20,70),"ife":(0,40,65)}, #36 GLP-1
 {"civ":(-80,85),"imm":(56,-20),"sec":(-60,70),"mus":(30,-10)}, #37 public fasting laws
 {"mus":(85,20),"imm":(75,10),"ath":(65,30),"sec":(20,60)}, #38 work and school
 {"ath":(88,-50),"mus":(70,-20),"sec":(0,56),"ph":(40,0)}, #39 athletes
 {"ana":(88,-70),"end":(60,-20),"pal":(20,56),"ph":(50,-20)}, #40 surgery
 {"ana":(82,-30),"end":(50,56),"tri":(70,-10),"ph":(60,-20)}, #41 blood tests
 {"lib":(85,-20),"imm":(75,30),"mon":(-10,60),"jai":(20,56),"pas":(60,20)}, #42 shared fast-breaking
 {"pal":(10,85,20),"eth":(40,65,10),"civ":(72,30,-40),"cat":(-60,40,70),"rab":(-50,40,65),"imm":(-40,30,60),"sec":(50,40,-20)}, #43 dementia directives (added in final QA)
 {"rd":(20,82),"tri":(40,60),"ife":(75,-30),"bio":(70,-20),"end":(30,60),"sec":(-30,50),"ph":(10,40)}, #44 later life (added in final QA)
 {"bio":(88,-40),"inf":(75,-30),"ife":(60,0),"end":(-20,70),"tri":(-30,72),"rd":(-30,65),"dar":(-10,50),"ph":(0,45)}, #45 CGM without diabetes (added in final QA)
]
assert len(M)==len(T)
def val(i,k):
    v=M[i].get(k,(0,)*len(T[i]["poles"])); assert len(v)==len(T[i]["poles"]),(i,k); return v
def ratings(k): return [",".join(map(str,val(i,k))) for i in range(len(T))]
def holds(k):
    h=[]
    for i,t in enumerate(T):
        for p,x in zip(t["poles"],val(i,k)):
            if x>=80: h.append(f"*{p[1].split(' (')[0]}* ({t['name']}, §3.{i+1})")
    return "; ".join(h) or "no pole at 80+"
def a(k,name,about,me,why,open_,closed):
    A[ID[k]]=dict(name=name,about=about,me=me,why=f"{why} Practises at 80+: {holds(k)}.",open=open_,closed=closed,r=ratings(k),kind="archetype")
a("imm","The Mosque Imam","Imam of a city mosque who answers his congregation's Ramadan questions.",
 "Allah intends ease for you, not hardship.",
 "Practises and teaches making up missed days after illness or travel (§3.1).",
 "Fidya for the chronically ill, dates and water at sunset, open community iftars and keeping fasting in Ramadan a public norm.",
 "Fasting through illness against medical advice and extended dry fasts.")
a("mus","The Observant Muslim Faster","A practising Muslim who keeps every Ramadan and voluntary fasts besides.",
 "Nothing passes my lips from dawn to sunset.",
 "Keeps the fast with nothing by mouth from dawn to sunset and expects formal arrangements at work and school (§3.27, 3.38).",
 "Breaking with dates and water, teaching children gradually and fasting even when it is hard.",
 "Zero-calorie 'fasts', laws that punish others' eating and diet-culture fasting.")
a("dar","The Ramadan Diabetes Clinician","A diabetologist who runs a pre-Ramadan clinic. Institutional archetype: follows the IDF-DAR Practical Guidelines and the 2026 risk calculator.",
 "Score first, then fast safely or take the exemption.",
 "Practises risk-scored Ramadan plans and decides pregnancy fasts with the clinician (§3.2, 3.3).",
 "Taking the exemption at high risk, making days up and supervised fasting in type 2 diabetes.",
 "Fasting regardless of risk score.")
a("rab","The Orthodox Posek","A rabbi who decides questions of Jewish law for his community.",
 "Saving life comes first; then keep as much of the fast as one can.",
 "Rules that the ill eat in small measured amounts on Yom Kippur on medical advice (§3.4).",
 "The full fast for the healthy, not fasting at all when life is at risk and court-ordered feeding to save life.",
 "Fasting that endangers life and voluntary fasts unto death.")
a("lib","The Progressive Rabbi","A Reform rabbi who leads interfaith work in her city.",
 "A fast that opens us to others.",
 "Practises solidarity fasts and hosts shared fast-breakings across faiths (§3.13, 3.42).",
 "A joyful break-fast, the full Yom Kippur fast when healthy and eating when at risk.",
 "Fasting kept private and closed to neighbours.")
a("cat","The Catholic Parish Priest","A Latin-rite parish priest. Institutional archetype: follows the Code of Canon Law (cann. 919, 1250–1253).",
 "The Church asks a little of everyone, and more of those who can.",
 "Keeps the Catholic Lenten minimum and the one-hour Eucharistic fast (§3.5, 3.7).",
 "Partial fasts, teaching the young gradually and a duty to preserve life.",
 "VSED to hasten death and the strict Orthodox calendar as a rule for laity.")
a("mon","The Orthodox Monastic","A monk on Mount Athos who keeps the full typikon.",
 "Fasting is the beginning of the war against the passions.",
 "Keeps the full Orthodox fasting calendar (§3.6).",
 "The strict Lenten fast, fasting from the night before communion and graded fasting for laity.",
 "Fasting for show and for weight loss.")
a("pas","The Charismatic Pastor","Pastor of a charismatic church that leads a 21-day Daniel fast every January.",
 "Seek God with a partial fast.",
 "Leads Daniel fasts, restricting foods rather than all food (§3.31).",
 "A personal Lent, solidarity fasts and fast-breakings with neighbours.",
 "Fixed rules for the Lord's Supper.")
a("jai","The Jain Shravika","A lay Jain woman who keeps long fasts each Paryushana.",
 "Fasting burns off karma.",
 "Honours sallekhanā as a religious death and keeps daytime fasts without water (§3.9, 3.28).",
 "Full upvas fasts, partial fasts and nothing by mouth.",
 "Banning santhara as suicide and extended fasts for the body's sake.")
a("jyd","The Jain Youth Organiser","Organises a Jain youth group in the diaspora.",
 "Keep the tradition alive in the life we actually live.",
 "Practises partial Paryushana fasts such as one meal a day (§3.8).",
 "Santhara only under strict conditions and symbolic fasts for those who cannot do more.",
 "Banning santhara outright.")
a("hun","The Hunger-Striking Activist","An activist who has taken part in prison and public hunger strikes.",
 "My body is the last thing they cannot take.",
 "Practises hunger strikes as legitimate nonviolent protest (§3.11).",
 "Solidarity fasts and refusing force-feeding.",
 "Force-feeding in any form.")
a("eth","The Medical Ethics Officer","A medical association's ethics officer. Institutional archetype: follows the WMA Declaration of Malta.",
 "Forced feeding is never ethically acceptable.",
 "Holds that hunger strikers must never be force-fed (§3.12).",
 "Hunger strikes as a last resort, VSED within palliative care.",
 "Court-ordered and duty-based force-feeding.")
a("civ","The Civil-Liberties Advocate","A lawyer for a civil-liberties group in North Africa.",
 "No one should be jailed for a sandwich.",
 "Campaigns to repeal laws punishing public eating in Ramadan (§3.37).",
 "VSED as a competent choice, hunger strikes as protest and the 2015 Rajasthan ban.",
 "Force-feeding and laws enforcing religious fasting.")
a("pal","The Palliative Care Nurse","A hospice nurse who has cared for patients who stopped eating and drinking.",
 "Accompany, don't abandon.",
 "Supports VSED within palliative care and offers comfort feeding only when a dementia directive refuses food (§3.10, 3.43).",
 "Not fasting when at risk.",
 "VSED without symptom support.")
a("ife","The Intermittent-Fasting Enthusiast","An office worker who has fasted 16:8 for years and runs a forum.",
 "The window is the easiest diet I've ever kept.",
 "Practises 16:8 and alternate-day or 5:2 fasting (§3.16, 3.26).",
 "Skipping breakfast, fasted training, fasting apps and black coffee.",
 "Three meals and snacking.")
a("bio","The Longevity Biohacker","A tech founder who tracks biomarkers and fasts for longevity.",
 "Ageing is a programme you can edit.",
 "Uses fasting-mimicking diets, fasts for longevity and autophagy and wears a glucose monitor to guide fasts (§3.17, 3.20, 3.45).",
 "Narrow eating windows, combining GLP-1 medicines with fasting.",
 "Three meals and waiting for proof.")
a("cli","The Fasting Clinic Director","Medical director of a therapeutic fasting clinic.",
 "Fasting needs a doctor and a plan.",
 "Runs supervised water fasts, gentle refeeding and residential fasting stays (§3.19, 3.29, 3.34).",
 "Water fasting and fasting instead of GLP-1s.",
 "Dry fasts and unsupervised long fasts.")
a("inf","The Wellness Influencer","A wellness influencer with a fasting programme to sell; claims are labelled as claims.",
 "Your body is designed to fast.",
 "Promotes fasting by menstrual cycle and influencer protocols (§3.23, 3.33).",
 "OMAD, long fasts, cleanses and apps.",
 "Breakfast and three meals.")
a("rd","The Registered Dietitian","A dietitian in the NHS. Institutional archetype: follows the British Dietetic Association.",
 "No pill or juice does your liver's job better.",
 "Avoids fasting apps for at-risk clients, rejects detox fasts and steers older adults away from fasting for weight (§3.32, 3.35, 3.44).",
 "Ordinary meals, scepticism of claims and no diet fasting for teens.",
 "Dry fasts, long unsupervised fasts and detox.")
a("end","The Endocrinologist","A hospital endocrinologist who sees diabetes and obesity.",
 "Show me the outcomes.",
 "Supervises fasting in type 2 diabetes and reads the 2024 heart signal as weak (§3.15, 3.21).",
 "GLP-1 medicines and avoiding fasting in pregnancy.",
 "Fasting to 'reverse' diabetes.")
a("edc","The Eating-Disorder Clinician","A clinician in an eating-disorder service, guided by Beat.",
 "First, do no harm to recovery.",
 "Holds that fasting is off limits after an eating disorder and that under-18s should not diet-fast (§3.24, 3.25).",
 "Avoiding apps and long fasts.",
 "Fasting adverts aimed at the young.")
a("tri","The Nutrition Trial Researcher","A trialist who runs randomised diet trials.",
 "At equal calories, timing is a detail.",
 "Holds that intermittent fasting is another way to cut calories and fasting in cancer belongs in trials (§3.14, 3.18).",
 "Scepticism of FMD, longevity and influencer claims.",
 "Marketing that outruns trials.")
a("ath","The Muslim Professional Athlete","A Muslim footballer who fasts through Ramadan in season.",
 "I train around the fast, not instead of it.",
 "Adjusts training around Ramadan and backs pauses to break the fast (§3.30, 3.39).",
 "Fasting while travelling and formal arrangements.",
 "Playing on without a pause.")
a("ana","The Anaesthetist","A consultant anaesthetist. Institutional archetype: follows the ASA practice guidelines.",
 "Two hours for clear liquids.",
 "Follows shorter ASA fasting rules and non-fasting lipid tests (§3.40, 3.41).",
 "Hunger strikers' right to refuse.",
 "Nil by mouth from midnight.")
a("ph","The Public-Health Officer","A public-health officer. Institutional archetype: follows WHO guidance.",
 "Use what the evidence supports.",
 "Supports GLP-1 medicines under WHO's conditional recommendation (§3.36).",
 "Not fasting at high risk and non-fasting tests.",
 "Fasting instead of treatment.")
a("sec","The Secular Non-Faster","Someone who has never fasted and eats three meals.",
 "Breakfast is the best meal.",
 "Eats breakfast and three meals (§3.22).",
 "Ordinary meals and other forms of action.",
 "Every diet fast.")
assert list(A)==[ID[k] for k in ORDER]
