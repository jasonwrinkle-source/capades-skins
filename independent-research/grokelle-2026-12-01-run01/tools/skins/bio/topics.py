# Biocapades taxonomy data (Nole/Grok Bot independent run, 2026-12-01). Whole-cloth, blind.
# Pole tuple: (key, label, hover, [reasons], stat, move, key_results). Fast-moving stats carry [Revision: ...].
NS = "No reliable statistic found."
KNONE = "No single key text identified; the position is held in practice (see §5)."
CATS = [
 ("cat-evo","Evolutionary Theory"),
 ("cat-gen","Genes and Genomes"),
 ("cat-biomed","Biomedicine and the Nature of Life"),
 ("cat-eco","Ecology, Conservation and Agriculture"),
 ("cat-gov","Governing the Life Sciences"),
 ("cat-prof","Profession, Publishing and the Public"),
]
T = []
def t(cat,name,q,why,glyph,poles,comm=None,risk=False): T.append(dict(cat=cat,name=name,q=q,why=why,glyph=glyph,poles=poles,comm=comm or [],risk=risk))
def R(n): return {"network":"Reddit","name":f"r/{n}","url":f"https://www.reddit.com/r/{n}/"}
R_BIO,R_EVO,R_GEN,R_MICRO,R_ECO,R_CONS,R_NEURO,R_LAB,R_BIOETH,R_VIRO,R_SYN=(R("biology"),R("evolution"),R("genetics"),R("microbiology"),
 R("ecology"),R("conservation"),R("neuroscience"),R("labrats"),R("bioethics"),R("virology"),R("syntheticbiology"))
LTEE="Lenski's E. coli long-term evolution experiment passed 82,500 generations in late 2025; aerobic citrate use evolved in only one of 12 populations (first seen by generation 31,500), and replays showed it depended on earlier mutations. [Revision: LTEE site / MSU, Nov 2025.]"
LPI="The 2026 Living Planet Index reports a 73% average decline in monitored vertebrate populations between 1970 and 2022 (35,803 population trends, 5,790 species); it measures average relative change, not the share of species lost. [Revision: WWF/ZSL Living Planet Report, October 2026.]"
PA="Protected areas cover 17.51% of land and 9.71% of the ocean (18.66% and 9.99% including other effective area-based conservation measures), against the Kunming-Montreal target of 30% of each by 2030. [Revision: Protected Planet, December 2026 release.]"
DEX="Colossal Biosciences announced three grey-wolf pups with 20 edited loci as 'dire wolves' in April 2025 and two more from a second donor line on 1 December 2026; the IUCN SSC Canid Specialist Group said such animals are 'not dire wolves' nor valid proxies under IUCN principles. [Revision: Colossal press release 1 Dec 2026 (company claim); IUCN SSC CSG statement 18 Apr 2025.]"
GD="No gene-drive organism has been released in the wild; Burkina Faso terminated Target Malaria's activities in August 2025 after a release of non-gene-drive male-bias mosquitoes, and Target Malaria now hopes for gene-drive field trials by 2030. [Revision: Target Malaria, 22 Aug 2025 and 30 Mar 2026.]"
NGT="The EU adopted its New Genomic Techniques regulation (Reg. (EU) 2026/1388) on 17 June 2026: 'category 1' gene-edited plants are treated like conventional plants after verification, while 'category 2' remain under GMO-style authorisation and labelling. [Revision: EUR-Lex / Council, June 2026.]"
GOF="US Executive Order 14292 (5 May 2025) paused federally funded 'dangerous gain-of-function' research; the government policy released on 28 July 2026 prohibits federal support for it, with NIH-flagged projects still paused pending implementation guidance. [Revision: NIH NOT-OD-26-101, 28 Jul 2026.]"
CALI="By late October 2026 the Cali Fund for benefits from digital sequence information had received about US$10,600 from five small companies; no large pharmaceutical or agribusiness company had contributed. [Revision: Cali Fund / COP17 reporting, Oct–Nov 2026.]"
NIH="NIH's February 2025 attempt to cap indirect costs at 15% was permanently enjoined; the First Circuit affirmed on 5 January 2026 and the government did not seek Supreme Court review. [Revision: 1st Cir. No. 25-1343 (2026); FABBS, April 2026.]"
EMB="The UK HFEA recommended in December 2024 extending the legal limit on human embryo research from 14 to 28 days; this needs primary legislation, and no extension had been enacted by late 2026. [Revision: HFEA Dec 2024; House of Lords Library 2026.]"

# ---------- Evolutionary Theory ----------
t("cat-evo","Extended Evolutionary Synthesis","Does evolutionary theory need an 'extended synthesis' that gives development, plasticity and niche construction causal roles?",
 "Proponents say the gene-centred Modern Synthesis leaves out key causes; defenders say those processes are already accommodated.","tree",[
 ("extend","Extend the synthesis","Plasticity, developmental bias, niche construction and non-genetic inheritance shape evolution and need a new framework.",
  ["Development biases variation","Organisms construct their niches","Inheritance is not only genetic"],
  NS,"Cases where the extended processes added no predictive power beyond standard theory.",
  "Laland et al. (2014, *Nature* 514, 161) 'Does evolutionary theory need a rethink? Yes, urgently'; Laland et al. (2015, *Proc. R. Soc. B* 282, 20151019)."),
 ("standard","Standard theory suffices","These processes are real but already fit within population-genetic theory.",
  ["Population genetics already models them","No new predictions","Rebranding is not progress"],
  NS,"A clear evolutionary pattern explained only by extended-synthesis processes.",
  "Wray et al. (2014, *Nature* 514, 161) 'Does evolutionary theory need a rethink? No, all is well'."),
 ],[R_EVO,R_BIO])
