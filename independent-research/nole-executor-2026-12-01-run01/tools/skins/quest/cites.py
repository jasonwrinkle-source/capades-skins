# Quest: formats Key-results citations from the registry verified online (cites_verified.json: Crossref works/{doi} for
# articles and DOI books, Open Library then Crossref for other books; produced 2026-12-02 by quest-work/verifyfast.py).
# W = licences, publisher statements, organised-play rules, convention codes and safety-tool texts fetched directly 2026-12-02 and quoted in their own words.
import json, os, html, re
_h=os.path.dirname(os.path.abspath(__file__))
V=json.load(open(os.path.join(_h,"cites_verified.json")))
from cites_src import A, B, DISPLAY
MAN=json.load(open(os.path.join(_h,"manual.json")))
def _fmt(k):
    if k in MAN:
        r=dict(MAN[k]); r["authors"]=[]
    else:
        v=V[k]; assert v["status"]=="OK", (k, v["status"]); r=v["rec"]
    if k in A:
        au,yr,ti,doi=A[k]; au=DISPLAY.get(k,au+(" et al." if len(r.get("authors") or [])>2 else ""))
        y=r["year"]; ven=re.sub(r"\s+"," ",re.sub(r"<[^>]+>","",html.unescape(r.get("venue") or r.get("publisher") or ""))).strip(); loc=", ".join(x for x in [f"*{ven}*"+(f" {r['vol']}" if r.get("vol") else ""), r.get("page") or ""] if x)
        return f"{au} ({y}, {loc}) '{ti}' doi:{doi}"
    au,yr,ti=B[k]; au=DISPLAY.get(k,au)
    return f"{au} ({yr}) *{ti}*"
def K(*ks): return "; ".join(_fmt(k) for k in ks)

