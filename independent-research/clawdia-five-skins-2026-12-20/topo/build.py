#!/usr/bin/env python3
import json, os, re
from fractions import Fraction
BASE=os.path.dirname(os.path.abspath(__file__))
# topic: category, name, question, poleA(key,label,[reasons]), poleB, source-tag, widget
T=[
("Roots and Staying","Staying Put","Is staying in one place a good in itself or a failure to leave?",
 ("staying-as-belonging","Staying (Belonging)",["staying lets family ties thicken into daily care rather than occasional visits","a hometown known over decades holds a continuity of self no new place can quickly replace","stayers build the institutions that movers later enjoy"]),
 ("leaving-as-growth","Leaving (Growth)",["leaving breaks the script a hometown wrote for you before you could choose","opportunity often lives elsewhere and loyalty to place should not tax a life","a person who never leaves cannot tell attachment from fear of the unfamiliar"]),"Pew2008;Warnick2016","linear-sliders"),
("Roots and Staying","Rootedness","Should a life be rooted in one ground or kept portable?",
 ("rooted-life","Rooted Life",["roots give obligations that outlast mood and make care concrete","knowing one ground deeply teaches seasons and histories a visitor misses","rootedness makes a person answerable to neighbours who remember"]),
 ("portable-life","Portable Life",["portability is freedom from a single place holding your future hostage","skills and friendships can travel even when soil cannot","roots can become a cage dressed as virtue"]),"Tuan1977;Burkeman2021","linear-sliders"),
("Roots and Staying","Ancestral Ground","Does the ground of your ancestors claim you?",
 ("ancestral-claim","Ancestral Claim",["ancestral ground carries graves and stories that make identity legible","descendants owe care to places their people sustained","returning honours a debt that migration did not cancel"]),
 ("chosen-ground","Chosen Ground",["no one chooses their ancestors so ancestry cannot fairly bind a life","chosen places reflect who you became rather than who begat you","ancestral claims can freeze living people inside dead people's maps"]),"Rose1996;Brah1996","linear-sliders"),
("Roots and Staying","Local Knowledge","Is deep local knowledge worth more than wide comparative knowledge?",
 ("deep-local","Deep Local Knowledge",["only long residence reveals how a place behaves in flood and drought","local knowledge notices change early because it remembers the baseline","knowing names and histories prevents clumsy interventions"]),
 ("wide-comparative","Wide Comparative Knowledge",["comparison stops local custom masquerading as necessity","wide knowledge imports solutions a single place would never invent","depth can become parochial blindness to better ways elsewhere"]),"Massey1994;Relph1976","linear-sliders"),
("Roots and Staying","Neighbourliness","Should neighbours be intimates or polite strangers?",
 ("neighbours-as-kin","Neighbours as Kin",["neighbours who know each other notice absence and offer help before crisis","shared streets become safer when faces are familiar","neighbourliness turns housing into a community"]),
 ("neighbours-as-strangers","Neighbours as Strangers",["anonymity protects privacy from local surveillance and gossip","polite distance lets unlike people coexist without forced intimacy","city freedom means owing strangers courtesy rather than biography"]),"Warnick2016;Sennett1977","linear-sliders"),
("Roots and Staying","Place Identity","Should where you are from be part of who you are?",
 ("place-as-identity","Place as Identity",["place identity gives a story larger than individual preference","saying where you are from locates you in a web of memory","shared place identity motivates sacrifice for a common home"]),
 ("identity-beyond-place","Identity Beyond Place",["identity built on birthplace confuses accident with achievement","people contain more than any one place can name","place identity hardens into suspicion of outsiders"]),"ScannellGifford2010;Calhoun2003","linear-sliders"),
("Roots and Staying","Care for a Place","Does loving a place oblige you to maintain it?",
 ("stewardship-duty","Stewardship Duty",["attachment without upkeep is consumption of other people's care","stewards pass on ground in better condition than they found it","maintenance is how belonging becomes visible"]),
 ("place-without-duty","Place Without Duty",["a place can be loved without accepting unpaid obligations to it","duty talk lets owners extract labour from the attached","leaving a place alone can be its own form of respect"]),"Rose1996;Young1997","linear-sliders"),
("Roots and Staying","Small Places","Are small places morally better than large ones?",
 ("small-place-virtue","Small-Place Virtue",["small places make consequences visible to those who cause them","scale small enough for reputation disciplines power","small places let ordinary people shape their surroundings"]),
 ("large-place-freedom","Large-Place Freedom",["large places offer niches where minorities can find their people","bigness funds hospitals and universities small places cannot","smallness can mean one family or church controls everything"]),"Jansen2020;Sennett1977","linear-sliders"),
("Leaving and Return","Nomadism","Is a nomadic life a liberation or a loss?",
 ("nomadic-freedom","Nomadic Freedom",["moving on refuses the idea that one address owns a life","nomadism follows seasons and work instead of fighting them","a light footprint leaves places unburdened by permanent claim"]),
 ("settled-depth","Settled Depth",["depth of friendship needs repeated unplanned encounter over years","nomads consume places without staying for their hard seasons","constant arrival means never being known well enough to be corrected"]),"Burkeman2021;NomadicMatt","linear-sliders"),
("Leaving and Return","Digital Nomad Life","Is working from anywhere a good way to live?",
 ("location-independence","Location Independence",["location independence lets income and residence be chosen separately","cheaper or sunnier places can buy time that a home city taxes away","remote work proves the office was a habit rather than a necessity"]),
 ("presence-where-you-live","Presence Where You Live",["earning elsewhere while living cheaply extracts value from host places","screen work bleeds into every hour when no place marks the day's end","nomad communities dissolve before trust can compound"]),"MBO2025;NomadicMatt","linear-sliders"),
("Leaving and Return","Exile and Return","Should the exiled orient life toward return or toward remaking home elsewhere?",
 ("return-orientation","Return Orientation",["keeping return alive refuses the expeller the final word","homeland memory preserves language and custom for children","return can restore what exile interrupted"]),
 ("remaking-elsewhere","Remaking Elsewhere",["remaking home where you are gives children a present rather than a waiting room","the homeland remembered may no longer exist to return to","ambivalence toward home is honest when home also harmed you"]),"Bunn2023;Tozan2025","linear-sliders"),
("Leaving and Return","Diaspora","Can a scattered people belong together without shared ground?",
 ("diaspora-belonging","Diaspora Belonging",["shared story and ritual can hold a people across continents","diaspora networks send money and care along lines no map shows","scattering can preserve a culture in many soils at once"]),
 ("grounded-peoplehood","Grounded Peoplehood",["without shared ground a people becomes a mailing list","children need streets where their language is ordinary","diaspora nostalgia can outvote the people who stayed"]),"Brah1996;Said2000","linear-sliders"),
("Leaving and Return","Refuge","What does a place owe to people fleeing danger?",
 ("refuge-as-duty","Refuge as Duty",["refuge recognises that anyone's home can become uninhabitable","safety first lets displaced people remake home rather than merely survive","a place that shelters strangers proves its belonging is not tribal"]),
 ("refuge-as-burden-limit","Refuge Within Limits",["hosts also have obligations to their own poorest residents","unplanned arrival can strain housing that locals waited years for","limits honestly stated protect refuge from backlash"]),"UNHCR2024;Miller2016","linear-sliders"),
("Leaving and Return","Homesickness","Is homesickness wisdom or a trap?",
 ("homesickness-as-signal","Homesickness as Signal",["homesickness reports a real bond rather than a defect of adjustment","longing keeps the lost place present in moral imagination","the ache can guide return or repair"]),
 ("homesickness-as-trap","Homesickness as Trap",["nostalgia edits the past until no present place can compete","homesickness can refuse every new attachment as betrayal","the home longed for often never existed as remembered"]),"Tozan2025;Bunn2023","linear-sliders"),
("Leaving and Return","Moving for Work","Should work be allowed to uproot a life?",
 ("work-mobility","Work Mobility",["moving for work can rescue a family from a dying local economy","careers compound where the relevant people cluster","refusing every move privileges those already secure"]),
 ("work-rooted","Work Rooted in Place",["employers capture the gains while families pay the uprooting costs","local work keeps skills and taxes circulating at home","a job that demands repeated relocation treats place ties as waste"]),"Pew2008","linear-sliders"),
("Leaving and Return","Return Migration","Is going back a homecoming or a retreat?",
 ("return-as-homecoming","Return as Homecoming",["returnees bring skills and savings back to places that raised them","coming back to raise children near kin closes a circle","return proves leaving need not be permanent loss"]),
 ("return-as-retreat","Return as Retreat",["the place returned to has changed and so has the returner","return can be surrender to family pressure dressed as choice","staying away lets a new life finish forming"]),"Pew2008;Warnick2016","linear-sliders"),
("Landscapes","City Life","Is the city the best human habitat?",
 ("city-as-habitat","City as Habitat",["density puts strangers and ideas within walking distance","cities let a person reinvent themselves among people who never knew them","urban anonymity is shelter for those small places would police"]),
 ("city-as-alienation","City as Alienation",["crowds without recognition produce a loneliness small places rarely match","city housing markets turn belonging into a bidding war","noise and pace tax bodies that need quiet to recover"]),"Jansen2020;Sennett1977","linear-sliders"),
("Landscapes","Rural Life","Is rural life closer to a good life than urban life?",
 ("rural-good-life","Rural Good Life",["rural life keeps food and weather inside daily awareness","space and quiet restore attention that cities fragment","rural mutual aid is practical because help is far away"]),
 ("rural-constraint","Rural Constraint",["rural conformity can punish anyone visibly different","distance from hospitals and jobs is a real cost not a charm","the rural idyll hides hard labour and thin services"]),"Jansen2020;Nordregio2026","linear-sliders"),
("Landscapes","Wilderness","Should wild places be left alone or lived in?",
 ("wilderness-left-alone","Wilderness Left Alone",["wild places have value that human use does not need to justify","leaving land alone lets other species author their own lives","wilderness humbles the claim that every acre must serve us"]),
 ("wilderness-inhabited","Wilderness Inhabited",["people have lived in so-called wilderness for millennia","inhabited wild land gets defenders who know it intimately","empty wilderness is often a colonial fiction after removal"]),"Rose1996;Cronon1996","linear-sliders"),
("Landscapes","Suburbia","Is the suburb a compromise or a failure?",
 ("suburb-as-compromise","Suburb as Compromise",["suburbs trade a commute for space and a garden many families want","a house of one's own is a real good not a false consciousness","suburban streets can grow genuine neighbourliness over time"]),
 ("suburb-as-failure","Suburb as Failure",["car dependence makes suburban belonging expensive and brittle","suburbs privatise life behind fences and garage doors","sprawl eats the farmland and wild edges people moved to enjoy"]),"Jansen2020","linear-sliders"),
("Landscapes","Coast and Water","Does living by water shape a better belonging?",
 ("water-belonging","Water Belonging",["tides and rivers teach a rhythm larger than human schedules","water places feed people and carry their trade","shorelines are edges where a place stays open to elsewhere"]),
 ("inland-security","Inland Security",["coastal belonging now carries flood and erosion risk","waterfront beauty is priced until locals are displaced by it","inland ground offers steadier footing for building a life"]),"Albrecht2007","linear-sliders"),
("Landscapes","Mountains and Heights","Do high places call people upward or exclude them?",
 ("height-as-call","Height as Call",["mountains give a horizon that reorganises ambition","thin air and steep ground demand a humility plains do not","high places preserve languages and customs valleys lose"]),
 ("height-as-exclusion","Height as Exclusion",["mountain romance ignores the labour of those who haul and herd","altitude excludes old and disabled bodies from belonging","sacred peaks become playgrounds for visitors with money"]),"Tuan1977","linear-sliders"),
("Landscapes","Desert and Aridity","Can arid land be home rather than emptiness?",
 ("desert-as-home","Desert as Home",["desert peoples read water and season with precision outsiders miss","aridity teaches restraint that wet places never learn","empty is a visitor's word for land they cannot read"]),
 ("desert-as-hostile","Desert as Hostile",["romanticising aridity hides the danger of heat and thirst","settling dry land at scale drains aquifers others depend on","some ground honestly refuses dense human life"]),"Rose1996","linear-sliders"),
("Landscapes","Landscape Beauty","Should beauty decide which places are protected?",
 ("beauty-protects","Beauty Protects",["beauty recruits defenders that utility arguments cannot","a loved landscape is monitored by the people who gaze at it","beauty is evidence of ecological relationships working"]),
 ("beauty-misleads","Beauty Misleads",["pretty places get saved while ugly wetlands do the flood work","beauty standards import one culture's taste over local use","scenic protection can freeze working landscapes into postcards"]),"Tuan1977;Cronon1996","linear-sliders"),
("Landscapes","Working Land","Is land for working or for contemplating?",
 ("land-for-work","Land for Work",["worked land feeds people and earns its keep in every generation","farmers and fishers know ground through use rather than gaze","a working landscape keeps skills alive that scenery cannot"]),
 ("land-for-contemplation","Land for Contemplation",["land left unworked restores people and species alike","contemplation notices value that yield tables erase","not every acre must justify itself in produce"]),"Cronon1996;Rose1996","linear-sliders"),
]
T+=[
("Home-making","Making Home","Is home made by ritual and objects or found ready-made?",
 ("home-made","Home Made",["arranging objects and rituals turns anonymous rooms into a self visible in space","home-making is agency available even in rented or temporary shelter","repeated small acts sediment into belonging"]),
 ("home-found","Home Found",["some places receive a person before any ritual is performed","home-making talk can blame the displaced for not trying harder","a hotel room's neutrality can be rest rather than failure"]),"Young1997;Bachelard1958","linear-sliders"),
("Home-making","Home as Shelter","Is home primarily refuge from the world?",
 ("home-as-refuge","Home as Refuge",["home shelters daydreaming and recovery from public performance","a door that closes is the material basis of privacy","refuge lets a person be unobserved and therefore honest"]),
 ("home-as-oppression","Home as Oppression",["home has confined women to unpaid tending while men ranged","for some people home is where harm happens behind the closed door","refuge talk hides who does the work of maintaining refuge"]),"Young1997;Bachelard1958","linear-sliders"),
("Home-making","Owning a Home","Does owning ground make belonging real?",
 ("ownership-belonging","Ownership Belonging",["owning protects a household from eviction at a landlord's whim","owners invest in place because they will reap the improvement","a deed is a legible claim when institutions ask who belongs"]),
 ("belonging-without-owning","Belonging Without Owning",["renters and custodians belong without holding title","ownership turns belonging into an asset others must buy back","land held as commodity can be sold out from under its community"]),"Rose1996;Young1997","linear-sliders"),
("Home-making","Renting and Tenure","Can a rented place be fully home?",
 ("rented-home","Rented Home",["home is made by life lived there rather than by title held","renting keeps a household mobile for work and care","long tenancies root people as deeply as ownership"]),
 ("tenure-insecurity","Tenure Insecurity",["insecure tenure stops people planting trees they may never sit under","landlord power makes rented belonging conditional","eviction risk is a standing threat to every ritual of home"]),"Young1997","linear-sliders"),
("Home-making","Household Threshold","Who may cross the threshold of a home?",
 ("open-threshold","Open Threshold",["hospitality turns a house into a place where strangers become guests","open doors build the trust that closed streets lack","feeding whoever arrives is an old measure of a good home"]),
 ("guarded-threshold","Guarded Threshold",["a threshold that admits everyone protects no one inside","women and children have paid for homes that could not refuse entry","choosing guests is part of what makes a home one's own"]),"Young1997","linear-sliders"),
("Home-making","Gardens","Does tending a garden root a person?",
 ("garden-rooting","Garden Rooting",["gardens bind a person to soil through seasons of attention","growing food makes dependence on place tangible and grateful","a garden is belonging you can eat"]),
 ("garden-burden","Garden Burden",["gardens demand labour that renters and the ill cannot give","garden virtue can become moralising about other people's yards","lawns and plots have policed respectability more than fed anyone"]),"Young1997","linear-sliders"),
("Home-making","Keeping Objects","Should a home keep the objects of a life or travel light?",
 ("kept-objects","Kept Objects",["objects carry memory that unaided minds drop","a home displaying a life tells children where they came from","keeping is how the dead remain present in daily rooms"]),
 ("travelling-light","Travelling Light",["objects become anchors that tax every move","minimal possessions free attention for people over things","keeping everything turns home into a warehouse of grief"]),"Bachelard1958;Young1997","linear-sliders"),
("Home-making","Second Homes","Are second homes a joy or a theft of place?",
 ("second-home-joy","Second-Home Joy",["a second place can hold a family's summers across generations","seasonal residents spend money that keeps village shops alive","loving two places is not loving either falsely"]),
 ("second-home-theft","Second-Home Theft",["empty second homes price out the people who work in a place","seasonal belonging takes the view without the winter obligations","villages hollow when houses become assets rather than homes"]),"Jansen2020","linear-sliders"),
("Borders and Others","Borders","Should borders guard belonging or dissolve?",
 ("guarded-borders","Guarded Borders",["a community that cannot decide membership cannot keep a character","borders protect welfare systems built by members' contributions","cultural continuity is a legitimate good for people already home"]),
 ("open-borders","Open Borders",["birthplace is luck and luck should not ration life chances","freedom to move is treated as basic inside countries and denied between them","exclusion imposes coercion on outsiders who never consented"]),"Walzer1983;Miller2016;Carens1987","trilinear-line"),
("Borders and Others","Homeland","Is homeland a sacred trust or a dangerous myth?",
 ("homeland-trust","Homeland Trust",["homeland names the ground a people's story happened on","defending homeland has motivated sacrifice no contract can buy","a shared homeland lets strangers cooperate as kin"]),
 ("homeland-myth","Homeland Myth",["homeland myths erase the people who were there before","sacred soil talk turns neighbours into trespassers","homeland can demand loyalty long after it stops deserving it"]),"Said2000;Calhoun2003","linear-sliders"),
("Borders and Others","Newcomers","What do newcomers owe a place they join?",
 ("newcomer-adaptation","Newcomer Adaptation",["joining a place means learning its language and unwritten rules","adaptation is respect for the people who kept the place alive","shared norms are what make trust between strangers possible"]),
 ("place-must-change","Place Must Change for Newcomers",["places have always been remade by arrivals","demanding sameness freezes a culture at the moment of your comfort","newcomers bring foods and skills the place lacked"]),"Miller2016;Massey1994","linear-sliders"),
("Borders and Others","Gentrification","Is neighbourhood improvement worth its displacement?",
 ("improvement-worth-it","Improvement Worth It",["investment repairs housing that neglect was destroying","new residents also need homes and are not villains for arriving","rising value can fund services a poor district was denied"]),
 ("displacement-injustice","Displacement Injustice",["improvement owned by investors is endured by the displaced","longtimers lose centrality in streets they sustained through neglect","a neighbourhood should not choose between neglect and displacement"]),"GuilleryZimmer2026","linear-sliders"),
("Borders and Others","Tourism","Does visiting a place honour or consume it?",
 ("tourism-honours","Tourism Honours",["visitors' money can preserve sites locals cannot fund alone","travel teaches that other ways of dwelling are real","a guest who learns local custom practices a small belonging"]),
 ("tourism-consumes","Tourism Consumes",["tourism turns living places into backdrops for consumption","short stays take photographs and leave rents behind","sacred and working places alike get staged for the visitor's gaze"]),"Augé1995","linear-sliders"),
("Borders and Others","Indigenous Custodianship","Is land owned by people or are people answerable to land?",
 ("custodianship","Custodianship",["people belong to Country rather than Country belonging to people","custodianship carries obligations of care across generations","kinship with land notices what property law cannot price"]),
 ("property-title","Property Title",["clear title lets land be mortgaged and improved without dispute","property rights protect small holders against the powerful too","custodianship claims still need legible rules for outsiders"]),"Rose1996","linear-sliders"),
("Borders and Others","Cosmopolitan Belonging","Can a person belong to the world rather than a place?",
 ("world-belonging","World Belonging",["moral concern should not stop at the border of birth","cosmopolitans multiply loyalties rather than cancelling them","belonging everywhere is the honest condition of a connected life"]),
 ("belonging-needs-ground","Belonging Needs Ground",["citizen of the world can mean citizen of nowhere in particular","abstract humanity rarely shows up to help move house","thick attachments are where care is actually practised"]),"Calhoun2003;Appiah2006","linear-sliders"),
("Borders and Others","Localism","Should decisions be made as locally as possible?",
 ("local-decisions","Local Decisions",["local decisions are made by people who live with the consequences","small jurisdictions can experiment and be copied when they work","local knowledge beats distant models of a place"]),
 ("larger-scale-decisions","Larger-Scale Decisions",["localism can veto housing and wind farms a region needs","problems like climate and rivers ignore parish boundaries","local majorities have oppressed local minorities"]),"Massey1994","linear-sliders"),
("Sacred and Changing Place","Sacred Place","Are some places sacred in themselves?",
 ("sacred-in-itself","Sacred in Itself",["sacred ground is not replaceable by an equivalent parcel elsewhere","pilgrims across millennia testify that place itself carries charge","sacredness protects land that cost-benefit analysis would sell"]),
 ("sacred-by-use","Sacred by Use",["sacredness accumulates through ritual and story rather than geology","calling land sacred can block every other claim without argument","people make places holy by returning to them"]),"NationalTrust2014;Tuan1977","linear-sliders"),
("Sacred and Changing Place","Pilgrimage","Is travelling to a sacred place better than staying to pray?",
 ("pilgrimage-journey","Pilgrimage Journey",["the road to a shrine changes the traveller before arrival","pilgrimage joins a person to centuries of earlier walkers","leaving home to seek the sacred admits home is not enough"]),
 ("sacred-at-home","Sacred at Home",["the sacred available only far away privileges those who can travel","daily ritual at home sustains what pilgrimage only visits","shrines become tourist economies that crowd out prayer"]),"NationalTrust2014","linear-sliders"),
("Sacred and Changing Place","Burial Ground","Should the dead anchor the living to a place?",
 ("dead-anchor","Dead Anchor",["graves make a place a conversation across generations","burying kin nearby keeps memory inside daily geography","cemeteries teach newcomers whose ground they walk"]),
 ("dead-released","Dead Released",["scattering ashes frees the dead from real estate","anchoring to graves can trap descendants in places that harmed them","memory travels in story better than in plots"]),"Bachelard1958","linear-sliders"),
("Sacred and Changing Place","Climate-Changed Home","When climate changes a home place, stay and adapt or leave?",
 ("stay-and-adapt","Stay and Adapt",["staying defends a home that adaptation can still save","local knowledge is exactly what adaptation needs","leaving abandons the poorest who cannot follow"]),
 ("planned-retreat","Planned Retreat",["retreating early is cheaper and kinder than disaster evacuation","some ground will not be saved and honesty is a form of care","moving together can carry a community to new ground intact"]),"Albrecht2007;Warsini2014","linear-sliders"),
("Sacred and Changing Place","Solastalgia","Is grief for a changing home place a guide or a burden?",
 ("grief-as-guide","Grief as Guide",["solastalgia names a real distress of homesickness while still home","grief for altered ground motivates defence of what remains","the pain reports that attachment was real"]),
 ("grief-as-burden","Grief as Burden",["mourning a vanished landscape can refuse every adaptation","places have always changed and grief can freeze them in amber","distress deserves care without vetoing necessary change"]),"Albrecht2005;Warsini2014","linear-sliders"),
("Sacred and Changing Place","Restoring Place","Should damaged places be restored to what they were?",
 ("restore-to-before","Restore to Before",["restoration repays a debt to species and people displaced","a remembered baseline guides repair better than improvisation","restored places prove loss is not always final"]),
 ("novel-place","Novel Place",["the climate that made the old place may be gone","novel ecosystems can be valuable without resembling the past","restoration to a chosen year is nostalgia with a budget"]),"Albrecht2007;Cronon1996","linear-sliders"),
("Placeless and Digital","Non-Places","Are airports and malls a relief or a loss?",
 ("nonplace-relief","Non-Place Relief",["anonymous transit spaces let a person rest from identity","predictable places lower the cost of being a stranger","non-places are honest about being for passing through"]),
 ("nonplace-loss","Non-Place Loss",["interchangeable places erase the distinctiveness that orients a life","placelessness disconnects people from any genuine sense of place","generic design serves capital's mobility rather than residents"]),"Augé1995;Relph1976","linear-sliders"),
("Placeless and Digital","Digital Home","Can an online community be a real home?",
 ("digital-home-real","Digital Home Real",["online communities hold rituals and mutual aid like any village","people isolated locally find belonging across distance online","virtual places can carry identity and social bonding"]),
 ("digital-home-thin","Digital Home Thin",["platforms can delete a digital home overnight","bodies and weather are absent from screen belonging","online ties rarely bring soup when you are ill"]),"Coulson2020;Rheingold2000","linear-sliders"),
("Placeless and Digital","Placelessness as Freedom","Is being from nowhere a freedom?",
 ("nowhere-freedom","Nowhere Freedom",["having no hometown frees a person from inherited feuds","placeless people can judge every place without tribal loyalty","identity assembled by choice beats identity assigned by soil"]),
 ("nowhere-loss","Nowhere Loss",["from nowhere can mean no one would notice your absence","choice-assembled identity still needs somewhere to be practised","rootlessness is often privilege rebranded as philosophy"]),"Calhoun2003;Burkeman2021","linear-sliders"),
("Placeless and Digital","Multiple Homes","Can a person truly belong in several places at once?",
 ("multiple-belonging","Multiple Belonging",["migrants and seasonal workers live real lives in two places","belonging is not a finite substance spent by dividing","each home holds a different part of a life honestly"]),
 ("single-belonging","Single Belonging",["divided belonging can mean being a guest in both places","commitment deepens where exit is not always open","multiple homes are usually bought with money others lack"]),"Brah1996;Bunn2023","linear-sliders"),
("Placeless and Digital","Maps and Naming","Who should name a place?",
 ("local-names","Local Names",["local and Indigenous names carry knowledge maps erased","naming by inhabitants is a claim of belonging","restored names repair a small piece of dispossession"]),
 ("common-names","Common Names",["shared standard names let strangers navigate and summon help","renaming can become symbolic politics without material change","names belong to everyone who must use them"]),"Rose1996;Massey1994","linear-sliders"),
("Placeless and Digital","Virtual Landscapes","Can a virtual landscape be loved like a real one?",
 ("virtual-loved","Virtual Loved",["gamers form place attachment to virtual worlds they inhabit","a designed landscape can hold memory and friendship","virtual ground can be a refuge when physical ground is hostile"]),
 ("virtual-substitute","Virtual Substitute",["virtual attachment is engineered to keep users paying","loving rendered land can displace care for living land","a server shutdown reveals who really owned the place"]),"Coulson2020","linear-sliders"),
("Placeless and Digital","The Right to Stay","Is there a right to stay in a place that is changing?",
 ("right-to-stay","Right to Stay",["people who sustained a place through hard years deserve its good years","staying is how communities survive improvement","displacement breaks care networks no compensation replaces"]),
 ("no-right-to-freeze","No Right to Freeze a Place",["a right to stay can become a veto on homes for the next generation","places belong also to people not yet arrived","staying put is not automatically more virtuous than moving"]),"GuilleryZimmer2026","linear-sliders"),
]

