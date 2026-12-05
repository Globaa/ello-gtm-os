# Loom script: Ello GTM build walkthrough (5 minutes)

Status: DRAFT, 2026-12-05. For Fredrick to record. About 640 spoken words: about 4.5 minutes at a steady pace, plus time for switching screens.
Sources: `work-log/2026-W46.md` to `2026-W49.md`, `workflow.md`, `architecture.md`, `context/crm-design.md`, `context/crm-test-log.md`. Every number below comes from those files.

## Before you hit record
- Open these tabs in this order, logged in: VS Code on this repo, Miro board "Ello GTM System", the Workflow B spec, Clay (`nigerian-sb-leaders-enriched` and `Ello ICP Fit Check`), HubSpot (Workflow 1, Workflow 2, dashboard "Ello · Week 3"), n8n "Ello: Clay to Sheet", Google Sheet "Ello Clay Leads", Notion "Ello GTM OS".
- Privacy: real leads' names and emails show in Clay, HubSpot contact lists and the Sheet. Hide or filter those columns, or show only the test rows (Farmstarck test contacts, example.com rows). Never open `.env`.
- n8n: show the canvas, not the webhook URL or credentials panel.
- Close Slack and email notifications. Loom at 1080p, camera bubble bottom left.
- Practice once with a timer. If you run long, cut the lines marked (cut if long).

## Script

### 0:00 to 0:20 · Intro
**Screen:** VS Code, repo open, CLAUDE.md visible.
> Hi, I'm Fredrick. This is the GTM system I built for Ello, a tool that gives Nigerian small businesses one handle where customers call or chat with an AI agent. In five minutes I'll show the whole build: the context, the campaigns, the Clay and HubSpot loop, and the n8n routing on top.

### 0:20 to 1:00 · Week 1: the Context OS
**Screen:** scroll the folder tree, then open `context/icp/icp.md` and `context/icp/signal-matrix.md`.
> Everything lives in this repo, and Claude Code works from it. CLAUDE.md is the map: what each folder holds and the rules, like cite a source for every fact and never invent numbers.
> I started with research on Ello, its customers, competitors and market, all sourced. From that I wrote the ICP, three personas and a signal matrix: five segments, three personas, and the signals that show a business needs Ello now, like posting "DM to order" on Instagram or hiring a customer service rep.

**Screen:** Miro board "Ello GTM System".
> This is the full outbound system as a flow chart: twelve steps from signal to CRM, with every decision point.

### 1:00 to 1:40 · Week 1 and 2: campaigns and specs
**Screen:** `output/campaigns/campaign-strategy.md`, then the Workflow B spec copy section.
> Next, twenty ranked campaign ideas. I built two of them into full workflow specs: Workflow B, businesses hiring a customer service rep, and Workflow C, Instagram order posts. Each spec has the routing matrix, an angle per cell, the variables contract and the cadence. The copy, three emails each, only came after the structure was approved, and only from claims in an approved facts file.

**Screen:** a Clay build guide flow PNG. (cut if long)
> Each spec also has a step-by-step Clay build guide with a flow diagram.

### 1:40 to 2:10 · Week 2: first Clay run
**Screen:** Clay `Job Posts` table.
> In Week 2 I ran Workflow B in Clay. Find Jobs returned 53 posts; 14 passed the free checks. The lesson: the search covered all of Nigeria, not Lagos, and most employers were too big. That pushed me to a different lead source for Week 3.

### 2:10 to 3:30 · Week 3: the Clay to HubSpot loop
**Screen:** VS Code, the loop diagram in `context/crm-design.md` "As built".
> Week 3 is the core: a closed loop between Clay and HubSpot.
**Screen:** Clay `nigerian-sb-leaders-enriched`.
> Table A holds the leads. 69 of them were pushed into HubSpot as contacts with their companies: zero duplicates, zero mismatches, checked through the API.
**Screen:** HubSpot Workflow 1.
> When a Clay lead lands, HubSpot Workflow 1 sends its record ID to a Clay webhook.
**Screen:** Clay `Ello ICP Fit Check`, scroll the B0 to B6 columns.
> Table B runs the ICP checks, B0 to B6: domain, not a recruiter, segment by AI, size, country, CAC registration. Free checks run first, so paid columns only run on rows that can still pass. It writes ICP fit and the reason back to HubSpot.
**Screen:** HubSpot Workflow 1 branches, then Workflow 2.
> Meets criteria becomes an MQL with a call task and an alert. When sales sets it to SQL, Workflow 2 creates a deal in the Ello pipeline, priced by company size.
**Screen:** dashboard "Ello · Week 3".
> The honest result: of 69 real leads, 67 don't meet the ICP, 2 have no result, and none reached MQL. The list was mostly the wrong kind of business. I proved the Meets path with test contacts, including a deal at Discovery held for 180,000 naira. Testing also caught real bugs: a webhook that sent the word "Email" instead of the address, and a lookup setting that created duplicate companies. Both fixed and re-tested.

### 3:30 to 4:30 · Week 4: n8n routing
**Screen:** n8n canvas "Ello: Clay to Sheet".
> Week 4 adds n8n. Table A turns ICP fit into a score: 85 for Meets, 50 for Needs review, 20 for Doesn't meet. Clay posts each row to this webhook. A Code node routes it: 70 or more is hot, below 70 is other, and anything missing goes to review with no guessed score. Every row is logged to a Google Sheet.
**Screen:** Google Sheet, route column (real names hidden).
> 64 real rows came through: 1 hot, 62 other, 1 review. One bug here: parallel runs overwrote each other's rows until I turned on Use Append. And one open issue: Clay shows 68 rows sent, and 4 or 5 aren't in the Sheet yet. That's the next thing I'm checking in the n8n executions.

### 4:30 to 5:00 · Close
**Screen:** Notion "Ello GTM OS", then back to VS Code `work-log/2026-W49.md`.
> Every change is logged in a weekly work log, and the docs are mirrored to Notion for the team, with the repo as the source of truth.
> Next: fix the lost rows, decide how to handle the CAC check, which keeps returning unclear, and feed the system better-fit leads. Thanks for watching.
