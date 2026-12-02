# Dancecapades taxonomy data (Nole/Grok Bot independent run, 2026-12-02). Whole-cloth, blind.
# Activity skin (guide §4.3): each pole is a way of dancing or of running the floor; ratings say how strongly a holder
# practises or embraces it (positive) or avoids it (negative). Grounded in floor practice: codes of conduct, federation
# and organiser rules, heritage listings, teaching bodies, and a small body of dance-science and dance-studies work.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving items carry [Revision: ...].
# Key results: rules, codes and heritage texts in their own words (cites.W, fetched 2026-12-02) plus registry works
# verified online (cites.py / cites_verified.json / manual.json); none from memory.
NS = "No reliable statistic found."
CATS = [
 ("cat-lead","Leading and Following"),
 ("cat-floor","Consent and Floor Culture"),
 ("cat-style","Styles, Music and Lineage"),
 ("cat-learn","Learning and Teaching"),
 ("cat-comp","Competition and Judging"),
 ("cat-body","Body, Health and Sound"),
 ("cat-cult","Ownership and Money"),
 ("cat-dir","Giving and Receiving"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False,gr=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk,gr=gr))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_BALL,R_SWING,R_LINDY,R_TANGO,R_SALSA,R_BACH,R_KIZ,R_WCS,R_CONTRA,R_DANCE,R_FOLK=(R("ballroom"),R("SwingDancing"),R("lindyhop"),
 R("tango"),R("Salsa"),R("Bachata"),R("Kizomba"),R("WestCoastSwing"),R("contradance"),R("Dance"),R("ContraDance"))
from stats import *
from cites import K, W
def J(*parts): return "; ".join(p for p in parts if p)
SENS="Sensitive topic: mapped, not ruled on; each side's own published wording is given."

# ---------- Leading and Following ----------
t("cat-lead","Who Leads","In a partnership, does the man lead and the woman follow, does each dancer pick a role, or do partners switch freely, even inside one dance?",
 "The oldest rule of partner dance is now the most openly contested; federations, councils and festivals have written opposite rules. "+SENS,"people",[
 ("man-leads","Man leads, woman follows (the traditional pairing)","The man takes the lead and the woman the follow, as the dance was handed down.",
  ["The roles carry a courtship form many dancers love and want to keep","Competition frames, costumes and technique books were built around it","It spares beginners a choice and lets a stranger know what to expect"],
  WDSFC,"Seeing mixed-role couples dance the same technique just as well, or a federation they trust changing its rule.",
  J(W["wdsfcpl"],K("marion2008"))),
 ("choose","Anyone in either role (dancers choose)","Each dancer chooses lead or follow regardless of gender, and asks rather than assumes.",
  ["The lead/follow skill has nothing to do with sex or gender","Councils and festivals now write it into their rules","Shortages of one role vanish when anyone can dance either"],
  NDCAC,"Evidence that open roles drive away dancers who came for the traditional pairing.",
  J(W["ndcacpl"],W["bfhask"],W["dunrole"])),
 ("switch","Switch freely (role-fluid dancing)","Partners trade lead and follow, sometimes several times in one song.",
  ["Switching makes each partner understand and respect the other's craft","It is a creative form of its own in queer and Lindy scenes","It breaks the history in which the follow was a woman's assigned place"],
  NS,"Finding that switching muddies technique so much that neither partner dances either role well.",
  J(K("meneau2026","kaminsky2023"))),
 ],[R_SWING,R_BALL],risk=True)
t("cat-lead","The Follower's Voice","Does the lead propose and the follow carry out the lead faithfully, or is the dance a conversation in which the follow also proposes, delays and 'hijacks'?",
 "Every style answers this differently, and it changes what each role must learn.","speech",[
 ("faithful","Lead proposes, follow executes","The follow's art is to read and complete the lead without adding her own ideas uninvited.",
  ["Clarity keeps both partners safe on a crowded floor","A faithful follow is a skilled, attentive follow, not a passive one","Many partnership techniques depend on one partner initiating"],
  NS,"Dancing with follows whose own ideas make the dance richer without loss of safety.",
  J(K("marion2008"),W["istdrole"])),
 ("conversation","A conversation (follow proposes too)","The follow interprets the music, adds styling, delays and may take over a move.",
  ["West Coast Swing builds follower interpretation into its teaching","Studies of partner dance show follows have always shaped the dance","Two artists give more than one artist and a responder"],
  NS,"Repeated collisions or injuries when follows take over without warning.",
  K("callahan2005","kaminsky2023","barr2014")),
 ],[R_WCS])
t("cat-lead","Learning Both Roles","Should dancers master one role first, learn both from the start, or add the second role once the first is solid?",
 "Teaching bodies, callers and festivals give different advice to beginners.","split",[
 ("one","Master one role first","Pick one role and stay with it until it is automatic.",
  ["Beginners already juggle timing, steps and a partner","Callers find role-switching confuses newcomers","Exams are taken in one role at a time"],
  NS,"Watching beginners who learned both roles keep up with those who learned one.",
  J(W["cdssone"],W["istdrole"])),
 ("both","Both from the start","Teach every beginner both roles from day one.",
  ["Each role teaches what the other needs","No one is trapped in a role by a class's gender ratio","It removes the idea that roles belong to sexes"],
  NS,"Evidence that it slows beginners so much that they quit.",
  J(W["dunrole"],K("meneau2026"))),
 ("later","Add the second role later","Learn the second role once the first is secure.",
  ["Rules now recognise a primary and a secondary role","An 'opposite role' exam lets dancers certify the second role","It combines a clear start with later breadth"],
  WSDCR,"Finding that habits in the first role make the second harder to learn.",
  J(W["wsdcrole"],W["istdrole"])),
 ],[R_SWING,R_CONTRA])
t("cat-lead","Role Names","What should the roles be called: gendered terms (gents and ladies), lead and follow, or new words such as larks and robins (or positional calls)?",
 "Folk and contra dance changed its calling words within a decade; ballroom kept 'leader' and 'follower' or the old gendered terms. "+SENS,"speech",[
 ("gendered","Gendered terms (gents and ladies)","Call the roles by the dancers' traditional sexes.",
  ["Gendered terms make 'who' automatic for most beginners","They are the words of the tradition and its old manuals","Some dancers feel judged for preferring them"],
  CDSSCAMP,"Seeing that new terms cost beginners little and keep dancers who left over gendered calls.",
  J(W["cdsstool"])),
 ("leadfollow","Lead and follow","Name the role by what it does, not who does it.",
  ["Describes the job, so anyone can take it","Already standard in swing, tango and ballroom examinations","Easy to understand without a glossary"],
  NS,"Contra calls where 'lead' and 'follow' produce confusing phrases, as callers report.",
  J(W["istdrole"],W["wsdcrole"])),
 ("larks","New words or positional calls (larks and robins)","Use neutral role words, or call by position with no role words at all.",
  ["Gives options to dancers for whom gendered language is a barrier","In contra, 'lead' and 'follow' make clumsy calls such as 'follows lead a hey'","Positional calling makes callers look at the whole dance"],
  CDSSCAMP,"Halls emptying of long-time dancers after a switch.",
  J(W["cdsslang"],W["cdsstool"])),
 ],[R_CONTRA],risk=True)   # NOLE-002: r/folkdance -> r/ContraDance; Reddit names are case-insensitive, so that is the r/contradance link already here (deduped)