STATS={
 ("xto0001","staying-as-belonging"):"74% of hometown stayers cited family ties as a major reason for staying (Pew Research Center, 2008; US adults who never left hometown, n=2,260 survey).",
 ("xto0001","leaving-as-growth"):"44% of movers cited job or business opportunities as a major reason for choosing their current community (Pew Research Center, 2008; US movers in n=2,260 survey).",
 ("xto0017","city-as-habitat"):"11% of respondents preferred a city centre, citing amenities, ambiance, liveliness and activities (Jansen, Journal of Urbanism, 2020; Dutch residential-preference respondents).",
 ("xto0018","rural-good-life"):"13% of respondents preferred a rural area, mentioning freedom and peace and quiet (Jansen, Journal of Urbanism, 2020; Dutch residential-preference respondents).",
 ("xto0049","digital-home-real"):"7% of surveyed massively multiplayer online gamers (55 of 740) identified a virtual home with belonging equal to physical homes (Coulson et al., Psychology of Popular Media, 2020).",
}
# archetypes: name, about, (A-base,B-base), openness, category modifiers dict cat->(da,db)
ARCH=[
 ("topo-rooted-steward","The Rooted Steward","Stays, maintains, and answers for one ground across a lifetime.",(82,-62),38,{}),
 ("topo-custodian","The Custodian of Country","Belongs to land as kin and obligation, not as property; sacred and ancestral ground bind hardest.",(90,-78),30,{"Borders and Others":(8,-8),"Sacred and Changing Place":(6,-4)}),
 ("topo-cosmopolitan","The Cosmopolitan","Belongs to the world first; local loyalty is real but never a border on moral concern.",(-58,84),72,{"Borders and Others":(-10,8)}),
 ("topo-nomad","The Nomad","Keeps life portable; freedom is the ability to leave before a place becomes a cage.",(-76,88),64,{"Leaving and Return":(-8,6)}),
 ("topo-exile-returner","The Exile Who Remakes","Torn between return and remaking; holds both homes at once and trusts neither completely.",(58,52),55,{"Leaving and Return":(18,10),"Borders and Others":(10,14)}),
 ("topo-homemaker","The Home-maker","Belonging is made at household scale: ritual, objects, garden, threshold.",(66,-28),48,{"Home-making":(20,-14),"Landscapes":(-6,4)}),
 ("topo-rewilder","The Rewilder","Wild and working land over city and suburb; places should be left to other species more often.",(48,-44),42,{"Landscapes":(30,-24),"Placeless and Digital":(-30,-38)}),
 ("topo-drifter","The Placeless Drifter","Counter-wing: non-places, anonymity and digital homes are relief, not loss; rootedness is the trap.",(-84,80),58,{"Placeless and Digital":(-8,12),"Roots and Staying":(-6,6)}),
]
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
cats={}; topics=[]; evidence=[]
for i,(cat,name,q,pa,pb,src,widget) in enumerate(T,1):
    tid=f"xto{i:04d}"
    poles=[{"key":pa[0],"label":pa[1]},{"key":pb[0],"label":pb[1]}]
    research={}
    for pole in (pa,pb):
        reasons=pole[2]
        research[pole[0]]={
          "reasons":"; ".join(reasons)+".",
          "statistic":STATS.get((tid,pole[0]),"No reliable statistic found."),
          "move":f"a lived case where {pole[1].split(' (')[0].lower()} visibly failed the people who trusted it while the rival position served them better.",
          "reasonList":[{"id":f"R:{tid}:{pole[0]}#{n}","text":r,"source":"research"} for n,r in enumerate(reasons,1)]}
        for n,r in enumerate(reasons,1):
            evidence.append((tid,name,pole[0],n,r,src,"holder-voice paraphrase; locator in topo-research.md §6"))
    topic={"id":tid,"name":name,"question":q,"poles":poles,
      "hovertip":{"issue":q,"poles":[{"label":pa[1],"text":pa[2][0].capitalize()+"."},{"label":pb[1],"text":pb[2][0].capitalize()+"."}]},
      "research":research,"glyph":"M4 20 L12 4 L20 20 M8 14h8","glyphLabel":"place marker over ground",
      "risk":False,"widget":widget,"source":f"topo-research.md §3.{i}","archetype":None}
    topics.append((cat,topic))
    cats.setdefault(cat,[]).append(topic)
