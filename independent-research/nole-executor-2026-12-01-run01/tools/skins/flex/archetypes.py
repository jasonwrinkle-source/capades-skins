# Flex archetypes (Nole / Grok Bot independent run, 2026-12-02).
# Ratings authored as a per-topic matrix, serialised to the standard "a,b[,c,d]|openness" strings.
# Owner ruling 15: no archetype holds 80+ on more than 3 topics (asserted below); nearly every topic has one central holder.
# Openness is derived: 100 - 0.7 x the holder's largest |advocacy| on the topic (firmer holders are less open); default 50.
# Ratings are stances on product decisions; they describe positions, not any real person's or body's views.
from topics import T
A = {}
ORDER=["edpb","w3c","ofcom","appstore","ftc","osi","sag","newbie","power","player","educ","priv","growth","inv","uxr","a11y","l10n",
       "maker","aifan","purist","psy","surv","ther","mod","skin","patron","sec","cps","dating","speech"]
ID={k:"flx-"+v for k,v in dict(edpb="eu-data-protection-official",w3c="w3c-accessibility-editor",ofcom="uk-online-safety-official",
 appstore="app-store-review-officer",ftc="us-consumer-protection-official",osi="open-source-licence-steward",
 sag="screen-union-intimacy-standards-officer",newbie="first-time-user",power="power-user",player="experienced-scene-player",
 educ="sex-educator",priv="privacy-advocate",growth="growth-marketer",inv="investor",uxr="ux-researcher",a11y="accessibility-lead",
 l10n="localisation-lead",maker="solo-developer-author",aifan="ai-fiction-enthusiast",purist="human-writing-purist",
 psy="personality-psychologist",surv="survey-methodologist",ther="couples-therapist",mod="community-moderator",
 skin="community-skin-author",patron="patron-supporter",sec="security-engineer",cps="child-safety-campaigner",
 dating="dating-app-product-manager",speech="free-expression-advocate").items()}