t("cat-lead","Couples in Competition","Should competitive couples be a man and a woman only, any pairing in the same events, or same-sex couples in their own events?",
 "The world federation and the US council have opposite rules; Buenos Aires's tango championship is open to any gender. "+SENS,"seal",[
 ("mixed","A man and a woman only","Keep the man-woman couple as the competitive unit.",
  ["Technique, judging and dress are written for it","International championships need one shared definition","It keeps the form recognisable to audiences and sponsors"],
  WDSFC,"A member-body vote to change the definition, or evidence that open events judge fairly.",
  J(W["wdsfcpl"],W["wdsfdress"])),
 ("any","Any pairing in the same events","Any two dancers, leader and follower, compete together on the same floor.",
  ["Councils and championships have done this since 2019 without collapse","Excluding couples for their sex is unfair to athletes","It widens the pool of partners"],
  J(NDCAC,MUND),"Evidence that judges mark same-sex couples down or that audiences leave.",
  J(W["ndcacpl"],W["mundial"],W["wsdcrole"])),
 ("separate","Same-sex couples in their own events","Run separate same-sex divisions, as LGBT sports festivals do.",
  ["Lets same-sex couples be judged on their own terms","Allows different technique, such as role swaps","A path while the main rules stay unchanged"],
  NS,"Open events that same-sex couples prefer to their own divisions.",
  K("meneau2026","marion2008")),
 ],[R_BALL],risk=True)
t("cat-lead","Role Balance at Events","Should events balance leaders and followers at registration (waitlisting the surplus role), use a looser target ratio, or sell passes with no ratio?",
 "Swing and blues festivals often waitlist followers; this decides who gets to dance.","scale",[
 ("strict","Strict balance (waitlist the surplus role)","Accept couples and the scarce role at once; waitlist the surplus role.",
  ["Classes with too many of one role leave people standing","Dancers paid to dance, not to sit out","It is transparent and the same for everyone"],
  NS,"Seeing open events run happily with uneven numbers.",
  J(W["nysf"])),
 ("ratio","A looser target ratio","Allow some imbalance, such as five to four, before waitlisting.",
  ["Strict balance turns away dancers needlessly","Rotation in class can absorb a small surplus","More tickets sold keeps events viable"],
  NS,"Classes that fail because the ratio was too loose.",
  J(W["dcratio"])),
 ("open","No ratio (open registration)","Sell to anyone; let people sort out roles on the floor.",
  ["Waitlists mostly fall on women and punish them for the scene's imbalance","Anyone can dance either role","Social dances do not need exact pairs"],
  NS,"Complaints from dancers who sat out most of a class.",
  J(W["dunrole"],K("meneau2026"))),
 ],[R_SWING])

# ---------- Consent and Floor Culture ----------
t("cat-floor","How to Ask","How should a dance be asked for: a spoken invitation from anyone, the cabeceo (a held look and nod across the room), or the leader walking over to ask?",
 "Asking is the first act of consent on a social floor, and traditions differ sharply.","eye",[
 ("verbal","Spoken ask, anyone asks anyone","Walk up and ask; anyone may ask anyone.",
  ["Clear words remove doubt","Festivals urge everyone to ask, especially newcomers","Follows need not wait to be chosen"],
  NS,"Feeling pressured to accept face to face.",
  J(W["bfhask"],W["herrno"])),
 ("cabeceo","Cabeceo (look and nod)","Invite with a held look and nod; a look away is a no that costs no one face.",
  ["Refusal is silent and saves embarrassment for both","It is part of the milonga codes listed as heritage","The person invited can see who is asking before committing"],
  NS,"A room where newcomers are never seen and never dance.",
  J(W["argcod"],K("denniston2007"))),
 ("leader","The leader asks","The leader (traditionally the man) asks the follow.",
  ["It is how ballrooms and tea dances have run for generations","It sets a clear duty for one role","Some follows prefer to be asked"],
  NS,"Follows who say they want to ask.",
  K("marion2008","thompson2005")),
 ],[R_TANGO,R_SWING])
t("cat-floor","Saying No","Should dancers feel free to decline any dance with no reason given, or treat saying yes as the norm and refusals as rare?",
 "Festival codes now say plainly that 'no' needs no reason; older etiquette held that refusing was rude. "+SENS,"hand",[
 ("decline","Decline freely, no reason needed","A 'no' is always fine and needs no explanation.",
  ["Consent to touch must be free to be real","Dancers who feel unsafe should not have to explain","A refusal is about one dance, not the person"],
  NS,"Evidence that refusals are used to shut out beginners or outsiders.",
  J(W["herrno"],W["bfhno"])),
 ("yes","Yes as the norm","Accept most invitations; refusals should be rare and kind.",
  ["Beginners only improve when experienced dancers dance with them","A welcoming floor depends on generous yeses","Frequent refusals split a scene into cliques"],
  NS,"Hearing from dancers who said yes when they did not want to.",
  J(W["bfhno"],K("callahan2005"))),
 ],[R_SWING,R_TANGO],risk=True)
t("cat-floor","Close Embrace","Is close embrace the default, or should it be offered or asked for, with open hold unless both are comfortable?",
 "Tango is built on the close embrace; festival codes ask dancers to check first. "+SENS,"heart",[
 ("default","Close embrace by default","Close embrace is the dance; take it unless the partner opens up.",
  ["Tango's connection lives in the embrace","Constant asking interrupts the flow","Experienced dancers signal comfort through the body"],
  NS,"A partner who later says the embrace was unwanted.",
  K("denniston2007","thompson2005")),
 ("ask","Ask or offer first","Start open or ask; go close only if both are comfortable.",
  ["Not everyone wants close contact with strangers","Codes of conduct name the close embrace as something to ask about","Offering lets the partner choose without awkwardness"],
  NS,"Finding that asking makes partners less comfortable, not more.",
  J(W["herrno"],W["dunfeed"])),
 ],[R_TANGO],risk=True)
t("cat-floor","Aerials and Dips on the Social Floor","Should aerials, lifts and deep dips stay off the social floor (for jams and competitions), or be allowed with a partner's consent when there is room?",
 "Social floors are crowded and partners are often strangers.","warning",[
 ("off","Keep them off the social floor","No airsteps, lifts or drops on the social floor.",
  ["Crowded floors put bystanders at risk","Strangers have not rehearsed together","Jams and competitions exist for these moves"],
  NS,"An empty floor where nobody is at risk.",
  J(W["bfhair"])),
 ("consent","Allowed with consent and space","Do them only with an agreed partner and a clear floor.",
  ["Lindy hop's history includes airsteps","With a rehearsed partner and space the risk is low","Banning them takes the excitement out"],
  NS,"An injury to a bystander.",
  J(W["herrno"],K("manning2007"))),
 ],[R_LINDY])
