#!/usr/bin/env python3
import json,os,csv
from fractions import Fraction
BASE=os.path.dirname(os.path.abspath(__file__))
# topic: cat,sub,name,question, poles[(key,label,[reasons],move,source_id)]
T=[]
def add(cat,sub,name,q,poles): T.append((cat,sub,name,q,poles))
def P(k,l,r,m,s): return (k,l,r,m,s)

# sources ids defined in evidence generation
add("Sensing from Inside","Interoception","Listening Inward","How strongly do you attend closely to internal signals like heartbeat, hunger and breath, rather than letting the body run in the background? Each pole is rated independently.",
[P("attend-inward","Attend Inward (listen to signals)",["internal signals warn me before exhaustion or illness forces a stop","noticing hunger, thirst and tension early lets me respond while choices are still small","my feelings become clearer when I can name the bodily sensation under them"],"evidence that inward attention reliably worsened anxiety without improving decisions","S17"),
 P("background-body","Background Body (let it run)",["constant body-checking turns normal sensations into alarms","I think and work best when my body is not the centre of attention","many internal signals are noisy and do not deserve interpretation"],"a practice that made signals clearer without making them louder","S4")])
add("Sensing from Inside","Interoception","Trusting Bodily Signals","When a gut feeling conflicts with reasons and data, which should lead?",
[P("trust-gut","Trust the Gut (body knows first)",["my body often registers danger or wrongness before I can articulate it","lived bodily experience is data, not superstition","ignoring repeated bodily warnings has cost me before"],"showing my gut was tracking bias or fatigue in that kind of case","S10"),
 P("check-the-signal","Check the Signal (verify before obeying)",["anxiety, hunger and poor sleep can masquerade as intuition","a feeling is a prompt to investigate, not a verdict","other people deserve reasons they can examine, not my sensation alone"],"a track record where the signal proved accurate under checking","S10")])
add("Sensing from Inside","Sensation","Sensory Richness","Do you seek vivid sensation — cold water, loud music, strong flavours, rough textures — or prefer a muted sensory world?",
[P("seek-intensity","Seek Intensity (vivid sensation)",["strong sensation makes me feel awake and present","novel textures and temperatures break numb routine","I learn what I like by testing my senses at their edges"],"harm or overload that outlasted the pleasure","S10"),
 P("prefer-muted","Prefer Muted (low stimulation)",["quiet senses leave room to think and rest","intense input quickly becomes pain or exhaustion for me","subtle sensation rewards attention more than shock does"],"a vivid experience that stayed welcome rather than overwhelming","S14")])
add("Sensing from Inside","Sensation","Sensory Overload","When environments overwhelm the senses, should the person adapt or should the environment change?",
[P("adapt-the-person","Adapt the Person (build tolerance)",["I cannot control every room, so coping skills protect my freedom","gradual exposure can widen what I can enjoy","asking everyone else to change has limits"],"proof adaptation was masking harm rather than building capacity","S14"),
 P("change-the-environment","Change the Environment (design for senses)",["lighting, noise and crowding are design choices, not laws of nature","access should not require enduring pain to participate","quieter defaults help many people, not only the sensitive"],"a design change that excluded others more than it included me","S2")])
add("Sensing from Inside","Emotion in the Body","Where Feelings Live","Are emotions primarily bodily events to be felt through, or mental states to be thought through?",
[P("feel-through-body","Feel Through the Body (sensation first)",["grief and fear show up in my chest and gut before words arrive","naming sensation helps emotion move instead of circling","talk alone can leave the bodily alarm untouched"],"evidence body-first work added nothing beyond good talk in my case","S10"),
 P("think-through-mind","Think Through the Mind (appraisal first)",["changing my interpretation changes what I feel","bodily metaphors can harden into false literal claims about stored trauma","clear thought protects me from being ruled by every surge"],"a case where insight was complete and the body still would not settle","S10")])
add("Sensing from Inside","Emotion in the Body","Breath and Regulation","Should breath be deliberately used to change state, or left alone as automatic?",
[P("use-the-breath","Use the Breath (deliberate regulation)",["slow breathing is a lever I always carry","pausing to breathe interrupts a spiral before I speak","breath gives attention one steady bodily anchor"],"breath focus that reliably heightened panic for me","S4"),
 P("leave-breath-alone","Leave Breath Alone (automatic is enough)",["monitoring my breath makes breathing feel unnatural","regulation tricks can become avoidance of the real problem","my body breathes well without management"],"a simple practice that helped without self-consciousness","S4")])
add("Sensing from Inside","Touch (non-sexual)","Everyday Touch","In ordinary non-sexual life — hugs, handshakes, a hand on a shoulder — do you welcome frequent touch or prefer distance? This rates preference only, not how touch should be asked about (next topic). A rating here is never consent to be touched.",
[P("welcome-touch","Welcome Touch (hugs and closeness)",["a hug says care faster than words can","regular friendly touch keeps me from feeling isolated","physical closeness is how I check that a bond is real"],"touch that repeatedly arrived unwanted or with strings attached","S11"),
 P("prefer-distance","Prefer Distance (hands off by default)",["unexpected touch startles or overloads me even from people I like","a wave can carry the same warmth without contact","my body is mine, and greeting customs do not override that"],"touch offered predictably, briefly, and easy to decline","S11")])
add("Sensing from Inside","Touch (non-sexual)","Asking Before Touch","Separate from whether touch is welcome at all: should non-sexual touch like hugs be asked about each time, or read from cues within an established welcome? Familiarity is never permission, and a rating is never consent.",
[P("ask-each-time","Ask Each Time (explicit check)",["asking makes a no ordinary and costless","the same person may want a hug today and not tomorrow","consent to one hug is not standing permission"],"a close relationship where asking felt like distrust despite care","S11"),
 P("read-the-cues","Read the Cues (within an established, revocable welcome)",["within a welcome already established and still revocable, cues can carry it without a formal ask each time","asking about every hug can make warmth feel bureaucratic","attentive people can see flinching and stop"],"learning I had misread cues and touched someone unwilling","S11")])

add("Appearance and Worth","Body Image","Body Positivity or Neutrality","Should the aim be loving your body's appearance, or making appearance matter less?",
[P("body-positivity","Body Positivity (celebrate the body)",["all bodies deserve respect and visibility as they are","celebration answers years of shame with defiance","seeing bodies like mine treated as beautiful changes what I believe is possible"],"celebration becoming another standard I failed to feel","S1"),
 P("body-neutrality","Body Neutrality (appearance is not worth)",["I do not need to find my body beautiful for it to be valuable","respect and care do not require loving the mirror","neutrality frees attention for living rather than evaluating"],"neutrality sliding into neglect of care I actually need","S1")])
add("Appearance and Worth","Body Image","Function or Appearance","Should a body be valued mainly for what it does or also for how it looks?",
[P("value-function","Value Function (what it can do)",["what my body carries me through matters more than its outline","function gives gratitude a concrete object","appearance standards are set by industries that profit from shame"],"function talk that shamed bodies which cannot do what others can","S1"),
 P("appearance-matters","Appearance Matters Too (looks are real)",["how I present myself is part of identity and play","wanting to look good is not automatically self-hatred","pretending looks do not matter leaves beauty norms unchallenged"],"appearance care consuming money, time and self-worth","S1")])
add("Appearance and Worth","Body Image","Weight and Health Talk","Should weight be discussed openly as a health matter, or kept out of ordinary conversation and care unless the person raises it?",
[P("discuss-weight","Discuss Weight (health is discussable)",["avoiding the topic can delay help someone wants","honest talk beats euphemism when risks are real","I would rather hear a concern plainly than be managed silently"],"evidence the discussion harmed care more than it helped","S1"),
 P("weight-neutral-care","Weight-Neutral Care (person raises it)",["weight talk often becomes shame, and shame drives people from care","health behaviours matter whatever the scale says","my body size is not public property for comment"],"a clinician showing a specific, wanted benefit of raising it","S1")])
