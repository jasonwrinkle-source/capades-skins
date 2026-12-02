# Questcapades taxonomy data (Nole/Grok Bot independent run, 2026-12-02). Whole-cloth, blind.
# Activity skin (guide §4.3): each pole is a way of playing, running, publishing or hosting tabletop roleplaying games;
# ratings say how strongly a holder practises or embraces it (positive) or avoids it (negative). Grounded in play culture:
# licences, publisher statements, organised-play rules, convention codes, safety-tool texts and a small body of RPG studies.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving items carry [Revision: ...].
# Key results: texts in their own words (cites.W, fetched 2026-12-02; company claims labelled) plus registry works verified
# online (cites.py / cites_verified.json); none from memory.
NS = "No reliable statistic found."
CATS = [
 ("cat-table","The Table and the GM"),
 ("cat-rules","Rules and Play Styles"),
 ("cat-camp","Campaigns and Formats"),
 ("cat-safe","Safety and Table Culture"),
 ("cat-pub","Actual Play and Publishing"),
 ("cat-ai","AI, Representation and Access"),
 ("cat-money","Money and Where We Play"),
 ("cat-dir","Running and Playing"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False,gr=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk,gr=gr))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_RPG,R_DND,R_DM,R_OSR,R_PF2,R_PBTA,R_SOLO,R_RPGDESIGN=(R("rpg"),R("DnD"),R("DMAcademy"),R("osr"),R("Pathfinder2e"),R("PBtA"),R("Solo_Roleplaying"),R("RPGdesign"))
from stats import *
from cites import K, W
def J(*parts): return "; ".join(p for p in parts if p)
SENS="Sensitive topic: mapped, not ruled on; each side's own published wording is given."

# ---------- The Table and the GM ----------
t("cat-table","Who Has the Final Say","When the rules are silent or unclear, does the GM make a ruling, does the table follow the rules as written, or do players share authority over the fiction?",
 "Old-school, trad and narrative play answer this differently, and the answer shapes every session.","scale",[
 ("rulings","GM rulings (rulings, not rules)","The referee decides what happens using common sense, rolling a die when chance matters.",
  ["Rules cannot cover every action players invent","Fast rulings keep play moving","Players can try anything, not only what is on the sheet"],
  NS,"A table where rulings feel arbitrary and players stop trying bold things.",
  J(W["finch"],K("peterson2025"))),
 ("raw","Rules as written","The table follows the published rules, and the GM applies them consistently.",
  ["Players can plan when outcomes are predictable","It protects players from a GM's whims","Organised play needs the same game at every table"],
  NS,"Rules lookups that stall play for longer than a ruling would take.",
  J(W["pfscheat"],K("zagal2018"))),
 ("shared","Shared authority","Players also narrate outcomes, invent facts and frame scenes.",
  ["The story belongs to everyone at the table","It spreads the GM's workload","Indie designs build it into their rules"],
  NS,"Players who say they want the GM to surprise them.",
  K("white2020","mackay2001")),
 ],[R_RPG,R_OSR])
t("cat-table","Fudging Dice","May the GM change die results behind the screen to save a character or the story, or should rolls stand, even rolled in the open?",
 "Organised-play guidance and table habits differ, and players argue about it constantly.","hole",[
 ("fudge","Fudge for the story","The GM quietly adjusts rolls when a result would spoil the session.",
  ["A bad roll should not end a story the group cares about","New players stay when early deaths are avoided","The GM is responsible for everyone's fun"],
  PFSDEATH,"Players who feel cheated when they learn rolls were changed.",
  J(W["pfsdeath"],K("fine1983"))),
 ("stand","Let the dice stand","Rolls made behind the screen are honoured as rolled.",
  ["Risk only matters if it is real","Players deserve the game they agreed to","Paizo's own guide says it does not advocate fudging"],
  NS,"A beloved campaign ended by a single unlucky roll.",
  J(W["pfsdeath"],W["finch"])),
 ("open","Roll in the open","The GM rolls where everyone can see.",
  ["Transparency builds trust","Shared tension is part of the fun","It removes the temptation to fudge"],
  NS,"Encounters that become predictable once players can see the numbers.",
  J(W["pfscheat"],K("zagal2018"))),
 ],[R_DM])
t("cat-table","Sandbox or Story","Should the GM prepare a plotted story, build an open world for players to explore, or prepare situations and play to find out what happens?",
 "Campaign style is the single largest difference between tables, and players often disagree without naming it.","compass",[
 ("plot","Plotted campaign","The GM prepares a story with planned scenes and a climax.",
  ["Published adventures are built this way","A strong story arc gives sessions meaning","Players who want drama get it reliably"],
  NS,"Players who feel railroaded and stop making choices.",
  J(W["alsafe"],K("peterson2025"))),
 ("sandbox","Sandbox world","The GM builds places and factions; players choose where to go.",
  ["Player choice drives play","The world feels real when it does not wait for the heroes","Old-school play grew up this way"],
  NS,"Players who drift without goals and lose interest.",
  J(W["finch"],K("peterson2025"))),
 ("findout","Play to find out","The GM prepares situations, not outcomes, and discovers the story with the players.",
  ["Nobody, including the GM, knows the ending","Characters' choices really change the story","Narrative designs make it the GM's job"],
  NS,"Sessions that lose shape without a prepared plot.",
  J(W["dwagenda"],K("white2020"))),
 ],[R_DM,R_PBTA])
t("cat-table","Games Without a GM","Do you play with a game master, or with GMless designs where players share the GM's jobs?",
 "Indie and story games have built many GMless designs; most mainstream play still has a GM.","people",[
 ("gm","A game master","One person runs the world and the rules.",
  ["A GM can hide secrets and surprise players","One person keeps the game coherent","It is how most published games work"],
  NS,"A GM who burns out or dominates the table.",
  K("fine1983","mackay2001")),
 ("gmless","GMless play","Players take turns framing scenes and voicing the world.",
  ["No one has to carry the prep","Everyone shares creative control","Designs from the indie scene make it work with clear structures"],
  NS,"Games that stall because nobody wants to take the lead.",
  K("white2020","zagal2018")),
 ],[R_RPGDESIGN])