t("cat-floor","Unsolicited Teaching","Should dancers keep teaching and feedback off the social floor unless asked, or is friendly advice from a partner part of learning?",
 "Feedback mid-dance is one of the most common complaints at socials.","school",[
 ("never","Never unless asked","No advice on the floor unless the partner asks, or something hurts.",
  ["Uninvited correction makes partners feel judged","Teaching belongs in class with a teacher","Feedback is often aimed at follows by leads"],
  NS,"Dancers saying they wanted more feedback.",
  J(W["bfhteach"],W["dunfeed"])),
 ("advice","Friendly advice is fine","Experienced dancers may help newer ones on the floor.",
  ["Much social dancing was learned this way","A quick tip can prevent injury or frustration","Mentoring keeps traditions alive"],
  NS,"Complaints from those receiving the advice.",
  K("callahan2005")),
 ],[R_SWING])
t("cat-floor","Codes of Conduct","Should events have a written code with a safety team and bans, rely on informal community norms, or put etiquette and education first with bans as a last resort?",
 "Nearly every large festival now publishes a code; small socials often do not. "+SENS,"shield",[
 ("written","Written code, safety team, bans","Publish a code, staff a safety or care team, and remove those who break it.",
  ["Clear rules protect people who were harmed","They apply to everyone, including teachers and organisers","Removal without refund is a real deterrent"],
  NS,"Evidence that codes are used to settle personal scores.",
  J(W["herrtalk"],W["cdsscoc"])),
 ("informal","Informal norms","Rely on community habits and personal reputation.",
  ["Small scenes know each other","Rules can feel bureaucratic for a weekly social","Volunteers cannot run investigations"],
  NS,"A serious incident that informal norms failed to stop.",
  K("callahan2005")),
 ("etiquette","Etiquette first, bans last","Separate absolute rules from etiquette; educate first and ban only after other steps fail.",
  ["Most problems are grey areas better solved by education","Banning should be a final resort except for absolute breaches","It keeps people in the community while they change"],
  NS,"Repeat harm while education was tried.",
  J(W["cdsscoc"])),
 ],[R_SWING,R_CONTRA],risk=True)
t("cat-floor","Reporting Harassment","When harassment is reported, should event organisers handle it through their own confidential process, or should an independent body investigate?",
 "Volunteer-run scenes and sport federations handle reports very differently. "+SENS,"lock",[
 ("internal","Organisers' own confidential process","Organisers take reports, keep them confidential and give due process.",
  ["Organisers know the scene and can act quickly","Confidentiality protects the people who report","Due process protects the accused from rumour"],
  NS,"A case where organisers protected a star teacher.",
  J(W["cdssproc"],W["herrtalk"])),
 ("external","An independent body","An outside body investigates and rules, as SafeSport does for Olympic-movement sport.",
  ["Independence removes conflicts of interest","Trained investigators and written procedures","Rulings apply across events, not just one"],
  NS,"Slow or unfair investigations by the outside body.",
  J(W["safesport"],W["usopc"])),
 ],[R_SWING,R_BALL],risk=True)
t("cat-floor","Line of Dance","Should couples keep to a line of dance (moving anticlockwise, entering at the corners), or use the floor freely as slot and spot dances do?",
 "Floorcraft is how dozens of couples share a floor without collisions.","loop",[
 ("line","Keep the line of dance","Travel anticlockwise in lanes; enter at the corners.",
  ["Tango's milonga codes require it","Progressive dances like waltz and foxtrot need it","Predictable traffic prevents collisions"],
  NS,"Spot dances that share floors safely without lanes.",
  J(W["argcod"],K("denniston2007"))),
 ("free","Use the space freely","Dance in a slot or spot and watch the couples around you.",
  ["Swing, salsa and West Coast Swing are not travelling dances","Floorcraft is awareness, not lanes","Free space allows more musical play"],
  NS,"Collisions on a crowded free floor.",
  K("callahan2005")),
 ],[R_TANGO,R_BALL])

# ---------- Styles, Music and Lineage ----------
t("cat-style","Music at the Milonga","At tango socials, should DJs play golden-age tango in tandas with cortinas, mix traditional and newer tango, or play alternative music (neotango)?",
 "Music decides who comes to a milonga and how partners are chosen.","speaker",[
 ("golden","Golden-age tandas (sets with cortinas)","Golden-age recordings in sets of three or four, with a short non-tango cortina between sets.",
  ["The set structure lets dancers choose a partner for each set and part politely at the cortina","The old orchestras played for dancers, and the dance's vocabulary grew from them","The milonga's codes are recorded as Argentine intangible heritage"],
  NS,"A full and happy floor at a milonga playing newer music.",
  J(W["argcod"],K("denniston2007"))),
 ("mixed","A mix of old and new tango","Mostly traditional sets with some newer tango orchestras and singers.",
  ["UNESCO describes tango as adapting 'to new environments and changing times'","Living orchestras keep recording tango for dancers","A mix keeps older and younger dancers on one floor"],
  NS,"Dancers leaving the floor whenever non-traditional sets play.",
  J(W["untango"],K("thompson2005"))),
 ("neo","Alternative music (neotango)","Electronic, pop and nuevo tracks danced with tango technique.",
  ["Younger dancers come for music they already love","Tango changed constantly in its own history","Open-embrace and nuevo movement suit the newer music"],
  NS,"Young dancers who discover and prefer the old orchestras.",
  J(W["untango"],K("morel2017"))),
 ],[R_TANGO])
t("cat-style","Lindy Hop and Its Sources","Should Lindy hoppers learn from the original film clips, histories and elders, or let the dance evolve with today's music and moves?",
 "The revival learned from old films and from surviving Savoy dancers such as Frankie Manning; how far to stay with them is a live question.","book",[
 ("sources","Learn from the sources","Study the original clips, histories and teachers, and dance to swing-era music.",
  ["The dance came from Black dancers at Harlem's Savoy Ballroom, and its history is part of the dance","Frankie Manning and other elders taught the revival directly","Without the sources it drifts into a generic swing"],
  NS,"A modern style that keeps the rhythm and spirit the sources show.",
  J(W["fmf"],K("manning2007","stearns1968"))),
 ("evolve","Let it evolve","Dance to newer music and invent new moves, as the originators did in their time.",
  ["Vernacular jazz dance always changed with the music","Copying films can freeze a living, social dance","New music brings new dancers"],
  NS,"Seeing the dance lose its swing rhythm and history.",
  K("stearns1968","hancock2013")),
 ],[R_LINDY])