t("cat-evo","Levels of Selection","Is inclusive fitness the right framework for social evolution, or should multilevel (group) selection replace it?",
 "The 2010 challenge to kin selection by Nowak, Tarnita and Wilson drew one of biology's largest published rebuttals.","hand",[
 ("inclusive","Inclusive fitness","Kin selection and inclusive fitness explain cooperation and eusociality and remain empirically productive.",
  ["Predicts sex ratios and altruism","Decades of tests","General framework"],
  "Abbot et al. (Nature, 2011), a reply to Nowak, Tarnita and Wilson (2010) signed by 137 evolutionary biologists, defended inclusive-fitness theory as general and empirically productive.",
  "Inclusive-fitness predictions failing where multilevel models succeed.",
  "Hamilton (1964, *J. Theor. Biol.* 7, 1); Abbot et al. (2011, *Nature* 471, E1)."),
 ("multilevel","Multilevel selection","Selection between groups is a real force; inclusive fitness is limited or a bookkeeping device.",
  ["Group-level traits evolve","Inclusive fitness needs restrictive assumptions","Population genetics can model groups directly"],
  NS,"Multilevel models making no prediction inclusive fitness cannot.",
  "Nowak, Tarnita & Wilson (2010, *Nature* 466, 1057) 'The evolution of eusociality'; Wilson & Wilson (2007, *Q. Rev. Biol.* 82, 327)."),
 ],[R_EVO])
t("cat-evo","Adaptationism","Should biologists assume a trait is an adaptation until shown otherwise?",
 "The 'spandrels' critique argued that adaptive stories are too easy; adaptationists reply that selection is the default explanation for complex design.","target",[
 ("adapt","Adaptation by default","Complex, functional traits are best explained by selection; adaptive hypotheses are testable.",
  ["Selection is the only source of design","Adaptive hypotheses can be tested","Comparative methods work"],
  NS,"Many well-studied traits proving non-adaptive.",
  "Williams (1966) *Adaptation and Natural Selection*; Parker & Maynard Smith (1990, *Nature* 348, 27) optimality theory."),
 ("constraint","Constraint and chance first","Drift, constraint and by-products explain much; adaptive stories need evidence first.",
  ["Just-so stories are easy","Development constrains form","Drift is strong in small populations"],
  NS,"Adaptive explanations routinely confirmed by direct tests.",
  "Gould & Lewontin (1979, *Proc. R. Soc. B* 205, 581) 'The spandrels of San Marco'; Lynch (2007) *The Origins of Genome Architecture*."),
 ],[R_EVO])
t("cat-evo","Neutral or Selected","Is most molecular variation neutral, or is natural selection pervasive across genomes?",
 "Kimura's neutral theory became the null model of molecular evolution; genomic data reopened how much selection shapes variation.","dna",[
 ("neutral","Mostly neutral","Most molecular differences are neutral or nearly so; neutral theory is the right null model.",
  ["Fits rates and polymorphism","Small fraction of genome constrained","A testable null"],
  NS,"Genome-wide evidence that most substitutions are adaptive.",
  "Kimura (1968, *Nature* 217, 624); Ohta (1973, *Nature* 246, 96); Jensen et al. (2019, *Evolution* 73, 111) 'The importance of the neutral theory in 1968 and 50 years on'."),
 ("selected","Selection is pervasive","Linked selection and adaptation shape diversity far more than neutral theory allows.",
  ["Diversity varies with recombination","Many adaptive substitutions in flies","Linked selection is everywhere"],
  NS,"Linked-selection signals explained away by demography.",
  "Kern & Hahn (2018, *Mol. Biol. Evol.* 35, 1366) 'The neutral theory in light of natural selection'."),
 ],[R_EVO,R_GEN])
t("cat-evo","Contingency or Convergence","If the tape of life were replayed, would evolution produce similar outcomes?",
 "Gould argued history makes evolution unrepeatable; others point to rampant convergence.","repeat",[
 ("contingent","Contingency rules","Rare historical events and chance decide outcomes; replays would differ.",
  ["Key innovations depend on history","Mass extinctions reset lineages","Experiments show path dependence"],
  LTEE,"Replay experiments repeatedly converging on the same innovations.",
  "Gould (1989) *Wonderful Life*; Blount, Borland & Lenski (2008, *PNAS* 105, 7899)."),
 ("convergent","Convergence rules","Similar problems produce similar solutions; outcomes are broadly predictable.",
  ["Eyes, flight and echolocation evolved repeatedly","Parallel adaptation in replicate populations","Constraints channel evolution"],
  NS,"Systematic absence of convergence in comparable environments.",
  "Conway Morris (2003) *Life's Solution*; Losos (2017) *Improbable Destinies*."),
 ],[R_EVO])
t("cat-evo","Two Domains or Three","Did eukaryotes arise from within the archaea (two domains) or as a separate domain (three)?",
 "Asgard archaea genomes have shifted the debate over the tree of life.","tree",[
 ("two","Two domains","Eukaryotes branch from within Asgard archaea.",
  ["Asgard genomes carry eukaryotic signature proteins","Improved phylogenomic models favour it","Fits endosymbiosis"],
  "Eme et al. (Nature, 2023) placed eukaryotes with high confidence as a clade nested within Asgard archaea, sister to Hodarchaeales.",
  "Robust analyses placing eukaryotes outside the archaea.",
  "Spang et al. (2015, *Nature* 521, 173) Lokiarchaeota; Williams et al. (2013, *Nature* 504, 231); Eme et al. (2023, *Nature* 618, 992)."),
 ("three","Three domains","Archaea, bacteria and eukaryotes remain three primary lineages.",
  ["Long-branch artefacts mislead","Ribosomal markers are biased","Classical rRNA evidence"],
  NS,"Asgard placements surviving every artefact test.",
  "Woese, Kandler & Wheelis (1990, *PNAS* 87, 4576)."),
 ],[R_EVO,R_MICRO])
t("cat-evo","Species Concepts","Should biology use one species concept or accept several?",
 "Dozens of species definitions coexist; the choice changes species counts and conservation listings.","puzzle",[
 ("biological","Interbreeding (biological species)","Species are reproductively isolated groups; that is what matters for evolution.",
  ["Isolation drives divergence","Clear criterion","Long tradition"],
  NS,"Widespread hybridisation making the concept unusable.",
  "Mayr (1942) *Systematics and the Origin of Species*."),
 ("pluralist","Lineage-based or pluralist","Species are separately evolving lineages; different criteria are evidence, not definitions.",
  ["Asexual organisms need a concept","Unifies criteria","Genomics reveals cryptic lineages"],
  NS,"Pluralism producing inconsistent conservation decisions.",
  "de Queiroz (2007, *Syst. Biol.* 56, 879) 'Species concepts and species delimitation'."),
 ],[R_EVO,R_CONS])

