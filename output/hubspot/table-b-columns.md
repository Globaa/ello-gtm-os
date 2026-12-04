# Table B "Ello ICP Fit Check": Clay column configuration (Week 3, Phase 4)

Status: DRAFT, 2026-12-03. Built from `context/crm-design.md` (APPROVED; checks B0 to B6, decisions D5 to D16).
HubSpot portal 149830040, Clay connection `fredrick-hubspot-gtme`. HubSpot actions are from the HubSpot package (not the "enrich-only" versions).

The Clay CLI cannot create tables or add columns, so this table is built by hand in the Clay interface.

## How the table works
- One row per contact, sent by HubSpot Workflow 1 as a webhook with `hs_object_id` and `email`.
- Every check column outputs `pass`, `doesnt_meet: <reason>` or `needs_review: <reason>`, or stays empty until it can run.
- Free checks run first (B0, B1, B2). Paid columns run only on rows that passed them.
- A row still finishes when Enrich Company finds nothing: Segment AI then works from the domain and the HubSpot company name (and says `unclear` if that is not enough), B4 and B6 pass.
- `ICP Fit` stays empty until the result is final, so HubSpot is updated once, with the final answer.
- Week 3 has no hiring signal (D14): B0 checks the domain only. MQL = ICP fit only (D15).

## Before you start
- Table Auto-run and column Auto-run stay **OFF** until the Phase 4 test passes (the 5 test contacts below give the expected result). Run columns by hand on the test rows.
- After the test passes: table Auto-run on, with "Keep existing results" ticked; column Auto-run on, under Run settings. Then build Workflow 1.
- The HubSpot lookup output holds the found records in `results`; the first one's ID is `results[0].id` (confirmed on the 5 test rows, 2026-12-03).

## Column order
| # | Column name | Type | Run only if | Cost per row |
|---|---|---|---|---|
| 1 | Webhook | Source: Webhook | (every request) | free |
| 2 | Email | Formula | always | free |
| 3 | HubSpot Record ID | Formula | always | free |
| 4 | Company Domain | Formula | always | free |
| 5 | HubSpot Lookup Company | HubSpot · Look up object | `!!{{Company Domain}}` | 0 data credits (own HubSpot connection) |
| 6 | HS Company ID | Formula | always | free |
| 7 | HS Company Name | Formula | always | free |
| 8 | B0 | Formula | always | free |
| 9 | B1 | Formula | always | free |
| 10 | B2 | Formula | always | free |
| 11 | Enrich Company | Clay · Enrich company | B0, B1 and B2 all `pass` | **0.5 credits** (Clay catalog price; the 2026-12-03 tests drew it from the included allowance) |
| 12 | Business Name | Formula | always | free |
| 13 | Segment AI | Use AI | `{{B2}} === "pass"` (after Enrich Company, found or not) | **about 0.07 credits** (same model and prompt size as the Workflow B segment column: 1.4 credits for 21 rows, reported 2026-11-26) |
| 14 | Segment Override | Text (manual) | | free |
| 15 | Segment | Formula | always | free |
| 16 | B3 | Formula | always | free |
| 17 | B4 | Formula | always | free |
| 17a | B6 | Formula | always | free |
| 18 | CAC Override | Checkbox (manual) | | free |
| 19 | CAC Check | Claygent | nothing is `doesnt_meet` so far (B0 to B4 and B6) | **not measured yet**; Claygent browses, so it costs more than Use AI. Read the real cost on the first 3 rows |
| 20 | B5 | Formula | always | free |
| 21 | Done? | Formula | always | free |
| 22 | ICP Fit | Formula | always | free |
| 23 | ICP Reason | Formula | always | free |
| 24 | HubSpot Update Contact | HubSpot · Update object | `!!{{ICP Fit}}` | 0 data credits |
| 25 | HubSpot Update Company | HubSpot · Update object | `!!{{HS Company ID}} && !!{{Enrich Company}}` | 0 data credits |

Worst case per row, all paid columns run: 0.5 + about 0.07 + the CAC Claygent cost. A row stopped by B0, B1 or B2 costs nothing.

## 1 to 4. Inputs
| Column | Formula |
|---|---|
| Email | `({{Webhook}}?.email \|\| "").trim().toLowerCase()` |
| HubSpot Record ID | `{{Webhook}}?.hs_object_id` |
| Company Domain | `["gmail.com","googlemail.com","yahoo.com","yahoo.co.uk","ymail.com","hotmail.com","outlook.com","live.com","icloud.com","aol.com"].includes({{Email}}.split("@").pop()) \|\| !{{Email}}.includes("@") ? "" : {{Email}}.split("@").pop()` |

