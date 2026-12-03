# Meta-Indaba archetypes (Nole / Grok Bot independent run, 2026-12-02).
# Ratings authored as a per-topic matrix, serialised to the standard "a,b[,c,d]|openness" strings.
# Design rule (owner ruling 15): exactly one 80+ holder per topic; no archetype central on more than 3.
# Openness is derived: 100 - 0.7 x the holder's largest |advocacy| on the topic (firmer holders are less open); default 50.
# Ratings are stances on evidence, norms and practice; they describe positions, not any real person's views.
from topics import T
A = {}
ORDER=["unfccc","wto","ietf","qclerk","ipcc","fgc","elder","sa","soc","hol","act","fem","parl","ceo","gpsy","opsy","rj","cmed","pmed","delib","sort","coop","skept","cult","dis","rad"]
ID={k:"mind-"+v for k,v in dict(unfccc="cop-presidency-negotiation-official",wto="wto-council-chair",ietf="ietf-working-group-chair",
 qclerk="quaker-yearly-meeting-clerk",ipcc="ipcc-plenary-officer",fgc="future-generations-commission-officer",elder="traditional-council-elder",
 sa="south-african-reconciliation-veteran",soc="sociocracy-trainer",hol="holacracy-coach",act="activist-consensus-trainer",fem="feminist-organiser",
 parl="parliamentarian",ceo="decisive-chief-executive",gpsy="group-dynamics-psychologist",opsy="organisational-psychologist",
 rj="restorative-circle-keeper",cmed="commercial-mediator",pmed="peace-process-mediator",delib="deliberative-democrat",
 sort="citizens-assembly-organiser",coop="cooperative-member",skept="meeting-weary-manager",cult="cultural-heritage-critic",
 dis="career-dissenter",rad="radical-democracy-theorist").items()}
MV=[
 {"qclerk":(86,-40),"parl":(-30,76),"ceo":(-40,70),"act":(78,-30),"coop":(60,30),"skept":(-10,60)}, #1
 {"ietf":(-20,30,88),"wto":(10,78,20),"act":(66,-10,30),"parl":(-30,40,20),"qclerk":(40,-20,60)}, #2
 {"soc":(88,-20),"act":(-10,72),"hol":(76,-10),"qclerk":(-10,66)}, #3
 {"act":(84,30,-50),"coop":(20,76,-20),"ceo":(-60,-10,70),"parl":(-40,20,62)}, #4
 {"coop":(82,-20,-10),"qclerk":(-40,78,20),"dis":(-20,10,60),"act":(40,60,-10)}, #5
 {"unfccc":(84,-30),"qclerk":(-40,78),"ceo":(72,-30),"cult":(-10,60)}, #6
 {"cmed":(82,-30),"parl":(-10,70),"act":(70,10),"pmed":(76,-10)}, #7
 {"fem":(88,-40),"rad":(-20,66),"act":(70,-10),"parl":(72,-30)}, #8
 {"opsy":(82,-20),"ceo":(-30,66),"act":(76,-10),"gpsy":(70,-10)}, #9
 {"ceo":(82,-10,-40),"coop":(-10,72,20),"rad":(-30,20,66),"parl":(60,40,-30)}, #10
 {"qclerk":(84,-50),"parl":(-30,78),"ietf":(60,20),"ceo":(-20,62)}, #11
 {"rj":(82,-20),"skept":(-30,74),"qclerk":(79,-30),"ceo":(-40,66)}, #12
 {"sort":(88,-20,-20),"pmed":(-10,74,10),"elder":(-20,20,66),"delib":(76,0,-10),"rad":(10,-20,62)}, #13
 {"coop":(80,-30),"pmed":(10,64),"fgc":(30,60),"parl":(66,-20)}, #14
 {"fgc":(90,-40),"ceo":(-30,62),"parl":(-10,58),"delib":(66,0)}, #15
 {"elder":(84,-30),"fem":(-40,78),"rad":(-30,70),"coop":(-10,62)}, #16
 {"gpsy":(82,-30),"ceo":(-30,60),"fem":(76,-20),"sort":(70,-10)}, #17
 {"pmed":(-20,82),"delib":(70,-10),"unfccc":(60,50),"cmed":(-10,72)}, #18
 {"gpsy":(-20,84),"opsy":(66,30),"dis":(-30,79),"ceo":(60,-10)}, #19
 {"ipcc":(88,-20),"ceo":(-30,76),"dis":(78,-40),"parl":(30,40)}, #20
 {"act":(82,-20),"dis":(-20,66),"qclerk":(70,-10),"soc":(60,10)}, #21
 {"opsy":(86,-10),"dis":(-10,78),"gpsy":(70,20),"ceo":(-20,62)}, #22
 {"gpsy":(80,-30),"qclerk":(-30,74),"act":(-20,70),"dis":(76,-20)}, #23
 {"opsy":(82,-30),"ceo":(-20,60),"gpsy":(76,-20)}, #24
 {"unfccc":(82,-30),"cult":(-40,78),"elder":(40,40),"sa":(66,10)}, #25
 {"sa":(86,-30),"cult":(10,62),"rad":(-10,64),"elder":(76,-10)}, #26
 {"soc":(80,-20),"qclerk":(30,78),"act":(72,-10),"cult":(-10,58)}, #27
 {"hol":(86,-30),"skept":(-40,74),"soc":(70,-10),"ceo":(-10,60)}, #28
 {"rj":(84,-30),"fem":(-10,60),"sa":(72,-10),"parl":(-20,58)}, #29
 {"elder":(80,-20),"cult":(-30,78),"qclerk":(66,0),"sa":(60,20)}, #30
 {"pmed":(82,-20),"cmed":(-10,76),"rj":(70,-20)}, #31
 {"cmed":(84,-20),"rad":(-20,72),"pmed":(76,10),"sa":(20,60)}, #32
 {"pmed":(84,-40),"ceo":(-30,60),"sa":(76,-20),"wto":(10,40)}, #33
 {"sa":(84,-20),"pmed":(-10,66),"rj":(78,-10),"cmed":(-10,62)}, #34
 {"sa":(80,-10),"rj":(-10,62),"pmed":(70,30),"fgc":(-10,60)}, #35
 {"delib":(-30,84),"ceo":(72,-30),"unfccc":(66,-10),"ipcc":(-20,70)}, #36
 {"rad":(82,-30),"qclerk":(-30,76),"delib":(72,-10),"act":(-10,62)}, #37
 {"wto":(84,-20),"ietf":(-30,72),"unfccc":(66,-10),"cmed":(-10,60)}, #38
 {"unfccc":(86,-20),"ceo":(-20,64),"wto":(72,-10),"cmed":(10,60)}, #39
 {"skept":(84,-10),"opsy":(10,76),"ceo":(70,10),"parl":(-10,58)}, #40
 {"qclerk":(86,-30),"parl":(-20,70),"ipcc":(66,0),"ceo":(-10,62)}, #41
]
assert len(MV)==len(T),(len(MV),len(T))
def sec(*idx): return ", ".join(f"3.{i}" for i in idx)
def a(k,name,about,me,holds,openv,closed):
    r=[];cent=[]
    for i,t in enumerate(T):
        n=len(t["poles"]); v=MV[i].get(k)
        if v is None: v=(0,)*n; o=50
        else: o=round(100-0.7*max(abs(x) for x in v))
        assert len(v)==n,(k,i+1,v); r.append(",".join(str(x) for x in v)+f"|{o}")
        if max(v)>=80: cent.append(i+1)
    assert len(cent)<=3,(k,cent)
    why=(f"Holds that {holds} (§{sec(*cent)})." if cent else f"Central on no topic; {holds}.")
    A[ID[k]]=dict(name=name,about=about,me=me,why=why,open=openv,closed=closed,r=r)