t("cat-table","The Forever GM","Should one dedicated person always run the game, or should the GM chair rotate around the group?",
 "Many groups depend on one person who always runs; rotation is common in some scenes and rare in others.","repeat",[
 ("forever","One dedicated GM","The same person runs every campaign.",
  ["Running the game is a craft some people love","Consistency helps long campaigns","Not everyone wants to GM"],
  NS,"A GM who has not been a player in years and is burning out.",
  K("fine1983")),
 ("rotate","Rotate the GM chair","Different people run different arcs or campaigns.",
  ["Everyone gets to play","GMing skills spread through the group","It lowers the risk of burnout"],
  NS,"Campaigns that lose quality when a reluctant GM takes over.",
  K("white2020")),
 ],[R_DM])
t("cat-table","Player Against Player","May characters attack or work against each other, or must the party cooperate unless everyone agrees?",
 "Organised play bans non-consensual conflict between characters; some home games thrive on it.","split",[
 ("consent","Cooperate unless all agree","Characters do not harm each other without the other players' consent.",
  ["Party conflict often becomes player conflict","Strangers at a public table need a cooperative baseline","The game is built for teams"],
  NS,"Rich stories lost because characters could never really clash.",
  J(W["pfspvp"],W["pfscoc"])),
 ("pvp","Rivalry and betrayal allowed","Characters can scheme and fight each other when the fiction leads there.",
  ["Conflict between characters drives drama","Some games are designed around betrayal","Agreeing up front keeps it fun"],
  NS,"A player who leaves the group after a betrayal.",
  K("fine1983","mackay2001")),
 ],[R_RPG])

# ---------- Rules and Play Styles ----------
t("cat-rules","Rules-Heavy or Rules-Light","Do you prefer detailed rules for many situations, or a short rule set the table interprets?",
 "Tables split between crunchy systems such as Pathfinder and rules-light games of a few pages.","layers",[
 ("heavy","Rules-heavy","Detailed rules cover combat, skills and character building.",
  ["Character building is a game in itself","Clear rules settle arguments","Tactics reward mastery"],
  NS,"New players who give up because the book is too long.",
  J(W["pfscheat"],K("zagal2018"))),
 ("light","Rules-light","A few pages of rules; the table fills gaps.",
  ["Less time with books, more time playing","Easy to teach newcomers","Rules get out of the way of the story"],
  NS,"Arguments that a clear rule would have prevented.",
  J(W["finch"],W["dwagenda"])),
 ],[R_PF2,R_OSR])
t("cat-rules","Old-School, Narrative or Trad","Which play culture do you practise: old-school (OSR) exploration and risk, narrative games built around story mechanics, or traditional campaign play?",
 "These three cultures have their own designs, blogs and values, and often talk past each other.","tree",[
 ("osr","Old-school (OSR)","Exploration, player skill, lethal danger and referee rulings.",
  ["Player cleverness beats character stats","Danger makes every choice matter","It reclaims the hobby's first style"],
  NS,"Players who want their character's story to matter more than survival.",
  J(W["finch"],K("peterson2025"))),
 ("narrative","Narrative (story games)","Mechanics that drive drama, such as Powered by the Apocalypse or Forged in the Dark.",
  ["Rules exist to produce good stories","Players share authority","Open licences let a design scene flourish"],
  NS,"Players who find story mechanics break immersion.",
  J(W["dwagenda"],W["bitdcc"],K("white2020"))),
 ("trad","Traditional campaign play","A GM-led campaign with a main published system such as D&D or Pathfinder.",
  ["It is how most people learn the hobby","Published support is huge","A balance of story, combat and exploration"],
  NS,"Groups that find the big systems too slow.",
  J(W["srd52"],K("zagal2018"))),
 ],[R_OSR,R_PBTA,R_DND])
t("cat-rules","Character Death","Should character death be a real and frequent risk, possible but rare, or only by the player's choice?",
 "Lethality shapes tone; organised play and old-school play take different views.","warning",[
 ("lethal","Real and frequent risk","Characters die when the dice and choices say so.",
  ["Risk makes success meaningful","Horror and old-school play depend on it","Players learn caution and cleverness"],
  NS,"Players who stop investing in characters they expect to lose.",
  J(W["pfsdeath"],W["finch"])),
 ("rare","Possible but rare","Death can happen but the game is tuned so it seldom does.",
  ["Long campaigns need surviving characters","New players stay when early death is avoided","Danger is still felt"],
  PFSDEATH,"Players who feel no real danger.",
  W["pfsdeath"]),
 ("choice","Only by the player's choice","A character dies only if its player agrees.",
  ["The player owns the character's story","Death can be a dramatic choice, not a random loss","It protects investment in long arcs"],
  NS,"Fights that feel hollow because no one can lose.",
  K("white2020","bowmanlieberoth2018")),
 ],[R_DM,R_OSR])
t("cat-rules","Balanced Encounters","Should fights be balanced to the party's level, or should the world include threats far too strong to fight?",
 "Encounter-building rules assume balance; old-school play prizes an indifferent world.","scale",[
 ("balanced","Balanced to the party","Encounters are built to challenge but not overwhelm.",
  ["Players enjoy fair challenges","Encounter rules make balancing easy","Organised play needs predictable difficulty"],
  NS,"Players who never need to flee or negotiate.",
  J(W["pfsdeath"],K("zagal2018"))),
 ("world","An indifferent world","Some threats are beyond the party; players must judge when to run.",
  ["Players learn to scout and avoid fights","The world feels real","Finch's primer rejects 'well-balanced challenges'"],
  NS,"Total party kills that end campaigns players loved.",
  J(W["finch"],K("peterson2025"))),
 ],[R_OSR,R_DM])
