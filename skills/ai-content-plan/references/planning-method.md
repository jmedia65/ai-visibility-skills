# How to build the plan

The plan answers one question: **what should this business publish or improve next, given its own evidence and what its team can actually do?** Google's rules behind it: `content-rules.md`.

## 1. Collect the evidence

List every candidate topic with where it came from. Strongest sources first:

1. **Customers' own questions** (from the user or `profile.md`). Asked by real customers, so always worth answering somewhere.
2. **Search Console** (from `gsc_summary.py`, or a screenshot):
   - **almost there:** searches the site already appears for at positions 5-20. Usually the cheapest wins, by improving the page that already ranks.
   - **questions and price searches:** what people want to know before they call.
   - **searches with no matching page:** a service people search for that has no page of its own.
   - **name share:** if most impressions are for the business's own name, the site mostly reaches people who already know it, so discovery content matters more.
   - **AI impressions** (Generative AI performance report, if exported): pages already shown in AI Overviews or AI Mode. Strengthen those first.
3. **Earlier runs in the business folder:** the audit's AI answer test (questions where competitors were named instead), the page optimizer's "questions for the owner", the GBP audit's post ideas.
4. **The website itself:** services listed only as bullet points, thin pages, old articles, off-topic or copied articles (the audit flags these).
5. **Competitor pages** (optional, with web search, at most two competitors): topics they cover that this business could cover better with its own knowledge. Label it an approximation.

Never add a topic that has no evidence behind it.

## 2. Decide what each topic becomes

For each topic, in this order:

1. **Is it a service the business actually offers, in a place it actually serves?** If unsure, it goes in "Questions for the owner", not in the plan. Searches for services it doesn't offer are not opportunities.
2. **Does a page already cover it?** Then **update** that page: deepen it, answer the question, add the owner's specifics. Suggest running `ai-page-optimizer` on it. Updating comes before writing anything new.
3. **Do two pages cover the same thing?** Then **merge** them into the stronger one.
4. **Is it a main service with no page of its own?** Then a **new service page**.
5. **Is it a question customers ask before or after buying?** Then an **article**, or a **section on the service page** if the answer is short. Prefer the section when the answer is a few sentences.
6. **Is it timely, or a story from real work?** Then a **newsletter** or **social post**, often reused from a page.
7. **None of the above, or it would break a rule in `content-rules.md`?** Then it goes under **Not recommended**, with the reason.

## 3. Rank and size the plan

Score each item roughly, and explain it in one line, not with numbers:

- **Impact:** high if customers ask it often, Search Console shows real demand (impressions) or an almost-there position, or it supports the business's most important service. Low if the evidence is thin.
- **Effort:** a section or update is small; a new service page is medium; a researched article is larger. Anything that needs facts only the owner has depends on the owner answering first.

Order: high impact and small effort first. Then fit the list to the team's **capacity** (pieces per month; default 2 if not given) over **90 days**, usually 6-12 items. Put updates and missing service pages in month 1. Don't plan more than the team can publish.

## 4. Write a brief for each item

Each brief is short enough to hand to a writer or to the owner:

- **Working title** (plain, specific: the service, the question, the place when it's real).
- **Type and where it goes:** update to [URL], section on [URL], new page at a suggested address, article, newsletter, social.
- **The question it answers**, and its **evidence** (the customer question, the Search Console numbers with the period, the audit finding).
- **The angle:** what this business knows that a generic article doesn't.
- **Outline:** 3-6 headings.
- **Facts the owner must supply:** as questions. Never invent prices, timescales, numbers of jobs, guarantees or credentials.
- **Links:** which existing pages link to it and which it links to, with anchor text.
- **Next step for the reader:** the call to action.
- **Reuse:** one newsletter angle and two social posts drawn from it.
- **Review:** in regulated industries (legal, medical, financial, insurance), "compliance review before publishing".

No word counts. No dates changed without real changes.
