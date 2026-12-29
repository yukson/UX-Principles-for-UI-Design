# Accessibility

This is a design-focused summary, not a conformance checklist. Use the official texts for audits. Automated tools catch only part of the problems.

## WCAG 2.2

| Topic | Requirement | Level |
|---|---|---|
| Text contrast (1.4.3) | 4.5:1; 3:1 for 18pt+, or 14pt+ bold | AA |
| Non-text contrast (1.4.11) | 3:1 for components and meaningful graphics | AA |
| Color (1.4.1) | Not the only way to convey meaning | A |
| Resize (1.4.4) | 200% without loss | AA |
| Reflow (1.4.10) | Works at 320 CSS px width | AA |
| Text spacing (1.4.12) | Survives line height 1.5, paragraph 2, letter 0.12, word 0.16 times the font size | AA |
| Hover or focus content (1.4.13) | Dismissible, hoverable, persistent | AA |
| Keyboard (2.1.1, 2.1.2) | All functions, no trap | A |
| Timing (2.2.1) | Can be turned off, adjusted, or extended | A |
| Flashing (2.3.1) | No more than 3 per second | A |
| Focus (2.4.7, 2.4.11) | Visible and not fully covered | AA |
| Pointer gestures (2.5.1) | Single-pointer alternative | A |
| Pointer cancellation (2.5.2) | Do not fire on press alone | A |
| Label in name (2.5.3) | Accessible name contains the visible text | A |
| Dragging (2.5.7) | Alternative without dragging | AA |
| Target size (2.5.8) | 24x24 CSS px, with exceptions | AA |
| Target size (2.5.5) | 44x44 CSS px, with exceptions | AAA |
| Predictable (3.2.1, 3.2.2) | No surprise context change on focus or input | A |
| Consistent help (3.2.6) | Same relative place | A |
| Errors (3.3.1, 3.3.3) | Identified in text, with a suggestion | A, AA |
| Labels (3.3.2) | Provided for all input | A |
| Redundant entry (3.3.7) | Reuse earlier input | A |
| Authentication (3.3.8) | No cognitive test without an alternative | AA |
| Status messages (4.1.3) | Announced without moving focus | AA |

[B] [WCAG22] [WebAIM22]

## Korean standard: KWCAG 2.2 (KS X OT0003:2022)

It has 4 principles, 14 guidelines, and 33 check items. [B] [KWCAG22]

- Text contrast 4.5:1; 3:1 for 18pt+, or 14pt+ bold.
- Controls: a diagonal of at least 6.0mm is recommended. Use this skill's larger 44px default.
- Time limits: warn at least 20 seconds before the end and allow extension.
- Multi-touch, swipe, and drag functions also work with a single pointer.
- Functions triggered by moving the device also have an on-screen control, and motion can be turned off.
- Provide an alternative to authentication based only on memory, puzzles, or calculation.
- Nothing opens, submits, or runs just because it received focus.
- Declare the page language, for example `lang="ko"`.

New in 2.2: character shortcuts, fixed reference locations, single-pointer input, pointer cancellation, label in name, motion actuation, findable help, accessible authentication, and redundant entry.

KRDS 2024 states the large-text threshold as 18px. Use 18pt (about 24px), as WCAG and KWCAG do.

## Cognitive accessibility

Useful for everyone, and beyond WCAG conformance: [B] [COGA]

- Give each page a clear purpose and heading, and use familiar patterns.
- Show the current step and what remains.
- State costs before a task starts.
- Prevent controls from moving unexpectedly.
- Limit interruptions, and make human help easy to find.
