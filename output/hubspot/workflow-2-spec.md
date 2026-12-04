# Workflow 2 "Ello · SQL → deal": click-by-click spec (Week 3, Phase 6)

Status: DRAFT, 2026-12-04, updated the same day after Phase 5 (test contact chosen; lessons from Workflow 1 added). Source: `week3-clay-hubspot-loop-runbook.md` Phase 6; `context/crm-design.md` D7 (plan by size), D8 (NGN), D13 (Ello pipeline), Lifecycle stages. Same flow as `workflow-2-v4.json` (the JSON cannot be posted: the service key has no workflow scope).
HubSpot portal 149830040. Built by hand: Claude Code cannot create or read workflows. Every pipeline, stage, property and value below was checked through the API on 2026-12-04 (see "API check" at the end).

Dropdown text is written as HubSpot shows it at the time of writing. If a label differs slightly in your editor, pick the option with the same meaning and note it here.

## Before you start
- **Test contact: 944408631524** (test.ello2, a hand-made test contact on the Farmstarck domain). Checked through the API on 2026-12-04: lifecycle Marketing Qualified Lead (set by Workflow 1), Contact owner 104738324, Primary company Farmstarck 476723214563 with Number of Employees 7, so it should take the **Starter** branch. It is the only MQL in the portal; 0 contacts are SQL or Opportunity, and the Ello pipeline has 0 deals.
- The deal owner is copied from the **Contact owner**. A contact with no owner gets a deal with no owner.
- The None met and Growth branches are not covered by this test contact. Growth needs a company with 11 to 50 employees; None met needs an empty Number of employees. Cover them in Phase 7 only if you want all three branches proven.
- **Insert every token from the dropdown; do not type it.** Typed text is sent as plain text (the Workflow 1 webhook sent `"email": "Email"` on 2026-12-03). This applies to the deal name, the deal owner and the task owner.
- **Leave re-enrollment off, and do not switch it on for a re-run.** On 2026-12-04 switching it on in Workflow 1 for one contact re-enrolled all 69 contacts at once. Manual enrollment does not get around it either: with re-enrollment off, HubSpot skips a record that was already enrolled and shows it as "Not enrolled" (source: knowledge.hubspot.com/workflows/manually-enroll-objects-into-workflows). So 944408631524 can be enrolled once only. A re-test needs a new test contact, set up as in the first bullet (Contact owner set, company with a known Number of Employees, then moved to Sales Qualified Lead). This also protects against a second deal for the same contact.
- Amounts are annual NGN, from the monthly prices in `context/docs/research/company.md` times 12 (D7): Starter ₦15,000 x 12 = ₦180,000; Growth ₦40,000 x 12 = ₦480,000. Do not type any other amount.

## Workflow outline
```
Trigger: Lifecycle stage is Sales qualified lead (re-enrollment off)
 1. Branch on associated company Number of employees
    ├─ Starter (1 to 10)   → 2a Create deal "[Company name] · Ello Starter", ₦180,000
    │                        2b Set Lifecycle stage = Opportunity
    ├─ Growth (11 to 50)   → 3a Create deal "[Company name] · Ello Growth", ₦480,000
    │                        3b Set Lifecycle stage = Opportunity
    └─ None met            → 4a Create deal "[Company name] · Ello", no amount
                             4b Create task "Confirm plan and amount"
                             4c Set Lifecycle stage = Opportunity
```
Every deal: pipeline **Ello**, stage **Discovery held**, currency NGN, deal owner = contact owner, associated with the enrolled contact and its company.

Each branch ends with its own "Set Lifecycle stage = Opportunity" step, so you do not have to join the branches back together. If your editor lets branches meet again at one action, one shared step after the branches is fine instead.

## 1. Create the workflow
1. Go to **Automation** > **Workflows**.
2. Click **Create workflow** > **From scratch**.
3. Choose **Contact-based** (object type: **Contact**). Leave **Start from scratch** selected and click **Next**.
4. Click the workflow name at the top left (**Unnamed workflow**). Type `Ello · SQL → deal` exactly as shown, then press Enter.