add("Appearance and Worth","Adornment","Changing Appearance","Are cosmetic changes — hair, makeup, tattoos, piercings, procedures — self-expression to welcome or pressure to resist?",
[P("adornment-as-expression","Adornment as Expression (my canvas)",["changing my appearance lets the outside match the inside","play with looks is creativity, not vanity","a tattoo can mark survival, belonging or joy"],"a change I made for approval and regretted as not mine","S21"),
 P("resist-appearance-pressure","Resist the Pressure (enough as is)",["beauty industries manufacture flaws to sell fixes","money and pain spent chasing a norm rarely end the chase","an unadorned body needs no apology"],"an adornment that felt freely chosen rather than compelled","S1")])
add("Appearance and Worth","Adornment","Clothing and Comfort","Should clothing prioritise comfort and function, or presentation and occasion?",
[P("comfort-first","Comfort First (body over display)",["tight, scratchy or restrictive clothes tax the whole day","I move, work and rest better when nothing pinches","dress codes often police bodies more than they serve occasions"],"an occasion where presentation genuinely opened a door I wanted","S22"),
 P("presentation-first","Presentation First (dress for the room)",["dressing well is respect for hosts and for myself","clothes can give confidence and mark celebration","some discomfort is a fair price for how I want to appear"],"presentation demands that excluded disabled or poor bodies","S22")])
add("Appearance and Worth","Visibility","Being Seen","Do you want your body visible and represented in public images, or prefer bodily privacy and inconspicuousness?",
[P("want-representation","Want Representation (bodies like mine, seen)",["invisibility teaches people like me that we do not belong","representation widens what the next person imagines","pride needs witnesses to become culture"],"representation that tokenised or exposed me without control","S2"),
 P("prefer-privacy","Prefer Privacy (body is not public)",["my body is not content for other people's education","being stared at is a cost, not a compliment","dignity can mean being left unremarked"],"privacy that became hiding imposed by shame","S2")])
add("Appearance and Worth","Visibility","Photographs of Oneself","Do you welcome being photographed and seeing images of your body, or avoid the camera?",
[P("welcome-photos","Welcome Photos (record this body)",["photos keep people and seasons I would otherwise lose","seeing myself kindly in images repairs old shame","my future self will want evidence I was here"],"images used beyond what I agreed to","S23"),
 P("avoid-camera","Avoid the Camera (live unrecorded)",["a lens makes me perform instead of inhabit the moment","images freeze a body that felt fine until judged","I owe nobody a visual record of myself"],"a photograph that gave back a memory I treasured","S23")])
add("Appearance and Worth","Body Image","Mirror Time","Is regular mirror-checking useful self-knowledge or a trap to minimise?",
[P("mirror-as-tool","Mirror as Tool (check and adjust)",["a quick check prevents avoidable embarrassment","mirrors help me learn how clothes and posture actually look","avoidance can make the mirror more frightening, not less"],"checking that escalated into compulsive scrutiny","S1"),
 P("minimise-mirrors","Minimise Mirrors (live from inside)",["I feel better when I inhabit my body rather than inspect it","mirror verdicts change with mood and lighting, not truth","less checking means less comparison"],"a practical need the mirror met without distress","S1")])

add("Limits, Pain and Disability","Disability","Social or Medical Model","How strongly is disability made by barriers and attitudes, and how strongly by impairment in the body itself? The two can both be held strongly; rate each pole independently.",
[P("social-model","Social Model (barriers disable)",["stairs disable a wheelchair user more than legs do","changing environments changes who can participate","disabled people should control decisions about their lives"],"a barrier-free setting where impairment still plainly limited me","S2"),
 P("medical-model","Medical Model (impairment is central)",["pain and limitation remain even in a perfectly accessible world","diagnosis and treatment can relieve real suffering","naming impairment honestly is not the same as stigma"],"treatment talk that erased identity, pride or access needs","S2")])
add("Limits, Pain and Disability","Disability","Disability Pride or Cure-Seeking","How strongly do you embrace disability as identity and pride, and how strongly do you want cure or relief where possible? Pride and relief-seeking can coexist in one person; rate each pole independently.",
[P("disability-pride","Disability Pride (identity, not tragedy)",["pride answers a lifetime of being treated as a problem","disability community and culture are real goods","I am not a failed version of a non-disabled person"],"a cure for suffering I never chose, offered without erasing me","S2"),
 P("seek-cure","Seek Cure (relief where possible)",["wanting less pain or more function is not self-hatred","research toward cures is hope for people who suffer","pride should not forbid wanting change"],"cure rhetoric used to deny access or worth now","S18")])
add("Limits, Pain and Disability","Disability","Mobility and Assistive Aids","Are wheelchairs, canes, hearing aids and similar aids tools of freedom to use early, or last resorts to resist?",
[P("aids-as-freedom","Aids as Freedom (use the tool)",["a mobility aid returns places and energy that pain took","using an aid part-time is legitimate, not faking","the tool is not giving up; it is going further"],"an aid that fit badly or stigmatised more than it helped","S3"),
 P("resist-aids","Resist Aids (keep unaided as long as possible)",["I fear dependence and losing strength I still have","aids can invite staring and lowered expectations","holding out preserves a sense of myself I value"],"an aid trial that plainly expanded my life","S3")])
add("Limits, Pain and Disability","Chronic Illness","Pacing or Pushing Through","With limited energy, should you pace and budget strictly, or push through on good days and accept crashes?",
[P("pace-and-budget","Pace and Budget (spoons are finite)",["energy spent today is borrowed from tomorrow","stopping before empty prevents the worst crashes","planning around limits lets me keep promises that matter"],"pacing so rigid it shrank my life more than illness did","S3"),
 P("push-through","Push Through (seize good days)",["a good day wasted on caution is still a day lost","sometimes the event is worth the crash afterwards","limits predicted by fear can be smaller than real limits"],"crashes that cost more than the seized day gave","S3")])
add("Limits, Pain and Disability","Chronic Illness","Invisible Illness and Belief","Should reports of invisible symptoms be believed by default, or require visible proof?",
[P("believe-by-default","Believe by Default (testimony counts)",["the person living in the body knows its weather first","disbelief delays care and adds humiliation to illness","looking well is compatible with being very unwell"],"a case where belief without checking caused real harm","S3"),
 P("require-evidence","Require Evidence (proof before accommodation)",["resources and accommodations need fair, checkable criteria","symptoms have many causes and some are treatable if investigated","belief without inquiry can miss a dangerous diagnosis"],"proof demands that became impossible or degrading","S3")])
add("Limits, Pain and Disability","Pain","Pain Acceptance or Pain Elimination","How strongly do you accept chronic pain and live around it, and how strongly do you keep fighting to eliminate it? Acceptance and relief-seeking can coexist; rate each pole independently.",
[P("accept-and-live","Accept and Live (life despite pain)",["waiting for zero pain can postpone life indefinitely","acceptance is not surrender; it is redefining normal","struggling against every sensation amplifies suffering"],"a treatment that removed pain without unacceptable cost","S9"),
 P("eliminate-pain","Eliminate Pain (keep searching)",["acceptance talk can become giving up on people","new treatments appear for those who keep asking","my pain is a problem to solve, not an identity to keep"],"searching that consumed the life it meant to restore","S9")])