a("unfccc","The COP Presidency Negotiation Official","Runs informal ministerial consultations for a UN climate conference presidency (institutional).","Everyone in, nothing agreed until all is agreed.",
 "deadlines force agreement, the indaba can travel to global talks, and nothing is agreed until everything is agreed","Receptive to constructive ambiguity.","Closed to open-ended talks with no end date.")
a("wto","The WTO Council Chair","Chairs a World Trade Organization council that decides by consensus (institutional).","No formal objection, no problem.",
 "agreements may use constructive ambiguity","Receptive to consensus as no formal objection.","Closed to forced votes among sovereign members.")
a("ietf","The IETF Working-Group Chair","Chairs an Internet Engineering Task Force working group under RFC 7282 (institutional; organisation claims labelled).","Objections answered, not counted.",
 "consensus is rough consensus, not a head count","Receptive to clear text.","Closed to deciding by numbers alone.")
a("qclerk","The Quaker Yearly Meeting Clerk","Clerks business meetings under Quaker Faith & Practice (institutional; religious body).","Seek unity; minute it in the room.",
 "consensus should be the default, the clerk should discern the sense of the meeting, and minutes should be agreed in the room","Receptive to silence and to taking time.","Closed to voting.")
a("ipcc","The IPCC Plenary Officer","Supports government approval sessions of the Intergovernmental Panel on Climate Change (institutional).","Best endeavours, then record.",
 "differing views should be recorded when consensus fails","Receptive to meetings that end without agreement.","Closed to hiding dissent.")
a("fgc","The Future Generations Commission Officer","Works for the Future Generations Commissioner for Wales (institutional).","Speak for those not yet here.",
 "the absent, including future generations, need a voice","Receptive to weighting by stake.","Closed to purely short-term decisions.")
