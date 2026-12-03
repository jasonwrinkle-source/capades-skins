# Aesth archetypes. Ratings authored as a per-topic matrix (defaults + overrides), serialised to the standard
# 42-entry "a,b|openness" strings. "Holds at 80+" lists are derived from the ratings.
# Design rule (owner ruling 15): no archetype is the central (80+) holder of more than 3 topics; exactly one 80+ holder per topic.
from topics import T
A = {}
ORDER=["ana","frm","con","cra","soc","evo","dec","mus","fun","her","cop","fre","ill","gen","pop","mkt","env","edu","mor"]
ID={k:"aes-"+v for k,v in dict(ana="philosopher",frm="formalist-critic",con="conceptual-artist",cra="master-painter",soc="sociologist",
    evo="evolutionary",dec="decolonial-curator",mus="museum-director",fun="arts-council",her="conservator",cop="copyright-office",
    fre="free-expression",ill="illustrator",gen="ai-artist",pop="pop-critic",mkt="dealer",env="environmental",edu="educator",mor="ethical-critic").items()}
DEF={2:((30,25),60),3:((25,25,25),60)}
M=[
 {"ana":((-10,85,-30),45),"cra":((75,30,-40),50),"soc":((-40,20,75),50)},                    #1 beauty objective
 {"frm":((85,-30),40),"pop":((-20,75),50)},                                                  #2 standard of taste
 {"evo":((85,-20),40),"dec":((-10,75),50)},                                                  #3 universal beauty
 {"evo":((80,-20),45),"con":((-20,70),50)},                                                  #4 origins of art
 {"frm":((80,-10),45),"mkt":((10,70),55)},                                                   #5 testimony
 {"soc":((-30,80),45),"ana":((75,-10),50)},                                                  #6 disinterest
 {"ana":((-10,80),45),"evo":((75,-20),50)},                                                  #7 brain science
 {"con":((85,-20,20),40),"cra":((-40,70,10),50),"edu":((20,20,65),55)},                      #8 defining art
 {"cra":((85,-20),40),"con":((-20,75),50)},                                                  #9 must art be beautiful
 {"ana":((80,10,-20),45),"frm":((-20,75,-10),50),"pop":((-10,0,70),55)},                     #10 intention
 {"frm":((85,-20),40),"dec":((-20,75),50)},                                                  #11 form or content
 {"cra":((80,-30),45),"con":((-20,75),50)},                                                  #12 skill and idea
 {"mor":((85,-20,-30),40),"frm":((-20,75,20),50),"fre":((-20,50,65),55)},                    #13 moral flaws
 {"pop":((80,-10),50),"frm":((10,70),50)},                                                   #14 music expression
 {"pop":((-30,85),40),"frm":((75,-20),45),"cra":((60,-10),55)},                              #15 high/popular
 {"soc":((85,-20),40),"ana":((10,70),50),"edu":((10,65),55)},                                #16 taste and class
 {"mus":((30,80,-20),45),"frm":((70,10,-40),45),"soc":((-40,40,65),50),"dec":((-20,70,50),50)}, #17 canon
 {"dec":((-30,50,85),40),"fre":((75,20,-30),45),"ill":((-10,70,40),50),"mus":((10,65,30),55)}, #18 appropriation
 {"env":((85,-20),45),"frm":((-10,65),50)},                                                  #19 everyday
 {"env":((80,10),50),"edu":((20,70),55)},                                                    #20 nature
 {"fre":((85,-20),40),"mor":((-20,75),45)},                                                  #21 art and artist
 {"gen":((85,-40,30),40),"ill":((-40,75,-10),40),"cop":((10,20,70),55),"con":((30,10,60),55)}, #22 can AI make art
 {"ill":((85,-40,-20),35),"gen":((-30,75,30),45),"cop":((30,10,65),55)},                     #23 AI training
 {"cop":((85,-20),45),"gen":((-20,75),45),"ill":((70,-30),45)},                              #24 AI authorship
 {"her":((80,-20),45),"mkt":((70,-10),50),"gen":((-10,70),50),"pop":((10,60),55)},           #25 forgery
 {"her":((80,-10),45),"pop":((10,70),55)},                                                   #26 HIP
 {"her":((10,80),45),"mkt":((70,0),50),"mus":((60,30),55)},                                  #27 restoration
 {"gen":((80,-20),45),"cra":((-20,70),45),"mkt":((50,10),55)},                               #28 digital originals
 {"dec":((85,-40,30),35),"mus":((20,50,75),50),"mkt":((-20,65,30),45)},                      #29 restitution
 {"mus":((80,-10),50),"her":((30,60),55)},                                                   #30 free admission
 {"fun":((85,-20),45),"mkt":((10,70),50)},                                                   #31 public funding
 {"fun":((30,80),50),"frm":((70,10),50),"cra":((65,0),50)},                                  #32 excellence/access
 {"mkt":((80,-10),45),"soc":((-30,75),45),"cra":((-10,65),50)},                              #33 price and value
 {"mor":((-20,80),45),"mus":((75,-10),50),"dec":((-20,65),50),"fun":((60,10),55)},           #34 sponsorship
 {"fre":((85,-40,30),40),"dec":((0,65,50),50),"mus":((40,10,75),55)},                        #35 censorship
 {"mor":((80,20),45),"con":((-10,70),50),"frm":((70,20),50)},                                #36 critics' role
 {"pop":((-20,80),45),"frm":((75,-20),45)},                                                  #37 critics or crowds
 {"edu":((85,-20),45),"cra":((30,60),55),"fun":((70,10),55)},                                #38 curriculum
 {"edu":((80,-20),45),"frm":((-10,70),50),"mor":((75,-10),50)},                              #39 does art improve us
 {"cra":((80,-10),45),"fun":((30,75),55),"frm":((70,-10),50)},                               #40 intrinsic/instrumental
 {"edu":((80,-10),50),"pop":((10,70),55),"gen":((0,65),55)},                                 #41 slow looking
 {"soc":((80,-20),45),"gen":((-10,70),50),"pop":((10,65),55)},                               #42 algorithms
]
assert len(M)==len(T)==42
def val(i,k):
    v=M[i].get(k,DEF[len(T[i]["poles"])]); assert len(v[0])==len(T[i]["poles"]),(i,k); return v