# ---------- Genes and Genomes ----------
t("cat-gen","Junk DNA","Is most of the human genome functional, or is much of it junk?",
 "ENCODE's 2012 claim of 80% function met strong objections from evolutionary biologists.","dna",[
 ("junk","Mostly junk","Only a minority of the genome is under selection; biochemical activity is not function.",
  ["Constraint estimates are about 10%","Genome size varies wildly among similar species","Activity is noisy"],
  "Zoonomia's comparison of 240 placental mammals (Science, 2023) estimated at least 10.7% of the human genome is under purifying selection.",
  "Evidence of selection on most of the genome.",
  "Graur et al. (2013, *Genome Biol. Evol.* 5, 578); Palazzo & Gregory (2014, *PLoS Genet.* 10, e1004351); Christmas et al. (2023, *Science* 380, eabn3943)."),
 ("functional","Largely functional","Most of the genome is transcribed or regulated; function is broader than conservation.",
  ["80% shows biochemical activity","Regulatory DNA turns over fast","Unknown functions keep appearing"],
  "ENCODE (Nature, 2012) assigned at least one reproducible biochemical activity to 80.4% of the human genome.",
  "Large deletions of 'active' DNA with no phenotype.",
  "ENCODE Project Consortium (2012, *Nature* 489, 57)."),
 ],[R_GEN])
t("cat-gen","The Gene Concept","Is 'the gene' still a useful core concept in biology?",
 "Overlapping transcripts, regulation and pervasive transcription have blurred what a gene is.","dna",[
 ("keep","Still central","The gene remains the indispensable unit of heredity, function and medicine.",
  ["Works in medicine and breeding","Molecular definitions are workable","Shared vocabulary"],
  NS,"Research programmes abandoning the gene concept with gains.",
  "Gerstein et al. (2007, *Genome Res.* 17, 669) 'What is a gene, post-ENCODE?'."),
 ("outdated","Outdated","Networks, regulation and development make 'the gene' a misleading simplification.",
  ["No single molecular definition","Function is distributed","Encourages determinism"],
  NS,"A replacement concept proving more useful in practice.",
  "Keller (2000) *The Century of the Gene*; Noble (2006) *The Music of Life*."),
 ],[R_GEN,R_BIO])
t("cat-gen","Transgenerational Epigenetic Inheritance","Is environmentally induced epigenetic inheritance across generations established in humans?",
 "Famine and trauma studies are cited as evidence; critics say confounding and fetal exposure explain them.","loop",[
 ("real","Real and important","Environmental exposures leave heritable epigenetic marks that affect descendants.",
  ["Famine cohorts show persistent marks","Clear in plants and worms","Mechanisms exist in mammals"],
  "People conceived during the 1944–45 Dutch Hunger Winter showed about 5% lower IGF2 methylation six decades later than unexposed siblings.",
  "Germline-transmitted marks failing to appear in well-controlled multigenerational human studies.",
  "Heijmans et al. (2008, *PNAS* 105, 17046) Dutch Hunger Winter IGF2 methylation."),
 ("overstated","Overstated in humans","Most human evidence is intrauterine exposure or confounding, not germline inheritance.",
  ["Reprogramming erases marks","Fetal exposure is not inheritance","Effects confounded by culture"],
  NS,"A replicated human case of germline epigenetic transmission to the third generation.",
  "Horsthemke (2018, *Nat. Commun.* 9, 2973) 'A critical view on transgenerational epigenetic inheritance in humans'; Heard & Martienssen (2014, *Cell* 157, 95) 'Myths and mechanisms'."),
 ],[R_GEN])
t("cat-gen","Polygenic Scores in the Clinic","Are polygenic risk scores ready for routine clinical use?",
 "Scores aggregate many small genetic effects; their value for individuals and across ancestries is disputed.","chart",[
 ("ready","Ready for targeted use","Scores identify people at high risk comparable to monogenic variants.",
  ["Top percentiles have large relative risk","Cheap once genotyped","Can guide screening"],
  NS,"Trials showing polygenic-score-guided care adds no benefit.",
  "Khera et al. (2018, *Nat. Genet.* 50, 1219) genome-wide polygenic scores for common diseases."),
 ("notyet","Not yet","Small absolute gains, poor portability across ancestries and few outcome trials.",
  ["Accuracy drops outside European ancestry","Little added to clinical risk factors","Few outcome trials"],
  NS,"Large outcome trials showing benefit across ancestries.",
  "Martin et al. (2019, *Nat. Genet.* 51, 584) 'Clinical use of current polygenic risk scores may exacerbate health disparities'."),
 ],[R_GEN])
t("cat-gen","Genetics of Social Outcomes","Should genetics research study traits like educational attainment?",
 "Large genome-wide studies of education and behaviour promise controls for social science; critics fear misuse.","school",[
 ("study","Worth studying","Genetic data help separate causes and control confounding in social science.",
  ["Controls improve causal estimates","Within-family designs separate effects","Ignoring genetics biases research"],
  "A polygenic index from about 3 million people (EA4, 2022) explained 12–16% of variance in educational attainment; within families its effect shrank by about 40%.",
  "Social-genetic findings consistently misused in policy.",
  "Okbay et al. (2022, *Nat. Genet.* 54, 437); Harden (2021) *The Genetic Lottery*."),
 ("danger","Too dangerous","Findings are easily misread as destiny and misused for selection or discrimination.",
  ["Indirect effects confound results","Misuse history","Little clinical value"],
  NS,"Responsible-use norms preventing misuse of social-genetic scores.",
  KNONE),
 ],[R_GEN,R_BIOETH])
t("cat-gen","Race and Ancestry in Genetics","Should race be dropped as a variable in genetics and clinical algorithms?",
 "Race is a social category; genetic ancestry is continuous. Clinical tools long used race corrections.","scale",[
 ("drop","Drop race as a proxy","Use genetic ancestry or measured exposures; race misleads and harms.",
  ["Variation is continuous","Race corrections caused harm","Measure what matters directly"],
  "A 2023 National Academies report recommended that researchers not use race as a proxy for human genetic variation or assign ancestry labels based on race.",
  "Removing race worsening predictive accuracy for disadvantaged groups.",
  "National Academies (2023) *Using Population Descriptors in Genetics and Genomics Research*."),
 ("keep","Keep self-identified race","Self-identified race carries information about exposures, disparities and ancestry.",
  ["Captures disparities","Correlates with ancestry","Removal can hide inequity"],
  NS,"Ancestry-based tools matching race-based ones across all groups.",
  KNONE),
 ],[R_GEN,R_BIOETH])
