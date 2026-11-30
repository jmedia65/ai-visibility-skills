# Structured data: types and a starting block

Types checked on schema.org on **2026-11-30** (version 30.1). Rules for using them: `page-rules.md`.

## Pick the most specific current type

| Business | Type | Notes |
|---|---|---|
| Plumber | `Plumber` | under HomeAndConstructionBusiness |
| Electrician | `Electrician` | |
| Heating and air conditioning | `HVACBusiness` | |
| Roofer | `RoofingContractor` | |
| Other trades and construction | `HomeAndConstructionBusiness`, or `GeneralContractor`, `HousePainter`, `Locksmith`, `MovingCompany` | |
| Law firm | `LegalService` | **`Attorney` is deprecated:** schema.org says LegalService is "more inclusive and less ambiguous". |
| Accountant | `AccountingService` | under FinancialService |
| Financial planning, advisory, insurance | `FinancialService`, `InsuranceAgency` | |
| Dentist | `Dentist` | |
| Clinic | `MedicalClinic` | |
| Doctor's office | `Physician` | |
| Anything else | the closest `LocalBusiness` subtype, or `LocalBusiness` itself | **`ProfessionalService` is deprecated.** Don't use it. |

Before using a type that isn't in this table, open its schema.org page and check it exists and isn't marked deprecated.

## Which block goes on which page

- **Homepage or about page:** the business block (the type above), with the full name, address, phone, hours and links. One per business location.
- **A service page:** a `Service` block for that service, with `provider` pointing to the business. Don't repeat the full business block on every page.
- **Never:** `aggregateRating` or `review` in the business's own block (not eligible), FAQPage to win rich results (no longer shown), or anything that isn't visible on the page.

## A starting block for a service page

Fill only with facts visible on the page or in `profile.md`. Leave out any property you can't fill truthfully, rather than guessing.

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "Drain cleaning",
  "serviceType": "Drain cleaning",
  "description": "[one or two sentences that match the page]",
  "areaServed": [
    { "@type": "City", "name": "Riverside" }
  ],
  "provider": {
    "@type": "Plumber",
    "name": "Oakline Plumbing",
    "url": "https://oaklineplumbing.example/",
    "telephone": "+1-555-010-0100",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "12 Mill Street",
      "addressLocality": "Riverside",
      "addressRegion": "CA",
      "postalCode": "90000",
      "addressCountry": "US"
    }
  },
  "url": "https://oaklineplumbing.example/services/drain-cleaning/"
}
```

## Where it usually goes

Tell the owner to send the block to whoever edits the site, or to paste it where their platform allows custom code in the page's head, or into their SEO plugin's structured data setting. Menu names differ by platform and change often, so don't name specific menus unless you've checked that platform's current help page. After publishing, it can be checked with Google's Rich Results Test or the Schema Markup Validator.
