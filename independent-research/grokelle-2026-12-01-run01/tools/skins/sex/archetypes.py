# Sex archetypes (rebuilt 2026-12-02 after the scope change to "Intimacy, eroticism, BDSM, and power exchange").
# Ratings authored as a per-topic matrix, serialised to the standard "a,b[,c]|openness" strings.
# Design rule (owner ruling 15): exactly one 80+ holder per topic; no archetype central on more than 3.
# Openness is derived: 100 - 0.7 x the holder's largest |advocacy| on the topic (firmer holders are less open); default 50.
# Ratings are stances on ethics, law, evidence and practice norms; none is health or sexual advice.
from topics import T
A = {}
ORDER=["who","nhs","cps","thr","sxr","psy","kin","pdm","ico","dav","gcf","spf","sxed","par","hiv","stid","swk","abo","trad","poly","ace","dat","lon","col","pht"]
ID={k:"sex-"+v for k,v in dict(who="who-sexual-health-officer",nhs="nhs-sexual-health-commissioner",cps="crown-prosecutor",
 thr="sex-therapist",sxr="sex-researcher",psy="clinical-psychiatrist",kin="kink-educator",pdm="professional-dominatrix",
 ico="intimacy-coordinator",dav="domestic-abuse-campaigner",gcf="sex-critical-feminist",spf="sex-positive-feminist",
 sxed="sex-educator",par="parental-rights-advocate",hiv="hiv-activist",stid="sexual-health-consultant",
 swk="sex-worker-organiser",abo="nordic-model-abolitionist",trad="social-conservative-writer",poly="polyamory-advocate",
 ace="asexual-community-organiser",dat="dating-app-product-lead",lon="loneliness-researcher",col="sex-advice-columnist",pht="pelvic-health-physiotherapist").items()}
