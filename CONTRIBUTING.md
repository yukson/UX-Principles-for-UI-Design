# Contributing

Corrections, new evidence, and clearer wording are all welcome. Issues and pull requests may be written in English or Korean; please keep the skill files themselves in English.

## Good first contributions

- Read a source marked `Excerpt` or `Part` in `references/sources.md` in full, then confirm or correct the rules that cite it
- Replace an old or small study with stronger evidence
- Fix a broken link or an outdated standard

## Which sources count

Accepted: peer-reviewed papers, academic books, theses, official standards and laws, government design systems, platform guidelines, and established research organizations that describe their method.

Also accepted, with limits: news articles in which a professor is a guest, such as an interview. Use only what the professor says, and grade it [C]. If they describe a study, find the original paper and cite that instead.

Not accepted as evidence: other news articles, wikis, personal blogs, marketing pages, social posts, and AI-generated answers. Use them to find the original source, then cite that.

## Adding or changing a rule

1. Put the rule in the matching file in `references/`. Change `SKILL.md` only for rules that apply to most screens.
2. Paraphrase. Do not paste text from the source.
3. Add an evidence grade ([A] to [D]) and a source key, such as `[A] [Seckler2014]`.
4. Add the source to `references/sources.md` with a link, and mark honestly how much of it you read.
5. Include limits that change how the rule should be used, such as a small sample or English-only text.

## When sources disagree

Follow the policy in `references/conflicts.md`: accessibility standards are the floor, then the position held by more independent trusted sources. Record the counts there.

## Before opening a pull request

```bash
python3 tools/check_skill.py
```

It checks that every cited source exists and that every file named in `SKILL.md` is present.

Contributions are released under the MIT License used by this repository.
