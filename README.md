# UX Principles for UI Design

UX principles to follow when designing UI. An agent skill for designing, building, and reviewing web and mobile interfaces, based on HCI research, accessibility standards, and government design systems.

Each rule carries an evidence grade, and every source is listed with a note on how thoroughly it was read.

## Does it improve results?

Early signs are positive, but this is not proven. AI agents built the same screens with and without the skill, and another agent compared them without knowing which was which.

| Test | Skill preferred | Major problems, without / with |
|---|---|---|
| [First edition](evaluation/2026-12-29/README.md) | 1 of 3 | 2 / 3 |
| [Revised edition, new tasks](evaluation/2026-12-29-retest/README.md) | 3 of 3, one narrowly | 4 / 0 |

After the first test, the skill was revised to trace the user's work before layout. Smaller changes made after the second test, including a page checker and a step for cutting clutter, have not been tested. Both tests are small, used no real users, and cannot rule out chance. The skill also used 17-28% more tokens. On basics such as contrast and labels, AI models did about as well without it.

## Example

![Two login screens shown side by side: one with common habits, one with the rules applied](examples/login/comparison.png)

This example explains some of the rules. One AI model made both screens for that purpose, so it is **not** a before-and-after result of using the skill. See [the details](examples/login/README.md) or the [Korean version](examples/login/ko/README.md).

## What it covers

- Task flow: known data, next steps, interruptions, and bulk work
- Layout, typography, and color, including Korean text
- Components, forms, navigation, search, tables, and charts
- Differences between web and mobile
- WCAG 2.2 and the Korean standard KWCAG 2.2
- Dark patterns and consent, including Korean rules
- AI features, AR, older adults, children, games, and maps
- Usability evaluation

## Install

With the [skills CLI](https://github.com/vercel-labs/skills), for Claude Code, Codex, Cursor, and other agents:

```bash
npx skills add yukson/UX-Principles-for-UI-Design
```

Or copy the folder yourself. For Claude Code:

```bash
git clone https://github.com/yukson/UX-Principles-for-UI-Design.git
cd UX-Principles-for-UI-Design
mkdir -p ~/.claude/skills
cp -r skills/ux-principles-for-ui-design ~/.claude/skills/
```

Then ask for something like "Design a mobile checkout screen" or "Review the usability of this page".

## Structure

```text
skills/ux-principles-for-ui-design/
├── SKILL.md              Workflow, defaults, judgment calls, quality gate
├── references/           Topic guides, loaded only when needed
│   ├── task-flow.md      What the work needs around the screen
│   ├── conflicts.md      Where sources disagree and how that was settled
│   └── sources.md        Citations and reading depth
└── scripts/
    ├── check_page.py    Measures text size, contrast, targets, labels, and 320px width (needs Playwright)
    └── contrast.py      WCAG contrast calculator (Python 3, no dependencies)
```

## Evidence grades

| Grade | Meaning |
|---|---|
| A | Experiment, field study, or systematic review |
| B | Standard, law, or government guidance |
| C | Expert organization or platform guideline |
| D | Convention or inference |

## Limitations

- Many papers were checked through abstracts or excerpts. See `references/sources.md`.
- Conflict counts cover only the sources collected here, not the whole literature.
- Some studies are old, small, or limited to English text.
- The legal and accessibility summaries do not replace the official texts, and are not legal advice.
- The benefit over a baseline is not proven. Both tests so far were small, and used an AI reviewer instead of real users.

The guidance is paraphrased. The original publications belong to their respective owners.

## Contributing

Anyone can help improve these principles. Many sources still need a full read, which is a good place to start. See [CONTRIBUTING.md](CONTRIBUTING.md) for accepted sources and how to propose a change.

## License

[MIT](LICENSE). You may use, change, and share this skill, including commercially, as long as you keep the license notice.