MV=[
 {"thr":(-20,85),"sxr":(-10,75),"trad":(60,-20),"psy":(50,10),"spf":(10,60)}, #1 desire type
 {"thr":(82,-10),"spf":(-10,70),"ace":(-30,76),"dav":(-20,65),"trad":(60,-30),"lon":(50,20)}, #2 mismatch
 {"sxr":(-20,82),"trad":(65,-10),"lon":(40,50),"thr":(-10,70)}, #3 frequency
 {"sxr":(82,-40),"psy":(-20,62),"kin":(76,-50),"trad":(-40,70),"thr":(70,-20)}, #4 fantasies
 {"trad":(84,-40),"abo":(75,-30),"gcf":(65,-20),"sxr":(-30,79),"swk":(-40,70),"par":(72,-20),"psy":(40,30),"spf":(-50,74)}, #5 porn
 {"psy":(82,-20),"trad":(60,-30),"lon":(50,10),"spf":(-30,66),"kin":(-20,62),"swk":(-20,62),"sxr":(40,40)}, #6 CSBD
 {"abo":(86,-60),"gcf":(78,-40),"dav":(79,-30),"cps":(40,30),"trad":(-10,58),"sxr":(40,20)}, #7 consent law
 {"dav":(84,-40),"sxed":(76,-20),"gcf":(70,-10),"sxr":(-10,72),"cps":(10,66),"kin":(20,60)}, #8 enthusiastic
 {"kin":(84,-40),"pdm":(78,-30),"spf":(66,-10),"dav":(-50,79),"cps":(-30,70),"gcf":(-40,72)}, #9 advance consent
 {"cps":(-60,84),"dav":(-40,79),"kin":(75,-30),"pdm":(70,-20),"spf":(62,-10),"gcf":(-30,70)}, #10 injury defence
 {"cps":(-10,82),"dav":(76,20),"sxed":(66,10),"stid":(60,20),"abo":(70,10)}, #11 condom removal
 {"ico":(88,-30),"dav":(60,0),"spf":(50,10),"trad":(-10,40),"pdm":(-10,40)}, #12 intimacy coordinators
 {"who":(82,-30),"sxr":(78,-20),"kin":(79,-50),"psy":(60,30),"trad":(-30,70),"abo":(-10,58),"nhs":(60,20)}, #13 kink disorder
 {"kin":(20,86),"pdm":(30,74),"sxed":(70,30),"stid":(60,40),"spf":(20,66)}, #14 SSC/RACK
 {"dav":(84,-30,-70),"cps":(10,78,-40),"kin":(-60,30,74),"pdm":(-50,40,66),"nhs":(60,40,-50),"gcf":(70,10,-60),"spf":(-40,50,60)}, #15 choking
 {"kin":(86,-30),"spf":(78,-20),"pdm":(70,-10),"trad":(-60,78),"par":(-50,74),"gcf":(-20,60)}, #16 Pride
 {"thr":(82,-20),"sxr":(79,-30),"kin":(78,-50),"psy":(30,60),"trad":(-20,62),"dav":(10,50)}, #17 origins
 {"spf":(82,-30),"kin":(79,-40),"pdm":(76,-30),"par":(-40,72),"trad":(-40,70),"cps":(20,50)}, #18 discrimination
 {"pdm":(84,-30),"kin":(79,-40),"sxr":(66,-10),"gcf":(-50,76),"dav":(-30,70),"trad":(-30,58)}, #19 power exchange
 {"dav":(-20,84),"cps":(10,76),"kin":(78,-20),"pdm":(70,-10),"gcf":(-30,72),"thr":(40,50)}, #20 coercive control
 {"spf":(86,-40),"pdm":(76,-20),"kin":(70,-20),"gcf":(-60,79),"abo":(-40,72),"trad":(-20,30)}, #21 feminists submit
 {"trad":(84,-50),"gcf":(-60,79),"spf":(-30,76),"thr":(-20,70),"sxed":(-40,74),"pdm":(-20,60)}, #22 dominance scripts
 {"pdm":(-20,84),"swk":(79,-10),"abo":(66,-20),"spf":(60,0),"cps":(-10,62)}, #23 pro-domme
 {"lon":(82,-20),"dav":(76,-10),"gcf":(70,-10),"spf":(-30,72),"sxr":(-10,66),"poly":(-20,60)}, #24 age gaps
 {"trad":(86,-50),"poly":(-50,79),"sxr":(-10,72),"lon":(50,20),"spf":(-30,70),"thr":(20,50)}, #25 monogamy
 {"poly":(88,-30),"trad":(-50,74),"gcf":(-20,60),"sxr":(50,20),"spf":(66,0)}, #26 multi-partner
 {"poly":(-30,84),"spf":(10,70),"thr":(60,20),"lon":(58,10)}, #27 hierarchy
 {"spf":(84,-20),"poly":(79,-30),"thr":(60,30),"trad":(-50,78),"lon":(-10,60)}, #28 opening
 {"ace":(90,-40),"sxr":(76,-10),"trad":(-20,56),"psy":(40,58),"lon":(50,20)}, #29 asexuality
 {"sxr":(82,-30),"poly":(76,-30),"spf":(75,-10),"trad":(-10,62),"cps":(60,10)}, #30 adultery
 {"who":(90,-50),"nhs":(79,-20),"stid":(76,-20),"par":(-30,70),"trad":(-20,60),"sxed":(60,-20)}, #31 HPV
 {"hiv":(90,-50),"stid":(78,-10),"who":(75,10),"nhs":(60,58),"trad":(-10,56)}, #32 PrEP
 {"hiv":(88,-60),"who":(70,-30),"stid":(65,-20),"swk":(70,-30),"trad":(-30,62),"abo":(-10,58),"cps":(-10,60)}, #33 HIV law
 {"stid":(82,-20),"hiv":(70,-10),"who":(-10,72),"nhs":(20,65),"sxr":(50,30)}, #34 doxy
 {"stid":(84,-20),"nhs":(70,10),"hiv":(60,30),"kin":(70,-10),"poly":(72,-10),"sxr":(30,40),"swk":(-10,60)}, #35 STI talk
 {"sxed":(90,-60),"who":(79,-40),"par":(-40,74),"trad":(-30,70),"sxr":(70,-20),"stid":(65,-10)}, #36 CSE
 {"swk":(92,-70,-90),"abo":(-80,79,-20),"gcf":(-60,72,0),"trad":(-50,40,65),"hiv":(70,-30,-60),"who":(65,-20,-50),"sxr":(55,0,-50),"pdm":(76,-30,-70)}, #37 sex work law
 {"dat":(86,-30),"lon":(-30,74),"trad":(-40,72),"sxr":(30,50),"poly":(60,-10)}, #38 dating apps
 {"lon":(84,-20),"trad":(72,-20),"sxr":(-10,66),"dat":(-20,60)}, #39 recession
 {"lon":(82,58),"gcf":(78,-20),"abo":(76,-30),"trad":(40,60),"sxr":(60,40)}, #40 owed sex
 {"gcf":(-50,84),"spf":(79,-40),"abo":(-30,76),"trad":(-20,60),"sxed":(60,-10),"kin":(66,-30)}, #41 sex-positive/critical
 # Positions and Preferences (added 2026-12-02, directed correction)
 {"col":(84,-30),"trad":(-30,66),"ace":(-20,50),"thr":(60,40),"sxr":(50,40),"spf":(62,-10),"dat":(40,0)}, #42 variety
 {"col":(70,40,30),"thr":(30,76,40),"gcf":(10,40,82),"sxed":(66,60,40),"sxr":(50,60,40),"spf":(40,66,50),"trad":(20,30,-40)}, #43 orgasm gap
 {"hiv":(20,82,-20),"spf":(66,50,-30),"kin":(62,50,-30),"sxr":(30,60,10),"thr":(10,50,60),"stid":(30,60,0),"trad":(0,0,40)}, #44 top/bottom
 {"gcf":(82,-40),"abo":(70,-20),"trad":(60,-10),"sxr":(-20,72),"spf":(-30,70),"col":(-10,66),"kin":(-10,60)}, #45 who is on top
 {"col":(85,-30),"ico":(76,-30),"kin":(74,-40),"stid":(60,-10),"thr":(70,-10),"trad":(-20,62),"lon":(20,40),"dat":(30,20)}, #46 talking
 {"pht":(86,-30),"nhs":(72,-10),"who":(66,-10),"thr":(70,0),"stid":(60,10),"trad":(-10,60),"par":(-10,58),"psy":(50,20)}, #47 adapting
]
for i,k,v in [(1,"col",(30,60)),(2,"col",(70,-10)),(8,"col",(60,20)),(28,"col",(50,30)),(36,"col",(70,-30)),(41,"col",(66,-20)),
                (1,"pht",(-10,60)),(2,"pht",(50,30)),(31,"pht",(60,-10)),(36,"pht",(60,-20))]:
    assert k not in MV[i-1]; MV[i-1][k]=v