t("cat-style","Salsa Timing","Should salsa be danced on 1 (LA, cross-body style), on 2 (New York mambo style), or in the Cuban casino style with rueda?",
 "Salsa scenes are divided by timing and style, and congresses have spread each worldwide.","repeat",[
 ("on1","On 1 (LA, cross-body)","Break forward on the first beat in a linear slot.",
  ["Dancers find it the easiest timing to hear","Its showy, linear style suits performance","It is the common style in many cities and congresses"],
  NS,"Learning on 2 and finding it smoother.",
  K("mcmains2015")),
 ("on2","On 2 (New York mambo)","Break on the second beat, as New York mambo dancers do.",
  ["Its dancers say it sits with the percussion and feels smoother","It continues New York's mambo lineage","Many teachers see it as the more musical timing"],
  NS,"Seeing beginners give up because on 2 is harder to learn.",
  K("mcmains2015")),
 ("cuban","Cuban casino and rueda","Circular casino style, often danced in a rueda called by a leader.",
  ["Its dancers see it as closest to Cuban roots","Rueda makes a social, group dance","It is learned in clubs, not only studios"],
  NS,"A scene where only linear styles get danced.",
  K("mcmains2015")),
 ],[R_SALSA])
t("cat-style","Bachata Styles","Should bachata be danced in the Dominican way, in the sensual style with body waves, or as modern fusion?",
 "Bachata spread worldwide through new styles that look very different from Dominican social dancing.","swirl",[
 ("dominican","Dominican bachata","Footwork, play and close social connection, as danced in the Dominican Republic.",
  ["UNESCO lists it as Dominican heritage, 'omnipresent in community celebrations'","The style grew with the music and its guitar","It is social dancing, not show dancing"],
  UNESCO,"A sensual style that keeps the music's rhythm and roots.",
  J(W["unbach"],K("pacini1995"))),
 ("sensual","Sensual bachata","Body waves, isolations and close lines danced to slower, romantic tracks.",
  ["Its dancers find it the most expressive form of the dance","It built a worldwide congress scene","Partner connection is its focus"],
  NS,"Neck injuries from fast head movements, or Dominican dancers' objections.",
  K("savigliano2018")),
 ("fusion","Modern fusion","A mix of footwork, sensual movement and other dances.",
  ["Dancers want freedom to mix what they have learned","It fits newer bachata recordings","It welcomes dancers from other styles"],
  NS,"Seeing the dance lose a recognisable identity.",
  K("pacini1995")),
 ],[R_BACH])
t("cat-style","Kizomba and Urban Kiz","Should kizomba be danced in the Angolan way, rooted in semba, or as urban kiz, the newer European offshoot?",
 "Angola is preparing a UNESCO candidacy for kizomba while urban kiz grows in European scenes. "+SENS,"globe",[
 ("angolan","Angolan kizomba","The Angolan dance with its semba roots, its music and its walk.",
  ["Semba, its parent, was inscribed by UNESCO in 2026","Angola calls kizomba an expression of 'identidade cultural angolana'","Naming should follow the dance's origin"],
  J(UNESCO,KIZ),"Angolan dancers and musicians embracing urban kiz as kizomba.",
  J(W["unsemba"],W["digikiz"])),
 ("urban","Urban kiz","A more linear, stylised offshoot danced to newer electronic music.",
  ["Its dancers say a dance can grow beyond its origin","It fits the music they hear","It has its own teachers and festivals"],
  NS,"Angolan objections to using the kizomba name for it.",
  J(W["digikiz"],K("meneau2026"))),
 ],[R_KIZ],risk=True)
t("cat-style","West Coast Swing Music","Should West Coast Swing be danced mostly to blues and swing, to contemporary pop and R&B, or to anything with a groove?",
 "The dance's identity is tied to its music, and contests write music categories into their rules.","speaker",[
 ("blues","Blues and swing roots","Slow blues and swing music.",
  ["These are the dance's musical roots","Contests still offer a slow blues category","The rhythms suit its stretch and anchor"],
  WSDCR,"New music that shows off the dance's technique.",
  J(W["wsdcjj"])),
 ("pop","Contemporary pop and R&B","Current chart music.",
  ["The dance's appeal is playing with today's music","Contests offer a fast contemporary category","New dancers already know the songs"],
  NS,"Losing the swing feel.",
  J(W["wsdcjj"],K("callahan2005"))),
 ("anything","Anything with a groove","Any genre, including electronic and lyrical tracks.",
  ["Musical interpretation is the dance's heart","Dancers adapt technique to any track","It keeps the dance new"],
  NS,"Tracks the dance cannot fit.",
  K("callahan2005")),
 ],[R_WCS])
t("cat-style","Blues or Fusion","Should blues dancing keep to African American blues idioms, or mix freely with other forms as fusion?",
 "Blues dance scenes have divided over fusion nights.","music",[
 ("blues","Blues idioms","Vernacular blues movement to blues music.",
  ["It comes from African American dance and music","It has its own movement vocabulary","Keeping it distinct respects its history"],
  NS,"Fusion dancers who credit and keep the blues roots.",
  K("goler2002","stearns1968")),
 ("fusion","Fusion","Blend blues with tango, contemporary and other forms.",
  ["Creative freedom","Draws dancers from many styles","Follows the music, whatever it is"],
  NS,"Seeing blues culture disappear from blues events.",
  K("meneau2026")),
 ],[R_SWING])
t("cat-style","International or American Style","Should ballroom be danced in International style (closed hold throughout Standard), in American Smooth and Rhythm (open work allowed), or socially without a style syllabus?",
 "Competition and teaching systems shape what is danced on the social floor.","grid",[
 ("intl","International style","Closed hold throughout Standard; the world-championship syllabus.",
  ["It is the style of world and Olympic-movement championships","Its syllabus is shared across countries","Its dancers prize its unbroken partnership"],
  NS,"Enjoying the freedom of American Smooth.",
  J(W["wdsfjs"],W["istdrole"])),
 ("american","American Smooth and Rhythm","Allows open and separated work; strong in US studios.",
  ["Open work allows theatrical choreography","It is the core of US studio and Pro-Am dancing","Its dancers find it freer"],
  NS,"International-style success.",
  J(W["ndcapa"],K("mcmains2006"))),
 ("social","Social, no syllabus","Dance socially without a fixed style or syllabus.",
  ["Fun comes first","A good lead and follow is enough","Exams and styles put some people off"],
  NS,"Wanting to learn a syllabus to progress.",
  K("marion2008")),
 ],[R_BALL])