def ratings(k): return [",".join(map(str,val(i,k)[0]))+f"|{val(i,k)[1]}" for i in range(len(T))]
def holds(k):
    h=[]
    for i,t in enumerate(T):
        for p,x in zip(t["poles"],val(i,k)[0]):
            if x>=80: h.append(f"*{p[1].split(' (')[0]}* ({t['name']}, §3.{i+1})")
    return "; ".join(h) or "no pole at 80+"
def a(k,name,about,me,why,open_,closed):
    A[ID[k]]=dict(name=name,about=about,me=me,why=f"{why} Holds at 80+: {holds(k)}.",open=open_,closed=closed,r=ratings(k),kind="archetype")
a("ana","The Analytic Philosopher of Art","A university philosopher in the tradition of Hume and Kant who works on taste, interpretation and the aesthetic attitude.",
 "Beauty is not in the object alone, nor merely in me; it is what a good judge would feel.",
 "Holds that beauty is response-dependent, that judgement can be disinterested, that meaning follows the maker's intention and that brain science cannot say what makes art good.",
 "Receptive to real discernment as against taste-as-class, because Hume's 'true judge' is a trained perceiver, and to the view that critics' joint verdicts matter.",
 "Closed to 'beauty is just preference', which cannot explain correction, and to reading meaning off the audience alone.")
a("frm","The Formalist Critic","A senior art and music critic schooled in modernist formalism.",
 "Look at what is there: colour, line, structure, sound.",
 "Holds that true critics' verdicts set the standard, that you must see a work yourself to judge it, and that form comes before content.",
 "Receptive to keeping the canon, to excellence-first funding and to autonomism about moral flaws, because each protects attention to the work itself.",
 "Closed to popular and high art being treated as equal and to crowds outranking critics, because both replace judgement with numbers.")
a("con","The Conceptual Artist","A mid-career conceptual and installation artist who shows in public galleries and biennials.",
 "The idea is the machine that makes the art.",
 "Holds that the art world makes something art, which is the lesson of Duchamp's *Fountain*.",
 "Receptive to beauty being optional, to the idea sufficing without the maker's hand, and to criticism that interprets rather than ranks.",
 "Closed to definitions that require aesthetic function or craft, because they would exclude most art since 1917.")
a("cra","The Master Painter","A figurative painter and teacher in an atelier tradition of drawing and craft.",
 "Learn to draw before you learn to explain.",
 "Holds that beauty is central to art, that skill is essential and that art should be valued for its own sake.",
 "Receptive to beauty as a real property, to excellence-first funding, to the specialism model of arts schooling and to doubts that price tracks value.",
 "Closed to the institutional definition of art and to tokens as digital originals, because neither involves making anything.")
a("soc","The Cultural Sociologist","A sociologist of culture working in Bourdieu's tradition on taste, class and cultural consumption.",
 "Taste classifies, and it classifies the classifier.",
 "Holds that taste is a class marker, that judgement is interested all the way down, and that recommendation algorithms narrow taste.",
 "Receptive to abandoning the canon and to beauty being in the eye of the beholder, because both follow from taste being social.",
 "Closed to claims that market price tracks artistic value and to 'disinterested' judgement.")
a("evo","The Evolutionary Aesthetician","A philosopher-psychologist who treats art as part of human nature, in the line of Dutton's *The Art Instinct*.",
 "Art is older than agriculture and found everywhere; that needs explaining.",
 "Holds that some standards of beauty are shared by all humans and that art-making is an evolved adaptation; this is an art-theory position, not a biological finding.",
 "Receptive to brain and behavioural science explaining aesthetic experience.",
 "Closed to the view that beauty is wholly culturally constructed, because shared preferences for faces and landscapes are measured.")
a("dec","The Decolonial Curator","A curator of African and Indigenous art who works with source communities on restitution and display.",
 "Nothing about our heritage without us.",
 "Holds that objects taken in colonial contexts should be returned and that sacred and restricted forms must be protected from appropriation.",
 "Receptive to widening the canon, to content and context before form, to culturally shaped standards and to refusing harmful sponsors.",
 "Closed to keeping looted objects as 'world heritage', because consent was never given.")