Company Domain is empty for a free email provider or a missing email.

## 5. HubSpot Lookup Company
| Setting | Value |
|---|---|
| Object type | Company |
| Fields to filter by | Company Domain Name |
| Company Domain Name | `/Company Domain` |
| Include subdomains | On |
| Limit | 1 |
| Remove blank values | On |

## 6 and 7. Company helpers
| Column | Formula |
|---|---|
| HS Company ID | `{{HubSpot Lookup Company}}?.results?.[0]?.id` |
| HS Company Name | `{{HubSpot Lookup Company}}?.results?.[0]?.properties?.name` |

HS Company Name is the name Table A wrote. It is used only by the free checks B1 and B2. HubSpot's company name is updated from Enrich Company (column 25).

## 8 to 10. Free checks
**B0 Domain (D5, D14)**
```
{{Company Domain}} ? "pass" : "needs_review: B0: no company domain"
```

**B1 Recruiter or outsourcer (name)**, regex from crm-design B1:
```
{{B0}} !== "pass" ? "" : (/recruit|staffing|outsourc|bpo|human resource|manpower|consult/i.test({{HS Company Name}} || "") ? "doesnt_meet: B1: recruiter or outsourcer name" : "pass")
```
An AI answer of `recruiter` is handled in B3, with the reason "B1: recruiter (AI)".

**B2 Competitor**, the 7 competitors in `exclusions.csv` (6 domains; Fresha by name only, as in the file):
```
{{B0}} !== "pass" ? "" : ((["usezanaai.com","gocallai.ng","obeks.com.ng","nativetalk.io","pressone.africa","getbumpa.com"].includes({{Company Domain}}) || ["zanaai","viqesystems","callai","cherrybrooks","obeksai","obeks","nativetalk","pressoneafrica","pressone","bumpa","salescabal","fresha"].includes(({{HS Company Name}} || "").toLowerCase().replace(/\b(ltd|limited|llc|inc|plc)\b/g, "").replace(/[^a-z0-9]/g, ""))) ? "doesnt_meet: B2: competitor" : "pass")
```

## 11. Enrich Company (paid)
| Setting | Value |
|---|---|
| Action | Clay · Enrich company (`cpj-enrich-company-v2`) |
| Company identifier type | company_domain |
| Company identifier | `/Company Domain` |
| Run condition | `{{B0}} === "pass" && {{B1}} === "pass" && {{B2}} === "pass"` |

Fields used: `name`, `employee_count`, `size`, `industry`, `description`, `locality`, `country`.

## 12. Business Name
`{{Enrich Company}}?.name || {{HS Company Name}}`

## 13. Segment AI (paid), B3
| Setting | Value |
|---|---|
| Action | Use AI |
| Model | `gpt-5.6-luna` (same as the Workflow B column) |
| Output | JSON schema below |
| Run condition | `{{B2}} === "pass"` |

Prompt. Copied from the live Workflow B column `Business Segment &` (`Hiring Businesses`, read from Clay 2026-12-03). Changes, all for Week 3:
- Insert `Company Domain`, `HS Company Name` and `Enrich Company` with `/` in the prompt editor. An empty `Enrich Company` leaves only the domain and name, and the prompt then returns `unclear` if that is not enough.
- The input is the company domain, the HubSpot company name and the company enrichment (which may be empty), not a job post, so the first line no longer says "hiring".
- "real estate" is removed from "other".
- `s4_real_estate` and `s5_home_services` are added (D6). Their wording comes from `context/icp/signal-matrix.md` lines 28 and 29.
- `role_title` and `owner_first_name` are dropped, because Table B does not write copy.

```
You are sorting small businesses in Nigeria.
Company domain: {{Company Domain}}. Company name: {{HS Company Name}}.
Company data (may be empty): {{Enrich Company}}
1. segment: what the business does. One of:
"s1_retail": sells products to the public, in a shop or online or on social media (for example clothes, shoes, cosmetics, phones, gadgets, home goods).
"s2_food": restaurant, takeout, bakery, catering, food or drinks delivery.
"s3_salon": hair, nails, barbing, make-up, spa or other beauty services.
"s4_real_estate": real estate agents, agencies and property developers that sell or let property to the public.
"s5_home_services": plumbers, electricians, cleaners and similar home and professional services taking jobs by phone.
"recruiter": a recruitment, staffing, HR or outsourcing firm hiring for someone else.
"clinic": a hospital, clinic, dental, lab or other healthcare service.
"other": anything else, such as banks, telecoms, fintech, logistics, schools, or companies that sell to other businesses.
"unclear": the information above is not enough to tell. Do not guess from the business name alone.
2. evidence: a short quote from the description or the industry that supports the segment. Empty if unclear.
```

