# What Google says about pages, AI features and structured data

Checked against Google's own documentation on **2026-11-30**. If this date is more than about six months old, re-check the linked pages before relying on a rule. Never state a Google rule that isn't on this page or on a Google page you just read.

## Generative AI features (AI Overviews, AI Mode)

Sources: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide and https://developers.google.com/search/docs/appearance/ai-features

- **It's still SEO.** Google says its generative AI features "are rooted in our core Search ranking", and that optimizing for them "is optimizing for the search experience, and thus still SEO".
- **No special writing, files or markup.** Google: "You don't need to write in a specific way just for generative AI search." There's no requirement to break content into small chunks, and "There's no ideal page length". No AI text files, `llms.txt`, Markdown versions or special schema are needed; Google Search ignores them.
- **Non-commodity content wins.** Google recommends "non-commodity content that's helpful, reliable, and people-first", and describes commodity content as "often based on common knowledge". For a local business, the non-commodity part is what only it knows: its process, its area, its prices or how pricing works, its people, its real jobs and customers' real questions.
- **Clear structure and media.** Google recommends "headings that provide a clear structure to navigate content" and supporting text with "high-quality, relevant images and videos".
- **Technical eligibility.** A page must be "indexed and eligible to be shown in Google Search with a snippet". `noindex`, `nosnippet`, `data-nosnippet` and `max-snippet` limit or remove a page from these features. Content must be crawlable, and important content should be available in text.
- **Business details.** Google says Business Profiles "can help your products and services to be visible in both AI responses and other Google Search results".
- **Measuring.** Google points site owners to the generative AI performance report in Search Console, and warns: "Be wary of third-party tools that promise ranking success".
- **Spam.** Generating many pages mainly to manipulate rankings, including with AI tools, is "scaled content abuse" under Google's spam policies (https://developers.google.com/search/docs/essentials/spam-policies). Never suggest mass-producing pages.

## Helpful, people-first content

Source: https://developers.google.com/search/docs/fundamentals/creating-helpful-content

Google's self-assessment questions, the ones this skill uses:

- Does the content provide original information, or is it "mainly summarizing what others have to say without adding much value"?
- Is it written or reviewed by someone "who demonstrably knows the topic well"? Is it clear who is behind it?
- Is it "primarily made to attract visits from search engines"? That's a warning sign.
- Never invent authors, credentials or experience: Google treats fabricated creator profiles as deception.

## Titles and meta descriptions

Sources: https://developers.google.com/search/docs/appearance/title-link and https://developers.google.com/search/docs/appearance/snippet

- Every page needs a `<title>`. Make it "descriptive and concise". Don't repeat the same words; keyword stuffing doesn't help. Brand it concisely, with the site name at the start or end after a separator. Avoid the same boilerplate title on many pages.
- Meta descriptions should "accurately describe the specific page". Identical or similar descriptions across a site aren't helpful. There's no length limit, but Google truncates long ones. Google sometimes uses its own snippet instead.

## Headings, links and images

Sources: https://developers.google.com/search/docs/fundamentals/seo-starter-guide and https://developers.google.com/search/docs/crawling-indexing/links-crawlable

- Use headings to help people navigate. There's no ideal number of headings.
- Anchor text should be "descriptive, reasonably concise, and relevant". Avoid "Click here" and "Read more". Every important page should be linked from at least one other page on the site.
- Image alt text is a short, descriptive explanation of how the image relates to the content.
- Don't let ads or pop-ups get in the way of reading.

## Structured data

Sources: https://developers.google.com/search/docs/appearance/structured-data/sd-policies, https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data, https://developers.google.com/search/docs/appearance/structured-data/local-business, https://developers.google.com/search/docs/appearance/structured-data/organization and https://developers.google.com/search/docs/appearance/structured-data/review-snippet

- **Structured data** is hidden code that describes the page and the business to machines. Google recommends the JSON-LD format, and doesn't guarantee it will show anything special in results. It isn't required for AI features, but Google recommends keeping it as part of SEO.
- **Mark up only what's visible.** "Don't mark up content that is not visible to readers of the page." Nothing misleading or unrelated to the page.
- **Put it on the page it describes.** Use the most specific schema.org type available.
- **LocalBusiness:** `name` and `address` are required. Recommended: `telephone` (with country and area code), `url`, `openingHoursSpecification`, `geo` (at least 5 decimal places), `priceRange` (under 100 characters). Use the most specific subtype; several types go in an array, e.g. `["Plumber", "Electrician"]`. It can go on any page, but fits best on a page about the business.
- **Organization:** best on the home page or the about page. No required properties. Recommended: `name`, `url`, `logo` (at least 112x112 px), `address`, `telephone`, `sameAs`, `description`.
- **No self-rated stars.** If a business controls the reviews about itself (including a reviews widget on its own site), its LocalBusiness or Organization markup isn't eligible for review stars. Don't add `aggregateRating` or `review` to the business's own markup.
- **FAQ rich results are gone.** Google stopped showing them on 2026-05-07 and removed the documentation. Never recommend FAQPage markup to get rich results. Answering real questions visibly on the page is still worth doing for people.

Types and examples: `structured-data.md`.