a("elder","The Traditional Council Elder","Sits on a traditional council in Southern Africa (a type, not a person; positions follow published accounts).","Elders hold memory.",
 "elders and office-holders carry special authority and consensus-seeking is near-universal","Receptive to open gatherings.","Closed to dismissing tradition as backward.")
a("sa","The South African Reconciliation Veteran","Took part in transition-era negotiations and reconciliation work (a type).","Understanding, not vengeance.",
 "ubuntu should guide meetings, harms must be acknowledged first, and talks should wait for the ripe moment","Receptive to including spoilers.","Closed to victors' justice.")
a("soc","The Sociocracy Trainer","Trains organisations in consent decision-making (organisation claims labelled).","Good enough for now, safe enough to try.",
 "consent should replace consensus and secular groups can learn from Quaker practice","Receptive to holacracy.","Closed to unanimity rules.")
a("hol","The Holacracy Coach","Helps companies adopt holacracy (company claims labelled).","Roles, not bosses.",
 "self-governing systems make work better","Receptive to consent decisions.","Closed to top-down management.")
a("act","The Activist Consensus Trainer","Trains campaign groups in formal consensus.","Everyone's consent matters.",
 "any member may block and standing aside is a legitimate option","Receptive to techniques and structure.","Closed to majority rule in movements.")
a("fem","The Feminist Organiser","Organises in grassroots movements and writes on their structure.","Name the power.",
 "groups need explicit structure","Receptive to equal-speaking rules.","Closed to elder authority.")
a("parl","The Parliamentarian","Advises assemblies on rules of order.","Count the votes.",
 "majority rule and counting are fairer than discernment","Receptive to member chairs.","Closed to vague consensus.")
a("ceo","The Decisive Chief Executive","Runs a company and chairs its executive meetings.","Decide and move.",
 "leaders should set the agenda","Receptive to deadlines and united fronts.","Closed to endless meetings.")
a("gpsy","The Group-Dynamics Psychologist","Studies conformity, minority influence and group decisions.","Dissent makes groups smarter.",
 "rules should correct speaking gaps, real dissent beats a devil's advocate, and consensus can breed groupthink","Receptive to drawing out unshared information.","Closed to unanimity as a sign of quality.")
a("opsy","The Organisational Psychologist","Studies teams and meetings at work.","Safe teams speak up.",
 "meeting techniques help, psychological safety comes first, and meetings should draw out what only some know","Receptive to better-run meetings.","Closed to blaming individuals for silence.")
a("rj","The Restorative Circle Keeper","Keeps restorative circles in schools and justice settings.","Repair through meeting.",
 "meetings need silence and harm can be repaired in circles","Receptive to acknowledgement first.","Closed to purely punitive processes.")
a("cmed","The Commercial Mediator","Mediates business disputes.","Interests, not positions.",
 "facilitators should be neutral and negotiators should focus on interests","Receptive to evaluating the merits.","Closed to positional haggling.")
a("pmed","The Peace-Process Mediator","Mediates between governments and armed groups (a type).","Everyone who can wreck it must own it.",
 "talks may be private, mediators should facilitate, and spoilers should be included","Receptive to stakeholder tables.","Closed to excluding the excluded.")
a("delib","The Deliberative Democrat","Political theorist of deliberation.","Clarify, don't force.",
 "a meeting that ends without agreement can be legitimate","Receptive to random samples and agreeing to disagree.","Closed to deadline deals.")
a("sort","The Citizens' Assembly Organiser","Runs citizens' assemblies selected by lot.","A room like the country.",
 "random samples should sit at deliberating tables","Receptive to speaking-time rules.","Closed to self-selected meetings.")
a("coop","The Cooperative Member","Member-owner of a worker cooperative.","One member, one voice.",
 "consensus groups should fall back to a supermajority and every member should have an equal voice","Receptive to limited blocks.","Closed to weighting by capital.")
a("skept","The Meeting-Weary Manager","Mid-level manager in a large organisation.","Fewer, shorter meetings.",
 "there are too many meetings","Receptive to keeping meetings moving.","Closed to governance rituals.")
a("cult","The Cultural-Heritage Critic","Scholar of African and Indigenous traditions who warns against borrowing them.","Traditions are not tools.",
 "borrowing the indaba misuses it and consensus practices are culturally specific","Receptive to careful accounts of tradition.","Closed to universal templates.")
a("dis","The Career Dissenter","Former official who resigned over a suppressed warning.","Say it anyway.",
 "candour is a duty and dissent should be recorded","Receptive to blocking or leaving.","Closed to united fronts that hide harm.")
a("rad","The Radical-Democracy Theorist","Academic who argues conflict and difference are central to democracy.","Difference is not failure.",
 "groups can agree to disagree","Receptive to emergent agendas.","Closed to harmony that silences.")
assert list(A)==[ID[k] for k in ORDER]
