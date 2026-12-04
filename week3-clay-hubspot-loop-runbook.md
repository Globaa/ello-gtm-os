# Week 3 runbook: Ello Clay to HubSpot to Clay loop, built with Claude Code

This runbook rebuilds the Week 3 build-along for Ello. Claude Code does the API and file work. You do the steps that only work in the HubSpot or Clay interface. Put this file in your ello-gtm-os repo and give it to Claude Code one phase at a time.

## The loop

```
Clay Table A (nigerian-sb-leaders-enriched: one row per leader, work email checked)
   |  Create company + contact in HubSpot (Lead, source = Clay outbound)
   v
HubSpot Workflow 1 (trigger: source property is known AND Lead)
   |  POST webhook: hs_object_id + email
   v
Clay Table B "Ello ICP Fit Check" (enrich company, decide ICP fit)
   |  Update object by Record ID: ICP fit, ICP reason, company facts
   v
HubSpot Workflow 1 continues (branch on ICP fit: MQL + owner + task, Unqualified, or Needs review)
   |  You set SQL by hand after a call
   v
HubSpot Workflow 2 (SQL to deal at the first pipeline stage, amount by company size, contact to Opportunity)
```

The difference from PaidHR: PaidHR starts from a form. Your records start in Clay. A Form submission trigger never fires for a contact that Clay created. Workflow 1 must trigger on a property that Table A writes.

## Rules for the whole build

These rules come from the build-along and the two Clay and HubSpot guides.

1. Create a property in HubSpot before Clay or a workflow writes to it.
2. Test on one record before you run a table or turn on a workflow.
3. Keep re-enrolment off, unless you can say why a record goes through twice.
4. Always send Email to HubSpot. HubSpot matches contacts on Email.
5. Pick the trigger for the source. A Clay record needs a property trigger.
6. Update by HubSpot Record ID. Do not let Clay guess the contact.
7. Map every field. Clay skips a field that says Select an item, with no warning.
8. Make dropdown values match letter for letter, for example Meets criteria.
9. "Object updated" in Clay does not prove the data arrived. Open the contact and check.
10. Never invent a deal amount. A missing staff count goes to the None met branch.
11. Do not put tokens, keys or personal lead data in the repo or the work log.

## Who does what

| Work | Claude Code | You |
| :---- | :---- | :---- |
| Design and Context OS files | Drafts and updates the files | Confirms each decision |
| HubSpot properties, pipeline, segment | Creates them through the HubSpot API | Checks them in Settings |
| Company currency (NGN) | Cannot set it | Sets it in Account defaults |
| Clay columns and formulas | Writes the exact configuration, or builds it with the Clay CLI if the CLI supports it | Builds or checks the columns in the Clay interface |
| HubSpot workflows | Writes the click-by-click workflow spec; after you build it, checks the result through the API (records, properties, tasks, deals). Cannot create or read workflows: the service key has no workflow scope | Builds both workflows by hand in the editor, tests, turns them on |
| Tests and evidence | Pulls records through the API and writes the test log | Takes screenshots of enrollment history |
| Reports and dashboard | Gives the report specification | Builds them in the report builder |

## Phase 0: Decide before you build

Claude Code drafted the design in context/crm-design.md on 2026-12-03. It splits the ICP rule between two Clay tables. Decisions D1 to D4 are made:

| # | Decision |
| :---- | :---- |
| D1 | Size 1 to 50 employees passes. Unknown size passes. |
| D2 | A CAC miss goes to Needs review. |
| D3 | Lagos only. |
| D4 | S4 (real estate) and S5 (home and professional services) are Doesn't meet. The reason starts "Parked:". |

The design still has 7 open questions and no pipeline. Close them before Phase 2. My recommendation for each item is below. Change any answer you do not agree with.

