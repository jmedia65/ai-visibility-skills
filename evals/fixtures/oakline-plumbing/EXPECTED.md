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