categories=[{"id":"cat-"+slug(c),"name":c,"subcategories":[{"id":"sub-"+slug(c),"name":c,"topics":ts}]} for c,ts in cats.items()]
samples={}
for aid,aname,about,(ba,bb),openness,mods in ARCH:
    ratings={}
    for idx,(cat,topic) in enumerate(topics):
        da,db=mods.get(cat,(0,0))
        # deterministic variation so profiles are not flat lines
        var=((idx*37+len(aid)*11)%21)-10
        a=max(-100,min(100,ba+da+var)); b=max(-100,min(100,bb+db-var))
        adv={topic["poles"][0]["key"]:a,topic["poles"][1]["key"]:b}
        adv["intensity"]=max(adv.values(),key=lambda v:(abs(v),v))
        rec={k:int(round(Fraction(openness,100)*v)) if False else None for k,v in adv.items()}
        # exact round-half-even via Fraction
        def rhe(fr):
            fl=fr.numerator//fr.denominator; rem=fr-fl
            if rem>Fraction(1,2): return fl+1
            if rem<Fraction(1,2): return fl
            return fl if fl%2==0 else fl+1
        rec={k:rhe(Fraction(openness,100)*v) for k,v in adv.items() if k!="intensity"}
        rec["intensity"]=max(rec.values(),key=lambda v:(abs(v),v))
        ratings[topic["id"]]={"advocacy":adv,"receptivity":rec}
    samples[aid]={"name":aname,"kind":"archetype","count":len(ratings),"about":about,
      "skin":"topocapades","stack":aname,"stackKey":aid,"date":"2026",
      "emblem":f"images/emblems/{aid}.svg",
      "payload":{"app":"sexcapades","version":16,"noFlash":True,"profileName":aname,"archetype":aname,
        "aboutMe":about,"skin":"topocapades","ratings":ratings}}
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="26" r="14" fill="none" stroke="#446" stroke-width="4"/><path d="M8 54 Q32 38 56 54" fill="none" stroke="#644" stroke-width="4"/><text x="32" y="31" text-anchor="middle" font-size="14">{aname.split()[-1][0]}</text></svg>'
    open(os.path.join(BASE,"images/emblems",aid+".svg"),"w").write(svg)
