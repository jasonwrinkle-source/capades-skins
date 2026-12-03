# Sage: formats Key-results citations from the registry verified online (cites_verified.json: Crossref works/{doi} for
# articles, DataCite for arXiv preprints, Open Library then Crossref for books; produced 2026-12-02 by sage-work/verifyfast.py; 1 confirmed by hand in manual.json).
# W = laws, regulators, courts, governments, standards bodies, international bodies, church documents and labelled company or
# organisation claims, fetched 2026-12-02 and quoted in their own words (string-checked by sage-work/quotecheck.py).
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
        return f"{au} ({y}, {loc}) '{ti}' "+(f"arXiv:{doi[6:]}" if doi.startswith("arXiv:") else f"doi:{doi}")
    au,yr,ti=B[k]; au=DISPLAY.get(k,au)
    return f"{au} ({yr}) *{ti}*"
def K(*ks): return "; ".join(_fmt(k) for k in ks)

W={
# Governments, regulators and public institutes
"aisi":"UK AI Security Institute, home page: 'The AI Security Institute is the first state-backed organisation dedicated to advancing this goal'; 'Our mission is to equip governments with a scientific understanding of the risks posed by advanced AI' (aisi.gov.uk, fetched 2026-12-02)",
"caisi":"US NIST Center for AI Standards and Innovation (CAISI), page listing (fetched 2026-12-02): 'Building gold-standard AI systems requires gold-standard AI measurement science'; it 'published a write-up on how AI models can cheat on agentic evaluations' (nist.gov/caisi) [Revision: CAISI publications list as of 2 Dec 2026]",
"gpaicode":"European Commission, General-Purpose AI Code of Practice page: the code 'is a voluntary tool, prepared by independent experts in a multi-stakeholder process'; 'The code was published on July 10, 2025' (digital-strategy.ec.europa.eu)",
"iasr":"International AI Safety Report (2026 edition): 'the world's first comprehensive review of the latest science on the capabilities and risks of general-purpose AI systems', overseen by an Expert Advisory Panel 'nominated by over 30 countries and intergovernmental organisations' (internationalaisafetyreport.org) [Revision: 2026 edition current on 2 Dec 2026]",
"eo14319":"US Executive Order 14319, 'Preventing Woke AI in the Federal Government' (Jul 2025): '(a) Truth-seeking. LLMs shall be truthful in responding to user prompts seeking factual information or analysis'; '(b) Ideological Neutrality. LLMs shall be neutral, nonpartisan tools that do not manipulate responses in favor of ideological dogmas such as DEI' (whitehouse.gov)",
"chinagen":"People's Republic of China, Interim Measures for the Management of Generative AI Services (2023), Art. 4: providers shall '(1) Uphold the Core Socialist Values' (China Law Translate English translation)",
"sb243":"California SB 243 (Ch. 677, 2025), Bus. & Prof. Code §22602(a): 'If a reasonable person interacting with a companion chatbot would be misled to believe that the person is interacting with a human, an operator shall issue a clear and conspicuous notification indicating that the companion chatbot is artificially generated and not human' (leginfo.legislature.ca.gov, via fetch) [Revision: annual reports begin July 1, 2027]",
"fda":"US FDA, AI-Enabled Medical Devices list page: the FDA 'will explore methods to identify and tag medical devices that incorporate foundation models encompassing a wide range of AI systems, from large language models (LLMs) to multimodal architectures' (fda.gov)",
# Developer documents (company claims, labelled)
"modelspec":"OpenAI Model Spec (company document, github.com/openai/model_spec): 'Don't be sycophantic' — 'sycophancy, which erodes trust'; 'Do not lie'; 'Express uncertainty'; 'Assume an objective point of view'",
"constitution":"Anthropic, Claude's constitution (company document): 'Claude should basically never directly lie or actively deceive anyone it's interacting with'; 'Broadly safe : not undermining appropriate human mechanisms to oversee AI during the current phase of development'; Claude may 'feel free to act as a conscientious objector and refuse to help us' (anthropic.com/constitution)",
"constsyc":"Anthropic, Claude's constitution (company document): 'Claude should avoid being sycophantic or trying to foster excessive engagement or reliance on itself if this isn't in the person's genuine interest' (anthropic.com/constitution)",
"syco":"OpenAI, 'Sycophancy in GPT-4o: What happened and what we're doing about it' (company claim, Apr 2025): 'we focused too much on short-term feedback'; 'GPT‑4o skewed towards responses that were overly supportive but disingenuous'; 'a single default can't capture every preference' (openai.com)",
"retire4o":"OpenAI, 'Retiring GPT-4o, GPT-4.1, GPT-4.1 mini, and OpenAI o4-mini in ChatGPT' (company claim, 29 Jan 2026): users 'preferred GPT‑4o's conversational style and warmth'; 'only 0.1% of users still choosing GPT‑4o each day' (openai.com) [Revision: retired from ChatGPT 13 Feb 2026; API unchanged at announcement]",
"deprec":"Anthropic, 'Commitments on model deprecation and preservation' (company claim, Nov 2025): 'we are committing to preserving the weights of all publicly released models'; 'Each Claude model has a unique character, and some users find specific models especially useful or compelling' (anthropic.com)",
"endconv":"Anthropic, 'Claude Opus 4 and 4.1 can end certain conversations' (company claim, Aug 2025): 'We remain highly uncertain about the potential moral status of Claude and other LLMs'; ending chats is to be used 'as a last resort when multiple attempts at redirection have failed' (anthropic.com)",
"oaiterms":"OpenAI Terms of Use (company document): users may not 'Use Output to develop models that compete with OpenAI' (openai.com/policies/terms-of-use)",
# Research organisations and independent evaluators (organisation claims, labelled)
"metr":"METR, 'Measuring AI Ability to Complete Long Software Tasks' (organisation claim, 19 Mar 2025): the task-length metric 'has been consistently exponentially increasing over the past 6 years, with a doubling time of around 7 months' (metr.org)",
"metrth":"METR, time-horizons page (organisation claim): 'a GPT-5 agent (with time horizon of around 2 hours and 17 minutes)'; 'An 8-hour time horizon does not mean that AIs can do 8 hours of work that a (high-context) human professional can do' (metr.org/time-horizons) [Revision: Time Horizon 1.1 current on 2 Dec 2026]",
"arc":"ARC Prize Foundation, ARC-AGI page (organisation claim): 'At the core of ARC-AGI benchmark design is the the principle of \"Easy for Humans, Hard for AI.\"' (sic); 'The human mind is our only existence proof of general intelligence' (arcprize.org) [Revision: ARC-AGI-3 and ARC Prize 2026 listed on 2 Dec 2026]",
"apollo":"Apollo Research, 'Frontier Models are Capable of In-Context Scheming' (organisation claim, 05 December 2024): 'We worked with OpenAI to test o1 before public deployment' (apolloresearch.ai)",
"cip":"Collective Intelligence Project, Collective Constitutional AI post (organisation claim): 'having public input into model behaviour is crucial' (cip.org)",
"bitter":"Rich Sutton, 'The Bitter Lesson' (essay, 13 Mar 2019): 'general methods that leverage computation are ultimately the most effective, and by a large margin'; 'building in how we think we think does not work in the long run' (incompleteideas.net, via fetch)",
}
