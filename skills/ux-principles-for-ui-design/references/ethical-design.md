# Ethical Design

Not legal advice. Laws change, so tell the user to check the current official text before relying on this for compliance.

## Why it matters

Dark patterns work, which is why they need an explicit ban. In an experiment with 1,963 US adults, acceptance of a paid plan rose from 11.3% to 25.8% with mild patterns and 41.9% with aggressive ones. Hidden information, trick questions, and obstruction were among the strongest. A countdown timer had no significant effect. [A] [Luguri2021]

## Check your own output

AI models often add these patterns without being asked. In an audit of 1,080 generated shopping components from four models, 56% had at least one, and about 68% when the prompt stressed business interests. Telling the model to avoid them did not reduce the rate significantly in a smaller follow-up, so look at the result instead of trusting the instruction. [A] [Chen2026]

- Look again at deal banners, membership sign-up, cancellation, and account creation, which had the highest rates. [A] [Chen2026]
- Judge the whole flow, including timing and repetition, not one screen at a time. [C] [Leiser2026]
- Count the steps to accept and to refuse. Refusing should take no more. [C] [Leiser2026]
- Do not offer only "Later" when the user may mean "No". [C] [Leiser2026]

## Do not design

| Pattern | Do this instead |
|---|---|
| Hidden renewal or silent price increase | Ask for consent before the change |
| Fees revealed late in the flow | Show the total on the first screen with a price |
| Preselected paid or optional items | Leave them unselected |
| A bright "Accept" beside a faint "Decline" | Same size and emphasis |
| Cancelling harder than signing up | Offer it in the same channel with similar effort |
| Asking again after a refusal | Remember the answer and offer "Don't ask again" |
| Guilt-laden or double-negative choices | Neutral, literal labels |
| False scarcity, fake timers, or fake reviews | Only true statements |

The first six match the types regulated under Korea's amended E-Commerce Act since 14 February 2025. A broader guideline with 13 subtypes followed in October 2026; it is not itself binding. [B] [KFTC] [KFTC2026]

If asked to build one of these patterns, explain the problem and offer the honest version.

## Consent and privacy

- Collect the minimum, and explain why each item is needed. [B] [PIPC]
- Separate each consent item, and make required and optional clearly different. Do not bundle. [B] [PIPC]
- Give accept and decline equal prominence. Position, choices, and nudging strongly changed consent in field experiments with over 80,000 users. [A] [Utz2019]
- Make withdrawing consent as easy as giving it. [D]