# ---------- Learning and Teaching ----------
t("cat-learn","Syllabus and Medal Tests","Should dancers learn through a graded syllabus with medal tests, or by social dancing and copying others?",
 "Ballroom teaching bodies examine; swing and tango scenes mostly do not.","star",[
 ("syllabus","Graded syllabus and tests","Learn set figures and take graded medal tests.",
  ["A shared standard across teachers and countries","Tests give learners clear goals","Technique is learned safely and in order"],
  NS,"Seeing social dancers progress just as fast without exams.",
  J(W["istdpart"],W["istdrole"])),
 ("social","Learn on the floor","Learn from classes, social dancing and watching others.",
  ["Many dancers learn informally and incidentally","Social dances are living, not fixed","No exams, no fees"],
  NS,"Habits that need formal correction.",
  K("callahan2005","stearns1968")),
 ],[R_BALL,R_SWING])
t("cat-learn","Teacher Qualifications","Should teachers hold a qualification from a teaching body, or be recognised by their community without one?",
 "Teaching bodies certify; many scene teachers are self-taught.","seal",[
 ("certified","Certified by a teaching body","Teachers pass professional examinations.",
  ["Students know the teacher meets a standard","Safe dance practice is examined","Professional bodies set ethics"],
  NS,"Brilliant uncertified teachers.",
  J(W["istdrole"])),
 ("community","Recognised by the community","Teachers earn standing through dancing and teaching.",
  ["Vernacular dances were passed on by dancers","Certification bodies do not cover every style","Students judge teachers directly"],
  NS,"Injuries caused by poor teaching.",
  K("callahan2005","manning2007")),
 ],[R_DANCE])
t("cat-learn","Partner Dance in Schools","Should children meet partner dance through school programmes for whole classes, through competitive juvenile dancesport, or informally at family and community events?",
 "School programmes and juvenile competition both shape the next generation of partner dancers.","school",[
 ("schools","School programmes for whole classes","Ballroom and social dance taught in class time to every child.",
  ["It reaches children who would never walk into a studio","Its founders frame it as teaching respect: 'to teach children to take a bow'","Partnering skills are social skills"],
  DCL,"Evidence that the programmes leave no lasting interest or change.",
  J(W["dcl"])),
 ("juvenile","Juvenile competition","Children train and compete in age-group dancesport.",
  ["Training builds discipline, fitness and musicality early","Elite adult dancers mostly started young","Federations write age-specific rules to protect children"],
  NS,"Seeing young competitors burn out or be over-pressured.",
  J(W["wdsfdress"],K("marion2008"))),
 ("informal","Informal family and community dancing","Children learn at weddings, festivals and family parties.",
  ["Many listed dance heritages pass on this way, through families and neighbourhoods","There is no pressure or cost","The dance stays part of life, not a subject"],
  NS,"Children who want structured teaching that families cannot give.",
  J(W["unbach"],W["unrumba"])),
 ],[R_BALL])
t("cat-learn","Teaching Consent in Class","Should beginner classes teach asking, saying no and checking in as part of technique, or leave conduct to the event's code?",
 "Codes ask dancers to check in with partners; who teaches that skill is open. "+SENS,"check",[
 ("teach","Teach it as technique","Asking, declining and checking in are taught alongside the basic step.",
  ["Codes ask dancers to 'ask about close embrace, dips, lifts'; someone has to teach how","New dancers learn the floor's norms from their first teacher","Teaching it early prevents harm instead of reacting to it"],
  NS,"Students saying the class time would be better spent on dancing.",
  J(W["herrno"],W["dunfeed"])),
 ("code","Leave it to the code","Classes teach dancing; the published code covers conduct.",
  ["Class time is short and paid for","A code applies to everyone, not only beginners","Adults already understand consent"],
  NS,"Incidents among beginners who never read the code.",
  J(W["cdsscoc"])),
 ],[R_SWING],risk=True)
t("cat-learn","Rotating Partners in Class","Should group classes rotate partners every few minutes, or let dancers stay with the partner they came with?",
 "Rotation is standard in swing and folk classes; ballroom couples and tests often keep partners together.","loop",[
 ("rotate","Rotate partners","Change partners often during class.",
  ["Dancers learn to lead or follow anyone, which social dancing needs","Newcomers meet the community","Rotation absorbs a small imbalance of roles"],
  NS,"Couples who stop coming because they cannot dance together.",
  J(W["dcratio"],K("callahan2005"))),
 ("stay","Stay with your partner","Couples stay together for the class.",
  ["Couples and competitive partnerships come to learn together","Some dancers are uncomfortable dancing with strangers","Tests assess a fixed partnership"],
  NS,"Discovering how much faster one learns by dancing with many partners.",
  J(W["istdpart"])),
 ],[R_SWING,R_BALL])

# ---------- Competition and Judging ----------
t("cat-comp","Judging Systems","Should couples be ranked against each other by relative placement (the Skating System), scored against a standard on set components (absolute judging), or not judged at all?",
 "The world federation now runs both systems; social dancers often reject judging.","target",[
 ("relative","Relative placement (Skating System)","Judges rank couples against each other; marks are combined by majority.",
  ["It is robust and familiar to every judge","Comparing couples side by side is what judges do best","Jack and Jill finals use relative placement too"],
  NS,"Evidence that absolute scores are more consistent across judges.",
  J(W["wdsfjs"],W["wsdcjj"])),
 ("absolute","Absolute scoring (AJS)","Judges score each couple on defined components against a standard.",
  ["Scores tell couples what to improve","Published scores make judging more transparent","It suits Olympic-style sport"],
  NS,"Seeing absolute scores still track reputation more than performance.",
  J(W["wdsfjs"],K("marion2008"))),
 ("none","No judging","Dance socially; competition is not the point.",
  ["Partner dance is a social art","Judging pushes dances toward show","Rankings divide a community"],
  NS,"Discovering that competition raises the level of a scene.",
  K("callahan2005","stearns1968")),
 ],[R_BALL,R_WCS])
t("cat-comp","Jack and Jill or Set Couples","Should partner-dance competitions pair dancers at random to improvise (Jack and Jill), or feature set couples dancing rehearsed routines?",
 "West Coast Swing builds its point system on random-partner contests; ballroom on set couples.","link",[
 ("jj","Jack and Jill (random partners)","Partners and music drawn at random; dancers improvise.",
  ["It tests real leading and following, not choreography","Anyone can enter without a partner","Points per role track a dancer's level"],
  WSDCR,"Seeing rehearsed partnerships reach a higher level of art.",
  J(W["wsdcjj"],W["wsdcrole"])),
 ("set","Set couples","Fixed partnerships dance prepared routines or set figures.",
  ["A partnership built over years produces the highest standard","Audiences love polished routines","Federation championships are for couples"],
  NS,"Finding that improvisation draws more dancers in.",
  J(W["wdsfcpl"],K("marion2008"))),
 ],[R_WCS,R_BALL])
