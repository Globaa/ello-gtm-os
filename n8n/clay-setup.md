# Clay setup: Table A to n8n (Week 4)

Table: `nigerian-sb-leaders-enriched` (Table A). Three new columns, in this order. Auto-run OFF on all three until the tests pass. No URLs in this file: paste them in Clay only.

## 1. ICP Fit (lookup, free)
Add column > Lookup single row in other table.
- Table to search: "Ello ICP Fit Check" (Table B).
- Target column: `Email`. Row value: `/Work email`.
- Return the `ICP Fit` field. Name the column `ICP Fit`.

Table B can hold more than one row per email (re-runs). The lookup returns one of them. Check the value on the rows you send.

## 2. fit_score (formula, free)
```
{{ICP Fit}} === "Meets criteria" ? 85 : {{ICP Fit}} === "Needs review" ? 50 : {{ICP Fit}} === "Doesn't meet criteria" ? 20 : ""
```
(Insert `{{ICP Fit}}` with `/`, pointing at the ICP Fit value from column 1. The apostrophe in Doesn't is the plain keyboard `'`.)

## 3. Send to n8n (HTTP API)
- Method: POST. Endpoint: the n8n Test URL first, the Production URL later.
- Headers: `Content-Type` = `application/json`.
- Body (insert each value with `/`; text in quotes, fit_score without):
```
{
  "first_name": "/First name",
  "last_name": "/Last name",
  "job_title": "/Title",
  "company": "/Current company",
  "email": "/Work email",
  "linkedin_url": "/<person LinkedIn URL column>",
  "fit_score": /fit_score
}
```
- Query parameters and Response values to return: empty.
- Run condition: `{{Send to HubSpot?}} === true` (the 69 rows that went through Table B).
  Not "fit_score is not empty": the 2 rows with no ICP result must reach n8n so they land in review.
- If a row with an empty fit_score makes the body invalid JSON (`"fit_score": ,`), wrap it in quotes, `"fit_score": "/fit_score"`: the workflow reads "85" as 85 and an empty "" as missing.

## Test order
1. n8n: open the Webhook node, click Listen for test event. Clay: run column 3 on ONE row. Check the n8n Executions tab.
2. Activate the workflow in n8n, swap the Endpoint to the Production URL, run 5 rows, check the Sheet.
3. Then run the rest of the 69.