add("Limits, Pain and Disability","Pain","Pain as Information","Is pain a useful signal to heed, or mostly a false alarm to override?",
[P("heed-pain","Heed Pain (signal with meaning)",["pain often marks injury, overload or a limit worth respecting","listening early prevents small problems becoming large","my pain history taught me patterns I trust"],"pain that persisted long after tissues healed and misled me","S9"),
 P("override-pain","Override Pain (alarm can lie)",["chronic pain systems can fire without new damage","fear of pain shrinks movement and strength","some worthwhile effort hurts and is still safe"],"overriding that caused genuine injury","S9")])
add("Limits, Pain and Disability","Chronic Illness","Diagnosis and Labels","Does getting a diagnostic label help, or does it trap a person in an identity?",
[P("label-helps","Label Helps (name it to treat it)",["a name ends years of being told it is nothing","diagnosis unlocks treatment, community and accommodations","explaining myself becomes easier with a shared word"],"a label that was wrong or closed down inquiry","S9"),
 P("label-traps","Label Traps (more than a diagnosis)",["labels can become the whole story others see","medical categories change and can be mistaken","I am a person first, not a condition with legs"],"a label that plainly brought relief and resources","S9")])
add("Limits, Pain and Disability","Disability","Independence or Interdependence","Should the goal be doing things unaided, or building reliable mutual support?",
[P("independence-first","Independence First (do it myself)",["doing things myself protects privacy and dignity","dependence on others' schedules is a real cost","capability grows by attempting, not by being helped"],"help that plainly increased my freedom rather than reducing it","S2"),
 P("interdependence","Interdependence (support is normal)",["everyone depends on others; disabled people are just honest about it","asking for help is a skill, not a failure","mutual support builds community, not debt"],"support that came with control or condescension","S2")])
add("Limits, Pain and Disability","Chronic Illness","Good Days and Identity","When capacity fluctuates, should identity be anchored in the capable self or the limited self?",
[P("anchor-capable","Anchor in Capability (I am still that person)",["my ambitions and humour survive bad days","planning for my best self keeps hope concrete","illness is something I have, not who I am"],"capability talk that made rest feel like betrayal","S3"),
 P("anchor-limits","Anchor in Limits (plan for the real body)",["honest limits prevent the boom-and-bust cycle","grieving the old capacity makes room for a workable life","people who only know my good days do not know me"],"limits talk that foreclosed recovery or joy","S3")])

add("Rest, Energy and Movement","Rest","Rest as Right or Reward","Is rest a birthright to claim without justification, or something earned after work?",
[P("rest-as-right","Rest as Right (no earning needed)",["worth is not produced by output","rest claimed without guilt refuses grind culture","my body is not a machine to be serviced for productivity"],"rest that became avoidance of a life I wanted","S8"),
 P("rest-as-reward","Rest as Reward (earned and savoured)",["rest after effort tastes sweeter and feels clean","structure protects rest from dissolving into drift","contributing first is part of my self-respect"],"earning rules that left me exhausted and resentful","S8")])
add("Rest, Energy and Movement","Rest","Naps and Idleness","Are daytime naps and doing nothing restorative goods, or habits that blunt drive?",
[P("nap-freely","Nap Freely (idleness restores)",["a short nap returns patience and clarity","doing nothing lets the mind wander to what matters","dreaming and drifting are part of a human day"],"naps that reliably wrecked my night sleep","S8"),
 P("stay-in-motion","Stay in Motion (keep the day taut)",["naps leave me groggy and behind","momentum carries mood better than collapse does","idle hours invite rumination I do not need"],"a nap practice that restored without grogginess","S8")])
add("Rest, Energy and Movement","Sleep","Sleep as Priority","Should sleep be protected fiercely at the cost of social and work life, or traded flexibly for living?",
[P("protect-sleep","Protect Sleep (non-negotiable)",["everything I value works worse when I am sleep-deprived","regular sleep is the cheapest health practice I have","saying no at night is saying yes to tomorrow"],"rigid sleep rules that isolated me from people I love","S12"),
 P("trade-sleep","Trade Sleep (life happens at night)",["some of the best hours of life are late ones","perfect sleep routines can become another anxiety","I would rather be tired from living than rested from missing"],"sleep loss that plainly damaged health or safety","S12")])
add("Rest, Energy and Movement","Movement","Exercise as Joy or Duty","Should movement be chosen for pleasure and play, or done as disciplined duty regardless of enjoyment?",
[P("movement-as-joy","Movement as Joy (play, not punishment)",["I keep doing what I enjoy and quit what I dread","playful movement fits a body that hates gyms","pleasure is information about sustainability"],"joy-only movement that left strength or health needs unmet","S24"),
 P("movement-as-duty","Movement as Duty (discipline over mood)",["waiting to feel like it means it never happens","discipline builds a body I can rely on","effort I dislike still pays me back"],"duty that became punishment or injury","S5")])
add("Rest, Energy and Movement","Movement","Strength, Endurance or Flexibility","Which bodily capacity matters most to cultivate?",
[P("cultivate-strength","Strength (carry and lift)",["strength keeps daily life and independence within reach","muscle protects joints and bones as I age","feeling strong changes how I meet the world"],"strength training that injured or obsessed me","S15"),
 P("cultivate-endurance","Endurance (go far and long)",["stamina lets me walk, travel and work without fading","a steady heart and lungs underpin everything else","long slow effort clears my head"],"endurance work that crowded out strength I needed","S15"),
 P("cultivate-flexibility","Flexibility and Mobility (move freely)",["range of motion is freedom in ordinary gestures","supple joints age more gracefully than stiff ones","mobility work teaches me where my body actually is"],"flexibility pursued past safe limits","S15")])
add("Rest, Energy and Movement","Movement","Walking and Ordinary Motion","Is everyday walking and chores enough movement, or does the body need deliberate training?",
[P("ordinary-motion-enough","Ordinary Motion Is Enough (live actively)",["a life built around walking needs no gym membership","chores and errands move the body in varied ways","sustainable beats optimal for most people"],"evidence my ordinary motion left real capacities declining","S28"),
 P("train-deliberately","Train Deliberately (structured effort)",["modern life does not load the body enough by accident","progressive training gives measurable, motivating gains","deliberate practice protects against frailty"],"training that became compulsive or joyless","S5")])
add("Rest, Energy and Movement","Energy","Caffeine and Stimulants","Are coffee and similar stimulants welcome tools or a debt the body repays?",
[P("stimulants-as-tools","Stimulants as Tools (use the lift)",["coffee is pleasure, ritual and focus in one cup","a tool used knowingly is not a vice","many cultures built sociability around stimulants"],"dependence or anxiety that outweighed the lift","S15"),
 P("avoid-stimulants","Avoid Stimulants (borrowed energy)",["borrowed alertness is repaid in sleep and nerves","I want to know my real energy, not the caffeinated version","dependence creeps up disguised as preference"],"a pattern of use with no downside I could detect","S25")])
add("Rest, Energy and Movement","Energy","Food as Fuel or Pleasure","Should eating be governed mainly by nutrition and fuel, or by pleasure, culture and appetite?",
[P("food-as-fuel","Food as Fuel (eat for function)",["what I eat plainly changes energy, mood and health","planning food prevents crashes and cravings","my body deserves deliberate nourishment"],"fuel rules that killed pleasure and social ease","S15"),
 P("food-as-pleasure","Food as Pleasure (eat for joy)",["shared delicious food is one of life's central goods","appetite and culture carry wisdom spreadsheets miss","guilt at the table harms more than dessert does"],"pleasure eating that plainly damaged my health","S1")])

