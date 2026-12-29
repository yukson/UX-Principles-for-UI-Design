# UX Principles for UI Design

UX principles to follow when designing UI. An agent skill for designing, building, and reviewing web and mobile interfaces, based on HCI research, accessibility standards, and government design systems.

Each rule carries an evidence grade, and every source is listed with a note on how thoroughly it was read.

## Does it improve results?

Not shown yet. In a small blind comparison on 2026-12-29, screens made with the skill won one of three comparisons and lost two. Current AI models already handled basics such as contrast and labels without it. The skill now puts tracing the user's work first, and that revision has not been tested. See [the full results](evaluation/2026-12-29/README.md).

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
├── SKILL.md              Workflow, defaults, core rules, quality gate
├── references/           Topic guides, loaded only when needed
│   ├── conflicts.md      Where sources disagree and how that was settled
│   └── sources.md        Citations and reading depth
└── scripts/contrast.py   WCAG contrast calculator (Python 3, no dependencies)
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
- No benefit over a baseline has been shown. The one test so far was small, and used an AI reviewer instead of real users.

The guidance is paraphrased. The original publications belong to their respective owners.

## Contributing

Anyone can help improve these principles. Many sources still need a full read, which is a good place to start. See [CONTRIBUTING.md](CONTRIBUTING.md) for accepted sources and how to propose a change.

## License

[MIT](LICENSE). You may use, change, and share this skill, including commercially, as long as you keep the license notice.