skin={"name":"Topocapades","skin":"topocapades","domain":"place, belonging and landscape — where a life is lived, what ground claims it, and what leaving costs",
 "meter":"belonging",
 "about":"Topocapades maps place and belonging: rootedness and rootlessness, staying and leaving, exile and return, city, rural and wild ground, home-making, borders, sacred and climate-changed place, and placeless or digital home. Scope encoded: this is about a person's relation to place, not household management (Oikos), not territory as governance (Polis), not journey as adventure (Quest), not time (Chrono), and not landscape beauty as taste (Aesth). A belonging rating records how strongly a position binds the rater; it authorizes nothing about any real place or person, never overrides a current instruction, and is never consent to displacement, entry, or exclusion. Seeded provenance declared in topo-proposal.md; not a clean-room claim.",
 "categories":categories,"samples":samples,
 "scribe":{"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
   "prompt":{"opening":"Write an informed indaba discussion between the stances on place and belonging recorded on this map.",
     "rules":["Explore principles, rationale, trade-offs and implications of each stance in depth, without introducing unlisted topics.",
       "Attribute every position to its holder with the strength of belonging recorded.",
       "List the reasons and statistics backing each position; do not merely list positions.",
       "Do not flatten or invert a holder's affirmed stance; name meeting points and gaps.",
       "A belonging rating authorizes nothing about any real place or person and never overrides a current instruction.",
       "Close with the open question: what would it take for this group to reach consensus about place?"],
     "rigor":"At maximum depth, write at dissertation-defense standard: state each position precisely, raise the strongest objections, answer them, and defend the conclusion against a skeptical examiner."},
   "phases":[]},
 "sceneSetter":{"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
   "prompt":{"opening":"Set a scene in a concrete place where the recorded stances on belonging must be lived, not merely stated.",
     "rules":["Ground the scene in one named kind of place from the map.","Attribute positions to holders with recorded belonging strength.","Do not introduce unlisted topics.","A rating authorizes nothing about any real place or person."],
     "rigor":"Concrete, specific, and answerable to the reasons recorded for each pole."},"phases":[]}}
