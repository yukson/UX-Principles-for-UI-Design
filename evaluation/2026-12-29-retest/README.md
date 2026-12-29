# Blind comparison after the revision, 2026-12-29

**Result: the versions made with the revised skill were preferred in all three comparisons, one of them narrowly.** This is encouraging, not proof. With no real effect, three wins out of three would still happen one time in eight.

It tested the skill as of commit [`72a8e44`](https://github.com/yukson/UX-Principles-for-UI-Design/tree/72a8e44/skills), which added the task-flow step after [the first test](../2026-12-29/README.md) went against the skill.

## Method

The same as the first test: six separate AI agents using the same model, identical prompts apart from one added line about the skill, checks fixed in advance, and a different agent reviewing shuffled A and B versions in a browser without being told that a skill was involved. All three tasks were new, so that the skill was not tested on the screens it had been revised from.

## Blind review

| Task | Preferred | Reviewer's confidence | Main reasons |
|---|---|---|---|
| Clinic booking (mobile) | With | Moderate | Kept unfinished bookings; a cancelled slot could be restored for 10 minutes; offered the closest times when a slot was taken |
| Second-hand listing (mobile) | With | Low, near tie | A published listing could be edited or removed; showed what was still missing before publishing |
| Team schedule (web) | With | Moderate to high | Marked conflicts on the calendar; delayed emails so that an undo sent none; cancelled events could be restored |

| Problems found | Without | With |
|---|---|---|
| Blocker | 0 | 0 |
| Major | 4 | 0 |
| Minor | 10 | 9 |

The versions without the skill had strengths too: booking for a family member and a four-week calendar, a shorter and better-looking listing form that checked the price sooner, and a cleaner schedule. The reviewer noted that managing a published listing went beyond the literal brief.

## Automated checks

| Check | Task | Without | With |
|---|---|---|---|
| Smallest text | Booking | 14px | 14px |
| | Listing | 14px | 12.5px |
| | Schedule | 10.5px | 12px |
| Targets under 44px | Booking | 0 | 0 |
| | Listing | 0 | 0 |
| | Schedule | 21 | 22 |
| axe-core WCAG A/AA violations (places) | Booking | 0 | 0 |
| | Listing | 0 | 0 |
| | Schedule | 1 rule (18) | 1 rule (15) |

No screen had horizontal overflow at 320px, script errors, or targets under 24px. These checks cover the first state only, and do not favor either side clearly.

The runs with the skill used about 28% more tokens.

## Limits

- One run per cell, and only three tasks.
- The tasks differ from the first test, so the two results cannot show that the revision caused the change.
- The reviewer was one AI agent, not users or a group of experts. Severity is its judgment.
- The reviewer completed only the booking task entirely by keyboard, and no screen reader was used.

## Files

The six screens are here as they were delivered, for example [`schedule-with-skill.html`](schedule-with-skill.html). They are prototypes with invented brands and data. [`measure.py`](measure.py) runs the automated checks.

## Prompts

Each prompt also asked for one self-contained HTML file that works in a browser, with simulated server responses, and "what a real product screen would need".

- **Booking:** Build a mobile appointment booking screen for a neighborhood clinic called Onmaru. The patient needs to choose a doctor, pick a date and time, give the reason for the visit, and confirm the appointment. They also need to be able to change or cancel an appointment.
- **Listing:** Build a mobile screen for posting an item for sale in a second-hand marketplace app called Dasi. The seller needs to add photos, write a title and description, choose a category and condition, set a price, choose how to hand over the item (meet in person or ship it), and publish the listing.
- **Schedule:** Build a web screen for managing a team's schedule in a tool called Moim. A team of 8 needs to see the week's events, filter by person, create an event with attendees, find a time that works for everyone, and edit, move or cancel events.