t("cat-rules","Grid or Theatre of the Mind","Is combat played on a grid with miniatures or maps, or described in words and imagined?",
 "Virtual tabletops and miniatures make grids easy; many groups prefer to imagine.","grid",[
 ("grid","Grid and maps","Positions and distances are tracked on a map.",
  ["Tactics are clear and fair","Virtual tabletops handle the bookkeeping","Visual maps help many players follow along"],
  ROLL20,"Fights slowing down as players count squares.",
  J(W["roll20"],K("zhu2023"))),
 ("mind","Theatre of the mind","The GM describes the scene; players imagine positions.",
  ["Faster combat","No need for maps or minis","Imagination fills in more than a map can show"],
  NS,"Arguments over who was where.",
  J(W["finch"],K("fine1983"))),
 ],[R_DND])
t("cat-rules","Homebrew or Rules as Published","Do you change the rules and invent content for your table, or play the game as published?",
 "Homebrew is a large part of the hobby; organised play forbids most of it.","hand",[
 ("homebrew","Homebrew freely","House rules, invented classes, monsters and settings.",
  ["Every table is different","Designing is part of the fun","Published rules have gaps and flaws"],
  NS,"Players confused by house rules they never agreed to.",
  J(W["srd52"],K("peterson2025"))),
 ("published","Play as published","Use the official rules and options.",
  ["Players can move between tables","Designers tested the balance","Organised play depends on it"],
  NS,"Rules that do not fit the table's style, played anyway.",
  J(W["pfscheat"],W["aldisrupt"])),
 ],[R_DND,R_PF2])
t("cat-rules","Alignment","Should characters carry an alignment such as lawful good or chaotic evil, or should games drop it?",
 "Pathfinder removed alignment in its remaster; D&D's 2024 SRD still lists it.","compass",[
 ("keep","Keep alignment","A shorthand for a character's moral compass.",
  ["It helps new players picture a character","Some spells and monsters depend on it","It is part of the game's tradition"],
  NS,"Arguments at the table over what an alignment requires.",
  J(W["srd52"],K("ewalt2013"))),
 ("drop","Drop alignment","Characters' values are described, not labelled.",
  ["Labels flatten moral complexity","Labelling whole peoples as evil is a problem","Paizo removed it in moving to the ORC licence"],
  NS,"Players who miss a quick moral shorthand.",
  J(W["remaster"],K("cote2024"))),
 ],[R_DND,R_PF2])

# ---------- Campaigns and Formats ----------
t("cat-camp","Campaign Length","Do you prefer years-long campaigns, short arcs of a few months, or one-shots?",
 "Long campaigns are an ideal for many players; scheduling makes them rare.","clock",[
 ("long","Long campaigns","One story and set of characters over months or years.",
  ["Characters grow and stories pay off","Friendships deepen","Published campaigns support long play"],
  NS,"Campaigns that collapse halfway through.",
  K("fine1983","peterson2025")),
 ("arcs","Short arcs","A few months, then a new game or system.",
  ["It fits busy lives","Groups try more systems","Stories end before they fizzle"],
  NS,"Players who want their characters to grow for longer.",
  K("white2020")),
 ("oneshot","One-shots","A complete game in one session.",
  ["Easy to schedule","Perfect for conventions and new players","Organised play is built around them"],
  NS,"Players who never get attached to a character.",
  J(W["alsafe"],W["pfsdeath"])),
 ],[R_DM])
t("cat-camp","Published or Homemade Adventures","Do you run published adventures, or write your own?",
 "Publishers sell adventures and campaigns; many GMs write everything themselves.","book",[
 ("published","Published adventures","Run adventures written by professionals.",
  ["Saves preparation time","Tested and edited","Shared experiences across tables"],
  NS,"GMs who struggle to adapt a published book to their players.",
  J(W["alsafe"],W["aldisrupt"])),
 ("homemade","Write your own","The GM creates the adventures.",
  ["Tailored to the players","Creative satisfaction","No cost"],
  NS,"Burnout from weekly preparation.",
  J(W["finch"],K("fine1983"))),
 ],[R_DM])
t("cat-camp","Session Zero","Should every campaign begin with a session to agree on tone, content, expectations and logistics?",
 "Session zero has moved from niche advice to standard guidance in rulebooks and toolkits.","speech",[
 ("always","Always hold a session zero","Agree on tone, content limits, characters and scheduling before play.",
  ["It prevents mismatched expectations","Safety and content limits are set before they matter","Characters fit together"],
  NS,"Groups who say the session felt like paperwork.",
  J(W["a5esz"],W["dhlv"])),
 ("optional","Start playing","Jump in and adjust as you go.",
  ["Play teaches more than talk","Friends already know each other","Organised play has no time for it"],
  NS,"A campaign that falls apart over expectations nobody voiced.",
  J(W["pfscont"],K("fine1983"))),
 ],[R_DM,R_RPG])
t("cat-camp","Open Tables","Do you play with a fixed group, or with an open table where whoever is free that week joins?",
 "Fixed groups are the norm; open tables (such as 'West Marches' play) solve scheduling.","people",[
 ("fixed","Fixed group","The same players every session.",
  ["Stories can be personal","Trust builds over time","Characters can be woven together"],
  NS,"Campaigns cancelled whenever one player is absent.",
  K("fine1983")),
 ("open","Open table","Players join whichever session they can make.",
  ["Scheduling is easy","New players can join at any time","Old-school and organised play both work this way"],
  NS,"Shallow stories because the party changes every week.",
  J(W["finch"],W["pfsdeath"])),
 ],[R_OSR])
