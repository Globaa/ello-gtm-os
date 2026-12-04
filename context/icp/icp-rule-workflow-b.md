# ICP rule: Workflow B (hiring a customer service or order-taking rep)

Status: DRAFT, 2026-12-03. Not approved. Built only from files in this repo; every value is quoted with its file and line. Nothing here is new: where the files disagree, the conflict is shown, not resolved.

Sources:
- [icp] `context/icp/icp.md` (DRAFT)
- [co] `context/docs/research/company.md` (checked 2026-11-12)
- [sm] `context/icp/signal-matrix.md` (DRAFT)
- [gtm] `context/docs/gtm-system.md` (DRAFT)
- [wfb] `output/campaigns/hiring-customer-service-rep/workflow-spec.md` (COPY-APPROVED 2026-11-17, sources changed 2026-11-25)
- [kb] `knowledge-base/` (checked; holds no Ello-specific ICP values, see "What the files do not say")

## 1. The facts

### Target country
| Fact | Quote | Source |
|---|---|---|
| Nigeria | "with an initial focus on small and growing businesses in Nigeria." | [co] line 82 |
| Outside Nigeria is not a fit | "Businesses outside Nigeria \| Naira-only pricing; Nigeria-only focus stated" | [icp] line 79 |
| Other countries | "Countries outside Nigeria: Not found." | [co] line 85 |
| Workflow B narrows to Lagos | "Geography \| Job location contains "Lagos"" | [wfb] line 22 |
| Lagos is a hypothesis | "City \| Lagos first (hypothesis)" | [icp] line 14 |

### Company size range
| Fact | Quote | Source |
|---|---|---|
| ICP size | "Size \| 1 to 5 people handling customers \| Plan seats: 1, 2, 5 team members" | [icp] line 15 |
| Where 1 to 5 comes from | "Size caveat: "1 to 5 people" comes from plan seat limits [co], not from customer data." | [icp] line 32 |
| Seat limits | Free "1 team member", Starter "2 team members", Growth "5 team members" | [co] lines 68 to 70 |
| Too big | "Teams of more than 5 handling customers, or contact centres \| Top plan has 5 seats; no enterprise plan" | [icp] line 81 |
| Workflow B roles count | "1 to 3 open customer-facing roles" ... "count > 3" excluded | [wfb] lines 24, 36 |
| Workflow B LinkedIn size | "LinkedIn size must be Self-employed, 2-10 or 11-50 (rule to test; 11-50 is looser than the 5-seat top plan, accepted for the test 2026-11-25)" | [wfb] line 24 |
| No size data | "Unmatched: roles count only, `size_unknown` = true" and "No match to the reference list is **not** an exclusion (decided 2026-11-25)." | [wfb] lines 24, 42 |

### Industries to exclude
| Fact | Quote | Source |
|---|---|---|
| Workflow B segments that pass | "Employer classified as S1 retail and social commerce, S2 food and takeout, or S3 salons and beauty" | [wfb] line 23 |
| Excluded industries | "Employers outside S1 to S3 (banks, telcos, fintech, logistics, clinics) \| Not ICP; clinics on hold" | [wfb] line 34 |
| Clinics | "Clinics and appointments \| Ello copy only [cu]; conflicts with the agent passing "sensitive or complex questions" to a person [co] \| Hold" | [icp] line 30 |
| Recruiters and outsourcers | "Recruiters, staffing firms, call centres, outsourcers posting for clients \| Not the buyer" | [wfb] line 32 |
| Competitors | "Viqe Systems (Zana), CherryBrooks (CallAI), Obeks, NativeTalk, PressOne, Salescabal (Bumpa), Fresha" | [wfb] line 37 |
| Other not-a-fit types (not industries) | Unregistered or struck off; customers on feature phones; needs SOC 2 / ISO 27001; mostly sensitive or complex enquiries; "Customers under 16 / youth-focused businesses" | [icp] lines 78 to 84 |

### Hiring signal (Workflow B)
| Fact | Quote | Source |
|---|---|---|
| Mother intent | "A Lagos business posted a job in the last 30 days for someone to answer customers: customer service, customer care, order-taking, sales rep or front desk." | [wfb] line 14 |
| Title rule | Whole words, case-insensitive: `customer (service\|care\|support)\|client service\|\border (taker\|taking\|processing\|officer\|handler)s?\b\|\b(online\|inside\|tele) ?sales\b\|\bsales rep(resentative)?s?\b\|receptionist\|front desk`, "posted ≤ 30 days ago" | [wfb] line 26 |
| Sales rep caveat | "`sales rep` titles continue only if the segment AI column passes." | [wfb] line 26 |
| Why it matters | "Paying NGN 70,000 to 150,000/month for the job Ello's agent does" | [icp] line 50 |

### Registration
| Fact | Quote | Source |
|---|---|---|
| ICP | "Legal status \| CAC-registered" | [icp] line 17 |
| Workflow B v1 | "CAC-registered. **v1: review step, not a hard filter**" ... "`not_found` and `unclear` go to a review view" | [wfb] lines 25, 40 |

## 2. The rule

Apply to one employer (one `account_key`, newest post) from Workflow B's `Job Posts`. Check in order; the first "Doesn't meet" stops the row.

