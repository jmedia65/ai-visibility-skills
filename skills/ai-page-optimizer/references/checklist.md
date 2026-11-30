# Page checklist

Every check, its evidence and how to read it. Google's guidance behind each one, with sources: `page-rules.md`.

**Essentials** are marked ★ and count toward "X of Y essentials in place". **Status for every item:** **OK**, **Fix**, **Needs the owner** or **Not checked** (with the reason).

**Sources:** `page.json` (the site scan of this page and the homepage), `access.json` (the crawler check of this page), the page's full text, `profile.md`, the user's answers, and competitor pages if you read any.

## 1. Can be found

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| F1 ★ | Indexable and allowed to show a snippet | `access.json` `pages[].meta_robots`; the page's `<meta name="robots">` and `X-Robots-Tag` | `noindex` or `nosnippet` on the page: **Fix**, critical. Google says a page must be indexed and eligible for a snippet to appear in its AI features. `data-nosnippet` on key sections: mention it. |
| F2 ★ | AI search bots can reach it | `access.json`: robots.txt rules and live results for this URL | Read it with `access-results.md`. A search or user-triggered bot blocked from this page: **Fix**, and suggest the `ai-bot-access-check` skill for the full picture. Training bots blocked: the owner's choice, not a finding. |
| F3 | Key content is in text | the page's text vs its images and downloads | Prices, service areas, hours or key details only inside images, PDFs or embedded widgets: **Fix**. Google recommends important content in text form. |

## 2. Title and description

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| T1 ★ | Title says what, where and who | `<title>` in `page.json` | A good local service title names the service, the town and the brand, concisely: "Drain Cleaning in Riverside, CA \| Oakline Plumbing". Missing town or service, repeated keywords, or the same title as other pages: **Fix**. |
| T2 | Meta description is specific to this page | the meta description in `page.json` | Missing, copied from the homepage, or a keyword list: **Fix**, with a draft that describes this page. Google may still choose its own snippet. |

## 3. The opening

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| O1 ★ | The first lines say who, what and where | the H1 and the opening text | A visitor (or an AI tool summarizing the page) should know within two sentences what the service is, where it's offered and who offers it. A slogan or a generic welcome instead: **Fix**, with a rewritten opening. |

## 4. Substance: what only this business can say

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| S1 ★ | **Specifics, not commodity text** | the page's text | Google favors "non-commodity" content. Look for what only this business knows: how the job is done, how long it takes, the area served, how pricing works, guarantees, equipment, real situations it handles. A page that could belong to any business in the field: **Fix**. List the specifics that are missing, as questions for the owner. |
| S2 ★ | No filler or copied text | the page's text; other pages in `page.json`; a web search for a distinctive sentence if available | The same paragraph repeated on the page or across pages, placeholder text ("Lorem ipsum"), or text copied word for word from other sites: **Fix**. Quote it. |
| S3 ★ | How pricing works | `pricing_signals`; the page's text | No hint at all of how pricing works (ranges, call-out fee, free estimate, hourly vs fixed, consultation fee, insurance): **Fix**. Never invent a price: suggest what the owner could state, with `[confirm]`. |
| S4 | Real customer questions answered | the user's questions; Search Console queries (screenshot); competitor pages | Questions customers ask that the page doesn't answer: **Fix**, with a visible questions-and-answers block. Answers only from facts the owner gave or the site states; `[confirm]` the rest. |
| S5 | Compared with competitor pages | 1-2 competitor pages for the same service and town, found with web search | Optional, only with web search. Note what they cover that this page doesn't (not their wording). Label it "approximation: pages web search surfaced on [date]". Never copy their text. |

## 5. Proof and trust

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| P1 ★ | Proof on the page | the page's text: reviews, testimonials, credentials, licenses, years in business, named people | No proof at all: **Fix**. Suggest only proof the owner can confirm. In regulated industries (legal, medical, financial), testimonials and claims can be restricted: tell the owner to check their rules. |
| P2 | Who's behind it | named people, their roles and qualifications | For expertise-heavy services, say who does the work or wrote the page, using only real names and credentials from the site or the owner. Never invent an author or credential. |

## 6. Next step

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| N1 ★ | A clear next step that works | `calls_to_action` and `booking_links` in `page.json` | No call to action, or a broken booking link or form: **Fix**. The phone number should be tappable (`tel:` link) on a service page. |

## 7. Structure and links

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| L1 | Headings that guide | the headings in `page.json` | One clear H1, then headings a visitor could scan. No ideal number. Headings that are all slogans or all keywords: suggest better ones. |
| L2 | Internal links | links on this page and pages linking to it (`page.json`, the homepage) | Not linked from the homepage or a services page, or no links to related services, or "click here" anchors: **Fix**, with suggested links and anchor text. |
| L3 | Images | images and their alt text | Missing alt text on meaningful images, or no real photos of the work or team: suggest it. Stock photos aren't a fault, but real photos support the page. |

## 8. Structured data

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| D1 ★ | Correct, current and matching | `jsonld` items on this page and the homepage in `page.json` | Read `structured-data.md`. **Fix** if: the type is deprecated (`Attorney`, `ProfessionalService`) or vaguer than it could be; the name, phone, address or hours differ from the visible site or `profile.md`; it marks up anything not visible; it adds review stars to the business's own markup; or it uses FAQPage expecting rich results. Missing structured data on a page that's otherwise strong is a medium finding, never the top fix. |

## 9. Freshness

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| R1 | Nothing out of date | dates on the page; years ("since 2010", "in 2023"); prices; staff names vs the team page | Outdated years, old prices, departed staff or expired offers: **Fix**. Quote them. |

## How to rank the changes

1. Anything that keeps the page out of search or AI features (F1, F2).
2. Broken next steps (N1) and wrong facts.
3. The opening and title (O1, T1).
4. Substance and proof (S1-S3, P1).
5. Everything else, with structured data last unless it's wrong or misleading.