t("cat-comp","Dance at the Olympics","Should dance federations push for Olympic status (breaking at Paris 2024, a bid for Brisbane 2032), or keep dance out of sport's biggest stage?",
 "Breaking's one Olympic appearance and its exclusion from LA 2028 have split dancers. [Revision: IOC decision pending]","flag",[
 ("olympic","Pursue the Olympics","Seek a place on the Olympic programme.",
  ["Olympic status brings funding, recognition and young dancers","Paris showed dance can work as sport","Recognition by the IOC gives dancesport a single governing body"],
  BRK,"A Games programme that keeps rejecting dance, or dancers who feel the sport format distorts it.",
  J(W["wdsfla28"],W["nbc26"],W["bitume"])),
 ("art","Keep dance out","Dance is an art and a culture, not a sport.",
  ["Sport scoring flattens artistry","Street and social forms belong to their communities","Federations gain power that scenes do not want"],
  BRK,"Seeing the Olympics bring more dancers into social scenes.",
  J(W["bitume"],K("marion2008"))),
 ],[R_BALL,R_DANCE])
t("cat-comp","Pro-Am","Is Pro-Am (an amateur student competing with their paid professional teacher) a good way to compete, or should competitions be for amateur partnerships?",
 "Pro-Am is a large part of the US ballroom industry and of many studios' income.","coin",[
 ("proam","Pro-Am","The student competes with their teacher, who partners them for a fee.",
  ["Adults without a partner, often women, can compete at all","Dancing with a professional lets a student dance above their level","It funds teachers, studios and events"],
  NS,"Seeing students priced out, or sold more lessons and entries than they want.",
  J(W["ndcapa"],K("mcmains2006"))),
 ("amateur","Amateur partnerships","Competition between amateur couples who train together.",
  ["Pro-Am can turn competition into a purchase","An amateur partnership shows what both dancers can do","Results should not depend on who can pay"],
  NS,"Meeting dancers who could not have competed any other way.",
  K("mcmains2006","marion2008")),
 ],[R_BALL])
t("cat-comp","Dress Rules for Young Dancers","Should federations strictly limit children's costumes and make-up, or leave dress to dancers and families?",
 "The world federation bans make-up and artificial tan in its youngest age groups. [Revision: 2026 regulations] "+SENS,"shield",[
 ("strict","Strict rules for children","No make-up or tan, and set dress shapes, for juveniles and juniors.",
  ["Children should not be made up to look adult","Simple dress keeps costs down for families","Judges should mark dancing, not costume"],
  NS,"Families and dancers saying the rules erase cultural or personal expression.",
  J(W["wdsfdress"])),
 ("free","Leave it to families","Dancers and families choose dress within decency.",
  ["Costume is part of the art and of the child's pleasure in it","Families know their children","Rules written for one culture may not fit another"],
  NS,"Evidence that young competitors feel pressured to look older.",
  K("marion2008")),
 ],[R_BALL],risk=True)
t("cat-comp","Rival Federations","Should competitive dance have one governing system (the Olympic-recognised federation), or several rival systems that dancers are free to move between?",
 "Ballroom has long had rival international bodies with their own championships, and rules penalise moving between them.","table",[
 ("one","One governing system","A single federation with one ranking, one rulebook and Olympic recognition.",
  ["One ranking means one world champion","Olympic-movement rules (such as anti-doping) need one body","Splits weaken the sport and confuse audiences"],
  NS,"A federation that uses its monopoly against dancers.",
  J(W["wdsfdope"],W["wdsfla28"])),
 ("several","Several systems, free movement","Dancers choose among systems and move freely.",
  ["Competition between bodies keeps them honest","Professionals need a living outside one system","Rules that punish dancers for switching restrict their careers"],
  NS,"Seeing a split leave no meaningful world title.",
  J(W["wdsfdope"],W["ndcapa"],K("marion2008"))),
 ],[R_BALL])
t("cat-comp","Tango Championships","Do championships such as the Buenos Aires Mundial strengthen tango, or does competition distort an improvised social dance?",
 "Buenos Aires runs a free, city-funded world championship, including a social-floor category danced in a ronda.","star",[
 ("champ","Championships strengthen tango","Competitions raise standards, draw tourists and bring the world to Buenos Aires.",
  ["A free world championship keeps tango visible as heritage","The salon category judges dancing as it is done at the milonga","Winners become teachers who spread the dance"],
  MUND,"Seeing milonga dancing change to please judges.",
  J(W["mundial"],W["untango"])),
 ("social","Competition distorts the social dance","Tango is improvised for a partner, not shown to judges.",
  ["Milongas are run by organisers with their own codes, not by contests","Dancers copy winning styles instead of dancing to the music","The milonga's codes are the heritage"],
  NS,"Seeing championships send new dancers to the milongas.",
  J(W["argcod"],K("morel2017"))),
 ],[R_TANGO])

# ---------- Body, Health and Sound ----------
t("cat-body","Dance as Medicine","Should partner dance be prescribed and run as therapy (for Parkinson's, low mood, ageing), or danced for joy with health claims kept modest?",
 "Trials of tango for Parkinson's and studies of dance and ageing are widely quoted; the evidence is small. Health is mapped here, not advised on.","heart",[
 ("therapy","Prescribe dance as therapy","Run partner-dance classes as therapy, with clinicians.",
  ["In a randomised trial both tango and waltz/foxtrot groups improved balance and walking","Dance movement therapy studies favour dance for depression","Partner dance adds touch and company to exercise"],
  J(HACK,KARK),"Larger trials finding no benefit over other exercise.",
  K("hackney2009","karkou2019","liu2023")),
 ("joy","Dance for joy, claims modest","Dance because it is good; keep health claims to what is proven.",
  ["The best-known dementia finding is observational","Reviewers note 'a paucity of high-quality studies'","Medicalising dance can take the fun out"],
  VERG,"A large trial with clear long-term benefit.",
  K("verghese2003","karkou2019")),
 ],[R_DANCE])
t("cat-body","Dancing Through Pain","Should dancers train and compete through pain and minor injury, or stop, rest and get treatment?",
 "Injury is common in competitive ballroom; codes of conduct ask dancers to stop when in pain. Health is mapped here, not advised on.","warning",[
 ("through","Dance through it","Keep training and competing with minor pain.",
  ["Competition calendars and a partner's training cannot wait for every niggle","Competitive dancers treat some soreness as part of high-level training","Stopping lets a partner down"],
  KEIJ,"A minor injury that became chronic.",
  K("keijsers2023")),
 ("rest","Stop and get treatment","Rest and treat injuries; adapt the dance.",
  ["Four in five competitive dancers in one survey had been injured","Codes ask partners to 'adapt, pause, or stop'","Careers last longer with care"],
  KEIJ,"Seeing a rested dancer come back stronger.",
  J(W["herrhealth"],K("keijsers2023"))),
 ],[R_BALL])
