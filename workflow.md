# Workflow: how Ello leads move

Status: Week 4 n8n flow LIVE, 2026-12-04 (Active, real Clay rows run). The full 12-step outbound system is `context/docs/gtm-system.md`; the ICP checks behind the fit result are `context/crm-design.md` (B0 to B6). This file holds the routing rule each automation follows.

## Routing rule (Week 4)
A row with a fit score of 70 or higher is hot, 40 to 69 goes to review, below 40 is other, and a row missing its fit score, email or company goes to review with no guessed score. (Changed 2026-12-05: before, below 70 was other, so a Needs review row (50) would have landed in other. No real row had 50.)

## Fit score
Clay Table A gets the ICP Fit result from Table B "Ello ICP Fit Check" (lookup, work email Equals Table B Email; the value sits in its own `ICP Fit Value` column) and turns it into a number (decided by Fredrick, 2026-12-04):

| ICP Fit (Table B) | fit_score | Route |
|---|---|---|
| Meets criteria | 85 | hot |
| Needs review | 50 | review (other before 2026-12-05) |
| Doesn't meet criteria | 20 | other |
| No result yet | `"missing"` (planned; today `" "`, which Clay treats as blank, so the row is not sent) | review |

## n8n: Clay to Sheet
Workflow file `n8n/clay-to-sheet.json`; card `n8n/wireframe.md`.

- **Trigger:** Clay Table A HTTP API column POSTs one row as JSON to the n8n Webhook, path `clay-leads`. Fields: first_name, last_name, job_title, company, email, linkedin_url, fit_score.
- **Score and route:** a missing, empty, space-only or `missing` fit_score, email or company sets route `review` and names the field in `reasons`. Clay drops empty cells, so a missing key counts as empty. A fit_score that is not a number from 0 to 100 also goes to review. Otherwise fit_score 70 or higher is `hot`, 40 to 69 is `review`, below 40 is `other`. Live in n8n only once the updated code is pasted into the Score and route node.
- **Log:** every row is appended to Google Sheet "Ello Clay Leads", tab `Leads` (first_name, last_name, job_title, company, email, linkedin_url, fit_score, route, reasons). Use Append is on: Clay sends rows in parallel, and without it parallel runs overwrote each other's row.
- **Routes:**
  - `hot`: logged; ends in the Hot node. Next step (not built): Slack alert, or push to HubSpot or the sequencer.
  - `other`: logged; ends in the Other node. No further action.
  - `review`: logged; ends in the Review node. A person reads the review lines in the Sheet and fixes the missing data in Clay.

### Results (2026-12-04, counted by Fredrick in the Sheet)
| Rows | other | hot | review | Total |
|---|---|---|---|---|
| Real Clay Table A rows | 62 | 1 | 1 | 64 |
| Test rows (made-up, example.com) | 2 | 1 | 1 | 4 |

- Hot: Farmstarck, ICP Fit Meets criteria (85). Its Meets result came from a reviewer ticking CAC Override in Table B, because the CAC Claygent returns unclear (work-log/2026-W49.md, 2026-12-04).
- Review: MDU Capital, no ICP result in Table B, reason "Missing: fit_score".
- Other: every remaining real row is Doesn't meet criteria (20). The leaders list is mostly not S1 to S3 businesses (context/crm-design.md, "Test results").

### Not built yet / open issues
- **Rows lost between Clay and the Sheet (open, not investigated).** Clay shows 68 rows sent with HTTP 200, but only 63 of them were found in the Sheet: 5 rows are unexplained. The route count above adds to 64 real rows, so the gap is 4 or 5 until the Sheet is recounted. A 200 only means n8n received the call (the webhook answers before the workflow runs), so the next check is the n8n Executions tab: failed runs, or runs that appended over another row. Also open: 69 rows have `Send to HubSpot?` = true and 68 were sent.
- Error path and alert when the Sheets append fails (Stretch).
- `Runs` audit tab, one row per run (Stretch).
- Dedupe: a second run of the same row appends a second line.
- Hot route has no follow-up action yet (Slack, HubSpot or sequencer).
