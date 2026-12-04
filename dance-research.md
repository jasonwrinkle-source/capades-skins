# Dance — Research

Skin: Dancecapades (`dancecapades.json`) · Domain: Partner Dance — Leading, Following, and the Social Floor · Meter: groove
Coverage: 86 topics, 111 positions (40 poles across 15 multi-pole topics, plus 71 single or directional practices rated as one position each), 10 archetypes (all counts taken from the skin JSON).

## 1. Domain framing

Dance is an **action** skin: its topics are not positions people hold but practices people do together — dances, holds, invitations, settings. A position here is a rated affinity for a practice: how much a dancer is into doing it (positive) or averse to it (negative — aversion, not absence; holding no stance is not a position, and a 0 rating is). Where a practice is directional, the skin rates the directions separately and never averages them: most dances carry lead and follow ratings (the skin's `give_label` / `receive_label` pair), Asking someone to dance carries ask / be asked, Dips carries dip / be dipped, and Lifts & aerials carries lift / be lifted. For the skin's multi-pole topics the rating contract is the general one: advocacy per pole plus openness per topic are the inputs; receptivity is derived as round-half-even(openness × advocacy) computed with exact fractions, and intensity is the signed largest-|value| pole, likewise derived — neither is rated directly. The meter word is **groove**: what the skin measures is how a dancer's body answers music and a partner, practice by practice. The Scribe is an indaba: it uses this research to show each practice with its backing, name where dancers meet and where they part, and ask what would let the group reach consensus — on this floor, consensus takes the concrete form of who dances with whom, in which role, to what. The skin's stance is floor-level pluralism: ballroom, swing, salsa, tango, country and folk scenes are placed on one map in one vocabulary, with no scene's etiquette treated as the default and each practice stated in the terms of the dancers who love it.

## 2. Topic rationale

### Partnering & connection

**Close embrace** — A directional practice (lead / follow): dancing chest-to-chest in a sustained closed hold. It is on the map because the embrace is tango's and blues' core technology — connection through the torso rather than the hands — and a dancer's appetite for it, on either side of the hold, predicts half their scene choices.

**Open hold** — A directional practice (lead / follow): dancing in an open, hand-connected frame with space between the bodies. It is the complementary technology to close embrace — room for turns, shines and visual play — and dancers who thrive in one hold often merely tolerate the other.

**Embrace Distance** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “How close and continuous should torso contact be during a dance?” Close Chest-to-Chest turns two bodies into one breathing pendulum with micro-leads; Elastic Conversational breathes between close and open with the phrasing; Open Visual Frame maximizes turn room, visual play and rhythmic footwork.

**Tone & Resistance** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “Should connection feel near-weightless, or carry clear, springy athletic tone?” A switchbox: two crossed independent axes, not opposites. Feather-Light Sensitivity makes the subtlest weight shift readable without fatigue; Grounded Elastic Tension stores energy in compression and stretch for crisp spins and stops. A dancer may affirm either, both, or neither — both negative is the status quo, not an error.

**Grounding & Posture** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “Does movement feel best rooted down into the floor or lifted lightly through the spine?” Also a switchbox of crossed independent axes. Earthy Downward Pulse sinks into knees and floor for Afro-Latin and blues grooves; Buoyant Lifted Suspension lifts through the spine for glide, pivots and waltz momentum.

**Partnering role** — The skin's directional core, as a triad of complementary affinities: where a dancer lives. Lead steers — figures, timing, floorcraft; Follow answers — reading the lead, completing it, adding a voice inside it; Switch trades roles between or within songs.

**Role Dialogue** — How initiative is shared inside the partnership, again a complementary triad. Crisp Clear Direction gives unambiguous invitations so the follow can relax and shine; Co-Created Conversation has the lead propose openings while the follow shapes timing, styling and phrasing; Frequent Role Switching dissolves fixed roles into mutual play.

**Eye Contact & Gaze** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “How much visual engagement feels natural versus overwhelming during a song?” Sustained Warm Gaze anchors presence and trust; Intermittent Check-Ins balances connection with spatial safety; Inward Kinesthetic Focus softens or closes the eyes to deepen sensitivity to weight and music.

**Solo shine** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “Breaking away from the hold to improvise on your own feet.” A single affinity: the breakaway moment — salsa's shines, swing's solo jazz — where the partnership briefly becomes two soloists showing each other what they have.

**Dancing with strangers** — A single affinity: saying yes to unknown partners. It is the social floor's engine — scenes live or die on whether strangers get danced with — and dancers divide sharply between those who find novelty delicious and those who find it costly.

**One regular partner** — A single affinity: dancing mainly with one known partner. Depth against breadth — a shared vocabulary built over years, against the floor's variety — and the regular-partner dancer is a distinct social species every scene recognizes.

**Dancing in a circle** — A single affinity: circle forms — jam circles, cyphers, folk rings — where the group holds the space and individuals enter it. It captures the communal, spectated mode that partner-only maps miss.

**Dancing alone** — A single affinity: dancing solo, unpartnered. Included because many partner dancers also dance alone (and some only tolerate partnering), and because solo movement — footwork, body movement, groove — is a skill the partnered forms borrow constantly.

### Ballroom

**Waltz** — A directional practice (lead / follow): the turning 3/4 dance that anchors the smooth/standard division. Rise, fall and rotation around the floor in closed hold — the ballroom archetype against which the division is measured.

**Viennese Waltz** — A directional practice (lead / follow): the fast original waltz, continuous rotation at roughly twice ballroom waltz tempo. It separates dancers who find speed exhilarating from those who find it a survival exercise.

**Tango** — A directional practice (lead / follow): ballroom tango — sharp, staccato, dramatic — explicitly the ballroom dance, not the Argentine one (which has its own category). The name collision is a real floor confusion the map keeps separate.

**Foxtrot** — A directional practice (lead / follow): the smooth, flowing standard dance of long gliding steps. It rewards continuity and punishes choppiness, and divides dancers by patience.

**Quickstep** — A directional practice (lead / follow): the fast, light, hopping standard dance. Athletic and joyful at tempo; a cardio referendum in evening dress.

**Slow dancing** — A directional practice (lead / follow): the unstructured sway of school dances and weddings — no syllabus, just a partner and a slow song. Included because for most humans this is the only partner dancing they ever do, and the map honours the baseline.

**Cha Cha** — A directional practice (lead / follow): the sharp, flirty Latin/rhythm dance built on the triple step. Rhythmically precise, hip-driven, and the division's crowd-pleaser.

**Rumba** — A directional practice (lead / follow): the slow, romantic Latin dance — one step per beat, all expression. It exposes dancers: there is nowhere to hide at rumba tempo.

**Samba** — A directional practice (lead / follow): the bouncy, travelling Latin dance of Brazilian carnival rhythm domesticated for the ballroom. Its bounce action is the most technique-specific in the division.

**Jive** — A directional practice (lead / follow): the fast, kicks-and-flicks Latin dance descended from swing. Energy as a technique; the last dance of the programme for a reason.

**Bolero** — A directional practice (lead / follow): the slowest, most balletic rhythm dance, rising and falling like a waltz at rumba tempo. A connoisseur's dance, rare on social floors, kept for completeness of the division.

**Mambo** — A directional practice (lead / follow): the rhythm division's driving, on-2 dance, kin to salsa. It links the ballroom category to the club category, where its relatives live.

### Swing & blues

**East Coast Swing** — A directional practice (lead / follow): the six-count gateway swing — simple basic, forgiving tempo range, taught at every wedding-adjacent studio. The entry drug of the Lindy family.

**Lindy Hop** — A directional practice (lead / follow): the original swing dance of Harlem's Savoy Ballroom — eight-count, swingouts, improvisation inside partnership. The family's centre of gravity and its historical root.

**Charleston** — A directional practice (lead / follow): the 1920s dance of kicking legs and swivelling feet, danced solo, partnered, or in lines. Lindy's elder and its perpetual guest.

**Balboa** — A directional practice (lead / follow): the close-embrace, small-footwork swing dance built for crowded floors and fast tempos. Where Lindy expands, Balboa condenses — dancers often specialize by temperament along exactly this line.

**Collegiate Shag** — A directional practice (lead / follow): the fast, bouncy six-count dance of 1930s college kids. A niche within the family, kept because its devotees are distinct and devoted.

**West Coast Swing** — A directional practice (lead / follow): the slotted, elastic, blues-and-pop swing dance — improvisational, musical, danced to contemporary music. A separate culture from the Lindy family despite the shared surname, hence its own subcategory.

**Blues Dancing** — A directional practice (lead / follow): slow, grounded, close dancing to blues music — pulse, lag and weight. It is the Lindy family's late-night sibling and fusion's parent.

### Salsa & club

**Reggaeton** — A directional practice (lead / follow), held as this category's parent topic: solo-and-partner club dancing to dembow rhythm. It anchors the club end of the category, where "partner dance" loosens into shared groove.

**Salsa** — A directional practice (lead / follow): the club Latin flagship — fast turns, spins, and shines over clave-based music. The largest social-dance scene in this category and the reference against which its neighbours are placed.

**Bachata** — A directional practice (lead / follow): the Dominican close dance, four steps and a hip, slower and more intimate than salsa, now with traditional, modern and sensual branches. Its intimacy gradient is a real floor negotiation, which is why it is rated separately from salsa.

**Merengue** — A directional practice (lead / follow): the two-step Dominican dance — the easiest partnered basic in the building, and therefore the great democratizer of Latin nights.

**Cumbia** — A directional practice (lead / follow): the Colombian-born, pan-Latin dance of sweeping turns and a swaying basic, in many regional dialects. It fills floors from Mexico City to Los Angeles and belongs on any honest map of Latin social dancing.

**Brazilian Zouk** — A directional practice (lead / follow): the flowing, head-and-torso-movement dance descended from lambada. Its elastic, wave-like connection makes it a temperament test quite unlike salsa's turns.

**Kizomba** — A directional practice (lead / follow): the Angolan close-embrace walking dance — slow, grounded, chest-close. It imports tango-like intimacy into the club category, and dancers' appetite for it is diagnostic.

### Argentine tango

**Argentine Tango** — A directional practice (lead / follow): the walking embrace itself — improvised, chest-close, built from the walk, the pause and the pivot. The category's centre; everything else here is its culture.

**Milonga** — A directional practice (lead / follow): tango's fast, cheerful sibling dance — same embrace, quicker feet, playful rhythm. (The word also names the event; the topic is the dance.) Dancers who love tango but bounce at milonga are a recognizable type.

**Tango Vals** — A directional practice (lead / follow): tango danced in 3/4 — flowing, turning, romantic. The third music of the tango night, and the one that reveals whether a tango dancer is really a waltzer in disguise.

**Dancing a full tanda** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “A tanda is a set of three or four songs danced with the same partner — tango's built-in unit of commitment. Do you stay for the whole set?” A single affinity: honouring the tanda as the unit of commitment — three or four songs, one partner, no mid-set exits.

**The cabeceo** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “The cabeceo is the nod across the room that asks for a dance and answers it — a consent ritual with centuries on it, no words and no walk of shame.” A single affinity: the nod-and-gaze invitation ritual — consent with no words and no public refusal.

**Practicas** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “The practica: tango's practice room, where steps get drilled and partners rotate without ceremony.” A single affinity: tango's practice room, where the milonga's codes relax and steps get drilled.

### Country & folk

**Two-Step** — A directional practice (lead / follow): the Texas two-step — progressive, around the floor, quick-quick-slow-slow to live country bands. The honky-tonk's engine and this category's flagship.

**Country Waltz** — A directional practice (lead / follow): waltz as the country floor dances it — simpler, earthier, to fiddles rather than strings. Same 3/4, different culture from the ballroom's waltz, and rated separately for that reason.

**Line Dancing** — A single affinity: choreographed lines, no partner, everyone facing the same way doing the same steps. The category's solo-communal form and many dancers' first ever dance.

**Square Dancing** — A single affinity: caller-led sets of eight, figures called in real time. Dancing as a team sport under verbal instruction — a cognitive and social mode unlike anything else on the map.

**Contra Dancing** — A single affinity: long lines, a caller, a live band, and a swing with every neighbour in the set. The folk scene's most deliberately welcoming institution.

**Polka** — A directional practice (lead / follow): the fast, hopping 2/4 dance that conquered two continents' dance halls in the nineteenth century and never left the folk floor. Joy at tempo, with a partner to hold on to.

**Zydeco & Cajun** — A directional practice (lead / follow): Louisiana's accordion-driven dances — two-steps and waltzes at a fais do-do. Regional, live-music-bound, and a distinct groove from Nashville country.

### The social floor

**Asking someone to dance** — A directional practice (ask / be asked): the invitation itself, rated from both sides. The floor's first negotiation — courage on one side, being chosen on the other — and the two directions are genuinely different experiences, so they are rated separately and never averaged.

**Declining a dance** — A single affinity: saying no, and one's comfort doing it. A floor where no is impossible is not a consensual floor; this topic prices the right of refusal.

**Rotating partners** — A single affinity: changing partners through a night, a class, or a song. Rotation is how scenes socialize and how classes teach; monogamous-floor dancers and rotation-lovers divide predictably.

**Sitting out & watching** — A single affinity: the chair at the edge — resting, watching, learning, choosing. Watching is a real mode of participation (the Wallflower archetype is built on it), not merely the absence of dancing.

**Dancing with beginners** — A single affinity: taking the floor with the newest dancers. Every scene's health is measurable here — whether experienced dancers treat beginners as a duty, a pleasure, or a cost.

**Dancing with experts** — A single affinity: dancing up — with partners far above one's level. Thrilling for some, terrifying for others, and the floor's main informal teaching channel.

**Teaching on the floor** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “Correcting your partner mid-dance: mentorship to some, the social floor's cardinal sin to others.” A single affinity: mid-dance correction, the social floor's most contested etiquette question.

**Feedback on the Floor** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “Should partners ever offer technique tips during a social dance, or save coaching strictly for class?” A switchbox of two crossed independent axes, not opposites. Zero Unsolicited Teaching holds that unasked corrections kill joy; Welcoming Real-Time Tweaks holds that quick friendly calibration keeps both bodies safe and happy. Either, both, or neither may be affirmed; both negative is the status quo.

**Practice and drilling** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “How do you get better — drilling moves, dancing with people, or improvising?” A line of three routes to improvement. Drilling improves by repetition, alone or in class; Social improves by dancing with people; Improvisation improves by playing rather than repeating figures.

**Floorcraft** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “Navigating a crowded floor without collisions — the lead's oldest duty.” A single affinity: the duty and pleasure of navigating — traditionally the lead's charge, in truth both partners' craft.

**Dips** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “A dip is trust made visible: offered, asked, or never without a yes.” A directional practice (dip / be dipped): trust made visible, and the two directions — supporting and surrendering weight — are different experiences rated separately.

**Lifts & aerials** — A directional practice (lift / be lifted): leaving the floor entirely, from Lindy's aerials to showcase lifts. The highest-trust, highest-risk practice on the map, mostly at home in jam circles, performances and competitions rather than the social floor.

**Tradition vs. Fusion** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “Should dancers honor each style's distinct cultural technique and music, or freely blend movements across genres?” A switchbox of crossed independent axes. Rooted Cultural Lineage respects the Black, Latin and folk histories behind each dance; Borderless Hybrid Fusion lets living dances evolve by blending. Either, both, or neither may be affirmed.

**Floorcraft form** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “When you dance, is the floor a circulating ronda, a jam circle, or formal lanes?” A line of three floor geometries. Ronda (circulating) travels with the line of dance; Jam circle takes turns in the middle; Lanes (formal) keeps set patterns and lanes.

### Music & movement

**Musicality** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “Dancing the phrasing, not just the beat — breaks, swells, and silence included.” A single affinity: dancing the phrasing — the quality dancers name first when describing a great partner, and the hardest to teach.

**Preferred tempo** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “The tempo where your dancing lives.” A line of three homes. Slow & spacious gives room to breathe, extend and mean it; Mid-tempo is the comfortable cruising speed; Fast & driving is speed, sweat and no time to think.

**Rhythmic Anchor** — Which layer of a song drives a dancer's movement, as a complement triad-plus-one. Strict On-Beat Pocket locks onto the pulse for hypnotic groove; Syncopated Off-Beat Play plays between the beats for wit; Lyrical Melody & Vocals breathes with the singer or strings; Dramatic Hits & Breaks catches stops and accents as shared exclamation points.

**Improvising** — A single affinity: making the dance up in real time rather than executing memorized patterns. The improvisational core that swing, tango and blues prize and syllabus ballroom rations.

**Styling & Embellishment** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “How much personal footwork, arm styling, and body isolation belong inside partnered movement?” A switchbox of crossed independent axes. Clean Minimalist Lines keeps focus on the shared centre; Expressive Solo Flair injects personality and individual voice inside the duet. Either, both, or neither may be affirmed.

**Playfulness & Humor** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “Should a dance lean toward absorbed intimacy or playful teasing and rhythmic jokes?” A switchbox of crossed independent axes. Earnest Romantic Focus turns three minutes into a private world; Cheeky Mischief & Sabotage keeps dancing joyful and ego-free with musical jokes and harmless hijacks. Either, both, or neither may be affirmed.

**Dancing to live music** — A single affinity: dancing to a band rather than a DJ. Live music changes the contract — the band watches the floor back — and scenes divide between live-music devotees and DJ-floor regulars.

**Choreographed routines** — A single affinity: learning and performing set choreography. The routine is the stage mode of partner dance — precision and rehearsal against the social floor's improvisation.

**Performing** — A single affinity: dancing for an audience. Performance re-aims everything — connection outward, to the room — and dancers who love the social floor do not always love the stage.

**Competing** — A single affinity: dancing to be judged. Competition is a whole parallel economy (the Competition Dancer archetype lives there) with its own virtues — clarity, drilling, legibility — that the social floor both admires and resents.

### Settings & scenes

**The weekly social** — A single affinity: the regular local dance night — the scene's heartbeat and most dancers' actual dancing life, against which fancier settings are measured.

**Balls & formals** — A single affinity: black-tie balls and formal dances — dressing up, big floors, occasion energy. The ballroom world's ceremonial mode.

**Clubs** — A single affinity: late-night club dancing — salsa clubs, zouk nights — louder, later, closer than the social-hall world.

**Weddings** — A single affinity: dancing at weddings — the general public's partner-dance habitat, and the Wedding Guest archetype's whole world.

**Dance weekends & exchanges** — A single affinity: festivals, exchanges and camps — travel, immersion, hundreds of new partners in three days. The scene's pilgrimage mode.

**Group classes** — A single affinity: learning in a rotating group class — the standard on-ramp and a social institution in itself.

**Private lessons** — A single affinity: one-on-one tuition — expensive, fast, and exposing; dancers divide on whether it is the royal road or an indulgence.

**Dancing outdoors** — A single affinity: dancing outside — bandstands, plazas, summer tango in the park. Weather, concrete and passers-by included.

**Dancing at home** — A single affinity: dancing in the kitchen and the living room — the private, unobserved mode where much real practice and much real joy quietly happen.

**Costume and dress** — Recovered question (skin's `question` field is empty; taken verbatim from the topic's hovertip issue): “Does what you wear matter — is the costume part of the dance, irrelevant, or a badge of the scene?” A line of three answers. Part of the dance makes the outfit part of the dance — shoes, gown, line; Irrelevant holds that dance is the body and clothes do not matter; Identity makes dress a badge of scene belonging.

## 3. Reasons and statistics backing each position

### 3.1 Partnering & connection

#### Close embrace

- **Close embrace (lead / follow)** — Reasons: chest-to-chest connection transmits the lead through the torso before the feet move, so the follow feels intention rather than instruction; dancers who love it say the embrace is the dance — everything else is walking while held; on the follow side, it offers the deepest listening state in partner dance; on the lead side, the subtlest steering. Statistic: No survey measures embrace preference; the nearest hard measure is physiological: in a 2021 ultrasound study of 10 trained tango dancers, transversus abdominis thickness increased progressively from basic in open embrace to basic in close embrace to volcada — close embrace measurably demands more core engagement than open (Aristotle University of Thessaloniki, 2021). What would move a holder: a partner whose open-frame dancing gives the same intimacy and precision, or an embrace that stays a cage rather than becoming a conversation.

#### Open hold

- **Open hold (lead / follow)** — Reasons: space between the bodies is room to move — turns, shines, arm play and eye contact all live in the open hold; dancers who love it say they can see their partner, and being seen is half the pleasure; leads prize the geometry for patterns; follows prize the visibility for styling and self-expression. Statistic: No survey measures embrace preference; the nearest hard measure is physiological: in a 2021 ultrasound study of 10 trained tango dancers, transversus abdominis thickness increased progressively from basic in open embrace to basic in close embrace to volcada — close embrace measurably demands more core engagement than open (Aristotle University of Thessaloniki, 2021). What would move a holder: discovering that close connection can carry the same freedom, or an open hold that keeps collapsing into disconnection.

#### Embrace Distance

- **Close Chest-to-Chest** — Reasons: heart-to-heart contact makes two bodies one breathing pendulum, and micro-leads through the chest arrive earlier and clearer than any hand signal; holders say this is where tango and blues stop being steps and become trust; the shared axis means a stumble or a hesitation is felt by both bodies at once, so trust is built physically, song by song. Statistic: No survey measures embrace preference; the nearest hard measure is physiological: in a 2021 ultrasound study of 10 trained tango dancers, transversus abdominis thickness increased progressively from basic in open embrace to basic in close embrace to volcada — close embrace measurably demands more core engagement than open (Aristotle University of Thessaloniki, 2021). What would move a holder: a partner for whom the closeness is endurance rather than pleasure — the embrace only works as an invitation.

- **Elastic Conversational** — Reasons: breathing between close and open lets the connection follow the music — closing for the lyrical phrases, opening for the rhythmic ones; holders call it conversation rather than posture, a distance that is itself expressive; the opening and closing itself becomes a styling choice, letting experienced partners mark a chorus change without a single new figure. Statistic: No survey measures embrace preference; the nearest hard measure is physiological: in a 2021 ultrasound study of 10 trained tango dancers, transversus abdominis thickness increased progressively from basic in open embrace to basic in close embrace to volcada — close embrace measurably demands more core engagement than open (Aristotle University of Thessaloniki, 2021). What would move a holder: finding that the transitions cost more connection than they buy expression.

- **Open Visual Frame** — Reasons: a spacious frame maximizes turn room, footwork visibility and playful eye contact, and keeps the dance athletic and legible; holders say they dance with their partner, not against their sternum; distance also makes consent and comfort continuously visible, since either partner can see the other's face, feet and hands. Statistic: No survey measures embrace preference; the nearest hard measure is physiological: in a 2021 ultrasound study of 10 trained tango dancers, transversus abdominis thickness increased progressively from basic in open embrace to basic in close embrace to volcada — close embrace measurably demands more core engagement than open (Aristotle University of Thessaloniki, 2021). What would move a holder: an open frame that keeps losing the thread at slow tempos, where closeness would have carried it.

#### Tone & Resistance

- **Feather-Light Sensitivity** — Reasons: minimal pressure makes the subtlest weight shift readable, so the dance can be led and followed at a whisper; holders add that lightness is kindness to shoulders — an evening of feather connection leaves no fatigue; a whisper frame rewards follows who listen with the whole torso and leads who suggest rather than steer. Statistic: No reliable statistic found. What would move a holder: fast, crowded floors where a whisper cannot be heard and dances keep dissolving.

- **Grounded Elastic Tension** — Reasons: compression and stretch store kinetic energy the partnership can spend on crisp spins, whips and dynamic stops; holders say a springy frame feels alive — the connection pushes back, and the push-back is information; the spring also protects timing at speed, because compression gives both partners a shared count before a turn releases. Statistic: No reliable statistic found. What would move a holder: tension that keeps arriving as force — a partner who mistakes elastic for strong.

#### Grounding & Posture

- **Earthy Downward Pulse** — Reasons: sinking into the knees and floor locks the hips into the groove — Afro-Latin and blues movement is generated from the ground up; holders say the pulse is where the music enters the body; a grounded base makes syncopation physical, letting the hips answer drums and bass lines the feet have not yet marked. Statistic: No reliable statistic found. What would move a holder: dances (waltz, foxtrot) where the downward pulse visibly fights the music's lift.

- **Buoyant Lifted Suspension** — Reasons: a lifted spine makes glide, pivots and waltz momentum feel effortless, and the partnership floats rather than trudges; holders say lift is what makes three minutes of turning feel like flying; lift lengthens the line a partner presents, which is why judges, teachers and romantics all read it as elegance. Statistic: No reliable statistic found. What would move a holder: a lifted posture that keeps reading as stiffness to grounded partners.

#### Partnering role

- **Lead** — Reasons: the lead holds the map — figures, timing, floorcraft, the safety of both bodies — and holders say steering well is a craft of generosity: the dance is designed, in real time, for the follow's pleasure; the responsibility itself is the satisfaction; a good lead also absorbs the floor's chaos, choosing smaller figures on a crowded night so the follow never pays for the lead's ambition. Statistic: No peer-reviewed survey measures role preference; the nearest measure is a self-selected Kizomba/Urban Kiz community survey (Google Forms, 554 responses, 2026): 52.5% said role-switching does not help the scene, 36.5% said it does, and 10.8% were unsure — while 80% of self-identified switch dancers were optimistic, against 55% of followers and 62% of leaders who doubted it. Treat as a community barometer, not a representative sample. What would move a holder: following enough to discover the other craft's depth — many leads are converted by one great lead dancing with them.

- **Follow** — Reasons: following is active artistry — reading intention, completing it, and adding a voice inside it, all a half-beat behind the music and ahead of the next figure; holders reject the passenger caricature: the follow decides how every led movement actually happens; a good follow protects the partnership too, back-leading nothing, signalling discomfort early, and keeping her own balance so the lead never has to catch her. Statistic: No peer-reviewed survey measures role preference; the nearest measure is a self-selected Kizomba/Urban Kiz community survey (Google Forms, 554 responses, 2026): 52.5% said role-switching does not help the scene, 36.5% said it does, and 10.8% were unsure — while 80% of self-identified switch dancers were optimistic, against 55% of followers and 62% of leaders who doubted it. Treat as a community barometer, not a representative sample. What would move a holder: leading enough to feel the floor from the steering side — or a lead who treats following as obedience.

- **Switch** — Reasons: trading roles doubles the dancer — every switch dancer knows both crafts' difficulties from inside, which makes them kinder partners and better dancers in each role; holders add the play of it: mid-song trades are a joke both partners are in on; switching also breaks the gender script many scenes still default to, letting dancers choose a role by mood and music rather than by expectation. Statistic: No peer-reviewed survey measures role preference; the nearest measure is a self-selected Kizomba/Urban Kiz community survey (Google Forms, 554 responses, 2026): 52.5% said role-switching does not help the scene, 36.5% said it does, and 10.8% were unsure — while 80% of self-identified switch dancers were optimistic, against 55% of followers and 62% of leaders who doubted it. Treat as a community barometer, not a representative sample. What would move a holder: a scene or a dance where switching keeps breaking the connection's grammar faster than it enriches it.

#### Role Dialogue

- **Crisp Clear Direction** — Reasons: unambiguous invitations let the follow relax completely — no guessing, no anxiety — and shine inside a clear structure; holders say clarity is respect: the lead's job is to be legible, the follow's to be free; clear direction is also the beginner's lifeline, because a decisive invitation is the difference between a first dance that delights and one that panics. Statistic: No survey measures role-dialogue preference; the nearest measure is timing: in the HyperDance study (Roque et al., University of Colorado Boulder, 2026), five pairs of experienced tango dancers improvising without music showed their brain rhythms rising and falling together when a lead and its answering response fell within roughly 200 milliseconds of each other — the lead-follow conversation happens below conscious decision speed, in about a fifth of a second. What would move a holder: follows reporting that the clarity arrives as control, leaving them nothing to say.

- **Co-Created Conversation** — Reasons: the lead proposes openings and the follow shapes timing, styling and phrasing in real time, so the dance is authored by both bodies; holders call this the difference between dictation and duet, and it is where experienced dancers say the magic lives; co-creation rewards listening over vocabulary, so a small repertoire danced responsively beats a large one danced at a partner. Statistic: No survey measures role-dialogue preference; the nearest measure is timing: in the HyperDance study (Roque et al., University of Colorado Boulder, 2026), five pairs of experienced tango dancers improvising without music showed their brain rhythms rising and falling together when a lead and its answering response fell within roughly 200 milliseconds of each other — the lead-follow conversation happens below conscious decision speed, in about a fifth of a second. What would move a holder: co-creation collapsing into negotiation chaos with partners who need structure to relax.

- **Frequent Role Switching** — Reasons: trading lead and follow mid-song dissolves fixed roles into pure mutual play, and the surprise re-energizes both dancers; holders say it is also an ethics: nobody owns the steering by default; the trade has to be negotiated in a glance, which makes switch dances a masterclass in consent and reading a partner. Statistic: No survey measures role-dialogue preference; the nearest measure is timing: in the HyperDance study (Roque et al., University of Colorado Boulder, 2026), five pairs of experienced tango dancers improvising without music showed their brain rhythms rising and falling together when a lead and its answering response fell within roughly 200 milliseconds of each other — the lead-follow conversation happens below conscious decision speed, in about a fifth of a second. What would move a holder: partners for whom switching reads as gimmick and breaks the spell of a great single-role dance.

#### Eye Contact & Gaze

- **Sustained Warm Gaze** — Reasons: steady eye contact anchors presence and trust — the partner is a person, not a vehicle — and holders say it is what turns technique into a meeting; in close dances it is also a safety signal that both are still consenting and comfortable; in dances like bachata and kizomba the gaze carries the negotiation of closeness itself, adjusting distance without breaking the embrace to talk. Statistic: No study measures gaze preference in partner dance; the nearest measure is face-to-face conversation, where dual eye-tracking found mutual eye-to-eye contact occupies only about 3.5% of interaction time, and simultaneous face-gazing about 12% (Mayrand et al., Scientific Reports, 2023) — sustained gaze is rare even in conversation, and people overestimate it (they perceive about 70%). What would move a holder: partners for whom sustained gaze is overwhelm rather than warmth — the gaze serves the partner, not the principle.

- **Intermittent Check-Ins** — Reasons: warm glances mixed with peripheral awareness balance connection with spatial safety — you cannot floorcraft staring into one pair of eyes; holders call it the natural rhythm of looking in every other human conversation; check-ins also keep a dance kind to partners who find eye contact intense, offering connection in doses they can actually enjoy. Statistic: No study measures gaze preference in partner dance; the nearest measure is face-to-face conversation, where dual eye-tracking found mutual eye-to-eye contact occupies only about 3.5% of interaction time, and simultaneous face-gazing about 12% (Mayrand et al., Scientific Reports, 2023) — sustained gaze is rare even in conversation, and people overestimate it (they perceive about 70%). What would move a holder: a dance — a slow blues, a tango — where the music asks for unbroken presence and check-ins feel like absence.

- **Inward Kinesthetic Focus** — Reasons: softening or closing the eyes removes the loudest sense and deepens sensitivity to weight transfer, breath and music; holders (especially follows in close embrace) describe it as the doorway to the dance's meditative state; tango follows describe whole tandas danced with eyes softened, trusting the lead's chest entirely, as the closest partner dance comes to meditation. Statistic: No study measures gaze preference in partner dance; the nearest measure is face-to-face conversation, where dual eye-tracking found mutual eye-to-eye contact occupies only about 3.5% of interaction time, and simultaneous face-gazing about 12% (Mayrand et al., Scientific Reports, 2023) — sustained gaze is rare even in conversation, and people overestimate it (they perceive about 70%). What would move a holder: crowded floors where closed eyes become a hazard to others.

#### Solo shine

- **Solo shine** — Reasons: breaking away to improvise on your own feet is where a dancer shows their own rhythm, footwork and nerve — salsa's shines and swing's solo breaks are the partnership's exclamation points; holders say the shine is also honesty: no lead to hide behind, no follow to blame; the breakaway is reciprocal in salsa and swing alike, each partner taking a turn in the spotlight while the other keeps the groove and applauds. Statistic: No reliable statistic found. What would move a holder: shines that keep arriving as performance anxiety rather than play — or a scene where breaking away reads as showing off.

#### Dancing with strangers

- **Dancing with strangers** — Reasons: every regular partner was a stranger once, and scenes live on the yes given to an unknown hand; holders describe stranger dances as the floor's adventure — new vocabularies, new musicalities, the possibility of the best dance of the night coming from nowhere; stranger dances are also how a travelling dancer enters a new scene, one offered hand turning an unfamiliar room into a community by midnight. Statistic: No survey measures stranger-dance preference; the nearest measure is experimental: in a preregistered experiment with 245 women, dancing in synchrony with a male stranger increased romantic interest more than dancing asynchronously or not dancing at all, with the effect mediated by positive affect (Research Square preprint, 2026) — the stranger dance's adventure has a measured payoff, though this is one preprint, not yet peer-reviewed. What would move a holder: a run of stranger dances that are rough, unsafe or boundary-blind, repricing the yes.

#### One regular partner

- **One regular partner** — Reasons: a shared vocabulary built over years permits things no stranger dance can — unled figures understood, risks consented in advance, a private musical language; holders compare it to a long conversation versus small talk, and choose depth; regular partners can practise, compete and travel together, turning a social habit into a shared project with its own goals and history. Statistic: No reliable statistic found. What would move a holder: the partnership going stale — or discovering that variety was the missing nutrient all along.

#### Dancing in a circle

- **Dancing in a circle** — Reasons: the circle holds what the couple cannot — community witnessing, taking turns, the jam's generous spotlight where the group applauds each pair or soloist in the middle; holders say circle energy is the oldest form of social dance there is; the circle is also where dances are taught without a lesson, watchers absorbing steps at the edge before stepping in themselves. Statistic: No reliable statistic found. What would move a holder: circles that become gauntlets — competitive, cliquish, or unsafe with aerials near watchers.

#### Dancing alone

- **Dancing alone** — Reasons: solo dancing is the root skill — groove, footwork, body movement — with no partner to carry or blame, and kitchen dancing is where many dancers honestly live; holders add that solo practice is what they bring back to the partnership; solo dancing carries no negotiation cost at all, which is why it is the form dancers keep on tired, partnerless or housebound days. Statistic: No survey measures dancing alone specifically; the nearest measure is the NEA's 2022 Survey of Public Participation in the Arts, which found only 2.0% of US adults performed or practiced dance at all, against 21.8% who did social dancing — solo practice is the small minority of dance activity. What would move a holder: solo dancing that stays lonely rather than free — the absence of the answering body becoming the point.

### 3.2 Ballroom

#### Waltz

- **Waltz (lead / follow)** — Reasons: rise, fall and rotation make the partnership into a single turning instrument, and holders describe a good waltz as the closest dancing comes to flight at walking pace; leads prize the travelling geometry, follows the surrender to momentum inside a secure frame; the waltz's three-quarter turn is also forgiving to learn and hard to perfect, giving beginners a first success and veterans a lifetime's project. Statistic: under World DanceSport Federation competition rules, waltz is danced at 28–30 bars per minute, 84–90 beats per minute (World DanceSport Federation, 2018). What would move a holder: waltzes that stay earthbound — a frame or a floor that never lets the turn become glide.

#### Viennese Waltz

- **Viennese Waltz (lead / follow)** — Reasons: continuous rotation at speed is exhilaration itself — the floor blurs, the music lifts, and the partnership either flies or falls together; holders call it the purest test of a couple's shared balance; the rotation is continuous rather than figured, so there is nowhere to hide a weak frame, and a strong one feels like a carousel built for two. Statistic: under World DanceSport Federation competition rules, Viennese waltz is danced at 58–60 bars per minute, 174–180 beats per minute, roughly twice the waltz tempo (World DanceSport Federation, 2018). What would move a holder: dizziness and crowded floors repricing the thrill as hazard.

#### Tango

- **Tango (lead / follow)** — Reasons: ballroom tango's sharpness — staccato walks, sudden heads, dramatic pauses — gives dancers a theatrical intensity no other standard dance permits; holders love playing the drama straight, all attack and stillness; its walks and pivots are danced in a frame that never fully relaxes, so the drama is carried in posture as much as in steps. Statistic: under World DanceSport Federation competition rules, ballroom tango is danced at 31–33 bars per minute (World DanceSport Federation, 2018). What would move a holder: discovering Argentine tango's improvised intimacy and finding the ballroom version's choreography brittle by comparison — or the reverse.

#### Foxtrot

- **Foxtrot (lead / follow)** — Reasons: long gliding steps and unbroken continuity reward patience — a good foxtrot feels like the partnership is poured around the floor; holders prize its smoothness as the connoisseur's virtue in the standard division; foxtrot's feather and three-step figures reward couples who can keep travelling without breaking the line, a discipline teachers call the standard division's foundation. Statistic: under World DanceSport Federation competition rules, slow foxtrot is danced at 28–30 bars per minute (World DanceSport Federation, 2018). What would move a holder: floors and tempos that keep breaking the flow the dance exists to create.

#### Quickstep

- **Quickstep (lead / follow)** — Reasons: fast, light and hopping, quickstep is joy with a heart rate — holders describe it as the standard division's grin, all bounce and daring at tempo; its hops, chassés and lock steps borrow Charleston and swing energy, so quickstep dancers are often the standard division's secret swing fans; at tempo it punishes a heavy frame instantly, because every extra ounce of weight is carried at running speed. Statistic: under World DanceSport Federation competition rules, quickstep is danced at 50–52 bars per minute, 200–208 beats per minute (World DanceSport Federation, 2018). What would move a holder: joints and lungs filing their objection — quickstep love is often retired by the body, not the taste.

#### Slow dancing

- **Slow dancing (lead / follow)** — Reasons: no syllabus, no counting, no audience — just holding someone and moving to a slow song, which is most of humanity's entire experience of partner dance; holders defend it as the honest baseline: the embrace and the music were always the point; it is also the one dance nobody needs permission, lessons or special shoes for, which is why it survives every change of musical fashion. Statistic: No survey measures slow-dancing preference; the nearest measure is the NEA's 2022 Survey of Public Participation in the Arts, which found 21.8% of US adults did social dancing — dancing at weddings, clubs or other social settings — making it the most common form of personal arts performance. What would move a holder: learning a structured dance and finding the sway suddenly too little — or, in reverse, finding structure a cage.

#### Cha Cha

- **Cha Cha (lead / follow)** — Reasons: sharp rhythm, flirty play and the triple step's percussive snap make cha cha the Latin division's crowd-pleaser; holders love its cheek — a dance that winks; the Cuban hip action through a straightened leg gives cha cha its distinctive body line, separating danced rhythm from mere stepping on time. Statistic: No survey measures cha cha preference; the nearest hard number is its tempo: cha cha is danced at 120–128 BPM in competition (WDSF 30–32 bars/min; NDCA 2026). What would move a holder: cha cha that stays cute but never becomes musical — rhythm without conversation.

#### Rumba

- **Rumba (lead / follow)** — Reasons: one step per beat at slow tempo leaves nowhere to hide, and rumba dancers prize exactly that exposure — hip action, weight and feeling stretched over long beats; holders call it the romantic division's truth serum; international rumba's delayed weight transfer, arriving on the beat rather than before it, is the technical signature its devotees spend years refining. Statistic: No survey measures rumba preference; the nearest hard number is its tempo: International rumba runs 100–108 BPM (WDSF 25–27 bars/min), American rumba about 120–124 BPM (NDCA 2026). What would move a holder: rumba danced as mere slowness — partners who fill the beats with waiting instead of movement.

#### Samba

- **Samba (lead / follow)** — Reasons: the bounce — samba's travelling wave through the body — is unlike anything else on the floor, and holders chase the carnival lift it gives even in ballroom form; its voltas, bota fogos and travelling bota fogos make samba the Latin division's most floor-hungry dance, rewarding couples who can move as fluently as they bounce; the bounce comes from a timed flex and release of knees and ankles, a whole-body wave that cannot be faked with the feet alone. Statistic: No survey measures samba preference; the nearest hard number is its tempo: samba runs 96–104 BPM (WDSF 50–52 bars/min in 2/4; NDCA 2026). What would move a holder: the bounce degrading into bobbing — technique failing the rhythm it serves.

#### Jive

- **Jive (lead / follow)** — Reasons: kicks, flicks and rock-step energy at the end of the programme — jive dancers are the ones still grinning when everyone else is spent; holders treat stamina as a style; its rock step and triple steps descend directly from Lindy Hop, so jive is where ballroom and swing dancers discover they are cousins. Statistic: No survey measures jive preference; the nearest hard number is its tempo: jive runs 168–176 BPM (WDSF 42–44 bars/min; NDCA 2026) — the fastest of the International Latin dances. What would move a holder: jive's speed crowding out its musicality, becoming athletics in costume.

#### Bolero

- **Bolero (lead / follow)** — Reasons: the slowest rhythm dance, rising and falling with balletic control, bolero is the division's meditation — holders are connoisseurs who prefer one perfect slow revolution to a night of turns; its rise and fall is borrowed from waltz and its tempo from rumba, making bolero a deliberate hybrid that rewards dancers fluent in both parents; American bolero's long, sweeping side steps demand a control of momentum that faster dances forgive and this one exposes. Statistic: No survey measures bolero preference; the nearest hard number is its tempo: bolero runs about 92–104 BPM (NDCA 23 bars/min), the slowest dance in American Rhythm. What would move a holder: bolero's rarity itself — a dance almost no social floor plays is hard to keep loving in practice.

#### Mambo

- **Mambo (lead / follow)** — Reasons: driving, on-2 and rhythm-first, mambo connects the ballroom to the Palladium and the salsa club — holders love its swagger and its break-forward attack; its break-on-two timing, inherited from Cuban son, is a rhythmic commitment dancers feel in the body, which is why on-1 dancers describe mambo as dancing inside the music rather than on top of it; the Palladium era made it a virtuoso's dance, with open shines and partner work that fed directly into modern salsa. Statistic: No survey measures mambo preference; the nearest hard number is its tempo: mambo runs 188–204 BPM (NDCA 47 bars/min; 2026). What would move a holder: mambo nights disappearing into generic salsa, losing the on-2 discipline that defines it.

### 3.3 Swing & blues

#### East Coast Swing

- **East Coast Swing (lead / follow)** — Reasons: a forgiving six-count basic that gets absolute beginners dancing in one lesson, to music from big band to rockabilly; holders — often teachers — prize it as the family's welcome mat; because it fits big band, early rock and country-swing alike, it is the swing most likely to be danced outside a swing scene entirely. Statistic: No survey measures East Coast Swing preference; the nearest hard number is its tempo: East Coast Swing runs about 126–144 BPM (NDCA competition 140 BPM; 2026). What would move a holder: outgrowing the basic's ceiling and migrating to Lindy — the welcome mat working as intended.

#### Lindy Hop

- **Lindy Hop (lead / follow)** — Reasons: born in Harlem's Savoy Ballroom, Lindy is improvisation inside partnership — the swingout's elastic release, breakaways, jazz steps, and a conversation with the band; holders ground the dance in its African-American vernacular tradition and its Ambassador, Frankie Manning, who carried it from the Savoy to the world; the Savoy's integrated floor mattered to its holders too, Lindy being one of the few social spaces of its era where Black and white dancers shared a ballroom. Statistic: Frankie Manning and Frieda Washington performed the first aerial in a swing dance competition in 1935, at Harlem's Savoy Ballroom (National Endowment for the Arts, Frankie Manning biography). What would move a holder: a Lindy scene that polishes the dance into syllabus and loses the improvisation that defines it.

#### Charleston

- **Charleston (lead / follow)** — Reasons: swivelling feet and kicking legs at joyful tempos — Charleston is pure bounce, danced solo, partnered or in lines; holders love its century-old grin and its place as Lindy's living ancestor; its solo form needs no partner at all, so Charleston breaks are the moment a partnered dance briefly becomes a chorus line. Statistic: the Charleston was popularised by James P. Johnson's 1923 tune “The Charleston” from the Broadway show Runnin' Wild, with the dance's peak popularity in 1926–1927 (Johnson, 1923). What would move a holder: knees and tempos — Charleston at full speed is a young dancer's game, and holders age into slower cousins.

#### Balboa

- **Balboa (lead / follow)** — Reasons: close embrace, tiny precise footwork and fast tempos — Balboa was built for crowded Southern California floors where there was no room to swing out; holders prize the subtlety: an entire conversation in inches; its pure-bal and bal-swing forms let dancers stay close for the fast choruses and open only when the music and the floor allow. Statistic: No survey measures Balboa preference; the nearest hard number is its tempo: Balboa typically runs 170–240 BPM, with slow variants from about 100 BPM and fast ones to about 300 BPM (dance tempo guides, 2026). What would move a holder: partners who need visible geometry — Balboa's pleasures are invisible to anyone not inside the embrace.

#### Collegiate Shag

- **Collegiate Shag (lead / follow)** — Reasons: six-count, bouncy and gleefully fast, shag is the Lindy family's cult favourite — holders describe a hopping, close, slightly absurd dance that feels like laughing at tempo; its devotees keep a small, fierce festival circuit alive, travelling for shag rooms the way tango dancers travel for milongas; the dance's six-count bounce at very fast tempos makes it a cardio feat disguised as a joke, which its holders wear as a badge. Statistic: No survey measures Collegiate Shag preference; the nearest hard number is its tempo: shag lives at roughly 180–220 BPM (swing dance guides, 2026). What would move a holder: the scene's smallness — shag partners are rare enough that love of it is partly a logistics problem.

#### West Coast Swing

- **West Coast Swing (lead / follow)** — Reasons: the slot, the elastic anchor and contemporary music make WCS the most improvisational of the swing family — follows get real authorship, leads play with the music's lyrics and hits; holders call it a conversation that never repeats; its Jack-and-Jill competitions, where partners and music are drawn at random, embody its values, rewarding adaptability over rehearsed partnership. Statistic: No survey measures West Coast Swing preference; the nearest hard number is its tempo: WCS runs about 92–128 BPM socially and 112–128 BPM in competition (WSDC range; LODance, 2026). What would move a holder: WCS scenes that drift into pattern-collecting and competition styling, losing the slot's conversation.

#### Blues Dancing

- **Blues Dancing (lead / follow)** — Reasons: slow, grounded and close, blues dancing trades figures for pulse, lag and weight — holders describe it as the truth-telling dance: at blues tempo there is nothing to perform, only to feel, together; its grounded pulse and lag descend from Black American blues idioms, and its holders insist the dance begins with honouring that music rather than borrowing its posture; at its slowest it becomes almost pure weight-sharing, a dance that can be done in a kitchen's worth of space. Statistic: No survey measures blues-dancing preference; the nearest hard number is its tempo: blues dancing runs about 60–100 BPM, the slowest of the swing family (swing dance guides, 2026). What would move a holder: blues floors that borrow the closeness without the musical grounding — intimacy as aesthetic rather than response.

### 3.4 Salsa & club

#### Reggaeton

- **Reggaeton (lead / follow)** — Reasons: the dembow rhythm is a physical instruction — hips answer before thought — and club dancers prize reggaeton's looseness: partnering as shared groove rather than led figures, the floor's pressure valve between structured dances; its perreo-influenced partnering is negotiated in the moment, closeness offered and adjusted continuously, which makes reading a partner the whole skill; dembow's repeating 3+3+2 rhythm is instantly recognisable across Latin club music, so a reggaeton set resets a mixed floor faster than any announced lesson. Statistic: No survey measures reggaeton preference; the nearest hard number is its rhythm's tempo: the dembow runs about 90–100 BPM (music tempo reference guides). What would move a holder: reggaeton sets where the looseness loses the partner entirely — groove without contact.

#### Salsa

- **Salsa (lead / follow)** — Reasons: speed, turns and clave — salsa is the club floor's athletic flagship, and holders describe the high of a fast, clean, musical dance with a partner who catches every signal; leads prize the turn vocabulary, follows the spins and shines, both the band; its regional dialects, on-1 Los Angeles style, on-2 New York style and Cuban casino, give travelling dancers a world of related but distinct floors to learn. Statistic: No survey measures salsa preference; the nearest hard number is its tempo: salsa music typically ranges from about 160 to 220 BPM for dancing, within a wider 150–250 BPM range (Wikipedia, citing dance teaching sources). What would move a holder: salsa dancing that becomes turn-pattern aerobics — leads counting combinations instead of hearing the song.

#### Bachata

- **Bachata (lead / follow)** — Reasons: four steps, a hip, and a closeness salsa rarely permits — bachata dancers prize the slower pulse and the romantic, grounded connection, from traditional Dominican footwork to modern body rolls; holders say it is the dance where beginners relax and romantics linger; its traditional Dominican footwork, modern turn patterns and sensual body movement now coexist as distinct branches, and dancers signal which dance they are offering by how they take the hold. Statistic: bachata music and dance were inscribed on UNESCO's Representative List of the Intangible Cultural Heritage of Humanity in 2019 (UNESCO, 2019). What would move a holder: bachata floors where the sensual branch's closeness is presumed rather than negotiated, repricing the intimacy.

#### Merengue

- **Merengue (lead / follow)** — Reasons: the simplest partnered basic in the building — two steps, endless turns — makes merengue the great democratizer: anyone can be dancing in ninety seconds; holders prize it as the song where the whole room, grandparents included, is on the floor; its marching basic hides real craft in the turns and wraps a good couple can build on it, so merengue rewards invention within simplicity. Statistic: merengue was inscribed on UNESCO's Representative List of the Intangible Cultural Heritage of Humanity in 2016 (UNESCO, 2016). What would move a holder: little — merengue love is rarely argued out of anyone; at most, a floor that plays it as a joke rather than a dance.

#### Cumbia

- **Cumbia (lead / follow)** — Reasons: the swaying basic and sweeping turns carry a pan-Latin identity — cumbia is the dance of family parties from Colombia to Mexico to Los Angeles; holders prize its unhurried joy and its accordion-and-brass swing; its regional forms, Colombian, Mexican and Salvadoran among them, differ enough that a cumbia dancer is always also learning a place. Statistic: No survey measures cumbia preference; the nearest hard number is its tempo: cumbia rolls at about 85–105 BPM (Latin music production guides). What would move a holder: cumbia reduced to a warm-up track at salsa nights, its own floor never quite forming.

#### Brazilian Zouk

- **Brazilian Zouk (lead / follow)** — Reasons: flowing, elastic connection with head and torso movement borrowed from lambada's lineage — zouk dancers describe a wave that travels through both bodies, the most continuous sensation in the club category; holders call it dancing inside the music's breath; its counterbalance and tilted turns ask for a trained, trusting follow and a lead who understands necks and spines, which is why zouk scenes invest heavily in technique classes. Statistic: No survey measures Brazilian zouk preference; the nearest hard number is its tempo: Brazilian zouk flows at about 80–100 BPM (zouk music guides, converging). What would move a holder: head-movement technique taught without its safety and consent scaffolding — zouk's trust requirements are real.

#### Kizomba

- **Kizomba (lead / follow)** — Reasons: an Angolan walking embrace — slow, grounded, chest-close, steps small enough for a whisper — kizomba dancers prize the meditative trance of two people walking as one to a slow pulse; its slow walk in close embrace makes musical patience the skill, since there are no figures to hide behind when a song stretches; Angola's semba, its faster parent, is the reminder its holders give that kizomba's calm was a choice, not a limitation. Statistic: Kizomba music runs at roughly 85–95 beats per minute — about half the tempo of salsa — and its slowest variant, tarraxinha, drops to 60–80 BPM (production guides converge on 85–100 BPM for classic kizomba; semba, its parent, runs 100–125 BPM). What would move a holder: kizomba floors importing club grinding expectations into a dance whose holders define it by restraint.

### 3.5 Argentine tango

#### Argentine Tango

- **Argentine Tango (lead / follow)** — Reasons: an improvised walking embrace — no basic step, only the walk, the pause and the pivot, composed in real time between two people listening to the same orchestra; holders say tango is not danced to music but inside it, and that one good tanda justifies a year of practice; its Golden Age orchestras, Di Sarli, D'Arienzo, Troilo and Pugliese, each demand a different walk, so musical knowledge is itself a tango skill. Statistic: tango was inscribed on UNESCO's Representative List of the Intangible Cultural Heritage of Humanity in 2009 (UNESCO, 2009). What would move a holder: a milonga culture so codified and status-ridden that the embrace's conversation dies under its etiquette.

#### Milonga

- **Milonga (lead / follow)** — Reasons: tango's cheerful, quicker sibling — same embrace, playful rhythm, permission to grin; holders love milonga as the milonga-night's sunlight, the dance where the purists are caught enjoying themselves; its rhythm, often traced to habanera and candombe roots, keeps the feet double-timing under a calm embrace, a contrast its dancers savour. Statistic: No survey measures milonga preference; the nearest hard number is its tempo: milonga music runs about 120–240 BPM, distinctly faster than tango's roughly 110–130 BPM (Argentine Tango Syllabus; genre guides). What would move a holder: milonga played and danced as merely fast tango, losing its bounce and wit.

#### Tango Vals

- **Tango Vals (lead / follow)** — Reasons: tango's embrace set flowing in 3/4 — turns that travel, a romantic lift inside the walk's intimacy; holders call vals the tanda where tango dancers reveal their inner waltzers; a good vals tanda is programmed as the milonga night's breather and romance at once, and DJs guard its three or four tracks accordingly. Statistic: No survey measures tango vals preference; the nearest hard number is its tempo: tango vals is typically danced at 120–180 BPM in 3/4 time (LODance, 2026). What would move a holder: vals tandas vanishing from milonga playlists, starved by tango-only programming.

#### Dancing a full tanda

- **Dancing a full tanda** — Reasons: the tanda is tango's unit of trust — three or four songs with one partner, long enough for the embrace to settle from negotiation into conversation; holders say leaving mid-tanda (barring discomfort) breaks a small contract the whole culture is built on, and the cortina's clean ending is what makes starting again easy; the tanda's structure, songs by one orchestra in one style, also teaches musical listening, the partnership deepening as the set's character reveals itself. Statistic: A tanda is a set of three or four songs — four for tango tandas, three for milonga and vals tandas — separated by a short non-dance cortina (Wikipedia, 'Tanda (milonga)' and 'Milonga (dance event)'; corroborated by TodoTango). No survey measures tanda preference, but the 3–4 song unit is the documented convention the pole's trust contract rests on. What would move a holder: a partner making the tanda an obligation to endure rather than a commitment to enjoy — the contract serves the dancers, not the reverse.

#### The cabeceo

- **The cabeceo** — Reasons: the nod across the room asks and answers without words, so a refusal costs nobody a public walk of shame — holders call it the most civilized consent technology on any dance floor: the invitation exists only if it is accepted, and eye contact does all the work; it protects the asker as much as the asked, since a nod not returned leaves no public trace, and both parties keep their dignity and their evening; seated sightlines are arranged for it, with the milonga's tables and floor edge functioning as the ritual's architecture. Statistic: No reliable statistic found. What would move a holder: milongas where the cabeceo becomes an exclusion machine — sightlines and status deciding who may even be looked at.

#### Practicas

- **Practicas** — Reasons: the practica is where tango is allowed to be unfinished — steps drilled, partners rotated without ceremony, questions asked mid-dance that the milonga forbids; holders say nobody becomes a tango dancer at milongas alone; the practica is also where partners can stop, talk and swap roles freely, freedoms the milonga's codes suspend for good reason. Statistic: No reliable statistic found. What would move a holder: practicas hardening into informal milongas with the same codes, losing the laboratory.

### 3.6 Country & folk

#### Two-Step

- **Two-Step (lead / follow)** — Reasons: quick-quick-slow-slow around a hardwood floor to a live country band, a beer in the break — two-step dancers prize the honky-tonk circuit itself: travelling, turning, and a partner who gives honest weight in the swing; holders call it the working dance of Texas, learned at family weddings and perfected over decades; its progressive travel around the rail, past the bar and the band, makes the whole honky-tonk the dance floor rather than a stage in its middle. Statistic: No survey measures two-step preference; the nearest hard number is its tempo: country two-step runs 168–192 BPM in competition (UCWDC couples rules, revised 2024) and roughly 130–200+ BPM socially. What would move a holder: live-band honky-tonks closing — two-step to a DJ is the same steps in a different, lesser country.

#### Country Waltz

- **Country Waltz (lead / follow)** — Reasons: the same 3/4 as the ballroom's waltz but earthier — fiddles, boots, a simpler turning vocabulary and a room full of neighbours; holders prize it as waltzing without the ceremony, romance at a county-fair temperature; bandleaders programme it as the slow set's heart, the song couples claim as theirs across decades of Saturday nights. Statistic: No survey measures country waltz preference; the nearest hard number is its tempo: country waltz runs about 76–98 BPM in 3/4 time (dance tempo guides). What would move a holder: country floors dropping waltzes from the band's book entirely.

#### Line Dancing

- **Line Dancing** — Reasons: no partner needed, no invitation risked — everyone faces front and does the same steps, so the shy, the single and the beginner are all simply dancers; holders prize the line as the most democratic formation in social dance and a genuine workout in boots; its synchronised rows also make it the one dance a whole wedding or bar can join mid-song, latecomers picking up the pattern from the row ahead. Statistic: No survey counts line dancers directly; the nearest measure is Eventbrite data showing line-dancing events grew 165% from 2024 to 2025, with attendance up 254% (Eventbrite, 2025, via Upworthy) — the form's resurgence, driven by social media and Gen Z, is measured in event growth rather than headcounts. What would move a holder: line sets shrinking to the same three songs at every event, novelty starving the form.

#### Square Dancing

- **Square Dancing** — Reasons: dancing as a team under a caller's real-time instructions — eight people executing figures none of them chose, laughing at the wreckage together; holders prize the cognitive play and the intergenerational room, grandparents and teenagers in the same set; modern western squares add graduated lesson levels, so the caller's vocabulary itself becomes a ladder dancers climb together over years. Statistic: Square dancing peaked in the 1950s at an estimated 6.5 million regular participants; CALLERLAB now estimates only 150,000–200,000 active US dancers, and a 2019 Square Dance Foundation of New England survey found 68% of respondents over age 65 — the caller pipeline the reasons name is thinning with the dancers themselves (DanceWami, 2024, citing CALLERLAB). What would move a holder: the caller pipeline thinning — squares die without callers, and holders know it.

#### Contra Dancing

- **Contra Dancing** — Reasons: long lines, a live band, a caller's walk-through, and a swing with every neighbour in the set — contra is engineered welcome: you will dance with everyone, be taught as you go, and be thanked for coming; holders (the Country & Folk archetype among them) prize exactly that institutional hospitality; its walk-through before each dance means no one needs a lesson, a partner or experience to be dancing within five minutes of arriving. Statistic: No national census counts contra dancers; the nearest estimate is the Country Dance and Song Society's 2014 calculation that fewer than 100,000 Americans attend contra, English country or square dances (under 50,000 excluding modern western square dance), with around 300 contra dances running in the US — a small, deliberate community, which is why its beginner-welcome matters (CDSS, 2014). What would move a holder: contra rooms losing the beginner-welcome — experienced dancers forming a closed inner floor.

#### Polka

- **Polka (lead / follow)** — Reasons: fast, hopping and joyous in 2/4, polka is the nineteenth century's viral dance still alive wherever accordions are; holders prize its unpretentious stamina-test glee — nobody looks dignified polkaing, which is the point; it lives in wedding halls and festival tents across the American Midwest and Central Europe alike, a rare dance equally at home in both. Statistic: No survey measures polka preference; the nearest hard number is its tempo: polka runs about 104–124 BPM in 2/4 time (dance tempo reference chart). What would move a holder: knees, again — polka love is often outlived by the joints it spends.

#### Zydeco & Cajun

- **Zydeco & Cajun (lead / follow)** — Reasons: accordion, frottoir and a groove that sits in the hips — Louisiana's dances come with gumbo, French lyrics and a fais do-do's family sprawl; holders prize the regional rootedness: this music and these steps belong to a place and say so; the fais do-do's all-ages sprawl, children dancing early and elders late, makes it a family institution rather than a nightclub form. Statistic: No survey counts zydeco or Cajun dancers; the nearest measure is festival scale: Lafayette's Festivals Acadiens et Créoles — the largest Cajun and Creole music festival in the world, running since 1974 — draws crowds organizers estimate at north of 100,000 across a weekend, most of them there to two-step and waltz, not just to watch (organizers' estimate, via festival guides). What would move a holder: zydeco nights gentrifying into generic country bars, the Creole and Cajun roots becoming décor.

### 3.7 The social floor

#### Asking someone to dance

- **Asking someone to dance (ask / be asked)** — Reasons: on the asking side, the invitation is the floor's founding courage — every dance that ever happened began with somebody risking a no, and holders say asking well (clearly, gracefully, taking no for an answer) is a learnable generosity; on the be-asked side, being chosen is its own pleasure — the small electricity of a hand offered across the room, and for many dancers the only door in; scenes teach asking as a skill in its own right, timing, a smile, an offered hand and an easy retreat, because the whole floor's traffic depends on it. Statistic: No reliable statistic found. What would move a holder: on the asking side, a scene whose refusals are so costly that asking stops; on the be-asked side, invitations that arrive as entitlement rather than request.

#### Declining a dance

- **Declining a dance** — Reasons: a no that costs nothing is what makes every yes mean something — holders of a high rating say the right to decline, without excuse or penalty, is the floor's consent foundation, and scenes that honour it get more dancing, not less; resting, watching and choosing are also legitimate evenings; holders add that a graceful no often includes its own repair, a later song offered, a reason briefly given, keeping the asker's courage intact for next time. Statistic: No reliable statistic found. What would move a holder: nothing about the principle — but its practice softens where declining is wielded as status punishment rather than self-knowledge.

#### Rotating partners

- **Rotating partners** — Reasons: rotation is how a scene becomes a community rather than a set of couples in parallel — dancing with everyone teaches adaptability no single partnership can, and class rotation is how beginners meet the room; holders call it the social contract with better music; rotation also spreads a scene's knowledge, beginners dancing briefly with experts all night instead of watching them from the wall. Statistic: No reliable statistic found. What would move a holder: rotation that becomes compulsory churn — never allowed to stay for the great dance that just started.

#### Sitting out & watching

- **Sitting out & watching** — Reasons: watching is participation — dancers learn vocabulary, musicality and floorcraft from the chairs, rest their bodies, and choose their moments; holders (the Wallflower is their patron) add that the watcher is the floor's memory and its most honest audience; a chosen sit-out also protects a dancer's best songs, saving tired feet for the partner or the orchestra that matters most. Statistic: No reliable statistic found. What would move a holder: sitting out that is actually exile — wanting to dance and never being asked, which is a scene's failure, not a preference.

#### Dancing with beginners

- **Dancing with beginners** — Reasons: everyone was carried through their first dances by somebody's patience, and holders describe dancing down a level as both repayment and craft — a good lead or follow can give a beginner the best dance of their month with basic steps done kindly; scenes that feed their beginners survive; a beginner danced kindly in week one is the regular of year three, so holders treat these dances as the scene investing in its own future. Statistic: No survey measures affinity for dancing with beginners or experts; the nearest measure is a self-selected Kizomba/Urban Kiz community survey on choosing partners (2026): personal preference drove choice for 63% of respondents, connection for 55%, music/style for 42% — while skill level registered at only 36.5% and the leader/follower role at 32%. Skill, in other words, is a minor factor in who gets asked (community survey, self-selected). What would move a holder: beginners who treat the dance as a free lesson with corrections demanded — generosity has a terms-of-service.

#### Dancing with experts

- **Dancing with experts** — Reasons: dancing up is the floor's masterclass — three minutes inside an expert's frame teaches what months of classes gesture at, and holders describe the lift of it: suddenly your own dancing is better than you knew; the thrill is real even when the terror is too; a single expert dance can recalibrate a dancer's sense of what connection can feel like, a standard their body then chases for months. Statistic: No survey measures affinity for dancing with beginners or experts; the nearest measure is a self-selected Kizomba/Urban Kiz community survey on choosing partners (2026): personal preference drove choice for 63% of respondents, connection for 55%, music/style for 42% — while skill level registered at only 36.5% and the leader/follower role at 32%. Skill, in other words, is a minor factor in who gets asked (community survey, self-selected). What would move a holder: experts whose dances are auditions — being used as a practice dummy or a status prop reprices the thrill.

#### Teaching on the floor

- **Teaching on the floor** — Reasons: holders are split in motive but the affinity itself is real: some dancers experience a mid-dance correction as mentorship — a partner who cares enough to help — and in practice-room cultures (practicas, classes) it is the whole point; even its defenders usually confine it to invitation, safety, or the practice floor rather than the social song; its holders distinguish sharply between a safety word and a syllabus, and most draw their own line at one brief, kindly offered observation. Statistic: No reliable statistic found. What would move a holder: one correction too many delivered as condescension — most dancers' tolerance ends exactly at being lectured by a stranger mid-song.

#### Feedback on the Floor

- **Zero Unsolicited Teaching** — Reasons: unasked-for corrections kill joy and convert a party into an awkward lesson — the corrected partner did not enroll, cannot leave politely, and will remember the embarrassment longer than the tip; holders say the social floor's first rule is that your partner is your guest, not your student; the rule protects beginners most of all, since a newcomer corrected by three strangers in one night rarely returns for a second. Statistic: No reliable statistic found. What would move a holder: a partner explicitly asking — which changes the act from unsolicited to requested, a different topic entirely.

- **Welcoming Real-Time Tweaks** — Reasons: quick, friendly calibration when something hurts or feels unsafe keeps both bodies safe and happy, and silence about a crushing grip helps nobody; holders distinguish coaching (forbidden) from comfort signals (kindness), and welcome the second; a grip that hurts, a thumb digging in, a frame collapsing onto a bad shoulder, these are the cases its holders cite, concrete and immediate rather than aesthetic. Statistic: No reliable statistic found. What would move a holder: tweaks that keep expanding from safety into syllabus — the exception swallowing the rule.

#### Practice and drilling

- **Drilling** — Reasons: repetition builds the body that improvisation later spends — figures drilled to automatic free the mind for music and partner; holders point to every craft's scales-and-etudes stage and ask why dance would be exempt; drilling is also the only route some bodies have, since a movement that will not survive conscious repetition will never survive a crowded floor. Statistic: No study measures drilling preference in dance; the nearest measure is the deliberate-practice literature: Ericsson et al. (1993) found the best violinists at a Berlin music academy had accumulated an average of over 10,000 hours of deliberate practice by age 20, about 2,500 hours more than the merely 'good' players — repetition to automaticity is the documented route to expertise, though later meta-analysis found practice explains only part of the variance. What would move a holder: drilling that never cashes out socially — technique hoarded, floorcraft and musicality starved.

- **Social** — Reasons: you get better at dancing with people by dancing with people — connection, floorcraft, adaptation and musicality exist only in the partnered wild, not the studio mirror; holders note that the floor's best dancers are usually its most frequent, not its most drilled; social dancing also builds the judgement no drill can, when to shrink a figure, when to protect a follow, when the music wants stillness. Statistic: No study compares social dancing against drilling as learning routes; the nearest measure is the participation gap: in the NEA's 2022 Survey of Public Participation in the Arts, 21.8% of US adults did social dancing while only 2.0% performed or practiced dance — the partnered wild is where dancing actually happens, ten times over. What would move a holder: a plateau that only targeted drilling breaks — most social learners eventually meet one.

- **Improvisation** — Reasons: playing, not repeating, is where a personal style forms — musical jokes, rhythmic risks, happy accidents systematized into voice; holders say figures are vocabulary, but improvisation is speech; improvisation is where musicality becomes visible, the dancer answering a break or a lyric that no rehearsed sequence could have predicted. Statistic: No survey measures improvisation preference; the nearest measure is a randomized trial: in a 20-person study of older adults with mild cognitive impairment, the improvisational dance group showed a significant improvement in creativity (p = .05) with greater gains than the choreographic group, while both groups' positive well-being rose after each class (p < .001) — only the choreographic group held the gain long-term (Yang, Innovation in Aging, 2025). Small and narrow, but the only head-to-head improvisation-vs-choreography numbers on record. What would move a holder: improvisation collapsing into the same five habits — play that has quietly become drilling without noticing.

#### Floorcraft

- **Floorcraft** — Reasons: navigating a crowded floor without collisions is the lead's oldest duty and both partners' craft — holders describe great floorcraft as invisible generosity: the follow never knows how many collisions they were steered around; it is also the difference between a crowded floor feeling like traffic or like weather you sail in; in tango's ronda and ballroom's line of dance alike, floorcraft is collective, one reckless couple taxing every partnership behind them. Statistic: No reliable statistic found. What would move a holder: nothing moves the duty — but empty floors and jam circles change its form, from navigation to space-sharing.

#### Dips

- **Dips (dip / be dipped)** — Reasons: a dip is trust made visible — on the dipping side, offering a supported fall and returning your partner safely is a small act of competence and care; on the be-dipped side, surrendering your weight and balance to another body, and being caught, is a pleasure dancers describe as flying in place; both sides agree the yes must be real — asked, signalled, or established; experienced couples build the dip from a known vocabulary and a practised exit, so the spectacle rests on rehearsal the audience never sees. Statistic: No study measures dip injuries specifically; the nearest measure is ballroom DanceSport injury prevalence: 80.7% of Dutch DanceSport athletes reported one or more injuries (Journal of Dance Medicine & Science, 2023), and 80.0% of professional Brazilian ballroom dancers reported musculoskeletal injuries (Motriz, 2020) — the trust a dip asks for sits inside a form where injury is the norm, not the exception. What would move a holder: a dip sprung without consent or beyond the dipper's strength — one dropped partner reprices every future dip.

#### Lifts & aerials

- **Lifts & aerials (lift / be lifted)** — Reasons: leaving the floor entirely is partner dance's extreme sport — Lindy's aerials were born in jam-circle competition, and holders describe the lift's split-second of shared flight as addictive on both sides: the lifter's power and timing, the flyer's trust and line; both sides confine it to jam circles, showcases and consenting practice, not crowded social floors; their holders are strict about spotters, mats and warmed-up bodies in practice, treating aerials as acrobatics with a safety culture, not as enthusiasm. Statistic: the first aerial in a swing dance competition was performed by Frankie Manning and Frieda Washington in 1935, at Harlem's Savoy Ballroom (National Endowment for the Arts, Frankie Manning biography). What would move a holder: an injury — aerials are the one topic where a single accident rewrites a whole scene's rules.

#### Tradition vs. Fusion

- **Rooted Cultural Lineage** — Reasons: each dance carries a people's history — Lindy's Black Harlem roots, tango's port-city immigrants, salsa's Afro-Cuban religion and rhythm — and honouring the lineage (music, technique, names, credit) is how the dances stay deep instead of becoming aerobics in costume; holders say respect is also practical: the roots are where the technique's reasons live; lineage also means dancing to each tradition's own music, since salsa steps to a swing record lose the clave that explains them. Statistic: No reliable statistic found. What would move a holder: lineage talk used as gatekeeping to freeze living dances and exclude the newcomers every tradition needs.

- **Borderless Hybrid Fusion** — Reasons: living dances have always evolved by mixing — tango, salsa and Lindy are themselves fusions — and curious movers blending vocabularies to new music are continuing the tradition, not betraying it; holders add that fusion floors are where switch dancers, mixed playlists and new styles (fusion blues, zouk-lindy hybrids) are actually born; dedicated fusion events, with their own DJs and norms, have grown from this position into a scene with elders and beginners of its own. Statistic: No reliable statistic found. What would move a holder: fusion that erases sources — blends that take the steps and drop the music, the credit and the culture that made them.

#### Floorcraft form

- **Ronda (circulating)** — Reasons: the circulating line of dance is a collective agreement — everyone travels counter-clockwise, nobody parks in the flow — and holders describe a good ronda as a river the whole room swims in, tango's and ballroom's shared miracle of order without a referee; the ronda's discipline is what lets a hundred couples share one floor in close embrace without a single announced rule being enforced; its lanes within lanes, fast couples outside, slow inside, are a courtesy system dancers learn by watching. Statistic: No reliable statistic found. What would move a holder: rondas that become processions of status, where the inner lane is a caste.

- **Jam circle** — Reasons: the circle takes turns — one couple or soloist in the middle, the room clapping the rhythm — and holders prize its generosity: the floor itself becomes applause, and stealing the spotlight politely is the game (Lindy birthdays, soul-train lines); birthday and wedding jams make the circle a rite of passage, the community formally witnessing one dancer at a time; the circle also settles status kindly, applause rather than ranking deciding whose turn lit the room. Statistic: No reliable statistic found. What would move a holder: jam circles that turn mean — spotlights hogged, beginners frozen out of the middle.

- **Lanes (formal)** — Reasons: set lanes and patterns make large floors legible — West Coast's slot is a lane of two, ballroom's line of dance a lane of many — and holders say formality is a kindness to strangers: everyone knows where everyone else will be; lanes make teaching and judging possible too, since a slot or a line can be corrected, filmed and compared in a way a free floor cannot; for beginners the lane is mercy, a predictable path through a room that would otherwise be weather. Statistic: No reliable statistic found. What would move a holder: lanes enforced as pedantry where the music and crowd wanted a circle or a ronda.

### 3.8 Music & movement

#### Musicality

- **Musicality** — Reasons: dancing the phrasing — breaks, swells, silence — is what partners describe afterwards: not the figures but the moment the dance hit the hit; holders say musicality is the difference between dancing near music and dancing the song, and it is the skill every other topic on this map is ultimately for; musical partners are remembered and sought out by name, so musicality is also social capital, the quality that fills a dancer's card. Statistic: No survey measures musicality preference; the nearest measures are experimental: a 2019 pilot study found some professional dancers synchronize better to rhythm and others to melody — a 'somatic of musicality' that differs dancer to dancer (Marinberg & Aviv, Frontiers in Psychology, 2019) — and dancers and non-dancers alike rate medium-syncopation rhythms as grooviest, an inverted-U that does not shift with dance experience (Cameron, Developmental Science, 2023). What would move a holder: nothing in principle — but musicality pursued as showing off (styling over connection) loses the partner it was meant to impress.

#### Preferred tempo

- **Slow & spacious** — Reasons: slow tempos give room to breathe, extend and mean it — every weight shift is legible, every pause is eloquent; holders of slow dancing say speed is easy to hide behind and slowness is not; slow dances are where connection skills are actually built, since a balance error or a missed lead has time to be felt and repaired. Statistic: No survey measures tempo preference; the nearest hard numbers are the slow end of the dance tempo ladder: slow dances run roughly 60–100 BPM — blues dancing at 60–100 BPM, bolero at 92–104 BPM (dance tempo guides, 2026). What would move a holder: slow sets that curdle into dragging — spacious needs pulse, not just patience.

- **Mid-tempo** — Reasons: the cruising speed is where most music, most partners and most stamina intersect — holders call it the tempo of the long evening, sustainable joy rather than peak experience; mid-tempo is also the teacher's tempo, slow enough to learn at and fast enough to feel the dance's real character; most scenes' signature songs live here, so a mid-tempo lover is rarely short of dances. Statistic: No survey measures tempo preference; the nearest hard number is the middle of the social-dance tempo ladder: mid-tempo social dances cluster around 120–150 BPM — East Coast Swing at 126–144 BPM, cha cha at 120–128 BPM (NDCA/WDSF, 2026). What would move a holder: a DJ who lives at mid-tempo all night — the cruising speed becomes a ceiling.

- **Fast & driving** — Reasons: speed, sweat and no time to think — fast tempos force the body past self-consciousness into flow, and holders describe the grin of survival at 200 beats per minute; Charleston, quickstep, shag and milonga all live here; fast floors sort dancers by delight rather than rank, since survival at tempo is a joy anyone in the room can recognise. Statistic: No survey measures tempo preference; the nearest hard numbers are the fast end of the dance tempo ladder: jive at 168–176 BPM, quickstep at 192–208 BPM, Collegiate Shag at 180–220 BPM (WDSF/NDCA and swing guides, 2026). What would move a holder: the body filing its veto — fast love is the most commonly retired by age and injury.

#### Rhythmic Anchor

- **Strict On-Beat Pocket** — Reasons: locking onto the pulse creates hypnotic groove and effortless synchronization — two bodies agreeing on the beat need agree on little else; holders (contra and folk dancers especially) call the pocket the floor's common language; the pocket is also merciful to beginners, who can join a groove before they can execute a figure. Statistic: No survey measures on-beat preference; the nearest measure is the groove curve: dancers and non-dancers alike rate rhythms with medium syncopation as grooviest, and the syncopation–groove relationship is the same for dancers and non-dancers (Cameron, Developmental Science, 2023) — the pocket sits in the middle of the complexity curve, not at its simplest end. What would move a holder: pocket-keeping that becomes metronomic — the beat held but the song missed.

- **Syncopated Off-Beat Play** — Reasons: playing between the beats adds crisp surprise and rhythmic wit — the and-of-two is where swing lives and where salsa's breaks hide; holders say off-beat play is how a dancer signs their name inside the partnership; clave, Charleston rhythm and swing's delayed backbeat all live off the beat, so this anchor is a tradition as much as a taste. Statistic: No survey measures syncopation preference; the nearest measure is the groove curve: listeners want to move most to rhythms with some, but not too much, syncopation — an inverted-U that holds for dancers and non-dancers alike, with medium syncopation winning over low (Cameron, Developmental Science, 2023). What would move a holder: syncopation that desynchronizes the partnership — wit the partner cannot hear is a solo.

- **Lyrical Melody & Vocals** — Reasons: breathing with the singer or the strings turns steps into storytelling — holders anchor to the line that carries the feeling, and describe dances remembered by lyric, not by figure; lyric-anchored dancers often know the standards by heart, singing a line under the breath as they turn it into movement; this anchor travels across dances, the same singer carrying a dancer from a waltz to a blues without changing allegiance. Statistic: No survey measures melody-vs-rhythm preference; the nearest measure is a 2019 pilot study in which professional dancers differed systematically: some synchronized their movements better to rhythm, others to melody — a 'somatic of musicality' that varies dancer to dancer (Marinberg & Aviv, Frontiers in Psychology, 2019). What would move a holder: instrumental music with no line to follow — the anchor must migrate to rhythm or admit the dance is thinner.

- **Dramatic Hits & Breaks** — Reasons: catching sudden stops and accents makes electric shared exclamation points — the partnership that hits a break together feels telepathic; holders organize whole dances around the next hit; a well-hit break is the moment bystanders remember, so this anchor also serves dancers who perform or compete. Statistic: No reliable statistic found. What would move a holder: hit-chasing that shreds the phrases between hits into mere waiting.

#### Improvising

- **Improvising** — Reasons: making it up in real time is the living core of swing, tango, blues and salsa alike — the dance that has never happened before, for a partner who will never hear this song quite this way again; holders oppose improvisation not to technique but to recitation; improvised dances cannot be repeated, which holders count as their value, each one existing once for two people and then only as memory. Statistic: No survey measures improvisation preference; the nearest measure is a randomized trial: in a 20-person study of older adults with mild cognitive impairment, the improvisational dance group showed a significant improvement in creativity (p = .05) with greater gains than the choreographic group, while both groups' positive well-being rose after each class (p < .001) — only the choreographic group held the gain long-term (Yang, Innovation in Aging, 2025). Small and narrow, but the only head-to-head improvisation-vs-choreography numbers on record. What would move a holder: improvisation exposed as habit — the same "spontaneous" sequence every song (see §3.7, Practice and drilling).

#### Styling & Embellishment

- **Clean Minimalist Lines** — Reasons: understated clarity keeps the focus on the shared centre and never disrupts the partner's balance; holders say minimalism is confidence — the dance is good enough without decoration, and the partner's experience outranks the audience's; minimalism travels well across partners, since nothing in it depends on a particular follow's styling vocabulary or a particular lead's tricks. Statistic: No survey measures styling preference; the nearest measure is judging agreement: in a 2019 study, 18 judges rating the 12 best-placed couples at an international DanceSport competition agreed only moderately on the artistic side — Kendall's W = 0.49 for choreography and performance (which includes presentation and styling) and 0.45 for partnering skills, against 0.56 for technical qualities — with mean inter-judge correlation of just 0.48 (Premelč et al., Frontiers in Psychology, 2019). Styling is among the least agreed-on things judges score. What would move a holder: minimalism reading as absence — a partner who experiences the clean line as no one home.

- **Expressive Solo Flair** — Reasons: syncopations, arm styling and isolations inject personality and celebrate the individual voice inside the duet — follows especially claim styling as authorship, the place the dance is theirs; holders say a duet of two voices beats a monologue with support; styling is also where dancers from other traditions, jazz, Afro-Cuban, hip hop, bring their histories visibly into the partnership. Statistic: No survey measures styling preference; the nearest measure is judging agreement: in a 2019 study, 18 judges rating the 12 best-placed couples at an international DanceSport competition agreed only moderately on the artistic side — Kendall's W = 0.49 for choreography and performance (which includes presentation and styling) and 0.45 for partnering skills, against 0.56 for technical qualities — with mean inter-judge correlation of just 0.48 (Premelč et al., Frontiers in Psychology, 2019). Styling is among the least agreed-on things judges score. What would move a holder: flair that breaks the connection's physics — styling that costs the partnership its balance or timing.

#### Playfulness & Humor

- **Earnest Romantic Focus** — Reasons: deep absorption turns three minutes on a crowded floor into a quiet private world — holders of earnest dances describe a quality of attention that is itself the compliment; romance here is a mode of seriousness, not a relationship claim; its holders are careful to say the romance belongs to the dance, beginning and ending with the song, a discipline that keeps intensity safe. Statistic: No reliable statistic found. What would move a holder: earnestness misread across the embrace — intensity one partner experiences as pressure rather than presence.

- **Cheeky Mischief & Sabotage** — Reasons: playful musical jokes, harmless hijacks and rhythmic teasing keep social dancing joyful and ego-free — Lindy's steal dances and birthday jams are built on sanctioned mischief; holders say a partnership that can laugh mid-song can survive anything the floor does; steal dances, where a new partner cuts in mid-song, institutionalise the mischief, making interruption itself a compliment the floor organises. Statistic: No reliable statistic found. What would move a holder: mischief at a partner's expense — sabotage that humiliates instead of delights ends the game.

#### Dancing to live music

- **Dancing to live music** — Reasons: a band watches the floor back — tempos breathe, solos stretch when the room is hot, and the dancers' energy feeds the musicians in a loop no recording closes; holders (folk and tango dancers above all) organize their dancing lives around live nights and call DJ floors the substitute, not the standard; live tempos vary in ways recordings never do, so live-music dancers develop an adaptability DJ-only dancers rarely need. Statistic: No survey measures dancing to live music specifically; the nearest measure is the NEA's 2022 Survey of Public Participation in the Arts, which found 42% of US adults attended a live music performance in the previous 12 months, and 32.7% of live-performance attendees did so at restaurants, bars, nightclubs or coffee shops — live music is common, and a third of its audience hears it in the rooms where social dancing happens. What would move a holder: live bands that ignore the floor — tempos for the musicians' vanity, sets with no dancer's arc.

#### Choreographed routines

- **Choreographed routines** — Reasons: a routine perfects what improvisation cannot — unison, lines, lifts rehearsed to safety, a dance that can be filmed and kept; holders describe the deep pleasure of a thing made exactly, together, over weeks; the routine also gives a partnership a shared long project, weeks of rehearsals that deepen a connection no single social dance can. Statistic: No survey measures routine affinity; the nearest measure is who makes routines: in a Canada Council for the Arts survey of 8,124 dancers, only 28% of ballroom dancers considered themselves choreographers or creators of dance routines, against 69% of ballet and contemporary/modern dancers — ballroom choreography mostly arrives from a teacher or coach, not from the dancer (Canada Council for the Arts dance survey, reported 2017). What would move a holder: routine culture eating the social floor — dancers who can perform a number but cannot improvise a song.

#### Performing

- **Performing** — Reasons: dancing for an audience re-aims the connection outward — projection, clarity, generosity to the back row — and holders describe performance as the dance's public face: recruitment, celebration, proof the art is alive; performance is also how most non-dancers first meet these dances, a showcase or a wedding demonstration recruiting the next class of beginners; its holders accept the rehearsal and nerves as the price of that public gift. Statistic: No survey measures performing preference; the nearest measure is dance-performance attendance: only 3.3% of US adults attended a live dance performance other than ballet in 2022 (NEA SPPA 2022), down from 6.3% in 2017, and 1.9% attended ballet — performing reaches a small audience, which is why the stage feels different from the social floor. What would move a holder: performance habits leaking into social dances — playing to an imaginary audience while the actual partner waits.

#### Competing

- **Competing** — Reasons: judging creates a standard the social floor refuses to supply — competitors prize the clarity: drilled technique, legible musicality, results that cannot be argued with; holders add that competition circuits (Jack-and-Jill formats especially) are also beloved social worlds in themselves; the Jack-and-Jill format, partners drawn at random, is its holders' favourite evidence that competition can reward pure social skill rather than rehearsal. Statistic: No survey measures competition preference; the nearest hard numbers are the competitive population itself: the World DanceSport Federation issued 22,800+ athlete licenses worldwide in 2026, its highest ever, while USA Dance — the US amateur body — has about 5,600 members (WDSF / USA Dance, 2026). What would move a holder: judging criteria visibly deforming the dance — floorcraft and partnership sacrificed to tricks the rubric rewards.

### 3.9 Settings & scenes

#### The weekly social

- **The weekly social** — Reasons: the regular local night is where dancing actually lives — same room, same crowd, skills and friendships compounding weekly; holders call it the scene's heartbeat and measure every fancier setting against whether it feels like home this much; the weekly social is also where a scene's norms are actually enforced, regulars modelling the asking, declining and floorcraft the map describes. Statistic: No survey measures weekly-social attendance; the nearest measure is the NEA's 2022 Survey of Public Participation in the Arts, which found 21.8% of US adults did social dancing in the previous year — the weekly social is the regular form of that activity. What would move a holder: a weekly social going stale or cliquish — the heartbeat becoming a closed shop.

#### Balls & formals

- **Balls & formals** — Reasons: dressing up is part of the pleasure — gowns, black tie, a big sprung floor and an orchestra make the dancing feel like an occasion, and holders say formality flatters everyone: posture improves with the clothes; Vienna's ball season is its holders' grand example, hundreds of formal balls in a single winter where waltzing is a civic institution; the formal floor also preserves dances, tempos and orchestras that club economics would have retired. Statistic: No survey counts ball and formal dancers; the nearest measure is the flagship formal: since 1954 the International Debutante Ball has presented 2,600 young women from 75 countries and 46 states, each ball drawing roughly 1,000 guests who dine and dance in white tie (International Debutante Ball Foundation). What would move a holder: balls priced and coded as exclusion — occasion curdling into gatekeeping.

#### Clubs

- **Clubs** — Reasons: louder, later, closer — the club floor runs on different fuel: darkness, bass, and a crowd that came to sweat; salsa and zouk club regulars describe the late set, when the tourists leave, as the real night's beginning; club floors are where new music enters social dance first, DJs testing tracks on dancers years before ballroom syllabi notice them. Statistic: No survey measures club-dancing preference; the nearest measure is the NEA's 2022 Survey of Public Participation in the Arts, which found 21.8% of US adults did social dancing, explicitly including dancing at clubs. What would move a holder: club conditions — smoke-machine haze, spilled drinks, harassment tolerated by the venue — repricing the late set.

#### Weddings

- **Weddings** — Reasons: weddings are where the general public dances — grandmothers, toddlers, one slow song with someone you love — and holders (the Wedding Guest above all) prize the wedding floor's total lack of hierarchy: nobody is good, everybody dances; the wedding floor's mixed ages, toddlers to grandparents in the same line dance, make it the most intergenerational dancing most people ever do; its DJs read a room of non-dancers for a living, a floorcraft of its own that holders respect. Statistic: No survey measures wedding-dancing preference; the nearest measure is the NEA's 2022 Survey of Public Participation in the Arts, which found 21.8% of US adults did social dancing, explicitly including dancing at weddings. What would move a holder: very little — wedding love is usually a temperament, not an argument; at most, DJ sets with no slow songs at all.

#### Dance weekends & exchanges

- **Dance weekends & exchanges** — Reasons: immersion — three days, hundreds of partners, classes all day and dances until four — compresses a year of growth into a weekend and builds the cross-city friendships that make a scene a world; holders describe exchanges as pilgrimage and reunion at once; exchanges began as deliberately low-cost, housing shared and classes optional, a travelling commons its holders still defend against festival pricing. Statistic: No survey counts dance-weekend attendance; the nearest measure is event scale: the 2023 International Lindy Hop Championships in Harlem drew an estimated 1,000 swing dancers and jazz enthusiasts over five days, while a single university Lindy exchange (PittStop, Carnegie Mellon) drew over 550 — exchanges run from a few hundred to about a thousand dancers (ILHC organizers, 2023; The Tartan, 2025). What would move a holder: exchange culture's costs — travel, money, sleep debt — outrunning the joy as life changes.

#### Group classes

- **Group classes** — Reasons: the rotating group class is the standard on-ramp — cheap, social, and self-levelling, with rotation supplying the variety no beginner could arrange alone; holders who teach call the group class the scene's true front door; the class rotation also quietly teaches asking, declining and dancing with strangers, the social floor's whole etiquette rehearsed in safety. Statistic: No survey measures group-class preference; the nearest measure is the NEA's 2012 Survey of Public Participation in the Arts, in which 16% of adults reported dance as an informal learning experience — learning, overwhelmingly, happens outside formal lessons. What would move a holder: classes that rotate without teaching — social hours wearing a lesson's clothes.

#### Private lessons

- **Private lessons** — Reasons: one expert eye on your body for an hour finds what years of group classes missed — holders describe privates as expensive, exposing and absurdly efficient, the royal road for a specific problem; a private is also where an injury, a fear or a plateau can be named honestly, away from the group class's public mirror; teachers prize the format too, since one student's body teaches them what a roomful blurs. Statistic: No survey measures private-lesson preference; the nearest hard number is price: Thumbtack's 2026 national data puts private dance lessons at $75–$100 per hour in most US cities, with a national average of about $112–$248 per lesson — the cost that makes private lessons the expensive route the reasons describe. What would move a holder: private-lesson dependency — dancing that improves in the studio and not on the floor.

#### Dancing outdoors

- **Dancing outdoors** — Reasons: bandstands, plazas and summer park milongas add sky, breeze and passers-by who stop, watch and sometimes join — holders prize outdoor dancing as the art's public square, recruitment and pleasure in one; outdoor dancing is free and visible, which makes it many cities' first argument when a scene asks for space, permits or funding; summer outdoor series are also where beginners try dancing first, the low stakes of a park lowering the door. Statistic: No survey measures dancing outdoors; the nearest measure is the NEA's 2022 Survey of Public Participation in the Arts, which found that among US adults who attended a live performance, 54.9% did so at an open-air facility such as a park, pavilion or amphitheater — outdoor performance is the most common live setting, not a rarity. What would move a holder: concrete destroying shoes and knees faster than the joy accumulates — surface is destiny outdoors.

#### Dancing at home

- **Dancing at home** — Reasons: the kitchen dance is unobserved, unjudged and always open — practice, joy and marriage maintenance in one room; holders note that more total dancing may happen at home than in every venue on this list combined, and none of it needs permission; home dancing kept scenes alive through lockdowns and winters alike, solo practice in a kitchen standing in for a closed floor. Statistic: No survey measures dancing at home among social dancers generally; the nearest measure is a 2021 survey of 276 people in dance-for-Parkinson's programs, in which 178 were using home-based dance and 70.8% wanted to keep home practice alongside in-person classes — and 94.9% reported home practice brought benefits (Bek et al., Frontiers in Neurology, 2021). A narrow population, but the only counted home-dance preference on record. What would move a holder: home dancing that replaces the floor entirely — the social animal needs its herd eventually.

#### Costume and dress

- **Part of the dance** — Reasons: the outfit is equipment and expression at once — the right shoes change what your feet can do, the gown's line completes the waltz's picture, and dressing is the ritual that starts the evening; holders say you dance differently in clothes chosen for dancing; shoes are its holders' strongest case, suede soles and a proper heel changing balance, turns and safety in ways no one calls decoration. Statistic: No survey measures costume attitudes; the nearest hard numbers are what costumes cost: new competition ballroom gowns list at $7,495–$8,695 and Latin dresses at $6,295–$6,595 (Doré Designs, prices read August 2026), men's tailsuits at $1,395 (VEdance), with competition wear overall spanning roughly $500–$10,000+ — dress is a serious investment, which is why it reads as part of the dance, not decoration. What would move a holder: costume costs becoming a barrier that keeps the floor poorer and emptier.

- **Irrelevant** — Reasons: dance is the body — connection, rhythm and weight do not inspect your clothes, and holders point to great dancers in jeans at every social as the standing proof; dress codes mostly police belonging, not dancing; its holders are equally firm that a dancer's welcome should never wait on a wardrobe, since scenes shrink when dress becomes a door price. Statistic: No survey measures costume attitudes; the nearest hard numbers are what costumes cost: new competition ballroom gowns list at $7,495–$8,695 and Latin dresses at $6,295–$6,595 (Doré Designs, prices read August 2026), men's tailsuits at $1,395 (VEdance), with competition wear overall spanning roughly $500–$10,000+ — dress is a serious investment, which is why it reads as part of the dance, not decoration. What would move a holder: one practical exception at a time — shoes first — until the position becomes "mostly irrelevant, except the equipment."

- **Identity** — Reasons: what you wear announces your scene — vintage for Lindy, black for tango, boots for country — and holders treat dress as a flag of belonging and respect for the room's culture; the badge also helps strangers find their people; dress also carries practical information, a vintage silhouette or a tango slit telling the room which dances to offer before a word is spoken. Statistic: No survey measures costume attitudes; the nearest hard numbers are what costumes cost: new competition ballroom gowns list at $7,495–$8,695 and Latin dresses at $6,295–$6,595 (Doré Designs, prices read August 2026), men's tailsuits at $1,395 (VEdance), with competition wear overall spanning roughly $500–$10,000+ — dress is a serious investment, which is why it reads as part of the dance, not decoration. What would move a holder: badges hardening into uniforms that exclude the curious newcomer the scene needs.

## 4. Archetype research

All 10 samples in the skin have kind "archetype". Archetype ids covered in this section, in skin order: the-waltz-romantic, the-lindy-hopper, the-tango-purist, the-salsa-regular, the-switch, the-competition-dancer, the-wedding-guest, the-wallflower, the-lyrical-fusionist, the-country-folk-dancer. Ratings in the skin are affinities per practice — per direction (lead/follow, ask/be asked, dip/be dipped, lift/be lifted) where a practice is directional, per pole on multi-pole topics — and the receptivity and intensity discussed below follow the contract in §1, described in words, not re-rated here.

### The Waltz Romantic — `the-waltz-romantic.svg`
Lives for the turning dances and a partner who stays the whole song. Why: it holds the §3 waltz-family reasons — rotation as flight, buoyant lifted posture, slow-and-spacious tempo, earnest romantic focus (§3, Waltz; Viennese Waltz; Country Waltz; Grounding & Posture; Playfulness & Humor). Receptive to: foxtrot's glide and tango vals (tango's own waltz), and to one regular partner, since its dances are built for staying (§3, One regular partner). Closed to: fast driving tempos and cheeky sabotage, which break the sustained spell its dancing exists to create (§3, Preferred tempo). Emblem: images/emblems/the-waltz-romantic.svg

### Savoy-Tradition Lindy Hopper & Swing Improviser — `the-lindy-hopper.svg`
Grounds partner dance in the African-American vernacular jazz tradition of the Savoy Ballroom: rhythmic pulse, call-and-response musicality, playful improvisation and the jam circle's energy — Frankie Manning, the dance's Ambassador, carried it from the Savoy to the world, and Stearns' *Jazz Dance* tells its story. Why: it holds the §3 Lindy reasons — improvisation inside partnership, rooted cultural lineage, jam-circle floorcraft, live music, off-beat play (§3, Lindy Hop; Tradition vs. Fusion; Floorcraft form; Rhythmic Anchor). Receptive to: Charleston and Balboa as family, blues as the late-night sibling, and aerials in their proper jam-circle home (§3, Lifts & aerials). Closed to: syllabus-polished swing with the improvisation removed, and fusion that drops the lineage's credit (§3, Tradition vs. Fusion). Emblem: images/emblems/the-lindy-hopper.svg

### Milonguero / Argentine Tango Close-Embrace Traditionalist — `the-tango-purist.svg`
Upholds the traditional Buenos Aires milonga codes: cabeceo invitation, tandas, strict counter-clockwise ronda, and intimate chest-to-chest walking to the Golden Age orchestras — Thompson's *Tango: The Art History of Love* and Denniston's *The Meaning of Tango* codify the estilo milonguero; tango was inscribed by UNESCO in 2009. Why: it holds the §3 tango reasons in their strictest form — close chest-to-chest embrace, full tandas, cabeceo, ronda, feather-light-to-grounded walking connection, inward kinesthetic focus (§3, Argentine Tango; Dancing a full tanda; The cabeceo; Embrace Distance; Eye Contact & Gaze). Receptive to: milonga and vals as the night's other musics, practicas as the laboratory, and partners who honour the codes (§3, Practicas). Closed to: teaching on the floor at a milonga, mid-tanda exits, and fusion vocabulary in the ronda (§3, Teaching on the floor). Emblem: images/emblems/the-tango-purist.svg

### The Salsa Regular — `the-salsa-regular.svg`
Every Friday, same club, everybody knows the rotation. Why: it holds the §3 club-Latin reasons — salsa's speed and turns, bachata's breather, merengue's room-wide welcome, the club setting itself, asking and rotating as the night's social machinery (§3, Salsa; Bachata; Merengue; Clubs; Rotating partners). Receptive to: strangers (the rotation demands them), shines, and live bands when the club books them (§3, Dancing with strangers; Solo shine). Closed to: sitting out — the Regular's night is measured in dances, not chairs (§3, Sitting out & watching). Emblem: images/emblems/the-salsa-regular.svg

### The Switch — `the-switch.svg`
Leads, follows, and trades mid-song just to watch your face. Why: it holds the §3 switch reasons in full — the Switch partnering pole, frequent role switching in Role Dialogue, co-created conversation, and the playfulness positions that make trading a game (§3, Partnering role; Role Dialogue; Playfulness & Humor). Receptive to: fusion floors and any scene where switching is legible (WCS, Lindy, blues), and to partners game for the trade (§3, Tradition vs. Fusion). Closed to: crisp single-role direction as an evening's whole grammar, and scenes where switching is read as disruption (§3, Role Dialogue). Emblem: images/emblems/the-switch.svg

### The Competition Dancer — `the-competition-dancer.svg`
Drills, mirrors, and a shelf that needs dusting. Why: it holds the §3 competition reasons — competing and choreographed routines as goods in themselves, drilling as the route to improvement, private lessons, clean minimalist lines for legibility, costume as part of the dance (§3, Competing; Choreographed routines; Practice and drilling; Styling & Embellishment; Costume and dress). Receptive to: performing, balls and formals, and any partner who drills (§3, Performing; Balls & formals). Closed to: pure social improvisation as a standard — its whole craft is making the dance repeatable and judgeable (§3, Improvising). Emblem: images/emblems/the-competition-dancer.svg

### The Wedding Guest — `the-wedding-guest.svg`
Dances exactly four times a year, all of them at receptions. Why: it holds the §3 slow-dancing and weddings reasons — no syllabus, no hierarchy, one slow song with someone you love — plus sitting out happily and dancing with whoever asks (§3, Slow dancing; Weddings; Dancing with strangers). Receptive to: merengue and line dancing, the forms a DJ can teach a room in ninety seconds (§3, Merengue; Line Dancing). Closed to: everything with a technique barrier — practicas, drilling, competition — not from dislike but because its dancing life has no room or need for them (§3, Practice and drilling). Emblem: images/emblems/the-wedding-guest.svg

### The Wallflower — `the-wallflower.svg`
Knows every song by heart. Has been asked twice, and remembers both. Why: it holds the §3 sitting-out reasons in their purest form — watching as participation, musicality absorbed from the chairs, inward kinesthetic focus, and the be-asked side of Asking someone to dance rated as the door it waits at (§3, Sitting out & watching; Musicality; Asking someone to dance). Receptive to: the cabeceo's mercy (invitation without public refusal), dancing with beginners' kindness in reverse — an expert who asks gently (§3, The cabeceo; Dancing with experts). Closed to: asking — the ask side is its cliff edge — and to jam circles, where the middle is the last place it wants to be (§3, Floorcraft form). Emblem: images/emblems/the-wallflower.svg

### The Lyrical Fusionist — `the-lyrical-fusionist.svg`
Drawn to elastic connection, sweeping body movement, and blending vocabularies to express modern, emotional tracks. Why: it holds the §3 fusion reasons — borderless hybrid fusion, elastic conversational embrace, lyrical melody anchoring, expressive solo flair, co-created conversation (§3, Tradition vs. Fusion; Embrace Distance; Rhythmic Anchor; Role Dialogue). Receptive to: zouk and blues (its parent vocabularies), switch partners, and live or lyrical DJ sets (§3, Brazilian Zouk; Blues Dancing). Closed to: rooted-lineage purism applied as prohibition, and crisp syllabus direction that leaves the melody unexpressed (§3, Tradition vs. Fusion). Emblem: images/emblems/the-lyrical-fusionist.svg

### The Country & Folk Floor Dancer — `the-country-folk-dancer.svg`
Lives for live fiddles, callers and a hardwood floor full of neighbours — Texas Two-Step, Country Waltz, contra lines, square sets, polka and Louisiana Zydeco — valuing honest weight in a swing, rotating through every partner in the hall, welcoming first-timers in the walk-through, and keeping the counter-clockwise line of dance flowing. Why: it holds the §3 country-and-folk reasons wholesale — live music, rotation, beginner-welcome, ronda floorcraft, on-beat pocket, grounded downward pulse (§3, Two-Step; Contra Dancing; Dancing to live music; Rotating partners; Dancing with beginners; Grounding & Posture). Receptive to: line dancing and weddings (its cousins), group classes with callers, and dancing outdoors at the fair (§3, Line Dancing; Dancing outdoors). Closed to: club scenes and competition formats, whose hours, volumes and hierarchies invert its values (§3, Clubs; Competing). Emblem: images/emblems/the-country-folk-dancer.svg

## 5. Gap analysis

**Positions with no archetype.** The map's practices are wider than its 10 archetypes. No archetype primarily embodies: the ballroom syllabus dancer as such (the Waltz Romantic covers the turning dances romantically, the Competition Dancer covers judged ballroom, but the social ballroom regular has no persona); the West Coast Swing slot dancer; the zouk/kizomba close-club dancer (the Fusionist neighbours them); the practica-first learner; or the DJ-floor salsa dancer distinct from the club regular's band nights. The folk, tango, Lindy and wedding worlds are well covered; the ballroom and WCS worlds are the gaps.

**Thin topics.** Dance is an action skin of mostly single-position practices: 71 of its 86 topics carry one position (a single affinity, or a directional practice rated lead/follow, ask/be asked, dip/be dipped, lift/be lifted), so the indaba can list backing for each (done in §3) but disagreement appears between practices and profiles, not between poles inside a topic. Six switchbox topics (Tone & Resistance, Grounding & Posture, Feedback on the Floor, Tradition vs. Fusion, Styling & Embellishment, Playfulness & Humor) cross two independent axes: poles are not opposites, both-negative is the status quo, and §3 treats them so. Directional topics are covered in the directions the JSON gives; direction is never averaged.

**Skin-JSON problems (reported, not fixed).** (1) Twenty topics have an empty `question` field but a hovertip issue — §2 includes the recovered question for each (see §5.1), taken verbatim from that topic's hovertip issue; the skin JSON itself is unchanged. (2) A further 51 topics have an empty `question` field and **no hovertip at all** (including Close embrace, Open hold, all twelve ballroom dances, and most dances and settings) — there is no issue text to recover for them; §2's rationale for those topics rests on the topic name, its category and subcategory, and its give/receive labels only. This is the skin's largest documentation gap. (3) Category ids skip xdac03 (Ballroom is xdac02, Swing & blues is xdac04) — reported as found; ids are permanent and are not renumbered here. (4) Several recovered "issues" are descriptions rather than questions (Solo shine, The cabeceo, Practicas, Floorcraft, Musicality, Preferred tempo, Dips) — they are quoted verbatim in §5.1 as instructed by the recovery rule, not rewritten into questions. (5) The Scribe template's `rules` and `rigor` fields are empty in the JSON (genre: story) — the Scribe's behaviour for this skin is carried by its opening line alone; reported, not fixed.

**Deliberately left out of this research.** Dance pedagogy beyond the floor's own learning topics; dance history beyond what archetype `about` texts and §3 reasons actually use; competitive rules and syllabi (DanceSport figures, WDSF regulations), which the skin rates as affinity, not as technique; and any statistic not listed in §6 — where §3 could not ground a number in a source the author could name with confidence, it says so rather than estimating.

### 5.1 Recovered question fields

The skin's `question` field is empty for the twenty topics below. Each recovered question is the topic's own hovertip `issue` text, verbatim — recovered, not invented — and is also quoted in §2 at the topic.

- **Embrace Distance** (xda0074) — “How close and continuous should torso contact be during a dance?”
- **Tone & Resistance** (xda0075) — “Should connection feel near-weightless, or carry clear, springy athletic tone?”
- **Grounding & Posture** (xda0077) — “Does movement feel best rooted down into the floor or lifted lightly through the spine?”
- **Eye Contact & Gaze** (xda0078) — “How much visual engagement feels natural versus overwhelming during a song?”
- **Solo shine** (xda0004) — “Breaking away from the hold to improvise on your own feet.”
- **Dancing a full tanda** (xda0038) — “A tanda is a set of three or four songs danced with the same partner — tango's built-in unit of commitment. Do you stay for the whole set?”
- **The cabeceo** (xda0039) — “The cabeceo is the nod across the room that asks for a dance and answers it — a consent ritual with centuries on it, no words and no walk of shame.”
- **Practicas** (xda0040) — “The practica: tango's practice room, where steps get drilled and partners rotate without ceremony.”
- **Teaching on the floor** (xda0053) — “Correcting your partner mid-dance: mentorship to some, the social floor's cardinal sin to others.”
- **Feedback on the Floor** (xda0082) — “Should partners ever offer technique tips during a social dance, or save coaching strictly for class?”
- **Practice and drilling** (xda0086) — “How do you get better — drilling moves, dancing with people, or improvising?”
- **Floorcraft** (xda0054) — “Navigating a crowded floor without collisions — the lead's oldest duty.”
- **Dips** (xda0055) — “A dip is trust made visible: offered, asked, or never without a yes.”
- **Tradition vs. Fusion** (xda0083) — “Should dancers honor each style's distinct cultural technique and music, or freely blend movements across genres?”
- **Floorcraft form** (xda0084) — “When you dance, is the floor a circulating ronda, a jam circle, or formal lanes?”
- **Musicality** (xda0058) — “Dancing the phrasing, not just the beat — breaks, swells, and silence included.”
- **Preferred tempo** (xda0061) — “The tempo where your dancing lives.”
- **Styling & Embellishment** (xda0080) — “How much personal footwork, arm styling, and body isolation belong inside partnered movement?”
- **Playfulness & Humor** (xda0081) — “Should a dance lean toward absorbed intimacy or playful teasing and rhythmic jokes?”
- **Costume and dress** (xda0085) — “Does what you wear matter — is the costume part of the dance, irrelevant, or a badge of the scene?”

## 6. Sources

Statistics used in §3 (name + year + where to find it):
- UNESCO (2009) — ich.unesco.org, Representative List of the Intangible Cultural Heritage of Humanity — tango inscribed in 2009.
- UNESCO (2016) — ich.unesco.org, Representative List — merengue (Dominican Republic) inscribed in 2016.
- UNESCO (2019) — ich.unesco.org, Representative List — bachata music and dance (Dominican Republic) inscribed in 2019.

Grounding for reasons (traditions and texts drawn on, not statistics): the skin's own category descriptions, hovertip texts and archetype `about` texts; Robert Farris Thompson, *Tango: The Art History of Love* (2005), and Christine Denniston, *The Meaning of Tango* (2007), as cited in the tango archetype; Marshall and Jean Stearns, *Jazz Dance* (1968), and the Frankie Manning tradition as cited in the Lindy archetype; and the living etiquette traditions of the milonga (cabeceo, tanda, ronda), the contra hall (caller-led welcome and neighbour swings), and the Lindy jam circle, as stated in the skin's own topic texts. No other sources were used; no source above is cited for a statistic it did not supply.