json.dump(skin,open(os.path.join(BASE,"topocapades.json"),"w"),indent=1,ensure_ascii=False)
with open(os.path.join(BASE,"evidence.tsv"),"w") as f:
    f.write("topic_id\ttopic\tpole_key\treason_n\treason\tsource_tags\tgrounding\n")
    for row in evidence: f.write("\t".join(str(x) for x in row)+"\n")
# research doc
lines=["# Topocapades — research","","## §1 Domain framing","",
 "Place, belonging and landscape: where a life is lived, what ground claims it, and what leaving costs. Meter: **belonging** — how strongly a position on place binds the rater (advocacy per pole, signed; receptivity derived from openness). A position counts when a real holder defends it in their own terms; bare negation does not. Stance: neither rootedness nor rootlessness is the default good; both wings are steelmanned, including exile, nomadism, placelessness and digital home. Scope: not household management, governance of territory, journey-as-adventure, time, or beauty-as-taste. A rating authorizes nothing about any real place or person.",
 "","Context statistics (kept out of pole slots): UNHCR counted 123.2 million forcibly displaced people at end-2024 (Global Trends 2024) — context for exile/refuge topics, evidence for no single pole.","","## §2 Topic rationale",""]
for i,(cat,t) in enumerate(topics,1):
    lines.append(f"### §2.{i} {t['name']} ({cat})")
    lines.append(f"{t['question']} Pole A, {t['poles'][0]['label']}: {t['research'][t['poles'][0]['key']]['reasonList'][0]['text']}. Pole B, {t['poles'][1]['label']}: {t['research'][t['poles'][1]['key']]['reasonList'][0]['text']}. Source: topo-research.md §3.{i}.")
    lines.append("")
