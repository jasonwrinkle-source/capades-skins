# Discourse archetypes (Nole / Grok Bot independent run, 2026-12-02).
# Ratings authored as a per-topic matrix, serialised to the standard "a,b[,c,d]|openness" strings.
# Design rule (owner ruling 15): exactly one 80+ holder per topic; no archetype central on more than 3.
# Openness is derived: 100 - 0.7 x the holder's largest |advocacy| on the topic (firmer holders are less open); default 50.
# Ratings are stances on evidence, norms and practice; they describe positions, not any real person's views.
from topics import T
A = {}
ORDER=["bbc","ifcn","uchi","dfe","cpd","wal","rhet","plat","spw","camp","mpsy","argt","coach","circ","scom","misr","jrn","col","delib","canv","brid","just","fsa","act","sat","ther","civt","mod","user","agon"]
ID={k:"disc-"+v for k,v in dict(bbc="bbc-editorial-standards-adviser",ifcn="ifcn-signatory-fact-checker",uchi="university-free-expression-officer",
 dfe="dfe-schools-guidance-official",cpd="debate-commission-official",wal="senedd-standards-official",rhet="rhetoric-teacher",
 plat="socratic-philosophy-tutor",spw="political-speechwriter",camp="campaign-strategist",mpsy="moral-psychologist",
 argt="argumentative-theory-scientist",coach="public-forum-debate-coach",circ="circuit-policy-debater",scom="science-communicator",
 misr="misinformation-researcher",jrn="investigative-journalist",col="opinion-columnist",delib="deliberation-scholar",
 canv="deep-canvasser",brid="bridge-building-organiser",just="social-justice-organiser",fsa="free-speech-advocate",
 act="campus-activist",sat="political-satirist",ther="trauma-therapist",civt="civics-teacher",mod="online-community-moderator",
 user="everyday-social-media-user",agon="agonist-political-theorist").items()}