t("cat-camp","Solo Play","Do you play roleplaying games alone, using oracles and journaling games?",
 "Solo roleplaying has grown into its own scene with dedicated designs.","eye",[
 ("solo","Play solo","Oracles, tables and journaling prompts replace the group.",
  ["No scheduling","A creative outlet anytime","Journaling games make reflection part of play"],
  NS,"Players who miss the social side.",
  K("white2020","zagal2018")),
 ("group","Only with a group","Roleplaying is a social activity.",
  ["The point is shared imagination","Others surprise you","Friendship is half the hobby"],
  NS,"Long gaps between group sessions.",
  K("fine1983","bowmanlieberoth2018")),
 ],[R_SOLO])

# ---------- Safety and Table Culture ----------
t("cat-safe","The X-Card","Should tables use the X-Card, letting anyone edit out content without explaining why?",
 "The X-Card is the best-known safety tool; organised play encourages it and some players resist it. "+SENS,"warning",[
 ("use","Use the X-Card","A card anyone can tap to remove content, no explanation needed.",
  ["People matter more than the game","Not everyone can speak up in the moment","Organised play encourages it with strangers at the table"],
  NS,"Evidence that the tool is used to shut down play rather than protect players.",
  J(W["xcard"],W["xcardgm"],W["pfscont"])),
 ("without","Talk instead of tools","Players raise problems directly or after the game.",
  ["Friends can simply talk","Formal tools can feel clinical","Some GMs fear it limits creativity"],
  NS,"A player who leaves without ever saying what went wrong.",
  K("spencer2025","bowmanhugaas2025")),
 ],[R_RPG],risk=True)
t("cat-safe","Lines and Veils","Should groups list topics that are banned outright (lines) and topics kept off-screen (veils)?",
 "Lines and veils are standard in session-zero guidance from several publishers. "+SENS,"eye",[
 ("list","List lines and veils","Agree before play what never appears and what happens off-screen.",
  ["It sets limits before they are tested","A living list can change during the campaign","It allows dark games with clear edges"],
  NS,"Lists so long that the game loses its themes.",
  J(W["dhlv"],W["pfscont"])),
 ("trust","Trust the GM's judgement","The GM reads the room and adjusts.",
  ["Experienced GMs know their players","Lists cannot anticipate everything","Some players do not want to disclose their limits"],
  NS,"Content that hurt a player who never felt able to say so.",
  K("spencer2025","bowmanhugaas2025")),
 ],[R_RPG],risk=True)
t("cat-safe","Content Warnings in Adventures","Should published adventures and event listings carry content warnings?",
 "Official organised-play adventures now list warnings; some players dislike spoilers. "+SENS,"flag",[
 ("warn","Warn up front","List themes such as violence, body horror or abuse with the adventure.",
  ["Players can choose informed","Strangers at public events have no session zero","It lets GMs prepare adjustments"],
  NS,"Players saying the warnings spoiled the story.",
  J(W["alsafe"],W["pfscont"])),
 ("none","No warnings","Let the story surprise players.",
  ["Warnings spoil twists","Horror depends on the unknown","Players can ask the GM"],
  NS,"A player blindsided by content tied to their own trauma.",
  K("spencer2025")),
 ],[R_DND],risk=True)
t("cat-safe","Leaving the Table","May any player step away or leave a session at any time without explanation (an 'open door' rule)?",
 "Safety toolkits include an open-door rule; some groups value commitment to the session. "+SENS,"lock",[
 ("open","Open door","Anyone may leave or take a break, no questions asked.",
  ["People matter more than the game","It prevents players from feeling trapped","It costs the group little"],
  NS,"Sessions disrupted by frequent departures.",
  J(W["xcard"],W["tstk"])),
 ("commit","Commit to the session","Players agree to stay unless there is a real problem.",
  ["The group plans around attendance","Leaving mid-session hurts the story","Problems should be talked through"],
  NS,"A player who stayed through content that harmed them.",
  K("fine1983")),
 ],[R_RPG],risk=True)
t("cat-safe","Codes of Conduct and Bans","Should conventions, stores and online communities run written codes of conduct with bans for harassment, or rely on informal norms?",
 "Conventions and organised play now publish codes; small groups often rely on trust. "+SENS,"shield",[
 ("written","Written codes and bans","Clear rules, a reporting route and removal for harassment.",
  ["Victims need a clear route to report","Rules apply to famous creators too","Public events cannot rely on trust between strangers"],
  NS,"Codes used to settle personal disputes.",
  J(W["gencoc"],W["genban"],W["pfscoc"])),
 ("informal","Informal norms","Small groups manage behaviour themselves.",
  ["Friends know each other","Formal rules feel heavy for a home game","Volunteers cannot run investigations"],
  NS,"A serious incident that informal norms failed to stop.",
  K("fine1983")),
 ],[R_RPG],risk=True)
t("cat-safe","Dark Themes","Should games embrace horror and dark themes with care, or keep content light?",
 "Horror games thrive on fear; scholars ask whether consent tools are enough for it. "+SENS,"mask",[
 ("dark","Embrace dark themes with care","Horror, tragedy and moral weight, with safety structures in place.",
  ["Fiction lets people face fear safely","Clear limits make intense play possible","Care ethics asks GMs to keep checking in"],
  NS,"A player harmed by an 'unknown unknown' no tool anticipated.",
  K("spencer2025","bowmanhugaas2025")),
 ("light","Keep it light","Adventure and humour, avoiding the heaviest themes.",
  ["Games are for fun","Public tables include strangers and children","It avoids harm without tools"],
  NS,"Players who want to explore serious themes and feel shut out.",
  J(W["pfscont"],K("laycock2015"))),
 ],[R_RPG],risk=True)