assert len(MV)==len(T),(len(MV),len(T))
def sec(*idx): return ", ".join(f"3.{i}" for i in idx)
def a(k,name,about,me,holds,openv,closed):
    r=[];cent=[]
    for i,t in enumerate(T):
        n=len(t["poles"]); v=MV[i].get(k)
        if v is None: v=(0,)*n; o=50
        else: o=round(100-0.7*max(abs(x) for x in v))
        assert len(v)==n,(k,i); r.append(",".join(str(x) for x in v)+f"|{o}")
        if max(v)>=80: cent.append(i+1)
    assert len(cent)<=3,(k,cent)
    why=(f"Holds that {holds} (§{sec(*cent)})." if cent else f"Central on no topic; {holds}.")
    A[ID[k]]=dict(name=name,about=about,me=me,why=why,open=openv,closed=closed,r=r)
a("who","The WHO Sexual Health Officer","Works on sexual health guidance at the World Health Organization (institutional).","Sexual health is part of health.",
 "BDSM interest is not a disorder in itself and that HPV vaccination should be routine","Receptive to free PrEP and comprehensive sexuality education.","Closed to diagnosing consensual variation.")
a("nhs","The NHS Sexual-Health Commissioner","Commissions sexual-health services in the NHS (institutional).","Services people will actually use.",
 "it leans toward HPV vaccination for all, low-barrier PrEP and testing talk, and toward caution on doxycycline","Receptive to routine prevention.","Closed to unfunded promises.")
a("cps","The Crown Prosecutor","Prosecutes sexual and violent offences for the Crown Prosecution Service (institutional).","Consent is a choice made with freedom and capacity.",
 "consent is no defence to serious harm and that existing consent law already covers condom removal","Receptive to the strangulation offence with its consent defence.","Closed to a general 'rough sex' defence.")
a("thr","The Sex Therapist","Accredited psychosexual therapist working with couples.","Desire is a conversation.",
 "desire is often responsive, that mismatched desire is a shared task and that kink is a normal variation","Receptive to opening relationships with care.","Closed to frequency targets.")
a("sxr","The Sex Researcher","Academic researcher on sexual behaviour and fantasy.","Data before judgment.",
 "gains from more sex level off, that unusual fantasies are common and that adultery should not be a crime","Receptive to evidence on kink and asexuality.","Closed to moral panic.")
a("psy","The Clinical Psychiatrist","Hospital psychiatrist who assesses sexual-behaviour problems.","Diagnose distress, not difference.",
 "compulsive sexual behaviour is a mental disorder","Receptive to classing kink as non-pathological unless harmful.","Closed to treating every high libido as illness.")
a("kin","The Kink Educator","Runs workshops and community safety training for a BDSM organisation.","Negotiate, consent, debrief.",
 "advance consent with a safeword can be valid, that risk-aware consensual kink is the right frame and that kink belongs at Pride","Receptive to protection from discrimination.","Closed to treating kink as illness.")
a("pdm","The Professional Dominatrix","Runs a professional domination studio (business claims labelled).","Power, freely given.",
 "erotic power exchange can be healthy and that professional domination is a service distinct from prostitution","Receptive to decriminalised sex work.","Closed to the view that submission is always harm.")
