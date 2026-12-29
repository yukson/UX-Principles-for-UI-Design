# Web and Mobile

## What changes

| | Web | App |
|---|---|---|
| Main navigation | Visible at the top or left on desktop | Bottom bar with 3-5 destinations |
| Large screens | Keep the visible menu | Navigation rail instead of a bottom bar |
| Breakpoints | 600 and 1024px (KRDS) | 600, 840, and 1200dp (Android) |
| Paired buttons | Back left, Next right | Stacked, primary on top |
| Touch target | 44 CSS px or larger | 44pt on iOS, 48dp on Android |
| Hover | Never the only way to reveal something | Not available |

[B/C] [CMSButton] [AndroidNav] [AndroidSize] [KRDS2024] [TargetPlatforms]

Follow the platform's own conventions before a cross-platform house style.

## Bottom navigation

- Use it for top-level destinations of equal importance, never for actions. [C] [AndroidNav] [AppleTabs]
- Do not hide or disable tabs because their content is unavailable. [C] [AppleTabs]
- Give every item a text label. [A] [Wiedenbeck1999]

## Touch

- WCAG AA allows 24x24 CSS px with exceptions; that is a floor, not a goal. Use 44px or more. [B] [WCAG22]
- A 2006 one-handed thumb study recommended 9.2mm for single taps and 9.6mm for repeated ones. It used a small PDA and 20 people. [A] [Parhi2006]
- The thumb covers less of the screen on larger phones and with smaller hands, and corners take longer to reach. Keep frequent actions away from the top corners. [A] [Bergstrom2014] [Prange2018]
- Do not design from a thumb-zone map alone. Perceived ease matched a reach model in only about 21% of rankings, in a study of 17 students. [A] [LeeReach]
- Leave space between destructive and frequent actions. [D]
- Give swipe, pinch, long press, and drag a visible button alternative. Gestures are shortcuts. [B] [KWCAG22] [WCAG22]
- Trigger on release, not on press, so a touch can be cancelled. [B] [WCAG22]

## On-screen keyboards

- Request the right keyboard: `type="email"`, `type="tel"`, or `inputmode="numeric"` for codes and card numbers. [C] [BaymardKeyboard]
- Turn off autocorrect for names, addresses, and email, and autocapitalization for email. Set `autocomplete` values. [C] [BaymardKeyboard]
- Keep the focused field and its error visible above the keyboard. [D]

## Responsive behavior

- Content must work at 320 CSS px wide without scrolling in two directions, except for things like maps and data tables. [B] [WCAG22]
- Reorganize rather than shrink: change column count, swap navigation, move secondary panels. [D]
- Respect system text size on mobile. [D]