t("cat-safe","Sexual Content","Should sexual content appear at the table, be faded to black, or be kept out entirely?",
 "Organised play keeps sexual content out; adult home games vary widely. "+SENS,"lock",[
 ("out","Keep it out","No sexual content at the table.",
  ["Public play includes strangers and minors","It is a common line in safety lists","Codes of conduct bar lewd conduct"],
  NS,"Adult groups who feel their stories are censored.",
  J(W["pfscoc"],W["pfscont"])),
 ("fade","Fade to black","Romance can happen, but intimate scenes happen off-screen.",
  ["It allows relationships without explicit content","A veil is a standard tool","Most players are comfortable with it"],
  NS,"Players uncomfortable with any romance.",
  W["dhlv"]),
 ("consent","Allowed with explicit consent","Adult groups agree to include it.",
  ["Adults can choose their fiction","Safety tools make it possible","Some games are designed for it"],
  NS,"A player pressured into content they did not want.",
  K("bowmanhugaas2025")),
 ],[R_RPG],risk=True)
t("cat-safe","Teaching New Players","Should new players learn as they play, or learn the rules before joining?",
 "Actual play brought many newcomers; experienced players differ on how to bring them in.","school",[
 ("learn","Learn as you go","New players join and pick up rules during play.",
  ["Play is the best teacher","It removes barriers to entry","Actual play shows newcomers the fun first"],
  NS,"Sessions slowed by constant rules questions.",
  J(W["guinness"],K("chng2026"))),
 ("rules","Learn the rules first","New players read the basics before joining.",
  ["It respects the other players' time","Players make better choices","Organised play expects it"],
  NS,"Newcomers who never join because the book is too much.",
  J(W["pfscheat"],K("zagal2018"))),
 ],[R_DND])

# ---------- Actual Play and Publishing ----------
t("cat-pub","Actual Play","Is actual play (streamed or recorded games) a good model for home tables, or does it set unrealistic expectations?",
 "Actual-play shows brought millions to the hobby, and publishers now make their own.","star",[
 ("inspire","Actual play inspires","Shows teach and inspire players and GMs.",
  ["It brought a wave of new players","Watching good play teaches craft","It shows what the hobby can be"],
  CRKS,"Home GMs who feel they cannot match professional voice actors.",
  J(W["guinness"],K("chng2026"))),
 ("unreal","Unrealistic expectations","Performed games are entertainment, not a model.",
  ["Performers are professionals with editing and budgets","Home games have different goals","Players may expect a show"],
  NS,"Evidence that viewers who start playing still enjoy ordinary tables.",
  K("chng2026","mackay2001")),
 ],[R_DND])
t("cat-pub","Streaming Your Home Game","Should groups stream or record their own games, or keep play private?",
 "Fan content policies allow streaming; many groups prefer privacy.","speaker",[
 ("stream","Stream or record","Share the game on Twitch, YouTube or podcasts.",
  ["It builds a community","Publishers' fan policies allow it","Some creators earn a living"],
  NS,"Players who perform for the camera instead of each other.",
  J(W["srdfan"],W["guinness"])),
 ("private","Keep it private","The table is for the players.",
  ["Privacy lets players take creative risks","No pressure to perform","Content limits are easier to set"],
  NS,"Groups who later wish they had a record.",
  K("fine1983","chng2026")),
 ],[R_DND])
t("cat-pub","Open Licences","Should game rules be shared under irrevocable open licences such as Creative Commons or ORC, under a company licence such as the OGL, or kept closed?",
 "In January 2023 a proposed OGL change led Wizards to place SRD 5.1 under Creative Commons and Paizo to launch the ORC licence.","link",[
 ("open","Irrevocable open licences","Creative Commons or ORC, which no company can revoke.",
  ["The 2023 OGL episode showed company licences can be threatened","Creators can build businesses safely","Irrevocability is built into the licence"],
  OGLSURV,"An open licence used to strip value from the original publisher.",
  J(W["wotcc"],W["orcfaq"],W["srd52"])),
 ("ogl","The OGL","Keep using the Open Game License 1.0a.",
  ["A large body of work already uses it","Wizards left it 'in place, as is'","Familiar terms for publishers"],
  NS,"Another attempt to change or deauthorise it.",
  J(W["wotcc"],K("iantorno2024"))),
 ("closed","Closed rules","Publishers keep their rules proprietary.",
  ["Publishers control quality","It protects investment in design","Licensing can be granted case by case"],
  NS,"Communities that abandon a closed system.",
  K("odonnell2023")),
 ],[R_RPGDESIGN,R_DND],risk=False)
t("cat-pub","Community Content Programmes","Should creators publish through publishers' community programmes such as the DMs Guild or Pathfinder Infinite, or independently?",
 "Community programmes give access to settings in exchange for a revenue share and limits.","coin",[
 ("program","Community programmes","Publish in an official setting through the publisher's marketplace.",
  ["Access to official settings and names","A built-in audience","Simple terms"],
  NS,"Creators who find the revenue share too small.",
  J(W["dmsguild"],W["pfinfai"])),
 ("indie","Publish independently","Use open licences or original systems and sell anywhere.",
  ["Creators keep control and more revenue","No exclusivity","Open licences make it legal"],
  NS,"Independent titles that sell few copies without an official setting.",
  J(W["bitdcc"],W["fatecc"],K("white2020"))),
 ],[R_RPGDESIGN])
t("cat-pub","Crowdfunding","Should games be funded through crowdfunding, or through traditional publishing?",
 "Crowdfunding funds many RPGs, from small zines to record-breaking campaigns.","coin",[
 ("crowd","Crowdfund","Fund games through Kickstarter, BackerKit and similar platforms.",
  ["Creators reach fans directly","It proves demand before printing","It funds projects publishers would not take"],
  CRKS,"Delayed or undelivered projects.",
  J(W["guinness"],K("trammell2023"))),
 ("trad","Traditional publishing","Publishers fund games and sell through stores.",
  ["Backers carry no risk","Stores get stock","Publishers provide editing and distribution"],
  NS,"Games that never get made because publishers turned them down.",
  K("ewalt2013")),
 ],[R_RPGDESIGN])