MV=[
 {"uxr":(84,-20),"power":(-10,70),"newbie":(70,0),"maker":(66,-10),"growth":(-20,62)}, #1 list/map
 {"surv":(86,-40,20),"psy":(-10,72,20),"power":(-20,40,74),"newbie":(70,-30,30),"growth":(66,-30,0)}, #2 first pass
 {"newbie":(82,-30),"power":(-30,76),"a11y":(-10,60),"uxr":(70,-10)}, #3 hide tools
 {"psy":(-10,82,20),"surv":(20,30,72),"growth":(76,-10,-20),"newbie":(60,20,0)}, #4 order
 {"growth":(84,-30),"purist":(-20,62),"maker":(70,-10),"uxr":(30,40)}, #5 celebrate
 {"priv":(90,-10,-60),"appstore":(60,40,-20),"growth":(-30,40,72),"power":(30,70,-10),"inv":(-20,50,66)}, #6 accounts
 {"surv":(-40,86),"power":(78,-20),"maker":(70,0),"a11y":(-20,66),"newbie":(-10,60)}, #7 slider
 {"maker":(82,-20),"newbie":(-20,72),"psy":(60,10),"uxr":(-10,58)}, #8 one/two
 {"skin":(84,-20),"surv":(-20,70),"psy":(40,40),"newbie":(-10,60),"power":(70,0)}, #9 poles
 {"psy":(-40,86),"growth":(78,-20),"educ":(60,20),"aifan":(56,0)}, #10 types
 {"psy":(-30,82),"educ":(72,-10),"ther":(70,0),"growth":(66,-20)}, #11 flatter
 {"edpb":(84,-20),"surv":(-20,72),"power":(76,-10),"psy":(-10,60)}, #12 import
 {"educ":(86,-30),"player":(-10,66),"sag":(70,-20),"ther":(60,20),"cps":(66,-30)}, #13 hard limit
 {"sec":(86,-20),"ther":(-20,74),"dating":(66,10),"priv":(70,-20),"player":(10,62)}, #14 blind
 {"dating":(86,-30),"psy":(-30,74),"ther":(-20,70),"growth":(72,-10)}, #15 score
 {"player":(-10,84),"dating":(70,30),"psy":(60,20),"ther":(40,60)}, #16 similar
 {"ther":(-20,84),"power":(70,-10),"maker":(66,10),"priv":(-10,62)}, #17 group
 {"sag":(86,-60,20),"player":(30,-20,76),"ther":(70,-40,40),"dating":(10,58,20)}, #18 pair limit
 {"educ":(82,-20),"cps":(-30,72),"sec":(-10,62),"mod":(66,-10),"growth":(60,-10)}, #19 communities
 {"aifan":(88,10,-60),"purist":(-50,20,78),"maker":(70,60,-20),"newbie":(20,66,0)}, #20 AI writing
 {"maker":(84,-20),"newbie":(-20,76),"growth":(-10,70),"priv":(66,-10),"sec":(60,0)}, #21 own key
 {"aifan":(82,-20),"cps":(-50,78),"appstore":(-30,74),"player":(66,0),"educ":(-10,64)}, #22 explicit default
 {"purist":(84,-30),"aifan":(-20,72),"edpb":(70,0),"maker":(-10,62)}, #23 label
 {"sag":(-30,82),"aifan":(76,-20),"maker":(66,10),"ther":(-10,74),"player":(10,60)}, #24 AI negotiation
 {"sec":(-20,84),"maker":(78,-10),"aifan":(70,0),"purist":(-30,70),"inv":(60,20)}, #25 AI-built
 {"priv":(88,-30),"power":(-20,74),"growth":(-30,70),"sec":(70,10),"edpb":(60,0)}, #26 device/cloud
 {"edpb":(-20,84,30),"maker":(78,-10,-30),"priv":(-40,40,72),"inv":(70,0,-30),"uxr":(60,30,-10)}, #27 count
 {"priv":(-30,84),"maker":(76,-10),"power":(70,0),"sec":(-20,74)}, #28 images
 {"edpb":(88,-40),"maker":(20,64),"power":(-10,66),"priv":(76,-20),"cps":(70,-20)}, #29 sexual data
 {"educ":(82,-10),"growth":(-30,72),"power":(-10,66),"priv":(76,-20)}, #30 hide default
 {"surv":(84,-20),"priv":(-30,74),"edpb":(40,30),"psy":(76,-10),"sec":(-10,60)}, #31 research
 {"appstore":(84,-10),"power":(-20,72),"newbie":(-10,66),"priv":(78,-10)}, #32 delete
 {"ofcom":(-60,90,-80),"cps":(-40,80,-70),"priv":(70,-50,0),"maker":(72,-30,-20),"speech":(10,-60,72)}, #33 age check
 {"cps":(-30,84),"appstore":(-20,74),"player":(76,-10),"maker":(70,-10),"speech":(66,-20)}, #34 same app
 {"speech":(82,-30),"growth":(-30,76),"appstore":(-40,72),"sec":(60,20),"maker":(70,-10)}, #35 stores/web
 {"ther":(80,-20),"player":(-20,72),"speech":(-10,66),"educ":(76,-10),"mod":(66,0)}, #36 risk flags
 {"player":(-30,86),"sag":(78,-30),"ther":(60,20),"cps":(70,-20),"power":(-10,64)}, #37 safety check (carried pole)
 {"sag":(86,-30),"aifan":(-20,76),"player":(20,66),"educ":(74,10),"cps":(78,-30)}, #38 hard limit in fiction
 {"patron":(88,-20,10,-70),"inv":(-20,78,40,30),"growth":(-10,50,10,66),"maker":(70,40,20,-50),"power":(30,20,66,-60),"priv":(60,0,40,-80)}, #39 funding
 {"ftc":(82,-20),"purist":(-20,70),"maker":(76,-10),"priv":(-10,62)}, #40 referrals
 {"osi":(90,-20,-50),"maker":(-10,30,76),"inv":(-20,40,70),"skin":(70,40,-30),"sec":(66,40,-10),"growth":(-10,60,20)}, #41 licence
 {"skin":(86,-20),"mod":(20,64),"maker":(-10,72),"cps":(-20,66),"osi":(70,-10)}, #42 community skins
 {"maker":(82,-20),"psy":(-10,70),"newbie":(-20,62),"skin":(76,0)}, #43 many/one
 {"inv":(84,-20),"power":(-30,78),"patron":(-10,72),"growth":(78,-20)}, #44 growth/depth
 {"a11y":(88,-30),"w3c":(50,66),"maker":(60,30),"inv":(-20,62),"newbie":(30,40)}, #45 accessibility
 {"l10n":(88,-30),"maker":(-20,72),"growth":(66,10),"inv":(-10,64)}, #46 localisation
]
assert len(MV)==len(T),(len(MV),len(T))
def sec(*idx): return ", ".join(f"3.{i}" for i in idx)
def a(k,name,about,me,holds,openv,closed):
    r=[];cent=[]
    for i,t in enumerate(T):
        n=len(t["poles"]); v=MV[i].get(k)
        if v is None: v=(0,)*n; o=50
        else: o=round(100-0.7*max(abs(x) for x in v))
        assert len(v)==n,(k,i+1,v); r.append(",".join(str(x) for x in v)+f"|{o}")
        if max(v)>=80: cent.append(i+1)
    assert len(cent)<=3,(k,cent)
    why=(f"Holds that {holds} (§{sec(*cent)})." if cent else f"Central on no topic; {holds}.")
    A[ID[k]]=dict(name=name,about=about,me=me,why=why,open=openv,closed=closed,r=r)
