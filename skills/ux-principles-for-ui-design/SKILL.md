---
name: ux-principles-for-ui-design
description: UX principles to follow when designing UI. Design, build, and review user interfaces with rules drawn from HCI research, accessibility standards, and government design systems. Use this skill whenever the user asks to create or improve a screen, page, app, form, navigation, dashboard, checkout, onboarding flow, modal, or component; asks for a UX or usability review; or asks why an interface feels confusing, cluttered, or hard to use. Use it for web and mobile, including Korean-language products, even when the user only says "make it look better" or "build me a login page" and never mentions UX.
---

# UX Principles for UI Design

Make interfaces that people can use, and be honest about how strong the reason for each decision is. Many popular UX "laws" have weak or contested support, so this skill separates what was measured from what is convention.

## Workflow

1. **Frame the task.** Identify the user, their main goal on this screen, the platform (web, app, or both), and the content language. Make a sensible assumption and state it when a detail is missing; ask only if the answer would change the design.
2. **Pick one primary action** for the screen. If there seem to be two, split the screen or demote one.
3. **Read the references you need** from the table below. Do not load them all.
4. **Design every state**, not only the ideal one: loading, empty, error, partial, success, disabled, long text, and small screen. Missing states cause many real usability failures.
5. **Check the result** against the quality gate at the end of this file. Use `scripts/contrast.py` for colors instead of judging contrast by eye.
6. **Explain key decisions briefly.** Name the reason, and its evidence grade when it matters.

## Which reference to read

| Task | File |
|---|---|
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
| Body text | 16px minimum; 17px for Korean | B |
| Line height | 1.5 (1.5-1.6 for Korean) | B/A |
| Line length | Up to 80 Latin or 40 CJK characters; aim for 30-40 in Korean | B/A |
| Text contrast | 4.5:1; 3:1 for text of 18pt+, or 14pt+ bold | B |
| Component and icon contrast | 3:1 | B |
| Touch target | 44x44 CSS px or larger; 48dp on Android | B/C |
| Spacing | 8px steps, 4px for fine adjustment | B |
| Primary buttons | One per screen | B |
| Form layout | One column, label above the field | A |
| Feedback | React within 0.1s; show progress past 1s | C |
| Transitions | 100-500ms, shorter when frequent | C |

## Core rules

1. **Show system status.** Respond to every action, in proportion to its importance. [C]
2. **Let people undo.** Prefer undo to confirmation. Repeated warnings lose attention, so save confirmation for serious, irreversible actions. [A/C]
3. **Prevent errors first**, then explain what happened and how to fix it. Never erase what the user typed. [A/B]
4. **Keep needed information visible** so people do not carry it between screens. [C]
5. **Be familiar and simple.** People judged sites that were visually simple and typical of their category as more attractive. [A]
6. **Make clickable things look clickable.** Weak signifiers slowed people down. [C]
7. **Label icons.** Icon-only interfaces performed much worse at first use. [A]
8. **Group related items and keep density even.** Do not rely on alignment or white space alone to make things findable. [A]
9. **Never use color alone** to carry meaning. [B]
10. **Respect choice.** Declining, cancelling, and leaving must be as easy as accepting. [B]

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

- [ ] The main task and primary action are obvious
- [ ] Contrast was calculated, and meaning does not depend on color
- [ ] Everything works by keyboard, with visible focus; gestures and drags have a button alternative
- [ ] Touch targets are at least 44px
- [ ] Every field has a visible label; placeholders are only hints
- [ ] Errors say what happened and how to fix it, and keep the input
- [ ] Loading, empty, error, and success states exist
- [ ] Content works at 320px width and at 200% text size
- [ ] Motion respects `prefers-reduced-motion`
- [ ] No preselected paid or consent options, hidden costs, or obstructed cancellation
