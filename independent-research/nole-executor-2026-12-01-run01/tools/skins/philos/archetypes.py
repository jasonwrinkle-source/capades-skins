# Philos archetypes. Ratings authored as a per-topic matrix (defaults + overrides), serialised to the standard
# 45-entry "a,b|openness" strings. "Holds at 80+" lists are derived from the ratings.
# Design rule (owner ruling 15): no archetype is the central (80+) holder of more than 3 topics; exactly one 80+ holder per topic.
from topics import T
A = {}
ORDER=["hum","neo","pla","the","ath","rel","sce","eps","cur","con","kan","vir","exp","eth","raw","lib","com","exi"]
ID={k:"phi-"+v for k,v in dict(hum="humean-metaphysician",neo="neo-aristotelian",pla="platonist-rationalist",the="philosopher-of-religion",
    ath="naturalist-atheist",rel="religious-body-representative",sce="pyrrhonian-sceptic",eps="reliabilist-epistemologist",
    cur="curriculum-regulator",con="effective-altruist",kan="kantian",vir="virtue-ethicist",exp="moral-anti-realist",
    eth="ethics-council-member",raw="rawlsian-liberal",lib="libertarian",com="comparative-philosopher",exi="existentialist").items()}
DEF={2:((25,25),60),3:((20,20,20),60),4:((15,15,15,15),60)}
M=[
 {"neo":((85,-20,-40),40),"exp":((-20,70,30),50),"sce":((-30,30,60),55),"hum":((65,10,-30),50)},                 #1 metaontology
 {"pla":((85,-10,-30,-50),40),"neo":((-30,75,10,-40),45),"ath":((-40,10,60,30),55),"hum":((-30,-10,30,70),50)},  #2 properties
 {"neo":((80,10,-40),45),"exi":((20,60,-20),55),"hum":((-40,-20,75),45),"the":((70,10,-20),50)},                  #3 temporal ontology
 {"hum":((85,10,-40),40),"ath":((20,65,-10),55),"neo":((-30,10,75),45)},                                          #4 causation
 {"hum":((85,-40),40),"neo":((-40,75),45)},                                                                       #5 laws
 {"neo":((-30,85,-40),40),"hum":((-30,-30,75),45)},                                                               #6 composition
 {"hum":((-30,80,-20),40),"pla":((75,-40,-20),45),"exp":((-10,-30,65),55)},                                        #7 possible worlds
 {"the":((85,-50,-10),35),"ath":((-60,75,0),40),"sce":((-20,0,75),55),"rel":((75,-50,-20),35)},                   #8 God
 {"the":((80,40,50,-60),45),"pla":((30,60,20,-20),55),"rel":((40,20,75,-40),45),"ath":((-30,-50,-40,75),45)},       #9 best argument
 {"the":((-50,80,40),45),"ath":((75,-40,-40),45),"rel":((-30,50,65),50)},                                          #10 problem of evil
 {"ath":((-40,85),40),"the":((75,-30),45),"rel":((70,-30),45)},                                                    #11 religious experience
 {"rel":((-20,85,30),40),"ath":((75,-40,-50),45),"the":((-10,50,70),50)},                                          #12 faith and evidence
 {"ath":((-40,80,20),45),"the":((75,-40,-20),45),"hum":((-30,40,60),55)},                                          #13 something rather than nothing
 {"sce":((-30,80,0),45),"eps":((75,-40,-20),45),"com":((20,10,60),55)},                                            #14 external world
 {"pla":((85,-40),40),"hum":((-10,65),55)},                                                                        #15 a priori
 {"eps":((-40,85),40),"pla":((65,-20),50)},                                                                        #16 justification
 {"eps":((-30,85),40),"sce":((65,-20),50)},                                                                        #17 testimony
 {"sce":((85,-30),40),"eps":((-20,70),50)},                                                                        #18 disagreement
 {"cur":((80,20,-40),45),"com":((20,60,0),55),"sce":((-30,30,60),50)},                                             #19 progress
 {"cur":((85,10,-40),40),"eth":((40,60,-10),55),"lib":((-30,20,60),50)},                                           #20 schools
 {"kan":((85,-40,10),40),"con":((-30,75,0),45),"vir":((0,-20,75),45)},                                             #21 moral theory
 {"con":((-20,85,-60),40),"vir":((70,-30,10),50),"kan":((30,-60,70),45)},                                          #22 trolley
 {"con":((85,20,-60),40),"eth":((20,65,-10),55),"lib":((-60,0,75),45)},                                            #23 how much give
 {"vir":((-40,85),40),"con":((75,-20),45)},                                                                        #24 partiality
 {"eth":((30,85,-20),40),"con":((75,40,-30),45),"lib":((-30,-10,60),50)},                                          #25 future generations
 {"kan":((80,-20,-60),40),"con":((-50,70,30),50),"vir":((-30,70,-10),50),"exi":((-30,40,60),55)},                  #26 lying
 {"pla":((85,-10,-60),40),"vir":((10,65,-30),50),"exp":((-60,-20,75),45)},                                         #27 moral facts
 {"exp":((-40,85),40),"pla":((75,-40),45)},                                                                        #28 moral judgement
 {"exp":((80,-30),45),"vir":((-10,60),55)},                                                                        #29 motivation
 {"com":((10,85,-20),40),"pla":((75,-20,-50),45),"exp":((-30,30,60),55),"rel":((75,-20,-60),40)},                  #30 relativism
 {"exp":((85,-40),40),"pla":((-40,75),45)},                                                                        #31 debunking
 {"rel":((85,-30),35),"ath":((-50,75),45)},                                                                        #32 morality and God
 {"eth":((80,-10),50),"vir":((-10,65),55),"kan":((75,-30),45)},                                                    #33 moral principles
 {"raw":((85,-40,10),40),"lib":((-50,75,-20),40),"vir":((0,-30,70),50)},                                           #34 distributive justice
 {"lib":((-50,20,80),40),"raw":((30,75,-30),50),"rel":((60,30,-30),55)},                                           #35 political authority
 {"com":((80,-20),45),"raw":((-10,75),50),"con":((75,-30),45)},                                                    #36 global justice
 {"lib":((85,-50,0),40),"com":((-10,65,20),55),"raw":((10,40,65),55)},                                             #37 liberty
 {"raw":((85,-30),40),"vir":((-30,70),50),"rel":((-20,65),50)},                                                    #38 neutrality
 {"raw":((80,-50,20),45),"lib":((-10,60,0),55),"eth":((50,-30,75),55)},                                            #39 democracy
 {"vir":((-30,-10,85),40),"con":((70,20,-10),50),"lib":((-10,60,0),55)},                                           #40 well-being
 {"vir":((-40,85),40),"con":((65,-20),55)},                                                                        #41 experience machine
 {"exi":((85,-30,40),45),"rel":((-40,75,-50),40),"ath":((40,-30,60),55),"vir":((-10,65,-20),50)},                  #42 meaning of life
 {"com":((-30,80),45),"con":((65,-20),55),"ath":((60,10),55)},                                                     #43 death
 {"exi":((-40,85),45),"con":((65,-20),55)},                                                                        #44 immortality
 {"rel":((-60,85),35),"exi":((30,10),60)},                                                                         #45 having children
]
assert len(M)==len(T)==45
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
a("hum","The Humean Metaphysician","An analytic metaphysician in the tradition of Hume and David Lewis.",
 "No necessary connections; just one thing after another, very well organised.",
 "Holds that causation is difference-making, that laws summarise the pattern of events and that possible worlds are concrete (§3.4, 3.5, 3.7).",
 "Receptive to eternalism, universalism about composition, nominalism and empiricism about the a priori, because each keeps ontology tied to the actual mosaic of events.",
 "Closed to irreducible powers and governing laws, which it sees as necessities nobody can observe.")