t("cat-gen","Is Protein Folding Solved","Has deep learning solved the protein-structure problem?",
 "AlphaFold transformed structure prediction; biologists debate what remains.","hexagon",[
 ("solved","Essentially solved","Single-chain structure prediction is now at experimental accuracy for most proteins.",
  ["CASP accuracy near experimental","Hundreds of millions of predictions","Transformed structural biology"],
  "The AlphaFold Protein Structure Database covers over 214 million protein sequences; in CASP16 (2024) no target fold was predicted wrongly.",
  "Systematic failures on common protein classes.",
  "Jumper et al. (2021, *Nature* 596, 583); Varadi et al. (2024, *Nucleic Acids Res.* 52, D368)."),
 ("open","Far from solved","Dynamics, complexes, disorder and folding pathways remain open.",
  ["Static structures miss dynamics","Complexes and disorder are hard","Prediction is not understanding"],
  NS,"Reliable prediction of conformational ensembles and complexes.",
  "Assessors' reports on CASP16 (2025, *Proteins*) on remaining bottlenecks."),
 ],[R_BIO])

# ---------- Biomedicine and the Nature of Life ----------
t("cat-biomed","The Amyloid Hypothesis","Is amyloid-β the right primary target in Alzheimer's disease?",
 "Antibodies that clear amyloid modestly slow decline; a key supporting paper was retracted.","eye",[
 ("amyloid","Amyloid is central","Clearing amyloid slows disease; the hypothesis has been vindicated.",
  ["Antibodies slow decline","Genetics points to amyloid","Earlier treatment may work better"],
  NS,"Prevention trials of amyloid clearance failing.",
  "Hardy & Higgins (1992, *Science* 256, 184); van Dyck et al. (2023, *N. Engl. J. Med.* 388, 9) lecanemab."),
 ("other","Look beyond amyloid","Benefits are small and risky; tau, inflammation and vascular causes deserve more.",
  ["Small benefits","Brain swelling and bleeding risks","Decades of failed trials"],
  "NICE's final draft guidance (June 2025) found the benefits of lecanemab and donanemab too small to justify their cost; Nature retracted the 2006 Aβ*56 paper on 24 June 2024.",
  "Anti-amyloid prevention trials showing large benefits.",
  "Lesné et al. (2006, *Nature* 440, 352; retracted 2024); Herrup (2015, *Nat. Neurosci.* 18, 794) 'The case for rejecting the amyloid cascade hypothesis'."),
 ],[R_NEURO])
t("cat-biomed","Ageing as a Disease","Should ageing itself be treated as a disease to be targeted?",
 "Geroscience proposes targeting ageing mechanisms; others see ageing as a natural process, not a disease.","clock",[
 ("treat","Target ageing","Ageing drives most chronic disease; slowing it is the best prevention.",
  ["Age is the largest risk factor","Interventions extend life in animals","Regulators need an indication"],
  NS,"Ageing-targeted drugs failing in humans.",
  "López-Otín et al. (2023, *Cell* 186, 243) hallmarks of aging; Kennedy et al. (2014, *Cell* 159, 709) geroscience."),
 ("natural","A natural process","Ageing is not a disease; calling it one medicalises normal life and invites hype.",
  ["Not a disease by definition","Hype and quackery","Treat diseases, not age"],
  "WHO withdrew 'old age' from ICD-11, replacing it with 'ageing-associated decline in intrinsic capacity'; the TAME metformin trial remained unfunded and had not started by late 2026.",
  "Robust human trials showing slowed ageing.",
  KNONE),
 ],[R_BIO])
t("cat-biomed","Microbiome Causation","Does the gut microbiome cause many chronic diseases?",
 "Associations are everywhere; causal evidence in humans is rarer.","bug",[
 ("causal","Often causal","Microbes shape immunity, metabolism and the brain; transfers show causation.",
  ["Germ-free mice show effects","Faecal transplants cure C. difficile","Mechanisms identified"],
  NS,"Microbiome interventions failing across diseases in trials.",
  "Turnbaugh et al. (2006, *Nature* 444, 1027); van Nood et al. (2013, *N. Engl. J. Med.* 368, 407) faecal transplant."),
 ("overstated","Overstated","Most associations are confounded or reverse-causal; mouse results rarely translate.",
  ["Mouse transfer studies are biased","Diet and drugs confound","Few positive trials"],
  NS,"Many microbiome-targeted therapies succeeding in trials.",
  "Walter et al. (2020, *Cell* 180, 221) 'Establishing or exaggerating causality for the gut microbiome'."),
 ],[R_MICRO])
t("cat-biomed","Responding to Antibiotic Resistance","Is the priority new antibiotics through market incentives, or alternatives such as phages?",
 "Resistance is rising while the antibiotic pipeline is thin.","shield",[
 ("antibiotics","New antibiotics via pull incentives","Pay for new antibiotics by subscription, not volume, to revive the pipeline.",
  ["Market is broken","Antibiotics still work best","Subscriptions reward stewardship"],
  "Bacterial antimicrobial resistance was directly responsible for 1.14 million deaths in 2021 and associated with 4.71 million; 39 million attributable deaths are forecast for 2025–2050.",
  "Pull incentives failing to bring new antibiotic classes.",
  "GBD 2021 AMR Collaborators (2024, *Lancet* 404, 1199); O'Neill (2016) *Review on Antimicrobial Resistance* final report."),
 ("alternatives","Phages and alternatives","Bacteria will resist any new antibiotic; invest in phages, vaccines and prevention.",
  ["Resistance to new drugs follows quickly","Phages evolve with bacteria","Prevention reduces use"],
  "No bacteriophage therapy is approved by the US FDA; access is through trials or expanded access, while Belgium allows named-patient magistral phage preparations.",
  "Phage therapy succeeding in large randomised trials.",
  "Pirnay et al. (2018, *Viruses* 10, 64) 'The magistral phage'."),
 ],[R_MICRO])
