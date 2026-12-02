# Quest archetypes. Activity skin (guide §4.3): one per-pole rating set per topic (how strongly the holder practises or
# embraces each way of playing, running, publishing or hosting, -100..100), serialised as "a,b,c" strings with no openness
# part; intensity is derived by build. Design rule (owner ruling): exactly one 80+ (central) holder per topic, and no
# archetype is central on more than 3 topics.
from topics import T
A = {}
ORDER=["osr","nar","trad","fgm","cas","rlw","ap","fan","ind","lic","wot","al","pfs","gcs","saf","sen","hor","acc","thr","pro","art","ait","onl","solo","fls","sch","cri"]
ID={k:"que-"+v for k,v in dict(osr="old-school-referee",nar="narrative-game-designer",trad="campaign-dungeon-master",fgm="forever-gm",
    cas="casual-player",rlw="rules-master",ap="actual-play-performer",fan="actual-play-newcomer",ind="indie-zine-designer",
    lic="third-party-5e-publisher",wot="brand-licensing-manager",al="adventurers-league-organiser",pfs="pathfinder-society-venture-officer",
    gcs="convention-safety-lead",saf="safety-tools-advocate",sen="sensitivity-consultant",hor="horror-keeper",acc="accessibility-advocate",
    thr="drama-therapist",pro="professional-gm",art="freelance-rpg-illustrator",ait="ai-tools-gm",onl="online-only-player",
    solo="solo-journaling-player",fls="game-store-owner",sch="school-library-club-leader",cri="rpg-studies-scholar").items()}