| # | Open item | Recommended answer |
| :---- | :---- | :---- |
| 1 | A business with no domain | Needs review, reason "B0: no company domain". PaidHR sends missing company data to review. |
| 2 | Segment enum has no S4 or S5 | Add `s4_real_estate` and `s5_home_services` to the AI segment column and its prompt. |
| 3 | Which plan a deal gets | 1 to 10 employees: Starter (₦180,000). 11 to 50: Growth (₦480,000). Unknown: no amount. |
| 4 | Currency in HubSpot | You set NGN in Phase 2, before any deal exists. |
| 5 | Sales rep caveat | Confirmed. B3 applies the segment check to every title, so no separate check. |
| 6 | Which Clay table is Table A | Changed by D14: Table A is `nigerian-sb-leaders-enriched` (250 people; 69 with `Send to HubSpot?` = true). Table B is a new webhook table, "Ello ICP Fit Check". |
| 7 | Size differs from icp.md | Keep icp.md as it is. Record D1 as a test decision in the Build Log. |
| 8 | Where the contact comes from (new) | Closed by D14: the leaders matched 0 of 42 hiring businesses, so Week 3 uses the leaders table directly, without the hiring signal. |
| 9 | Pipeline stages (new) | Not in crm-design.md yet. Proposal: Discovery held 20%, Agent set up on Free plan 40%, Plan agreed 60%, Invoice sent 80%, Closed won 100%, Closed lost 0%. |

Prompt for Claude Code:

```
Read context/crm-design.md and the Phase 0 table in week3-clay-hubspot-loop-runbook.md.
Add the answers to open items 1 to 9 as decisions D5 to D13 in crm-design.md.
Add the lifecycle stages (Lead, MQL, SQL, Opportunity, Customer) with the evidence for each.
Add the Ello pipeline stages with buyer evidence and win %.
Check whether each "Nigerian Small-Business Leaders" row matches a Hiring Businesses row by domain.
Report the match count. Set the status to APPROVED only after I confirm.
```

Done when: crm-design.md has no open items, its status is APPROVED, and you know how many businesses have a contact.

## Phase 1: Connect Claude Code to HubSpot

Claude Code cannot reach HubSpot now. The repo's .mcp.json only sets up Notion.

1. In HubSpot, open the portal that Clay uses. Clay's connection is fredrick-hubspot-gtme on the toptal.com portal.
2. Create a service key (this portal shows Service keys, not Private Apps).
3. Give it these scopes: crm.objects.contacts.read/write, crm.objects.companies.read/write, crm.objects.deals.read/write, crm.schemas.contacts.write, crm.schemas.companies.write, crm.schemas.deals.write, crm.lists.read/write, crm.objects.owners.read. The key has no workflow (automation) scope, so Workflows 1 and 2 are built by hand in Phases 5 and 6.
4. Copy the key into .env as HUBSPOT_TOKEN. Do not paste it in the chat.

Prompt for Claude Code:

```
Make sure that .env is in .gitignore. Then call the HubSpot account-info API with HUBSPOT_TOKEN
and show me the portal ID and the time zone. Do not print the token.
Write a small helper in tools/hubspot/ that reads the token from .env and makes API calls.
```

Done when: the portal ID is 149830040, the portal that Clay connects to. If the IDs differ, fix this first, or Clay writes to a different HubSpot.

Optional: add the remote HubSpot MCP server for reading records in chat. The key covers everything in this runbook except workflows.

## Phase 2: Get HubSpot ready (build-along Part 1)

Week 3 has no hiring signal (D14), so no hiring properties. The ICP answer goes on the contact, because Workflow 1 is contact-based.

| Object | Property (internal name) | Type and values | Written by |
| :---- | :---- | :---- | :---- |
| Contact | `icp_fit` | Dropdown: Meets criteria, Doesn't meet criteria, Needs review | Table B |
| Contact | `icp_reason` | Single-line text | Table B |
| Contact | `ello_lead_source` | Dropdown: Clay outbound | Table A |
| Company | `numberofemployees` | HubSpot default, number | Table B |

Prompt for Claude Code:

```
Using context/crm-design.md and the Phase 2 table in the runbook, do these steps with the HubSpot API.
Before each create, check if it exists. Do not change a property that already exists.
1. Create the contact and company properties in the table, with the exact dropdown values.
2. Make sure that numberofemployees and linkedin_company_page exist on companies.
3. Create the deal pipeline "Ello" with the stages and win % from crm-design.md.
4. Create the active contact segment "Needs review": icp_fit is Needs review.
5. Create the active company segment "Parked S4 S5": icp_reason starts with "Parked:" on any associated contact,
   or tell me if the segment filter cannot do this.
Then read every item back and show me a table with internal names and dropdown values.
```

You do: Set the company currency to NGN in Account defaults before any deal exists. HubSpot can block a change later.

Done when: the read-back table matches crm-design.md, and each dropdown value matches the text Clay writes, letter for letter.

## Phase 3: Push Clay Table A into HubSpot

Table A is `nigerian-sb-leaders-enriched` (Clay `t_0tph2n9rQy6QeygTg3r`). 141 of 250 people have no work email. `Send to HubSpot?` is already true only when the work email is on the person's current company domain (69 rows). The 29 rows with a different domain (for example spotify.com) and the 11 with no company domain stay out of HubSpot.

Prompt for Claude Code:

```
Check what the Clay CLI can do (clay --help) and tell me if it can add columns to a workflow table.
Then write the column configuration for Table A:
1. "Send to HubSpot?" already exists (imported checkbox). Use it as the run condition.
2. HubSpot Look up object (Contact by email). Run only if Send to HubSpot? is true.
3. HubSpot Create object (Company) by Company domain, only if it does not exist: name, domain,
   linkedin_company_page.
4. HubSpot Create object (Contact): email, first name, last name, job title, company,
   lifecyclestage = lead, ello_lead_source = Clay outbound.
   Run only if the lookup found nothing.
5. Associate the contact with the company.
Give me the exact field mapping for each column.
```

You do: Build the columns in Clay (or let Claude Code do it if the CLI supports it). Run one row only.

Then ask Claude Code:

```
Find the contact I just sent from Clay by email. Show every property we mapped and its company association.
```

Done when: one test contact has every mapped property and a company. Then run the remaining rows.

## Phase 4: Build Clay Table B, the ICP Fit Check (build-along Part 2)

Table B gets one contact from Workflow 1. It runs checks B0 to B5 and writes the answer back. Week 3 has no hiring result to read (D14).

| Order | Column | What it does | Cost |
| :---- | :---- | :---- | :---- |
| 1 | Webhook, Email, HubSpot Record ID | Read `{{Webhook}}.email` and `{{Webhook}}.hs_object_id` | Free |
| 2 | Company Domain | Email domain. Empty for a free email provider. | Free |
| 3 | HubSpot Lookup Company | Find the company by domain. Return its record ID. | Action |
| 4 | B0 Domain | No domain: Needs review, "B0: no company domain". | Free |
| 5 | B1 Recruiter | Employer name matches the recruiter regex in crm-design.md | Free |
| 6 | B2 Competitor | Cleaned name or domain is in `exclusions.csv` | Free |
| 7 | Enrich company | Employee count and industry. Run only if B0 to B2 pass. | Paid |
| 8 | B3 Segment | AI column with the enum plus `s4_real_estate` and `s5_home_services`. A `segment_override` column wins. | Paid |
| 9 | B4 Size | Over 50 employees: Doesn't meet. 1 to 50 or unknown: pass. | Free |
| 10 | B5 CAC | CAC Claygent. Run last, only if nothing is Doesn't meet. A `cac_override` column wins. | Paid |
| 11 | ICP Fit, ICP Reason | First Doesn't meet wins. Then Needs review. Then Meets criteria. | Free |
| 12 | HubSpot Update Contact | By Record ID: `icp_fit`, `icp_reason`. Ignore blank values on. | Action |
| 13 | HubSpot Update Company | By company record ID: `numberofemployees`. | Action |

Prompt for Claude Code:

```
Using context/crm-design.md and the Phase 4 table in the runbook, write the configuration
for each column of the Clay table "Ello ICP Fit Check".
Give the exact formula for B0, B1, B2, B4, ICP Fit and ICP Reason.
ICP Fit must output exactly: Meets criteria, Doesn't meet criteria or Needs review.
ICP Reason must name the first failing check, for example "B4: 120 employees".
S4 and S5 reasons must start "Parked:". Give the run condition for each paid column.
Give the AI segment prompt with the two new enum values.
If the Clay CLI can create the table and columns, tell me the commands before you run them.
```

You do:

1. Create the table and add the columns in the order above.
2. Turn on table Auto-run with Keep existing results ticked.
3. Turn on Auto-run in each column under Run settings.
4. In HubSpot Update Contact, map `icp_fit` and `icp_reason`. Turn on Show only mapped fields and check every field.
5. Copy the webhook URL for Phase 5.

A reviewer can set `segment_override` or `cac_override` on a Needs review row. Clay then writes the new answer to HubSpot. Workflow 1 does not run again, because re-enrolment is off. The reviewer sets MQL, owner and task by hand.

Done when: ICP Fit gives the right answer on five test rows that you type in by hand. Use one row for each result, plus one parked S4 row and one row with no domain.

## Phase 5: Workflow 1, Clay lead to MQL (build-along Part 3)

Status: DONE, confirmed by Fredrick 2026-12-04. Workflow 1 is built and on. All branches have run: Doesn't meet (68 contacts, lead status Unqualified) and Meets criteria on test contact 944408631524 (MQL, call task due in 1 business day, ICP reason, internal notification; Segment AI s1_retail, CAC Override ticked by the reviewer). Notification subject fixed to "New Ello MQL: [Company name]" after the test, not yet seen on a sent email. Not proven: owner rotation (the test contact's owner was set by hand); 2 of 71 Clay outbound contacts have an empty icp_fit (945299012799, its latest Table B row not finished; 945297602795). Carried: the CAC Claygent returns unclear, so every Meets needs CAC Override by hand; Segment AI is not stable for ambiguous businesses (see "Carried to Week 4").

Week 3 MQL = ICP fit only (D15). A contact becomes an MQL on `icp_fit` = Meets criteria alone. Intent (hiring signal or reply) is deferred to Week 4, so Workflow 1 has no intent check.

Trigger: ello_lead_source is Clay outbound AND lifecycle stage is Lead. Do not use a Form submission trigger.

Steps in the workflow:

1. Send a webhook (POST) to the Table B URL. Body keys: hs_object_id and email, spelled exactly.
2. Delay until icp_fit is known, with a maximum of 10 minutes.
3. Branch on icp_fit.
4. Meets criteria: lifecycle stage MQL (fit only, D15), rotate to owner (Overwrite off), call task due in 1 business day, internal notification with the ICP reason.
5. Doesn't meet criteria: lead status Unqualified. Lifecycle stays Lead.
6. Needs review: no action. The segment catches it.
7. Re-enrolment off.

Prompt for Claude Code:

```
Write Workflow 1 "Ello · Clay lead → MQL" as a click-by-click spec for the HubSpot workflow editor,
from the steps above: every trigger filter, action, field and value, in order, with the exact
dropdown text. Save it to output/hubspot/workflow-1-spec.md. Then check through the API that
every property, value, owner and the "Needs review" segment it uses exists.
```

You do:

1. Build the workflow by hand in the editor from the spec. Leave it off.
2. Enroll your one test contact by hand. Watch the row appear in Table B and fill in.
3. Check enrollment history: the webhook says Success, the run says Completed workflow.
4. Turn it on and choose to enroll existing contacts that meet the trigger.

Then ask Claude Code:

```
For every contact with ello_lead_source = Clay outbound, show icp_fit, icp_reason,
lifecycle stage, owner and open tasks. Flag any contact where icp_fit is empty.
```

Done when: fitting contacts are MQLs with an owner, a task due tomorrow and a reason. No contact has an empty icp_fit after 10 minutes.

## Phase 6: Workflow 2, SQL to deal (build-along Part 4)