t("cat-pub","Books or Digital Platforms","Do you play from physical books, or from digital platforms such as D&D Beyond or virtual tabletops?",
 "Digital tools are spreading; many players and stores value books.","book",[
 ("books","Physical books","Printed rulebooks and adventures.",
  ["Books are owned for good","Stores and in-person play depend on them","Screens distract from play"],
  NS,"Players who stop buying books once digital tools are good enough.",
  K("ewalt2013","fine1983")),
 ("digital","Digital platforms","Digital rules, character builders and virtual tabletops.",
  ["Tools do the bookkeeping","Play anywhere","Searchable rules"],
  ROLL20,"A platform shutting down and taking purchases with it.",
  J(W["roll20"],K("zhu2023"))),
 ],[R_DND])
t("cat-pub","New Editions","Should players adopt new editions, or keep playing older ones?",
 "D&D's 2024 revision and Pathfinder's remaster are the latest; old editions keep loyal players.","repeat",[
 ("new","Adopt new editions","Move to the latest rules when they arrive.",
  ["Designers fix problems","New players start with current books","Organised play moves on"],
  SRDCC,"Players priced out of buying new books.",
  J(W["srd52"],W["remaster"])),
 ("old","Keep older editions","Keep playing the edition the group knows.",
  ["Books already owned still work","Each edition has its own style","Old-school play revives early editions"],
  NS,"Groups who cannot find new players for an old edition.",
  J(W["finch"],K("peterson2025"))),
 ],[R_DND,R_OSR])

# ---------- AI, Representation and Access ----------
t("cat-ai","AI Art and Text in Published Games","Should published games use generative AI for art or text?",
 "Major publishers ban it for their own products; marketplaces label or filter it; an executive has called adoption inevitable. "+SENS,"warning",[
 ("ban","No generative AI","Publishers require human-made art and text.",
  ["Artists' livelihoods depend on commissions","AI models are trained on artists' work without consent","Customers expect human work"],
  NS,"Detection failures that wrongly accuse human artists.",
  J(W["wotai"],W["paizoai"],W["pfinfai"])),
 ("label","Allow with labels","AI content is allowed but labelled so buyers can choose.",
  ["Buyers can filter it out","Small creators cannot afford art","Labels respect choice on both sides"],
  NS,"Labels ignored or applied inconsistently.",
  J(W["dtrpgai"],W["cocks"])),
 ],[R_RPGDESIGN],risk=True)
t("cat-ai","AI at the Table","Should players and GMs use AI tools for preparation, or as a game master, or not at all?",
 "Researchers test language models as GMs; players use AI for preparation; many oppose it. "+SENS,"question",[
 ("prep","AI for preparation","Use AI for names, ideas, images or summaries.",
  ["It saves preparation time","It helps GMs with little time","An executive says his players all use it"],
  COCKS,"Players disappointed by generic AI ideas.",
  J(W["cocks"],K("callisonburch2022"))),
 ("aigm","AI as game master","A language model runs the game.",
  ["Play any time without a human GM","Research shows models can follow game state","It could help solo players"],
  CALLB,"Evidence that AI GMs cannot keep a story coherent.",
  K("callisonburch2022","zhu2023")),
 ("none","No AI at the table","The game is human imagination.",
  ["Creativity is the point of the hobby","Training data raises ethical problems","Publishers take the same line"],
  NS,"A tool so useful that most players adopt it.",
  J(W["wotgiants"],W["paizoai"])),
 ],[R_RPG],risk=True)
t("cat-ai","Species and Lineage","Should fantasy peoples carry fixed traits and cultures, should players choose traits freely, or should 'race' be rethought?",
 "Publishers have revised how fantasy peoples work after criticism of racial essentialism. "+SENS,"globe",[
 ("fixed","Fixed traits and cultures","Each people has set traits and a typical culture.",
  ["It makes worlds distinct","Classic fantasy works this way","It helps players choose"],
  NS,"Players who find their choices limited by stereotypes.",
  K("ewalt2013")),
 ("free","Free choice of traits","Players choose traits independently of ancestry.",
  ["Characters are individuals","It avoids biological determinism","Recent rules move this way"],
  NS,"Worlds that lose their distinct peoples.",
  J(W["srd52"],K("cote2024"))),
 ("rethink","Rethink race entirely","Examine how games depict peoples, including colonial tropes.",
  ["'Monstrous' peoples echo real-world racism","Scholars trace colonial patterns in the game","Publishers have apologised for offensive material"],
  NS,"Players who feel fantasy is being politicised.",
  J(W["hadozee"],K("justice2024","trammellgarcia2024"))),
 ],[R_DND],risk=True)
t("cat-ai","Sensitivity Reading","Should publishers use sensitivity readers and cultural consultants?",
 "Publishers' apologies for offensive material have pushed vetting into the process. "+SENS,"eye",[
 ("read","Use sensitivity readers","Consultants review depictions of real cultures and groups.",
  ["It catches harm before publication","Communities depicted deserve a voice","It costs less than a recall"],
  NS,"Creators who say consultants flattened their work.",
  J(W["hadozee"],K("trammell2023"))),
 ("free","Leave it to the creator","Creators decide; readers respond.",
  ["Art should take risks","Consultants cannot speak for whole groups","Criticism after release is enough"],
  NS,"A release that hurt players and had to be withdrawn.",
  K("ewalt2013")),
 ],[R_RPGDESIGN],risk=True)
t("cat-ai","Accessibility","Should games and events be built for disabled players from the start, or adapted when someone asks?",
 "Braille and audio editions, accessible events and adapted play are growing.","hand",[
 ("design","Design for access","Accessible formats, colour-safe design and accessible venues from the start.",
  ["Disabled players are part of the community","Retrofits are harder than design","It benefits everyone"],
  BRAILLE,"Accessibility features no one uses.",
  J(W["braille"],W["nls"],K("grasmo2026"))),
 ("adapt","Adapt on request","Tables and events adjust when a player asks.",
  ["Needs vary widely","Small creators have few resources","Tables can be flexible"],
  NS,"Players who never ask and never come.",
  J(W["genacc"],K("fine1983"))),
 ],[R_RPG])
