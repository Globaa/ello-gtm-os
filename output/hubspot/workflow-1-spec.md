# Workflow 1 "Ello · Clay lead → MQL": click-by-click spec (Week 3, Phase 5)

Status: DRAFT, 2026-12-03. Source: `week3-clay-hubspot-loop-runbook.md` Phase 5; `context/crm-design.md` D15 (Week 3 MQL = ICP fit only), Lifecycle stages, Table B.
HubSpot portal 149830040. Built by hand: the service key has no workflow scope, so Claude Code cannot create or read workflows. Every property, value, owner and segment below was checked through the API on 2026-12-03 (see "API check" at the end).

Dropdown text is written as HubSpot shows it at the time of writing. If a label differs slightly in your editor, pick the option with the same meaning and note it here.

## Before you start
- Table B "Ello ICP Fit Check" (`t_0tphbkycgojjRSGn7W4`) must be ready: Phase 4 test passed, table Auto-run on with "Keep existing results" ticked, column Auto-run on. If Auto-run is off, the webhook adds a row but nothing runs, and every contact waits 10 minutes and leaves the delay on "Event criteria not met".
- Phase 4 still has one untested result: Needs review has not reached HubSpot yet (row 1 passed through CAC Override). Run that test first if you want it covered before the workflow goes live.
- In Table B, column Auto-run must be on for every column, **HubSpot Update Contact** included. Otherwise Table B decides ICP Fit but never writes it to HubSpot, and the delay ends on "Event criteria not met".
- Have the Table B webhook URL ready (`CLAY_TABLE_B_WEBHOOK` in `.env`, the same URL as `CLAY_WEBHOOK_URL`). Paste it yourself in step 3. It does not appear in this file.
- **Cost when the workflow is turned on:** each enrolled contact adds one Table B row. Paid columns run only on rows that pass the earlier checks: Enrich Company is 0.5 credits, Segment AI is about 0.07 credits, and the CAC Claygent cost has not been measured. With 69 contacts, the most that can enroll is 69 rows.

## Workflow outline
```
Trigger: Ello lead source is Clay outbound AND Lifecycle stage is Lead (re-enrollment off)
 1. Send a webhook (POST, Table B URL, body: hs_object_id, email)
 2. Delay until event happens: ICP fit is known (max 10 minutes)
    ├─ Event criteria met     → 3. Branch on ICP fit
    │    ├─ Meets criteria        → 6a Set Lifecycle stage = Marketing Qualified Lead
    │    │                          6b Rotate record to owner (Overwrite current owner: off)
    │    │                          6c Create task (Call, due in 1 business day, assigned to Contact owner)
    │    │                          6d Send internal email notification (with ICP reason)
    │    ├─ Doesn't meet criteria → 7  Set Lead status = Unqualified (Lifecycle stays Lead)
    │    └─ Needs review          → 8  no action (segment "Needs review", list 17, catches it)
    └─ Event criteria not met → 9  no action (icp_fit still empty after 10 minutes: Phase 5 check flags it)
```

## 1. Create the workflow
1. Go to **Automation** > **Workflows**.
2. Click **Create workflow** > **From scratch**.
3. Choose **Contact-based** (object type: **Contact**). Leave **Start from scratch** selected and click **Next**.
4. Click the workflow name at the top left (**Unnamed workflow**). Type `Ello · Clay lead → MQL` exactly as shown, then press Enter.

## 2. Trigger (enrollment)
1. Click the trigger box: **Set up triggers**.
2. Choose **When filter criteria is met**.
3. Filter 1:
   - Click **Contact properties**.
   - Search for and choose **Ello lead source**.
   - Choose **is any of**, then tick **Clay outbound**.
   - Click **Apply filter**.
4. Click **+ Add filter**. Add it to the **same group** so that the two filters are joined by **AND**, not OR.
5. Filter 2:
   - Click **Contact properties**.
   - Choose **Lifecycle stage**.
   - Choose **is any of**, then tick **Lead**.
   - Click **Apply filter**.
6. Check the trigger reads: "Ello lead source is any of Clay outbound **and** Lifecycle stage is any of Lead". Click **Save**.
7. Re-enrollment:
   - Open the **Re-enrollment** tab in the trigger panel (or **Settings** > **Re-enrollment**).
   - Leave **Re-enroll** off for both filters.