M=[
 {"osr":(85,-40,20),"rlw":(-30,78,-20),"pfs":(10,75,-30),"nar":(20,-20,78),"ind":(10,-30,70),"trad":(60,40,10),"fgm":(70,20,20),"al":(20,65,-20),"solo":(0,0,60)}, #1 final say
 {"rlw":(-50,60,82),"pfs":(-20,70,40),"trad":(60,20,20),"fgm":(65,10,10),"osr":(-30,70,60),"cas":(40,20,30),"fan":(50,10,20),"ap":(0,20,70),"hor":(30,40,40)}, #2 fudging
 {"nar":(-30,40,85),"trad":(70,30,20),"osr":(-40,78,40),"al":(70,0,0),"fgm":(50,40,40),"ind":(-20,30,70),"lic":(60,30,10),"ap":(40,20,60)}, #3 sandbox
 {"ind":(-10,82),"nar":(40,70),"solo":(-20,75),"trad":(78,-40),"fgm":(70,-10),"al":(75,-50),"pfs":(70,-50)}, #4 GMless
 {"fgm":(85,-20),"cas":(-20,60),"nar":(10,70),"trad":(60,10),"pro":(70,-30),"ind":(-10,60),"onl":(30,40)}, #5 forever GM
 {"pfs":(85,-50),"al":(78,-30),"gcs":(60,-20),"saf":(65,10),"hor":(-10,60),"nar":(10,65),"osr":(20,50),"cas":(60,10)}, #6 PvP
 {"rlw":(85,-40),"pfs":(75,-10),"osr":(-50,78),"nar":(-20,70),"ind":(-40,75),"trad":(60,20),"cas":(-10,65),"fan":(10,60)}, #7 rules weight
 {"trad":(-20,10,82),"osr":(78,-30,-10),"nar":(-30,78,10),"ind":(10,70,-20),"fgm":(20,20,65),"al":(-10,-20,75),"lic":(0,10,78),"wot":(-20,-10,75)}, #8 play culture
 {"hor":(82,10,20),"osr":(75,0,-40),"nar":(10,30,75),"pfs":(30,75,-30),"trad":(20,70,20),"fan":(-20,50,60),"cas":(-10,60,40),"thr":(-30,40,60)}, #9 death
 {"osr":(-50,82),"rlw":(78,-20),"pfs":(75,-30),"al":(70,-20),"hor":(0,70),"trad":(60,20),"lic":(65,0)}, #10 balance
 {"onl":(82,-20),"rlw":(78,-30),"osr":(-30,75),"nar":(-40,70),"fls":(70,30),"cas":(10,65),"trad":(50,40),"pfs":(70,0)}, #11 grid
 {"trad":(82,-10),"osr":(70,-30),"ind":(75,-40),"pfs":(-40,78),"al":(-30,76),"rlw":(-10,70),"lic":(65,20),"fgm":(70,10)}, #12 homebrew
 {"wot":(80,-20),"trad":(60,-10),"fls":(40,0),"pfs":(-30,75),"nar":(-40,70),"cri":(-50,75),"lic":(56,20),"osr":(65,-20)}, #13 alignment
 {"trad":(85,20,10),"fgm":(75,20,20),"cas":(-10,70,50),"al":(-20,40,78),"pfs":(-10,50,75),"onl":(30,60,40),"ind":(-20,65,40),"ap":(70,20,30)}, #14 length
 {"al":(80,-40),"pfs":(78,-50),"lic":(70,0),"fls":(65,10),"osr":(10,75),"fgm":(40,65),"trad":(50,60),"ind":(0,70)}, #15 published
 {"fgm":(82,-20),"saf":(78,-30),"hor":(70,-20),"pro":(75,-10),"cas":(10,60),"pfs":(20,65),"al":(40,40),"osr":(20,56)}, #16 session zero
 {"osr":(-20,82),"fgm":(60,10),"trad":(75,-20),"pfs":(-10,78),"al":(-10,75),"onl":(20,65),"cas":(50,40),"nar":(70,0)}, #17 open tables
 {"solo":(90,-20),"ind":(70,10),"onl":(40,20),"fls":(-10,70),"cas":(-20,65),"trad":(10,60),"fgm":(40,30)}, #18 solo
 {"saf":(90,-40),"gcs":(78,-20),"pfs":(70,10),"al":(70,10),"pro":(70,0),"osr":(-20,65),"cas":(20,56),"hor":(60,20)}, #19 X-card
 {"saf":(82,-30),"hor":(78,-10),"pro":(70,0),"pfs":(65,20),"sen":(60,10),"fgm":(40,60),"osr":(-10,65),"trad":(30,56)}, #20 lines and veils
 {"al":(85,-40),"saf":(78,-30),"pfs":(70,-10),"gcs":(65,0),"hor":(-10,70),"osr":(-30,60),"fan":(40,20)}, #21 content warnings
 {"cas":(82,-20),"saf":(78,-30),"gcs":(65,0),"fgm":(10,60),"trad":(20,56),"osr":(20,40),"hor":(50,30)}, #22 leaving
 {"gcs":(90,-50),"pfs":(78,-30),"al":(75,-20),"saf":(70,-20),"fls":(65,20),"cas":(20,60),"osr":(0,56),"sen":(60,0)}, #23 codes
 {"hor":(85,-40),"saf":(65,10),"nar":(70,0),"osr":(60,-10),"pfs":(-20,75),"al":(0,70),"sch":(-30,70),"cri":(56,0)}, #24 dark themes
 {"pfs":(82,30,-60),"al":(78,40,-50),"sch":(75,20,-60),"gcs":(65,30,-30),"fgm":(20,70,10),"saf":(30,65,30),"nar":(-20,40,65),"hor":(-10,50,56)}, #25 sexual content
 {"fan":(82,-20),"cas":(75,-10),"ap":(70,0),"sch":(70,10),"rlw":(-10,75),"pfs":(30,60),"fls":(65,30)}, #26 teaching
 {"ap":(85,-30),"fan":(78,-20),"wot":(70,0),"fgm":(-10,70),"osr":(-30,65),"cri":(20,60),"trad":(30,40)}, #27 actual play
 {"ap":(82,-40),"onl":(70,20),"fan":(60,20),"fgm":(-20,65),"saf":(10,60),"cas":(-20,70),"wot":(56,0)}, #28 streaming
 {"lic":(85,40,-60),"ind":(78,20,-50),"nar":(75,10,-40),"wot":(65,40,30),"osr":(60,65,-30),"trad":(30,60,0),"art":(40,0,10),"cri":(65,0,-20),"fls":(30,30,56)}, #29 open licences
 {"ind":(-20,82),"lic":(30,78),"wot":(75,0),"trad":(60,20),"fan":(56,10),"nar":(-10,70),"art":(30,50)}, #30 community programmes
 {"lic":(85,-20),"ind":(78,0),"ap":(75,0),"fls":(-30,75),"wot":(-10,70),"art":(40,40),"osr":(50,30)}, #31 crowdfunding
 {"fls":(85,-40),"osr":(70,-10),"onl":(-30,78),"wot":(30,75),"ait":(-10,70),"rlw":(20,65),"trad":(60,40),"acc":(10,70)}, #32 books or digital
 {"wot":(82,-30),"al":(78,-20),"pfs":(75,-20),"lic":(65,20),"osr":(-50,78),"fls":(40,40),"trad":(50,30),"fgm":(20,56)}, #33 editions
 {"art":(90,-60),"wot":(78,-30),"ind":(75,-20),"pfs":(75,-40),"ait":(-40,75),"lic":(30,56),"cri":(60,0),"fls":(50,30)}, #34 AI art
 {"ait":(85,50,-60),"solo":(60,60,-20),"art":(-60,-70,78),"wot":(-10,-40,70),"pfs":(-20,-50,75),"ind":(-40,-50,75),"cas":(50,10,10),"fgm":(40,-20,40)}, #35 AI at table
 {"cri":(-40,60,82),"sen":(-30,70,78),"wot":(10,75,30),"trad":(60,30,0),"osr":(65,-10,-30),"lic":(40,60,10),"pfs":(10,70,40)}, #36 species
 {"sen":(85,-40),"cri":(78,-20),"wot":(70,0),"pfs":(65,0),"ind":(20,60),"osr":(-20,70),"lic":(40,40)}, #37 sensitivity reading
 {"acc":(90,-20),"gcs":(75,40),"sch":(70,30),"thr":(65,30),"onl":(60,30),"fgm":(30,65),"cas":(20,60),"fls":(40,60)}, #38 accessibility
 {"thr":(85,-20),"sch":(65,20),"acc":(60,20),"cas":(-10,70),"cri":(20,65),"osr":(-20,60)}, #39 therapy
 {"pro":(85,-30),"onl":(65,20),"acc":(60,30),"fgm":(20,70),"pfs":(-20,78),"cas":(10,60),"fls":(40,50)}, #40 paid GMs
 {"pfs":(82,-10),"al":(78,-10),"fls":(75,20),"gcs":(65,10),"trad":(10,75),"osr":(-10,70),"fgm":(20,70)}, #41 organised play
 {"onl":(82,-30),"acc":(75,20),"pro":(70,30),"fls":(-30,78),"fgm":(30,65),"sch":(10,70),"cas":(50,50)}, #42 online
 {"ind":(82,-20),"lic":(70,40),"osr":(75,-10),"sch":(70,0),"wot":(40,65),"art":(-10,70),"fls":(20,60)}, #43 cost
 {"sch":(85,-30),"thr":(70,0),"fan":(60,0),"cri":(50,40),"fls":(65,10),"osr":(10,56),"cas":(20,40)}, #44 schools
 # --- Running and Playing (directional pairs, added 2026-12-02 after the freeze; each value pair is (give, receive)) ---
 {"fgm":(88,10),"cas":(-20,78),"pro":(70,20),"trad":(70,40),"osr":(60,50),"nar":(55,60),"onl":(40,60),"fan":(-10,70),"solo":(-30,-20),"hor":(60,50),"ap":(50,60)}, #43 run / play
 {"rlw":(80,40),"osr":(75,50),"pfs":(60,60),"al":(55,70),"fgm":(70,40),"pro":(65,50),"nar":(30,65),"cas":(-20,70),"trad":(70,50),"ind":(40,50),"fan":(-20,60)}, #44 make / accept ruling
 {"saf":(82,88),"gcs":(78,75),"sen":(70,70),"osr":(-20,30),"fgm":(40,60),"pfs":(50,70),"al":(50,70),"hor":(60,70),"thr":(60,65),"acc":(65,70),"cas":(20,40),"pro":(45,70),"nar":(50,60)}, #45 call / honour
 {"hor":(85,50),"osr":(78,70),"pfs":(60,65),"trad":(60,50),"nar":(40,50),"cas":(-30,20),"thr":(-20,0),"fgm":(40,30),"rlw":(60,50),"fan":(-30,10)}, #46 danger / death
 {"pro":(90,30),"fls":(40,30),"onl":(20,70),"fan":(-20,56),"cas":(0,40),"fgm":(40,10),"ap":(30,30),"acc":(40,50),"trad":(-30,10),"osr":(-30,-10)}, #47 paid
 {"nar":(85,85),"solo":(60,75),"ind":(70,70),"ap":(60,60),"osr":(-30,-10),"trad":(20,50),"fgm":(0,20),"cas":(10,40),"rlw":(-20,20),"sen":(40,40)}, #48 shared authorship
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
a("osr","The Old-School Referee","A referee who runs old-school (OSR) dungeon and hex-crawl games with an open table.",
 "Rulings, not rules. The dungeon doesn't care what level you are.",
 "Runs on rulings, an indifferent world and an open table, because player skill and real danger are the point (§3.1, 3.10, 3.17).",
 "Lethal risk, theatre of the mind, homebrew, older editions and free rules, because they belong to the same play culture.",
 "Balanced encounters and heavy rules, because they replace player judgement with arithmetic; content warnings that spoil the dungeon.")
a("nar","The Narrative Game Designer","A designer of story games built on Powered by the Apocalypse and Forged in the Dark.",
 "The rules should make the story happen.",
 "Prepares situations and plays to find out what happens, because no one should know the ending (§3.3).",
 "Shared authority, GMless play, rotating GMs, rules-light play, open licences and dark themes handled with care, because the table owns the story.",
 "Dice that stand only to kill characters, and closed rules, because they stifle the design scene.")
a("trad","The Campaign Dungeon Master","A long-time D&D 5e DM who runs years-long homebrew campaigns for friends.",
 "We're on session 140 and nobody wants it to end.",
 "Runs traditional campaign play, long campaigns and a lot of homebrew, because that is how the group's story grew (§3.8, 3.12, 3.14).",
 "A GM at the table, published support, plotted arcs and a fixed group, because long campaigns need them.",
 "GMless play and constant edition changes, because they break the campaign's continuity.")
a("fgm","The Forever GM","The person in the group who always runs the game.",
 "Somebody has to run it, and I like being the one.",
 "Always GMs and opens every campaign with a session zero, because a good campaign starts with shared expectations (§3.5, 3.16).",
 "Fudging when a story would collapse, long campaigns, fade-to-black and organised play when friends are busy, because they keep the table together.",
 "Being pushed into a performance like actual play, because the table is for the players.")
a("cas","The Casual Player","Someone who plays once or twice a month for fun with friends.",
 "I'm here for snacks and stories.",
 "Values an open door, because nobody should feel trapped at a game night (§3.22).",
 "Rules-light play, learning as you go, rotating GMs, short arcs and in-person play, because they keep the game easy.",
 "Long rules lookups and rigid attendance rules, because they make a hobby feel like work.")
a("rlw","The Rules Master","A player who knows the rulebooks by heart and loves tactical, rules-heavy games.",
 "If it's in the book, it's fair.",
 "Rolls in the open and plays rules-heavy systems, because transparency and clear rules make play fair (§3.2, 3.7).",
 "Rules as written, balanced encounters, grids and new players who learn the rules first, because outcomes should be predictable.",
 "GM fudging and theatre of the mind, because hidden decisions undercut skill.")
a("ap","The Actual-Play Performer","A cast member of a streamed actual-play show.",
 "We play for each other first; the audience comes along.",
 "Streams games and sees actual play as inspiration, because shows brought a wave of new players (§3.27, 3.28).",
 "Rolling in the open, crowdfunding, long campaigns and learning as you go, because that is how the show works.",
 "The claim that actual play ruins home games, because viewers become players.")
a("fan","The Actual-Play Newcomer","A new player who discovered the hobby by watching actual play.",
 "I watched three hundred hours before I ever rolled a die.",
 "Learns as they go, because that is how they joined (§3.26).",
 "Actual play, streaming, rare character death and community programmes, because they make the hobby welcoming.",
 "Gatekeeping and rules exams before play, because they nearly kept them out.")
a("ind","The Indie Zine Designer","An independent designer who publishes short games on itch.io.",
 "A whole game in twenty pages, pay what you want.",
 "Designs GMless games, publishes independently and offers rules free or pay-what-you-want, because the hobby grows when anyone can play (§3.4, 3.30, 3.43).",
 "Open licences, crowdfunding, homebrew, solo play and shared authority, because independence depends on them.",
 "Closed rules, community programmes and AI-generated art, because they take control away from creators.")
a("lic","The Third-Party 5e Publisher","A small company that publishes 5e-compatible books, funded on Kickstarter.",
 "After January 2023, irrevocable is the only word that matters.",
 "Publishes under irrevocable open licences and crowdfunds, because the 2023 OGL episode showed company licences can be threatened (§3.29, 3.31).",
 "Community programmes, new editions and published adventures, because they are the market.",
 "Closed rules, because they would end the business.")
a("wot","The Brand Licensing Manager","A licensing manager at a major RPG publisher (company statements quoted as such).",
 "Open rules, protected worlds, human-made art.",
 "Supports new editions and keeps alignment in the SRD, because current rules are published that way (§3.13, 3.33).",
 "Creative Commons SRDs, community programmes, digital platforms, streaming under fan policy and sensitivity vetting, as stated in company statements.",
 "AI-generated art in its products and closed attitudes to fan content, as its published policies say.")
a("al","The Adventurers League Organiser","Runs D&D Adventurers League tables at a store and conventions. Institutional archetype: follows the D&D Adventurers League DM's Guide v2026.2.",
 "Explain the content warnings, then roll initiative.",
 "Runs published adventures and posts content warnings, because the AL guide tells DMs to explain them before play (§3.15, 3.21).",
 "Safety tools, codes of conduct, organised play, one-shots, cooperative parties and new editions, because the programme's guides ask for them.",
 "Homebrew rules and player-versus-player conflict, because they break shared play between strangers.")
a("pfs","The Pathfinder Society Venture-Officer","A regional volunteer leader in Pathfinder Society organised play. Institutional archetype: follows the Paizo Organized Play Code of Conduct and the Pathfinder Society Guide.",
 "Explore, report, cooperate.",
 "Bans non-consensual conflict between characters, keeps sexual content out and runs organised play, because Paizo's guide and code say so (§3.6, 3.25, 3.41).",
 "Rules as written, the X-Card, lines and veils, dropping alignment and no AI art, because Paizo's policies require or encourage them.",
 "Homebrew and fudging, because the guide treats falsified rolls as cheating and does not advocate fudging.")
a("gcs","The Convention Safety Lead","Leads conduct and safety at a large gaming convention. Institutional archetype: follows Gen Con's published policies.",
 "Play nice, or leave.",
 "Runs a written code with bans, because harassment at public events needs a clear response (§3.23).",
 "The X-Card, content warnings, accessibility services and cooperative tables, because the convention serves strangers.",
 "Informal norms in place of rules, because they fail people who have no friends to turn to.")
a("saf","The Safety-Tools Advocate","A GM and community organiser who teaches safety tools.",
 "The people playing here are more important than the game we're playing.",
 "Uses the X-Card and lines and veils, because players cannot always speak up in the moment (§3.19, 3.20).",
 "Session zero, content warnings, an open door, written codes and dark themes handled with care, because tools make intense play possible.",
 "Playing without any tools, because silence is not consent.")
a("sen","The Sensitivity Consultant","A cultural consultant and sensitivity reader for RPG publishers.",
 "Vet it before it ships.",
 "Reads manuscripts for harmful depictions, because publishers have apologised for material that was not 'fully vetted' (§3.37).",
 "Rethinking race, free choice of traits, lines and veils and written codes, because harm can be prevented.",
 "Leaving vetting to post-release criticism, because the harm is already done.")
a("hor","The Horror Keeper","A GM who runs horror campaigns such as Call of Cthulhu.",
 "Fear needs trust.",
 "Embraces lethal danger and dark themes with lines and veils, because horror works when limits are clear (§3.9, 3.24).",
 "Session zero, the X-Card, an indifferent world and player conflict when it serves the story, because tension needs structure.",
 "Content warnings that spoil the mystery, because fear depends on the unknown.")
a("acc","The Accessibility Advocate","A disabled player who campaigns for accessible games and events.",
 "Design for us from the start.",
 "Wants accessible design from the start, because retrofits come late or never (§3.38).",
 "Online play, paid GMs, digital tools and therapeutic play, because they open tables to disabled players.",
 "Adapting only on request, because many players never ask and never come.")
a("thr","The Drama Therapist","A therapist who runs D&D groups for social confidence.",
 "The dice give people permission to try.",
 "Uses roleplaying games in therapy, because reviews call the evidence promising (§3.39).",
 "Accessibility, schools and libraries, and rare or chosen character death, because the group's wellbeing comes first.",
 "Claims of strong clinical proof, because the evidence is still preliminary.")
a("pro","The Professional GM","Runs paid games online and at events.",
 "GMing is skilled labour.",
 "Charges for sessions, because preparation and running are work (§3.40).",
 "Session zero, the X-Card, lines and veils and online play, because paying players keep booking when they feel safe.",
 "The view that GMs should always work for free, because it burns people out.")
a("art","The Freelance RPG Illustrator","A freelance artist who illustrates RPG books.",
 "Commission humans.",
 "Opposes generative AI in published games, because models are trained on artists' work and commissions pay rent (§3.34).",
 "Premium books and community programmes that pay artists, because art costs money.",
 "AI at the table and AI art with labels, because labels still take the work.")
a("ait","The AI-Tools GM","A GM who uses AI for names, maps and session prep.",
 "It's a brainstorming partner, not a replacement.",
 "Uses AI for preparation, because it saves hours each week (§3.35).",
 "Digital platforms, AI art with labels and solo play, because tools should help.",
 "Blanket bans on AI tools for home use, because home tables are not publishers.")
a("onl","The Online-Only Player","Plays every game online through a virtual tabletop and voice chat.",
 "My group lives in four time zones.",
 "Plays online on grids, because virtual tabletops handle the maps (§3.11, 3.42).",
 "Digital platforms, open tables, streaming and paid GMs, because they make online play work.",
 "Physical-book-only play, because it locks out remote players.")
a("solo","The Solo Journaling Player","Plays solo journaling and oracle-driven RPGs.",
 "Just me, a notebook and a deck of cards.",
 "Plays solo, because it fits a life without a regular group (§3.18).",
 "GMless play, shared authority and AI as a possible solo partner, because they make solo play richer.",
 "The view that roleplaying only counts with a group.")
a("fls","The Game Store Owner","Owns a local game store that hosts organised play.",
 "Books on the shelf, tables in the back.",
 "Sells physical books, because stores depend on them (§3.32).",
 "In-person play, organised play, published adventures and accessibility, because they bring people into the store.",
 "Digital-only play and crowdfunding that skips stores, because they cut out local shops.")
a("sch","The School and Library Club Leader","A teacher and librarian who runs RPG clubs for teenagers.",
 "Every kid gets a character sheet.",
 "Brings roleplaying games into schools and libraries, because they build literacy and collaboration (§3.44).",
 "Keeping sexual content out, light themes, accessibility and learning as you go, because the club serves children.",
 "Dark themes without safeguards, because the club has a duty of care.")
a("cri","The RPG Studies Scholar","A games-studies researcher who writes on race and play.",
 "Who gets to be monstrous in our fantasies?",
 "Calls for rethinking race in fantasy games, because the game's peoples echo colonial patterns (§3.36).",
 "Sensitivity reading, dropping alignment and open licences, because representation and access matter.",
 "Fixed racial traits, because they repeat biological determinism.")
assert list(A)==[ID[k] for k in ORDER]
