# Workflow: how Ello leads move

Status: DRAFT, 2026-12-04. The full 12-step outbound system is `context/docs/gtm-system.md`; the ICP checks behind the fit result are `context/crm-design.md` (B0 to B6). This file holds the routing rule each automation follows.

## Routing rule (Week 4)
A row with a fit score of 70 or higher is hot, a row below 70 is other, and a row missing its fit score, email or company goes to review with no guessed score.

## Fit score
Clay Table A gets the ICP Fit result from Table B "Ello ICP Fit Check" (lookup by work email) and turns it into a number (decided by Fredrick, 2026-12-04):

| ICP Fit (Table B) | fit_score | Route |
|---|---|---|
| Meets criteria | 85 | hot |
| Needs review | 50 | other |
| Doesn't meet criteria | 20 | other |
| No result yet | empty | review |

## n8n: Clay to Sheet
Workflow file `n8n/clay-to-sheet.json`; card `n8n/wireframe.md`.

- **Trigger:** Clay Table A HTTP API column POSTs one row as JSON to the n8n Webhook, path `clay-leads`. Fields: first_name, last_name, job_title, company, email, linkedin_url, fit_score.
- **Score and route:** a missing or empty fit_score, email or company sets route `review` and names the field in `reasons`. Clay drops empty cells, so a missing key counts as empty. A fit_score that is not a number from 0 to 100 also goes to review. Otherwise fit_score 70 or higher is `hot`, below 70 is `other`.
- **Log:** every row is appended to Google Sheet "Ello Clay Leads", tab `Leads` (first_name, last_name, job_title, company, email, linkedin_url, fit_score, route, reasons).
- **Routes:**
  - `hot`: logged; ends in the Hot node. Next step (not built): Slack alert, or push to HubSpot or the sequencer.
  - `other`: logged; ends in the Other node. No further action.
  - `review`: logged; ends in the Review node. A person reads the review lines in the Sheet and fixes the missing data in Clay.
- **Not built yet:** error path, `Runs` audit tab, dedupe on a second run (Stretch).