I="Institutional archetype."
a("edpb","The EU Data-Protection Authority Official",f"{I} Works for a national data-protection authority applying the GDPR; quotes the Regulation's own words.","Data minimisation by default.",
 "imported data should be portable, anonymous counting still needs an opt-out, and sexual data is a special category","Receptive to device-only storage.","Closed to telemetry without a choice.")
a("w3c","The W3C Accessibility Guidelines Editor",f"{I} Helps edit the Web Content Accessibility Guidelines; quotes WCAG 2.2 as published.","Conformance levels exist for a reason.",
 "AA is the common baseline, with AAA where it fits","Receptive to larger touch targets.","Closed to accessibility as an afterthought.")
a("ofcom","The UK Online-Safety Regulator Official",f"{I} Works for the UK online-safety regulator under the Online Safety Act 2023.","Self-declaration is not an age check.",
 "adult content needs highly effective age checks","Receptive to privacy-preserving age estimation.","Closed to tick-box gates.")
a("appstore","The App-Store Review Officer",f"{I} Reviews apps against a major store's published guidelines (company rules, labelled).","Follow the guidelines or don't ship.",
 "users must be able to delete everything from inside the app","Receptive to apps that work without a login.","Closed to overtly sexual material in the store.")
a("ftc","The US Consumer-Protection Official",f"{I} Works on endorsement and advertising rules at a US consumer-protection agency.","Disclose the connection.",
 "referral links are acceptable only when the material connection is disclosed","Receptive to clear labels.","Closed to hidden incentives.")
a("osi","The Open-Source Licence Steward",f"{I} Reviews licences against the Open Source Definition for an open-source standards body (organisation claims labelled).","Openness is more than visible code.",
 "privacy software should be open source","Receptive to community-made content.","Closed to field-of-use restrictions.")
a("sag","The Screen-Union Intimacy Standards Officer",f"{I} Works on a performers' union's standards for intimacy coordinators (union documents quoted).","Informed and continued consent.",
 "the more cautious person sets the pace, people negotiate scenes themselves, and hard limits hold even in fiction","Receptive to structured safety checks.","Closed to scripts that pressure.")
a("newbie","The First-Time User","Arrives curious, with twenty minutes and no partner yet.","Show me something quickly.",
 "power tools should unlock as data grows","Receptive to hosted AI.","Closed to long questionnaires.")
a("power","The Power User","Has rated every topic on several maps and lives in the Layout Editor.","Give me every control.",
 "depth matters more than growth","Receptive to fine sliders and imports.","Closed to hidden menus.")
a("player","The Experienced Scene Player","Has negotiated scenes for years in kink communities; positions follow published community accounts.","We manage our own scenes.",
 "complementary roles matter and safety should be left to the people involved","Receptive to fantasy past real limits.","Closed to apps that police play.")
a("educ","The Sex Educator","Teaches consent and sexual health; uses yes/no/maybe inventories.","Shame-free, clear, and safe.",
 "hard limits must be absolute blocks, communities teach safety, and sensitive parts should be hidden by default when sharing","Receptive to warm wording and risk flags.","Closed to judgemental language.")