## 2. Trigger (enrollment)
1. Click the trigger box: **Set up triggers**.
2. Choose **When filter criteria is met**.
3. Filter:
   - Click **Contact properties**.
   - Choose **Lifecycle stage**.
   - Choose **is any of**, then tick **Sales Qualified Lead**.
   - Click **Apply filter**.
4. Check the trigger reads: "Lifecycle stage is any of Sales Qualified Lead". Click **Save**.
5. Re-enrollment:
   - Open the **Re-enrollment** tab in the trigger panel (or **Settings** > **Re-enrollment**).
   - Leave **Re-enroll** off. A contact gets one deal from this workflow, never a second.

## 3. Action 1: Branch on the company's Number of employees
1. Click **+** under the trigger.
2. Choose **Branch** > **Based on filter criteria** (the "if/then" branch, which allows a range per branch).
3. Branch 1:
   - Name it `Starter`.
   - Click **Add criteria** > **Companies (associated)**. Do not pick Contact properties: Number of employees is on the company.
   - Choose **Number of Employees** > **is between**. Type `1` and `10`.
   - Click **Apply filter**.
4. Click **Add another branch**. Branch 2:
   - Name it `Growth`.
   - Click **Add criteria** > **Companies (associated)** > **Number of Employees** > **is between**. Type `11` and `50`.
   - Click **Apply filter**.
5. Leave the **None met** branch on. An empty value, 0, or more than 50 employees goes there. A company over 50 fails B4, so it should never reach SQL from this loop (runbook Phase 6).
6. Check that both branches read **Companies (associated)**, as the runbook asks. Click **Save**.

"Is between" includes both ends: 10 goes to Starter, 11 and 50 to Growth. Each Clay outbound contact has exactly 1 associated company (checked 2026-12-03).

## 4. Branch "Starter"
### 4a. Create the deal
1. Click **+** on the **Starter** branch.
2. Choose **CRM** > **Create record**. Object: **Deal**.
3. Fill in the settings:

   | Field | Value |
   |---|---|
   | Deal name | insert the token **Company: Company name** (associated company), then type ` · Ello Starter` (space, middle dot, space) |
   | Pipeline | **Ello** |
   | Deal stage | **Discovery held** |
   | Amount | `180000` |
   | Currency | **NGN** (if the field is shown; it is the company currency, so a new deal gets NGN when left blank) |
   | Deal owner | insert the token **Contact owner** (from the enrolled contact) |

4. Associations: keep **Associate with enrolled record** (the contact) ticked. If the action offers **Associate with the contact's associated company** (or "primary company"), tick it too. If it does not, the test in step 3 of "Test and turn on" shows whether HubSpot added the company itself; tell Claude Code if it did not.
5. Use the **associated company's** Company name token only. Do not use **Contact: Company name**, and do not type "Company:" in front of the token. On 2026-12-04 the first test deal was named "Company:  · Ello Starter": the test contact's own Company Name was empty, so the contact token gave nothing. Fixed on all three branches the same day.
6. Click **Save**.

### 4b. Set lifecycle stage to Opportunity
1. Click **+** under 4a.
2. Choose **CRM** > **Edit record** (or **Set property value**).
3. Fill in the settings:

   | Setting | Value |
   |---|---|
   | Property to edit | **Lifecycle stage** |
   | Value | **Opportunity** |

4. Click **Save**.

## 5. Branch "Growth"
### 5a. Create the deal
Same as 4a, with two differences:

| Field | Value |
|---|---|
| Deal name | token **Company: Company name**, then ` · Ello Growth` |
| Amount | `480000` |

All other fields and associations as in 4a: pipeline **Ello**, stage **Discovery held**, currency **NGN**, deal owner = **Contact owner**, associated with the contact and its company.

### 5b. Set lifecycle stage to Opportunity
Same as 4b.

## 6. Branch "None met"
### 6a. Create the deal (no amount)
Same as 4a, with two differences:

| Field | Value |
|---|---|
| Deal name | token **Company: Company name**, then ` · Ello` |
| Amount | leave **empty**. Do not type 0 (rule 10: never invent a deal amount) |

