# Layout, Type, and Color

Names in brackets, such as [Parush2005], refer to `sources.md`.

## Layout and hierarchy

- Group related items by proximity, and support the grouping with similar appearance. Proximity and similarity add together, so do not let them suggest different groups. [A] [Wagemans2012]
- Keep spacing even. Pages with many links and variable density performed especially poorly; uniform density helped. [A] [Parush2005]
- Do not assume more space is always better. Wider, varied spacing between icons increased search time. Use generous margins around reading text and tighter, regular spacing in scanning interfaces. [A] [Everett2004] [Chaparro2004]
- Align for order and polish, but do not claim that it speeds up search. It did not in a web page study. [A] [Parush2005]
- Emphasize headings with two cues, such as size and weight. Combined cues were easier to tell from body text. [A] [WaikatoHeadings]
- Do not rely on spacing alone to show heading levels. Designers rated it as more effective than the general public did. [A] [DRS2020]
- Write subheadings that make sense on their own; scanning eyes cluster on them. [C] [NNLayerCake]
- Put key words in the first lines and at the start of lines. The F-shaped scan is a sign of text without structure. [C] [NNFPattern]
- Make the primary action differ clearly from its surroundings in color or size. An odd color does not stand out when neighboring colors are close. [A] [Wolfe2017]
- Avoid making real content look like an ad banner; people skip it. [A/C] [Burke2005] [NNBanner]
- There is no tested ideal ratio between heading and body size. A modular scale is a convention. [D]

## First impressions

- Prefer low visual complexity and a layout typical for the category. The effect appeared at 17-50ms exposures. [A] [Tuch2012]
- Simple does not mean empty. In a large online study, appeal peaked at a complexity of about 4.2 on a 10-point scale. Preferences varied by age, gender, education, and country. [A] [Reinecke2014]
- Attractive interfaces are perceived as easier to use, so do not treat "it looks nice" as usability evidence. Measure task success. [A] [Tractinsky2000] [Tuch2012b]

## Type

- Body text: at least 16px, line height 1.3-1.5. [B] [ODPHP]
- For text-heavy web pages, larger is better: readability improved up to 18pt, and comprehension was worse at 10 and 12pt. Do not apply this to labels and controls. [A] [Rello2016]
- Line length: at most 80 characters, or 40 for CJK (WCAG AAA). English studies often found faster reading with longer lines, but people preferred shorter ones. [B/A] [WCAG148] [Dyson2004]
- Dark text on a light background gave better proofreading accuracy for younger and older adults, especially at small sizes. Default to light for long reading and offer dark as a choice. Participants with low vision were not studied. [A] [Piepenbrock2014]

## Korean text

- Default to 17px body text, line height about 1.5, and two weights (regular and bold). [B] [KRDS2024]
- Larger text and looser line spacing read better on smartphones, while typeface mattered little. Sample: 20 people. [A] [Yoon2019]
- Aim for 30-40 characters per line. In a 2003 desktop study with 18 people, 50 was fastest and 30 was preferred, among 10, 30, and 50. [A] [Shin2003]
- Going beyond a line height of 1.6 has no clear benefit; one study of older adults found no difference between 130%, 160%, and 180%. [A] [Jung2016]
- Use `word-break: keep-all` for headings and short copy so words do not split, and allow wrapping for long strings. [D]

## Color

- Text 4.5:1, large text 3:1, components and meaningful graphics 3:1. Run `scripts/contrast.py`. [B] [WCAG22]
- About 8% of men and 0.5% of women have a color vision deficiency. Pair color with an icon, text, or pattern; never separate success and error by green and red alone. [A] [Jamil2023]
- A 60/30/10 split of background, secondary, and accent color is a usable starting point. [B] [KRDS2024]

## Grid (Korean government guidance)

| | Mobile | Tablet | Desktop |
|---|---|---|---|
| Width | 360-600px | 601-1024px | 1025-1920px |
| Columns | 4 | 8 | 12 |

Screen margins: at least 16px on mobile and 24px on desktop. Default icon size: 24px. [B] [KRDS2024]
