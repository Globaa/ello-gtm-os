# Workflow 2 "Ello · SQL → deal": notes on the v4 JSON draft

Status: DRAFT, 2026-12-04. File: `output/hubspot/workflow-2-v4.json`. Source: `week3-clay-hubspot-loop-runbook.md` Phase 6 table; `context/crm-design.md` D7 (plan by size), D8 (NGN), D13 (Ello pipeline).

## It cannot be posted with the current key
`GET /automation/v4/flows` returns 403 for the service key ("The scope needed for this API call isn't available for public use"). The HubSpot editor has no JSON import. So the JSON is a precise reference for building by hand, or for posting later with a key that has the `automation` scope. `isEnabled` is false.

## Flow
| actionId | Step | Next |
|---|---|---|
| trigger | Contact, Lifecycle stage is any of `salesqualifiedlead`; re-enrolment off | 1 |
| 1 | List branch on associated company (contact to company, Primary, type 1) `numberofemployees` | Starter → 2, Growth → 3, None met → 4 |
| 2 | Create deal "[company] · Ello Starter", amount 180000 | 6 |
| 3 | Create deal "[company] · Ello Growth", amount 480000 | 6 |
| 4 | Create deal "[company] · Ello", no amount | 5 |
| 5 | Create task "Confirm plan and amount" (To-do, contact owner, due 1 business day) | 6 |
| 6 | Set Lifecycle stage = `opportunity` | end |

Every deal: pipeline 4431908055 (Ello), stage 6574369990 (Discovery held), currency NGN, owner = contact's `hubspot_owner_id`, associated with the enrolled contact (deal to contact, type 3) and the contact's primary company (deal to company, Primary, type 5).

Branch ranges: Starter 1 to 10, Growth 11 to 50 (IS_BETWEEN, inclusive). Empty, 0 or over 50 goes to None met (runbook Phase 6).

## Checked through the API (2026-12-04, portal 149830040)
| Item | Value | Found |
|---|---|---|
| Pipeline Ello | 4431908055 | Yes |
| Stage Discovery held | 6574369990, probability 0.2, open | Yes |
| Company `numberofemployees` | number | Yes |
| Deal `dealname`, `amount`, `pipeline`, `dealstage`, `hubspot_owner_id`, `deal_currency_code` | exist | Yes |
| Currency NGN | company currency NGN, USD additional | Yes |
| Contact `company` (used in the deal name) | Company Name | Yes |
| Task `hs_task_type` | includes `TODO`, `CALL` | Yes |
| Association types | deal→contact 3; deal→company Primary 5; contact→company Primary 1; task→contact 204 | Yes |
| Lifecycle values | `salesqualifiedlead`, `opportunity` | Yes (read 2026-12-03) |

## Not verified (could not read any v4 flow)
These follow HubSpot's v4 flow format as far as known; check them against a live flow (`GET /automation/v4/flows/{id}`) before posting:
- Action type IDs: `0-14` create record, `0-3` create task, `0-5` set property.
- The deal name token `{{ enrolled_object.company }}`. It uses the contact's Company Name (set by Table A from the same company), not the company record's name. In the editor, insert the token instead.
- `COPY_ASSOCIATION` for linking the deal to the contact's primary company.
- The task `due_time` and `owner_assignment` field shapes.
- Amounts as plain numbers (annual NGN: ₦15,000 x 12 = ₦180,000; ₦40,000 x 12 = ₦480,000, prices from `context/docs/research/company.md`).