Status: DONE, confirmed by Fredrick 2026-12-04. Spec: `output/hubspot/workflow-2-spec.md`. Workflow 2 is built and on. Test contact 944408631524 set to SQL by hand at 14:40 UTC; Workflow 2 created deal 551738511559 on the Starter branch: Ello pipeline, Discovery held, 180000 NGN, owner 104738324, associated with the contact and company 476723214563 (Primary); contact moved to Opportunity. The deal name came out "Company:  · Ello Starter" (contact Company name token, empty on the test contact); renamed to "Farmstarck · Ello Starter" through the API, and the token fixed on all three branches. Carried to Phase 7: the deal name fix on a new deal, and the Growth and None met branches (not run).

You do: Set one MQL to Sales qualified lead by hand. This is the SDR after a good discovery call.

The deal amount comes from the plan. The plan comes from the associated company's `numberofemployees`. The amounts are annual: monthly price from company.md times 12.

| Number of employees | Branch | Deal name | Amount |
| :---- | :---- | :---- | :---- |
| 1 to 10 | Starter | [Company name] · Ello Starter | ₦180,000 |
| 11 to 50 | Growth | [Company name] · Ello Growth | ₦480,000 |
| Unknown | None met | [Company name] · Ello | No amount, plus a task "Confirm plan and amount" |

A company over 50 employees fails B4, so it never becomes an SQL from this flow. If one does, it goes to None met.

Prompt for Claude Code:

```
Write Workflow 2 "Ello · SQL → deal" as a click-by-click spec for the HubSpot workflow editor.
Save it to output/hubspot/workflow-2-spec.md.
Trigger: lifecycle stage is Sales qualified lead.
Branch on the associated company's numberofemployees, using the Phase 6 table in the runbook.
Each branch creates a deal in the Ello pipeline at "Discovery held", with the deal name and amount
from the table, owner = contact owner, associated with the contact and the company.
None met: no amount, and a task "Confirm plan and amount" for the contact owner.
After the branches: lifecycle stage = Opportunity. Re-enrolment off.
Check through the API that the pipeline, stage and properties it uses exist.
```

You do: Build the workflow by hand in the editor from the spec. Check that each branch reads "Companies (associated)". Turn it on and enroll existing contacts.

Then ask Claude Code:

```
Find the deal Workflow 2 created for the test contact. Show its pipeline, stage, name, amount,
currency, owner and associations, and the contact's lifecycle stage.
```

Done when: one deal exists at Discovery held with the right plan and amount, linked to the contact and the company. The contact is an Opportunity. The amount shows in naira.

## Phase 7: Test the four cases (workbook 1.6)

Status: DONE, confirmed by Fredrick 2026-12-04. Results in `context/crm-test-log.md`, record IDs only. All four cases pass: 1 Meets (944408631524), 2 Doesn't meet (944407155947), 3 Key field missing (945996451037, Needs review, list 17, 0 paid columns), 4 Repeat event (944407155947 not re-enrolled; Table A re-run made no second contact). Case 4 found a bug, now fixed: Table A Company Lookup had Include subdomains unset and created 2 duplicate companies (deleted). Workflow 1 enrollment history screenshot taken. The optional carry-overs (deal name on a new deal, Growth and None met, notification subject, owner rotation) were not run; they move to Week 4.

| Test | Expected result |
| :---- | :---- |
| Meets the criteria | MQL, owner, call task due in 1 business day, reason saved |
| Doesn't meet the criteria | Stays Lead, Unqualified, reason saved |
| Key field missing (no company data, or a personal email) | Needs review segment, no guessed decision |
| Repeat event (the same contact sent from Clay again) | No second enrollment, no duplicate task or deal |

Carried from Phases 5 and 6 (2026-12-04). Use a new test contact for each: a contact already enrolled is not enrolled again while re-enrollment is off.