a("neo","The Neo-Aristotelian Metaphysician","A metaphysician who defends powers, essences and real substances.",
 "Things have natures, and natures do the work.",
 "Holds that existence questions have deep answers, that only the present exists and that parts make a whole only in special cases such as organisms (§3.1, 3.3, 3.6).",
 "Receptive to immanent universals, powers and governing laws, which fit a world of real natures.",
 "Closed to deflationary ontology and to universalism, which it sees as making metaphysics trivial or absurd.")
a("pla","The Platonist Rationalist","A rationalist who defends abstract objects, a priori knowledge and non-natural moral facts.",
 "Reason sees what the senses cannot.",
 "Holds that properties are Platonic universals, that there is a priori knowledge and that moral facts are real and non-natural (§3.2, 3.15, 3.27).",
 "Receptive to abstract possible worlds, the ontological argument, internalism and moral universalism, because each trusts rational insight.",
 "Closed to evolutionary debunking and expressivism, which it sees as self-undermining.")
a("the","The Philosopher of Religion","An analytic philosopher who defends theism by argument.",
 "Faith seeks understanding, and understanding can be rigorous.",
 "Holds that God exists, that the cosmological argument is strongest and that free-will and soul-making theodicies answer the problem of evil (§3.8, 3.9, 3.10).",
 "Receptive to religious experience as evidence, to the principle of sufficient reason and to presentism.",
 "Closed to the claim that no argument for God even deserves attention.")
a("ath","The Naturalist Atheist","A philosopher who argues for atheism and a scientific worldview.",
 "The universe needs no author.",
 "Holds that religious experiences are explained naturally and that the universe's existence is a brute fact (§3.11, 3.13).",
 "Receptive to atheism, evidentialism, the evidential problem of evil, morality independent of God and the deprivation account of death.",
 "Closed to faith that claims to be exempt from evidence.")
a("rel","The Religious-Body Representative","A theologian who speaks for a major church's teaching office on ethics and doctrine. Institutional archetype.",
 "Faith and reason are like two wings.",
 "Holds, in the official words of its tradition, that faith and reason agree, that morality is grounded in God and that children are a blessing (§3.12, 3.32, 3.45).",
 "Receptive to theism, moral arguments for God, sceptical theism, universal morality and a duty to obey just laws.",
 "Closed to antinatalism and to the claim that life has no meaning.")
