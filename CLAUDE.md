# Ello GTM Context OS

## Company
Ello (https://ello.africa/): one handle (ello.africa/@business) customers call or chat from a browser, with an AI agent that answers, takes orders and books; Nigerian small businesses first; Free, ₦15,000 and ₦40,000 a month plans (source: context/docs/research/company.md).

## How this folder works
- `.claude/skills/`: reusable Claude skills for GTM tasks. Read when a task matches a skill.
- `context/icp/`: ideal customer profile, personas, signals. Read before targeting or list building.
  - `icp.md` (DRAFT): five-layer ICP, not-a-fit list, open questions.
  - `personas.md` (DRAFT): owner (economic buyer), customer-facing staff (champion), social/ads runner (influencer, hypothesis).
  - `signal-matrix.md` (DRAFT): segments x personas with angles, scored signals, top five to build, workflow tracker.
  - `icp-rule-workflow-b.md` (DRAFT): Workflow B ICP rule (Meets / Doesn't meet / Needs review), every value quoted with file and line, conflicts and gaps listed.
- `context/crm-design.md` (APPROVED 2026-12-03, BUILT 2026-12-04): Week 3 CRM design, decisions D1 to D16, ICP checks B0 to B6, lifecycle, Ello pipeline; "As built" holds the property dictionary, IDs, workflows, Clay tables and gaps. `context/crm-test-log.md` (DONE 2026-12-04): Phase 7 test results, record IDs only.
- `context/positioning/`: Read before writing any pitch or comparison. `value-proposition.md`, `positioning.md`, `competitors.md` (DRAFT).
- `context/messaging/`: Read before writing any copy. `messaging.md` (DRAFT), `facts.md` (APPROVED 2026-11-13; only source of claims for copy).
- `context/brand-kit/`: Read before writing or designing anything public. `brand.md` (voice and key phrases; no visual identity found).
- `context/docs/`: reference docs. Read for depth on how Ello sells.
  - `gtm-system.md` (DRAFT): the 12-step outbound system, tools, decisions, four-pillar check. Miro board linked at the top.
  - `gtm-system-flowchart.json` / `.svg`: `/miro-gtm-flowchart` spec and built layout for that board. `gtm-system-flowchart-week4.svg`: Miro result for row 4 "Built in Week 4" (n8n step), with board IDs for later edits.
  - `gtm-as-built-flowchart.json` / `.svg`: spec and Miro DSL for the as-built board "Ello: as-built outbound system (Workflow B)" (https://miro.com/app/board/uXjVEGWf3h0=/, 5 Dec 2026): 3 rows, 1A to 3G, live counts.
  - `case-studies.md`: no customer stories found yet; what to collect.
- `context/docs/research/`: raw, sourced research on Ello and its market. Read when a context doc needs a source.
  - `company.md`, `customers.md`, `competitors.md`, `market.md`, `signals.md`, `voice.md` (checked 2026-11-12).
- `knowledge-base/playbooks/`: repeatable how-tos and templates (imported). Read before running a workflow.
  - `copy-iron-laws.md`, `copy-frameworks.md`, `copy-bans.yaml`, `linkedin-dm-frameworks.md`, `signal-matrix-framework.md`, `workflow-anatomy.md`, `templates/facts-template.md`
  - `clay/`: `iron-laws.md`, `expert.md`, `formulas.md`, `prompts.md`, `actions-data-credits.md`
- `knowledge-base/learnings/`: what worked and what did not. Read before planning a new campaign. (empty)
- `meetings/`: meeting notes and transcripts. Read when a decision or request needs its origin. (empty)
- `output/campaigns/`: campaign specs, assets and copy. Write here; read to reuse past work.
  - `campaign-strategy.md` (DRAFT): 20 ranked campaign ideas with mother intent, tier, volume band, difficulty.
  - `hiring-customer-service-rep/workflow-spec.md` (COPY-APPROVED 2026-11-17): Workflow B, email only; 3 emails (days 0/3/8) approved.
  - `instagram-order-posts/workflow-spec.md` (COPY-APPROVED 2026-11-17): Workflow C, ideas #1 + #2 (Instagram DM-to-order and orders-open posts), 8 cells; 3 emails (days 0/3/8) + 1 manual Instagram DM approved.
  - `instagram-order-posts/clay-build/`: Clay build guide (beginner, Parts 0 to 10) + swimlane flow (.png/.html/.json), from `/clay-build-plan`; `exclusions.csv` (7 competitors, domain + Instagram handle, sourced; imported as the Clay `Exclusions` table, guide Part 2.3; force-added past the `*.csv` ignore rule).
  - `hiring-customer-service-rep/clay-build/`: Clay build guide (beginner, Parts 0 to 10) + swimlane flow (.png/.html/.json), from `/clay-build-plan`; `exclusions.csv` (same 7 competitors; Clay `Exclusions` table, guide Part 2.3; force-added past the `*.csv` ignore rule).
- `output/loom/build-walkthrough-script.md` (DRAFT, superseded by `case-study/loom-script.md`): 5-minute Loom script of the whole build, with screen per beat and a privacy checklist.
- `case-study/` (2026-12-05, from `ello-capstone-brief.md`): capstone case study. `index.html` (published as a private Claude artifact: https://claude.ai/artifact/Ea7C7Jsig8dkZeq4PTiLix), `images/` (as-built board SVG + 10 screenshots, prospect data pixelated), `loom-script.md` (DRAFT, 5 minutes in page order). Counts dated 5 Dec 2026 (Sheet 4 Dec).
- `output/hubspot/`: Week 3 build specs: `table-a-columns.md`, `table-b-columns.md` (Clay columns), `workflow-1-spec.md`, `workflow-2-spec.md` (+ `workflow-2-v4.json`, not postable), `reports-spec.md` (dashboard "Ello · Week 3").
- `n8n/`: n8n workflows. Read n8n/CLAUDE.md before building or changing a workflow. `clay-to-sheet.json` (Week 4: Clay Table A row to Sheet "Ello Clay Leads", routes hot/other/review), `wireframe.md`.
- `workflow.md` (DRAFT): the routing rule (fit score 70+ hot, below 70 other, missing data review), fit score mapping and the n8n flow. `architecture.md` (DRAFT): how Clay, HubSpot, n8n and the Sheet connect.
- `tools/`: scripts and tool configs (imported). Read when a task needs automation.
  - `rex/` (Clay client + `claylens/` Chrome extension, 42 files), `crawl4ai/README.md`, `agent-browser/README.md`
  - `hubspot/hubspot.py`: HubSpot API helper; reads `HUBSPOT_TOKEN` (service key, no workflow scope) from `.env`, never prints it. Portal 149830040.
  - `jobberman/`: Python scraper for Jobberman job cards. Output and sample page are git-ignored. Fredrick reports a Lagos customer service, last-30-days CSV (50 posts) was scraped and imported into Clay Job Posts; Jobberman terms clause 22 bars scraping without written approval, so future runs need approval or another source.
- `weekly-priorities/`: one file per ISO week (YYYY-Www.md). Read at the start of every session. Now: `2026-W48.md`.
- `work-log/`: one file per ISO week, timestamped entries. Write after every change. Now: `2026-W49.md`.
- Root: `week3-clay-hubspot-loop-runbook.md` (Week 3 runbook, Phases 0 to 9 DONE 2026-12-04; "Carried to Week 4" at the end). `README.md` (what this repo is), `.gitignore`, `.env` (HubSpot service key and Clay webhook URLs; git-ignored, never committed).

## Rules
- Cite a source for every company fact.
- Never invent numbers.
- No em dashes in any copy.
- Ask before sending or publishing anything.
- Log every change in this week's work log (`work-log/YYYY-Www.md`).

## Skills
Imported from bolaji-ships/gtm-starter-kit (0e6d90b), in `.claude/skills/`. Run with `/<name>`.
- Strategy: `signal-matrix`, `campaign-strategy`, `build-workflow-spec`, `campaign-copy`, `miro-gtm-flowchart`
- Clay build: `clay-build-plan` (875f72f; beginner Clay build guide + swimlane flow PNG from an approved spec, writes instructions only), `campaign-contract`, `design-clay-table-json`, `import-clay-table`, `build-clay`, `prompt-builder`, `save-clay-schema`
- Clay ops: `campaign-qa`, `calculate-costs`, `workspace-cost-audit`, `export-tables`
- Research and email: `crawl4ai`, `agent-browser`, `inbox-placement-test`

## Tools
- Treg: paid data lookups and generative models (enrichment, SERP, social, scraping). Check the price before every call.
- Miro: GTM system diagrams and flow charts (used by `/miro-gtm-flowchart`).
- Notion: publish finished docs for the team. This repo stays the source of truth. Mirror of `context/`, `output/`, `n8n/`, `workflow.md` and `architecture.md` (no raw research): [Ello GTM OS](https://app.notion.com/p/41762bcf06ca813cac60ce83bbfc14bc) (private draft, published 2026-11-13; Workflow B and C specs, Clay build guides and exclusions.csv updated 2026-11-20; current B and C specs and guides attached to their pages 2026-11-25; Week 3 gtm-system, crm-design, crm-test-log and output/hubspot added 2026-12-04, files attached, source links to branch week3-hubspot-loop; Week 4 n8n folder, workflow.md and architecture.md added 2026-12-04, source links to main; case study backup page "Ello: signal-led outbound for Lagos SMB hiring" added 2026-12-05: https://app.notion.com/p/42d62bcf06ca81308421e649ed81fb1f).
- Clay: company and people sourcing, enrichment and AI columns. Local helper: `tools/rex/`.
- HubSpot: CRM of record for accounts, contacts, deals and outbound activity.
- n8n: automation glue between signals, Clay, sequencer and HubSpot.
- Local: `tools/crawl4ai/` (site crawling), `tools/agent-browser/` (browser automation). Dependencies not installed yet.