t("cat-ai","Play as Therapy","Should roleplaying games be used in therapy and social-skills groups, or kept as recreation?",
 "Therapists run D&D groups; reviews call the evidence promising but preliminary.","heart",[
 ("therapy","Therapeutic use","Clinicians use roleplaying games in therapy and skills groups.",
  ["Roleplay is an established therapeutic method","Participants report social confidence","Games lower barriers to treatment"],
  HENR,"Trials that find no benefit over other group activities.",
  K("henrich2021","abbott2021")),
 ("play","Just play","Games are recreation; benefits are a bonus.",
  ["Evidence is preliminary","Therapy needs trained clinicians","Fun is reason enough"],
  NS,"Strong trial evidence of clinical benefit.",
  K("henrich2021","bowmanlieberoth2018")),
 ],[R_DM])

# ---------- Money and Where We Play ----------
t("cat-money","Paid Game Masters","Should GMs be paid to run games, or should GMing stay a volunteer role among friends?",
 "Platforms for paid GMs have grown; some players see paying as changing the hobby.","coin",[
 ("paid","Pay the GM","Professional GMs charge for sessions.",
  ["GMing is skilled labour","It gives players without groups a table","It opens income for marginalised and disabled GMs"],
  SPPAY,"Players who feel the relationship becomes transactional.",
  J(W["spclaim"],W["spsafe"])),
 ("free","Volunteer GMs","GMs run games for free among friends or communities.",
  ["Play is a gift among friends","Money changes the relationship","Organised play runs on volunteers"],
  NS,"Volunteer GMs burning out.",
  J(W["pfscoc"],K("fine1983"))),
 ],[R_DM])
t("cat-money","Organised Play or Home Games","Do you play in organised play campaigns at stores and conventions, or only in private home games?",
 "Organised play brings strangers together under shared rules; home games set their own.","shield",[
 ("op","Organised play","Pathfinder Society, Adventurers League and similar programmes.",
  ["Play anywhere with the same character","Meet new players","Clear rules and conduct codes"],
  ALFIN,"Players who find organised play too restrictive.",
  J(W["pfscoc"],W["alsafe"])),
 ("home","Home games","Private groups of friends.",
  ["Total freedom","Deeper stories","Comfort with friends"],
  NS,"Players who cannot find a home group.",
  K("fine1983")),
 ],[R_PF2,R_DND])
t("cat-money","Online or In Person","Do you play online through virtual tabletops and voice chat, or in person?",
 "Online play has grown into a major part of the hobby.","globe",[
 ("online","Online","Virtual tabletops, Discord and video calls.",
  ["Play with friends anywhere","Tools automate bookkeeping","Disabled and remote players can join"],
  FIREB,"Players who feel disconnected online.",
  J(W["roll20"],K("zhu2023"))),
 ("inperson","In person","Around a physical table.",
  ["Body language and presence","Fewer distractions","Local stores and communities"],
  NS,"Groups that cannot find enough local players.",
  K("fine1983","ewalt2013")),
 ],[R_RPG])
t("cat-money","Cost of Entry","Should core rules be free, or should players pay for premium books?",
 "Free rules (SRDs, basic rules, pay-what-you-want PDFs) sit beside premium books.","coin",[
 ("free","Free core rules","Rules free online; pay for extras.",
  ["Anyone can start","Open licences make it possible","It grows the hobby"],
  SRDCC,"Publishers who cannot fund design.",
  J(W["srd52"],W["bitdcc"])),
 ("premium","Premium books","Pay for professionally produced rules.",
  ["Professionals deserve pay","Quality costs money","Books are lasting"],
  NS,"Players priced out.",
  K("ewalt2013","trammell2023")),
 ],[R_RPG])
t("cat-money","RPGs in Schools and Libraries","Should roleplaying games be run in schools and libraries as learning activities?",
 "Teachers and librarians run games; scholars study consent and power in classroom play.","school",[
 ("school","Bring RPGs to schools","Games for literacy, social skills and creativity.",
  ["Roleplay builds literacy and collaboration","Libraries reach players who cannot afford books","Structured consent tools fit classrooms"],
  NS,"Teachers who find games hard to assess.",
  K("roda2025","yolac2026")),
 ("outside","Keep them outside school","Games belong to free time.",
  ["Compulsory play stops being play","Power dynamics in class complicate consent","Old fears about RPGs linger"],
  NS,"Students who discover the hobby only through school.",
  K("roda2025","laycock2015")),
 ],[R_DM])
assert len(T)==44

# ---------- Running and Playing (directional pairs; added 2026-12-02 after the freeze, owner decision) ----------
# Directional pairs (AGENTS.md "Directional pair"): type give_receive; give = the part you take toward the table,
# receive = the part you welcome from the person who has it. Stored as two flanks keyed "give" and "receive";
# rating {"give": v, "receive": v}. Direction is never averaged.
GRS="Directional pair: the give and receive flanks are rated separately and never averaged."
t("cat-dir","Running the Game or Playing in It","How much do you want to run the game (give a table your time as GM) and how much to play in someone else's game (receive a GM's work)?",
 "Most tables have one GM and several players; surveys find many people do both, and some GMs would rather be players. "+GRS,"mask",[
 ("give","Run the game","Prepare the world, play its people and referee the rules for others.",
  ["Running a game lets you shape the world and keep a group together","Referees' guides describe the job as a craft with its own agenda","In most games a table needs someone in the GM's chair"],
  SIDHU,"Finding that running costs more time and energy than the group's play is worth to you.",
  J(W["dwagenda"],K("sidhu2024","fine1983"))),
 ("receive","Play in someone else's game","Make a character and play, leaving the world and rules to the GM.",
  ["Playing is the part many people came for, with no prep","It lets you be surprised by a world you did not write","It is the other half of a table that works"],
  SOWD,"A table that has no GM unless you take the chair.",
  J(W["sow"],K("sidhu2024","mackay2001"))),
 ],[R_RPG,R_DM],gr=True)
