# Wireframe card: Ello Clay to Sheet (hot, other, review)

Workflow file: `clay-to-sheet.json`. Rule: `../workflow.md`. Status: DONE, 2026-12-04. Built, Active, tested with 4 test rows and 68 real Clay rows (results and open issues in `../workflow.md`).

| Field | Answer |
|---|---|
| Trigger | A Clay Table A row: its HTTP API column POSTs JSON to the n8n Webhook, path `clay-leads`. |
| Input | `first_name`, `last_name`, `job_title`, `company`, `email`, `linkedin_url`, `fit_score` (number 0 to 100). `fit_score` comes from the Table B ICP Fit result: Meets criteria = 85, Needs review = 50, Doesn't meet criteria = 20, no result = one space (Clay sends no request when a body input is blank). |
| Steps | 1. Webhook receives the row. 2. "Score and route" checks the three required fields, reads fit_score as a number and sets `route` and `reasons`. 3. "Log to Leads tab" appends the row to the Sheet (Use Append on, so parallel runs do not overwrite each other). 4. "Route" splits on `route`. |
| Branches | `review` if fit_score, email or company is missing or empty, or fit_score is not a number from 0 to 100. Otherwise `hot` if fit_score is 70 or higher, `other` if below 70. |
| Output | Every row is one line in Google Sheet "Ello Clay Leads", tab `Leads`, with route and reasons. Each route ends in its own node: Hot, Other, Review. |
| If it fails | Field empty, a single space or missing (Clay drops empty cells): route review, reason names the field, no guessed score. Score sent as text "85": read as 85. Score not a number: review. Sheets down or not authorized: the run fails and shows in the n8n Executions tab; rerun the Clay cell (no error path yet, Stretch). Runs twice: a second identical line is appended (no dedupe in the core build). |
| Done means | 1. fit_score 85, all fields: route hot. 2. fit_score 40: route other. 3. Empty email: route review, "Missing: email". 4. Missing fit_score key: route review. 5. Five real Table A rows reach the Sheet through the Production URL with the workflow Active. |
