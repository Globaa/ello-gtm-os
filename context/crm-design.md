# CRM design: Week 3 ICP rule (Workflow B)

Status: APPROVED, 2026-12-03 (D1 to D15 confirmed by Fredrick). BUILT and tested 2026-12-04: see "As built" at the end. Built from `context/icp/icp-rule-workflow-b.md` (the base rule, every value quoted there with file and line) plus the Week 3 decisions below (given by Fredrick, 2026-12-03). Where a decision changes the base rule, the row says so.

D5 to D13 added 2026-12-03 from the Phase 0 table in `week3-clay-hubspot-loop-runbook.md`; D14 and D15 added the same day. All confirmed by Fredrick, 2026-12-03.

## Week 3 decisions (2026-12-03)
| # | Decision | Changes the base rule? |
|---|---|---|
| D1 | Size 1 to 50 passes; unknown size passes | Yes. Base: LinkedIn Self-employed, 2-10 or 11-50 "for the test" (spec line 24). Now the standing rule. Still looser than `icp.md` "1 to 5 people handling customers" (line 15), which is not changed |
| D2 | CAC miss = Needs review | No. Same as spec line 40 |
| D3 | Lagos only | No. Same as spec line 22. Other Nigerian cities stay out (`icp.md` open question 4) |
| D4 | S4 (real estate) and S5 (home and professional services) = Doesn't meet, reason starts "Parked:" | Yes. Base: S4/S5 fell into `other`. `gtm-system.md` line 112 said "park in a "later" view"; they are now dropped, with a reason that marks them for later |
| D5 | No company domain = Needs review, reason "B0: no company domain" (was open question 1) | No. Follows the PaidHR pattern of sending missing company data to review |
| D6 | Add `s4_real_estate` and `s5_home_services` to the AI segment enum and its prompt (was open question 2) | Yes. Enum grows from 7 to 9 values (spec line 87) |
| D7 | Plan by size: 1 to 10 employees = Starter (₦180,000); 11 to 50 = Growth (₦480,000); unknown = no amount (was open question 3) | New. Nothing in the files set this |
| D8 | HubSpot company currency = NGN, set by hand in Account defaults before any deal exists (was open question 4) | New |
| D9 | Sales rep caveat confirmed: B3 applies the segment check to every title, so no separate check (was open question 5) | No. Covers spec line 26 |
| D10 | (Table A part replaced by D14) Table A = Clay `Hiring Businesses` (one row per business, newest post from `Job Posts`). Table B = new webhook table "Ello ICP Fit Check" (was open question 6) | New |
| D11 | Keep `icp.md` as it is; D1 is a test decision, recorded in the Build Log (was open question 7) | No |
| D12 | (Replaced by D14) Workflow 1 is contact-based, so each business needs a person with a work email. Contacts come from the "Nigerian Small-Business Leaders" table, matched to `Hiring Businesses` by company domain | New. See "Contact source" below |
| D13 | Ello deal pipeline with the stages and win % in "Ello pipeline" below | New |
| D14 | **Week 3 Table A = Clay `nigerian-sb-leaders-enriched`** (`t_0tph2n9rQy6QeygTg3r`, 250 people, one row per person). Only rows with `Send to HubSpot?` = true go to HubSpot (69). Replaces the Table A part of D10 and replaces D12. Decided by Fredrick, 2026-12-03, after the leaders matched 0 of 42 hiring businesses | Yes. Week 3 runs without the hiring signal: the A checks and `ello_hiring_*` properties are not used. `Hiring Businesses` stays the Table A for Workflow B later |
| D15 | Week 3 MQL = ICP fit only. Intent (hiring signal or reply) is deferred to Week 4. Decided by Fredrick, 2026-12-03 | Yes. An MQL in Week 3 shows fit, not buying intent |
| D16 | Check B6 Country: Enrich Company country not Nigeria = Doesn't meet, reason "B6: outside Nigeria". Unknown country passes. Added after approval, decided by Fredrick, 2026-12-03 | Yes. New check. In Week 3 it stands in for part of D3 (Lagos only), which was check A4 on the job post and is not applied in Week 3 |

## How the two tables split the rule
- **Table A: `nigerian-sb-leaders-enriched` (D14).** One row per person. Rows with `Send to HubSpot?` = true create the HubSpot company (by `Company domain`) and the contact (Lead, `ello_lead_source` = Clay outbound). No hiring checks in Week 3.
- **Table B: "Ello ICP Fit Check" (D10).** Webhook table, one row per contact, sent by HubSpot Workflow 1. Decides fit from the company domain and writes `icp_fit` and `icp_reason` to the contact.
- Table B check B0 is domain only in Week 3 (D14): there is no hiring result to read.