| Check | Expected result |
| :---- | :---- |
| Workflow 2 deal name | Deal named "[associated company name] · Ello [plan]" on a contact whose own Company Name is empty |
| Workflow 2 Growth branch (optional) | Company with 11 to 50 employees: "[Company] · Ello Growth", 480000 NGN |
| Workflow 2 None met branch (optional) | Company with no Number of employees: "[Company] · Ello", no amount, task "Confirm plan and amount" |
| Workflow 1 notification subject | "New Ello MQL: [Company name]" on the next Meets criteria contact |
| Workflow 1 owner rotation | A Meets criteria contact with no owner gets owner 104738324 |

Prompt for Claude Code:

```
Run the four test cases. Pull each record through the API and fill in the Actual result column.
Save the results to context/crm-test-log.md. Use record IDs, not names or emails.
```

Done when: all four rows pass. You have one screenshot of enrollment history for each case.

## Phase 8: Reports (build-along Part 5)

Status: DONE, confirmed by Fredrick 2026-12-04. Dashboard "Ello · Week 3" (HubSpot dashboard 118202215) with 4 reports: the 3 above plus "Clay leads that reached MQL". All numbers match the API (16:20 UTC); see `output/hubspot/reports-spec.md`. Every positive result comes from the 3 test contacts; the 69 real leads have 0 MQL and 0 deals.

Build three reports in the custom report builder and save them to a dashboard "Ello · Week 3":

1. Clay leads by ICP fit. Question: does the rule let the right people through?
2. Clay leads by lifecycle stage. Question: how many became MQLs?
3. Deals in the Ello pipeline by stage, with Amount. Question: what is in the pipeline, and where?

## Phase 9: Update the Context OS and submit

Status: DONE, 2026-12-04 (marked by Fredrick; the Miro diagram rebuild is not done and moves to Week 4). Context OS updated: `context/crm-design.md` "As built" (property dictionary, pipeline and stage IDs, segments, both workflows, Clay tables, dashboard, test results, gaps); `context/docs/gtm-system.md` (status line and Step 11 "Built in Week 3" with the loop and how it differs from the design); CLAUDE.md index. Build Log Week 3 row filled (5 links and notes, read back). Notion mirror updated 2026-12-04 (gtm-system, crm-design, crm-test-log, output/hubspot). Still open: the Miro diagram is not updated (Miro needs authorizing with `/mcp`, then `/miro-gtm-flowchart`).

Prompt for Claude Code:

```
Update the Context OS with this build: stage definitions, property dictionary, pipeline,
both workflows, the Clay tables and the test results. Update gtm-system.md with the new
Clay to HubSpot to Clay connection. Add a W49 work-log entry. Show me what changed.
Do not include credentials or personal lead data.
```

You do: Link the evidence and the updated Context OS in the Week 3 row of your Build Log.

## Passing bar check

| What the build must prove | Where you show it |
| :---- | :---- |
| A buyer-led pipeline | The Ello pipeline, with what is true at each stage |
| A record meets your criteria | The Meets criteria test contact and its ICP reason |
| The stage moves for a reason | Workflow 1 history on one record that qualifies and one that does not |
| Someone owns it | The owner, the call task and its due date |

## Carried to Week 4

| Item | Evidence | Source |
| :---- | :---- | :---- |
| Segment answers are not stable for ambiguous businesses. Segment AI gave Farmstarck (a B2B and B2C marketplace) s1_retail on 4 rows and other on 1, from the same enrichment summary and evidence quote. One run decides Meets or Doesn't meet. | Table B rows for farmstarck.com, 3 to 4 Dec 2026 | work-log/2026-W49.md, 2026-12-04 |
| Intent (hiring signal or reply) for MQL. Week 3 MQL is ICP fit only. | D15 | context/crm-design.md |
| Unproven workflow steps: Workflow 2 deal name on a new deal, Growth and None met branches, Workflow 1 notification subject and owner rotation. Each needs a new test contact. | Phase 7 carry-over table | context/crm-test-log.md |
| The CAC Claygent returns unclear, so every Meets needs CAC Override by hand (D2). Decide: fix the Claygent, or make CAC a manual review step. | Farmstarck rows, 3 to 4 Dec | work-log/2026-W49.md |
