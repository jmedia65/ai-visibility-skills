# GBP audit checklist

Every check, its evidence and how to read it. Google's rules behind each check, with sources: `google-rules.md`.

**Essentials** are marked ★. They count toward "X of Y essentials in place". The others add detail.

**Status for every item:** **OK**, **Fix**, **Needs the owner** (owner-only data you weren't sent), or **Not checked** (with the reason). "Not applicable" is fine when the item doesn't apply (e.g. practitioners for a solo plumber); leave it out of the count.

**Reading screenshots and pasted text.** Copy each field exactly as shown before judging it. If a screenshot is cropped or blurry, report what you can read, mark the item "partly checked" and say what's missing. Never fill a gap from memory or from what's typical.

## 1. Guideline risks

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| G1 ★ | Profile exists and is managed by the business | the link or screenshot A; owner screenshots D or E | If the owner sent Performance (E), the profile is verified (Performance only exists for verified profiles). If the public panel invites the business to claim it, it's unclaimed: **Fix**, high. Otherwise "needs the owner". |
| G2 ★ | **Name is the real-world name** | the profile name vs the website (logo text, page titles, structured data, footer) | Extra words that aren't part of the real name (a service, a town, a tagline, "best") are a **Fix, highest priority**: Google says they can get the profile suspended. Quote both names. A legal suffix (LLC) is fine only if it's on the signage. |
| G3 | One listing per location | screenshot C or your search; a web search for the name and town; the user | Two listings for the same business at one address: **Fix**. The owner can ask Google to merge or remove the duplicate. Report only duplicates you actually saw. |
| G4 ★ | Address shown correctly | the profile address vs the website | If the business goes to its customers (website says "we come to you", no visitor address) and the profile shows a street address: **Fix**, Google says to hide it and set a service area. If customers visit and no address shows: **Fix**. Address must match the website. |
| G5 | Practitioners set up correctly | the user; web search for practitioners' own profiles | Only for firms where professionals (dentists, doctors, lawyers, advisors, agents) work at one location. Each practitioner's own profile should carry only their name, and support staff shouldn't have profiles. Often "needs the owner". |

## 2. Categories

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| C1 ★ | **Primary category is the service that brings the most work** | the profile's primary category; the website's main service; competitors' primary categories from the local results | The most common fix with the biggest effect. If the website is mainly about one service and the category is broader or different (e.g. "Contractor" for a plumber), or every top competitor uses a more specific category: **Fix**. Name the suggested category and its evidence. |
| C2 | Additional categories | screenshot D | Up to 9 extra. Google says to use "the fewest" that describe the core business. Missing extras for other main services: suggest them. Unrelated extras: suggest removing. Without D: "needs the owner". |

## 3. Contact and hours

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| H1 ★ | Phone matches the website | the profile phone vs `site.json` `consistency.phones` | Compare digits only. Different number: **Fix**, unless the owner says it's a tracking number that forwards to the same line (then OK, note it). |
| H2 ★ | Website link opens the business's own site | the profile's website link: status code and final address after loading it once | A broken link, a social media page instead of the website, or another business's page: **Fix**. Tracking codes on the link (`?utm_source=`) are fine. For a multi-location business, the link should go to that location's page. |
| H3 ★ | Hours present and match the website | profile hours vs the website's hours (pages and structured data in `site.json`) | Any day that differs: **Fix**, quote both. No hours at all: **Fix**, unless the business is appointment-only (Google says those shouldn't list hours). If a public holiday is coming up and you can see the profile has no special hours for it, mention it as a quick win. |
| H4 | Booking or appointment link works | the link on the profile, loaded once | Broken or leading to the wrong page: **Fix**. No booking link: fine; mention it only if the website has online booking. |

## 4. Content

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| D1 ★ | Description present and rule-safe | "From the business" text on the profile or in D | Missing: **Fix**. Count the characters (750 max). Links, prices, promotions or a list of keywords: **Fix** (Google's rules). A description that doesn't say what, where and for whom: **Fix**, with a draft. |
| D2 ★ | Services listed | the Services section on the profile, or D | Main services from the website missing: **Fix**, with a draft list. Some categories can't list services; if the screen doesn't offer it, "not applicable". |
| D3 | Attributes | the profile or D | Mention only attributes that matter to customers and that the owner can confirm (e.g. online appointments, wheelchair accessible entrance). Never claim an attribute you can't see. |
| D4 ★ | Photos by the business, recent | the profile's photos | No photos from the business, or the newest you can see is more than about 12 months old: **Fix**. If dates aren't visible, "partly checked". |
| D5 ★ | A post in the last 6 months | "From the owner" or "Updates" on the profile | Google archives posts after 6 months, so no visible post usually means none in 6 months: **Fix**, with post ideas. |
| D6 | Questions answered | the Questions section, if shown | Only in some categories and regions. Unanswered questions: suggest answers using facts from the website. |

## 5. Reviews

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| R1 | Review count and rating vs competitors | the profile and the local results (C) | Show the gap in a table. A business with a fraction of the competitors' reviews is losing on prominence, which Google names as a ranking factor. Don't recommend chasing a rating; recommend asking every customer. |
| R2 ★ | Recent reviews | reviews sorted by Newest (B, or the link) | Count the reviews in the last 90 days and give the newest date. None in 90 days: **Fix**. |
| R3 ★ | Owner replies to reviews | the same list | Of the 10 newest reviews, how many have an owner reply, and the date of the latest reply. Fewer than half answered, or negative reviews unanswered: **Fix**, with reply templates. Google tells owners to respond to reviews. |
| R4 | What reviews talk about | the newest reviews' text; topics shown on the profile | Note the services and qualities customers mention. If the main services never come up, say so: Google uses review content for the topics and snippets it highlights on Maps. Never suggest telling customers what to write. |
| R5 | A review request is in use | the website (`site.json` links); the user | No review link anywhere: suggest the review request message and where to get the link. |

## 6. Search terms (owner only)

| ID | Check | Evidence | How to read it |
|---|---|---|---|
| S1 | How people find the profile | screenshot E: the search terms | Estimate the share of searches that contain the business's own name. Mostly name searches means the profile is found by people who already know the business. Discovery (a service plus a town) depends on categories, services and reviews, so it raises the priority of C1, D2 and R1-R3. Without E: "needs the owner". |

## 7. Other map listings

Suggest, in one line, that the owner checks their Apple Maps and Bing listings match the Google profile. This audit doesn't check them.

## Owner-only facts

Needed for the full picture, and only visible to the owner: additional categories (C2), Performance (S1), verification, services in the editor (D2), attributes in the editor (D3). If the user can't provide them, list them in the report's "What this audit can't see" with the exact screens to check.