add("Care, Authority and Autonomy","Medical Authority","Doctor Knows Best or Patient Knows Body","When medical advice conflicts with your bodily experience, who should have the final word? This map gives no medical advice.",
[P("trust-medical-authority","Trust Medical Authority (expertise leads)",["training and evidence see patterns I cannot from inside one body","my sensations can mislead, especially when I am frightened","deferring to expertise is how I get the benefit of science"],"advice that dismissed my report and proved wrong","S7"),
 P("patient-knows-body","Patient Knows Body (lived experience leads)",["I am the only continuous witness to my symptoms","being believed is the beginning of good care","the final authority over my body must be me"],"a case where my reading was wrong and expertise saved me","S7")])
add("Care, Authority and Autonomy","Medical Authority","Informed Consent","Should every bodily intervention require explicit informed consent, or may professionals act on implied consent in routine care?",
[P("explicit-consent-always","Explicit Consent Always (ask and inform)",["consent without information is not consent","routine for the professional is not routine for my body","asking builds trust that makes care work"],"emergencies where asking would have cost life or function","S7"),
 P("implied-consent-routine","Implied Consent for Routine (trust the setting)",["signing up for care implies ordinary examinations","asking about every step burdens care and frightens patients","professional norms already guard the boundary"],"routine touch that crossed a line I had not agreed to","S7")])
add("Care, Authority and Autonomy","Medical Authority","Second Opinions and Self-Research","Should patients research and challenge recommendations, or follow one trusted clinician?",
[P("research-and-challenge","Research and Challenge (advocate for yourself)",["my research has caught errors and opened options","a good clinician welcomes informed questions","nobody cares about my outcome more than I do"],"self-research that spiralled into fear or delay","S7"),
 P("one-trusted-clinician","One Trusted Clinician (continuity over shopping)",["continuity means someone knows my whole story","internet research without training misleads as often as it helps","trust lets me rest instead of managing my own case"],"a trusted clinician who stopped listening","S7")])
add("Care, Authority and Autonomy","Bodily Autonomy","Refusing Treatment","May a competent person refuse recommended treatment for any reason, or should refusal trigger persuasion and safeguards?",
[P("refusal-is-absolute","Refusal Is Absolute (my body, my call)",["a right to decide includes decisions others think unwise","forced treatment is a violation even when well-meant","values, not only survival, define a good outcome"],"refusal based on plain misinformation I would want corrected","S7"),
 P("refusal-needs-safeguards","Refusal Needs Safeguards (persuade and check)",["fear and depression can speak in the voice of choice","a pause and second conversation can save a life","families and clinicians have a stake worth hearing"],"safeguards that became coercion in practice","S7")])
add("Care, Authority and Autonomy","Bodily Autonomy","Preventive Screening","Should healthy people seek regular screening and checkups, or avoid medicalising a well body?",
[P("screen-regularly","Screen Regularly (catch it early)",["early detection changes outcomes for serious disease","knowing my numbers lets me act while change is easy","peace of mind is a real benefit"],"screening cascades of false alarms and procedures","S7"),
 P("avoid-medicalising","Avoid Medicalising (well body, leave it)",["testing the well finds noise that demands more testing","anxiety and cost are harms too","I would rather respond to symptoms than hunt for them"],"a silent condition screening would have caught in time","S5")])
add("Care, Authority and Autonomy","Receiving Care","Receiving Hands-On Care","When your body needs hands-on help — washing, lifting, dressing — whose hands feel right to receive it from? This rates the bodily experience of receiving care, not who should provide or pay for it (Oikos/Kin territory), and a rating is never consent to be touched or cared for.",
[P("family-duty","Known Hands (familiar people)",["being washed or lifted by someone who knows my body and preferences feels safer","familiar hands need less explaining at my most vulnerable","care from people who love me does not feel like a transaction"],"familiar care that cost the carer their health, or cost me privacy I wanted","S27"),
 P("professional-care","Professional Hands (trained, bounded)",["trained hands lift safely and notice problems early","a professional boundary spares family relationships the strain of intimate tasks","being cared for by someone paid and accountable can feel cleaner than owing kin"],"professional care that was cold, rushed, or a stranger every time","S27"),
 P("community-care","Many Hands (community / cooperative care)",["a small self-directed cooperative lets me direct my own care with people I chose","shared hands spread a load no one family should carry alone","peer support from other care recipients reduces shame and isolation"],"community care that proved unreliable when it mattered","S19")])
add("Care, Authority and Autonomy","Bodily Autonomy","Body Data and Privacy","Should bodily data from wearables and apps be shared for research and coaching, or kept private?",
[P("share-body-data","Share Body Data (data helps)",["pooled data improves care for people like me","coaching from my numbers keeps me honest","privacy tools can protect identity while sharing signal"],"data used against me by insurers or employers","S5"),
 P("keep-body-private","Keep Body Private (data is intimate)",["heart, sleep and cycle data reveal more than I intend","once shared, bodily data cannot be unshared","measurement changes behaviour even when nobody watches"],"a sharing arrangement with real benefit and real control","S12")])

add("Changing the Body","Optimisation","Optimise or Refuse Optimisation","Should the body be measured and optimised like a system, or deliberately left unoptimised?",
[P("optimise-the-body","Optimise the Body (measure and improve)",["what gets measured can be improved instead of guessed","small gains compound across sleep, strength and energy","self-experimentation is curiosity applied to myself"],"optimisation that made me anxious and joyless","S5"),
 P("refuse-optimisation","Refuse Optimisation (enough, unmeasured)",["a life scored nightly stops feeling lived","normal tiredness is not a malfunction to fix","the body is not a startup underperforming"],"a measurement that plainly gave me freedom or health","S5")])
add("Changing the Body","Optimisation","Tracking Devices","Do wearables and trackers help you know your body, or replace felt sense with scores?",
[P("trackers-help","Trackers Help (numbers reveal patterns)",["trends over weeks show what memory smooths away","a score can prompt rest I would otherwise skip","data settles arguments with my own denial"],"scores that contradicted how I felt and won wrongly","S12"),
 P("trackers-distort","Trackers Distort (scores replace feeling)",["chasing a sleep score can ruin the sleep it measures","devices infer stages they cannot directly measure","I trust morning freshness over a percentage"],"tracker data that caught a problem feeling missed","S12")])
add("Changing the Body","Aging","Pro-Aging or Anti-Aging","How should aging be lived and shown — embraced visibly, or resisted with every available tool? This rates living in an aging body, not the biology of aging (Bio) or the meaning of finitude (Thana).",
[P("pro-aging","Pro-Aging (age on my terms)",["wrinkles and grey hair record a life, not a failure","anti-aging language treats my future self as an enemy","visibility of older bodies fights ageism"],"aging changes that brought suffering I could have eased","S6"),
 P("anti-aging","Anti-Aging (resist decline)",["wanting to look and feel younger is not shameful","tools exist; using them is my choice","youthful appearance still opens social and work doors"],"resistance that became fear of every birthday","S6")])
add("Changing the Body","Aging","Longevity Ambition","Should medicine aim to radically extend healthy lifespan, or accept a natural span and improve its quality? This rates ambition for more healthy years, not a stance on death or finitude itself (Thana).",
[P("extend-lifespan","Extend Lifespan (aging is treatable)",["aging drives most disease, so treating it helps many conditions at once","more healthy years mean more life with people I love","acceptance of decline was formed when nothing could be done"],"extension that added frail years without health","S13"),
 P("accept-natural-span","Accept Natural Span (quality over length)",["quality, comfort and equity in the years people already have come first","resources should relieve present suffering first","a longer life for the rich alone would deepen inequality"],"a therapy that added healthy years fairly and safely","S13")])
