# Phase 8 reports: "Ello · Week 3" dashboard spec

Status: BUILT, 2026-12-04: dashboard "Ello · Week 3" with 4 reports (the 3 below plus "Clay leads that reached MQL"), numbers checked against the API. Source: `week3-clay-hubspot-loop-runbook.md` Phase 8. HubSpot portal 149830040.
Built by hand in the custom report builder: the service key cannot create reports or dashboards. Claude Code checks the numbers through the API after you build them (see "Expected numbers").

Dropdown text is written as HubSpot shows it at the time of writing. If a label differs slightly, pick the option with the same meaning and note it here.

## Test contacts: keep or filter out
3 Clay outbound contacts are hand-made test contacts, not real leads: 944407155947, 944408631524, 945996451037. The only MQL, the only Opportunity, the only Needs review and the only deal all come from them.
- **Recommended:** build each contact report **with** them (so the reports show every result the loop can produce), and say so in the report name or description. Do not add a filter on record ID: it would have to be kept up to date by hand.
- Without them, the 69 real leads are 67 Doesn't meet criteria and 2 with no ICP fit; 0 MQL, 0 deals.

## Before you start
- The dashboard is new: **Reporting** > **Dashboards** > **Create dashboard** > **From scratch**. Name it `Ello · Week 3`.
- Build each report from **Reporting** > **Reports** > **Create report** > **Custom report builder**, then **Add to dashboard** > `Ello · Week 3` when you save it.

## Report 1: Clay leads by ICP fit
Question: does the rule let the right people through?

1. Data sources: primary **Contacts**. Click **Next**.
2. Chart type: **Bar** (vertical).
3. Filters (**Filters** tab):
   - **Ello lead source** is any of **Clay outbound**.
4. Chart setup:

   | Setting | Value |
   |---|---|
   | X-axis | **ICP fit** |
   | Y-axis | **Count of Contacts** |
   | Include empty values | **On** (so the contacts with no ICP fit show as "(No value)") |

5. Name: `Clay leads by ICP fit`. Description: `Clay outbound contacts by icp_fit. Includes 3 test contacts.`
6. Click **Save report** > **Add to dashboard** > `Ello · Week 3`.

## Report 2: Clay leads by lifecycle stage
Question: how many became MQLs?

1. Data sources: primary **Contacts**. Click **Next**.
2. Chart type: **Bar** (vertical).
3. Filters: **Ello lead source** is any of **Clay outbound**.
4. Chart setup:

   | Setting | Value |
   |---|---|
   | X-axis | **Lifecycle stage** |
   | Y-axis | **Count of Contacts** |

5. Optional: sort the X-axis in stage order (Lead, Marketing Qualified Lead, Sales Qualified Lead, Opportunity, Customer) if the editor offers it.
6. Name: `Clay leads by lifecycle stage`. Description: `Clay outbound contacts by lifecycle stage. Includes 3 test contacts.`
7. Click **Save report** > **Add to dashboard** > `Ello · Week 3`.

## Report 3: Deals in the Ello pipeline by stage, with Amount
Question: what is in the pipeline, and where?

1. Data sources: primary **Deals**. Click **Next**.
2. Chart type: **Table** (shows count and amount side by side). A bar chart of Sum of Amount by Deal stage is fine instead.
3. Filters: **Pipeline** is any of **Ello**.
4. Chart setup:

   | Setting | Value |
   |---|---|
   | Rows | **Deal stage** |
   | Columns / values | **Count of Deals**, **Sum of Amount** |

5. Check the amount shows in naira (₦). The company currency is NGN; if the report shows another currency, check the report's currency setting.
6. Name: `Ello pipeline by stage`. Description: `Deals in the Ello pipeline by stage, count and amount (NGN).`
7. Click **Save report** > **Add to dashboard** > `Ello · Week 3`.

## Report 4 (added by Fredrick): Clay leads that reached MQL
Question: how many Clay leads ever became MQLs, even if they have since moved on?

Built by Fredrick as a gauge with 3 filters (the filters are not readable through the API). The count must come from **Date entered "Marketing Qualified Lead (Lifecycle Stage Pipeline)"** (`hs_v2_date_entered_marketingqualifiedlead`) is known. Do not use **Became a Marketing Qualified Lead date** (`hs_lifecyclestage_marketingqualifiedlead_date`): on 2026-12-04 it was empty on the one contact that was an MQL, so a report built on it shows 0.

## Expected numbers (checked 2026-12-04 16:20 UTC against Fredrick's dashboard)
| Report | Dashboard (Fredrick's screenshot) | HubSpot API | Match |
|---|---|---|---|
| 1. Clay leads by ICP fit | (No value) 2, Meets criteria 1, Doesn't meet criteria 68, Needs review 1 | 72 Clay outbound contacts: Doesn't meet criteria 68, (No value) 2, Meets criteria 1, Needs review 1 | Yes |
| 2. Clay leads by lifecycle stage | Lead 71, Opportunity 1 | Lead 71, Opportunity 1 | Yes |
| 4. Clay leads that reached MQL | 1 | 1 contact with a Date entered MQL (944408631524, 2026-12-04 10:00:52 UTC) | Yes |
| 3. Ello pipeline by stage | Discovery held (Ello): 1 deal, 180,000 | 1 deal, stage 6574369990 Discovery held, sum of amount 180000 | Yes |

All the positive results (Meets, Needs review, MQL, Opportunity, the deal) come from the 3 test contacts (944407155947, 944408631524, 945996451037). The 69 real leads: 67 Doesn't meet criteria, 2 with no ICP fit, 0 MQL, 0 deals.

If a report differs later, ask Claude Code to check it again: new contacts may have arrived since.

## Done when (runbook)
The three reports are saved on the `Ello · Week 3` dashboard and each answers its question.
