# n8n workflow builder: Ello GTM OS

## What this folder is for
Build, test and fix n8n workflows for Ello (one handle Nigerian small businesses' customers call or chat, answered by an AI agent; sold to the owner).
Claude writes importable workflow JSON into this folder. Fredrick pastes it into n8n himself.

## Environment
- n8n: Fredrick's n8n account (Cloud, version not recorded yet: read it in n8n Settings, then write it here).
- Data comes from: Clay Table A `nigerian-sb-leaders-enriched`, one HTTP API column POSTing each row to the webhook path `clay-leads`.
- Results go to: Google Sheet "Ello Clay Leads", tab `Leads`.
- Context files: ../CLAUDE.md, ../workflow.md (routing rule), ../architecture.md, ../context/crm-design.md (ICP checks, Clay tables), wireframe.md.

## Tools
- n8n MCP server (`n8n-mcp` in ../.mcp.json, no API key): search nodes, check settings, validate. Never guess a node name or a parameter.
- n8n Skills in ../.claude/skills/n8n-*: expressions, patterns, validation, node configuration, Code nodes.

## How to build
1. Read wireframe.md. If the trigger, a failure path or "Done means" is missing, ask before building.
2. Search nodes with the MCP. Copy node versions from a workflow that already imports (clay-to-sheet.json).
3. Write the workflow as importable JSON in this folder.
4. Validate it with the MCP (`validate_workflow`) before showing it. Zero errors.
5. Explain each node in one line and list the hand steps (credential, picking the sheet, activating).
6. Check the result against "Done means" in wireframe.md, with test rows sent by curl.
7. Log the change in ../work-log/YYYY-Www.md.

## Conventions
- Field names from Clay, exactly: first_name, last_name, job_title, company, email, linkedin_url, fit_score.
- Sheet columns, in order: first_name, last_name, job_title, company, email, linkedin_url, fit_score, route, reasons.
- Map Sheets columns one by one (mappingMode defineBelow), never auto-map.
- Always set `resource` and `operation` on Google Sheets nodes (append a row: `"resource": "sheet"`, `"operation": "append"`). Without `resource`, n8n imports the node as Document > Create, and `validate_workflow` does not catch it.
- Sheets append nodes always use Use Append (`"options": {"useAppend": true}`, shown as "Minimise API Calls" in some versions), because Clay sends rows in parallel: without it, parallel runs overwrite each other's row.
- Name nodes for what they do ("Score and route", not "Code1").
- Every route ends in its own node, so each branch shows on the canvas.
- Error path and a `Runs` audit tab: not built yet (Stretch). Until then, failures show in the n8n Executions tab.

## Rules
- Never put credentials, API keys, sheet IDs or webhook URLs in a file. Leave the sheet picker empty.
- Never activate a workflow. Fredrick does that.
- For any AI node, use the exact model Fredrick names. If none is named, ask.
- Missing data goes to review. Never score or route on a guess.
- Clay drops empty cells from the body: a missing key counts as empty.
- A fit_score that is text ("85") is read as a number; one that is not a number from 0 to 100 goes to review.
- Confirm, never assume. If a requirement is unclear, ask.