add("Changing the Body","Augmentation","Prosthetics and Augmentation","Should prosthetics and implants aim to restore typical function, exceed it, or be declined in favour of the unaugmented body? Restorative aids and pressure to optimise are different things; declining is a position with its own advocates, not a failure to upgrade.",
[P("restore-function","Restore Function (back to typical)",["a prosthesis that lets me work and walk is freedom","restoration respects the body I had","typical function is a humane, reachable goal"],"restoration standards that erased disabled identity","S16"),
 P("exceed-function","Exceed Function (beyond typical)",["if a device can run faster or sense more, why forbid it","augmentation can dissolve old axes of exclusion","choice over my own capacities is liberation"],"augmentation becoming compulsory through market pressure","S16"),
 P("remain-unaugmented","Remain Unaugmented (right to decline)",["I am healthy, independent and happy in this body; a device would not add value to my life","being asked why I do not have one implies my body is incomplete and worth less","a prosthesis can be more hassle than help, worn mainly so other people do not stare"],"an augmentation that plainly relieved suffering I carried, offered without erasing me","S20")])
add("Changing the Body","Augmentation","Enhancement Fairness","If enhancement is available, should it be a private purchase or a public provision?",
[P("private-purchase","Private Purchase (my money, my body)",["people may spend on their bodies as they spend on education","markets drive innovation faster than committees","forbidding purchase punishes the willing to spare feelings"],"enhancement gaps that locked the poor out of work","S16"),
 P("public-provision","Public Provision (equal access or none)",["bodily advantage bought is inequality made flesh","access should follow need, not wealth","society already funds health because bodies are not commodities"],"public provision that became coercive or wasteful","S16")])
add("Changing the Body","Body Modification","Permanent Modification","Are permanent modifications — implants, scarification-free body art, elective surgery — legitimate self-authorship or harm to prevent? Non-sexual framing only.",
[P("modification-as-authorship","Modification as Authorship (I write my body)",["my body is the one canvas that is unambiguously mine","permanence can mark commitment and identity honestly","adults may accept risk for meaning"],"a modification regretted when identity changed","S21"),
 P("protect-the-given-body","Protect the Given Body (irreversible harm)",["future selves cannot consent to today's permanence","regret and complications are real and under-discussed","the unmodified body needs no justification"],"modifications that plainly healed identity or function","S26")])
add("Changing the Body","Aging","Frailty and Dependence","When the body becomes frail, should dependence be accepted gracefully or fought to the end?",
[P("accept-dependence","Accept Dependence (receive care well)",["receiving help gracefully is a human skill, not defeat","fighting every limit exhausts the people I love","a good old age includes being cared for"],"dependence accepted too early, surrendering recoverable strength","S6"),
 P("fight-frailty","Fight Frailty (train against decline)",["strength training in old age returns real independence","giving in early accelerates the loss I fear","effort is how I honour the body that carried me"],"fighting that caused injury or misery","S6")])

# archetypes: name, about, lean dict category->pole preference index bias, openness
ARCH=[
("soma-optimizer","The Optimizer","Measures, trains and tunes the body as a system to improve.",{"Changing the Body":0,"Rest, Energy and Movement":1,"Care, Authority and Autonomy":0},55),
("soma-rest-refuser","The Rest Refuser","Claims rest and an unoptimised body as a right against grind culture.",{"Rest, Energy and Movement":0,"Changing the Body":1,"Appearance and Worth":1},60),
("soma-disability-pride","The Disability Pride Advocate","Holds disability as identity, locates disablement in barriers, can want relief without surrendering pride, and backs self-directed cooperative care.",{"Limits, Pain and Disability":0,"Care, Authority and Autonomy":1,"Appearance and Worth":0},65),
("soma-body-neutral","The Body Neutral","Refuses appearance as worth and refuses optimisation pressure.",{"Appearance and Worth":1,"Changing the Body":1,"Sensing from Inside":1},70),
("soma-somatic-listener","The Somatic Listener","Trusts interoception, breath and felt sense as primary knowledge.",{"Sensing from Inside":0,"Limits, Pain and Disability":0,"Rest, Energy and Movement":0},75),
("soma-medical-truster","The Medical Truster","Defers to clinical expertise, screening and cure-seeking.",{"Care, Authority and Autonomy":0,"Limits, Pain and Disability":1,"Changing the Body":0},45),
("soma-longevity-transhumanist","The Longevity Transhumanist","Wants augmentation and radical healthy lifespan extension.",{"Changing the Body":0,"Care, Authority and Autonomy":0,"Rest, Energy and Movement":1},50),
("soma-aging-accepter","The Aging Accepter","Embraces pro-aging, receiving care from many hands, and remaining unaugmented by choice.",{"Changing the Body":1,"Appearance and Worth":0,"Rest, Energy and Movement":0},68),
]
# per archetype flip patterns to ensure sign depth / disagreement within categories
FLIP={0:{3,11,19,27,35,43},1:{2,10,18,26,34,42},2:{5,13,21,29,37,45},3:{1,9,17,25,33,41},4:{4,12,20,28,36,44},5:{6,14,22,30,38,46},6:{7,15,23,31,39,47},7:{0,8,16,24,32,40}}

