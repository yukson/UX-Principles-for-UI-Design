# Example: mobile login screen

[한국어](ko/README.md)

Two versions of a login screen for a grocery shopping app, made to explain some of the rules. Brand, color, and available features are the same in both.

![Two login screens shown side by side, in their default state and after a wrong password](comparison.png)

- [`common-habits.html`](common-habits.html): deliberately shows habits that cause problems
- [`rules-applied.html`](rules-applied.html): follows the rules in this skill

Open either file in a browser. They are demos: nothing is sent, and every login fails so that you can see the error state.

## What was measured

Both pages were checked with the same script at 390x844.

| Check | Common habits | Rules applied |
|---|---|---|
| Text items below 4.5:1 contrast | 8 | 0 |
| Smallest text | 12px | 16px |
| Targets smaller than 44px in either direction | 3 | 0 |
| Password kept after a failed login | No | Yes |

## What changed, and why

| Change | Reason |
|---|---|
| Labels stay visible above the fields | Placeholders disappear while typing [B/C] |
| The error says what to do next and stays on screen | Errors should explain the fix [B] |
| Typed values are kept | People should not have to start over [A/B] |
| A button shows or hides the password | Recommended by government guidance [B] |
| Sign-in options have text, not only icons | Icon-only interfaces did worse at first use [A] |
| A loading state appears on the button | Every action needs a response [C] |

## Read this comparison with care

This is not a result of using the skill. One author, an AI model that already knew the skill, made both screens and drew the first one to show common habits. In a [later test](../../evaluation/2026-12-29/README.md), AI models without the skill avoided most of the problems in that first version, though on other tasks. No user test was run.