t("cat-body","Heels and Dance Shoes","Should followers dance in heels as the tradition and style expect, or should flat dance shoes or sneakers be the norm for everyone?",
 "Ballroom, Latin and tango followers often dance in heels; swing and blues dancers mostly do not.","shoe",[
 ("heels","Heels for followers","Heeled dance shoes for follows in ballroom, Latin and tango.",
  ["Heels shape posture, balance and lines in these dances","The look is part of the art and of the dress rules","Trained dancers build the strength to dance in them"],
  NS,"Pain or injury in the feet and ankles.",
  J(W["wdsfdress"],K("fongyan2011"))),
 ("flats","Flats for everyone","Flat dance shoes or sneakers for all roles.",
  ["High heels send many women to emergency departments even outside dancing","Reviewers find 'little experimental research' supporting traditional dance-shoe beliefs","Flat shoes let anyone take either role"],
  J(MOORE,FONG),"Research showing heels are safe for trained dancers.",
  K("moore2015","fongyan2011")),
 ],[R_DANCE])
t("cat-body","Live Music or DJs","Should social dances be held to live bands and callers' musicians wherever possible, or are recorded music and DJs just as good?",
 "Live music costs more; contra, Lindy and some tango scenes treat it as essential, while golden-age tango is danced to recordings.","speaker",[
 ("live","Live music","Hire musicians for dances whenever possible.",
  ["The dances and their music grew up together, and players respond to the floor","The Frankie Manning Foundation hopes Lindy hop 'will be danced all over the world to live big band music'","It keeps musicians working and the tradition whole"],
  NS,"Events folding because band fees made tickets too dear.",
  J(W["fmf"],W["cdsslang"])),
 ("dj","Recorded music and DJs","DJs play recordings chosen for dancers.",
  ["Golden-age tango is danced to recordings of orchestras that no longer exist","Recordings are cheaper and let small scenes run weekly","A DJ can read the floor and play any era"],
  NS,"A night with a great live band that changed how they danced.",
  J(W["argcod"],K("denniston2007"))),
 ],[R_SWING,R_TANGO,R_CONTRA])

# ---------- Ownership and Money ----------
t("cat-cult","Who Owns Lindy Hop","Should today's Lindy hop scenes centre the dance's Black originators and pay Black artists first, treat the dance as belonging to everyone who learns it, or keep it open to all while crediting its roots?",
 "Lindy hop was created by Black dancers in Harlem and revived largely by white dancers abroad; scholars and festivals now address this directly. "+SENS,"hand",[
 ("centre","Centre Black originators and artists","Put Black history, teachers and musicians at the centre and pay them.",
  ["The dance is African American vernacular culture, created at the Savoy","The revival's scenes are mostly white, and Black dancers were often left out","Foundations now fund 'programs for youth, Black dancers'"],
  NS,"Black dancers in a scene saying the current balance is right.",
  J(W["fmf"],K("unruh2020","hancock2013"))),
 ("everyone","It belongs to everyone who dances it","Lindy hop is a shared global dance; anyone can teach and own it.",
  ["Frankie Manning taught the world and welcomed everyone","Dances have always travelled and changed hands","Race-based roles in a scene divide dancers"],
  NS,"Evidence that Black dancers are being shut out of the scene's money and stages.",
  K("manning2007","hancock2013")),
 ("credit","Open to all, crediting the roots","Welcome everyone, and always credit and teach the African American origins.",
  ["Festival codes now 'honour the African American origins of jazz dance'","Credit costs little and teaches history","It keeps scenes open while correcting the record"],
  NS,"Seeing credit stay as words while money and stages stay unequal.",
  J(W["herroots"],K("unruh2020"))),
 ],[R_LINDY],risk=True)
t("cat-cult","Heritage Listing","Does UNESCO listing protect partner dances such as tango, bachata, Congolese rumba and semba, or does it freeze living dances and serve states more than dancers?",
 "Four partner dances are now on UNESCO's list; kizomba's candidacy is being prepared. [Revision: semba 2026; kizomba pending] "+SENS,"globe",[
 ("protect","Listing protects","Inscription brings recognition, funding and safeguarding.",
  ["States commit to training, documentation and archives","It credits the communities that made the dance","It answers appropriation by naming origins"],
  UNESCO,"Seeing listings bring tourism but nothing to local dancers.",
  J(W["untango"],W["unbach"],W["unrumba"],W["unsemba"])),
 ("freeze","Listing freezes and serves states","Inscription fixes a living dance and puts states in charge of it.",
  ["Milonga organisers in Buenos Aires clashed with city policy even as tango was celebrated","Dances change; an official definition can exclude new forms","Exotic branding sells the dance abroad without the people"],
  NS,"Listings that funded local milongas and teachers directly.",
  K("morel2017","savigliano2018")),
 ],[R_TANGO,R_BACH],risk=True)
t("cat-cult","Selling Passion","Should Latin and tango dance be marketed through passion and sensuality, or as culture and skill?",
 "Studios and congresses sell dances with images of romance; scholars of tango call this an exoticising gaze. "+SENS,"star",[
 ("passion","Market passion and romance","Advertise the romance and sensuality of the dance.",
  ["Passion is what draws many beginners","The dances are romantic","Studios compete for beginners and must sell what draws people in"],
  NS,"Dancers who felt misled or unsafe because of the image.",
  K("mcmains2006")),
 ("culture","Market culture and skill","Advertise the dance's history, music and craft.",
  ["The 'passion' image exoticises Latin American dancers","It sets the wrong expectations about touch","Selling the culture respects the people the dance came from"],
  NS,"Classes failing to attract beginners.",
  K("savigliano2018","pacini1995")),
 ],[R_SALSA,R_TANGO],risk=True)
t("cat-cult","Studios or Clubs","Should partner dance be run mainly by commercial studios and promoters, or by non-profit clubs, societies and volunteers?",
 "Studios, franchises and promoters sit beside volunteer-run societies in most cities.","coin",[
 ("studio","Commercial studios and promoters","Businesses teach and run events.",
  ["Professionals can make a living teaching","Investment brings venues and quality","Customers can choose among businesses and leave a bad one"],
  NS,"Studios pressuring students into expensive contracts.",
  K("mcmains2006")),
 ("club","Non-profit clubs and volunteers","Societies, co-ops and charities run dances.",
  ["Volunteer labour and non-profit status keep prices low","Dancers own and govern their own scene","Affiliated societies 'make their own decisions' about their dances"],
  NS,"Volunteers burning out.",
  J(W["fmfhsds"],W["cdsslang"])),
 ],[R_SWING,R_CONTRA])
assert len(T)==42, len(T)

