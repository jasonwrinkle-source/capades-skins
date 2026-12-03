# Meta-Indabacapades taxonomy data (Nole/Grok Bot independent run, 2026-12-02). Whole-cloth, blind.
# Stance skin about the practice of meeting: how groups decide together, who sits at the table, how dissent is handled,
# which traditions of meeting travel, how conflict is mediated and how meetings end.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Key results: fetched texts (cites.W) and registry
# works verified online (cites_verified.json); none from memory.
NS = "No reliable statistic found."
KNONE = "No published key text found that states this position in its own words; it is stated here from public argument."
CATS = [
 ("cat-rule","Consensus, Consent or Majority"),
 ("cat-proc","Facilitation and Process"),
 ("cat-seat","Who Gets a Seat"),
 ("cat-diss","Dissent and the Minority"),
 ("cat-trad","Traditions of Meeting"),
 ("cat-med","Conflict and Mediation"),
 ("cat-end","How Meetings End"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_FAC,R_QK,R_SOC,R_COOP,R_MGR=(R("facilitation"),R("Quakers"),R("Sociocracy"),R("cooperatives"),R("managers"))
from stats import *
from cites import K, W
def J(*parts): return "; ".join(p for p in parts if p)

# ---------- Consensus, Consent or Majority ----------
t("cat-rule","Consensus or Majority by Default?","When a group must decide, should its default be consensus or a majority vote?",
 "Quaker meetings, many cooperatives and activist groups decide by consensus; most parliaments, boards and clubs vote. Each side says the other produces worse decisions or worse relationships.","scale",[
 ("cons","Consensus by default","Seek a decision everyone can accept.",
  ["Voting emphasises divisions","Everyone owns the outcome","Minorities cannot simply be outvoted"],
  NS,"Evidence that consensus groups decide worse or slower with no gain in buy-in.",
  J(W["quaker"],K("mansbridge1980","sheeran1983"))),
 ("maj","Majority by default","Count heads and move on.",
  ["It is quick and clear","It treats every member equally","Consensus hands a veto to the stubborn"],
  NS,"Evidence that majority rule leaves lasting resentment or poorer decisions.",
  KNONE),
 ],[R_FAC,R_COOP])
t("cat-rule","What Counts as Consensus?","Does consensus mean everyone agrees, that nobody formally objects, or a 'rough consensus' where objections were heard and answered?",
 "The WTO treats a decision as consensual if no member present formally objects; the IETF's rough consensus says lack of disagreement matters more than agreement and is not a head count.","check",[
 ("unan","Unanimity","Everyone says yes.",
  ["Only real agreement binds everyone","It forces full persuasion"],
  NS,"Cases where unanimity rules blocked urgent action.",
  KNONE),
 ("noobj","No formal objection","Silence is consent.",
  ["It lets reluctant members abstain","It works among many parties"],
  NS,"Evidence that silent members later reject decisions.",
  W["wto"]),
 ("rough","Rough consensus","Objections answered, not counted.",
  ["Lack of disagreement matters more than agreement","Strong arguments outweigh numbers"],
  RFC,"Evidence that chairs misjudge rough consensus.",
  W["rfc7282"]),
 ],[R_FAC])
t("cat-rule","Consent Instead of Consensus?","Should groups ask whether anyone has a reasoned objection (consent, as in sociocracy) rather than whether everyone agrees?",
 "Sociocracy asks whether a proposal is within everyone's range of tolerance. Supporters say it is faster; critics say it narrows what can be raised. [Revision: Sociocracy For All web guide as fetched 2 Dec 2026.]","layers",[
 ("consent","Ask for consent","Good enough for now, safe enough to try.",
  ["Not-objecting is easier than agreeing","Decisions can be revisited"],
  NS,"Evidence that consent groups miss serious concerns.",
  J(W["sfa"],K("endenburg1998"))),
 ("full","Seek full consensus","Look for what everyone supports.",
  ["Tolerating is not the same as owning","Deep agreement lasts longer"],
  NS,"Evidence that full consensus adds nothing over consent.",
  K("sheeran1983")),
 ],[R_SOC])
t("cat-rule","Is a Single Block Legitimate?","In consensus groups, should one member be able to block a decision, should blocks be limited to core principles, or should blocks be abolished?",
 "The block is central to formal consensus; some groups limit it to proposals that go against the group's core aims.","shield",[
 ("any","Any member may block","One conscience can stop the group.",
  ["It protects deeply held minority views","It forces the group to listen"],
  NS,"Evidence that blocks are mostly used tactically.",
  W["seeds"]),
 ("limited","Only on core principles","A block is for the group, not the self.",
  ["It stops personal vetoes","It keeps blocks rare and serious"],
  NS,"Evidence that limits silence legitimate objections.",
  W["seeds_block"]),
 ("none","No blocks","No one person should hold a veto.",
  ["Vetoes reward stubbornness","Large groups cannot function"],
  NS,"Evidence that groups without blocks override minorities.",
  KNONE),
 ],[R_FAC,R_COOP])
t("cat-rule","Fall Back to a Vote?","If consensus fails, should the group fall back to a supermajority vote, keep talking, or leave the decision unmade?",
 "Some consensus groups keep an 80% or 90% vote as a backup; others say a fallback changes how people behave from the start.","clock",[
 ("super","Fall back to a supermajority","Talk first; vote if stuck.",
  ["Groups must be able to act","An overwhelming majority still protects minorities"],
  NS,"Evidence that fallbacks make people stop seeking agreement.",
  W["seeds"]),
 ("talk","Keep talking","A fallback undermines the search.",
  ["People hold out knowing a vote is coming","Unity is worth the time"],
  NS,"Evidence of decisions lost by waiting.",
  W["quaker"]),
 ("unmade","Leave it unmade","No agreement means no change.",
  ["The status quo is the safe default","Forced decisions do not hold"],
  NS,"Evidence that inaction costs more than a contested decision.",
  KNONE),
 ],[R_FAC])
t("cat-rule","Deadlines or Open-Ended Talk?","Should consensus processes run to fixed deadlines, or for as long as agreement takes?",
 "Climate summits routinely run past their scheduled close into the night; Quaker meetings may hold a matter over for months.","clock",[
 ("dead","Fixed deadlines","Pressure produces agreement.",
  ["Deadlines force trade-offs","Endless meetings exclude busy people"],
  NS,"Evidence that deadline deals unravel.",
  W["enb"]),
 ("open","As long as it takes","Unity cannot be scheduled.",
  ["Rushed agreement is false agreement","Hard matters need time"],
  NS,"Evidence that open-ended processes stall.",
  K("sheeran1983","polletta2002")),
 ],[R_FAC])

# ---------- Facilitation and Process ----------
t("cat-proc","Neutral Facilitator or Participant Chair?","Should meetings be run by a neutral facilitator, or by a chair who also takes part?",
 "Professional facilitators claim neutrality; chairs and clerks are often members with views.","hand",[
 ("neutral","A neutral facilitator","Someone who serves the process, not a side.",
  ["Neutrality builds trust","The facilitator can focus on everyone"],
  NS,"Evidence that facilitators steer outcomes.",
  K("kaner2014")),
 ("member","A member chairs","Those with a stake should run it.",
  ["Members know the context","Outsiders cost money and lack standing"],
  NS,"Evidence that member chairs bias decisions.",
  KNONE),
 ],[R_FAC])
t("cat-proc","Structure or Structurelessness?","Do groups need explicit structure and roles, or should meetings stay informal and leaderless?",
 "Freeman argued that 'there is no such thing as a structureless group' and that informal structure forms elites.","grid",[
 ("struct","Explicit structure","Name the roles and rules.",
  ["Informal structure hides power","Clear rules protect newcomers"],
  NS,"Evidence that formal structure kills participation.",
  J(W["freeman"],K("polletta2002"))),
 ("loose","Keep it informal","Rules stifle the spirit of meeting.",
  ["Formality excludes people unused to procedure","Trust grows in open talk"],
  NS,"Evidence that informal groups share power equally.",
  KNONE),
 ],[R_COOP,R_FAC])
t("cat-proc","Formal Techniques or Organic Talk?","Should meetings use techniques such as go-rounds, hand signals, talking pieces and timed turns, or let talk flow?",
 "Groups where turn-taking is more equal perform better on many tasks; others find techniques artificial.","repeat",[
 ("tech","Use techniques","Structure turns so all speak.",
  ["Equal turn-taking predicts group performance","Techniques curb dominant voices"],
  WOOL,"Evidence that techniques add nothing to outcomes.",
  K("woolley2010","kaner2014")),
 ("flow","Let talk flow","Real conversation is not a drill.",
  ["Techniques feel artificial","Good chairs manage flow without gimmicks"],
  NS,"Evidence that free talk is dominated by a few.",
  KNONE),
 ],[R_FAC])
t("cat-proc","Who Sets the Agenda?","Should a meeting's agenda be set by its leaders, by the whole group in advance, or emerge in the meeting itself?",
 "Agenda-setting decides what can be decided. Open Space and unconference formats let participants build the agenda on the day.","book",[
 ("lead","Leaders set it","Someone must prepare.",
  ["Preparation makes meetings efficient","Leaders are accountable for outcomes"],
  NS,"Evidence that leader agendas exclude key issues.",
  KNONE),
 ("group","The group sets it in advance","Everyone can add items.",
  ["It distributes power","No surprises"],
  NS,"Evidence that open agendas become unmanageable.",
  K("kaner2014")),
 ("emerge","It emerges in the room","Let what matters surface.",
  ["Energy follows real concerns","Fixed agendas miss the important"],
  NS,"Evidence that emergent agendas favour the loud.",
  KNONE),
 ],[R_FAC])
t("cat-proc","Sense of the Meeting or Count?","Should the person presiding discern and record 'the sense of the meeting', or should support be counted?",
 "Quaker clerks draft a minute of the sense of the meeting in the meeting; elsewhere a chair counts hands or hums.","eye",[
 ("sense","Discern the sense","Listen for unity, then minute it.",
  ["Counting emphasises division","The minute is tested in the room"],
  NS,"Evidence that discernment hides dissent.",
  J(W["quaker"],K("sheeran1983"))),
 ("count","Count support","Numbers keep chairs honest.",
  ["Discernment can mask the chair's preference","Counts are transparent"],
  NS,"Evidence that counting produces worse decisions.",
  KNONE),
 ],[R_QK])
t("cat-proc","Is Silence Part of the Meeting?","Should meetings make room for silence and pauses, or keep them moving?",
 "Quaker business meetings hold silence between contributions; most workplace meetings treat silence as wasted time.","sun",[
 ("silence","Make room for silence","Silence lets people think and listen.",
  ["The silent help develop the sense of the meeting","Pauses slow reactive speech"],
  NS,"Evidence that silence lowers meeting quality.",
  W["quaker_silent"]),
 ("move","Keep it moving","Time is scarce.",
  ["Silence feels awkward to many","Meetings already run long"],
  LUONG,"Evidence that pauses improve decisions.",
  K("luong2005")),
 ],[R_QK,R_MGR])

# ---------- Who Gets a Seat ----------
t("cat-seat","Random Sample, Stakeholders or Open Door?","Who should sit at a deliberating table: a random sample of the public, the organised stakeholders, or whoever chooses to come?",
 "Citizens' assemblies use sortition; negotiations seat stakeholders; open meetings let anyone come, which favours those with time. [Revision: citizens' assembly practice is spreading; as of 2 Dec 2026.]","grid",[
 ("lot","A random sample","Sortition makes a mini-public.",
  ["It mirrors the population","It escapes organised interests"],
  NS,"Evidence that random members defer to experts and organisers.",
  K("dryzek2006")),
 ("stake","The stakeholders","Those who must implement it.",
  ["Stakeholders can deliver","They know the issue"],
  KEW,"Evidence that stakeholder tables entrench incumbents.",
  K("kew2008")),
 ("open","Open to all","Anyone who cares can come.",
  ["No one is shut out","An indaba is open to all who attend"],
  NS,"Evidence that open meetings are dominated by the few.",
  W["reuters"]),
 ],[R_FAC])
t("cat-seat","Equal Voice or Weighted by Stake?","Should every participant have an equal voice, or should those most affected or invested count for more?",
 "Cooperatives use one member, one vote; companies weight by shares; affected communities ask for extra weight.","scale",[
 ("equal","Equal voice","One person, one voice.",
  ["Equality is the point of meeting","Weighting invites capture"],
  NS,"Evidence that equal voice ignores those most affected.",
  KNONE),
 ("stake","Weighted by stake","Those who bear more should count more.",
  ["Consequences fall unequally","It reflects commitment"],
  NS,"Evidence that weighting serves the powerful.",
  K("mansbridge2010")),
 ],[R_COOP])
t("cat-seat","A Seat for the Absent?","Should meetings give formal voice to those affected but absent, such as future generations, through a commissioner or empty chair?",
 "Wales has a statutory Future Generations Commissioner; critics say only the present can speak, and proxies speak for themselves.","link",[
 ("proxy","Give them a voice","Someone should speak for the absent.",
  ["Decisions bind people not yet born","Law can require long-term thinking"],
  NS,"Evidence that proxies change nothing.",
  W["wfg"]),
 ("present","Only those present","Proxies speak for themselves.",
  ["No one can know future preferences","Proxies add unelected power"],
  NS,"Evidence that unrepresented interests are routinely ignored.",
  KNONE),
 ],[R_FAC])
t("cat-seat","Elders First or Equals?","In a meeting, should elders and office-holders carry special authority, as in traditional councils, or should all speak as equals?",
 "A Reuters report on the COP21 indaba described traditional indabas as open to all, with principal elders and headmen at the table. Egalitarian groups reject special authority.","seal",[
 ("elder","Elders carry authority","Experience and office deserve weight.",
  ["Elders hold memory","Office-holders are accountable"],
  NS,"Evidence that elder authority silences the young.",
  W["reuters"]),
 ("equals","All speak as equals","Status should not decide.",
  ["Authority silences others","Good ideas come from anywhere"],
  NS,"Evidence that egalitarian meetings stall.",
  KNONE),
 ],[R_FAC],risk=True)
t("cat-seat","Rules for Equal Speaking Time?","Should meetings adopt rules (decision rules, quotas, timed turns) to correct gender and status gaps in who speaks?",
 "Women speak less in many deliberating groups, but the gap disappeared under unanimous rule with few women or majority rule with many.","speaker",[
 ("rules","Adopt corrective rules","Design closes the gap.",
  ["Decision rules change who speaks","Equal turn-taking helps groups"],
  KARP,"Evidence that such rules make no difference.",
  K("karpowitz2012","woolley2010")),
 ("none","No special rules","Let merit and interest decide.",
  ["Rules feel patronising","Quiet people may prefer quiet"],
  NS,"Evidence that gaps close without rules.",
  KNONE),
 ],[R_FAC],risk=True)
t("cat-seat","Open or Closed Doors?","Should meetings be open to observers and the press, or held in private or under the Chatham House Rule?",
 "The Chatham House Rule lets people use what was said without naming who said it; transparency advocates want records.","lock",[
 ("open","Open doors","Sunlight keeps meetings honest.",
  ["Publics have a right to see decisions made","Secrecy breeds suspicion"],
  NS,"Evidence that openness makes people posture.",
  W["enb"]),
 ("closed","Private or unattributed","People speak freely when unnamed.",
  ["It lets people speak as individuals","Positions soften off the record"],
  NS,"Evidence that private talk produces worse deals.",
  W["chatham"]),
 ],[R_FAC])

# ---------- Dissent and the Minority ----------
t("cat-diss","Devil's Advocate or Real Dissent?","Should groups assign a devil's advocate to test decisions, or rely on, and protect, people who genuinely disagree?",
 "Experiments found authentic dissenters stimulate more and better ideas than role-played ones.","mask",[
 ("devil","Assign a devil's advocate","Institutionalise challenge.",
  ["It guarantees someone challenges","It depersonalises conflict"],
  NS,"Evidence that assigned challengers are ignored.",
  K("schweiger1986")),
 ("real","Protect real dissent","Authentic minorities do the work.",
  ["The authentic minority was superior","Role-play is discounted"],
  NEM,"Evidence that assigned advocates match real dissent.",
  K("nemeth2001","nemeth1986")),
 ],[R_MGR])
t("cat-diss","Record Dissent or Present a United Front?","When a group decides, should minority views be recorded (minority reports, recorded objections), or should the group speak with one voice?",
 "The IPCC records differing views when consensus fails; many boards and cabinets keep collective responsibility.","book",[
 ("record","Record dissent","Let the minority stand on the record.",
  ["Differing views can be explained and recorded","It honours those outvoted"],
  NS,"Evidence that recorded dissent weakens decisions.",
  W["ipcc"]),
 ("united","Present a united front","Speak with one voice after deciding.",
  ["Public splits undermine decisions","Collective responsibility binds"],
  NS,"Evidence that suppressed dissent returns later.",
  KNONE),
 ],[R_MGR])
t("cat-diss","Is Standing Aside Enough?","Should a member who disagrees be able to 'stand aside', letting the group proceed while noting their reservation, or must they block or join?",
 "Consensus guides offer stand-aside as a middle path; critics say it lets serious objections go quiet.","hand",[
 ("aside","Standing aside is right","Disagree without stopping the group.",
  ["The group can go ahead","Reservations stay visible"],
  NS,"Evidence that stand-asides hide serious harm.",
  W["seeds"]),
 ("decide","Block or join","No half-measures.",
  ["Stand-asides let problems slide","Clarity helps the group"],
  NS,"Evidence that forced choice drives people out.",
  KNONE),
 ],[R_FAC])
t("cat-diss","Does Psychological Safety Come First?","Should groups first build psychological safety so people speak up, or is candour a duty regardless of climate?",
 "Team studies link psychological safety to learning; others say waiting for safety excuses silence.","shield",[
 ("safety","Safety first","People speak when it is safe.",
  ["Psychological safety predicts learning","Fear silences warnings"],
  EDM,"Evidence that safety does not raise speaking up.",
  K("edmondson1999")),
 ("duty","Candour is a duty","Speak up anyway.",
  ["Safety can become comfort","Responsibility does not wait"],
  NS,"Evidence that duty-based candour works in unsafe teams.",
  KNONE),
 ],[R_MGR])
t("cat-diss","Is Consensus Dangerous?","Does the pursuit of consensus breed groupthink and conformity, or is that risk overstated where dissent is welcomed?",
 "Classic conformity and groupthink studies warn that groups suppress doubt; consensus practitioners say their methods are designed to surface it.","warning",[
 ("danger","It breeds groupthink","Agreement pressure silences doubt.",
  ["People conform to unanimous majorities","Groups rationalise shared errors"],
  NS,"Evidence that consensus groups surface more dissent than voting groups.",
  K("janis1982","asch1956","sunstein2015")),
 ("overstated","Overstated when done well","Good consensus seeks out doubt.",
  ["Consensus methods invite objections","Groupthink cases were hierarchies"],
  NS,"Evidence that trained consensus groups still conform.",
  K("sheeran1983","mansbridge1980")),
 ],[R_MGR,R_FAC])
t("cat-diss","Share What Only You Know?","Should meetings be designed to draw out information only some members hold, since discussion tends to circle what all already know?",
 "Hidden-profile experiments show groups dwell on shared information and miss unshared facts.","eye",[
 ("draw","Design to draw it out","Ask for what others don't know.",
  ["Discussion is dominated by shared information","Unshared facts change decisions"],
  STAS,"Evidence that structured sharing does not improve choices.",
  K("stasser1985","kerr2004")),
 ("trust","Trust open discussion","People share what matters.",
  ["Over-structuring slows groups","Experts speak up anyway"],
  NS,"Evidence that unstructured groups surface unshared facts.",
  KNONE),
 ],[R_MGR])

# ---------- Traditions of Meeting ----------
t("cat-trad","Can the Indaba Travel?","Can a Southern African meeting tradition such as the indaba be used in global negotiations, as at COP21, or is borrowing it a misuse?",
 "COP21's presidency ran minister-led 'indabas' that helped narrow the Paris text; critics of cultural borrowing ask what is lost when a name travels. [Revision: later COPs' use of the indaba format may change; as of 2 Dec 2026.]","link",[
 ("travel","It can travel","A good practice serves anyone.",
  ["COP21 indabas helped reach the Paris Agreement","Small groups sharing red lines break deadlocks"],
  NS,"Evidence that the name was decorative and the method generic.",
  J(W["enb"],W["reuters"])),
 ("misuse","Borrowing misuses it","The name travels; the practice does not.",
  ["Diplomatic indabas lack the tradition's community","Borrowing can trivialise"],
  NS,"Evidence that South African practitioners endorse the borrowing.",
  KNONE),
 ],[R_FAC],risk=True)
t("cat-trad","Ubuntu as a Meeting Ethic?","Should an ethic of ubuntu (personhood through community) guide how meetings treat opponents, or is it too vague to guide practice?",
 "South Africa's 1993 interim Constitution spoke of 'a need for ubuntu but not for victimisation'; philosophers have built moral theories on it.","hand",[
 ("guide","It should guide meetings","Treat opponents as part of us.",
  ["It favours reconciliation over vengeance","It values communal harmony"],
  NS,"Evidence that ubuntu language changes conduct.",
  J(W["sa1993"],K("metz2007","tutu1999"))),
 ("vague","Too vague to guide","Fine words, little guidance.",
  ["It can be invoked on any side","Harmony can silence dissent"],
  NS,"A clear account of what ubuntu requires in a meeting.",
  KNONE),
 ],[R_FAC],risk=True)
t("cat-trad","Is Quaker Discernment a Model for Secular Groups?","Can the Quaker business method, rooted in seeking the will of God, work for secular groups, or does it need its spiritual ground?",
 "Secular groups borrow Quaker practices of silence, clerking and minutes; Quakers say the method rests on worship.","seal",[
 ("model","A model for anyone","The practices work without the theology.",
  ["Silence and minuting are portable","Consensus movements drew on it"],
  NS,"Evidence that secular copies fail.",
  K("sheeran1983","polletta2002")),
 ("spirit","It needs its spiritual ground","Without worship it is just consensus.",
  ["Unity is sought in the will of God","Technique without trust fails"],
  NS,"Evidence that secular groups reach the same unity.",
  W["quaker"]),
 ],[R_QK])
t("cat-trad","Sociocracy and Holacracy at Work?","Do self-governing systems such as sociocracy and holacracy make workplaces better, or add bureaucracy and hide power?",
 "Advocates report empowered teams (organisation and company claims); critics point to abandoned rollouts. [Revision: company adoption claims change often; as of 2 Dec 2026.]","gear",[
 ("better","They make work better","Distributed authority works.",
  ["Consent decisions move fast","Roles clarify responsibility"],
  NS,"Evidence of high abandonment and burnout.",
  J(W["sfa"],K("endenburg1998","laloux2014","robertson2015"))),
 ("bureau","Bureaucracy in disguise","Rules multiply; power hides.",
  ["Governance meetings multiply","Owners keep the real power"],
  NS,"Independent studies showing lasting gains.",
  KNONE),
 ],[R_SOC,R_MGR])
t("cat-trad","Circles for Repair?","Should harm be addressed in face-to-face circles or conferences that bring together those harmed and those responsible, or through formal processes alone?",
 "Restorative conferences reduced reoffending in a systematic review; critics worry about pressure on victims.","repeat",[
 ("circle","Use circles","Repair through meeting.",
  ["Conferences reduced reoffending","Victims can be heard"],
  STRANG,"Evidence that circles pressure victims.",
  K("strang2013","zehr2002")),
 ("formal","Formal processes","Protect the harmed with rules.",
  ["Power imbalances persist in the room","Rights need formal protection"],
  NS,"Evidence that formal processes satisfy victims more.",
  KNONE),
 ],[R_FAC],risk=True)
t("cat-trad","Is Consensus Universal or Cultural?","Is consensus-seeking a near-universal human practice, or a culturally specific one that should not be imposed?",
 "Consensus traditions are claimed for African councils, Quakers, Haudenosaunee and Japanese nemawashi; others say each is distinct and context-bound.","compass",[
 ("universal","Near-universal","Many peoples seek agreement.",
  ["Small societies widely decide by discussion","The need to live together is universal"],
  NS,"Evidence of many societies without consensus practices.",
  K("mansbridge1980")),
 ("cultural","Culturally specific","Each tradition is its own.",
  ["Practices depend on local authority and belief","Exporting them distorts them"],
  NS,"Evidence of common structure across traditions.",
  KNONE),
 ],[R_FAC])

# ---------- Conflict and Mediation ----------
t("cat-med","Facilitative or Evaluative Mediator?","Should a mediator only help parties talk, or also give a view on the merits?",
 "Mediation schools divide on whether mediators should evaluate; parties often want a view.","scale",[
 ("facil","Facilitate only","The parties own the outcome.",
  ["Evaluation compromises neutrality","Parties find better solutions themselves"],
  NS,"Evidence that facilitative mediation settles fewer cases.",
  K("moore2014")),
 ("eval","Evaluate too","Tell them how it looks.",
  ["Reality-testing breaks deadlocks","Parties pay for expertise"],
  NS,"Evidence that evaluation reduces satisfaction.",
  KNONE),
 ],[R_FAC])
t("cat-med","Interests or Positions?","Should negotiators look past stated positions to underlying interests, or is that a way to dodge real conflicts of value?",
 "Getting to Yes made 'focus on interests, not positions' a mantra; critics say some conflicts are about values that cannot be traded.","puzzle",[
 ("interests","Focus on interests","Find what lies beneath the demand.",
  ["Interests can often be met together","Positions lock people in"],
  NS,"Evidence that interest-based talks fail on value conflicts.",
  K("fisher1981","susskind1987")),
 ("values","Some conflicts are values","Not everything can be traded.",
  ["Identity and justice are not interests","Reframing can feel manipulative"],
  NS,"Evidence that value conflicts yield to interest bargaining.",
  K("mansbridge2010")),
 ],[R_FAC])
t("cat-med","Include the Spoilers?","Should peace talks and negotiations include hardliners and armed or excluded groups, or only those willing to compromise?",
 "Studies link civil-society inclusion to durable peace; governments often refuse to sit with armed groups.","link",[
 ("include","Include them","Those who can wreck a deal must own it.",
  ["Civil-society participation correlates with durable peace","Excluded groups spoil deals"],
  KEW,"Evidence that inclusion rewards violence.",
  K("kew2008")),
 ("exclude","Only the willing","Talks need partners who want a deal.",
  ["Spoilers use talks for delay","Inclusion legitimises violence"],
  NS,"Evidence that exclusive talks last.",
  KNONE),
 ],[R_FAC],risk=True)
t("cat-med","Acknowledgement Before Agreement?","Must harms be acknowledged before parties can agree, or should acknowledgement wait until a deal is done?",
 "Truth commissions put acknowledgement first; negotiators sometimes say looking back blocks moving forward.","hand",[
 ("first","Acknowledge first","No agreement without truth.",
  ["Unacknowledged harm returns","Understanding not vengeance needs truth told"],
  NS,"Evidence that acknowledgement first blocks deals.",
  J(W["sa1993"],K("tutu1999"))),
 ("later","Agree first","Settle the future, then the past.",
  ["Blame hardens positions","Deals create space for later truth"],
  NS,"Evidence that later acknowledgement never comes.",
  KNONE),
 ],[R_FAC],risk=True)
t("cat-med","Wait for the Ripe Moment?","Should mediators wait until parties feel a 'hurting stalemate' before pushing talks, or try to bring parties together early?",
 "Ripeness theory says parties settle when both feel stuck and see a way out; critics say waiting costs lives.","clock",[
 ("ripe","Wait for ripeness","Talks succeed when both sides feel stuck.",
  ["Early talks fail and discredit mediation","A hurting stalemate creates motive"],
  NS,"Evidence that early talks succeed as often.",
  K("zartman2001")),
 ("early","Bring them early","Ripeness can be made, not awaited.",
  ["Waiting costs lives","Contact builds the way out"],
  NS,"Evidence that early pressure backfires.",
  KNONE),
 ],[R_FAC])

# ---------- How Meetings End ----------
t("cat-end","Is No Agreement a Failure?","When a meeting ends without agreement, is it a failure, or can it be a legitimate outcome?",
 "Summits that end without a text are called failures; practitioners say clarified disagreement is real progress.","target",[
 ("fail","It is a failure","Meetings exist to decide.",
  ["Problems remain unsolved","Trust in the process falls"],
  NS,"Evidence that failed meetings lead to later deals.",
  KNONE),
 ("legit","It can be legitimate","Knowing where you differ is progress.",
  ["Forced agreement is worse than none","Differing views can be recorded"],
  NS,"Evidence that no-agreement meetings change nothing.",
  J(W["ipcc"],K("dryzek2006"))),
 ],[R_FAC])
t("cat-end","Agree to Disagree?","Should groups explicitly 'agree to disagree' and live with difference, or keep working until views converge?",
 "Deliberative theorists propose meta-consensus: agreement on what the disagreement is about, rather than on the answer.","layers",[
 ("agree","Agree to disagree","Name the difference and move on.",
  ["Plural societies cannot converge","Agreement on the disagreement is enough"],
  NS,"Evidence that agreeing to disagree hardens camps.",
  K("dryzek2006")),
 ("converge","Keep working to converge","Difference is a task, not an end.",
  ["Unresolved differences fester","Shared ground is usually there"],
  NS,"Evidence that convergence efforts fail.",
  W["quaker"]),
 ],[R_FAC])
t("cat-end","Constructive Ambiguity?","Should agreements use deliberately ambiguous wording that each side can read its own way, or insist on clear terms?",
 "Diplomats use constructive ambiguity to close deals; critics say it postpones conflict to implementation.","mask",[
 ("ambig","Use ambiguity","Wording that lets all sign.",
  ["It closes otherwise impossible deals","It buys time for trust"],
  NS,"Evidence that ambiguous texts collapse later.",
  KNONE),
 ("clear","Insist on clarity","Say what you mean.",
  ["Ambiguity moves conflict to implementation","Clear terms can be enforced"],
  NS,"Evidence that clear texts are rarely agreed.",
  KNONE),
 ],[R_FAC])
t("cat-end","Package or Piece by Piece?","Should negotiations hold that 'nothing is agreed until everything is agreed', or bank agreements one item at a time?",
 "COP21's presidency set 'nothing is agreed until everything is agreed' as a principle; others bank early wins to build trust.","layers",[
 ("package","Nothing agreed until all agreed","Trade-offs need the whole package.",
  ["Parties can concede knowing the whole","It prevents cherry-picking"],
  NS,"Evidence that package rules stall talks.",
  W["enb"]),
 ("piece","Bank items as you go","Small wins build trust.",
  ["Momentum matters","Agreed items are not reopened"],
  NS,"Evidence that piecemeal deals leave hard issues unsolved.",
  KNONE),
 ],[R_FAC])
t("cat-end","Too Many Meetings?","Do organisations hold too many meetings, or is the problem badly run meetings rather than their number?",
 "Diary studies link meeting load to fatigue; others find meeting quality matters more than quantity.","clock",[
 ("many","Too many","Cut the number.",
  ["More meetings, more fatigue","Time for real work shrinks"],
  LUONG,"Evidence that cutting meetings harms coordination.",
  K("luong2005")),
 ("quality","Quality, not number","Fix how they are run.",
  ["Meeting effectiveness predicts well-being","Good meetings save work"],
  ROG,"Evidence that better meetings still exhaust people.",
  K("rogelberg2006")),
 ],[R_MGR])
t("cat-end","Minute in the Room or After?","Should the record of a decision be drafted and agreed in the meeting itself, or written up afterwards by a secretary?",
 "Quaker clerks draft minutes in the meeting for approval; most bodies circulate minutes later.","book",[
 ("room","Agree it in the room","The minute is part of the decision.",
  ["Everyone sees what was decided","Disputes surface before people leave"],
  NS,"Evidence that in-room minuting slows meetings without gain.",
  J(W["quaker"],K("sheeran1983"))),
 ("after","Write it up after","Let a secretary draft carefully.",
  ["Careful drafting takes time","Meetings should not edit text"],
  NS,"Evidence that later minutes misstate decisions.",
  KNONE),
 ],[R_QK,R_MGR])