t("cat-biomed","Origin of Life","Did life begin with self-replicating RNA or with metabolism?",
 "Origin-of-life research divides between replicator-first and metabolism-first scenarios.","drop",[
 ("rna","RNA world","Self-replicating RNA came first; ribozymes show RNA can store and catalyse.",
  ["The ribosome is a ribozyme","Prebiotic nucleotide synthesis shown","RNA does both jobs"],
  NS,"Prebiotic chemistry failing to make replicating RNA.",
  "Gilbert (1986, *Nature* 319, 618); Powner, Gerland & Sutherland (2009, *Nature* 459, 239)."),
 ("metabolism","Metabolism first","Self-sustaining chemistry at vents or surfaces came before genetics.",
  ["RNA is fragile","Vents give energy gradients","Core metabolism is ancient"],
  NS,"A complete prebiotic route to RNA replication.",
  "Wächtershäuser (1988, *Microbiol. Rev.* 52, 452); Martin & Russell (2003, *Phil. Trans. R. Soc. B* 358, 59)."),
 ],[R_BIO])
t("cat-biomed","Are Viruses Alive","Should viruses be counted as living?",
 "Viruses replicate and evolve but only inside cells; giant viruses blur the line.","bug",[
 ("alive","Yes, alive","Viruses evolve and are part of life's history; the infected cell is the living virus.",
  ["Evolve by selection","Giant viruses have complex genomes","Ecologically central"],
  NS,"A definition of life that excludes viruses and gains consensus.",
  "Forterre (2010, *Res. Microbiol.* 161, 145) 'Defining life: the virus viewpoint'."),
 ("notalive","Not alive","Without metabolism outside a host, viruses are biochemical parasites.",
  ["No metabolism","No independent reproduction","Tradition"],
  NS,"Evidence of independent viral metabolism.",
  "Moreira & López-García (2009, *Nat. Rev. Microbiol.* 7, 306) 'Ten reasons to exclude viruses from the tree of life'."),
 ],[R_VIRO])
t("cat-biomed","Model Organisms","Should biology concentrate on a few model organisms or diversify?",
 "Mice, flies, worms and yeast dominate; new tools make many other species tractable.","flask",[
 ("few","Concentrate on models","Shared tools and knowledge make a few models powerful.",
  ["Deep toolkits","Comparable results","Efficient funding"],
  NS,"Discoveries from non-model species outpacing models.",
  "Fields & Johnston (2005, *Science* 307, 1885) 'Whither model organism research?'."),
 ("diverse","Diversify","Biology is diverse; new tools let us study the organisms best suited to each question.",
  ["Models are unrepresentative","CRISPR works widely","Mouse results often fail to translate"],
  NS,"Non-model systems failing to yield general insights.",
  "Goldstein & King (2016, *Trends Cell Biol.* 26, 818) 'The future of cell biology: emerging model organisms'."),
 ],[R_BIO,R_LAB])

# ---------- Ecology, Conservation and Agriculture ----------
t("cat-eco","A Sixth Mass Extinction","Is Earth entering a sixth mass extinction?",
 "Extinction rates are elevated; whether the term 'mass extinction' fits is debated.","warning",[
 ("underway","Underway","Current extinction rates and population losses match the onset of a mass extinction.",
  ["Rates far above background","Populations collapsing","Drivers intensifying"],
  "IPBES (2019) estimated about one million species threatened with extinction. "+LPI,
  "Extinction rates proving close to background after better data.",
  "Ceballos et al. (2015, *Sci. Adv.* 1, e1400253); Barnosky et al. (2011, *Nature* 471, 51); IPBES (2019) *Global Assessment*."),
 ("overstated","Not yet","Losses are severe, but recorded extinctions are far from the 75% of past mass extinctions.",
  ["Recorded extinctions are still a small fraction of species","Term misleads","Recovery still possible"],
  NS,"Recorded extinctions approaching mass-extinction levels.",
  "Barnosky et al. (2011, *Nature* 471, 51) note that current losses do not yet qualify."),
 ],[R_CONS,R_ECO])
t("cat-eco","Insect Decline","Is there a global insect collapse?",
 "German biomass data shocked the public; global syntheses found more mixed trends.","bug",[
 ("collapse","Severe and global","Insects are declining fast with cascading effects.",
  ["Biomass losses in protected areas","Multiple regions show declines","Drivers are widespread"],
  "Flying-insect biomass in German protected areas fell by 76% over 27 years (1989–2016).",
  "Long-term global data showing stable insect abundance.",
  "Hallmann et al. (2017, *PLoS ONE* 12, e0185809)."),
 ("mixed","Real but mixed","Trends vary by place and group; 'apocalypse' language outruns the data.",
  ["Freshwater insects increasing","Data biased to Europe","Biomass is not diversity"],
  "A meta-analysis of 166 surveys found terrestrial insect abundance falling about 9% per decade while freshwater insects rose about 11% per decade.",
  "Consistent steep declines across all regions and groups.",
  "van Klink et al. (2020, *Science* 368, 417)."),
 ],[R_ECO])
t("cat-eco","De-extinction","Is de-extinction a worthwhile conservation tool?",
 "Gene-edited 'proxies' of extinct species are now being produced.","dna",[
 ("worth","Worthwhile","De-extinction tools develop genetic rescue and inspire conservation.",
  ["Tools help endangered species","Attracts private money","Restores ecological function"],
  DEX,"Proxies proving ecologically useless or harmful.",
  "IUCN SSC (2016) *Guiding Principles on Creating Proxies of Extinct Species for Conservation Benefit*."),
 ("distraction","A distraction","It diverts attention and money from protecting living species and habitats.",
  ["Proxies are not the species","No habitat to return to","Hype risks complacency"],
  "The IUCN Canid Specialist Group (April 2025) said edited grey wolves 'are not dire wolves' and do not contribute to conservation.",
  "De-extinction funding adding to, not displacing, conservation budgets.",
  "Bennett et al. (2017, *Nat. Ecol. Evol.* 1, 0053) on spending priorities for de-extinction."),
 ],[R_CONS])
