# Loom script: Ello case study walkthrough (5 minutes)

Status: DRAFT, 5 Dec 2026. Copy of `case-study/loom-script.md` (the brief's Task 4 file); edit that one and copy it here. Replaces the earlier 640-word draft that was in this file.
Follows the order of the case study page: https://claude.ai/artifact/Ea7C7Jsig8dkZeq4PTiLix
Counts were read from Clay and HubSpot on 5 Dec 2026; the Sheet was counted on 4 Dec 2026. Say the date once, in the stat tiles beat.

Pace: about 150 words a minute. Each beat lists what is on screen and the words to say. Times are cumulative.

## Before you record (privacy checklist)

- Use a browser profile with no other tabs, bookmarks bar hidden, notifications off.
- n8n: show the executions list and the node canvas. Open the output panel only on a test row, never on a real lead. Names and emails sit in the item data.
- HubSpot: on Workflow 2, keep the enrollment history closed or show only the test contact. Do not open the Contacts list.
- Clay: never open the HTTP API column settings. The n8n webhook URL is visible there.
- Do not trigger any sequencer or send any email.
- Zoom the browser to 110 to 125% so text reads in the Loom player.

## 0:00 to 0:25 · Hook: the timing insight

Screen: case study page, hero section.

> A business that posts a customer service job has just budgeted for the work Ello's agent does. In Lagos that rep costs about seventy to a hundred and fifty thousand naira a month, from Jobberman listings. Ello's Starter plan is fifteen thousand. So I built an outbound system that finds those businesses, checks them against Ello's ICP before spending on data, and routes every lead with a reason attached.

## 0:25 to 0:45 · Stat tiles and what is not done

Screen: scroll to the four tiles and the dated line.

> As of the fifth of December: 67 of 69 leads were rejected by the checks before anyone spent sales time on them. One passed, only with a manual override. 353 records pulled, 109 work emails. To be clear up front: no emails have been sent, so there are no reply or meeting numbers yet.

## 0:45 to 1:05 · Problem

Screen: Problem section.

> Ello sells to Nigerian small businesses, Lagos first. GSMA found over half of surveyed Nigerian e-commerce small businesses sell only through Facebook, Instagram and WhatsApp. So few have a website or a work email, and Ello's terms say every business is verified before it goes live. A lead that isn't CAC registered isn't a lead.

## 1:05 to 1:30 · ICP and signal

Screen: ICP and signal section, then the signal matrix table.

> I scored three signals. Instagram vendors who take orders by DM scored highest on paper, twelve of twelve, but Instagram gives you handles, not contact details. Lagos businesses hiring a customer service rep scored ten, and company contacts were far easier to source, so I built that one first. The third, Nigerian business leaders who hired for a customer service role in the last six months, came in Week 3. I'll show why.

## 1:30 to 2:30 · System: the Miro board (60 seconds)

Screen: open https://miro.com/app/board/uXjVEGWf3h0=/ and pan row by row. Point at each box as you name it.

> This is the system as built, with live counts on every box. Purple is a step, yellow diamonds are decisions, white boxes are leads dropped, held or not built.
>
> Row one: the Context OS in Claude Code and GitHub feeds the signal. 103 job posts, from Clay Find Jobs and a Jobberman import. 55 pass free checks, 42 businesses. Then the diamond: work email? Zero of 42. So signal one is parked, and I switched to 250 business leaders. 109 had a work email, 69 matched their company's domain.
>
> Row two: those 69 go into HubSpot, and a HubSpot workflow sends each one to Clay for the ICP checks. Free checks first: domain, recruiter, competitor list. Paid checks only on rows that can still pass. Registration last. 67 don't meet, one meets, one has no result.
>
> Row three: HubSpot workflows for MQL and deal, then Clay sends a fit score to n8n, which routes hot, other or review into a Sheet. The sequence at the end is approved but not built. And the loop back: results update the Context OS for the next run.

## 2:30 to 3:25 · Build and the live run

Screen: case study page, Build cards and screenshots (5 seconds), then switch to n8n.

> Every card on the page matches a box on the board. Here's it running.

Screen: n8n, workflow "clay-to-sheet", Executions tab. Show the list of 4 Dec runs, open one test execution, click through the nodes.

> These are the executions from the fourth of December. Each one is a row from Clay: the webhook receives it, Score and route reads the fit score, seventy or more is hot, forty to sixty-nine goes to review, below forty is other, and anything missing goes to review with the reason. Then it logs to the Leads tab and routes.

Backup if n8n will not load: HubSpot, Automation, Workflow 2 "Ello SQL to deal". Show the branches.

> If a lead is set to SQL, HubSpot creates a deal at Discovery held and prices it from company size: one to ten staff is Starter at a hundred and eighty thousand naira a year.

## 3:25 to 3:45 · Decisions

Screen: Decisions table.

> Every rule has a cost written next to it. Free checks before paid ones, so a row that fails the domain check costs zero credits. And never guess: a missing domain or an unclear registration goes to review, because a wrong "meets" sends a sales call to the wrong business.

## 3:45 to 4:10 · Results

Screen: Results section, the two funnels.

> The system works. The lists were the wrong businesses. Of 69 real leaders, 67 failed the ICP, 49 of them because they weren't retail, food or salons. On the hiring side, one of 42 businesses was even in a target segment. That's the real finding: job boards skew to large employers and recruiters, so the source matters more than the signal.

## 4:10 to 4:30 · What broke

Screen: What broke table, then the "fit_score is blank" screenshot.

> The biggest lesson is on cost. I paid to enrich all 250 leaders before the free checks ran, and 67 of 69 then failed. Next run, the domain and segment checks go first. Two bugs are still open: Clay won't send a row with a blank field, and 68 rows left Clay but 64 reached the Sheet.

## 4:30 to 5:00 · Next, and the fit

Screen: Next list.

> Next: checks before enrichment, find those lost rows and rate-limit the Clay column, send "missing" instead of a blank, settle the registration check, re-run the hiring signal on a source with owner contacts and written approval, add failure alerts, then pick a sequencer and send the three approved emails.
>
> [FIT LINE: one sentence on why this build fits the Remote.com GTM Product Specialist role. Draft: "This is the work I want to do as a GTM Product Specialist: turn a go-to-market idea into a system in the CRM and automation tools, measure it honestly, and say plainly what didn't work." Check it against the job post before recording.]

## Word count

About 820 spoken words, about 5.5 minutes at 150 words a minute. If you run long, trim the Problem beat to its first and last sentences.