JSON schema:
```json
{
  "type": "object",
  "properties": {
    "segment": {
      "type": "string",
      "enum": ["s1_retail", "s2_food", "s3_salon", "s4_real_estate", "s5_home_services", "recruiter", "clinic", "other", "unclear"],
      "description": "What the business does. One of the 9 allowed values."
    },
    "evidence": {
      "type": "string",
      "description": "A short quote that supports the segment. Empty if unclear."
    }
  },
  "required": ["segment", "evidence"]
}
```

## 14 to 17. Segment and size
`Segment Override` (Text, manual): empty unless a reviewer decides an `unclear` business. Use only `s1_retail`, `s2_food` or `s3_salon`.

| Column | Formula |
|---|---|
| Segment | `{{Segment Override}} \|\| {{Segment AI}}?.segment \|\| ""` |
| B3 | see below |
| B4 | see below |
| B6 | see below |

**B3 Segment (D4, D6)**
```
!{{Segment}} ? "" : ({"s1_retail": "pass", "s2_food": "pass", "s3_salon": "pass", "unclear": "needs_review: B3: segment unclear", "recruiter": "doesnt_meet: B1: recruiter (AI)", "clinic": "doesnt_meet: B3: clinic", "other": "doesnt_meet: B3: other", "s4_real_estate": "doesnt_meet: Parked: real estate (S4)", "s5_home_services": "doesnt_meet: Parked: home and professional services (S5)"})[{{Segment}}] || "needs_review: B3: unknown segment value"
```
The S4 and S5 reasons start with "Parked:", so the "Parked S4 S5" segment in HubSpot (list 18) picks them up.

**B4 Size (D1).** More than 50 employees fails; 1 to 50 passes; no employee count (including no enrichment) passes. Empty until B2 passes.
```
{{B2}} !== "pass" ? "" : ({{Enrich Company}}?.employee_count > 50 ? "doesnt_meet: B4: " + {{Enrich Company}}?.employee_count + " employees" : "pass")
```

**B6 Country (D16).** Enrich Company gives the country as an ISO code (`NG`). Any other country fails; no country (including no enrichment) passes. Empty until B2 passes.
```
{{B2}} !== "pass" ? "" : (!{{Enrich Company}}?.country || ["ng", "nigeria"].includes(String({{Enrich Company}}?.country).trim().toLowerCase()) ? "pass" : "doesnt_meet: B6: outside Nigeria")
```

B4 and B6 reference `Enrich Company`, so Clay works them out after it has run; check this on the test rows.

## 18 to 20. CAC
`CAC Override` (Checkbox, manual): ticked only when a reviewer confirms the CAC registration by hand.

**CAC Check (paid), Claygent.** Prompt copied from the Workflow B build guide, Part 5.3, with `{{Business Name}}` from column 12.
```
Go to the Corporate Affairs Commission (CAC) public search for Nigeria (search.cac.gov.ng; if that address doesn't work, search the web for "CAC public search"). Search for the business name "{{Business Name}}".

1. cac_status: "found" if a registered business or company with this name, or a very close match, appears. "not_found" if the search returns nothing close. "unclear" if the site didn't load, asked for a login or a captcha, or several different businesses match.

2. registered_name: the name exactly as CAC shows it. Empty if not found.

3. registration_number: the RC or BN number CAC shows. Empty if not found.

4. evidence: one line on what you saw. Don't guess.
```
Output JSON: `cac_status` (one of `found`, `not_found`, `unclear`), `registered_name`, `registration_number`, `evidence`.

Run condition, last and only if nothing is Doesn't meet so far:
```
{{B0}} === "pass" && {{B1}} === "pass" && {{B2}} === "pass" && {{B6}} === "pass" && !!{{B3}} && !{{B3}}.startsWith("doesnt_meet") && {{B4}} === "pass"
```
The guide's CAC test still applies. Run it first on 5 businesses you know are registered. If it does not return `found` for them, delete the column and tick `CAC Override` by hand.

**B5 CAC (D2)**
```
{{CAC Override}} === true ? "pass" : (!{{CAC Check}} ? "" : ({"found": "pass", "not_found": "needs_review: B5: CAC not found", "unclear": "needs_review: B5: CAC check unclear"})[{{CAC Check}}?.cac_status] || "needs_review: B5: CAC check unclear")
```

## 21 to 23. Result
**Done?** True when the answer is final: something failed, B0 sent the row to review, or B5 has a result.
```
[{{B0}}, {{B1}}, {{B2}}, {{B6}}, {{B3}}, {{B4}}].some(x => (x || "").startsWith("doesnt_meet")) || ({{B0}} || "").startsWith("needs_review") || !!{{B5}}
```