a("priv","The Privacy Advocate","Campaigns for digital privacy and against age-verification mandates (advocacy claims labelled).","Collect nothing you could lose.",
 "no account is needed, data stays on the device, and images should carry no hidden data","Receptive to open source.","Closed to telemetry and ads.")
a("growth","The Growth Marketer","Runs acquisition and retention for consumer apps.","Delight, then share.",
 "milestones should be celebrated","Receptive to named types and scores.","Closed to friction at sign-up.")
a("inv","The Investor","Funds early-stage consumer software.","Growth first, depth later.",
 "the next effort should go into growth","Receptive to freemium.","Closed to all-free with no revenue.")
a("uxr","The UX Researcher","Runs usability tests on onboarding flows.","Test it with five users.",
 "new users should start in the list","Receptive to progressive disclosure.","Closed to untested assumptions.")
a("a11y","The Accessibility Lead","Leads accessibility for a mobile product team.","Big targets, real users.",
 "the app should aim beyond AA","Receptive to labelled steps.","Closed to tiny controls.")
a("l10n","The Localisation Lead","Manages translation and cultural adaptation for apps.","Speak their language.",
 "translation should come early","Receptive to adapted interfaces.","Closed to English-only roadmaps.")
a("maker","The Solo Developer-Author","Builds and maintains a small app alone, with AI coding tools; a type, not a person.","Ship it, then listen.",
 "conviction and openness belong apart, users bring their own AI key, and many maps beat one","Receptive to AI-built code that is tested.","Closed to required accounts.")
a("aifan","The AI-Fiction Enthusiast","Uses AI to write personalised fiction from their own ratings.","Make the map speak.",
 "AI writing should be core and explicitness high by default","Receptive to AI-drafted negotiations.","Closed to labels on private text.")
a("purist","The Human-Writing Purist","Writer who distrusts AI-generated intimacy.","Words should be one's own.",
 "every AI output should be labelled","Receptive to plain design.","Closed to AI at the core.")
a("psy","The Personality Psychologist","Studies personality measurement and its misuse.","Dimensions, not boxes.",
 "early questions should spread across the map, results should be dimensions, and wording should be plain","Receptive to research data.","Closed to type labels and scores.")
a("surv","The Survey Methodologist","Designs web questionnaires and studies response quality.","Short, labelled, randomised.",
 "first passes should be short, scales should use labelled steps, and users may be asked for research data","Receptive to randomised order.","Closed to sliders without evidence.")
a("ther","The Couples Therapist","Works with couples on desire and communication.","Talk about the differences.",
 "each person should stay visible in a group and risky practices should be flagged","Receptive to full comparisons.","Closed to compatibility scores.")
a("mod","The Community Moderator","Moderates large online communities about sex and relationships.","Visible rules, fewer fights.",
 "community links and risk flags help","Receptive to curated community skins.","Closed to unmoderated content.")
a("skin","The Community Skin Author","Wants to build a topic map for their own subject.","Let us map our own worlds.",
 "questions can have three or four sides and community skins should be open","Receptive to open licences.","Closed to one-maker control.")
a("patron","The Patron Supporter","Pays monthly to keep a small free project online.","Keep it free, keep it ours.",
 "the app should be funded by patrons","Receptive to depth over growth.","Closed to ads.")
a("sec","The Security Engineer","Audits privacy-sensitive apps.","Assume it will leak.",
 "matching should reveal only overlaps and AI-built apps need a human-understood core","Receptive to open source.","Closed to unexamined anonymity claims.")
a("cps","The Child-Safety Campaigner","Campaigns to keep children away from adult content online.","Keep children out.",
 "the adult map belongs in a separate app and needs real age checks","Receptive to low explicitness defaults.","Closed to self-declared gates.")
a("dating","The Dating-App Product Manager","Builds matching features for a dating product.","A number starts a conversation.",
 "pairs should get a compatibility score","Receptive to blind matching.","Closed to maps with no summary.")
a("speech","The Free-Expression Advocate","Argues against gatekeeping lawful adult expression (advocacy claims labelled).","Words are not a hazard.",
 "the app should stay on the open web","Receptive to no gate at all for text.","Closed to store censorship.")
assert list(A)==[ID[k] for k in ORDER]
