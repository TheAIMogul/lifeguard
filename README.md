# Lifeguard

**Lifeguard watches the people a nonprofit runs on, and tells staff who's slipping away while there's still time to call.**

One project, two apps. Built for the Give Miami Day Community Hackathon (The Miami Foundation).

<p align="center"><a href="https://hackathon.micahberkley.com"><img src="docs/buttons/ai-hero.png" alt="Lifeguard. Every patron. Every donor. See it live at hackathon.micahberkley.com" width="100%"></a></p>

<p align="center">
  <a href="https://attendclear.com"><img src="docs/buttons/ai-attendclear.png" alt="Open AttendClear" width="49%"></a>
  <a href="https://tidewatch.micahberkley.com"><img src="docs/buttons/ai-tidewatch.png" alt="Open Tidewatch" width="49%"></a>
</p>
<p align="center">
  <a href="https://github.com/TheAIMogul/chiggitycheck"><img src="docs/buttons/code-chiggitycheck.png" alt="View AttendClear code" height="44"></a>
  &nbsp;
  <a href="https://github.com/TheAIMogul/tidewatch"><img src="docs/buttons/code-tidewatch.png" alt="View Tidewatch code" height="44"></a>
</p>

## The problem

A kid misses three sessions in a row and nobody calls home, because the paper sign-in sheets weren't typed in yet. A donor who gave every December skips a year and nobody notices, because they're in the database three times under three spellings. Small Miami nonprofits lose people this way every week. Not because they don't care. Because the data is on paper and spread across five spreadsheets.

## AttendClear (patrons)

**Snap the sign-in sheet. Everything else is done.**

- **Snap:** one phone photo of the paper sheet. Vision AI reads every handwritten name and check mark.
- **Match:** "Dariel Rmz", "D. Ramirez" and "Dariel Ramírez" become one kid, and the spelling is learned for good.
- **Call:** two misses in a row puts the family on today's call list, with the message already written in Spanish, Haitian Creole or English.
- **Prove:** the funder's quarterly report is always ready, and every number opens the exact sheet photo it came from.

## Tidewatch (donors)

**One record per donor. A call before the money stops.**

- Drop in every list: Give Miami Day exports, event tickets, gala auctions, paper checks.
- Duplicates are found and shown side by side. A person approves every merge. Nothing is ever deleted.
- Donors whose expected gift is late are ranked by dollars at risk.
- Each one gets a note drafted only from their real giving history, fact-checked by AI before staff see it.

Sample import: 293 rows → 148 real people, 11 donors slipping, $7,080 at risk, in about 20 seconds. All sample data is fictional.

## How it works

Both apps run end to end on Cloudflare (Workers, D1, R2, Workflows, Workers AI). Every judgment call goes through the OpenAI Decisions API, which returns a probability instead of a guess:

- Is this handwritten name the same kid? Are these two records the same donor?
- Is this mark on the sheet a check?
- How likely is this donor to lapse? How urgently should this family be called?
- Does this drafted note claim anything that isn't in the record?

The probability is shown in the UI, so staff can see why the AI decided what it did, and a person approves anything that matters. Messages are drafted by gpt-5.5 from facts only.

Each app's README has the full architecture, setup and deploy steps.

## Built in one afternoon

Started at 1:00 PM. AttendClear (built as ChiggityCheck), Tidewatch and a third app, [Gather](https://church.micahberkley.com) (live Spanish ↔ English captions for churches), were built at the same time and all live by 4:33 PM.

Built by [Micah Berkley](https://micahberkley.com).