a("ico","The Intimacy Coordinator","Coordinates intimate scenes on film and TV sets.","Choreographed, agreed, safe.",
 "intimacy coordinators should be required for intimate scenes","Receptive to enthusiastic-consent norms.","Closed to improvised intimate scenes.")
a("dav","The Domestic-Abuse Campaigner","Campaigns on domestic abuse and sexual violence for a charity (organisation claims labelled).","Name the harm.",
 "enthusiastic consent should be the standard, that strangulation should be a crime regardless of consent and that full-time power exchange can mask coercive control","Receptive to affirmative-consent law.","Closed to a 'rough sex' defence.")
a("gcf","The Sex-Critical Feminist","Writer and campaigner in the sex-critical feminist tradition.","Desire has a politics.",
 "feminism should critique sexual culture","Receptive to the Nordic model and affirmative consent.","Closed to the claim that all choice is liberation.")
a("spf","The Sex-Positive Feminist","Writer and podcaster in the sex-positive feminist tradition.","Pleasure is political too.",
 "kink should be protected from discrimination, that feminists can submit and that opening a relationship can strengthen it","Receptive to kink at Pride and decriminalised sex work.","Closed to policing women's desire.")
a("sxed","The Sex Educator","Designs relationships and sex education for schools.","Accurate, age-appropriate, inclusive.",
 "schools should teach comprehensive sexuality education","Receptive to enthusiastic consent.","Closed to abstinence-only teaching.")
a("par","The Parental-Rights Advocate","Campaigns for parents' say over schooling.","Parents first.",
 "it leans toward keeping kink out of Pride, parental opt-in for HPV and abstinence-focused teaching","Receptive to concerns about pornography.","Closed to adult content in public events.")
a("hiv","The HIV Activist","Organises for HIV prevention and against stigma.","Undetectable means untransmittable.",
 "PrEP should be free and easy to get and that HIV-specific crimes should be repealed","Receptive to doxycycline and testing talk.","Closed to criminalising status.")
a("stid","The Sexual-Health Consultant","Consultant physician in a genitourinary medicine clinic.","Test, treat, talk.",
 "doxycycline after sex should be offered to those at higher risk and that sharing test status before sex should be the norm","Receptive to PrEP and HPV vaccination.","Closed to stigma as prevention.")
a("swk","The Sex-Worker Organiser","Organises sex workers for rights and safety (organisation claims labelled).","Rights, not rescue.",
 "sex work should be decriminalised","Receptive to classing professional domination as sex work.","Closed to the Nordic model.")
a("abo","The Nordic-Model Abolitionist","Campaigns to criminalise buying sex (organisation claims labelled).","End demand.",
 "rape law should turn on affirmative consent","Receptive to the view that pornography harms.","Closed to full decriminalisation.")
a("trad","The Social-Conservative Writer","Columnist on family, faith and sexual ethics.","Restraint is freedom.",
 "pornography harms, that men should lead in sex and relationships and that monogamy is the best norm","Receptive to keeping Pride family-friendly.","Closed to recognising multi-partner relationships.")
a("poly","The Polyamory Advocate","Organises for recognition of multi-partner families.","Love isn't a finite resource.",
 "multi-partner relationships should be recognised and that relationships need not be ranked","Receptive to opening relationships and testing talk.","Closed to monogamy as the only norm.")
a("ace","The Asexual Community Organiser","Runs an asexual visibility network.","Not broken, just ace.",
 "asexuality is an orientation","Receptive to the view that no one owes sex to bridge a desire gap.","Closed to pathologising low desire by default.")
a("dat","The Dating-App Product Lead","Product lead at a dating company (company claims labelled).","Connection at scale.",
 "dating apps have made dating better","Receptive to safety features.","Closed to treating apps as the cause of loneliness.")
a("lon","The Loneliness Researcher","Studies loneliness and relationships.","Connection is health.",
 "large age gaps are a concern in themselves, that the sex recession is real and worrying, and that no one is owed sex","Receptive to loneliness policy.","Closed to entitlement narratives.")
a("col","The Sex-Advice Columnist","Writes a long-running sex and relationships advice column (the column's own claims labelled).","Ask for what you want.",
 "variety in positions matters and that partners should say out loud what they like","Receptive to shared work on mismatched desire.","Closed to treating sex talk as unromantic.")
a("pht","The Pelvic-Health Physiotherapist","Physiotherapist treating pelvic and back pain, including pain during sex.","Comfort first, then confidence.",
 "clinicians should raise adaptations such as different positions when pain, pregnancy or age make sex harder","Receptive to routine sexual-health care.","Closed to leaving pain during sex unasked about.")
assert list(A)==[ID[k] for k in ORDER]