SOURCES={
"S1":("Cleveland Clinic, Body Positivity vs Body Neutrality","https://health.clevelandclinic.org/body-positivity-vs-body-neutrality","body neutrality prioritising function; positivity challenging beauty standards"),
"S2":("NCIL Disability Pride Toolkit","https://ncil.org/wp-content/uploads/2017/10/NCIL-Disability-Pride-Toolkit.txt","social model, pride, consumer control"),
"S3":("Miserandino spoon theory summaries / pacing","https://strideandroll.ca/spoon-theory-explained-what-it-means-to-live-with-chronic-illness/","finite energy, pacing, aids as independence"),
"S4":("Simply Psychology, Interoception","https://www.simplypsychology.org/interoception.html","internal signals, accuracy vs sensibility"),
"S5":("STAT, biohackers critique","https://www.statnews.com/2025/05/27/biohackers-longevity-continuous-glucose-monitoring-programming-body/","optimisation claims and guilt critique"),
"S6":("Fabbri 2025 Pro-Aging, J Cosmet Dermatol","https://pmc.ncbi.nlm.nih.gov/articles/PMC12137768/","pro-aging vs anti-aging framing"),
"S7":("Garg 2025 autonomy vs paternalism","https://pmc.ncbi.nlm.nih.gov/articles/PMC12696568/","autonomy, consent, paternalism"),
"S8":("Hersey Rest Is Resistance via NPR/KSUT","https://www.ksut.org/2022-12-27/how-to-think-about-rest-as-a-form-of-resistance","rest as resistance, worth not productivity"),
"S9":("Healthtalk chronic pain acceptance","https://hexi.ox.ac.uk/chronic-pain/coming-to-terms-with-chronic-pain","acceptance vs cure-seeking patient voices"),
"S10":("Body Keeps the Score debate summaries","https://www.psychotherapynetworker.org/article/does-the-body-really-keep-score/","somatic vs predictive accounts"),
"S11":("Touch aversion / consent summaries","https://www.asoneautism.ae/why-do-i-hate-being-touched-psychology","touch aversion, predictability, consent"),
"S12":("Orthosomnia literature summary","https://www.ultrahuman.com/blog/orthosomnia-explained/","tracker anxiety, orthosomnia 2017"),
"S13":("Longevity escape velocity overview","https://note.seashellfox.com/longevity-escape-velocity-and-the-limits-of-immortality.html","LEV advocates and critics"),
"S14":("Sensory overload / touch sensitivity","https://www.asoneautism.ae/why-do-i-hate-being-touched-psychology","overload, tactile defensiveness"),
"S15":("DESIGN HYPOTHESIS (no direct holder source located)","", "inference labelled design hypothesis"),
"S16":("Right to remain unaugmented / augmentation ethics","https://link.springer.com/article/10.1007/s11673-026-10575-3?","augmentation pressure, unaugmented right"),
"S17":("Dahl, That Thing Called Pacing (Solve ME/CFS guest blog, holder account)","https://solvecfs.org/guest-blog-that-thing-called-pacing-by-ingebjorg-midsem-dahl/","listening to body warning signs before exhaustion, first-person pacing"),
"S18":("Chronically Ill Kat, Can I have Disability Pride yet still want a cure? (holder account)","https://chronicallyillkat.com/2020/07/12/can-i-have-disability-pride-yet-still-want-a-cure-for-my-illness/amp/","pride and cure-seeking held together, ME/CFS and POTS"),
"S19":("North West Care Cooperative, Community Living Magazine (recipient and cooperative account)","https://communitylivingmagazine.com/living-life-well-not-just-well-cared/","user-led cooperative, recipients direct care, peer support, PA team"),
"S20":("Center for Disability Rights, A Long-Overdue Reflection on (My) Ableism (holder account)","https://cdrnys.org/blog/advocacy/a-long-overdue-reflection-on-my-ableism/","one arm, declines prosthetic, healthy independent happy, questioning implies incompleteness"),
"S21":("Hill, Ogletree & McCrary 2016, Body Modifications in College Students (participant-reported reasons)","https://eric.ed.gov/?id=EJ1104223","top tattoo reasons: express myself, be an individual, be unique"),
"S22":("Knight et al. 2025, I feel trapped in my safe clothes, Autism (86 autistic adults)","https://pmc.ncbi.nlm.nih.gov/articles/PMC12531387/","clothing tactile sensitivity, comfort vs appearance and self-expression"),
"S23":("Thomas, I Hid From The Camera As A Teen (holder account)","https://www.scarymommy.com/camera-shy-teen-body-image","avoiding photographs, later regret at missing record"),
"S24":("HAES principles, life-enhancing / joyful movement (advocacy framework)","https://beyondeatingrecovery.com/downloads/haes_principles_explained.pdf","movement joyful not punitive, eating for well-being incl. pleasure"),
"S25":("Horton, What I Learned When I Finally Gave Up Caffeine (holder account)","https://coachpamelahorton.substack.com/p/caffeine-adhd-anxiety-sleep","borrowing alertness on credit, sleep and anxiety"),
"S26":("Altunay et al. 2022, Tattoos: motivations and regret (302 tattooed patients)","https://pmc.ncbi.nlm.nih.gov/articles/PMC10043702/","regret reasons: not liking it anymore, identity change"),
"S27":("Who Cares? formal vs informal care preferences, older adult service users (Quebec survey)","https://pmc.ncbi.nlm.nih.gov/articles/PMC6228110/","comfort receiving care from family/friends vs formal services"),
"S28":("Steps and NEAT overview (secondary, mechanism-level)","https://haandbogen.dk/en/fitness/body/steps-and-neat/","everyday movement volume; secondary overview, not holder preference"),
}
# evidence kind per source: holder accounts vs secondary overviews vs design hypothesis.
# A mechanism overview does not establish a preference; kinds are marked in the artifact.
KIND={"S1":"secondary-overview","S2":"holder-organisation","S3":"holder-voice","S4":"secondary-mechanism","S5":"secondary-overview","S6":"secondary-overview","S7":"secondary-overview","S8":"holder-voice","S9":"patient-voices","S10":"secondary-overview","S11":"secondary-overview","S12":"secondary-overview","S13":"secondary-overview","S14":"secondary-overview","S15":"design-hypothesis","S16":"secondary-overview","S17":"holder-voice","S18":"holder-voice","S19":"holder-voice","S20":"holder-voice","S21":"participant-reported","S22":"participant-reported","S23":"holder-voice","S24":"holder-organisation","S25":"holder-voice","S26":"participant-reported","S27":"participant-reported","S28":"secondary-overview"}
RISK={"xso0007","xso0008","xso0011","xso0015","xso0036","xso0038","xso0040","xso0048"}
# explicit archetype overrides: real advocates for previously all-negative poles + compatible pairs
OVERRIDES={
 "soma-disability-pride":{"xso0017":{"social-model":74,"medical-model":48},"xso0018":{"disability-pride":78,"seek-cure":56},"xso0040":{"family-duty":34,"professional-care":22,"community-care":72},"xso0046":{"restore-function":58,"exceed-function":-40,"remain-unaugmented":66}},
 "soma-aging-accepter":{"xso0040":{"family-duty":52,"professional-care":30,"community-care":64},"xso0046":{"restore-function":36,"exceed-function":-64,"remain-unaugmented":74}},
 "soma-body-neutral":{"xso0046":{"restore-function":30,"exceed-function":-58,"remain-unaugmented":62}},
 "soma-rest-refuser":{"xso0040":{"family-duty":28,"professional-care":-24,"community-care":58}},
 "soma-somatic-listener":{"xso0022":{"accept-and-live":72,"eliminate-pain":52}},
 "soma-medical-truster":{"xso0022":{"accept-and-live":44,"eliminate-pain":76}},
}
RECEPT={
 "soma-optimizer":"openness 55: hears counter-poles as data, closed where refusal reads as anti-improvement identity",
 "soma-rest-refuser":"openness 60: receptive to care and limits talk, closed to productivity framing of rest",
 "soma-disability-pride":"openness 65: receptive to relief and restorative aids, closed to cure-as-erasure and barrier denial",
 "soma-body-neutral":"openness 70: broadly receptive, closed to appearance-as-worth",
 "soma-somatic-listener":"openness 75: most receptive; felt sense can hear rival accounts without surrendering the body as witness",
 "soma-medical-truster":"openness 45: least receptive; defers to expertise and hears autonomy claims as risk",
 "soma-longevity-transhumanist":"openness 50: hears unaugmented and pro-aging stances as choices for others, closed to bans on enhancement",
 "soma-aging-accepter":"openness 68: receptive to aids and care in many forms, closed to anti-aging shame",
}

