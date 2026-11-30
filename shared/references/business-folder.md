# The business folder

Every skill in this pack keeps its work in **one folder per business**, inside the folder the user is working in. Agencies and freelancers often audit many businesses from the same place, so a folder per business keeps each one's facts and history together.

```
<working folder>/
  oakline-plumbing/
    profile.md
    runs/
      2026-12-02-ai-visibility-audit/
        AI-VISIBILITY-AUDIT-oaklineplumbing.example-2026-12-02.md
        site.json
        access.json
      2026-12-09-gbp-audit/
        ...
```

## Find or create the folder

1. If the working folder itself has a `profile.md`, it is the business folder.
2. Otherwise look one level down for `*/profile.md`. Pick the one whose **Website** matches the site the user named. If several could match, or none does but there is more than one business folder, ask which business this is.
3. If there is no match, create a new folder named after the business in lowercase words joined by hyphens (`oakline-plumbing`). Until the name is confirmed, use the domain (`oaklineplumbing-example`) and rename the folder once it is.

Never write a business's files into another business's folder.

## profile.md

The profile holds facts the user confirmed, so the next skill doesn't ask again. Read it **first**, before asking the user anything.

- **Use it:** treat confirmed lines as answers. Show the key ones back in one line ("Using your saved profile: Oakline Plumbing, Riverside, drain cleaning, water heaters, emergency call-outs. Anything changed?") instead of asking again.
- **Ask only for gaps:** ask for what the skill needs and the profile doesn't have.
- **Write it back:** after the user answers, create or update `profile.md` with what they confirmed, and set **Last updated**. Keep lines the user didn't change. If a new answer contradicts a saved line, ask which is right before overwriting.
- **Guesses stay marked:** anything not confirmed by the user ends with `(guess)`. Never present a guess as a fact.
- **Never store** passwords, API keys, access tokens or payment details, even if the user pastes them.

Template:

```markdown
# Business profile: [Business name]

Last updated: [YYYY-MM-DD]

## Basics
- Business name (as customers search it):
- Website:
- Type of business:
- Main town / service area:
- Address (if customers visit):
- Phone:

## Main services
- 

## Google Business Profile
- Link:

## Competitors
- 

## Audience
- Who they serve:

## Brand voice
- A few words, or the path to a voice file:

## AI crawler preferences
- AI training bots (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended): allow / block
- AI search and user-triggered bots: allow / block
- Site runs behind (Cloudflare, another CDN or firewall, host):

## Connected data
- Search Console:
- GA4:
- SEO data tool:

## Notes
- 
```

## runs/

Each run of a skill gets its own folder: `runs/<YYYY-MM-DD>-<skill-name>/`. Save the report and any data files (script JSON output) there. If the same skill runs twice on one day, add `-2`, `-3`.

- Later skills may reuse earlier data (for example the site scan) if it is recent. Say which file and date you used, and re-run the scan if it is older than about 30 days or the user says the site changed.
- To compare with an earlier run, look for the latest earlier folder of the same skill.

## Privacy

Business folders can hold client details. They live on the user's computer only. If the working folder is a git repository, remind the user once not to commit client folders to a public repository.