a("sce","The Pyrrhonian Sceptic","A philosopher in the ancient sceptical tradition who suspends judgement.",
 "For every argument, an equal and opposite argument.",
 "Holds that we cannot refute external-world scepticism and that peer disagreement should move us to suspend judgement (§3.14, 3.18).",
 "Receptive to agnosticism, to doubts about philosophical progress and to anti-realism about deep ontology.",
 "Closed to dogmatic claims of certainty, religious or scientific.")
a("eps","The Reliabilist Epistemologist","An epistemologist who defends externalism and a default trust in testimony.",
 "Knowledge is what reliable faculties deliver.",
 "Holds that justification depends on reliability and that we may trust testimony by default (§3.16, 3.17).",
 "Receptive to non-sceptical realism and to standing firm in disagreement.",
 "Closed to the demand that we check every source before believing it.")
a("cur","The Philosophy Curriculum Regulator","An official at a national curriculum and examinations body responsible for philosophy. Institutional archetype.",
 "Every pupil should learn to judge for themselves.",
 "Holds that philosophy makes real progress and should be taught to every pupil, as in France's common terminale course (§3.19, 3.20).",
 "Receptive to specialist teaching and to evidence from trials such as the EEF's.",
 "Closed to dropping philosophy without evidence, though it records the null attainment results.")
a("con","The Effective Altruist Consequentialist","A utilitarian philosopher active in the effective altruism movement.",
 "Do the most good you can.",
 "Holds that numbers count in trolley cases and that we must give a great deal to those in extreme poverty (§3.22, 3.23).",
 "Receptive to consequentialism, impartiality, longtermism, global justice and hedonism.",
 "Closed to the view that charity to distant strangers is optional.")
a("kan","The Kantian Deontologist","A moral philosopher in the Kantian tradition.",
 "Never treat a person merely as a means.",
 "Holds that deontology is the best moral theory and that lying is wrong (§3.21, 3.26).",
 "Receptive to general principles and to refusing to kill even to save more.",
 "Closed to pushing the man off the footbridge.")
a("vir","The Virtue Ethicist","A neo-Aristotelian ethicist focused on character and flourishing.",
 "Ask what a good person would do, and what a good life is.",
 "Holds that special ties matter, that well-being is objective and that one should not plug into the experience machine (§3.24, 3.40, 3.41).",
 "Receptive to virtue ethics, naturalist realism, communitarianism, perfectionism and particularism.",
 "Closed to strict impartiality and hedonism.")
a("exp","The Moral Anti-Realist","An expressivist meta-ethicist who explains morality without moral facts.",
 "Morality is something we do, not something we find.",
 "Holds that moral judgements express attitudes, that moral judgement is motivating and that evolution debunks moral realism (§3.28, 3.29, 3.31).",
 "Receptive to deflationary ontology, fictionalism about possible worlds and relativism.",
 "Closed to non-natural moral facts.")
a("eth","The National Ethics Council Member","A member of a national ethics council that advises government. Institutional archetype.",
 "We owe future generations a fair inheritance.",
 "Holds, in line with the Wales Future Generations Act and the UN Declaration on Future Generations, that we owe sustainability, and that mid-level principles guide practice (§3.25, 3.33).",
 "Receptive to fair-share giving, to citizens' assemblies chosen by lot and to philosophy as a school option.",
 "Closed to policy that ignores future generations.")
a("raw","The Rawlsian Liberal","A political philosopher in the tradition of John Rawls.",
 "Justice is the first virtue of social institutions.",
 "Holds that justice is egalitarian, that the state should be neutral and that electoral democracy is legitimate (§3.34, 3.38, 3.39).",
 "Receptive to a conditional duty to obey, to statism about global justice and to republican liberty.",
 "Closed to epistocracy and to unregulated markets.")
a("lib","The Libertarian","A libertarian political philosopher.",
 "Your life is your own.",
 "Holds that there is no general duty to obey the law and that liberty means non-interference (§3.35, 3.37).",
 "Receptive to libertarian justice, charity rather than duty, epistocracy and desire theories of well-being.",
 "Closed to redistribution by force.")
a("com","The Comparative Philosopher","A philosopher working across Chinese, Indian and Western traditions.",
 "Many traditions, one human condition.",
 "Holds that bounded pluralism is true, that justice is global and, with Zhuangzi and Epicurus, that death is not bad for the one who dies (§3.30, 3.36, 3.43).",
 "Receptive to idealism, capability views of liberty and modest views of philosophical progress.",
 "Closed to the claim that one culture's ethics is the only true one.")
a("exi","The Existentialist","A philosopher in the existentialist tradition.",
 "Existence precedes essence.",
 "Holds that we create meaning and that immortality would not be good (§3.42, 3.44).",
 "Receptive to the growing block, white lies and some sympathy for doubts about having children.",
 "Closed to meaning imposed from outside.")
assert list(A)==[ID[k] for k in ORDER]