MV=[
 {"rhet":(84,-30,40),"plat":(-40,78,10),"civt":(30,10,66),"spw":(72,-20,40),"misr":(-10,50,40),"sat":(20,30,58)}, #1 rhetoric
 {"spw":(82,30,-40),"scom":(30,70,10),"misr":(-20,50,66),"plat":(-40,20,60),"camp":(76,20,-30),"ther":(40,62,-10)}, #2 emotion
 {"camp":(82,-20,40),"scom":(-10,72,50),"jrn":(30,30,62),"canv":(74,-20,30),"misr":(-10,40,58)}, #3 stories
 {"mpsy":(86,-30),"just":(-30,66),"plat":(-20,58),"canv":(70,-10),"brid":(72,-20),"camp":(66,-10)}, #4 reframe
 {"plat":(-30,82,-10),"jrn":(30,20,72),"scom":(70,-10,20),"misr":(60,0,40),"act":(-10,-20,66),"civt":(20,62,20)}, #5 who
 {"argt":(30,-20,86),"camp":(64,-30,10),"plat":(-40,70,20),"coach":(40,10,60),"delib":(-10,40,66)}, #6 win/truth
 {"misr":(-40,82),"camp":(72,-20),"spw":(66,-10),"plat":(-30,70),"scom":(-10,60)}, #7 repetition
 {"brid":(82,-20,-30),"canv":(30,64,-10),"just":(-20,40,60),"act":(-10,40,58),"coach":(72,0,-20),"plat":(76,-10,0)}, #8 steelman
 {"civt":(82,-30),"argt":(-20,70),"user":(10,56),"rhet":(66,-10),"coach":(60,10)}, #9 fallacies
 {"scom":(84,-20,10),"misr":(40,62,10),"brid":(10,10,66),"delib":(10,10,60),"fsa":(70,-40,20),"plat":(66,-30,30)}, #10 burden
 {"scom":(30,82,-30),"jrn":(70,30,-20),"user":(-10,10,60),"misr":(40,76,-30),"ifcn":(72,30,-30),"mod":(10,30,58)}, #11 bad claims
 {"argt":(-30,82),"camp":(66,-20),"spw":(60,-10),"scom":(-20,74),"mpsy":(-20,70)}, #12 admit
 {"just":(-30,82),"mpsy":(70,-10),"delib":(66,-10),"act":(-20,74),"brid":(72,-20),"argt":(60,10)}, #13 humility
 {"agon":(84,-30,20),"brid":(-20,72,40),"delib":(-10,40,70),"coach":(72,-20,40),"just":(60,-10,10),"civt":(20,20,62)}, #14 argument culture
 {"coach":(86,-40),"plat":(-20,66),"circ":(74,-30),"civt":(64,-10),"act":(-10,58)}, #15 both sides
 {"circ":(86,-40),"coach":(-30,66),"civt":(-20,60),"rhet":(-10,62)}, #16 speed
 {"fsa":(82,-50,20),"misr":(10,-20,76),"scom":(-10,30,70),"just":(-40,64,0),"act":(-30,62,0),"plat":(70,-30,10)}, #17 cranks
 {"col":(-10,30,82),"camp":(72,10,-20),"jrn":(10,66,30),"argt":(-10,60,20),"spw":(60,-10,20)}, #18 TV debates
 {"cpd":(90,-40,-60),"camp":(-30,70,20),"spw":(-10,40,60),"jrn":(66,10,-30),"col":(30,40,10)}, #19 who runs
 {"ifcn":(82,-40),"col":(-20,70),"cpd":(10,62),"jrn":(70,-20),"fsa":(-30,66)}, #20 moderators
 {"act":(-30,82,40),"brid":(74,-20,10),"just":(-10,60,72),"uchi":(60,30,-20),"fsa":(40,20,-30),"civt":(66,10,30)}, #21 civility
 {"sat":(88,-40),"brid":(-20,70),"mod":(-10,62),"fsa":(70,-30),"col":(60,-10)}, #22 ridicule
 {"just":(10,84),"act":(72,-10),"brid":(-20,76),"ther":(-10,70),"mod":(30,40)}, #23 call out/in
 {"fsa":(-40,86,-30),"act":(72,-40,40),"col":(-10,20,62),"jrn":(10,30,60),"agon":(40,-10,50),"uchi":(-10,66,0)}, #24 cancel
 {"ther":(-40,84,10),"act":(72,-40,30),"civt":(20,10,66),"fsa":(-40,70,10),"uchi":(-20,40,60)}, #25 warnings
 {"user":(-30,82),"brid":(76,-30),"canv":(66,-10),"mpsy":(20,40)}, #26 family
 {"uchi":(-50,90),"act":(76,-40),"fsa":(-40,79),"just":(60,-20)}, #27 heckling
 {"misr":(82,-40,40),"col":(-10,60,30),"jrn":(30,10,62),"camp":(-10,20,64),"ifcn":(76,-30,20),"scom":(70,-20,30)}, #28 corrections
 {"ifcn":(88,-40,-10),"col":(-20,72,30),"bbc":(30,10,62),"jrn":(70,-10,10),"fsa":(-20,60,40)}, #29 fact-checkers
 {"bbc":(-40,90),"fsa":(70,-30),"scom":(-30,76),"misr":(-30,72),"col":(60,-10)}, #30 balance
 {"jrn":(84,-30),"bbc":(-20,72),"ifcn":(20,66),"col":(70,-10),"act":(66,-20)}, #31 lie
 {"wal":(88,-40,40),"fsa":(-60,78,-10),"jrn":(-10,50,58),"col":(-30,70,20),"uchi":(-40,60,10),"delib":(20,10,56)}, #32 sanction
 {"scom":(82,-20),"misr":(70,-10),"col":(-20,66),"fsa":(-30,62),"plat":(-10,60)}, #33 experts
 {"delib":(88,-30,30),"agon":(-20,66,30),"col":(10,30,62),"mpsy":(30,10,60),"brid":(70,-10,20)}, #34 delib polls
 {"mpsy":(80,-10,40),"delib":(-20,76,40),"argt":(30,40,72),"agon":(40,-30,30),"brid":(-10,70,20)}, #35 group talk
 {"canv":(90,-30),"camp":(30,64),"col":(-10,58),"mpsy":(60,20),"brid":(72,-10)}, #36 long conversation
 {"brid":(86,-40),"agon":(-30,78),"act":(-20,66),"delib":(70,0),"canv":(66,-10)}, #37 dialogue groups
 {"col":(82,-20),"user":(-20,64),"mod":(10,62),"brid":(74,10),"fsa":(76,-20),"plat":(70,-10)}, #38 seek other side
 {"canv":(82,-20),"coach":(-10,62),"spw":(-10,60),"ther":(78,-20),"brid":(76,-10)}, #39 listen
 {"uchi":(88,-40),"act":(-40,74),"just":(-30,66),"fsa":(76,-30),"agon":(-20,40)}, #40 universities
 {"dfe":(90,-40,-30),"civt":(70,30,-40),"just":(-30,62,-20),"act":(-30,60,-20),"user":(10,-10,60),"bbc":(66,-30,0)}, #41 schools
 {"mod":(30,-20,84),"jrn":(66,-10,40),"sat":(60,-20,10),"user":(-10,58,0),"col":(10,60,20),"ther":(-10,30,62)}, #42 comments
 {"mod":(-30,80),"sat":(72,-20),"act":(64,-10),"ther":(-30,72),"brid":(-30,70)}, #43 pile-ons
 {"user":(-20,80),"mod":(66,-10),"fsa":(62,-20),"sat":(40,20),"ther":(-10,60)}, #44 strangers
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
a("bbc","The BBC Editorial Standards Adviser","Advises programme makers on the BBC's impartiality guidelines (institutional).","Due weight, not false balance.",
 "news should weigh views by evidence, not give them equal airtime","Receptive to narrow, checkable fact-checks.","Closed to false equivalence.")
a("ifcn","The IFCN Signatory Fact-Checker","Works at a fact-checking organisation bound by the International Fact-Checking Network's code (institutional; organisation claims labelled).","One standard for every claim.",
 "moderators should correct false claims live and fact-checkers should rate politicians' statements","Receptive to evidence on which corrections work.","Closed to taking sides on policy.")
a("uchi","The University Free-Expression Officer","Applies a university's Chicago-style free-expression statement and Kalven-style neutrality policy (institutional).","Contest ideas; never obstruct.",
 "heckling that stops a talk violates others' freedom and universities should stay neutral as institutions","Receptive to the claim that cancel culture chills speech.","Closed to using civility to close discussion.")
a("dfe","The DfE Schools Guidance Official","Writes UK Department for Education guidance on political impartiality in schools (institutional).","Balanced, never partisan.",
 "schools must present controversial issues in a balanced way","Receptive to teaching pupils to discuss disagreement.","Closed to teachers promoting partisan views.")
a("cpd","The Debate Commission Official","Works for a nonpartisan commission that sponsors general-election debates (institutional; organisation claims labelled).","Debates belong to voters.",
 "an independent commission should run election debates","Receptive to neutral moderators.","Closed to campaigns setting the rules alone.")
a("wal","The Senedd Standards Official","Works on member standards and election conduct in the Welsh Parliament (institutional).","Honesty is a duty of office.",
 "knowing deception in elections should be an offence","Receptive to parliamentary sanctions too.","Closed to treating political lies as free speech only.")
a("rhet","The Rhetoric Teacher","Teaches classical rhetoric and public speaking.","Truth needs a voice.",
 "rhetoric serves truth","Receptive to teaching fallacies.","Closed to treating all persuasion as manipulation.")
a("plat","The Socratic Philosophy Tutor","Runs dialogue-based philosophy seminars.","Follow the argument.",
 "an argument should be judged on its merits alone, not by who makes it","Receptive to steelmanning and to knowing the other side.","Closed to winning by technique.")
a("spw","The Political Speechwriter","Writes speeches for elected politicians.","Move the room.",
 "emotional appeals are a legitimate part of persuasion","Receptive to repetition and stories.","Closed to dry recitals of figures.")
a("camp","The Campaign Strategist","Runs persuasion campaigns for parties and causes.","Meet voters where they are.",
 "stories persuade better than statistics","Receptive to moral reframing and repetition.","Closed to the claim that debates are mere theatre.")
a("mpsy","The Moral Psychologist","Studies moral intuitions and political persuasion.","Values first, then facts.",
 "arguments should be reframed in the audience's values and like-minded groups drift to extremes","Receptive to humility.","Closed to purely factual persuasion.")
a("argt","The Argumentative-Theory Scientist","Cognitive scientist who studies reasoning as a social tool.","Reason is for arguing.",
 "people argue to win but groups still find the truth, and admitting error builds credibility","Receptive to diverse groups.","Closed to the lone-genius model of reasoning.")
a("coach","The Public Forum Debate Coach","Coaches high-school debaters in a current-events format.","Learn both sides.",
 "switching sides is good training","Receptive to judging debate as public persuasion.","Closed to debate as pure speed.")
a("circ","The Circuit Policy Debater","Competes in fast, technical college policy debate.","Depth over polish.",
 "fast, technical debate is a legitimate skill","Receptive to switch-side debating.","Closed to lay judging.")
a("scom","The Science Communicator","Explains science to the public.","Say what the evidence says.",
 "claimants carry the burden of proof, the technique should be exposed rather than every claim, and experts should present the consensus","Receptive to statistics and tested rebuttal methods.","Closed to giving cranks a stage without preparation.")
a("misr","The Misinformation Researcher","Studies how false claims spread and how corrections work.","Measure what works.",
 "repetition corrodes thought and corrections do work","Receptive to tested rebuttal techniques.","Closed to the claim that facts never matter.")
a("jrn","The Investigative Journalist","Reports on politics and public life.","Plain words for plain facts.",
 "journalists should call a knowing falsehood a lie","Receptive to keeping comment sections.","Closed to euphemism.")
a("col","The Opinion Columnist","Writes a weekly political column.","Read the other side.",
 "TV election debates are mostly theatre and people should seek out opposing views","Receptive to the claim that fact-check ratings carry bias.","Closed to moderators acting as players.")
a("delib","The Deliberation Scholar","Researches deliberative polls and citizens' panels.","Informed publics think differently.",
 "deliberative polls show what an informed public would think","Receptive to structured, diverse discussion.","Closed to the claim that publics cannot deliberate.")
a("canv","The Deep Canvasser","Trains volunteers in long, non-judgmental doorstep conversations.","Listen, then share.",
 "a long conversation can durably change minds and listening comes first","Receptive to stories and reframing.","Closed to arguments alone.")
a("brid","The Bridge-Building Organiser","Runs cross-partisan dialogue workshops (organisation claims labelled).","See the person, not the party.",
 "steelmanning comes first and cross-party dialogues reduce hostility","Receptive to talking politics in families.","Closed to ridicule and pile-ons.")
a("just","The Social-Justice Organiser","Organises community campaigns for marginalised groups.","Hold firm, call in.",
 "conviction is needed and harm should be called in privately where possible","Receptive to the view that power changes civility's demands.","Closed to false balance on rights.")
a("fsa","The Free-Speech Advocate","Works for a free-expression organisation (organisation claims labelled).","More speech, not less.",
 "experts should debate cranks in the open and cancel culture is disproportionate punishment","Receptive to institutional neutrality.","Closed to criminalising political lies.")
a("act","The Campus Activist","Student organiser in protest movements.","Comfort is not neutral.",
 "civility demands can silence people","Receptive to heckling as protest and to content warnings.","Closed to neutrality on injustice.")
a("sat","The Political Satirist","Writes and performs political comedy.","Laughter is an argument.",
 "ridicule is a legitimate way to argue","Receptive to dunking on bad posts.","Closed to tone rules.")
a("ther","The Trauma Therapist","Clinical psychologist who treats trauma.","Approach, don't avoid.",
 "content warnings do not help and may harm","Receptive to listening first.","Closed to avoidance as a default.")
a("civt","The Civics Teacher","Teaches citizenship and debate in a secondary school.","Teach how, not what.",
 "naming fallacies is a useful skill","Receptive to balanced presentation.","Closed to steering clear of controversy.")
a("mod","The Online Community Moderator","Volunteer moderator of a large discussion forum.","Rules make room for talk.",
 "comment sections should be kept with active moderation and pile-ons are cruel","Receptive to arguing for onlookers.","Closed to unmoderated free-for-alls.")
a("user","The Everyday Social Media User","Reads and posts on social media most days.","Keep the peace.",
 "politics is best kept off the family table and arguing with strangers online is mostly pointless","Receptive to ignoring bad claims.","Closed to endless online arguments.")
a("agon","The Agonist Political Theorist","Academic who argues conflict is central to democracy.","Adversaries, not enemies.",
 "clash sharpens public thinking","Receptive to the view that dialogue groups paper over conflict.","Closed to consensus as the only goal.")
assert list(A)==[ID[k] for k in ORDER]