8. Do **not** add a **Form submission** trigger.

## 3. Action 1: Send a webhook
1. Click **+** under the trigger.
2. Choose **Data ops** > **Send a webhook**.
   - If **Send a webhook** is not in the list, the portal's plan does not include it. Stop and tell Claude Code; the loop needs another route.
3. Fill in the settings:

   | Setting | Value |
   |---|---|
   | Method | **POST** |
   | Webhook URL | paste the Table B URL (`CLAY_TABLE_B_WEBHOOK`) |
   | Authentication type | leave the default (Clay does not check it) |
   | Request body | **Customize request body** |

4. Under **Customize request body**, click **Add property** twice. Fill the two rows as shown; the keys must be spelled exactly, lowercase, with an underscore. In the **Property value** box, pick the property from the dropdown (it shows as a token); do not type its name. Typed text is sent as plain text: on 2026-12-03 the first test sent `"email": "Email"` instead of the address, and Table B returned "B0: no company domain".

   | Key | Property value |
   |---|---|
   | `hs_object_id` | **Record ID** |
   | `email` | **Email** |

5. Optional: click **Test action**, pick one Clay outbound contact and click **Test**. This sends a real POST, so it adds a row to Table B (and that row runs paid columns if Auto-run is on). Skip this step if the manual enrolment in "Test and turn on" step 1 is enough.
6. Click **Save**.

## 4. Action 2: Delay until ICP fit is known
1. Click **+** under the webhook.
2. Choose **Delay** > **Delay until event happens**.
3. Event: choose **Property value changed**, then:
   - Pick **Contact properties** > **ICP fit**.
   - Choose **is known**.
4. Maximum wait:
   - Tick **Set a maximum wait time**.
   - Type `10` and choose **Minutes**.
5. Leave HubSpot's own timeout branch on. The delay then splits into two branches:
   - **Event criteria met**: ICP fit was written within 10 minutes. Section 5 goes here.
   - **Event criteria not met**: 10 minutes passed with no ICP fit. Section 9 goes here.
6. Click **Save**.

## 5. Action 3: Branch on ICP fit (under "Event criteria met")
1. Click **+** on the **Event criteria met** branch of the delay.
2. Choose **Branch** > **Based on one property or action outcome** (the "value equals" branch).
3. Property: choose **Contact properties** > **ICP fit**.
4. Add three branches, one per value. Each value must be the exact dropdown option:

   | Branch name | Value |
   |---|---|
   | `Meets criteria` | **Meets criteria** |
   | `Doesn't meet criteria` | **Doesn't meet criteria** |
   | `Needs review` | **Needs review** |

5. If the editor adds a **None met** branch, leave it with no action. It cannot be reached here, because ICP fit is known on this path and has only these three values. The "No fit yet" branch is no longer used: the delay's **Event criteria not met** branch (section 9) replaces it.
6. Click **Save**.

## 6. Branch "Meets criteria" (4 actions, in this order)
### 6a. Set lifecycle stage to MQL (D15)
1. Click **+** on the **Meets criteria** branch.
2. Choose **CRM** > **Edit record** (or **Set property value**).
3. Fill in the settings:

   | Setting | Value |
   |---|---|
   | Property to edit | **Lifecycle stage** |
   | Value | **Marketing Qualified Lead** |

4. Click **Save**.

### 6b. Rotate to owner
1. Click **+** under 6a.
2. Choose **CRM** > **Rotate record to owner**.
3. Fill in the settings:

   | Setting | Value |
   |---|---|
   | Rotate among | **Users** |
   | Users | the one owner in the portal (owner ID 104738324, the only active owner) |
   | Overwrite current owner | **off** (leave the checkbox empty) |

4. Click **Save**.

### 6c. Call task due in 1 business day
1. Click **+** under 6b.
2. Choose **CRM** > **Create task**.
3. Fill in the settings:

   | Setting | Value |
   |---|---|
   | Task title | `Call: Ello ICP fit` and insert the token **Contact: First name**, **Contact: Last name** |
   | Type | **Call** |
   | Priority | leave at the default |
   | Due date | **1 business day** after the task is created |
   | Assign to | **Contact owner** |
   | Associate with | the enrolled contact (on by default; leave it ticked) |
   | Notes | `ICP reason: ` and insert the token **Contact: ICP reason** |

