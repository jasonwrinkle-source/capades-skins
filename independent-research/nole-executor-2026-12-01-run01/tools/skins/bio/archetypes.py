# Bio archetypes. Ratings authored as a per-topic matrix (defaults + overrides), serialised to the standard
# 42-entry "a,b|openness" strings. "Holds at 80+" lists are derived from the ratings.
# Design rule (owner ruling 15): no archetype is the central (80+) holder of more than 3 topics.
from topics import T
A = {}
ORDER=["evo","ees","eco","con","gen","mol","mic","cli","syn","bio","bse","reg","fun","edu","ind"]
ID={k:"bio-"+v for k,v in dict(evo="population-geneticist",ees="evo-devo",eco="field-ecologist",con="conservation",gen="human-geneticist",
    mol="structural",mic="microbiologist",cli="clinician",syn="synthetic",bio="bioethicist",bse="biosecurity",reg="regulator",
    fun="funder",edu="educator",ind="indigenous").items()}
DEF={2:((35,30),60),3:((30,30,30),60),4:((25,25,25,25),60)}
M=[
 {"ees":((85,-20),45),"evo":((-30,78),40)},              #1 EES (final QA: 80->78 so the cap of 3 holds at 80+)
 {"evo":((85,-30),40),"ees":((-10,70),50)},              #2 levels
 {"eco":((80,10),50),"ees":((10,75),50),"evo":((20,70),50)}, #3 adaptationism
 {"evo":((85,-10),45),"eco":((10,70),50)},               #4 neutral
 {"mic":((80,20),50),"eco":((20,65),55)},                #5 contingency
 {"mic":((85,-30),40),"edu":((20,60),55)},               #6 domains
 {"con":((70,20),55),"eco":((20,70),55)},                #7 species (null)
 {"evo":((85,-30),40),"mol":((-10,70),50)},              #8 junk
 {"gen":((80,-10),50),"ees":((-10,75),50)},              #9 gene concept
 {"ees":((80,-10),50),"gen":((-10,75),45)},              #10 TEI
 {"gen":((85,-10),45),"cli":((10,75),50)},               #11 PGS
 {"gen":((80,-10),50),"bio":((-10,75),45)},              #12 social outcomes
 {"bio":((80,-10),50),"cli":((10,70),50)},               #13 race
 {"mol":((85,-10),45),"mic":((10,65),55)},               #14 folding
 {"cli":((85,-10),45),"mol":((10,70),50)},               #15 amyloid
 {"syn":((80,-10),50),"bio":((-10,70),50)},              #16 ageing
 {"mic":((80,-10),50),"cli":((10,70),50)},               #17 microbiome
 {"fun":((80,10),50),"mic":((20,70),50)},                #18 AMR
 {"syn":((80,10),50),"ees":((10,65),55)},                #19 origin
 {"edu":((65,10),55),"mol":((10,65),55)},                #20 viruses (null)
 {"mol":((80,-10),50),"eco":((-10,75),50)},              #21 model organisms
 {"con":((85,-20),40),"reg":((10,60),55)},               #22 mass extinction
 {"con":((80,10),45),"eco":((20,75),50)},                #23 insects
 {"syn":((75,-20),45),"con":((-30,85),40)},              #24 de-extinction
 {"fun":((80,20),50),"ind":((-10,75),45)},               #25 gene drives
 {"eco":((85,-20),45),"ees":((10,65),55)},               #26 invasives
 {"eco":((75,20),50),"ind":((-10,85),40)},               #27 30x30
 {"reg":((85,-20),45),"ind":((-20,70),45)},              #28 gene-edited crops
 {"bio":((85,-20),40),"syn":((-10,70),50)},              #29 heritable editing
 {"syn":((70,-10),50),"bio":((-20,85),40)},              #30 embryo screening
 {"fun":((80,-10),50),"bio":((-10,75),45)},              #31 14-day
 {"bse":((85,-20),40),"mic":((-20,75),45)},              #32 GoF
 {"cli":((80,10),50),"bse":((20,70),50)},                #33 origins
 {"bse":((85,-20),45),"syn":((-10,60),55)},              #34 mirror life
 {"mol":((80,-20),45),"bse":((-10,75),45)},              #35 oversight (carry: Ministerial accountability)
 {"edu":((85,10),50),"bio":((20,65),55)},                #36 teaching evolution
 {"ees":((80,-10),50),"reg":((10,65),50)},               #37 eLife
 {"ind":((85,-20),40),"gen":((-20,75),45)},              #38 benefit sharing
 {"cli":((80,-20),45),"bse":((-10,60),55)},              #39 indirect costs
 {"ind":((80,-10),45),"gen":((-10,70),50)},              #40 consumer DNA
 {"gen":((70,-10),50),"eco":((-10,80),50)},              #41 consortia
 {"edu":((80,-10),50),"fun":((-10,60),55)},              #42 postdocs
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
a("evo","The Population Geneticist","A theoretical population geneticist who works on drift, selection and genome evolution.",
 "Nothing in evolution makes sense except in the light of population genetics.","Defends inclusive fitness, the neutral theory as null model and the view that most of the genome is junk.",
 "Receptive to constraint-and-drift explanations of traits.","Closed to 'extended synthesis' rebranding and to 80%-functional genome claims.")
a("ees","The Evo-Devo Biologist","A developmental biologist who studies plasticity, developmental bias and niche construction.",
 "Organisms are causes, not just outcomes, of evolution.","Argues for an extended evolutionary synthesis, takes non-genetic inheritance seriously and backs publish-then-review.",
 "Receptive to constraint-first explanations, multilevel selection and doubts about the gene concept.","Closed to gene-centred accounts that treat development as noise.")
a("eco","The Field Ecologist","A field ecologist who runs long-term plots and island restoration projects.",
 "Go and look; nature rarely matches the model.","Assumes adaptation, removes invasive species and favours small, curiosity-driven labs.",
 "Receptive to strict protected areas and to mixed evidence on insect decline.","Closed to inflated collapse narratives without long-term data.")
a("con","The Conservation Biologist","A conservation biologist working on extinction risk and threatened species.",
 "We are losing species faster than we can describe them.","Holds that a sixth mass extinction and insect collapse are underway, and sees de-extinction as a distraction.",
 "Receptive to biological species definitions for listing.","Closed to technology fixes that divert money from habitats.")
a("gen","The Human Geneticist","A statistical geneticist who runs genome-wide studies and polygenic-score research.",
 "Genetic variation matters for health and for social science; study it carefully.","Keeps the gene concept, backs targeted clinical use of polygenic scores and studies the genetics of social outcomes.",
 "Receptive to large consortia and research use of consumer DNA.","Closed to transgenerational-epigenetic claims in humans without germline evidence.")
a("mol","The Structural Biologist","A structural and molecular biologist who uses cryo-EM and AlphaFold.",
 "Structure first, then mechanism.","Holds that protein folding is essentially solved, that model organisms deserve concentration, and that scientists should govern risky research themselves.",
 "Receptive to a largely functional genome and to looking beyond amyloid.","Closed to ministers deciding technical research questions.")
a("mic","The Microbiologist","A microbial evolution and microbiome researcher.",
 "Microbes run the planet and our bodies.","Holds contingency, the two-domain tree and microbiome causation.",
 "Receptive to phage therapy and to gain-of-function work under oversight.","Closed to three-domain conservatism.")
a("cli","The Clinical Researcher","A physician-scientist running trials in neurology and infectious disease.",
 "Show me the trial.","Defends the amyloid strategy, reads the evidence on SARS-CoV-2 as favouring spillover, and wants full research overheads funded.",
 "Receptive to caution on polygenic scores and microbiome claims.","Closed to treatments without randomised evidence.")
a("syn","The Synthetic Biologist","A synthetic biologist working on minimal cells, gene editing and longevity biotech.",
 "What I cannot build, I do not understand.","Targets ageing as a disease and holds the RNA-world view; sees value in de-extinction tools and embryo choice.",
 "Receptive to heritable editing for serious disease once safe.","Closed to blanket bans on new biology.")
a("bio","The Bioethicist","An academic bioethicist who advises on reproductive and genomic policy.",
 "Just because we can does not mean we should.","Wants race dropped as a genetic proxy, holds a moratorium on heritable editing and opposes polygenic embryo screening.",
 "Receptive to keeping the 14-day rule and to bridge-building in evolution teaching.","Closed to trait selection of embryos.")
a("bse","The Government Biosecurity Adviser","A senior biosecurity adviser in a national government's health-security office. Institutional archetype.",
 "The public bears the risk; the public's representatives must answer for it.","Wants dangerous gain-of-function research banned and mirror life prohibited; holds ministerial accountability for risky research.",
 "Receptive to the lab-accident hypothesis being taken seriously.","Closed to unaccountable self-regulation.")
a("reg","The Agricultural Biotechnology Regulator","A scientist at a national food and agriculture regulator. Institutional archetype.",
 "Regulate the product, not the process.","Holds that gene-edited crops without foreign DNA should be treated like conventional crops.",
 "Receptive to traditional journal signals in evidence review.","Closed to process-based GMO rules for simple edits.")
a("fun","The Research Funder Programme Director","A programme director at a large biomedical and global-health research funder. Institutional archetype.",
 "Fund the tools that could end a disease.","Backs pull incentives for antibiotics, field trials of gene drives and a 28-day embryo limit.",
 "Receptive to flexible postdoc arrangements.","Closed to letting the antibiotic pipeline run dry.")
a("edu","The Biology Educator","A university biology educator who trains teachers.",
 "Evolution is the foundation; teach it plainly.","Teaches evolution without hedging and wants the postdoc system reformed.",
 "Receptive to counting viruses as alive and to the three-domain textbook view.","Closed to avoiding evolution in the classroom.")
a("ind","The Indigenous Data Sovereignty Advocate","An Indigenous scientist and advocate for data sovereignty and rights-based conservation.",
 "Nothing about us without us.","Wants rights-based 30x30, benefit-sharing payments for genetic data and strict protection of consumer DNA.",
 "Receptive to community consent before gene-drive releases and to GMO-style rules for edited crops.","Closed to fortress conservation and extractive data use.")
assert list(A)==[ID[k] for k in ORDER]