## Contact source (D12, replaced by D14; kept for Workflow B)
- Each business in Table A needs one person with a work email. HubSpot matches contacts on Email.
- Match: "Nigerian Small-Business Leaders" row to `Hiring Businesses` row by company domain.
- Send to HubSpot only when the work email is filled, is not a free email provider, and its domain matches the person's current company. A large global domain (for example a row with an `@spotify.com` email) goes to review, not to HubSpot.
- Match count (checked 2026-12-03): **0 of 42.** "Nigerian Small-Business Leaders" is a Clay Audiences segment (`audseg_0tpfc17QhSFujfTzwGk`), enriched by workflow `wf_0tpfcmgeBtVKW4mwbpM`, not a table. None of its 250 enriched people has a current-company or work-email domain that matches one of the 20 domains in `Hiring Businesses` (42 rows), and none matches by cleaned business name. The leaders list was built separately from the hiring list, so D12 cannot supply contacts as it stands.

## Table A for Workflow B: hiring-signal checks (not used in Week 3, D14)
Read from the newest post per business; older posts count only toward roles count (spec line 97).

| # | Check | Doesn't meet when | Source |
|---|---|---|---|
| A1 | Job title | Title does not match the title rule: `customer (service\|care\|support)\|client service\|\border (taker\|taking\|processing\|officer\|handler)s?\b\|\b(online\|inside\|tele) ?sales\b\|\bsales rep(resentative)?s?\b\|receptionist\|front desk` (whole words, case-insensitive) | spec line 26 |
| A2 | Post date | Posted more than 30 days ago | spec line 26 |
| A3 | Roles count | More than 3 open customer-facing roles for the business (unique job URLs that pass A1, A2 and A4) | spec line 36 |
| A4 | Lagos only (D3) | Job location does not contain "Lagos" | spec line 22 |
| A5 | Named employer | Employer empty or contains "confidential" (no company to look up) | spec line 33 |

A4 and A5 are not in the Week 3 list for Table A (title, date, roles count). They sit here because both are read from the post, and Table B has nothing to check without a named employer. Move them if Table B should own them.

**Result:** all pass = **Hiring signal: pass** (sent to Table B). Any fail = **Doesn't meet**, with the check number as the reason (for example "A2: post older than 30 days"). Table A has no Needs review result.

**Written to HubSpot company (property names proposed, not created):**
| Proposed property | Value |
|---|---|
| `ello_hiring_job_title` | Job title as posted (newest post) |
| `ello_hiring_post_date` | Posted date, `YYYY-MM-DD` |
| `ello_hiring_roles_count` | Open customer-facing roles (A3) |
| `ello_hiring_signal_result` | `pass` or `doesnt_meet` |
| `ello_hiring_signal_reason` | Failing check, empty on pass |

Match and update rules stay as the spec says: look up by `linkedin_company_url`, then `domain`, then `account_key`; update by HubSpot record ID; blank values never overwrite existing ones (spec line 162).

## Table B: company-fit checks (decided from the company domain)
Gets every contact Workflow 1 enrolls. Domain: the contact's email domain (empty for a free email provider); the HubSpot company is looked up by that domain.

| # | Check | Meets | Needs review | Doesn't meet | Source |
|---|---|---|---|---|---|
| B0 | Domain (Week 3, D14) | Contact email has a company domain | No domain: "B0: no company domain" | | D5, D14 |
| B1 | Recruiter or outsourcer | Not a recruiter | | Employer name matches `recruit\|staffing\|outsourc\|bpo\|human resource\|manpower\|consult`, or AI returns `recruiter` | spec line 32 |
| B2 | Competitor | Not on the list | | Cleaned name or domain in `exclusions.csv` (7 competitors) | spec line 37 |
| B3 | Segment | `s1_retail`, `s2_food`, `s3_salon` (AI or `segment_override`) | AI returns `unclear` | `clinic`, `other`; **`s4_real_estate`: "Parked: real estate (S4)"; `s5_home_services`: "Parked: home and professional services (S5)"** (D4, D6) | spec lines 23, 34, 35; D4; D6 |
| B4 | Size (D1) | 1 to 50 employees (LinkedIn Self-employed, 2-10, 11-50), or size unknown | | More than 50 employees | D1 |
| B5 | CAC registration (D2) | `found`, or `cac_override` ticked | `not_found` or `unclear` | | spec line 40; D2 |
| B6 | Country (D16) | Enrich Company country is Nigeria (`NG`), or unknown | | Any other country: "B6: outside Nigeria" | D16 |

Order: B0 to B2 are free and run first; company enrichment and B3 run only if they pass; B4 is free; B5 (CAC Claygent, paid) runs last, only on rows not already Doesn't meet (spec line 52).