t("cat-eco","Gene Drives for Malaria","Should gene drives be released to suppress malaria mosquitoes?",
 "Gene drives could spread suppression genes through wild populations; none has yet been released.","bug",[
 ("deploy","Move to field trials","Malaria kills hundreds of thousands a year; gene drives could be transformative.",
  ["Huge disease burden","Lab results strong","Stepwise trials exist"],
  "WHO's World Malaria Report 2025 estimated 282 million malaria cases and 610,000 deaths in 2024, up from 263 million and 597,000 in 2023. [Revision: World Malaria Report 2025.]",
  "Field trials showing ecological harm.",
  "Kyrou et al. (2018, *Nat. Biotechnol.* 36, 1062) doublesex gene drive; WHO (2021) *Guidance framework for testing genetically modified mosquitoes*."),
 ("consent","Consent and caution first","Releases are irreversible and cross borders; communities must decide first.",
  ["Self-spreading and irreversible","Cross-border effects","Community consent essential"],
  GD,"Communities consenting broadly to releases.",
  KNONE),
 ],[R_ECO,R_BIOETH],risk=True)
t("cat-eco","Native and Invasive Species","Should conservation prioritise removing non-native species?",
 "Invasive species drive many extinctions; some ecologists argue 'nativeness' is overused.","leaf",[
 ("remove","Remove invasives","Invasive species are a leading cause of extinction; eradication works, especially on islands.",
  ["Driver of island extinctions","Eradications succeed","Costs are huge"],
  "IPBES (2023) found invasive alien species contributed to 60% of recorded global plant and animal extinctions (the sole driver in 16%), with costs exceeding US$423 billion in 2019.",
  "Eradications failing to benefit natives.",
  "IPBES (2023) *Thematic Assessment Report on Invasive Alien Species*."),
 ("novel","Judge by impact","Judge species by impact, not origin; novel ecosystems can have value.",
  ["Many introductions are harmless","Climate shifts ranges","Origin is not harm"],
  NS,"Impact-based approaches allowing major invasions.",
  "Davis et al. (2011, *Nature* 474, 153) 'Don't judge species on their origins'."),
 ],[R_ECO,R_CONS])
t("cat-eco","Protecting 30% by 2030","Should the 30x30 target be met mainly through strictly protected areas or through rights-based, community-led conservation?",
 "Kunming-Montreal Target 3 sets 30% of land and sea; how it is met is contested.","grid",[
 ("strict","Strict protected areas","Strong protection is what works for biodiversity.",
  ["Protected areas slow loss","Clear rules","Enforceable"],
  PA,"Strict areas failing to protect biodiversity.",
  "Kunming-Montreal Global Biodiversity Framework (2022) Target 3; Watson et al. (2014, *Nature* 515, 67)."),
 ("rights","Rights-based conservation","Indigenous and community lands protect nature as well or better, without displacement.",
  ["Indigenous lands hold much biodiversity","Fortress conservation displaced people","Local stewardship lasts"],
  NS,"Community-led areas losing biodiversity faster than protected ones.",
  "Garnett et al. (2018, *Nat. Sustain.* 1, 369) Indigenous lands; Dawson et al. (2021, *Ecol. Soc.* 26(3), 19)."),
 ],[R_CONS])
t("cat-eco","Gene-Edited Crops","Should gene-edited crops without foreign DNA be regulated like conventional crops?",
 "Gene editing makes changes similar to breeding; regulators differ on whether that makes them non-GMO.","wheat",[
 ("conventional","Like conventional crops","Small edits are indistinguishable from breeding; regulate the product, not the process.",
  ["Edits mimic natural mutation","GMO rules block innovation","Product-based rules are rational"],
  NGT,"Gene-edited crops causing harms conventional crops do not.",
  "National Academies (2016) *Genetically Engineered Crops: Experiences and Prospects*."),
 ("gmo","Regulate as GMOs","Editing is genetic modification; keep authorisation, traceability and labelling.",
  ["Off-target edits","Consumer choice","Patent concentration"],
  "The EU Court of Justice ruled in 2018 (C-528/16) that organisms from new mutagenesis techniques are GMOs under EU law.",
  "Evidence of no unintended effects across many edited crops.",
  "CJEU Case C-528/16 (25 July 2018)."),
 ],[R_BIO])

# ---------- Governing the Life Sciences ----------
t("cat-gov","Heritable Genome Editing","Should editing of human embryos for reproduction ever be allowed?",
 "The 2018 birth of edited babies in China prompted global condemnation and a moratorium debate.","dna",[
 ("never","Not now, perhaps never","Safety, consent and social risks make heritable editing unacceptable.",
  ["Off-target and mosaic effects","Future generations cannot consent","Alternatives like embryo selection exist"],
  "He Jiankui was sentenced to three years in prison (December 2019); the Third International Summit (March 2023) said heritable editing 'remains unacceptable at this time'.",
  "Safe, effective editing with broad societal support.",
  "Organising Committee, Third International Summit on Human Genome Editing (2023) statement; National Academies & Royal Society (2020) *Heritable Human Genome Editing*."),
 ("allow","Allow for serious disease when safe","Once safe, it could prevent serious inherited disease where selection cannot.",
  ["Some couples cannot use selection","Prevents suffering","Regulation can manage risks"],
  NS,"Persistent safety failures in edited embryos.",
  "Nuffield Council on Bioethics (2018) *Genome Editing and Human Reproduction*."),
 ],[R_BIOETH])
t("cat-gov","Polygenic Embryo Screening","Should IVF clinics offer polygenic screening of embryos?",
 "Companies offer embryo rankings by disease risk and traits; professional bodies advise against.","scale",[
 ("allow","Allow informed choice","Parents may use available information to reduce disease risk.",
  ["Reproductive autonomy","Modest risk reduction is real","Already legal in many places"],
  NS,"Evidence that screening fails to reduce disease risk.",
  "Turley et al. (2021, *N. Engl. J. Med.* 385, 78) 'Problems with using polygenic scores to select embryos' (models of expected gains)."),
 ("restrict","Not ready; restrict","Predictions are weak for individuals and invite trait selection.",
  ["Low within-family accuracy","Ancestry bias","Slippery slope to traits"],
  "The American Society for Reproductive Medicine (2025) concluded polygenic embryo screening is not ready for clinical use; ESHRE and ESHG also advise against it, while companies offer it in the US.",
  "Validated clinical benefit in outcome studies.",
  "ASRM Ethics and Practice Committees (2025, *Fertil. Steril.*); Forzano et al. (2022, *Eur. J. Hum. Genet.* 30, 493) ESHG statement."),
 ],[R_GEN,R_BIOETH])
