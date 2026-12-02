# Nous archetypes. Ratings authored as a per-topic matrix (defaults + overrides), serialised to the standard
# 42-entry "a,b|openness" strings. "Holds at 80+" lists are derived from the ratings.
# Design rule (owner ruling 15): no archetype is the central (80+) holder of more than 3 topics; exactly one 80+ holder per topic.
from topics import T
A = {}
ORDER=["phy","dua","neu","ill","aim","ais","ani","vet","cli","bio","psy","dsm","crt","nd","law","con","nt"]
ID={k:"nou-"+v for k,v in dict(phy="physicalist",dua="dualist-panpsychist",neu="consciousness-neuroscientist",ill="illusionist",
    aim="ai-lab-researcher",ais="ai-safety-regulator",ani="animal-sentience",vet="animal-welfare-officer",cli="neurologist",
    bio="bioethics-council",psy="biological-psychiatrist",dsm="classification-committee",crt="critical-psychiatry",
    nd="neurodiversity-advocate",law="neurolaw-scholar",con="contemplative-teacher",nt="neurotech-entrepreneur").items()}
DEF={2:((30,25),60),3:((25,25,25),60)}
M=[
 {"dua":((85,-40,-20),40),"ill":((-40,75,30),45),"neu":((20,10,70),55),"phy":((-10,40,65),50)},   #1 hard problem
 {"phy":((85,-30),40),"dua":((-40,75),45)},                                                      #2 physicalism
 {"neu":((80,30,40),50),"dua":((10,65,0),50),"ill":((30,-20,65),50)},                           #3 leading theories
 {"dua":((85,-20),45),"phy":((-40,75),45)},                                                      #4 panpsychism
 {"ill":((-40,85),40),"con":((65,0),55),"dua":((60,10),55)},                                     #5 overflow
 {"neu":((80,30),50),"phy":((20,65),55)},                                                        #6 predictive processing
 {"cli":((85,10),50),"bio":((30,65),55)},                                                        #7 measuring patients
 {"aim":((80,40,-40),45),"ais":((10,75,20),55),"con":((-20,20,65),50)},                          #8 AI conscious
 {"aim":((80,-20),50),"ais":((-10,70),50)},                                                      #9 AI welfare
 {"ais":((-30,85),40),"aim":((65,20),55)},                                                       #10 chatbot feelings
 {"ill":((80,-30),45),"dua":((-30,75),45),"ais":((0,65),55)},                                    #11 Turing test
 {"nt":((80,-20),45),"dua":((-20,70),50)},                                                       #12 uploading
 {"ais":((-20,85),40),"nt":((65,0),55)},                                                         #13 AI companions
 {"phy":((80,-20),45),"neu":((10,65),55),"con":((-10,60),55)},                                   #14 substrate
 {"ani":((85,-30),40),"neu":((30,60),55)},                                                       #15 fish pain
 {"vet":((80,-20),45),"neu":((20,60),55)},                                                       #16 invertebrates
 {"vet":((85,-30),40),"nt":((-10,60),55)},                                                       #17 octopus farming
 {"ani":((80,-20),45),"neu":((30,65),55)},                                                       #18 which animals
 {"bio":((85,-20),45),"ani":((20,65),50)},                                                       #19 fetal pain
 {"cli":((80,20),50),"bio":((30,70),55)},                                                        #20 locked-in
 {"neu":((-10,80),50),"bio":((70,20),55)},                                                       #21 organoids
 {"phy":((80,-30,10),45),"dua":((10,70,-20),45),"ill":((20,-30,70),45),"law":((40,0,60),55)},    #22 free will
 {"law":((-10,80),50),"ill":((65,10),50)},                                                       #23 Libet
 {"con":((10,0,85),45),"nt":((75,0,0),50),"phy":((20,65,0),55)},                                 #24 personal identity
 {"law":((-20,85),45),"ill":((70,-10),50)},                                                      #25 courtroom
 {"dua":((-10,80),50),"ill":((65,-10),50)},                                                      #26 split brain
 {"ill":((-30,85),40),"con":((75,-10),50)},                                                      #27 introspection
 {"psy":((80,-10),50),"con":((70,0),55),"dsm":((-10,70),50)},                                    #28 psychedelic therapy
 {"psy":((85,30,-40),40),"dsm":((30,75,0),55),"crt":((-40,30,75),40)},                           #29 mental disorder
 {"dsm":((85,-10),45),"psy":((10,70),55)},                                                       #30 categories
 {"dsm":((80,-20),50),"crt":((-30,75),45)},                                                      #31 prolonged grief
 {"psy":((85,-20),45),"crt":((-30,75),45)},                                                      #32 antidepressants
 {"nd":((85,-30),40),"crt":((-30,75),45)},                                                       #33 ADHD
 {"nd":((-30,85),35),"psy":((70,-10),50),"dsm":((65,10),55)},                                    #34 autism
 {"crt":((-30,85),35),"psy":((75,-20),45),"dsm":((65,0),50)},                                    #35 compulsory treatment
 {"con":((80,-10),45),"neu":((-30,75),45),"cli":((-20,70),50)},                                  #36 NDEs
 {"cli":((85,-20),45),"law":((-10,65),55)},                                                      #37 brain death
 {"con":((85,-20),45),"neu":((10,65),55)},                                                       #38 meditation
 {"crt":((-20,80),50),"con":((70,0),55),"neu":((65,20),55)},                                     #39 hypnosis
 {"vet":((85,-10),45),"bio":((20,70),55)},                                                       #40 sentience and moral status
 {"bio":((85,-10),45),"nt":((-10,70),50),"law":((10,65),55)},                                    #41 neurorights
 {"nt":((85,-20),40),"ais":((0,65),55)},                                                         #42 BCIs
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
a("phy","The Physicalist Philosopher","A philosopher of mind who defends physicalism and functionalism.",
 "The mind is what the brain does.",
 "Holds that the mind is physical, that functional organisation is what matters for consciousness, and that free will is compatible with determinism.",
 "Receptive to illusionism, to scepticism about panpsychism, to animalism about personal identity and to doubts about overstretched predictive processing.",
 "Closed to dualism and to the claim that consciousness shows physics is incomplete.")
a("dua","The Dualist-Panpsychist Philosopher","A philosopher who takes the hard problem as the starting point and defends panpsychism.",
 "Explain everything the brain does, and you still haven't explained why it feels like something.",
 "Holds that there is a real hard problem, that panpsychism is a live option and that consciousness stays unified even in split-brain patients.",
 "Receptive to non-physicalism, to integrated information theory, to overflow, to libertarian free will, and to the view that uploads would be copies and Turing tests prove nothing.",
 "Closed to illusionism and to the claim that science will simply dissolve the problem.")
a("neu","The Consciousness Neuroscientist","A cognitive neuroscientist running imaging and adversarial-collaboration experiments on consciousness.",
 "Theories should make risky predictions, and lose sometimes.",
 "Holds that global workspace theory is the strongest current account, that predictive processing is the right framework and that organoid research can proceed under current rules.",
 "Receptive to biological naturalism about AI, to caution about fish and insect pain, to dying-brain explanations of near-death experiences and to moderate claims about meditation.",
 "Closed to theories that cannot be tested and to treating panpsychism as science.")
a("ill","The Illusionist","A philosopher and cognitive scientist who argues that phenomenal consciousness is an introspective illusion.",
 "The magic is in the trick, not in the show.",
 "Holds that experience does not overflow access, that the Turing test is real evidence of intelligence and that introspection is unreliable.",
 "Receptive to higher-order theories, to no free will, to split-brain doubling, to the Libet reading and to neuroscience in sentencing.",
 "Closed to the hard problem as stated and to qualia as basic data.")
a("aim","The AI Lab Researcher","A researcher at a frontier AI lab who works on interpretability and model welfare.",
 "We should know what we are building before we decide it's nobody.",
 "Holds that AI could be conscious soon and that labs should take precautions for AI welfare now.",
 "Receptive to studying model self-reports rather than suppressing them.",
 "Closed to the claim that machine consciousness is impossible in principle.")
a("ais","The AI-Safety Regulator","A senior official at an AI-safety and digital regulator. Institutional archetype.",
 "Users have a right to know they are talking to a machine.",
 "Holds that chatbots' claims of feelings should be designed out or labelled and that AI companions should be restricted, especially for minors.",
 "Receptive to the view that current AI is not conscious, to treating welfare talk as premature, to scepticism about Turing tests and about brain-implant hype.",
 "Closed to companion apps for children without safeguards and to marketing that implies a chatbot is a person.")
a("ani","The Animal Sentience Scientist","A comparative neuroscientist who studies pain and cognition in fish and invertebrates.",
 "Absence of a cortex is not absence of evidence.",
 "Holds that fish feel pain and that consciousness is likely widespread across vertebrates and many invertebrates.",
 "Receptive to the view that pain may not require a cortex in other cases too.",
 "Closed to defining pain so that only mammals can have it.")
a("vet","The Animal Welfare Policy Officer","A government animal welfare policy officer who drafts sentience and farming rules. Institutional archetype.",
 "Where sentience is a realistic possibility, the law should take care.",
 "Holds that invertebrates should be treated as possibly sentient, that octopus farming should be banned and that sentience is the basis of moral status.",
 "Receptive to wide attributions of consciousness and to official evidence reviews.",
 "Closed to farming practices with no humane slaughter method.")
a("cli","The Neurologist","A neurologist specialising in disorders of consciousness and brain death.",
 "Silence at the bedside is not the same as absence.",
 "Holds that new tools can detect consciousness in unresponsive patients, that outsiders should not assume poor quality of life and that brain death is death.",
 "Receptive to dying-brain explanations of near-death experiences and to standardised guidelines.",
 "Closed to withdrawing care on the basis of the bedside examination alone.")
a("bio","The Bioethics Council Member","A member of a national bioethics council that advises government. Institutional archetype.",
 "Our job is to say what the evidence supports, and what we owe in the meantime.",
 "Holds that fetal pain before about 24–28 weeks is unlikely, as official reviews conclude, and that new neurorights are needed.",
 "Receptive to caution about clinical tests of consciousness, to patients' prior wishes, to planning limits for organoids, to grounds of moral status beyond sentience and to scepticism about implant hype.",
 "Closed to policy built on contested science without saying so.")
a("psy","The Biological Psychiatrist","An academic psychiatrist who treats severe mental illness and runs drug trials.",
 "My patients' illnesses are real, and so are their brains.",
 "Holds that mental disorders are brain disorders, that antidepressants work and that psychedelic therapy should be approved with supervision.",
 "Receptive to dimensional research frameworks, to diagnosis and treatment in autism, and to compulsory treatment as a last resort.",
 "Closed to the view that mental illness is a myth.")
a("dsm","The Psychiatric Classification Committee Member","A member of a committee that revises a national or international diagnostic manual. Institutional archetype.",
 "A diagnosis is a tool, and tools should be tested.",
 "Holds that categorical diagnosis should be kept and that prolonged grief disorder belongs in the manuals.",
 "Receptive to the biopsychosocial model, to caution on psychedelic approvals, to autism as a diagnosis and to compulsory treatment with safeguards.",
 "Closed to removing diagnoses without evidence and to changing criteria for marketing reasons.")
a("crt","The Critical Psychiatry Advocate","A psychiatrist and service-user advocate who criticises psychiatric overreach.",
 "Distress is real; the labels and the coercion are the problem.",
 "Holds that coercion in mental health should end and that hypnosis is suggestion, not a special state.",
 "Receptive to mental disorder as social judgement, to the view that antidepressants are overprescribed, to scepticism about grief and ADHD diagnoses and to caution on psychedelics.",
 "Closed to detention and forced treatment as routine tools.")
a("nd","The Neurodiversity Advocate","An autistic self-advocate and researcher who campaigns for neurodiversity.",
 "Nothing about us without us.",
 "Holds that the rise in ADHD diagnoses reflects better recognition and that autism is a difference to be accommodated.",
 "Receptive to ending coercion and to supported decision-making.",
 "Closed to cure-oriented approaches to autism.")
a("law","The Neurolaw Scholar","A legal scholar who studies how neuroscience is used in court.",
 "Brains don't commit crimes; people do.",
 "Holds that Libet-style signals are not decisions and that courts should beware of brain overclaim.",
 "Receptive to compatibilism, to the view that brain death is partly a legal construct and to relying on existing rights for neural data.",
 "Closed to neuroimages as evidence of individual capacity without validation.")
a("con","The Contemplative Teacher","A meditation teacher trained in a Buddhist tradition who works with researchers.",
 "Look for the one who is looking.",
 "Holds that there is no enduring self, that consciousness may continue beyond the brain and that meditation has real benefits.",
 "Receptive to overflow, to careful introspection, to psychedelic therapy and to hypnosis as a distinct state.",
 "Closed to the view that experience is unreal.")
a("nt","The Neurotech Entrepreneur","The founder of a brain-computer interface company.",
 "Every limit of the brain is an engineering problem.",
 "Holds that mind uploading would preserve the person and that brain implants are real and near.",
 "Receptive to AI companions for adults, to psychological continuity and to existing law for neural data.",
 "Closed to bans that would halt neurotech trials.")
assert list(A)==[ID[k] for k in ORDER]