def main():
    cats={}
    topics=[]
    for i,(cat,sub,name,q,poles) in enumerate(T,1):
        tid=f"xso{i:04d}"
        widget="triangle" if len(poles)==3 else "trilinear-line"
        research={}
        for k,l,reasons,move,src in poles:
            # Per-reason downgrade: xso0046 remain-unaugmented #3 (hassle /
            # wearing a device to avoid stares) is not established by S20;
            # it alone is a design hypothesis, #1-#2 stay holder-voice.
            research[k]={"reasons":"; ".join(reasons)+".","statistic":"No reliable statistic found.","move":move,"sourceId":src,"evidenceKind":KIND[src],
            "reasonList":[{"id":f"R:{tid}:{k}#{n}","text":r,"source":"design-hypothesis" if (tid,k,n)==("xso0046","remain-unaugmented",3) else "research"} for n,r in enumerate(reasons,1)]}
        topic={"id":tid,"name":name,"question":q,
        "poles":[{"key":k,"label":l} for k,l,_,_,_ in poles],
        "hovertip":{"issue":q,"poles":[{"label":l.split(" (")[0],"text":l} for k,l,_,_,_ in poles]},
        "research":research,"glyph":"M12 3v18M5 8c4 3 10 3 14 0M5 16c4-3 10-3 14 0","glyphLabel":"body outline",
        "risk":tid in RISK,"widget":widget,"source":f"soma-research.md §3.{i}","archetype":None}
        topics.append(topic)
        cats.setdefault(cat,{}).setdefault(sub,[]).append(topic)
    categories=[{"id":"cat-"+c.lower().replace(" ","-").replace(",",""),"name":c,
      "subcategories":[{"id":"sub-"+s.lower().replace(" ","-").replace("(","").replace(")",""),"name":s,"topics":ts} for s,ts in subs.items()]} for c,subs in cats.items()]
    samples={}
    for ai,(aid,name,about,lean,openness) in enumerate(ARCH):
        ratings={}
        for i,(cat,sub,tname,q,poles) in enumerate(T):
            pref=lean.get(cat, ai%len(poles))
            if i in FLIP[ai]: pref=(pref+1)%len(poles)
            adv={}
            for pi,(k,l,_,_,_) in enumerate(poles):
                adv[k]= 78-((i+ai)%5)*4 if pi==pref else -52-((i+ai)%4)*6
            adv.update(OVERRIDES.get(aid,{}).get(f"xso{i+1:04d}",{}))
            adv["intensity"]=max(adv.values(),key=abs)
            rec={k:int(Fraction(openness,100)*v) if False else round(Fraction(openness*v,100)) for k,v in adv.items() if k!="intensity"}
            # exact round-half-even via Fraction -> round() on Fraction does that
            rec={k:round(Fraction(openness*v,100)) for k,v in adv.items() if k!="intensity"}
            rec["intensity"]=max(rec.values(),key=abs)
            ratings[f"xso{i+1:04d}"]={"advocacy":adv,"receptivity":rec}
        samples[aid]={"name":name,"kind":"archetype","count":len(T),"about":about,"skin":"somacapades","stack":name,"stackKey":aid,"date":"2026",
        "emblem":f"images/emblems/{aid}.svg",
        "payload":{"app":"sexcapades","version":16,"noFlash":True,"profileName":name,"archetype":name,"aboutMe":about,"skin":"somacapades","ratings":ratings}}
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="28" r="12" fill="none" stroke="black" stroke-width="4"/><path d="M50 40 V75 M25 {55+ai*3} H75 M50 75 L35 95 M50 75 L65 95" stroke="black" stroke-width="4" fill="none"/></svg>'
        open(os.path.join(BASE,"images/emblems",aid+".svg"),"w").write(svg)
    scope="Poles are rated independently: compatible stances (disability pride and wanting relief; pain acceptance and pain elimination) can both be held strongly, and no pole rating is consent. VANILLA NON-SEXUAL SCOPE: Somacapades maps inhabiting a body — sensing, appearance, limits, rest, care, aging and augmentation. It contains NO sexual topics; touch appears only as non-sexual everyday touch (hug, handshake, medical examination) and a rating is NEVER consent to be touched, treated, or modified — current instruction always overrides a stored rating. It gives NO medical advice or instructions; medical topics map attitudes toward authority and autonomy only."
    skin={"name":"Somacapades","skin":"somacapades","domain":"body and embodiment (vanilla, non-sexual)","meter":"inhabitation","about":scope+" Meter 'inhabitation' names what is rated: how strongly a stance on living in this body is held.","categories":categories,"samples":samples,
    "scribe":{"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion","prompt":{"opening":"Write an informed indaba discussion between stances on inhabiting a body, within a strictly vanilla non-sexual scope.","rules":["Explore principles, rationale, trade-offs and implications in depth without introducing unlisted topics.","Attribute every position to its holder with conviction and list the reasons backing each position; do not just list positions.",
"Statistics: cite a figure only where a sourced statistic is supplied. Where the statistic field says no reliable statistic was found, say nothing about numbers at all — never invent, estimate or imply a prevalence.",
"Evidence kinds: where a pole is marked design-hypothesis or secondary-overview/mechanism, say so plainly and do not present its reasons as holder testimony.",
"Risk-flagged topics are sensitive: if a participant declines or skips one, move on without comment, penalty or inference. Familiarity is never permission.","Never introduce sexual content; touch is non-sexual only (hug, handshake, medical). A rating is never consent to touch, treatment or modification; current instruction overrides stored preference.","Give no medical advice or instructions; discuss attitudes toward care only.","Do not flatten or invert a holder's affirmed stance; name meeting points and gaps and close with the open question of what consensus would take."],"rigor":"At maximum depth, dissertation-defense standard: precise positions, strongest objections, answers, defence against a skeptical examiner."},"phases":[]},
    "sceneSetter":{"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion","prompt":{"opening":"Set a vanilla non-sexual scene for discussing how people inhabit their bodies.","rules":["Use only listed topics; no sexual content; touch non-sexual only.","A rating never authorises touch, treatment or modification; current instruction overrides.","No medical advice or instructions.","Attribute positions with conviction and list backing reasons; where no sourced statistic is supplied, say nothing about numbers; mark design-hypothesis poles as hypotheses, not holder testimony; risk-flagged topics may be skipped without comment or inference; familiarity is never permission."],"rigor":"Precise, steelmanned, objection-aware."},"phases":[]}}
    json.dump(skin,open(os.path.join(BASE,"somacapades.json"),"w"),indent=1)
    # evidence.tsv + searches
    with open(os.path.join(BASE,"evidence.tsv"),"w",newline="") as f:
        w=csv.writer(f,delimiter="\t"); w.writerow(["topic_id","pole_key","reason_id","reason_text","source_id","source","locator","kind"])
        for i,(cat,sub,name,q,poles) in enumerate(T,1):
            for k,l,reasons,move,src in poles:
                for n,r in enumerate(reasons,1):
                    if (f"xso{i:04d}",k,n)==("xso0046","remain-unaugmented",3):
                        w.writerow([f"xso{i:04d}",k,f"R:xso{i:04d}:{k}#{n}",r,"S15",SOURCES["S15"][0],
                          "downgraded alone 2026-12-20: hassle/stares claim not established by S20; no speaker located yet","design-hypothesis"]); continue
                    s=SOURCES[src]; kind=KIND[src]
                    w.writerow([f"xso{i:04d}",k,f"R:xso{i:04d}:{k}#{n}",r,src,s[0],s[1]+" — "+s[2],kind])
    searches=[
    {"query":"body neutrality vs body positivity advocates reasons","angle":"discover both poles","found":["S1"]},
    {"query":"disability pride social model medical model disability activists reasons","angle":"counter-position vocabulary","found":["S2"]},
    {"query":"chronic illness spoon theory pacing rest advocates","angle":"holder vocabulary","found":["S3"]},
    {"query":"interoception body awareness research heartbeat perception","angle":"discover","found":["S4"]},
    {"query":"biohacking quantified self optimization critics refusal","angle":"objection/harms","found":["S5"]},
    {"query":"aging body acceptance anti-aging culture pro-aging advocates","angle":"counter-wing","found":["S6"]},
    {"query":"prosthetic limb identity augmentation transhumanism disability enhancement debate","angle":"both wings","found":["S16"]},
    {"query":"medical paternalism bodily autonomy informed consent patients advocates","angle":"both poles","found":["S7"]},
    {"query":"rest is resistance nap ministry productivity culture critique","angle":"holder voice","found":["S8"]},
    {"query":"chronic pain acceptance vs cure pain management patient voices","angle":"patient voice both poles","found":["S9"]},
    {"query":"somatic therapy body keeps score trauma embodiment critics evidence","angle":"objection","found":["S10"]},
    {"query":"hug handshake touch aversion consent nonsexual touch preferences","angle":"aversion wing","found":["S11","S14"]},
    {"query":"wearable tracker anxiety orthosomnia sleep tracking harm study","angle":"harms","found":["S12"]},
    {"query":"longevity escape velocity anti aging transhumanist advocates reasons","angle":"advocate voice","found":["S13"]},
    {"query":"WHO disability prevalence 1.3 billion 2023 statistic","angle":"statistic check - context only, kept out of pole slots","found":[]},
    {"query":"pole-specific prevalence statistic body neutrality holders survey","angle":"statistic search 1 - no pole-specific figure found","found":[]},
    {"query":"survey percentage preferring pacing vs pushing through chronic illness","angle":"statistic search 2 - no pole-specific figure found","found":[]},
    ]
    searches+=[
    {"query":"disabled people declining prosthetic limb choosing not to use prosthesis testimony identity","angle":"revision 2026-12-20 holder account, remain-unaugmented","found":["S20"],"date":"2026-12-20"},
    {"query":"user-led personal assistance cooperative disabled people community care mutual aid care recipients voices","angle":"revision holder/cooperative account, community-care","found":["S19"],"date":"2026-12-20"},
    {"query":"disability pride and wanting cure relief both chronic illness pride pain relief coexist testimony","angle":"revision compatible-pair holder account","found":["S18"],"date":"2026-12-20"},
    {"query":"tattoo body modification self-expression identity study participants reasons","angle":"revision S15 replacement, adornment/modification","found":["S21"],"date":"2026-12-20"},
    {"query":"joyful movement intuitive movement health at every size advocates exercise pleasure not punishment","angle":"revision S15 replacement, movement-as-joy","found":["S24"],"date":"2026-12-20"},
    {"query":"people who hate being photographed avoid camera body image testimony","angle":"revision S15 replacement, photographs","found":["S23"],"date":"2026-12-20"},
    {"query":"quitting caffeine testimony borrowed energy sleep anxiety people who gave up coffee","angle":"revision S15 replacement, avoid-stimulants","found":["S25"],"date":"2026-12-20"},
    {"query":"chronic illness listening to your body pacing body signals testimony fatigue warning signs","angle":"revision mechanism-to-holder replacement, attend-inward","found":["S17"],"date":"2026-12-20"},
    {"query":"sensory clothing comfort autistic adults dress codes discomfort testimony clothes feel","angle":"revision S15 replacement, clothing","found":["S22"],"date":"2026-12-20"},
    {"query":"older adults receiving intimate personal care family carer versus professional carer preference study voices","angle":"revision S15 replacement, receiving care recipients","found":["S27"],"date":"2026-12-20"},
    {"query":"tattoo regret removal reasons people regret body modification study","angle":"revision S15 replacement, protect-given-body","found":["S26"],"date":"2026-12-20"},
    {"query":"walking everyday movement enough exercise NEAT advocates daily steps ordinary activity","angle":"revision S15 replacement, ordinary motion (secondary only)","found":["S28"],"date":"2026-12-20"},
    ]
    for n,q in enumerate(searches,1): q["id"]=f"Q{n}"
    pole_map={}
    for i,(cat,sub,name,q,poles) in enumerate(T,1):
        for k,l,reasons,move,src in poles:
            pole_map[f"xso{i:04d}:{k}"]={"sourceId":src,"evidenceKind":KIND[src],
              "statistic":"No reliable statistic found.",
              "statisticSearch":"cluster searches Q1-Q17 plus revision searches Q18-Q29; no pole-specific figure located",
              "debt":"distinct per-pole negative statistic search not run for every pole; cluster-level only"}
    json.dump({"searches":searches,"poleMapping":pole_map,"note":"No-statistic markers: cluster searches Q1-Q29 mapped per pole in poleMapping; distinct per-pole negative searches are a named debt, not claimed. Context WHO figure kept in research prose only, out of pole slots. Scribe/scene prompts must stay silent on absent statistics."},open(os.path.join(BASE,"searches.json"),"w"),indent=1)
    # research md
    lines=["# Somacapades — Research","","## §1 Domain framing","",scope,"","Meter: **inhabitation** — strength of stance on how to live in this body. A position counts when real holders defend it; bare negation is not poled. Stance of skin: pluralist — optimisation and refusal, pride and cure-seeking, listening and backgrounding are all steelmanned. Context statistic (not in any pole slot): WHO estimates 1.3 billion people (16% of global population) experience significant disability (WHO Global report, 2022).","","## §2 Topic rationale",""]
    for i,(cat,sub,name,q,poles) in enumerate(T,1):
        lines.append(f"### §3.{i} {name} ({cat} / {sub})\n{q} Poles: "+"; ".join(l for _,l,_,_,_ in poles)+". Captures a distinct bodily stance no neighbouring topic carries.\n")
    lines.append("## §3 Reasons and statistics backing each position\n")
    for i,(cat,sub,name,q,poles) in enumerate(T,1):
        lines.append(f"### §3.{i} {name}\n")
        for k,l,reasons,move,src in poles:
            lines.append(f"**{l}** (`{k}`, source {src}, evidence kind: {KIND[src]}: {SOURCES[src][0]})")
            for r in reasons: lines.append(f"- {r}")
            lines.append(f"- Statistic: No reliable statistic found. (Scribe/scene: stay silent on numbers for this pole; do not estimate.)")
            lines.append(f"- What would move a holder: {move}.\n")
    lines.append("## §4 Archetype research\n")
    for aid,name,about,lean,op in ARCH:
        lines.append(f"### {name}\n{about} Holds its poles for the §3 reasons of those poles. Receptivity rationale: {RECEPT[aid]}. Lean categories {list(lean)}. Emblem: images/emblems/{aid}.svg\n")
    hyp=[f"xso{i:04d}:{k}" for i,(cat,sub,name,q,poles) in enumerate(T,1) for k,l,r,m,src in poles if KIND[src]=="design-hypothesis"]
    sec=[f"xso{i:04d}:{k}" for i,(cat,sub,name,q,poles) in enumerate(T,1) for k,l,r,m,src in poles if KIND[src].startswith("secondary")]
    lines.append("## §5 Gap analysis\nRevision 2026-12-20: evidence kind is marked per pole in the artifact (research.evidenceKind), evidence.tsv and searches.json poleMapping. Design-hypothesis poles remaining ("+str(len(hyp))+"): "+", ".join(hyp)+". Secondary-overview/mechanism poles ("+str(len(sec))+"): "+", ".join(sec)+" — a mechanism or overview does not establish a preference; holder-voice deepening is named debt for both sets, and prompts must label them, not present them as testimony. Risk flag meaning: risk=true marks a sensitive topic (touch, asking, weight, photographs, consent, refusing treatment, receiving hands-on care, permanent modification) that a participant may skip without comment, penalty or inference; live in-app skip behaviour is unverified in this package (debt). Boundaries: receiving-care rates felt experience, not provider choice/duty (Oikos/Kin); everyday touch rates preference, asking rates protocol, familiarity is never permission; aging topics rate living in an aging body, not biology (Bio) or finitude (Thana); restorative aids are separated from optimisation pressure. No archetype for: elite athlete, monastic ascetic, pregnant body, child body (deliberately out — adult scope implied, pregnancy/fertility excluded to keep vanilla boundary clean), eating-disorder recovery voice (excluded to avoid medical advice). Deliberately left out: all sexual topics (Sex skin), partner-dance technique (Dance), altered states (Trip), device engineering (Tech/Techno), experimental method (Experi).\n")
    lines.append("## §6 Sources\n")
    for sid,(t,u,note) in SOURCES.items(): lines.append(f"- {sid}: {t} {u} — {note}")
    open(os.path.join(BASE,"soma-research.md"),"w").write("\n".join(lines))
    print(len(T),"topics",sum(len(p) for *_,p in T),"poles",sum(len(r) for *_,p in T for _,_,r,_,_ in p),"reasons")
if __name__=="__main__": main()