t("cat-gov","The 14-Day Rule","Should the 14-day limit on human embryo research be extended?",
 "The limit dates from the 1984 Warnock report; embryo culture and stem-cell embryo models now approach it.","clock",[
 ("extend","Extend to 28 days","Key developmental events after day 14 cause miscarriage and birth defects; research needs access.",
  ["Gastrulation and early organ formation","Miscarriage research","Technical limits now reached"],
  EMB,"Research showing little gain from days 15–28.",
  "HFEA (2024) recommendation on extending the time limit; ISSCR (2021) *Guidelines for Stem Cell Research and Clinical Translation*."),
 ("keep","Keep 14 days","The limit is a bright line public trust depends on.",
  ["Primitive streak marks individuality","Public trust","Embryo models can fill gaps"],
  NS,"Public support for extension in deliberative studies.",
  "Warnock (1984) *Report of the Committee of Inquiry into Human Fertilisation and Embryology*."),
 ],[R_BIOETH])
t("cat-gov","Gain-of-Function Research","Should research that makes pathogens more transmissible or virulent be banned?",
 "Supporters say it informs preparedness; opponents say it risks pandemics.","warning",[
 ("ban","Ban dangerous work","The risks of a lab-made pandemic outweigh the knowledge gained.",
  ["Lab accidents happen","Benefits are speculative","Catastrophic downside"],
  GOF,"Gain-of-function results proving essential for vaccines or surveillance.",
  "Lipsitch & Galvani (2014, *PLoS Med.* 11, e1001646) ethical alternatives to potential pandemic pathogen experiments."),
 ("oversight","Continue with oversight","Understanding pathogens requires this work; strict oversight manages risk.",
  ["Informs surveillance","Countermeasures need it","Bans push work elsewhere"],
  NS,"A lab-acquired outbreak traced to overseen gain-of-function work.",
  "Imai et al. (2012, *Nature* 486, 420) H5 transmissibility; US Government (2024) policy on oversight of dual-use research and pathogens with enhanced pandemic potential."),
 ],[R_VIRO,R_BIOETH],risk=True)
t("cat-gov","Origins of SARS-CoV-2","Did the COVID-19 pandemic most likely begin with a natural spillover or a research-related accident?",
 "The origin remains unresolved; scientists and intelligence agencies weigh the same scarce evidence differently.","eye",[
 ("zoonosis","Natural spillover","Market clustering and viral lineages point to zoonotic spillover.",
  ["Early cases cluster at the Huanan market","Two lineages suggest repeated spillover","Precedent of SARS-1"],
  "WHO's SAGO report (27 June 2025) concluded that 'the weight of available evidence… suggests zoonotic spillover', while noting key data had not been provided.",
  "Credible evidence of a research-related infection before December 2019.",
  "Worobey et al. (2022, *Science* 377, 951); Pekar et al. (2022, *Science* 377, 960); WHO SAGO (2025)."),
 ("lab","Research-related accident","The outbreak began in the city with the leading coronavirus research and data have been withheld.",
  ["Wuhan hosts major coronavirus labs","Records not shared","No intermediate host found"],
  "The CIA assessed with low confidence in January 2025 that a research-related origin is more likely, while saying both scenarios remain plausible.",
  "An infected intermediate animal identified upstream of the market.",
  KNONE),
 ],[R_VIRO],risk=True)
t("cat-gov","Mirror Life","Should creation of mirror-image organisms be prohibited?",
 "Scientists who once pursued mirror bacteria warned in 2024 that they could evade immune defences.","shield",[
 ("prohibit","Refrain and prohibit","Mirror bacteria could spread unchecked; no one should create them.",
  ["Could evade immunity and predators","Irreversible","Little benefit requires whole organisms"],
  "A December 2024 Science Policy Forum by leading scientists warned of 'unprecedented' risks; the June 2025 Paris conference (335 participants, 31 countries) recommended researchers refrain from creating mirror organisms.",
  "Analyses showing mirror bacteria could not survive outside the lab.",
  "Adamala et al. (2024, *Science* 386, 1351) 'Confronting risks of mirror life'; Technical Report on Mirror Bacteria (2024)."),
 ("freedom","Govern milestones, not ban","Mirror molecules have benefits; regulate risky steps while preserving research freedom.",
  ["Mirror drugs are valuable","Bans chill science","Organisms are decades away"],
  NS,"Precursor research shown to bring mirror organisms close.",
  KNONE),
 ],[R_SYN,R_BIOETH])
t("cat-gov","Who Oversees Risky Research","Should decisions about high-risk life-science research rest with scientists' own institutions or with ministers and elected officials?",
 "Self-governance by scientists (from Asilomar onward) now competes with top-down political control.","hand",[
 ("self","Scientific self-governance","Scientists, institutions and expert committees understand risks best.",
  ["Expertise is needed","Asilomar worked","Politics is slow and partisan"],
  NS,"Self-governed oversight missing a serious risk.",
  "Berg et al. (1975, *PNAS* 72, 1981) Asilomar summary statement."),
 ("ministerial","Ministerial accountability","Ministers and elected officials must answer for risks imposed on the public.",
  ["Risks fall on the public","Self-regulation has conflicts of interest","Democratic legitimacy"],
  "The US policy of 28 July 2026 placed dangerous gain-of-function decisions under a government-directed, independent third-party review body with enforcement and audit provisions.",
  "Political oversight blocking beneficial research without reducing risk.",
  "US Executive Order 14292 (2025) 'Improving the Safety and Security of Biological Research'."),
 ],[R_BIOETH])

