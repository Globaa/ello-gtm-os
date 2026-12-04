# Architecture: how the Ello GTM tools connect

Status: Week 4 connection LIVE, 2026-12-04. Detail on the Clay and HubSpot loop: `context/crm-design.md` "As built". Rules and results: `workflow.md`. No credentials, sheet IDs or webhook URLs here: they live in `.env` and in each tool.

## Week 4: Clay, then n8n, then the Sheet
```
Clay Table A (nigerian-sb-leaders-enriched)
   │  HTTP API column: POST one row as JSON
   │  first_name, last_name, job_title, company, email, linkedin_url, fit_score
   ▼
n8n "Ello: Clay to Sheet" (Active)
   Webhook "clay-leads" ─► Score and route ─► Log to Leads tab ─► Route ─► Hot / Other / Review
   ▼
Google Sheet "Ello Clay Leads", tab Leads (one line per row, with route and reasons)
```

## All connections
```
Clay Table A ──create company + contact──► HubSpot                     (Week 3)
HubSpot Workflow 1 ──webhook: record ID + email──► Clay Table B        (Week 3)
Clay Table B ──icp_fit, icp_reason──► HubSpot                          (Week 3)
Clay Table B ──ICP Fit, lookup by email──► Clay Table A (fit_score)    (Week 4)
Clay Table A ──HTTP API POST, one row──► n8n Webhook "clay-leads"      (Week 4)
n8n "Ello: Clay to Sheet" ──append row + route──► Google Sheet "Ello Clay Leads", tab Leads  (Week 4)
```

## Systems
| System | Role | Where its setup lives |
|---|---|---|
| Clay Table A `nigerian-sb-leaders-enriched` (`t_0tph2n9rQy6QeygTg3r`) | People source; holds fit_score and the HTTP API column to n8n | `output/hubspot/table-a-columns.md`, `workflow.md` |
| Clay Table B "Ello ICP Fit Check" (`t_0tphbkycgojjRSGn7W4`) | ICP checks B0 to B6; writes ICP Fit | `output/hubspot/table-b-columns.md` |
| HubSpot (portal 149830040) | CRM of record: contacts, lifecycle, deals | `context/crm-design.md` |
| n8n (Cloud) | Receives Clay rows, scores and routes them, logs to the Sheet | `n8n/` (CLAUDE.md, wireframe.md, clay-to-sheet.json) |
| Google Sheets "Ello Clay Leads" | Log of every routed row (hot, other, review) | `n8n/wireframe.md` |
| Claude Code + n8n-mcp + n8n Skills | Writes and validates the n8n JSON | `.mcp.json`, `.claude/skills/n8n-*`, `n8n/CLAUDE.md` |

## Test URL vs Production URL
The n8n Test URL (`/webhook-test/`) takes one call per "Listen for test event" click. The Production URL (`/webhook/`) works only while the workflow is Active. Clay uses the Test URL for the one-row test, then the Production URL.