t("cat-dir","Making Rulings and Accepting Them","How much do you want to make the call when the rules are silent (give a ruling) and how much to accept the GM's call as a player (receive one)?",
 "Old-school primers tell referees to make rulings, not rules; organised play tells GMs they are empowered; players live with the result. "+GRS,"scale",[
 ("give","Make the ruling","Decide what happens at the table when the book is silent or unclear.",
  ["An old-school primer says 'Most of the time in old-style gaming, you don’t use a rule; you make a ruling'","Organised play lets GMs choose what serves the table","Fast rulings keep play moving"],
  NS,"Rulings that feel arbitrary and players who stop trying bold things.",
  J(W["finch"],W["pfscont"],K("peterson2025"))),
 ("receive","Accept the GM's ruling","Take the GM's call, argue it afterwards and keep playing.",
  ["Playing on keeps the session moving","Trust in the GM is part of what a table agrees to","Dungeon World's agenda tells the GM 'You’re not trying to beat the players'"],
  NS,"A GM whose calls favour one side or contradict each other.",
  J(W["dwagenda"],W["finch"])),
 ],[R_RPG,R_OSR],gr=True)
t("cat-dir","Calling a Pause and Honouring It","How readily do you call a pause or an edit at the table (give a stop) and how readily do you honour a call and adapt (receive it)?",
 "Safety tools such as the X-Card put the stop in anyone's hand and ask everyone else to honour it. "+GRS+" "+SENS,"shield",[
 ("give","Call a pause or edit","Tap the X-Card, name a line or ask to change the scene, with no reason owed.",
  ["The X-Card text says 'You don’t have to explain why'","Calling early keeps a small problem small","Lines named at session zero are topics players 'do not want in the game'"],
  NS,"Finding that nobody honours a call, or that calls are made so often that play stalls.",
  J(W["xcard"],W["dhlv"],K("bowmanhugaas2025"))),
 ("receive","Honour a call and adapt","When someone calls a pause or an edit, stop, change the scene and carry on.",
  ["The X-Card notes say it is not okay to use 'you didn't use the X-Card' as a defense","Many GMs find the tool does not limit their creativity","Organised play's DM guide says to address disruptions as soon as anyone might be uncomfortable"],
  NS,"A call that was used to disrupt a game, or a GM who feels every edit as an attack.",
  J(W["xcardgm"],W["aldisrupt"],W["pfscont"])),
 ],[R_RPG],gr=True)
t("cat-dir","Character Death: Dealing It and Facing It","How willing are you to put characters at real risk of death as GM (give danger) and to risk your own character's death as a player (receive it)?",
 "Death is a feature of some games and the end of a story in others; organised play asks GMs to weigh the players' experience. "+GRS,"warning",[
 ("give","Put characters at real risk","As GM, let dice and choices kill characters and do not rescue them.",
  ["Pathfinder Society's guide says character death is 'a necessary one to maintain a sense of risk and danger in the game'","Danger gives choices weight","Old-school play treats a lethal world as the point"],
  PFSDEATH,"Players who leave after a first death, which the organiser's guide itself reports.",
  J(W["pfsdeath"],W["finch"])),
 ("receive","Risk my character's death","As a player, accept that your character can die and play on.",
  ["The same guide says death is 'a very real possibility'","A character that cannot die makes success mean less","A new character is a fresh start in some campaigns"],
  NS,"Losing a character you loved and finding the table moves on without you.",
  J(W["pfsdeath"],W["pfscheat"])),
 ],[R_RPG,R_OSR],gr=True)
t("cat-dir","Selling a GM's Time and Buying It","How much do you want to be paid to run games (give your time for money) and how much to pay someone to run for you (receive a GM's time)?",
 "Platforms for paid GMs have grown; some tables see money as changing the hobby. "+GRS,"coin",[
 ("give","Be paid to run","Charge players for sessions as a professional or part-time GM.",
  ["GMing is skilled, time-consuming labour","A company claims its GMs 'have earned over $50 million' since 2020","It opens paid work to GMs who would not otherwise earn from the hobby"],
  SPPAY,"Players who say a paid game feels like a transaction.",
  J(W["spclaim"],W["spsafe"])),
 ("receive","Pay a GM to run for me","Buy a seat at a paid table, a one-shot or a campaign.",
  ["It gives players without a group a table","The platform guidance says players keep booking when 'boundaries are respected'","It rewards GMs whose games players want"],
  NS,"Disappointing paid sessions, or a GM whose safety practices you cannot judge in advance.",
  J(W["spsafe"],W["spclaim"])),
 ],[R_DM],gr=True)
t("cat-dir","Shared Authorship: Handing Over and Taking","How much do you want to hand story authority to players (give it) and how much to take it as a player (receive it)?",
 "Some games let players narrate outcomes and invent facts; others keep the world with the GM. "+GRS,"book",[
 ("give","Hand authority to the players","As GM, let players frame scenes, invent facts and narrate outcomes.",
  ["It spreads the GM's workload","It lets a game be surprised by its own players","Indie designs from the Forge tradition build it into the rules"],
  NS,"Players who say they want the GM to surprise them.",
  J(W["dwagenda"],K("white2020","mackay2001"))),
 ("receive","Take authority as a player","As a player, narrate outcomes, add facts and shape the world.",
  ["The story belongs to everyone at the table","It makes a player more than a character","It is how some games are meant to be played"],
  NS,"A GM who overrules you, or a table that wants the GM to hold all the secrets.",
  J(W["dwagenda"],K("white2020"))),
 ],[R_RPG,R_PBTA],gr=True)
