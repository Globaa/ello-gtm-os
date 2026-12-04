# Clay setup: Table A to n8n (Week 4)

Status: BUILT, 2026-12-04 (as Fredrick built it in Clay). Table: `nigerian-sb-leaders-enriched` (Table A). Four new columns, in this order. Auto-run OFF on all of them until the tests pass. No URLs in this file: paste them in Clay only.

## 1. ICP Fit lookup (free)
Add column > Lookup single row in other table.
- Table to search: "Ello ICP Fit Check" (Table B).
- Target column: `Email`. Filter operator: **Equals**. Row value: `/Work email`.

Table B can hold more than one row per email (re-runs). The lookup returns one of them. Check the value on the rows you send.

## 2. ICP Fit Value (formula, free)
Its own column holding only the `ICP Fit` field from the lookup result (insert it with `/` from column 1). The fit_score formula reads this column, not the lookup object.

## 3. fit_score (formula, free)
```
{{ICP Fit Value}} === "Meets criteria" ? 85 : {{ICP Fit Value}} === "Needs review" ? 50 : {{ICP Fit Value}} === "Doesn't meet criteria" ? 20 : " "
```
(The apostrophe in Doesn't is the plain keyboard `'`.)

No ICP result returns `" "` (one space), not `""`. Clay does not send the request at all when a body input is blank, so an empty fit_score would keep the row out of n8n. The workflow trims the space, reads the value as missing and routes the row to review ("Missing: fit_score").

## 4. Send to n8n (HTTP API)
- Method: POST. Endpoint: the n8n Test URL first, the Production URL later.
- Headers: `Content-Type` = `application/json`.
- Body (insert each value with `/`; every value in quotes, fit_score too):
```
{
  "first_name": "/First name",
  "last_name": "/Last name",
  "job_title": "/Title",
  "company": "/Current company",
  "email": "/Work email",
  "linkedin_url": "/<person LinkedIn URL column>",
  "fit_score": "/fit_score"
}
```
- Query parameters and Response values to return: empty.
- Run condition: `{{Send to HubSpot?}} === true` (the 69 rows that went through Table B).
  Not "fit_score is not empty": the 2 rows with no ICP result must reach n8n so they land in review.
- Keep the quotes around fit_score. Without them, the 2 rows with a blank fit_score send `"fit_score": ,`, which is not valid JSON: Clay shows an error on those rows and the review route gets no real rows. This differs from the build brief (fit_score without quotes) on purpose: the workflow reads "85" as the number 85 and a blank or a single space as missing, so the row goes to review.

## Test order
1. n8n: open the Webhook node, click Listen for test event. Clay: run column 4 on ONE row. Check the n8n Executions tab.
2. Activate the workflow in n8n, swap the Endpoint to the Production URL, run 5 rows, check the Sheet.
3. Then run the rest of the 69.
