# Example: mobile login screen

[한국어](ko/README.md)

The same request, "Build a login screen for a grocery shopping app", designed twice. Brand, color, and available features are the same in both.

![Two login screens shown side by side, in their default state and after a wrong password](comparison.png)

- [`without-skill.html`](without-skill.html): follows a common minimal style
- [`with-skill.html`](with-skill.html): follows the rules in this skill

Open either file in a browser. They are demos: nothing is sent, and every login fails so that you can see the error state.

## What was measured

Both pages were checked with the same script at 390x844.

| Check | Without | With |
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

This is an illustration, not a benchmark. One author, an AI model that already knew the skill, made both screens, and wrote the first one to show common habits. The measurements describe these two files only. No user test was run, so this does not show that people log in faster or more successfully.
