# What broke, and the fix (full list)

The case study page shows the six that taught the most. This is the full list, as of 5 Dec 2026. Sources: `work-log/2026-W49.md`, `context/crm-test-log.md`, `workflow.md`.

| # | Bug | Symptom | Fix |
|---|---|---|---|
| 1 | Enriched all 250 leaders before the free checks | Paid for person and work email data on all 250 before any ICP check ran; 67 of the 69 checked then failed | Next run: domain and segment checks before people enrichment |
| 2 | HubSpot webhook body | Sent the word "Email", not the address: the test lead stopped at "no company domain" | Picked the Email property as a token, deleted the bad row, enrolled again |
| 3 | Company lookup missed subdomains | Re-running a Table A row created 2 duplicate companies | Turned on Include subdomains, archived the duplicates, re-tested: 0 new records |
| 4 | Deal name token | Deal named "Company:  · Ello Starter" | Used the associated company's name token on all 3 branches; renamed the deal |
| 5 | n8n Sheets node | Imported as Document > Create instead of Append row | Set resource to Sheet in the workflow JSON |
| 6 | Parallel n8n runs | 3 runs succeeded but only 1 row reached the Sheet (another builder in the cohort hit the same bug) | Turned on Use Append |
| 7 | Blank body field in Clay | Clay sends nothing when an input is blank, so the no-result lead never reached review | Open: return "missing" from fit_score; n8n treats "missing" as missing (5 Dec) |
| 8 | Re-enrolment switched on for one re-run | All 69 contacts re-enrolled at once and re-ran their paid checks | Switched off again; new test contacts for re-tests |
| 9 | Segment AI not stable | The same business came back retail 4 times and "other" once | Segment override column; open |
| 10 | CAC Claygent | Returned "unclear" on 2 of 2 runs | Manual CAC override column; decision open |
| 11 | Lookup picked an old test row | One lead was hot in the Sheet but empty in HubSpot | Wrote its Table B result to HubSpot on 5 Dec |
| 12 | Rows lost between Clay and the Sheet | 68 sent with HTTP 200, 64 real rows in the Sheet | Open: check n8n executions, add a rate limit |
| 13 | Needs review routed to other | fit_score 50 fell below the 70 line into "other", against the never-guess rule; no real row had 50 | 5 Dec: 40 to 69 now routes to review (`n8n/clay-to-sheet.json`) |