### Doesn't meet criteria (drop)
Any one of these is true:
1. Job location does not contain "Lagos" [wfb] line 22. (Outside Nigeria is also not a fit [icp] line 79.)
2. Title does not match the Section 2 title rule, or the post is more than 30 days old [wfb] line 26.
3. Employer is empty or contains "confidential" [wfb] line 33.
4. Employer name matches `recruit|staffing|outsourc|bpo|human resource|manpower|consult`, or the AI segment is `recruiter` [wfb] line 32.
5. AI segment is `other` or `clinic` (for example banks, telcos, fintech, logistics, clinics) [wfb] line 34.
6. A `sales rep` title whose segment is not S1, S2 or S3 [wfb] line 26.
7. More than 3 open customer-facing roles [wfb] line 36.
8. Matched to the LinkedIn reference list and size is not Self-employed, 2-10 or 11-50 [wfb] line 24.
9. Cleaned employer name or domain is on the competitor list (`exclusions.csv`) [wfb] line 37.

### Needs review (hold; never sent until a person decides)
Nothing above is true, and any one of these is true:
1. AI segment is `unclear` [wfb] line 35. Reviewer may set `segment_override` to `s1_retail`, `s2_food` or `s3_salon` [wfb] line 99.
2. CAC check returns `not_found` or `unclear` [wfb] line 40. Reviewer ticks `cac_override` when registration is confirmed by hand [wfb] line 99.

"Rows a reviewer leaves untouched are never sent." [wfb] line 99

### Meets criteria
All of these are true:
1. Lagos job post, title matches, posted ≤ 30 days ago [wfb] lines 22, 26.
2. Named employer, not a recruiter or outsourcer [wfb] lines 32, 33.
3. Segment is `s1_retail`, `s2_food` or `s3_salon` (AI or `segment_override`) [wfb] lines 23, 87, 99.
4. 1 to 3 open customer-facing roles [wfb] line 24.
5. LinkedIn size is Self-employed, 2-10 or 11-50, **or** there is no reference match (`size_unknown` = true; not an exclusion) [wfb] lines 24, 42.
6. Not a competitor [wfb] line 37.
7. CAC returns `found`, or `cac_override` is ticked [wfb] lines 40, 99.

Out of scope for this rule (sending gates, not ICP): HubSpot suppression [wfb] line 39, hiring-inbox emails [wfb] line 59, the B/C cross-check (`bc_checked`) [wfb] line 163, existing Ello users (not active in v1) [wfb] line 38.

## 3. Where the files disagree
1. **Size.** [icp] says 1 to 5 people handling customers (line 15). [wfb] lets 11-50 employees pass for the test (line 24) and passes businesses with no size data (line 42). [gtm] step 5 uses "followers under 50k as a proxy" (line 113); [wfb] removed the follower check (line 24).
2. **Registration.** [icp] lists unregistered businesses as not a fit (line 78) and [gtm] says "do not contact" (line 116). [wfb] v1 makes a CAC miss a review, not a drop (line 25). The rule above follows [wfb].
3. **Geography.** [icp] and [co] say Nigeria; [wfb] says Lagos only. The rule follows [wfb] and drops other Nigerian cities.
4. **Verticals.** [icp] puts real estate and home services in "Test" (lines 28, 29); [wfb] has no segment for them, so they fall into `other` and are dropped. [gtm] says S4/S5 should be parked in a "later" view, not dropped (line 112).

## 4. What the files do not say
1. **No employee-count range for Ello.** "1 to 5" is a seat limit, not an observed size [icp] line 32. The only employee range in `knowledge-base/` ("Employee Count \| 10-250", `knowledge-base/playbooks/workflow-anatomy.md` line 145) is a generic example ("Every company defines its own ICP. Here's an example:", line 141), not Ello's. Not used.
2. **No full industry exclusion list.** [wfb] gives five examples ("banks, telcos, fintech, logistics, clinics"); any other industry is decided by the AI column returning `other`. No list of LinkedIn industry codes exists.
3. **No customer data.** "Ello has no named customers in any vertical" [icp] line 21. Which verticals convert is an open question [icp] line 87.
4. **Other Nigerian cities.** "Lagos only, or other Nigerian cities?" is open [icp] line 90.
5. **CAC strike-off.** "Strike-off check removed until a source exists" [wfb] line 25. The CAC Claygent is untested [wfb] line 40.
6. **Existing Ello users.** Not excluded until the Ello team sends a sign-up list [wfb] line 38.
7. **Not-a-fit types with no read in Workflow B.** Feature-phone customers, SOC 2 / ISO 27001 needs, mostly sensitive enquiries and under-16 / youth-focused businesses [icp] lines 80 to 84 have no column in [wfb].
8. **Undercounted roles.** The roles count "undercounts businesses that also post elsewhere" [wfb] line 24.
9. **Find Jobs fields.** Company LinkedIn URL and description are "unconfirmed" [wfb] line 70; the W48 work log (2026-11-25 18:42) found neither column in the `Job Posts` table. Without them, the size check and segment read are weaker.
10. **Owner job titles.** "titles: open question (none in research)" `context/icp/personas.md` line 12.