### 6b. Task "Confirm plan and amount"
1. Click **+** under 6a.
2. Choose **CRM** > **Create task**.
3. Fill in the settings:

   | Setting | Value |
   |---|---|
   | Task title | `Confirm plan and amount` |
   | Type | **To-do** |
   | Priority | leave at the default |
   | Due date | **1 business day** after the task is created |
   | Assign to | **Contact owner** |
   | Associate with | the enrolled contact (on by default; leave it ticked) |
   | Notes | `Company size unknown or over 50. Set the plan (Starter or Growth) and the amount on the deal.` |

4. Click **Save**.

### 6c. Set lifecycle stage to Opportunity
Same as 4b.

## 7. Review and save (leave it OFF)
1. Click **Review and publish**, or the settings check that the editor shows.
2. Check these settings:
   - Contacts enrolled: those matching the trigger.
   - Re-enrollment: off.
3. **Do not turn it on yet.** Close the editor with the workflow **Off**.

## Test and turn on (runbook Phase 6, "You do")
1. **Check no other contact is SQL.** Ask Claude Code to count contacts at Sales Qualified Lead; it should be 0. Turning the workflow on with "enroll existing" enrolls every SQL, and each one gets a deal.
2. **Turn the workflow on** and choose to enroll existing contacts that meet the trigger (0 should enroll).
3. **Set test contact 944408631524's Lifecycle stage to Sales Qualified Lead by hand.** This stands for the SDR after a good discovery call. The workflow enrolls it.
4. **Check the enrollment history:** the run should end with **Completed workflow** on the **Starter** branch.
5. **Ask Claude Code** to run the Phase 6 check prompt: the deal's pipeline, stage, name, amount, currency, owner and associations, and the contact's lifecycle stage.

Expected for 944408631524:

| Item | Expected |
|---|---|
| Deal name | `Farmstarck · Ello Starter` |
| Pipeline / stage | Ello / Discovery held |
| Amount | 180000, currency NGN (shows as ₦180,000) |
| Deal owner | 104738324 |
| Associations | contact 944408631524 and company 476723214563 |
| Contact lifecycle stage | Opportunity |
| Tasks | no new task (the "Confirm plan and amount" task is only on None met) |

Done when (runbook): one deal exists at Discovery held with the right plan and amount, linked to the contact and the company. The contact is an Opportunity. The amount shows in naira.

## API check (2026-12-04, portal 149830040)
| Item used | Internal name / value | Found |
|---|---|---|
| Pipeline Ello | `4431908055` | Yes |
| Stage Discovery held | `6574369990`, probability 0.2, first stage (display order 0) | Yes |
| Other stages | Agent set up on Free plan `6574369991` (0.4), Plan agreed `6574369992` (0.6), Invoice sent `6574369993` (0.8), Closed won `6574369994` (1.0), Closed lost `6574369995` (0.0) | Yes |
| Company currency | NGN, USD additional; time zone Africa/Lagos (account-info API) | Yes |
| Deal currency | `deal_currency_code` (select; options come from the portal currencies, so the API lists none) | Yes |
| Lifecycle stage | `lifecyclestage`, options `salesqualifiedlead`, `opportunity` | Yes |
| Company Number of Employees | `numberofemployees` (number) | Yes |
| Company name | `name` on the company; `company` (Company Name) on the contact | Yes |
| Deal fields | `dealname`, `amount` (number), `pipeline`, `dealstage`, `hubspot_owner_id` | Yes |
| Contact owner | `hubspot_owner_id`; 1 owner: ID 104738324, active | Yes |
| Task type | `hs_task_type`, options `TODO`, `CALL` | Yes |
| Association types | deal to contact `3`; deal to company Primary `5` | Yes |
| Deals in the Ello pipeline | 0 | Yes |
| Contacts at MQL, SQL or Opportunity | 0 | Yes |
| Currency settings API | 403 (scope not available to the service key); NGN confirmed through account-info instead | n/a |
| The workflow itself | not readable: no workflow scope. Fredrick confirms from the editor | n/a |