W={
# Licences and publisher statements
"wotcc":"Wizards of the Coast, 'OGL 1.0a & Creative Commons' (Kyle Brink, 27 Jan 2023): 'We are leaving OGL 1.0a in place, as is. Untouched.'; 'This Creative Commons license makes the content freely available for any use. We don't control that license and cannot alter or revoke it.' (dndbeyond.com)",
"srd52":"Wizards of the Coast, SRD page FAQ: 'Wizards of the Coast cannot revoke or alter SRD 5.2 or remove it from Creative Commons'; SRD 5.2 legal notice: provided 'free of charge… under the terms of the Creative Commons Attribution 4.0 International License' (dndbeyond.com) [Revision: SRD v5.2.1, page updated 2 Mar 2026]",
"srdfan":"Wizards of the Coast, SRD page: 'The SRD and Creative Commons do not apply to the use of D&D content in streaming, fan art, cosplay, and other fan content; these are permitted as described in Wizards’ Fan Content Policy' (dndbeyond.com)",
"orcfaq":"Paizo, ORC License page and FAQ: 'No one controls the ORC License'; the licence cannot be 'repealed, revoked, or deauthorized by anyone. Not ever. There will be no subsequent versions.' (paizo.com/orclicense)",
"orcwhy":"Paizo, ORC FAQ: 'Roleplaying games do an amazing job of infusing protectable creative descriptions with unprotectable game rules in a way that is challenging to separate under copyright law. This complexity has had a stifling effect on creativity in our industry.' (paizo.com/orclicense)",
"remaster":"Paizo, 'Pathfinder Second Edition Remaster Project' (2023): the move to the ORC licence 'will result in a few minor modifications to the Pathfinder Second Edition system, notably the removal of alignment'; those elements 'remain a part of the corpus of Pathfinder Second Edition rules for those who still want them' (paizo.com)",
"bitdcc":"Blades in the Dark licensing page: the Forged in the Dark SRD is 'available for use under the Creative Commons Attribution (CC-BY) license'; 'this is not “viral”—you don’t have to make your derived content open at all' (bladesinthedark.com)",
"fatecc":"Fate SRD licensing page: 'If you are uncertain which license to choose, we recommend using the Creative Commons license' (fate-srd.com)",
"dwagenda":"Dungeon World SRD (CC BY 3.0), GM agenda: 'Portray a fantastic world', 'Fill the characters’ lives with adventure', 'Play to find out what happens'; 'You’re not trying to beat the players' (dungeonworldsrd.com)",
"finch":"Matthew J. Finch, *A Quick Primer for Old School Gaming* (2008, free PDF): 'Most of the time in old-style gaming, you don’t use a rule; you make a ruling'; the referee is 'not playing a tournament against the players, where he’s restricted by rules and required to offer up well-gauged, well-balanced challenges' (archive.org copy of the Mythmere Games PDF)",
# Safety tools
"xcard":"John Stavropoulos, X-Card (CC BY-SA 3.0): 'The X-Card is an optional tool'; 'You don’t have to explain why.'; 'the people playing here are more important than the game we're playing' (tinyurl.com/x-card-rpg)",
"xcardgm":"John Stavropoulos, X-Card notes: 'Some GMs (usually those who haven't used the X-Card) fear that the X-Card will limit their creativity. Many GMs who use the X-Card find the opposite is true.'; 'It it not okay to say \"but you didn't use the X-Card\" as a defense' (tinyurl.com/x-card-rpg)",
"dhlv":"Darrington Press, Daggerheart Session Zero page: 'Lines are topics that players do not want in the game. They should not appear in any form. Veils are topics that players do not want to feature in the game, but can still exist in the world.'; lines and veils are 'designed by Ron Edwards to be first employed in a session zero' (daggerheart.com)",
"tstk":"TTRPG Safety Toolkit (co-curated by Kienna Shaw and Lauren Bryant-Monk): 'a free resource making TTRPG safety/support tools easy to approach and use'; 'a living resource, meant to change as safety tools and the conversations around them develop and grow' (ttrpgsafetytoolkit.com)",
"a5esz":"Level Up Advanced 5th Edition, Safety Tools: 'Session zero is an invaluable safety tool'; 'In roleplaying games a session zero is the equivalent of a job interview' (a5e.tools)",
# Organised play and conventions
"pfscoc":"Paizo Organized Play Code of Conduct: 'at no time should a player or Game Master (GM) feel excluded or threatened at the table'; 'If a participant has been asked to stop any problematic behavior, they are expected to comply immediately, or will be asked to leave the table.' (paizo.com/organizedplay/policies)",
"pfscont":"Pathfinder Society Guide (v4.04): 'GMs are empowered to choose alternate descriptions, utilize lines and veils, or incorporate X cards… to provide the best gaming experience possible'; Paizo's character-options page: 'GMs are encouraged to implement safety tools such as the X-Card at their tables' (paizo.com)",
"pfspvp":"Pathfinder Society Guide (v4.04): 'engaging in non-consensual character-versus-character conflict is prohibited'; 'players must obtain the consent of other players before taking an action that would include another PC in a damaging effect' (paizo.com)",
"pfsdeath":"Pathfinder Society Guide (v4.04): 'character death is a very real possibility (and a necessary one to maintain a sense of risk and danger in the game)'; 'While we don’t advocate fudging die rolls, consider the experience of the players when deciding whether to use especially lethal tactics'; 'Most players whose first experience in a campaign results in a character death don’t return to the campaign.' (paizo.com)",
"pfscheat":"Pathfinder Society Guide (v4.04): 'Cheating behaviors include, but are not limited to, falsifying rolls, forging records, using unapproved resources' (paizo.com)",
"alsafe":"D&D Adventurers League DM's Guide v2026.2: 'Discuss the following with your players before the session'; 'Pregame and Postgame Discussions. Explain any content warnings. Safety plan together to prevent and prepare for issues.'; 'TTRPG safety tools are found online.' (Wizards of the Coast) [Revision: 'Final AL Playable Version Released: November 25, 2025']",
"aldisrupt":"D&D Adventurers League DM's Guide v2026.2: 'Address disruptions as soon as any of you might be uncomfortable. Take the player aside to discuss solutions. If the problem persists, follow your code of conduct' (Wizards of the Coast)",
"gencoc":"Gen Con Policies: 'Don’t harass other attendees, staff, or vendors. Respect everyone's physical and social boundaries and their personal property.'; 'Harassing or offensive behavior will not be tolerated' (gencon.com)",
"genban":"Gen Con, 'Gen Con's Stance on Abuse & Harassment': 'we flat-out don’t tolerate harassers or abusers in our community or at our convention' (gencon.com)",
"genacc":"Gen Con Policies: 'Attendees with accessibility-related needs may request exceptions to this policy through Accessibility Services.' (gencon.com)",
# AI
"wotai":"Wizards of the Coast, 'Updated Statement on AI' (19 Dec 2023): 'We require artists, writers, and creatives contributing to the D&D TTRPG to refrain from using AI generative tools to create final D&D products.' (dndbeyond.com) [Revision: policy as stated Dec 2023]",
"wotgiants":"Wizards of the Coast, community update (11 Aug 2023): 'We require that artists refrain from using AI Art Generation tools as part of their art creation process for developing D&D art.'; 'The heart of D&D is human creativity and imagination.' (dndbeyond.com)",
"paizoai":"Paizo, 'Paizo and Artificial Intelligence' (2023): 'all work submitted to us for publication be created by a human'; 'Paizo will not use AI-generated “creative” work of any kind for the foreseeable future.' (paizo.com)",
"pfinfai":"Pathfinder Infinite Content Guidelines: AI-generated content 'is not permitted in Pathfinder Infinite / Starfinder Infinite community content titles. No permission is granted to use Pathfinder or Starfinder materials in connection with any training of any AI tools.' (pathfinderinfinite.com, via fetch) [Revision: page dated 24 Sep 2026]",
"dtrpgai":"DriveThruRPG help page (12 May 2026): 'AI-Generated content is set to viewable by default'; users can 'filter out' AI-generated content; 'Storytellers Vault does not allow the use of any AI-Generated Content in community content products.' (drivethrurpg.com, via fetch) [Revision: page dated 12 May 2026]",
"cocks":"Company executive claim — Hasbro CEO Chris Cocks (Goldman Sachs conference, Sep 2024, as reported by Gizmodo): 'I play with probably 30 or 40 people regularly. There’s not a single person who doesn’t use AI somehow for either campaign development or character development or story ideas'; 'we need to make sure we pay creators for their work, and we need to make sure we’re clear when something is AI-generated' (gizmodo.com)",
# Representation and access
"hadozee":"Wizards of the Coast statement on Spelljammer's hadozee (Sep 2022), as reported by NME: Wizards wanted to 'acknowledge and own the inclusion of offensive material', said it had 'failed' players and that the text had not been 'fully vetted' (nme.com)",
"braille":"Wyrmworks Publishing press release (2024): the 5e SRD 'transcribed into braille format', offered 'free of charge in BRF format'; company claim: 'the first time in the history of tabletop roleplaying games that the core rules of any edition have been made available in braille' (wyrmworkspublishing.com)",
"nls":"Wizards of the Coast post (27 Jun 2019), quoted by Bell of Lost Souls: NLS at the Library of Congress released the 'Player's Handbook in a fully navigable audio form' (belloflostsouls.net)",
# Money, media and platforms
"guinness":"Guinness World Records: 'The most money pledged for a Kickstarter TV series project is $11,385,449, and was achieved by Critical Role (USA) between 4 March to 17 April 2019'; Critical Role is 'a weekly livestreamed tabletop roleplaying game' (guinnessworldrecords.com)",
"roll20":"Company claim — Roll20 home page: '15+ million players worldwide'; 'Supporting D&D, Pathfinder, and 1,200+ game systems' (roll20.net) [Revision: read 2 Dec 2026]",
"spclaim":"Company claim — StartPlaying founder Devon Chulick (LinkedIn): 'GMs have earned over $50 million running games on the platform' since its 2020 launch (linkedin.com) [Revision: late-2025 post]",
"spsafe":"Company guidance — StartPlaying help centre: 'when players feel safe and like their boundaries are respected, they're far more likely to keep booking with you'; it names 'the X Card, Lines and Veils, and Stars and Wishes' (intercom.help/startplaying)",
"dmsguild":"Creator account — The Gallant Goblin, on selling on the DMs Guild: 'By default you get 50% of your sales. The other 50% goes to Wizards of the Coast and OneBookShelf, which runs the DMs Guild marketplace.' (gallantgoblin.com)",
}
# Added 2026-12-02 after the freeze (owner decision, give/receive topics): one new fetched text.
W["sow"]="Seed of Worlds blog (14 Dec 2022), pooling older community surveys: 'in old surveys people having to DM who did not want to - 12% who would rather be players, having to DM. Compare this to the 3% who are players who would prefer to DM' (seedofworlds.blogspot.com; a hobbyist's secondary analysis of self-selected surveys)"