## Final result (A and B together)
1. **Doesn't meet criteria:** any check in Table A or Table B returns Doesn't meet. Reason = the first failing check. S4 and S5 reasons start "Parked:", so they can be filtered out for a later campaign.
2. **Needs review:** nothing is Doesn't meet, and B0 has no domain, B3 is `unclear`, or B5 is `not_found` / `unclear`. Never sent until a reviewer sets `segment_override` or ticks `cac_override` (spec line 99).
3. **Meets criteria:** B0 to B5 all meet. (For Workflow B later, Table A must also pass.)

## Deal amounts
Annual value = monthly price x 12. Prices from `context/docs/research/company.md` lines 68 to 70.

| Plan | Monthly price (quoted) | x 12 | Deal amount |
|---|---|---|---|
| Starter | "₦15,000 /month" (line 69) | 15,000 x 12 | ₦180,000 |
| Growth | "₦40,000 /month" (line 70) | 40,000 x 12 | ₦480,000 |

Free ("₦0 /month", line 68) has no deal amount.

Which plan a deal gets (D7), read from the associated company's `numberofemployees`:

| Employees | Plan | Deal name | Amount |
|---|---|---|---|
| 1 to 10 | Starter | [Company name] · Ello Starter | ₦180,000 |
| 11 to 50 | Growth | [Company name] · Ello Growth | ₦480,000 |
| Unknown (or over 50) | None met | [Company name] · Ello | No amount; task "Confirm plan and amount" |

A missing staff count never gets a guessed amount.

## Lifecycle stages
| Stage | Set by | Evidence that must be true |
|---|---|---|
| Lead | Clay Table A | Contact created from Clay with a work email on the company's domain; `ello_lead_source` = Clay outbound; company created by domain |
| MQL | Workflow 1 | ICP fit only (D15): `icp_fit` = Meets criteria, with `icp_reason` filled; owner assigned; call task due in 1 business day. No intent evidence (hiring signal or reply) is needed in Week 3; that moves to Week 4 |
| SQL | SDR, by hand | A discovery call was held and the business confirmed it has the problem (missed calls or chats from customers) and is willing to try Ello |
| Opportunity | Workflow 2 | A deal exists in the Ello pipeline at Discovery held, linked to the contact and the company |
| Customer | Rep, by hand | Deal is Closed won: the business pays for a Starter or Growth plan |

Contacts with `icp_fit` = Doesn't meet criteria stay Lead with lead status Unqualified. Needs review contacts stay Lead and sit in the "Needs review" segment.

## Ello pipeline (D13)
Deal currency NGN (D8). Win % are proposals for the test, not measured.

| Stage | Win % | Buyer evidence |
|---|---|---|
| Discovery held | 20% | The buyer took a discovery call and described how they handle calls, chats and orders today |
| Agent set up on Free plan | 40% | The business has an Ello handle and an AI agent set up on the Free plan |
| Plan agreed | 60% | The buyer agreed to a paid plan (Starter or Growth) |
| Invoice sent | 80% | An invoice for the agreed plan was sent to the buyer |
| Closed won | 100% | The buyer paid |
| Closed lost | 0% | The buyer said no, or stopped replying; reason recorded |

## Open questions
None of the original 7 are open: they are D5 to D11. None open:
- None. Contact source closed by D14.

## As built (Week 3, 2026-12-04)
Built through Phases 1 to 8 of `week3-clay-hubspot-loop-runbook.md`; tests in `context/crm-test-log.md`. HubSpot portal 149830040 (data hosting eu1, company currency NGN with USD additional, time zone Africa/Lagos). No credentials or lead data here: the HubSpot service key and the Table B webhook URL live in `.env` only.

### The loop
```
Clay Table A  ──create company + contact (Lead, Clay outbound)──►  HubSpot
HubSpot Workflow 1  ──webhook: hs_object_id + email──►  Clay Table B
Clay Table B  ──update contact by record ID: icp_fit, icp_reason; company: name, employees──►  HubSpot
HubSpot Workflow 1  ──branch on icp_fit──►  MQL + owner + call task + notification / Unqualified / no action
SDR sets SQL by hand  ──►  HubSpot Workflow 2  ──►  deal in the Ello pipeline, contact to Opportunity
```

