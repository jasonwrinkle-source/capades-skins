# Aesthcapades taxonomy data (Nole/Grok Bot independent run, 2026-12-01). Whole-cloth, blind.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving stats carry [Revision: ...].
NS = "No reliable statistic found."
KNONE = "No single key text identified; the position is held in practice (see §5)."
CATS = [
 ("cat-judge","Beauty and Judgement"),
 ("cat-art","What Art Is"),
 ("cat-culture","Taste, Class and Culture"),
 ("cat-make","Making, Machines and Authenticity"),
 ("cat-inst","Museums, Money and Heritage"),
 ("cat-exp","Criticism, Experience and Education"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_ASK,R_PHIL,R_ART,R_AH,R_MUS,R_CLASS,R_LOUNGE,R_AIW,R_COPY,R_DESIGN,R_LTM=(R("askphilosophy"),R("philosophy"),R("Art"),R("ArtHistory"),
 R("MuseumPros"),R("classicalmusic"),R("ArtistLounge"),R("aiwars"),R("COPYRIGHT"),R("Design"),R("LetsTalkMusic"))
from stats import *

# ---------- Beauty and Judgement ----------
t("cat-judge","Is Beauty Objective","Is beauty a real feature of things, a matter of how suitably placed observers respond, or simply in the eye of the beholder?",
 "This is the oldest question in aesthetics and frames every argument about taste on the map.","eye",[
 ("real","Real property (in the object)","Beauty belongs to things themselves, like proportion or harmony, and good judges detect it.",
  ["Beauty survives disagreement, as other facts do","Great works keep their power across centuries","Aesthetic terms are used like descriptions"],
  NS,"Systematic evidence that expert verdicts track nothing stable in the works.",
  "Plato, *Symposium* and *Hippias Major*; Zangwill (2001) *The Metaphysics of Beauty*."),
 ("response","Response-dependent","Beauty is what would please a suitably informed, practised and unprejudiced observer.",
  ["Explains both disagreement and correction","Ties beauty to pleasure without making it arbitrary","Fits how critics are trained"],
  NS,"A demonstration that 'ideal observers' disagree as widely as everyone else.",
  "Hume (1757) 'Of the Standard of Taste'; Kant (1790) *Critique of the Power of Judgment*, §§1–22."),
 ("beholder","In the eye of the beholder","Beauty is a projection of individual or cultural preference; there is no fact beyond what people like.",
  ["Tastes differ across people and eras","No test settles a disagreement","Claims of 'correct taste' mask power"],
  VESSEL,"Robust cross-cultural agreement on artworks that shared exposure cannot explain.",
  "Bourdieu (1979) *Distinction*; Vessel et al. (2018, *Cognition* 179, 121)."),
 ],[R_ASK,R_PHIL])
t("cat-judge","A Standard of Taste","Can expert critics' joint verdicts settle which works are better, or are aesthetic disagreements faultless?",
 "Whether some judges are better than others decides the authority of critics, juries and curators.","scale",[
 ("critics","True judges settle it","Practised, unprejudiced critics converge over time, and their joint verdict is the standard.",
  ["Experience sharpens discrimination","The test of time filters fashion","Delicacy of taste can be shown, as with Hume's wine-tasters"],
  NS,"Long-run critical consensus repeatedly reversing for reasons unconnected with the works.",
  "Hume (1757) 'Of the Standard of Taste'; Levinson (2002, *JAAC* 60, 227) 'Hume's standard of taste: the real problem'."),
 ("faultless","Faultless disagreement","When two informed people disagree about a work, neither need be wrong.",
  ["Experts disagree about many works","Taste reflects legitimate individual differences","Nothing independent checks the 'true judges'"],
  NS,"Evidence that informed disagreement shrinks to near zero with shared training.",
  "Kölbel (2004, *Proc. Aristotelian Soc.* 104, 53) 'Faultless disagreement'; Nehamas (2007) *Only a Promise of Happiness*."),
 ],[R_ASK])
t("cat-judge","Universal Beauty","Are some standards of beauty shared by all humans, or are they shaped by culture and history?",
 "Claims of universal beauty underpin global museums and 'world art'; cultural shaping underpins relativist and decolonial critiques.","sun",[
 ("universal","Shared human standards","Symmetry, landscape preferences and skilled display are valued across cultures.",
  ["Cross-cultural agreement on faces and landscapes","Art-making is found in every known society","Skill and virtuosity are admired everywhere"],
  VESSEL,"Field studies finding no cross-cultural agreement even for faces and landscapes.",
  "Dutton (2009) *The Art Instinct*; Vessel et al. (2018)."),
 ("cultural","Culturally shaped","What counts as beautiful in art is learned, local and historically changing.",
  ["Agreement collapses for artworks","Canons change with power and fashion","Training changes perception"],
  VESSEL,"Agreement on artworks across unrelated cultures with no shared exposure.",
  "Gombrich (1960) *Art and Illusion*; Baxandall (1972) *Painting and Experience in Fifteenth-Century Italy*."),
 ],[R_ASK,R_AH])
t("cat-judge","Evolution and the Origins of Art","Is the human capacity for art an evolved adaptation, or a by-product and cultural invention?",
 "Evolutionary aesthetics appears here only as a question about what art is and why it exists, not as biology.","star",[
 ("adaptation","Evolved adaptation","Art-making is an evolved capacity, shaped by sexual selection or social bonding, which explains its universality.",
  ["Art appears in every culture and very early","Costly display signals quality","Shared rhythm and image bond groups"],
  ROCK,"Evidence that art appeared suddenly and locally, with no trace of a species-wide capacity.",
  "Dutton (2009) *The Art Instinct*; Miller (2000) *The Mating Mind*; Oktaviana et al. (2026, *Nature*)."),
 ("byproduct","By-product and cultural invention","Art borrows faculties evolved for other purposes; its forms and meanings are cultural.",
  ["Pleasure in pattern is a side effect of perception","Art's forms vary too much for one adaptation","Adaptive stories are hard to test"],
  NS,"A specific art behaviour shown to raise reproductive success across societies.",
  "Pinker (1997) *How the Mind Works* ('auditory cheesecake'); Davies (2012) *The Artful Species*."),
 ],[R_ASK,R_AH])
t("cat-judge","Aesthetic Testimony","Can you know a work is beautiful from someone else's say-so, without experiencing it yourself?",
 "This decides whether reviews, rankings and expert advice can give aesthetic knowledge or only reasons to look.","book",[
 ("acquaint","You must experience it","Aesthetic judgement needs first-hand acquaintance; testimony gives at most a reason to look.",
  ["It is odd to call a film great after only reading reviews","Judgement rests on felt response","Autonomy matters in taste"],
  NS,"Testimony-based aesthetic beliefs being treated as full knowledge in ordinary practice.",
  "Wollheim (1980) *Art and Its Objects* (acquaintance principle); Hopkins (2011, *J. Philos.* 108, 138) 'How to be a pessimist about aesthetic testimony'."),
 ("testimony","Testimony can teach","Trusted critics can pass on aesthetic knowledge as experts pass on knowledge in other fields.",
  ["We rely on experts everywhere else","Critics have track records","Most of what we know about art history comes this way"],
  NS,"Evidence that people who rely on critics become systematically worse judges.",
  "Meskin (2004, *Phil. Phenomenol. Res.* 69, 65) 'Aesthetic testimony'; Robson (2012, *Phil. Compass* 7, 1) 'Aesthetic testimony'."),
 ],[R_ASK])
t("cat-judge","Disinterested Judgement","Is a judgement of beauty disinterested, or always bound up with desire, use and social position?",
 "Kant's disinterestedness founds modern aesthetics; sociological and feminist critics reject it.","seal",[
 ("disinterested","Disinterested","Judging beauty sets aside desire and use; that is what lets it claim others' agreement.",
  ["Distinguishes beauty from mere liking","Grounds a claim to shared judgement","Matches the experience of absorbed attention"],
  NS,"Evidence that aesthetic verdicts track the judge's interests rather than the work.",
  "Kant (1790) *Critique of the Power of Judgment*, §§2–5; Stolnitz (1960) *Aesthetics and Philosophy of Art Criticism*."),
 ("interested","Interested all the way down","Taste is shaped by class, gender and desire; 'disinterest' is a privilege of those who can afford it.",
  ["Distance from necessity marks class","The 'male gaze' shaped the canon","Use and beauty mix in everyday objects"],
  NS,"Judgements staying stable when the judge's social position and interests change.",
  "Bourdieu (1979) *Distinction*; Mulvey (1975, *Screen* 16(3), 6) 'Visual pleasure and narrative cinema'; Dickie (1964, *APQ* 1, 56) 'The myth of the aesthetic attitude'."),
 ],[R_ASK,R_PHIL])
t("cat-judge","Brain Science of Beauty","Can neuroscience and psychology explain aesthetic experience?",
 "Neuroaesthetics claims to find beauty in the brain; critics say it finds correlates but not what makes art good.","target",[
 ("explain","Science can explain it","Brain and behavioural research reveals the mechanisms of aesthetic pleasure and preference.",
  ["Consistent brain responses to beauty across media","Experiments reveal hidden regularities","Aesthetics should be continuous with science"],
  NS,"Repeated failure of neuroaesthetic findings to replicate or to predict judgements.",
  "Ishizu & Zeki (2011, *PLoS ONE* 6, e21852) 'Toward a brain-based theory of beauty'; Chatterjee & Vartanian (2014, *Trends Cogn. Sci.* 18, 370) 'Neuroaesthetics'."),
 ("limits","Science cannot explain it","Brain correlates tell us nothing about why a work is good or what it means.",
  ["Correlates are not reasons","Art's value depends on context a scanner cannot see","Lab stimuli are not artworks"],
  NS,"Neuroscientific findings changing how critics judge actual works.",
  "Hyman (2010) 'Art and neuroscience', in Frigg & Hunter (eds.) *Beyond Mimesis and Convention*, 245–261; Noë (2015) *Strange Tools*."),
 ],[R_ASK])

# ---------- What Art Is ----------
t("cat-art","Defining Art","What makes something a work of art: its place in the art world, its aesthetic function, or a cluster of features with no single definition?",
 "After Duchamp's readymades, definitions of art split; the answer decides what museums, funders and courts treat as art.","frame",[
 ("institutional","The art world makes it art","Something is art when the art world presents it as a candidate for appreciation.",
  ["Explains readymades and conceptual art","Matches how art status is actually conferred","Avoids tying art to beauty"],
  FOUNTAIN,"A clear case of art status conferred by the art world that no one, inside it or out, accepts.",
  "Dickie (1974) *Art and the Aesthetic*; Danto (1964, *J. Philos.* 61, 571) 'The artworld'."),
 ("aesthetic","Made for aesthetic experience","Art is made to afford aesthetic experience; that function defines it.",
  ["Captures most art across history and cultures","Explains why we value art","Excludes mere art-world politics"],
  NS,"Widely accepted art that plainly aims at no aesthetic experience at all.",
  "Beardsley (1982) 'An aesthetic definition of art'; Zangwill (2007) *Aesthetic Creation*."),
 ("cluster","No single definition","Art is a cluster concept: many features count towards art status but none is necessary.",
  ["Every proposed definition has counterexamples","Art keeps changing","Family resemblance fits usage"],
  NS,"A definition that survives the known counterexamples without ad hoc fixes.",
  "Weitz (1956, *JAAC* 15, 27) 'The role of theory in aesthetics'; Gaut (2000) 'Art as a cluster concept'."),
 ],[R_ASK,R_AH])
t("cat-art","Must Art Be Beautiful","Should art aim at beauty, or is beauty one optional value among many?",
 "Much twentieth-century art rejected beauty; the 'return of beauty' debate asks whether that was a loss.","star",[
 ("beauty","Beauty is central","Beauty is art's distinctive gift; art that abandons it loses its reason to exist.",
  ["Beauty is what draws people to art","Ugliness and shock age quickly","Beauty can carry moral and political weight"],
  NS,"Art without beauty keeping audiences and moving them across generations.",
  "Scarry (1999) *On Beauty and Being Just*; Scruton (2009) *Beauty*."),
 ("optional","Beauty is optional","Art can aim at truth, critique, shock or thought; beauty is one value among many.",
  ["Much great modern art is not beautiful","Beauty can prettify suffering","The idea, not the look, carries the work"],
  FOUNTAIN,"Audiences turning away from non-beautiful art once it is no longer new.",
  "Danto (2003) *The Abuse of Beauty*; Adorno (1970) *Aesthetic Theory*."),
 ],[R_ART,R_AH])
t("cat-art","Intention and Meaning","Does a work mean what its maker intended, what its public features support, or what audiences make of it?",
 "Every interpretation, label and review takes a side on where meaning comes from.","book",[
 ("intention","The maker's intention","A work means what its maker intended, so far as the work can bear it.",
  ["Works are acts of communication","Intention resolves ambiguity","Ignoring makers leads to anachronism"],
  NS,"A case where the known intention plainly yields a worse reading that critics rightly reject.",
  "Hirsch (1967) *Validity in Interpretation*; Carroll (2001) *Beyond Aesthetics* (modest actual intentionalism)."),
 ("text","The work itself","Meaning lies in the work's public features; intentions outside it are irrelevant.",
  ["The work is public; the mind is not","Intentions are often unknown","Great works exceed their makers"],
  NS,"Readings that depend on private intentions proving more accurate and illuminating.",
  "Wimsatt & Beardsley (1946, *Sewanee Rev.* 54, 468) 'The intentional fallacy'."),
 ("reader","The audience makes it","Meaning is made in reading, viewing or listening; each audience completes the work.",
  ["Different audiences find different meanings","Authority over meaning is a power claim","Works live on beyond their makers"],
  NS,"Audiences converging on one meaning whatever their background.",
  "Barthes (1967) 'The death of the author'; Fish (1980) *Is There a Text in This Class?*"),
 ],[R_ASK,R_AH])
t("cat-art","Form or Content","Does art's value lie in its form (colour, line, structure, sound) or in its content and context?",
 "Formalism shaped modernist criticism and remains the default in some teaching and connoisseurship.","grid",[
 ("form","Form first","What makes art good is its formal organisation; subject and context are secondary.",
  ["Form is what is distinctive to each art","Formal qualities can be pointed out and shared","Content-led criticism becomes politics"],
  NS,"Formally identical works being rightly valued very differently.",
  "Bell (1914) *Art* ('significant form'); Greenberg (1960) 'Modernist painting'."),
 ("content","Content and context first","Art's value lies in what it says and how it relates to history, society and its makers.",
  ["Indiscernible objects can be different works","Form always carries meaning","Context changes what we see"],
  NS,"Evidence that viewers value works mainly for formal features whatever they know.",
  "Danto (1981) *The Transfiguration of the Commonplace*; Walton (1970, *Phil. Rev.* 79, 334) 'Categories of art'."),
 ],[R_AH,R_ART])
t("cat-art","Skill and the Idea","Does art require the maker's skill, or can the idea alone make it art?",
 "Conceptual art, assistants and fabrication split artists and public on whether craft still matters.","hand",[
 ("skill","Skill is essential","Art needs mastery of a medium; without the maker's skill there is only a concept.",
  ["Skill is visible and can be judged","Craft traditions carry knowledge","The public rightly asks 'could my child do that?'"],
  NS,"Works with no evident skill holding attention and value over generations.",
  "Sennett (2008) *The Craftsman*; Collingwood (1938) *The Principles of Art* (the craft theory, as the view to answer)."),
 ("idea","The idea suffices","The art lies in the idea and its framing; execution can be delegated or found.",
  ["Readymades changed art","Many masters used workshops","Ideas can change how we see"],
  FOUNTAIN,"Audiences and institutions abandoning conceptual work once its novelty fades.",
  "LeWitt (1967, *Artforum* 5(10)) 'Paragraphs on conceptual art'; Goldie & Schellekens (eds., 2007) *Philosophy and Conceptual Art*."),
 ],[R_ART,R_LOUNGE])
t("cat-art","Moral Flaws in Works","Does a moral flaw in a work, such as endorsing cruelty, lower its value as art?",
 "This is the central question of art and ethics, distinct from the maker's own conduct.","scale",[
 ("moralism","Moral flaws are artistic flaws","When a work invites approval of what is wrong, it fails as art as well as morally.",
  ["A work that invites a response we cannot give fails on its own terms","Great art engages moral understanding","Critics already judge works this way"],
  NS,"Works whose moral defects plainly make them better art by moralists' own lights.",
  "Gaut (2007) *Art, Emotion and Ethics* (ethicism); Carroll (1996, *BJA* 36, 223) 'Moderate moralism'."),
 ("autonomism","Separate values","Aesthetic and moral value are independent; a morally bad work can be artistically great.",
  ["Riefenstahl's films are formally brilliant","Mixing values confuses criticism","Art should not be policed"],
  NS,"Cases where no aesthetic judgement can be made without a moral one.",
  "Anderson & Dean (1998, *BJA* 38, 150) 'Moderate autonomism'; Wilde (1891) preface to *The Picture of Dorian Gray*."),
 ("immoralism","Flaws can enrich","A work's moral flaws can make it more valuable as art by opening perspectives we would otherwise lack.",
  ["Transgression can deepen understanding","Imaginative access to wrong views is valuable","Many canonical works are morally troubling"],
  NS,"Evidence that transgressive works add no understanding beyond shock.",
  "Kieran (2003) 'Forbidden knowledge: the challenge of immoralism'; Eaton (2012, *JAAC* 70, 281) 'Robust immoralism'."),
 ],[R_ASK,R_PHIL])
t("cat-art","Expression in Instrumental Music","Does instrumental music express emotions, or is its beauty purely a matter of form?",
 "Music without words is the test case for whether art can express emotion at all.","speaker",[
 ("expresses","Music expresses emotion","Instrumental music can be sad, joyful or anxious, and listeners recognise it.",
  ["Listeners agree widely on musical emotion","Composers aim at expression","Music moves people to tears"],
  FRITZ,"Evidence that emotion labels for music are arbitrary and wholly learned.",
  "Kivy (1980) *The Corded Shell*; Davies (1994) *Musical Meaning and Expression*; Juslin & Laukka (2003, *Psychol. Bull.* 129, 770)."),
 ("pureform","Pure form","Music's beauty lies in 'tonally moving forms'; emotion is something listeners add.",
  ["Music has no objects to be sad about","Emotional labels vary between listeners","Formal analysis explains what experts value"],
  NS,"Formal analysis failing to explain why some works are valued above formally similar ones.",
  "Hanslick (1854) *On the Musically Beautiful*; Stravinsky (1936) *An Autobiography*."),
 ],[R_CLASS,R_LTM])

# ---------- Taste, Class and Culture ----------
t("cat-culture","High and Popular Art","Is there a real difference in value between 'high' art and popular art?",
 "This decides whether opera and pop, literary and genre fiction, are judged by the same standards.","star",[
 ("distinction","A real difference","High art rewards sustained attention and complexity that most popular art does not.",
  ["Some works repay a lifetime of attention","Mass production favours formula","Standards keep culture from flattening"],
  NS,"Popular works sustaining the same depth of critical attention over generations.",
  "Adorno & Horkheimer (1944) 'The culture industry'; Greenberg (1939) 'Avant-garde and kitsch'."),
 ("nodistinction","No real difference","Popular forms can be as rich as high ones; the line between them is social, not aesthetic.",
  ["Shakespeare and jazz were once popular","Pop music and television now get serious criticism","The line follows class lines"],
  NS,"Evidence that popular works systematically fail on their defenders' own criteria.",
  "Shusterman (1992) *Pragmatist Aesthetics*; Carroll (1998) *A Philosophy of Mass Art*."),
 ],[R_LTM,R_ART])
t("cat-culture","Taste and Class","Is good taste mainly a marker of class, or a real capacity for discernment?",
 "Official surveys show steep class gradients in arts attendance; the question is what they mean.","coin",[
 ("marker","A class marker","Taste is learned at home and school and used to mark social distinction.",
  ["Arts attendance tracks class and deprivation","'Legitimate' taste matches elite schooling","Taste judgements sort people"],
  CES,"Attendance gaps closing when cost and access barriers go, while differences in judgement remain.",
  "Bourdieu (1979) *Distinction*; Peterson & Kern (1996, *Am. Sociol. Rev.* 61, 900) 'Changing highbrow taste: from snob to omnivore'."),
 ("discernment","Real discernment","Some people genuinely perceive more in works, and that skill can be taught to anyone.",
  ["Training improves perception","Discernment exists in every class","Reducing taste to class is condescending"],
  NS,"Evidence that measures of discernment predict nothing beyond social background.",
  "Hume (1757) 'Of the Standard of Taste'; Sibley (1959, *Phil. Rev.* 68, 421) 'Aesthetic concepts'."),
 ],[R_ASK])
t("cat-culture","The Canon","Should the canon of great works be kept, widened to include excluded makers, or abandoned?",
 "Collections, syllabuses and exhibitions are built around canons, and their make-up is now measured.","book",[
 ("keep","Keep the canon","The canon records works that have proved their worth; it should change only slowly.",
  ["The test of time filters fashion","Shared reference points enable conversation","Rapid expansion risks lowering standards"],
  NS,"Evidence that canonical works were chosen for reasons unrelated to quality.",
  "Bloom (1994) *The Western Canon*; Kermode (1985) *Forms of Attention*."),
 ("widen","Widen the canon","The canon is valuable but partial; women, non-Western and excluded makers belong in it.",
  ["Collections are overwhelmingly male and white","Quality was overlooked, not absent","A wider canon shows more of art"],
  TOPAZ,"Newly added works failing to hold critical and public attention.",
  "Nochlin (1971, *ARTnews*) 'Why have there been no great women artists?'; Topaz et al. (2019, *PLoS ONE*)."),
 ("abandon","Abandon the canon","Ranking works into a canon is itself the problem; replace it with plural histories.",
  ["Canons encode power","No neutral standard ranks across cultures","Lists close down encounter"],
  NS,"Plural histories rebuilding a new canon in practice.",
  "Pollock (1999) *Differencing the Canon*; Guillory (1993) *Cultural Capital*."),
 ],[R_AH])
t("cat-culture","Cultural Appropriation in Art","May artists freely use the forms and symbols of other cultures, should they need credit and consent, or should some forms be off-limits?",
 "Fake Indigenous art and borrowed sacred motifs have led to official inquiries, labelling proposals and court cases.","hand",[
 ("free","Free exchange","Art has always borrowed; restricting it would freeze cultures and police imagination.",
  ["All traditions are hybrids","Borrowing spreads appreciation","Who speaks for a culture is contested"],
  NS,"Evidence that borrowing routinely displaces source communities' own artists from their markets.",
  "Young (2008) *Cultural Appropriation and the Arts*; Appiah (2006) *Cosmopolitanism*."),
 ("credit","Credit and consent","Borrowing is fine when makers credit, share benefits and seek consent where forms are owned.",
  ["Fairness to source communities","Consent and credit are workable","Collaboration makes better art"],
  PC,"Consent and credit schemes proving unworkable or unwanted by communities.",
  "Productivity Commission (2022) *Aboriginal and Torres Strait Islander Visual Arts and Crafts* study report; Matthes (2016, *Soc. Theory Pract.* 42, 343) 'Cultural appropriation without cultural essentialism?'."),
 ("protect","Protect sacred forms","Some designs and symbols belong to communities and must not be used without their authority.",
  ["Sacred forms carry law and obligation","Fakes take income from communities","Harms fall on those with least power"],
  PC,"Communities themselves choosing to open restricted forms to general use.",
  "Janke (1998) *Our Culture: Our Future*; *Milpurrurru v Indofurn* (1994) 54 FCR 240 (Federal Court of Australia)."),
 ],[R_AH,R_ART],risk=True)
t("cat-culture","Everyday Aesthetics","Do design, cooking, homes, clothing and ordinary places deserve the same aesthetic seriousness as art?",
 "Everyday aesthetics widens the field beyond galleries; critics fear it dissolves what makes art special.","drop",[
 ("everyday","Equal seriousness","Aesthetic life is mostly everyday; food, homes and streets matter as much as galleries.",
  ["Most aesthetic experience is everyday","Design shapes wellbeing","The art-centred view is narrow and Western"],
  NS,"Evidence that everyday aesthetic judgements are too thin to sustain criticism.",
  "Saito (2007) *Everyday Aesthetics*; Dewey (1934) *Art as Experience*; Okakura (1906) *The Book of Tea*."),
 ("artfirst","Art is distinctive","Art invites a special kind of attention; collapsing it into the everyday loses that.",
  ["Art is made to be attended to","Everyday pleasures are not judgements","Criticism needs a defined object"],
  NS,"Everyday objects sustaining the depth of critical attention given to art.",
  "Dowling (2010, *BJA* 50, 225) 'The aesthetics of daily life'; Kant (1790) §16 (free and dependent beauty)."),
 ],[R_DESIGN,R_ASK])
t("cat-culture","Appreciating Nature","Should we appreciate nature through scientific knowledge of it, or through free imaginative and bodily engagement?",
 "Environmental aesthetics shapes landscape protection, parks and planning.","leaf",[
 ("knowledge","Knowledge-guided","Appreciating nature properly means seeing it as what it is, informed by natural history and ecology.",
  ["Knowledge corrects picturesque bias","Bogs and swamps become beautiful when understood","Gives standards for judgement"],
  NS,"Evidence that scientific knowledge makes people less appreciative of nature.",
  "Carlson (1979, *JAAC* 37, 267) 'Appreciation and the natural environment'; Carlson (1984, *Environ. Ethics* 6, 5) 'Nature and positive aesthetics'."),
 ("engagement","Free engagement","Nature is best met through imagination, emotion and the body, not textbook knowledge.",
  ["Children and poets appreciate without science","Engagement is immersive, not detached","Imagination is not error"],
  NS,"Imaginative appreciation leading people to value spoiled landscapes as highly as intact ones.",
  "Berleant (1992) *The Aesthetics of Environment*; Brady (2003) *Aesthetics of the Natural Environment*."),
 ],[R_ASK])
t("cat-culture","Separating Art from Artist","Should a maker's conduct change how we value and engage with their work?",
 "Scandals around film-makers, musicians and painters keep this question in the news.","mask",[
 ("separate","Separate them","The work stands on its own; a maker's private wrongs do not change its value.",
  ["Many great artists behaved badly","Works outlive makers","Boycotts punish collaborators and audiences"],
  YOUGOV,"Evidence that continued engagement directly funds and enables ongoing abuse.",
  "Wilde (1891) preface to *The Picture of Dorian Gray*; Dederer (2023) *Monsters: A Fan's Dilemma*."),
 ("conduct","Conduct counts","A maker's conduct can taint the work and give reasons to stop supporting it.",
  ["Money and attention reward the maker","Some works express the maker's wrongs","Celebration harms victims"],
  YOUGOV,"Withdrawal of support being shown to harm victims or to change nothing.",
  "Dederer (2023) *Monsters* (the case for counting conduct); Bartel (2019) 'Ordinary monsters: ethical criticism and the lives of artists'."),
 ],[R_ART,R_LTM])

# ---------- Making, Machines and Authenticity ----------
t("cat-make","Can AI Make Art","Can images, music and text produced by generative AI be art?",
 "Generative AI has won prizes and sold at auction, and the public is split almost evenly.","robot",[
 ("yesart","Yes, it can be art","AI outputs can be art, whether credited to the system, the user or both.",
  ["Art status does not depend on the medium","Photography faced the same objection","Audiences respond to the outputs"],
  IPSOS,"Audiences consistently rejecting AI work once they know where it came from.",
  "Mazzone & Elgammal (2019, *Arts* 8, 26) 'Art, creativity, and the potential of artificial intelligence'."),
 ("notart","No, it is not art","Without intention, experience or a life behind it, AI output is not art.",
  ["Art expresses a mind","AI recombines others' work","Art is communication between people"],
  IPSOS,"AI systems shown to have intentions or experiences relevant to their outputs.",
  "Chiang (2024, *The New Yorker*, 31 Aug) 'Why A.I. isn't going to make art'."),
 ("human","Art when a human directs it","AI-assisted work is art when a human makes enough of the creative choices.",
  ["Tools have always shaped art","Human selection and editing are creative","Fits copyright practice"],
  THALER,"A clear line between directed and undirected AI work proving impossible to draw.",
  "US Copyright Office (2025) *Copyright and Artificial Intelligence, Part 2: Copyrightability*."),
 ],[R_AIW,R_ART])
t("cat-make","AI Training on Artworks","Should training AI on artworks require the artists' licence, be allowed as fair use, or be allowed unless artists opt out?",
 "This is the live copyright question for visual artists, writers and musicians; governments and courts are divided.","lock",[
 ("licence","Licence and consent","Training on artists' work without permission and payment is copying for profit.",
  ["Models compete with the artists they learned from","Licensing markets already exist","Consent is basic fairness"],
  UKAI+" "+USCO3,"Evidence that licensing regimes deliver negligible income to individual artists while blocking research.",
  "US Copyright Office (2025) *Part 3: Generative AI Training* (pre-publication); UK Government (2026) *Report on Copyright and Artificial Intelligence*."),
 ("fairuse","Fair use or exception","Learning patterns from works is not copying expression, so training should be permitted.",
  ["Humans learn from others' works","Models do not store the images","Restrictions would hand AI to the largest firms"],
  GETTY,"Courts finding that models routinely reproduce substantial parts of their training works.",
  "*Bartz v. Anthropic*, order on fair use (N.D. Cal., 23 June 2025); *Getty Images v Stability AI* [2025] EWHC 2863 (Ch)."),
 ("optout","Allowed unless opted out","Training should be allowed by default, with a machine-readable right for artists to reserve their work.",
  ["Balances innovation and control","Already EU law","Workable at web scale"],
  EUAI,"Opt-outs proving widely ignored or too burdensome for individual artists.",
  "Directive (EU) 2019/790, Art. 4; Regulation (EU) 2024/1689 (AI Act), Art. 53."),
 ],[R_COPY,R_AIW,R_LOUNGE],risk=True)
t("cat-make","Authorship of AI-Assisted Works","Should works generated mainly by AI be protected by copyright?",
 "The US requires a human author; some other jurisdictions have protected AI-assisted images.","seal",[
 ("humanonly","Human authorship required","Copyright rewards human creativity; machine output without human creative control is not protected.",
  ["Copyright exists to encourage human creators","Prompts are ideas, not expression","Protection would flood the register"],
  THALER,"AI tools giving users fine control over every expressive detail.",
  "*Thaler v. Perlmutter*, 130 F.4th 1039 (D.C. Cir. 2025); US Copyright Office (2025) Part 2 report."),
 ("protect","Protect AI-assisted output","People who use AI to make work deserve protection for it, as photographers do.",
  ["Prompting and selection take skill","Investment needs protection","Photography was once denied too"],
  NS,"Evidence that protecting AI output reduces human creative work.",
  "*Li v. Liu* (Beijing Internet Court, 2023), copyright in an AI-assisted image; UK Copyright, Designs and Patents Act 1988, s. 9(3) (computer-generated works)."),
 ],[R_COPY])
t("cat-make","Forgery and Value","If a forgery is visually indistinguishable from the original, is it worth less as art?",
 "Forgeries test whether value lies in what we see or in a work's history and making.","eye",[
 ("lessvalue","Origin matters","A forgery is worth less as art, because art is an achievement by a particular maker at a particular time.",
  ["Art is a performance, not just an appearance","Knowing the origin changes what we see","Deception corrupts appreciation"],
  NS,"Experts unable, even in principle, to name any aesthetic difference that origin makes.",
  "Goodman (1968) *Languages of Art*, ch. 3; Dutton (1979, *BJA* 19, 302) 'Artistic crimes'."),
 ("equal","Appearance is what counts","If no one can see a difference, the aesthetic value is the same; the rest is market and snobbery.",
  ["The pleasure in looking is the same","Van Meegeren fooled the experts","'Aura' is a market fiction"],
  NS,"Viewers' experience consistently changing when they learn a work's origin.",
  "Lessing (1965, *JAAC* 23, 461) 'What is wrong with a forgery?'."),
 ],[R_AH,R_ART])
t("cat-make","Historically Informed Performance","Should early music be performed as it was in its own time, or freely reinterpreted with modern means?",
 "The period-instrument movement transformed classical performance and still divides musicians.","speaker",[
 ("period","Historically informed","Performing with period instruments and practices reveals the music as its composers knew it.",
  ["Restores lost sounds and tempos","Respects the composer's world","Has revitalised the repertoire"],
  NS,"Evidence that historical reconstruction is too uncertain to guide performance.",
  "Dolmetsch (1915) *The Interpretation of the Music of the XVII and XVIII Centuries*; Butt (2002) *Playing with History*."),
 ("modern","Modern interpretation","Each age should perform old music in its own voice; 'authenticity' is itself a modern style.",
  ["We cannot hear with old ears","Great music survives new means","'Authentic' performance reflects modern taste"],
  NS,"Audiences consistently preferring historical performance once they know both.",
  "Taruskin (1995) *Text and Act*; Kivy (1995) *Authenticities*."),
 ],[R_CLASS])
t("cat-make","Restoration and Patina","Should damaged or aged works be restored to their original look, or conserved as they have come down to us?",
 "Cleaning the Sistine Chapel and rebuilding Notre-Dame's spire made restoration a public argument.","drop",[
 ("restore","Recover the original","Restoration should recover the work as its maker meant it to be seen.",
  ["Dirt and varnish distort colour and form","Makers intended a fresh appearance","Modern science allows accurate recovery"],
  NOTRE,"Restorations repeatedly shown to have removed original material.",
  "Viollet-le-Duc (1866) 'Restauration', *Dictionnaire raisonné de l'architecture française*, vol. 8."),
 ("patina","Respect age and history","Age and history are part of the work; intervene minimally and reversibly.",
  ["Patina is part of the object's life","Restorers guess and remove evidence","Minimal intervention is professional ethics"],
  NS,"Evidence that minimal intervention leads to faster loss of the works it protects.",
  "Ruskin (1849) *The Seven Lamps of Architecture*, 'The Lamp of Memory'; Brandi (1963) *Teoria del restauro*; Venice Charter (1964)."),
 ],[R_AH,R_MUS])
t("cat-make","Digital Originals","Can a digital file, certified by a token or edition, be an original artwork in the way a painting is?",
 "Digital editions and NFTs promised scarce digital originals; the boom collapsed but the question remains.","chip",[
 ("token","Digital originals are real","Certified digital editions are originals; scarcity and provenance can be digital.",
  ["Prints and photographs are already editions","Provenance can be recorded publicly","Digital artists deserve a market"],
  NS,"Collectors and institutions abandoning digital editions as originals.",
  "Beeple, *Everydays: The First 5000 Days* (2021) as the reference case; Quaranta (2022) *Surfing with Satoshi*."),
 ("copy","Only copies","A file is identical to its copies; a token is a receipt, not an artwork.",
  ["Every copy is the same file","Tokens can point to vanished files","The boom was speculation"],
  NS,"Digital editions holding value and critical standing over decades.",
  "Benjamin (1935) 'The work of art in the age of mechanical reproduction'; Goodman (1968) *Languages of Art* (autographic and allographic arts)."),
 ],[R_ART])

# ---------- Museums, Money and Heritage ----------
t("cat-inst","Restitution of Colonial-Era Collections","Should museums return objects taken in colonial contexts, keep them as world heritage, or share them through partnerships and loans?",
 "Restitution is now law in some countries and barred by statute in others; positions are given in official sources' own words.","column",[
 ("return","Return them","Objects taken by force or under colonial duress should go back to the peoples they were taken from.",
  ["Looted objects were never fairly acquired","Heritage is part of identity and memory","Return repairs relationships"],
  SARR,"Returned objects being lost or made inaccessible in ways that harm their source communities.",
  "Sarr & Savoy (2018) *The Restitution of African Cultural Heritage*; Germany–Nigeria Joint Declaration (1 July 2022); French restitution framework law (May 2026)."),
 ("retain","Keep as world heritage","Great museums hold world heritage in trust for everyone and should keep their collections.",
  ["Universal museums serve all nations","Legal titles and statutes bind trustees","Comparison across cultures needs encyclopaedic collections"],
  BM,"Statutes changing and governments asking their museums to return objects.",
  "*Declaration on the Importance and Value of Universal Museums* (2002): museums 'serve not just the citizens of one nation but the people of every nation'; British Museum Act 1963."),
 ("partner","Share and partner","Shared ownership, long-term loans and joint research can meet claims without emptying museums.",
  ["Practical where laws bar transfer","Builds lasting co-operation","Lets objects be seen in more places"],
  BENIN,"Source communities rejecting loans of their own objects as inadequate.",
  "Smithsonian Institution ethical-returns policy (April 2022); UK Parliament written answer HL4863 (20 November 2026)."),
 ],[R_MUS,R_AH],risk=True)
t("cat-inst","Free Museum Admission","Should national museums be free to enter?",
 "England's national museums have been free since 2001, while most great museums elsewhere charge.","column",[
 ("free","Free entry","Public collections belong to the public; free entry widens access and encourages repeat visits.",
  ["Visits rose sharply after charges ended","Collections are publicly owned","Cost deters poorer visitors"],
  FREE,"Free entry producing no change in who visits, only in how often the same people come.",
  "DCMS (2011) 'Ten years of free museums'."),
 ("charge","Charge entry","Charges fund conservation and programmes; visitors who can pay should.",
  ["Free entry mostly subsidises the better-off","Charges fund care of collections","Concessions can protect access"],
  CES,"Evidence that charging cuts visits by poorer people even with concessions.",
  KNONE),
 ],[R_MUS])
t("cat-inst","Public Arts Funding","Should governments fund the arts, or leave them to markets and philanthropy?",
 "Public arts budgets face repeated proposals for cuts and abolition, and the case for them is contested.","coin",[
 ("public","Public funding","The arts are a public good that markets under-supply; public money keeps them open to all.",
  ["Markets under-fund risky and non-commercial work","Culture benefits non-attenders too","Public funding spreads access across regions"],
  NEA,"Evidence that public funding mostly subsidises audiences who would pay anyway.",
  "Baumol & Bowen (1966) *Performing Arts: The Economic Dilemma*; Keynes (1945) 'The Arts Council: its policy and hopes' (BBC broadcast, *The Listener*)."),
 ("market","Markets and philanthropy","Art thrives on audiences and patrons; state funding brings politics and dependency.",
  ["Governments should not pick art","Philanthropy is more flexible","Popular demand keeps art relevant"],
  NS,"Commercial and philanthropic money failing to replace cut public funding.",
  "Cowen (2006) *Good and Plenty*; Banfield (1984) *The Democratic Muse*."),
 ],[R_MUS,R_ART])
t("cat-inst","Excellence or Access","Should arts funders put artistic excellence first, or broad participation and reach across places?",
 "Funders' strategies swing between these priorities, with large effects on who gets money.","target",[
 ("excellence","Excellence first","Funding should back the best work and artists; access follows great art.",
  ["Excellence is what makes art worth sharing","Spreading money thinly weakens everything","Audiences want the best"],
  ACE,"Excellence-led funding repeatedly concentrating money in a few places for the same audiences.",
  "Arts Council England (2010) *Achieving Great Art for Everyone*; McMaster (2008) *Supporting Excellence in the Arts* (DCMS)."),
 ("access","Access and reach first","Funding should reach everybody, everywhere, including everyday creativity.",
  ["Arts attendance is unequal by class and place","Public money should serve the whole public","Excellence exists outside the usual institutions"],
  CES,"Access-led funding failing to change who takes part.",
  "Arts Council England (2020) *Let's Create*; Arts Council England (2026) *Strategic Framework*."),
 ],[R_MUS])
t("cat-inst","Price and Artistic Value","Does the market price of art track its artistic value?",
 "Record prices make headlines; the question is whether the market measures anything aesthetic.","coin",[
 ("tracks","Price tracks value","Over time, prices reflect the informed judgement of collectors, dealers and institutions.",
  ["Markets aggregate expert judgement","Museum-quality works command the highest prices","Prices are public signals"],
  AMR,"Long-run evidence that prices diverge persistently from critical and museum judgement.",
  "Galenson (2006) *Old Masters and Young Geniuses*; Velthuis (2005) *Talking Prices*."),
 ("diverges","Price diverges from value","Prices reflect wealth, fashion, scarcity and speculation, not artistic merit.",
  ["Prices swing with interest rates and tariffs","A few buyers set records","Many great works never reach the market"],
  AMR,"Prices consistently predicting later critical and museum standing.",
  "Thompson (2008) *The $12 Million Stuffed Shark*; Bourdieu (1992) *The Rules of Art*."),
 ],[R_ART])
t("cat-inst","Corporate Sponsorship of Museums","Should museums accept sponsorship from companies whose business many consider harmful, such as fossil fuels?",
 "Protests have ended some sponsorships, while other museums have signed new deals.","shield",[
 ("accept","Accept with safeguards","Sponsorship funds public programmes, and safeguards protect curatorial independence.",
  ["Public funding does not cover costs","Sponsors gain little real influence","Refusing money cuts programmes"],
  BP,"Evidence that sponsors shape exhibitions or silence criticism.",
  KNONE),
 ("refuse","Refuse harmful sponsors","Taking money from harmful industries lends them a legitimacy museums should not give.",
  ["Sponsorship launders reputations","Museums have ethical duties","Artists and staff object"],
  BP,"Museums that refuse such money having to cut public programmes.",
  "Evans (2015) *Artwash: Big Oil and the Arts*; ICOM *Code of Ethics for Museums* (2004)."),
 ],[R_MUS])
t("cat-inst","Censorship and Withdrawal of Art","When art offends, should institutions keep showing it, withdraw it, or keep it with context and dialogue?",
 "Governments, sponsors and campaigners all press museums and theatres to remove work; positions are given in official sources' own words.","warning",[
 ("keep","Keep showing it","Artistic freedom means art that offends stays on view; removal is censorship.",
  ["Art challenges power","The public should judge for itself","Removal sets precedents"],
  UNSR,"Evidence that showing a specific work caused serious, foreseeable harm to identifiable people.",
  "UN Special Rapporteur in the field of cultural rights (2013) A/HRC/23/34; ICCPR Art. 19."),
 ("withdraw","Withdraw harmful work","Institutions may withdraw work that harms communities or crosses limits set by law or their mission.",
  ["Public institutions answer to the public","Some images wound real people","Freedom of expression has legal limits"],
  EO,"Withdrawals being used mainly against minority and dissenting artists.",
  "ICCPR Arts. 19(3) and 20; US Executive Order 14253 (2025) as a government example; *NEA v. Finley*, 524 U.S. 569 (1998)."),
 ("context","Keep with context","Contested work should stay, with interpretation, consultation and space for response.",
  ["Context lets people judge","Consultation builds trust","Both removal and silence fail"],
  NS,"Contextualisation failing to reduce harm or conflict.",
  "ICOM museum definition (2022): museums 'operate and communicate ethically, professionally and with the participation of communities'."),
 ],[R_MUS,R_ART],risk=True)

# ---------- Criticism, Experience and Education ----------
t("cat-exp","What Critics Are For","Should critics deliver verdicts on whether works are good, or describe and interpret them?",
 "Criticism is shrinking in newspapers and growing online, and what it is for is unsettled.","book",[
 ("evaluate","Evaluate","The critic's job is to judge, with reasons; evaluation is what readers need.",
  ["Readers want to know what is worth their time","Reasons can be shared and tested","Interpretation without judgement is evasive"],
  NS,"Evidence that readers ignore verdicts and value only interpretation.",
  "Carroll (2009) *On Criticism*; Eliot (1923) 'The function of criticism'."),
 ("interpret","Interpret","The critic's job is to illuminate works so readers can judge for themselves.",
  ["Verdicts close down response","Understanding matters more than ranking","Taste differs legitimately"],
  NS,"Evidence that interpretation-only criticism leaves readers less able to choose and judge.",
  "Sontag (1966) *Against Interpretation*; Baxandall (1985) *Patterns of Intention*."),
 ],[R_ART,R_LTM])
t("cat-exp","Critics or Crowds","Are aggregated audience ratings a better guide to art than professional critics?",
 "Star ratings, streaming counts and review aggregators now rival critics' influence.","chart",[
 ("experts","Trust the critics","Practised critics see more and resist hype; crowds reward the familiar.",
  ["Experience improves judgement","Crowds follow marketing","Critics champion difficult work early"],
  NS,"Critics' verdicts predicting long-run standing no better than audience ratings.",
  "Hume (1757) 'Of the Standard of Taste'; Holbrook (1999, *J. Consumer Res.* 26, 144) 'Popular appeal versus expert judgments of motion pictures'."),
 ("crowds","Trust the crowds","Many independent opinions beat a few gatekeepers with their own tastes.",
  ["Aggregates cancel individual bias","Critics have class and coterie tastes","Audiences are art's audience"],
  NS,"Aggregated ratings proving easy to manipulate or dominated by marketing.",
  "Surowiecki (2004) *The Wisdom of Crowds*."),
 ],[R_LTM])
t("cat-exp","Arts in the School Curriculum","Should the arts be a core part of every pupil's schooling, or a specialism for those who choose it after the basics?",
 "Arts entries have fallen steeply in England's schools, and curriculum reform is now reversing course.","school",[
 ("core","Core for every pupil","Every child should study the arts throughout school, as part of a full education.",
  ["Arts develop capacities no other subject does","Without it access depends on family wealth","Creative industries need skills"],
  CLA,"Evidence that compulsory arts study crowds out learning without lasting benefit.",
  "Eisner (2002) *The Arts and the Creation of Mind*; Curriculum and Assessment Review (2025) final report."),
 ("specialism","Specialism after the basics","After a foundation, the arts are best pursued in depth by those who choose them.",
  ["Deep training needs committed students","Curriculum time is limited","Forced study breeds dislike"],
  NS,"Evidence that optional arts study shrinks to a privileged few.",
  "Department for Education (2010) *The Importance of Teaching* (the white paper introducing the EBacc)."),
 ],[R_ART])
t("cat-exp","Does Art Make Us Better","Does engaging with art make people morally or socially better?",
 "Claims that the arts build empathy and health justify funding, but the evidence is mixed.","hand",[
 ("improves","Art improves us","Art trains imagination, empathy and judgement and contributes to health and wellbeing.",
  ["Fiction lets us inhabit other lives","Arts participation is linked to health","Moral understanding grows through art"],
  WHO,"Large, well-controlled studies finding no effect of arts engagement on empathy or prosocial behaviour.",
  "Nussbaum (1990) *Love's Knowledge*; Fancourt & Finn (2019) WHO Europe Health Evidence Network Synthesis Report 67."),
 ("noeffect","No reliable effect","Art is valuable in itself, but there is no good evidence that it makes people better.",
  ["Cultured people have done terrible things","Empathy findings fail to replicate","Instrumental claims distort art"],
  KIDD,"Robust replications showing that arts engagement causes lasting moral or social gains.",
  "Carey (2005) *What Good Are the Arts?*; Panero et al. (2016, *J. Pers. Soc. Psychol.* 111(5), e46)."),
 ],[R_ASK])
t("cat-exp","Intrinsic or Instrumental Value","Should the arts be valued and defended for their own sake, or for their health, economic and social benefits?",
 "Funding cases increasingly rest on wellbeing and growth; many artists say this misses the point.","gear",[
 ("intrinsic","For its own sake","Art's value lies in the experience and meaning it offers, not in its side effects.",
  ["Instrumental cases can be refuted","Art is an end in itself","Measurement distorts practice"],
  NS,"Funding cases built on intrinsic value consistently losing public support.",
  "Belfiore & Bennett (2008) *The Social Impact of the Arts*; Crossick & Kaszynska (2016) *Understanding the Value of Arts and Culture* (AHRC Cultural Value Project)."),
 ("instrumental","For its benefits","The arts deserve support because they improve health, education, places and economies.",
  ["Benefits can be measured","Funders need evidence","Social prescribing uses the arts"],
  WHO,"Benefit studies proving weak or not specific to the arts.",
  "Fancourt & Finn (2019) WHO HEN Synthesis Report 67; DCMS (2016) *The Culture White Paper*."),
 ],[R_MUS])
t("cat-exp","Slow Looking","Should museums and audiences cultivate slow, undistracted attention, or welcome brief, social and phone-mediated engagement?",
 "Visitors spend under half a minute on a typical work, and phones are everywhere in galleries.","clock",[
 ("slow","Slow, undistracted looking","Art reveals itself only to sustained attention, and museums should protect it.",
  ["Typical looking times are under 30 seconds","Photographing can impair memory","Attention is a skill worth teaching"],
  LOOK,"Evidence that longer looking does not deepen understanding or enjoyment.",
  "Smith, Smith & Tinio (2017, *Psychol. Aesthet. Creat. Arts* 11, 77); Henkel (2014, *Psychol. Sci.* 25, 396); Tishman (2018) *Slow Looking*."),
 ("social","Social and mediated engagement","Brief visits, photos and sharing are legitimate ways to engage and widen audiences.",
  ["Sharing extends the experience","Different visitors want different things","Policing attention excludes people"],
  NS,"Evidence that mediated engagement leaves no lasting appreciation.",
  "Falk (2009) *Identity and the Museum Visitor Experience*; Simon (2010) *The Participatory Museum*."),
 ],[R_MUS])
t("cat-exp","Algorithms and Taste","Do recommendation algorithms narrow people's taste or widen it?",
 "Streaming and social platforms now shape what most people hear and see.","loop",[
 ("narrows","Algorithms narrow taste","Recommenders feed back what we already like, shrinking discovery and flattening culture.",
  ["Optimised for engagement, not breadth","Programmed listening is less diverse","Popular items get more popular"],
  SPOT,"Evidence that algorithm users discover more varied work over time than non-users.",
  "Anderson et al. (2020) 'Algorithmic effects on the diversity of consumption on Spotify', *Proc. WWW '20*; Chayka (2024) *Filterworld*."),
 ("widens","Algorithms widen taste","Recommenders expose people to far more work than radio, shops or critics ever did.",
  ["Catalogues are vastly larger","Niche artists find audiences","Users can steer recommendations"],
  NS,"Long-run declines in the diversity of what people consume on platforms.",
  "Anderson (2006) *The Long Tail*."),
 ],[R_LTM])
assert len(T)==42, len(T)
