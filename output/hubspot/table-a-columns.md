# Table A to HubSpot: Clay column configuration (Week 3, Phase 3)

Status: DRAFT, 2026-12-03. For Clay table `nigerian-sb-leaders-enriched` (`t_0tph2n9rQy6QeygTg3r`), decision D14 in `context/crm-design.md`.
HubSpot portal 149830040, Clay connection `fredrick-hubspot-gtme`. All actions are from the HubSpot package (not the "enrich-only" versions).

The Clay CLI cannot add columns to a table (it only lists, reads and queries them), so these columns are built by hand in the Clay interface.

## Before you start
- `Send to HubSpot?` already exists (imported checkbox, 69 true). It is true only when the work email is filled, is not a free provider, and its domain equals `Company domain` (checked 2026-12-03: 0 mismatches). No formula column is needed.
- Week 3 writes no hiring fields and no `ello_account_key` (D14).
- Leave table Auto-run off until the one-row test passes.

## Column order
| # | Column name | Clay action | Run only if |
|---|---|---|---|
| 1 | HubSpot Contact Lookup | HubSpot · Look up object | `{{Send to HubSpot?}} === true` |
| 2 | HubSpot Company Lookup | HubSpot · Look up object | `{{Send to HubSpot?}} === true` |
| 3 | HubSpot Create Company | HubSpot · Create object | Send to HubSpot? is true AND column 2 found no company |
| 4 | Company Record ID | Formula | (always) |
| 5 | HubSpot Create Contact | HubSpot · Create object | Send to HubSpot? is true AND column 1 found no contact |
| 6 | HubSpot Associate | HubSpot · Create association | Column 5 returned a contact ID AND `Company Record ID` is filled |

## 1. HubSpot Contact Lookup
| Setting | Value |
|---|---|
| Object type | Contact |
| Fields to filter by | Email |
| Email | `/Work email` |
| Limit | 1 |
| Remove blank values | On |

## 2. HubSpot Company Lookup
| Setting | Value |
|---|---|
| Object type | Company |
| Fields to filter by | Company Domain Name |
| Company Domain Name | `/Company domain` |
| Include subdomains | On (keeps domains such as `codecampus.com.ng` exactly as written) |
| Limit | 1 |
| Remove blank values | On |

## 3. HubSpot Create Company
| HubSpot field (internal name) | Clay value |
|---|---|
| Object type | Company |
| Include subdomains | On |
| Company name (`name`) | `/Current company` |
| Company Domain Name (`domain`) | `/Company domain` |
| LinkedIn Company Page (`linkedin_company_page`) | `/Company LinkedIn URL` |

Leave every other field unmapped. `numberofemployees` is written by Table B. Do not set a lifecycle stage on the company.

Run condition, after the one-row test shows the lookup output: `{{Send to HubSpot?}} === true && !<record ID from column 2>`.

## 4. Company Record ID (formula)
`<record ID from column 2> || <record ID from column 3>`

The company's HubSpot ID, found or created. Used by column 6.

## 5. HubSpot Create Contact
| HubSpot field (internal name) | Clay value |
|---|---|
| Object type | Contact |
| Email (`email`) | `/Work email` |
| First Name (`firstname`) | `/First name` |
| Last Name (`lastname`) | `/Last name` |
| Job Title (`jobtitle`) | `/Title` |
| Company Name (`company`) | `/Current company` |
| Lifecycle Stage (`lifecyclestage`) | Lead (internal value `lead`), typed as a static value |
| Ello lead source (`ello_lead_source`) | Clay outbound, typed as a static value |

Leave `icp_fit`, `icp_reason` and Lead Status unmapped: Table B and Workflow 1 set them.
Turn on "Show only mapped fields" and check that all 7 fields show a value, not "Select an item" (runbook rule 7).

Run condition: `{{Send to HubSpot?}} === true && !<record ID from column 1>`.

## 6. HubSpot Associate
| Setting | Value |
|---|---|
| From Object Type | Contact |
| From object ID | record ID from column 5 |
| To Object Type | Company |
| To object ID | `/Company Record ID` |
| Association type | Contact to company (primary), if Clay offers a choice |

## One-row test (runbook rule 2)
1. Pick one row with `Send to HubSpot?` true. Run columns 1 to 6 on that row only.
2. Open the outputs of columns 1, 2, 3 and 5 and note the field that holds the HubSpot record ID. Put it in the run conditions of columns 3 and 5 and in the formula in column 4.
3. Ask Claude Code: "Find the contact I just sent from Clay by email. Show every property we mapped and its company association."
4. Run the other 68 rows only after that check passes. Clay saying "Object created" does not prove the data arrived (rule 9).