### Property dictionary
| Object | Property (internal name) | Type | Values | Written by |
|---|---|---|---|---|
| Contact | `ello_lead_source` (new) | Select | `Clay outbound` | Table A |
| Contact | `icp_fit` (new) | Select | `Meets criteria`, `Doesn't meet criteria` (ASCII apostrophe), `Needs review`; label = value | Table B |
| Contact | `icp_reason` (new) | Single-line text | First failing check (for example "B3: other"), or "Meets: segment, N employees, CAC found/override" | Table B |
| Contact | `lifecyclestage` | Standard | Lead (Table A), Marketing Qualified Lead (Workflow 1), Sales Qualified Lead (by hand), Opportunity (Workflow 2) | as listed |
| Contact | `hs_lead_status` | Standard | `UNQUALIFIED` on Doesn't meet criteria | Workflow 1 |
| Contact | `hubspot_owner_id` | Standard | Owner 104738324 (the only owner) | Workflow 1 rotation (not yet proven) |
| Contact | `hs_v2_date_entered_marketingqualifiedlead` | Standard | Date the contact entered MQL; use this, not `hs_lifecyclestage_marketingqualifiedlead_date` (empty on the tested MQL) | HubSpot |
| Company | `domain`, `name`, `linkedin_company_page` | Standard | From Table A; `name` later from Enrich Company | Table A, Table B |
| Company | `numberofemployees` | Standard | Enrich Company employee count; empty when not found | Table B |
| Deal | `dealname`, `pipeline`, `dealstage`, `amount`, `deal_currency_code`, `hubspot_owner_id` | Standard | See Ello pipeline and Deal amounts | Workflow 2 |

Not created: the `ello_hiring_*` properties (D14).

### Pipeline, segments, owner
- Ello pipeline `4431908055`: Discovery held `6574369990` (20%), Agent set up on Free plan `6574369991` (40%), Plan agreed `6574369992` (60%), Invoice sent `6574369993` (80%), Closed won `6574369994` (100%), Closed lost `6574369995` (0%).
- Active segments: "Needs review" (list 17, contacts, `icp_fit` is Needs review); "Parked S4 S5" (list 18, companies with a contact whose `icp_reason` starts "Parked:").
- Associations used: deal to contact type 3; deal to company Primary type 5; contact to company Primary.

### Workflows (built by hand; the service key has no workflow scope)
| Workflow | HubSpot flow | Spec | Trigger | Re-enrollment |
|---|---|---|---|---|
| Ello · Clay lead → MQL | 5516174577 | `output/hubspot/workflow-1-spec.md` | `ello_lead_source` is Clay outbound AND Lead | Off |
| Ello · SQL → deal | 5517780167 | `output/hubspot/workflow-2-spec.md` | Lifecycle stage is Sales Qualified Lead | Off |

With re-enrollment off, a contact cannot be enrolled a second time, even by hand: a re-test needs a new test contact. Turning re-enrollment on re-enrolls every matching contact at once (2026-12-04: all 69).

### Clay tables
| Table | ID | Role | Column spec |
|---|---|---|---|
| A `nigerian-sb-leaders-enriched` | `t_0tph2n9rQy6QeygTg3r` | 250 people; 69 with `Send to HubSpot?` = true pushed to HubSpot. Company Lookup must have Include subdomains on (unset, it created 2 duplicate companies on 2026-12-04; fixed) | `output/hubspot/table-a-columns.md` |
| B "Ello ICP Fit Check" | `t_0tphbkycgojjRSGn7W4` | Webhook table, one row per enrollment; checks B0 to B6; writes `icp_fit`, `icp_reason`, company name and employees | `output/hubspot/table-b-columns.md` |

Paid columns in Table B: Enrich company (0.5 credits, catalog price), Segment AI (about 0.07 credits), CAC Claygent (not measured). A B0 stop costs 0 credits.

### Dashboard
"Ello · Week 3" (HubSpot dashboard 118202215): Clay leads by ICP fit, by lifecycle stage, that reached MQL, and Ello pipeline by stage. Spec and checked numbers: `output/hubspot/reports-spec.md`.

### Test results (2026-12-04)
All four Phase 7 cases pass (`context/crm-test-log.md`). Workflow 2 Starter branch proven on one deal.
- Real leads: 69 Clay outbound contacts, 67 Doesn't meet criteria, 2 with no result, 0 MQL, 0 deals. Main reason: B3 other (48 on 2026-12-03). The leaders list is mostly not S1 to S3 businesses.
- 3 hand-made test contacts (944407155947, 944408631524, 945996451037) hold every positive result.

### Known gaps (carried to Week 4, see the runbook)
- CAC Claygent returns unclear: every Meets needs CAC Override by hand (D2).
- Segment AI is not stable for ambiguous businesses (Farmstarck: s1_retail on 4 rows, other on 1).
- Not proven: Workflow 1 owner rotation and new notification subject; Workflow 2 deal name on a new deal, Growth and None met branches.
- Lagos (D3) is not checked; B6 checks country only.
- Intent for MQL (D15).
