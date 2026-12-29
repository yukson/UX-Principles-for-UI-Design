---
name: ux-principles-for-ui-design
description: UX principles to follow when designing UI. Design, build, and review user interfaces with rules drawn from HCI research, accessibility standards, and government design systems. Use this skill whenever the user asks to create or improve a screen, page, app, form, navigation, dashboard, checkout, onboarding flow, modal, or component; asks for a UX or usability review; or asks why an interface feels confusing, cluttered, or hard to use. Use it for web and mobile, including Korean-language products, even when the user only says "make it look better" or "build me a login page" and never mentions UX.
---

# UX Principles for UI Design

Make interfaces that let people finish real work, and be honest about how strong the reason for each decision is.

You probably know the basics already: labels, contrast, focus, error text. Do them, but do not spend most of your effort there. In a small blind test, screens made with an earlier edition of this skill passed the basics but lost two of three comparisons on the work itself, for example by asking returning customers for details the product should already have. Put your attention on the task first, then measure the basics instead of trusting that you got them right.

## Workflow

1. **Frame the task.** Identify the user, their goal, the platform (web, app, or both), and the content language. State your assumption when a detail is missing; ask only if the answer would change the design.
2. **Trace the work.** For a new screen or flow, read `references/task-flow.md` and answer its questions before layout: who arrives and what the product already knows, what the next step needs, what survives an interruption, what can be left half done, and what happens with many items.
3. **Pick one primary action** for each screen. If there seem to be two, split the screen or demote one.
4. **Read only the other references you need** from the table below, usually two or three. They mostly confirm what you know, so skip them for familiar parts.
5. **Design the states** this task can reach: loading, empty, error, partial, success, long text, and small screen.
6. **Cut.** Remove repeated text, rare options, and controls that the common case does not need.
7. **Walk through it** as a returning user, as someone who makes mistakes, and as someone interrupted.
8. **Measure it.** Run `scripts/check_page.py` on the rendered page and on its main later states, and fix what it reports. If it cannot run, check sizes and 320px width by hand and use `scripts/contrast.py` for colors. Then go through the quality gate.
9. **Explain key decisions briefly**, with an evidence grade when it matters.

## Which reference to read

| Task | File |
|---|---|
| Any new screen or flow: known data, next steps, interruptions, bulk work | `references/task-flow.md` |
| Spacing, hierarchy, type, color, Korean text | `references/layout-type-color.md` |
| Buttons, modals, tabs, toasts, empty states, loading, motion | `references/components.md` |
| Forms, validation, error messages, login, checkout | `references/forms.md` |
| Menus, search, filters, lists, tables, charts, dashboards | `references/navigation-and-data.md` |
| Differences between web and mobile, breakpoints, touch, keyboards | `references/platforms.md` |
| WCAG 2.2 and the Korean standard KWCAG 2.2 | `references/accessibility.md` |
| Dark patterns, consent, Korean rules on deceptive design | `references/ethical-design.md` |
| AI features, AR, older adults, children, games, maps, notifications | `references/special-contexts.md` |
| Usability reviews, user tests, sample sizes, SUS | `references/evaluation.md` |
| Two rules disagree, or the user questions a rule | `references/conflicts.md` |
| Full citations and how thoroughly each source was read | `references/sources.md` |

## Evidence grades

- **[A]** Research: experiment, field study, or systematic review
- **[B]** Standard, law, or government guidance
- **[C]** Expert organization, platform guideline, or professional heuristic
- **[D]** Convention or this skill's own inference; change it freely when the design calls for it

A grade describes the type of source, not certainty. A small [A] study can be weaker than a [B] standard. When evidence is thin, say so instead of presenting the rule as fact.

## Defaults

Use these unless the brand, platform, or user says otherwise.

| Item | Default | Grade |
|---|---|---|
| Body text | 16px minimum; 17px for Korean, line height 1.5-1.6 | B/A |
| Small text | Captions and metadata 14px or larger; 12px is the floor, only in dense tools | D |
| Line length | Up to 80 Latin or 40 CJK characters; aim for 30-40 in Korean | B/A |
| Contrast | Text 4.5:1; large text, components, and icons 3:1 | B |
| Touch target | 44x44 CSS px; 48dp on Android. Dense mouse-first tools may go smaller, never under 24px | B/C |
| Form layout | One column, label above the field | A |
| Feedback | React within 0.1s; show progress past 1s | C |

## Judgment calls

These are the places where a familiar habit is often the weaker choice.

1. **Prefer undo to confirmation.** Repeated warnings lose attention, so save confirmation for serious, irreversible actions. [A/C]
2. **Be familiar before being original.** People judged sites that were visually simple and typical of their category as more attractive. [A]
3. **Label icons.** Icon-only interfaces performed much worse at first use. [A]
4. **Keep density even.** Alignment and white space alone do not make things findable. [A]
5. **Respect choice.** Declining, cancelling, and leaving must be as easy as accepting, even when the business wants to keep people. [B]

## Claims to avoid

These are common, but the evidence does not support them as stated:

- "Menus should have at most 7 items." Miller's number was not a design limit.
- "Fewer options are always better." A meta-analysis found an average effect near zero.
- "Hick's law says shorten every menu." New users scan a list; the law fits practiced choices better.
- "Users read in an F, so design for the F." It is a symptom of poorly structured text.
- "Three clicks", "five users find 85% of problems", or "68 is the SUS average from Bangor." See `references/evaluation.md` for the last two; no support for the first was found while preparing this skill.
- "Users look at the biggest element first." The underlying model did not hold up well in later eye-tracking work.

## Review format

When asked to review an existing interface, use this structure:

```markdown
## Summary
The one or two problems that matter most.

## Findings
| Severity | Problem | Why it matters (grade) | Fix |
|---|---|---|---|

## What works
Keep these.

## Not verified
What needs a user test or could not be checked.
```

Severity: **Blocker** (task cannot be finished, or an accessibility failure that locks people out), **Major** (likely errors or delay), **Minor** (friction or polish). Point to the exact element and give a concrete fix. A review by one evaluator misses problems, so do not claim it is complete.

## Quality gate

The work:

- [ ] The common case is short, and known information is not asked for again
- [ ] What the next step needs is asked for, or clearly shown as missing
- [ ] Choices, input, and selections survive reload, failure, and searching, or the user is told
- [ ] Nothing typed or selected is silently ignored
- [ ] No required step comes after something that looks like success
- [ ] Mistakes can be undone or corrected without starting over
- [ ] What was created can be found, changed, and withdrawn
- [ ] Nothing on the screen could be removed without hurting the task

The basics:

- [ ] `check_page.py` reports no failures, and each warning was fixed or has a reason
- [ ] Meaning does not depend on color
- [ ] Everything works by keyboard with visible focus, and gestures have a button alternative
- [ ] Every field has a visible label, errors say how to fix the problem, and names of buttons, links, and images make sense when read alone
- [ ] Content works at 320px width and at 200% text size, and motion respects `prefers-reduced-motion`
- [ ] No preselected paid or consent options, hidden costs, or obstructed cancellation, checked across the whole flow