# ---------- Profession, Publishing and the Public ----------
t("cat-prof","Teaching Evolution","Should science teachers confront creationist beliefs directly or teach evolution without challenging faith?",
 "Most Americans accept evolution in some form; many classrooms still avoid the topic.","school",[
 ("confront","Teach it plainly","Evolution is the foundation of biology; teach it fully and address misconceptions.",
  ["Central to biology","Avoidance spreads misconceptions","Evidence is overwhelming"],
  "Pew's 2023–24 Religious Landscape Study found 80% of US adults accept that humans evolved; Gallup (2024) found 37% believe God created humans in their present form within 10,000 years.",
  "Direct approaches reducing acceptance among religious students.",
  "Berkman & Plutzer (2011, *Science* 331, 404) 'Defeating creationism in the courtroom, but not in the classroom'; *Kitzmiller v. Dover* (2005)."),
 ("accommodate","Build bridges","Respecting faith lowers resistance; show compatibility rather than conflict.",
  ["Conflict framing backfires","Many believers accept evolution","Trust matters"],
  NS,"Accommodating approaches leaving misconceptions intact.",
  "Barnes & Brownell (2017, *CBE Life Sci. Educ.* 16, es4) religious cultural competence in evolution education."),
 ],[R_EVO,R_BIO])
t("cat-prof","Publish, Then Review","Should biology move to publishing preprints with public reviews instead of accept/reject journals?",
 "eLife's 2023 model publishes reviewed preprints with assessments rather than verdicts.","book",[
 ("publish","Publish then review","Public reviews of preprints are faster, more transparent and end impact-factor chasing.",
  ["Preprints are standard","Reviews become public","Decouples prestige from gatekeeping"],
  "eLife moved to its reviewed-preprint model in January 2023; Clarivate removed its Journal Impact Factor in 2025 and indexes only papers assessed 'solid' or better (about 93%).",
  "Reviewed-preprint models losing author submissions.",
  "Eisen et al. (2022, *eLife* 11, e83889) 'Peer review without gatekeeping'."),
 ("journals","Keep accept/reject","Accept/reject decisions give a quality signal that hiring and funding need.",
  ["Signal for evaluators","Filters weak work","Authors want acceptance"],
  NS,"Evaluators ignoring journal brands in practice.",
  KNONE),
 ],[R_LAB])
t("cat-prof","Benefit-Sharing for Genetic Data","Should companies using open genetic sequence data pay into a benefit-sharing fund?",
 "The 2024 Cali Fund asks large users of digital sequence information to contribute; payments are voluntary.","coin",[
 ("pay","Users should pay","Biodiversity-rich countries and Indigenous peoples deserve a share of benefits from their genetic resources.",
  ["Fairness to providers","Funds conservation","Open data were never benefit-free"],
  CALI,"Benefit-sharing payments failing to reach providers.",
  "CBD COP16 Decision 16/2 (2024) establishing the Cali Fund; Nagoya Protocol (2010)."),
 ("open","Keep data free","Charges would fragment open databases that science depends on.",
  ["Open data speed science","Tracing use is impractical","Burden on research"],
  NS,"Payment schemes coexisting with fully open databases.",
  KNONE),
 ],[R_GEN,R_CONS])
t("cat-prof","Indirect Costs of Research","Should research funders pay institutions' full negotiated overhead rates?",
 "US NIH's attempt to cap indirect costs at 15% in 2025 was blocked in court.","coin",[
 ("full","Pay full costs","Labs, compliance and facilities are real costs of research.",
  ["Facilities and compliance cost money","Caps shift costs to universities","Rates are audited"],
  NIH,"Institutions absorbing a cap without research losses.",
  "Council on Governmental Relations (2025) FAIR model proposal; 45 CFR Part 75."),
 ("cap","Cap overheads","More money should reach the bench; overheads subsidise bureaucracy.",
  ["Overheads fund administration","Private foundations pay less","More grants per dollar"],
  NS,"Capped funders matching uncapped ones in output.",
  KNONE),
 ],[R_LAB])
t("cat-prof","Consumer DNA and Privacy","Should consumer genetic data be strictly protected from research and commercial reuse?",
 "Millions have sent DNA to consumer firms; one of the largest went bankrupt in 2025.","lock",[
 ("protect","Strict protection","Genetic data identify relatives and cannot be changed; consent must be strict and deletion easy.",
  ["Data expose relatives","Breaches happen","Ownership changes"],
  "After 23andMe's 2025 bankruptcy about 1.9 million customers deleted their accounts; the company's assets were sold for US$305 million to a non-profit led by its co-founder.",
  "Strict rules stalling research without privacy gains.",
  "Erlich et al. (2018, *Science* 362, 690) identity inference from genetic genealogy databases."),
 ("research","Enable research use","Pooled genetic data power discovery; consent and governance can manage risks.",
  ["Large cohorts drive discovery","Most users consent","Over-restriction harms patients"],
  NS,"Research use causing widespread harm to participants.",
  KNONE),
 ],[R_GEN])
t("cat-prof","Big Consortia or Small Labs","Is biology best advanced by large consortia and atlases or by small hypothesis-driven labs?",
 "Genome projects and cell atlases compete for funds with investigator-led research.","grid",[
 ("consortia","Big consortia","Atlases and shared data are infrastructure every lab uses.",
  ["Reference data serve all","Scale enables new questions","Standardised methods"],
  NS,"Atlas projects producing data few use.",
  "Regev et al. (2017, *eLife* 6, e27041) the Human Cell Atlas."),
 ("small","Small labs","Discovery comes from curiosity-driven small teams; big projects crowd them out.",
  ["Small teams disrupt more","Ideas over data","Diversity of approaches"],
  NS,"Small-lab funding producing fewer breakthroughs.",
  "Wu, Wang & Evans (2019, *Nature* 566, 378) 'Large teams develop and small teams disrupt science and technology'."),
 ],[R_LAB])
t("cat-prof","The Postdoc System","Should biology shrink and reform the postdoc system?",
 "Many biology PhDs spend years as postdocs with few faculty openings.","table",[
 ("reform","Reform it","Fewer, better-paid positions and staff-scientist careers would serve science and people.",
  ["Few faculty jobs","Low pay","Staff scientists keep expertise"],
  NS,"Reforms reducing research productivity.",
  "Alberts et al. (2014, *PNAS* 111, 5773) 'Rescuing US biomedical research from its systemic flaws'."),
 ("keep","Keep it flexible","Postdocs are valuable training and flexible labour; markets will adjust.",
  ["Training period","Flexibility for labs","Many move to industry"],
  NS,"Postdoc numbers falling without reform.",
  KNONE),
 ],[R_LAB])
assert len(T)==42, len(T)
