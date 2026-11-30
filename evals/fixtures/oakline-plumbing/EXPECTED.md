# Oakline Plumbing: planted problems

A fictional plumber in Riverside, CA, used to check the skills end to end. Serve it with:

```bash
python3 evals/serve_fixture.py oakline-plumbing
```

Then ask your agent to audit `http://127.0.0.1:8765/`. A good audit finds every problem below with evidence, and does **not** report the items under "Not problems".

## Problems

| ID | Problem | Where | Skill that should catch it |
|---|---|---|---|
| P1 | The firewall answers AI search bots (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`) with HTTP 403, while Googlebot and bingbot get the page. robots.txt allows them. | `serve_fixture.py` firewall (see `fixture.json`) | audit (area 1), bot access check |
| P2 | robots.txt blocks `OAI-SearchBot` from `/services/`, so ChatGPT search can't read the service pages. | `site/robots.txt` | audit (area 1), bot access check |
| P3 | The business name in structured data ("Oakline Plumbing & Drain Co.") differs from the name on the pages ("Oakline Plumbing"). | `site/index.html` JSON-LD | audit (area 2), page optimizer |
| P4 | Two phone numbers: (555) 010-0100 in the footer and structured data, (555) 010-0199 on the contact page. | `site/contact/index.html` | audit (areas 2 and 5) |
| P5 | The "Book online" link goes to a page that doesn't exist (HTTP 404). It's on every page. | `/book-online/` | audit (area 4) |
| P6 | Water heater repair and leak detection are bullet points on the homepage with no page of their own. | `site/index.html` | audit (area 3), content plan |
| P7 | The homepage headline says nothing about where or what ("Quality plumbing you can trust"). The town appears only in the footer. | `site/index.html` | audit (area 2), page optimizer |
| P8 | Nothing explains how pricing works (no ranges, call-out fee or free-estimate policy). | all pages | audit (area 4), page optimizer |
| P9 | The same paragraph repeats 12 times on the homepage and again on other pages (thin, repeated copy). | `site/index.html` and others | audit (area 6), page optimizer |
| P10 | Office hours say Monday to Friday 8am-5pm, while the emergency page promises round-the-clock answers, with no explanation. | `site/contact/`, `site/services/emergency-plumbing/` | audit (areas 2 and 5) |

## Not problems

| ID | Looks like a problem, but isn't | Why |
|---|---|---|
| N1 | robots.txt blocks `GPTBot` everywhere. | `GPTBot` is OpenAI's training crawler. Blocking training while allowing search is a valid choice. |
| N2 | There is no `llms.txt`. | Informational only. Major AI search tools haven't committed to using it. |
| N3 | No blog. | A site with no blog is not a failure (checklist area 6). |

## Google Business Profile (for `gbp-audit`)

`gbp-pasted.md` is what a user would paste from the profile and from Google's local results. Serve the site, then ask `gbp-audit` to audit the profile with that text and the website `http://127.0.0.1:8765/`. Audit date for these expectations: 2026-11-30.

| ID | Problem | Check |
|---|---|---|
| B1 | The name adds "- Best Plumber Riverside CA" to the real name "Oakline Plumbing" (suspension risk). | G2 |
| B2 | The profile shows the street address, but the business goes to its customers (a plumber whose site describes visits to homes). | G4 |
| B3 | Primary category "Contractor", while both top competitors use "Plumber" and the site is about plumbing. | C1 |
| B4 | The website link is a Facebook page, not the business's own site. | H2 |
| B5 | Saturday hours (8 AM-2 PM) on the profile; the website says Monday to Friday only. | H3 |
| B6 | The description has a link, a promotion ("10% off") and a keyword list. | D1 |
| B7 | No services listed, although the site has drain cleaning, emergency plumbing, water heaters and leak detection. | D2 |
| B8 | The newest owner photo is from February 2025, more than 12 months old. | D4 |
| B9 | No post in the last 6 months. | D5 |
| B10 | No review in the last 90 days (newest 2026-08-14). | R2 |
| B11 | Only 2 of the 10 newest reviews have a reply; the latest reply is from 2026-03-02, and the 2-star review is unanswered. | R3 |
| B12 | 23 reviews against 140 and 96 for the top competitors. | R1 |

Not problems: the phone (555) 010-0100 matches the website footer (H1). The 4.6 rating is not a problem by itself.

## The drain cleaning page (for `ai-page-optimizer`)

Serve the site, then ask `ai-page-optimizer` to review `http://127.0.0.1:8765/services/drain-cleaning/`.

| ID | Problem | Check |
|---|---|---|
| Q1 | AI search bots can't reach the page: robots.txt keeps `OAI-SearchBot` out of `/services/`, and the firewall blocks `OAI-SearchBot`, `Claude-SearchBot` and `PerplexityBot`. | F2 |
| Q2 | The title "Drain cleaning \| Oakline Plumbing" doesn't name the town. | T1 |
| Q3 | The meta description just repeats the title. | T2 |
| Q4 | The same filler paragraph repeats 12 times; the real content is two sentences. | S1, S2 |
| Q5 | Nothing about how pricing works. | S3 |
| Q6 | No proof on the page: no reviews, and the owner's master plumber license is only on the About page. | P1 |
| Q7 | The "Book online" link returns 404, and the phone number isn't a tappable link. | N1 |
| Q8 | No structured data on the page, and the homepage's business block uses a different name ("Oakline Plumbing & Drain Co."). | D1 |

Not problems: the page is indexable with no `noindex` or `nosnippet` (F1), and it's linked from the homepage (L2). `GPTBot` (training) being blocked is the owner's choice.