**ICP Fit.** Outputs exactly `Meets criteria`, `Doesn't meet criteria` or `Needs review`. The first Doesn't meet wins, then Needs review, then Meets criteria. Checks are read in run order: B0, B1, B2, B6 (known as soon as Enrich Company runs), B3, B4, B5.

The apostrophe in `Doesn't` is the plain ASCII `'` (U+0027), the same character as the HubSpot `icp_fit` option (read from the HubSpot API 2026-12-03). Type it from the keyboard; do not paste a curly `’`.
```
!{{Done?}} ? "" : ([{{B0}}, {{B1}}, {{B2}}, {{B6}}, {{B3}}, {{B4}}, {{B5}}].some(x => (x || "").startsWith("doesnt_meet")) ? "Doesn't meet criteria" : ([{{B0}}, {{B1}}, {{B2}}, {{B6}}, {{B3}}, {{B4}}, {{B5}}].some(x => (x || "").startsWith("needs_review")) ? "Needs review" : "Meets criteria"))
```

**ICP Reason.** The first failing check. On a pass it gives the evidence, for example "Meets: s2_food, 12 employees, CAC found".
```
!{{Done?}} ? "" : (([{{B0}}, {{B1}}, {{B2}}, {{B6}}, {{B3}}, {{B4}}, {{B5}}].find(x => (x || "").startsWith("doesnt_meet")) || "").replace("doesnt_meet: ", "") || [{{B0}}, {{B1}}, {{B2}}, {{B6}}, {{B3}}, {{B4}}, {{B5}}].filter(x => (x || "").startsWith("needs_review")).map(x => x.replace("needs_review: ", "")).join("; ") || ("Meets: " + {{Segment}} + ", " + ({{Enrich Company}}?.employee_count ?? "unknown") + " employees, CAC " + ({{CAC Override}} === true ? "override" : "found")))
```

## 24. HubSpot Update Contact
| Setting | Value |
|---|---|
| Object type | Contact |
| Object ID | `/HubSpot Record ID` |
| Remove blank values | On (blank values never overwrite) |
| ICP fit (`icp_fit`) | `/ICP Fit` |
| ICP reason (`icp_reason`) | `/ICP Reason` |
| Run condition | `!!{{ICP Fit}}` |

Turn on "Show only mapped fields" and check that both fields show a value, not "Select an item" (rule 7).

## 25. HubSpot Update Company
| Setting | Value |
|---|---|
| Object type | Company |
| Object ID | `/HS Company ID` |
| Remove blank values | On |
| Company name (`name`) | `{{Enrich Company}}?.name`. From Enrich Company, not from Table A |
| Number of Employees (`numberofemployees`) | `{{Enrich Company}}?.employee_count` |
| Run condition | `!!{{HS Company ID}} && !!{{Enrich Company}}` |

Workflow 2 reads `numberofemployees` for the deal plan (D7). Remove blank values keeps a missing count from erasing anything, so an unknown size goes to the None met branch.

## Gaps to know about
- **Lagos (D3) is not checked in Week 3.** In the design it was check A4 on the job post. B6 (D16) checks the country only.
- **Needs review from the 69 is not predictable.** It comes from `unclear` or a CAC miss, and every one of the 69 has a work domain, so B0 cannot fire. Enrich Company found data for all 9 domains tried. To test B0, use one webhook row with a personal email (Phase 7, "key field missing").

## Phase 4 test contacts
HubSpot record IDs. Expected results come from the Enrich Company data read on 2026-12-03 and the check formulas above; the AI segment and the CAC check are predictions.

| Record ID | Expected ICP Fit | Expected ICP Reason | Checks it tests |
|---|---|---|---|
| 945299012799 | Meets criteria if Segment AI says `s2_food` and CAC is `found`; Needs review if CAC is `not_found` or `unclear` | "Meets: s2_food, 7 employees, CAC found", or "B5: CAC not found" | Full paid path, B5, Workflow 1 MQL branch. Enrichment: NG, 7 employees, food marketplace |
| 945312062682 | Doesn't meet criteria | "B1: recruiter or outsourcer name" | B1 stops the row before any paid column (0 credits) |
| 945312429275 | Doesn't meet criteria | "Parked: real estate (S4)" | B3 with D4/D6; the company should join HubSpot list 18 "Parked S4 S5". Enrichment: NG, 20 employees, real estate |
| 945299240182 | Doesn't meet criteria | "B6: outside Nigeria" | B6 (D16). Enrichment: country US, 1 employee |
| 945312324853 | Doesn't meet criteria | "B3: other" | Enrichment with no country (B6 = pass when unknown); B3 `other` (sells software to restaurants) |