4. Check that business days follow the portal time zone, Africa/Lagos (set under D8).
5. Click **Save**.

### 6d. Internal notification with the ICP reason
1. Click **+** under 6c.
2. Choose **Communications** > **Send internal email notification**.
3. Fill in the settings:

   | Setting | Value |
   |---|---|
   | Send to | **Contact owner** |
   | Subject | `New Ello MQL: ` and insert the token **Contact: Company name** |
   | Body | `ICP fit: Meets criteria. Reason: ` and insert the token **Contact: ICP reason**. On a new line add the contact record link token if the editor offers one |

4. Click **Save**.

## 7. Branch "Doesn't meet criteria"
1. Click **+** on the **Doesn't meet criteria** branch.
2. Choose **CRM** > **Edit record**.
3. Fill in the settings:

   | Setting | Value |
   |---|---|
   | Property to edit | **Lead status** |
   | Value | **Unqualified** |

4. Click **Save**.
5. Add nothing else. Lifecycle stage stays **Lead**.

## 8. Branch "Needs review"
Add no action. The active segment "Needs review" (list 17, filter: ICP fit is any of Needs review) picks the contact up.

## 9. Delay branch "Event criteria not met"
Add no action. A contact here means Table B did not write `icp_fit` within 10 minutes. The Phase 5 check ("Flag any contact where icp_fit is empty") finds it.

## 10. Review and save (leave it OFF)
1. Click **Review and publish**, or the settings check that the editor shows.
2. Check these settings:
   - Contacts enrolled: those matching the trigger.
   - Re-enrollment: off.
3. **Do not turn it on yet.** Close the editor with the workflow **Off**.

## Test and turn on (runbook Phase 5, "You do")
1. **Enroll one test contact by hand:**
   - Open the workflow and click **Enroll** (or **Actions** > **Enroll records**).
   - Choose one Clay outbound contact whose ICP fit is still empty. Do not use one of the 5 Phase 4 contacts: they already have a value, so the delay would pass at once and the branch would read the old value.
2. **Watch Table B:**
   - A new row should appear with HubSpot Record ID and Email filled.
   - It should run to Done?.
   - ICP Fit and the update should be written within 10 minutes.
3. **Check the enrollment history:**
   - The webhook step should say **Success** (HTTP 200).
   - The delay should end on **Event criteria met**, not **Event criteria not met**.
   - The run should end with **Completed workflow** on the expected ICP fit branch.
4. **Ask Claude Code to check the contact** using the Phase 5 check prompt.
5. **Turn the workflow on:**
   - Choose to enroll existing contacts that meet the trigger. Up to 69 contacts will enroll.
   - The 5 test contacts are among them. They will send a second Table B row each, so expect duplicate rows for those 5.

## API check (2026-12-03, portal 149830040)
| Item used | Internal name / value | Found |
|---|---|---|
| Ello lead source | `ello_lead_source`, option `Clay outbound` (label = value) | Yes |
| Lifecycle stage | `lifecyclestage`, options `lead` (Lead), `marketingqualifiedlead` (Marketing Qualified Lead) | Yes |
| ICP fit | `icp_fit` (dropdown select): `Meets criteria`, `Doesn't meet criteria` (ASCII apostrophe U+0027), `Needs review`, label = value | Yes |
| ICP reason | `icp_reason` (single-line text) | Yes |
| Email | `email` | Yes |
| Record ID | `hs_object_id` | Yes |
| Lead status | `hs_lead_status`, option `UNQUALIFIED` (label Unqualified) | Yes |
| Contact owner | `hubspot_owner_id`; 1 owner: ID 104738324, type PERSON, active, linked to a user | Yes |
| Segment "Needs review" | list 17, DYNAMIC, contacts, filter `icp_fit` is any of `Needs review` | Yes |
| Teams | not readable: the service key lacks `settings.users.teams.read`. Not needed: the rotation is among users | n/a |
| The workflow itself | not readable: no workflow scope. Fredrick confirms from the editor | n/a |