a("mus","The National Museum Director","The director of a large national encyclopaedic museum with a statutory collection. Institutional archetype.",
 "Our collections are held in trust for everyone, and everyone should be able to come in.",
 "Holds that the canon should be widened and that national museums should be free to enter.",
 "Receptive to partnerships and long-term loans for restitution, to keeping contested work with context, and to sponsorship with safeguards, because each keeps collections open.",
 "Closed to emptying collections and to treating admission charges as harmless to access.")
a("fun","The Arts Council Funder","A senior director at a national arts-funding body. Institutional archetype.",
 "Public money for art that reaches everybody, everywhere.",
 "Holds that government should fund the arts and that funding should put access and reach before excellence alone.",
 "Receptive to arts as a core school subject, to instrumental cases for the arts and to sponsorship that supports public programmes.",
 "Closed to leaving the arts to markets, because markets under-fund risky and regional work.")
a("her","The Heritage Conservator","A senior conservator at a national heritage and conservation body. Institutional archetype.",
 "Do as much as necessary and as little as possible.",
 "Holds that a work's origin matters to its value, that early music benefits from historically informed performance, and that conservation should respect age and patina.",
 "Receptive to modest admission charges at heritage sites that fund care.",
 "Closed to the view that appearance is all that counts, which would make forgeries harmless.")
a("cop","The Copyright Office Adviser","A senior policy adviser at a national copyright office. Institutional archetype.",
 "Copyright protects human authorship; the law must say where the line is.",
 "Holds that copyright requires a human author.",
 "Receptive to AI-assisted work counting as art where a human directs it, and to an opt-out regime for training as a workable middle path.",
 "Closed to granting copyright in output that no human controlled.")
a("fre","The Free-Expression Advocate","A lawyer and campaigner for artistic freedom who defends artists facing censorship.",
 "Let the public judge for itself.",
 "Holds that art should be separated from the artist's conduct and that institutions should keep showing work that offends.",
 "Receptive to free exchange across cultures and to the view that moral flaws can enrich a work.",
 "Closed to withdrawing work on grounds of offence, because restrictions are usually imposed 'in the name of the public'.")
a("ill","The Working Illustrator","A freelance illustrator and concept artist whose income depends on commissions.",
 "My style is my livelihood; ask before you take it.",
 "Holds that training AI on artworks should require a licence and consent.",
 "Receptive to credit-and-consent rules for cultural borrowing and to human-only copyright.",
 "Closed to calling unprompted AI output art and to fair-use training without payment.")
a("gen","The Generative AI Artist","An artist who works mainly with generative models and code.",
 "The model is my brush; the choices are mine.",
 "Holds that AI output can be art and that digital editions can be genuine originals.",
 "Receptive to fair-use training, copyright for AI-assisted work, social and phone-mediated engagement and the claim that algorithms widen taste.",
 "Closed to requiring licences for all training, because learning from works is not copying them.")
a("pop","The Popular Culture Critic","A critic of music, television and games writing for a large online audience.",
 "Pop is art, and the audience knows it.",
 "Holds that high and popular art differ in nothing but status, that instrumental music expresses emotion and that audience ratings beat critics.",
 "Receptive to faultless disagreement, to audiences making meaning, to modern performance of old music and to algorithmic discovery.",
 "Closed to gatekeeping by critics who dismiss popular forms.")
a("mkt","The Art Dealer","A secondary-market dealer and gallerist.",
 "The market is a long conversation among people who look hard and pay for it.",
 "Holds that over time price tracks artistic value.",
 "Receptive to experts' testimony, to origin mattering to value, to restoring works to their original look and to universal-museum retention.",
 "Closed to the view that price is pure speculation, and to state-led funding that crowds out patrons.")
a("env","The Environmental Aesthetician","A philosopher of nature and the everyday who advises on landscape protection.",
 "The swamp is beautiful once you know what it is.",
 "Holds that everyday life deserves aesthetic seriousness and that nature should be appreciated through knowledge of it.",
 "Receptive to everyday design, food and place, and to free engagement as a starting point.",
 "Closed to treating the gallery as the only home of the aesthetic.")
a("edu","The Arts Educator","A school arts teacher and teacher-trainer.",
 "Every child should make, look and listen.",
 "Holds that arts belong at the core of every pupil's schooling, that art improves people, and that slow looking should be taught.",
 "Receptive to cluster definitions of art, to discernment being teachable and to free imaginative engagement with nature.",
 "Closed to treating the arts as optional extras.")
a("mor","The Ethical Critic","A literary and art critic who writes on art and ethics.",
 "How a work asks us to feel is part of what it is.",
 "Holds that a work's moral flaws are artistic flaws, that museums should refuse harmful sponsors and that critics must evaluate.",
 "Receptive to letting a maker's conduct count and to the view that art makes us better.",
 "Closed to strict autonomism, which would put moral defects beyond criticism.")
assert list(A)==[ID[k] for k in ORDER]