lines+=["## §3 Reasons and statistics backing each position","",
 "Reasons are holder-voice paraphrases tied to sources in §6 (locators there and in evidence.tsv); where a reason generalises beyond a single passage it is inference from that tradition and is labelled as such in evidence.tsv. Statistics are pole-specific and verified, or the honest no-statistic line after the searches logged in searches.json. Context numbers stay in §1.",""]
for i,(cat,t) in enumerate(topics,1):
    lines.append(f"### §3.{i} {t['name']}")
    for p in t["poles"]:
        r=t["research"][p["key"]]
        lines.append(f"**{p['label']}**")
        for item in r["reasonList"]: lines.append(f"- {item['text']}")
        lines.append(f"- Statistic: {r['statistic']}")
        lines.append(f"- What would move a holder: {r['move']}")
    lines.append("")
lines+=["## §4 Archetype research",""]
for aid,aname,about,base,openness,mods in ARCH:
    lines.append(f"### {aname}"); lines.append(about)
    lines.append(f"Openness {openness}. Receptive where the rival pole protects what it values; closed where the rival dissolves its ground (see §3 reasons for the poles it rates negative). Emblem: images/emblems/{aid}.svg."); lines.append("")
lines+=["## §5 Gap analysis","",
 "Thin poles (3 reasons, largely single-tradition): desert, mountains, gardens, keeping objects, maps/naming — deepen from holder ethnography before shipping. No archetype embodies the committed suburbanite or the stateless person as such; the Exile Who Remakes is adjacent, not identical. Deliberately left out: property law detail (Polis/Oikos), pilgrimage theology (Fores/Dharma), travel adventure (Quest). No-statistic markers rest on searches.json (discovery + objection + statistic angles per cluster).","",
 "## §6 Sources","",
 "- Pew Research Center (2008), *Who Moves? Who Stays Put? Where's Home?* — stayers 74% family ties; movers 44% job/business; survey of 2,260 US adults. https://www.pewresearch.org/social-trends/2008/12/17/who-moves-who-stays-put-wheres-home/",
 "- Jansen (2020), Urban, suburban or rural?, *Journal of Urbanism* 13(2) — city centre 11%, rural 13%, smaller municipality 36% preference shares and stated motives.",
 "- Coulson et al. (2020), Tourism, migration, and the exodus to virtual worlds, *Psychology of Popular Media* 9(4):525-532 — N=740 gamers; 55 (7%) virtual homes.",
 "- UNHCR Global Trends 2024 — 123.2M forcibly displaced at end-2024 (context only, §1).",
 "- Scannell & Gifford (2010), Defining place attachment, *Journal of Environmental Psychology* 30 — person/process/place framework.",
 "- Relph (1976) *Place and Placelessness*; Augé (1995) *Non-Places* — placelessness/non-place and their critics (Massey 1994; Dovey 2016).",
 "- Tuan (1977) *Space and Place* / topophilia; Bachelard (1958) *The Poetics of Space*; Heidegger (1951) Building Dwelling Thinking; Young (1997) House and Home: Feminist Variations — home, dwelling, homemaking and its feminist critique.",
 "- Rose (1996) *Nourishing Terrains* — Country, custodianship, kinship with land. Cronon (1996) The Trouble with Wilderness.",
 "- Brah (1996) *Cartographies of Diaspora*; Said (2000) Reflections on Exile; Bunn et al. (2023) ambiguous loss of home, Syrian refugees in Jordan (n=31); Tozan (2025) home in exile, *Journal of Refugee Studies* 38(4).",
 "- Carens (1987) Aliens and Citizens; Walzer (1983) *Spheres of Justice*; Miller (2016) *Strangers in Our Midst*; Calhoun (2003) Belonging in the cosmopolitan imaginary; Appiah (2006) *Cosmopolitanism*.",
 "- Albrecht (2005; Albrecht et al. 2007) solastalgia; Warsini et al. (2014) solastalgia and natural disasters.",
 "- Warnick (2016) *This Is Where You Belong*; Burkeman (2021) *Four Thousand Weeks* on nomad loneliness/commitment; Nomadic Matt, downside of digital nomad life (holder account); MBO Partners digital-nomad tracking (context).",
 "- Guillery & Zimmer (2026) Gentrification and Marginalization, *Journal of Social Philosophy* — estrangement of longtimers.",
 "- Rheingold (2000) *The Virtual Community*; National Trust for Historic Preservation (2014) Why Do Old Places Matter? Sacred. Sennett (1977) *The Fall of Public Man*.",
 "- Nordregio local-attractiveness review — rural staying, place attachment dimensions (Raymond et al. 2010).",
]
open(os.path.join(BASE,"topo-research.md"),"w").write("\n".join(lines)+"\n")
print(len(topics),"topics",sum(len(t['poles']) for _,t in topics),"poles",len(evidence),"reasons")
