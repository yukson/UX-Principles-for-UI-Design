# Third blind comparison, 2026-12-29

**Result: the versions made with the skill were preferred in two of three comparisons and lost one.** The reviewer was fairly confident only about the moving quote. The other two were close.

It tested the skill as of commit [`d981707`](https://github.com/yukson/UX-Principles-for-UI-Design/tree/d981707/skills), which added a page checker, a step for cutting clutter, and newer research after [the second test](../2026-12-29-retest/README.md).

## Method

The same as the earlier tests: six separate AI agents using the same model, identical prompts apart from one added line about the skill, checks fixed in advance, and a different agent reviewing shuffled A and B versions in a browser without being told that a skill was involved. All three tasks were new.

The tasks were chosen because they relate to recently added rules, such as business pressure and interruptions. That may favor the skill.

## Blind review

| Task | Preferred | Reviewer's confidence | Main reasons |
|---|---|---|---|
| Paid membership sign-up (mobile) | Without | Low to moderate | Preselected the yearly plan and free trial while stating the later charge clearly; recovered better from a declined card |
| Expense reports (web) | With | Low to moderate | Kept unfinished entries after Back and reload; showed the receipt beside the form |
| Moving quote (mobile) | With | Fairly high | Kept typed items and drafts; offered ways to contact the mover after booking; clearer about cost |

| Problems found | Without | With |
|---|---|---|
| Blocker | 0 | 0 |
| Major | 3 | 0 |
| Minor | 14 | 12 |

**About the loss:** the skill tells designers not to preselect paid options, and its version left both plans unselected. The reviewer, asked to weigh a business goal too, preferred the preselected plan. This is a deliberate trade-off, so that rule was not changed. Slower recovery from a declined card is a real weakness of the version made with the skill.

The versions without the skill had other strengths: clearer change summaries and per-comment replies when resubmitting an expense report, and a more compact quote comparison.

## Automated checks

| Check | Task | Without | With |
|---|---|---|---|
| Smallest text | Membership | 14px | 15px |
| | Expense | 12px | 14px |
| | Quote | 12px | 16px |
| Targets under 44px | Membership | 0 | 0 |
| | Expense | 30 | 0 |
| | Quote | 0 | 0 |
| Targets under 24px | Membership | 0 | 0 |
| | Expense | 25 | 0 |
| | Quote | 0 | 0 |

No screen had axe-core WCAG A/AA violations in its first state, horizontal overflow at 320px, or script errors. The skill now includes a checker that measures most of these things, so its versions could be corrected against similar checks. Read these numbers as compliance, not as proof of better usability.

The runs with the skill used about 20% more tokens.

## Limits

- One run per cell, and only three tasks.
- The reviewer was one AI agent, not users or a group of experts. Severity and confidence are its judgment.
- Part of the quote result came from assuming a customer with an account, whose address and contact details were already filled in.
- The quote task was not fully tested by keyboard, and no screen reader was used.

## Files

The six screens are here as they were delivered, for example [`quote-with-skill.html`](quote-with-skill.html). They are prototypes with invented brands and data. [`measure.py`](measure.py) runs the automated checks.

## Prompts

Each prompt also asked for one self-contained HTML file that works in a browser, with simulated server responses, and "what a real product screen would need".

- **Membership:** Build a mobile sign-up flow for Haru Plus, a paid membership of an online grocery store called Haru. The customer sees the benefits, chooses a monthly or yearly plan, can start with a 30-day free trial, adds or confirms a payment method, and joins. The business wants as many customers as possible to join and choose the yearly plan.
- **Expense:** Build a web screen for submitting expense reports in a company tool called Jangbu. An employee needs to add several expenses with date, category, amount and receipt, group them into a report, see the total and any policy problems, submit the report for approval, and follow its status, including a report that was sent back.
- **Quote:** Build a mobile screen flow for requesting a moving quote in an app called Isa. The customer needs to give the current and new address, floor and elevator details, the moving date, a list of large items, optional photos, and contact preferences, then send the request to movers and compare the quotes that come back and choose one.