# ---------- Giving and Receiving (directional pairs; added 2026-12-02 after the freeze, owner decision) ----------
# Directional pairs (AGENTS.md "Directional pair"): type give_receive; each topic has two flanks, rated separately and
# never averaged. Give = the part you play toward a partner; Receive = the part you welcome from a partner. The two
# flanks are stored as the topic's two "poles" in this file (keys "give" and "receive"); the rating is {"give": v, "receive": v}.
GRS="Directional pair: the give and receive flanks are rated separately and never averaged."
t("cat-dir","Taking the Lead, Taking the Follow","How much do you want to dance the leader's part (give the lead) and how much the follower's part (receive a partner's lead)?",
 "Role rules are written per role: competitions and registries keep points, rules and exams separately for leaders and followers. "+GRS,"arrow",[
 ("give","Lead","Dance the leader's part: choose the steps, signal them and steer through the floor.",
  ["Leading is a craft of clear signals, floorcraft and care for a partner","Registries and exams track the leader's part as its own track","Some dancers enjoy shaping the dance as it happens"],
  WSDCR,"Finding that dancing the follow makes a leader dance their own part better, or that a partner would rather swap.",
  J(W["wsdcrole"],W["bfhask"],K("kaminsky2023"))),
 ("receive","Follow","Dance the follower's part: read a partner's signals and answer them, adding your own timing and style.",
  ["Following is active listening and interpretation, not waiting","Many dancers value being surprised by an improvised dance","Contests and exams assess the follower's part in its own right"],
  NS,"Seeing the follow treated as a lesser or passive part, or finding that a leader never listens to the answer.",
  J(W["wsdcrole"],W["ndcacpl"],K("barr2014"))),
 ],[R_DANCE],gr=True)
t("cat-dir","Asking and Being Asked","How much do you want to ask others to dance (give an invitation), and how much to be asked (receive one)?",
 "Floor etiquette puts the first move on someone, and festival rules now say who may ask whom. "+GRS+" "+SENS,"speech",[
 ("give","Ask others to dance","Walk up or signal across the floor and invite someone to dance.",
  ["Festival etiquette tells dancers to ask everyone, which makes asking part of a welcoming floor","Asking is how newcomers and wallflowers get onto the floor","An invitation can be asked in a way that makes a no easy"],
  NS,"Being turned down often enough to stop asking, or hearing from partners that the way you ask is unwelcome.",
  J(W["bfhask"],W["herrno"])),
 ("receive","Be asked to dance","Wait to be invited, or signal that you are open to an invitation.",
  ["Being asked puts a partner's choice first and lets you decline without a scene","Some codes protect the right to decide 'if, when, how, and with whom' you dance","Waiting avoids pushing anyone into a yes"],
  NS,"Waiting and never being asked, or finding that an invitation was hard to refuse.",
  J(W["herrno"],W["bfhno"])),
 ],[R_DANCE,R_TANGO],gr=True)
t("cat-dir","Saying No and Hearing No","How readily do you decline a dance or a move (give a no), and how well do you take a no from a partner (receive one)?",
 "Codes of conduct treat a no as a right and its reception as part of the duty. "+GRS+" "+SENS,"hand",[
 ("give","Say no","Decline a dance or a move, briefly and without explaining.",
  ["Festival codes call a no a right that 'requires no explanation or apology'","Being able to decline makes a yes meaningful","A clear short no is kinder than a long excuse"],
  NS,"Finding that a short no leaves partners hurt and a gentler reason keeps the floor friendly.",
  J(W["bfhno"],W["herrno"])),
 ("receive","Hear no","Take a partner's no without asking why and keep the floor friendly.",
  ["Herräng's code says a no is always okay","Receiving a no well keeps others willing to ask again","Safeguarding bodies treat reaction to a refusal as conduct that can be reported"],
  NS,"Seeing refusals met with pressure that no code of conduct could answer, or a refusal that was really a misunderstanding.",
  J(W["herrno"],W["safesport"],W["cdssproc"])),
 ],[R_DANCE],gr=True)
t("cat-dir","Close Embrace: Holding and Being Held","How much do you want to hold a partner in a close embrace (give), and how much to be held in one (receive)?",
 "Close embrace is the heart of some dances and a line to ask about in others; codes ask first. "+GRS+" "+SENS,"heart",[
 ("give","Hold a partner close","Offer a close embrace and dance chest to chest.",
  ["Tango's connection lives in the embrace","Codes of conduct allow close dancing when it is asked about and agreed","Experienced dancers can signal comfort through the body"],
  NS,"A partner who stiffens or steps back, or later says the embrace was unwanted.",
  J(W["herrno"],W["dunfeed"],K("denniston2007","thompson2005"))),
 ("receive","Be held close","Accept a close embrace from a partner and dance in it.",
  ["Being held close can make dancing feel connected and unhurried","Dunedin's code lets close dancing happen when 'you're both comfortable'","It is a choice that can be made partner by partner"],
  NS,"Discomfort with a stranger's closeness, or a partner who held closer than agreed.",
  J(W["dunfeed"],W["herrno"])),
 ],[R_TANGO,R_KIZ],gr=True)
t("cat-dir","Lifts and Dips: Basing and Flying","How much do you want to lift, dip or throw a partner (give), and how much to be lifted, dipped or thrown (receive)?",
 "Lifts need two people to agree and one to carry the risk; some festivals bar them from the social floor. "+GRS,"spark",[
 ("give","Base: lift and dip a partner","Take a partner's weight in a dip, lift or throw, and keep them safe.",
  ["A dancer's guideline asks the leader to keep 'a protective (rather than a cavalier) attitude' to the partner during these moves","A practice partner makes the moves safer and the guideline advises one","Lindy hop's history includes airsteps"],
  NS,"A fall that injures the person carrying the weight or their partner, or a partner who does not trust the move.",
  J(W["ithaca"],W["bfhair"])),
 ("receive","Fly: be lifted or dipped","Go into a dip, lift or throw and trust the partner to complete it.",
  ["In a throw the flyer takes sole responsibility for the landing","Dunedin's code notes that 'not everyone wants to be dipped'","Codes ask about 'dips, lifts, or big moves' first"],
  NS,"A fall or a landing that hurts, or a partner who skipped the question.",
  J(W["ithaca"],W["dunfeed"],W["herrno"])),
 ],[R_SWING,R_LINDY],gr=True)
t("cat-dir","Feedback on the Floor","How much do you offer a partner feedback while you dance (give), and how much do you welcome it (receive)?",
 "Festival codes ban unsolicited teaching on the social floor; classes and practice partners are another matter. "+GRS,"eye",[
 ("give","Offer feedback","Tell a partner what to adjust, in class, practice or on the floor.",
  ["In class and with a practice partner, feedback is the point","Teaching bodies assess leaders and followers as two sets of candidates","A short, kind correction can save an injury"],
  NS,"Partners who say the feedback was unwanted, or corrections that stopped a social dance from being fun.",
  J(W["bfhteach"],W["dunfeed"],W["istdrole"])),
 ("receive","Welcome feedback","Ask for or accept a partner's feedback and use it.",
  ["Feedback is how dancers improve beyond what lessons cover","Asking for it keeps it solicited","Some codes allow it when something 'is hurting you, or is dangerous'"],
  NS,"Feedback that was unwanted, repeated or from someone unqualified.",
  J(W["dunfeed"],W["bfhteach"])),
 ],[R_DANCE],gr=True)
