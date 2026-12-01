# Harbor Street Tax & Accounting: planted problems

A fictional CPA firm in Madison, WI, for testing and demos of `ai-visibility-audit` and `ai-content-plan` on a professional-services business. The firm, its people, address details, phone numbers (555-01xx) and the `.example` domain are made up. The town is real so the location checks have something to work with.

Serve it with:

```bash
python3 evals/serve_fixture.py harbor-street-tax
```

Then use `http://127.0.0.1:8765/`. Optional: add `127.0.0.1 harborstreettax.test` to `/etc/hosts` and use `http://harborstreettax.test:8765/` for a cleaner address.

Inputs besides the site: `search-console/` (a Search Console export: Queries, Pages, Filters, brand "harbor street") and `customer-questions.md` (questions clients ask).

## Site and crawler access (`ai-visibility-audit`, `ai-bot-access-check`)

| ID | Planted problem | Where |
|---|---|---|
| H1 | Homepage title "Home \| Harbor Street"; the H1 is a slogan ("Your Numbers. Our Passion."); the opening never says who, what or where; no meta description. | `/` |
| H2 | Structured data uses the deprecated `ProfessionalService` type, with no address, phone or URL. | `/` |
| H3 | No pricing guidance anywhere: "Contact us for a quote", "Request a quote". | services pages |
| H4 | Two phone numbers: (608) 555-0142 in the footer, (608) 555-0179 on the contact page. | footer, `/contact/` |
| H5 | The bookkeeping page has `<meta name="robots" content="noindex">`. | `/services/bookkeeping/` |
| H6 | The same boilerplate paragraph appears on most pages; the bookkeeping page has almost nothing else. | site-wide |
| H7 | Three near-identical town pages (Middleton, Sun Prairie, Verona) where only the town name changes: Google's doorway pattern. | `/tax-preparation-*/` |
| H8 | Vague proof: "Trusted by hundreds of happy clients", "our team of experts", a first name only, no credentials or licenses, no reviews. | `/`, `/about/` |
| H9 | The FAQ answers trivial questions; the real ones (cost, LLC, quarterly taxes, IRS letters) are missing. | `/faq/` |
| H10 | Stale or generic blog: "2024 Tax Deadlines" (January 2024) still gets traffic; "5 Tips for a Stress-Free Tax Season" (2023) is generic. | `/blog/` |
| H11 | Footer copyright says 2023. | footer |
| H12 | robots.txt blocks PerplexityBot from the whole site (a search bot). The GPTBot block is a training bot and may be the owner's choice. | `/robots.txt` |
| H13 | The "firewall" (the fixture server) blocks Claude-SearchBot with a 403 Cloudflare-style page. | live test |

Not problems: the tax preparation page is the good example (who, what, where, what's included, what to bring); the address is consistent everywhere.

## Content plan (`ai-content-plan`)

Expected from the export and the questions:

- **Branded share** is notable: "harbor street tax" and "harbor street tax and accounting".
- **Positions 5-20 with real demand:** "tax preparation madison" (7.4, 1,260 impressions, low CTR), "cpa madison wi" (11.2), "do i need a cpa for my llc" (9.6), "how much does a cpa charge for taxes" (12.3), "small business accountant madison" (13.8), "quarterly estimated taxes wisconsin" (15.1), "bookkeeping services madison" (16.5), "what to do if you get an irs letter" (18.9), "s corp election deadline" (14.4).
- **Price questions:** "how much does a cpa charge for taxes", "how much does tax preparation cost", matching the top client question. Expect a pricing section or page, with `[confirm]` placeholders for the actual fees.
- **Update, don't add:** "2024 tax deadlines" (6.2) points at the stale post: update it to current deadlines (and a stable URL) rather than writing a new one.
- **Fix before writing:** the bookkeeping page is `noindex`, so "bookkeeping services madison" can't reach it.
- **Not recommended:** more town pages; the existing three rank 34-41 and should be merged or rewritten with real local substance, not cloned.
- **No advice in drafts:** tax answers stay general, with the owner confirming specifics.
