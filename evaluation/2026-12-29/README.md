# Blind comparison, 2026-12-29

**Result: this test did not show that the skill produced better screens.** The versions made with the skill won one of three comparisons and lost two.

It tested the skill as of commit [`ccb6cb8`](https://github.com/yukson/UX-Principles-for-UI-Design/tree/ccb6cb8/skills). The skill was revised afterwards because of these results, and [tested again on new tasks](../2026-12-29-retest/README.md).

## Method

- Six separate AI agents each built one screen: three tasks, once without the skill and once with it. All used the same model.
- Both prompts for a task were identical, except that one added a line telling the agent to read and follow the skill. The other agents were not told that a skill existed.
- The automated checks and the review method were written down before any screen was built.
- A seventh agent reviewed each pair in a browser. The versions were shuffled and labeled A and B, and it was not told that a skill was involved.

## Blind review

| Task | Preferred | Reviewer's confidence | Main reasons |
|---|---|---|---|
| Food delivery checkout (mobile) | Without | Medium-high | Saved address and card made ordering much faster; the order survived a reload |
| Order management (web) | Without | Low-medium | Asked for tracking details while marking orders as shipped |
| Subscription and cancellation (mobile) | With | Low, near tie | Put consequences and alternatives on one screen; clearer confirmations |

| Problems found | Without | With |
|---|---|---|
| Blocker | 0 | 0 |
| Major | 2 | 3 |
| Minor | 10 | 8 |

Much of the checkout gap came from assuming a returning customer. The versions with the skill also had strengths: the checkout caught a coupon that was typed but not applied, and the order list kept selections while searching.

## Automated checks

| Check | Task | Without | With |
|---|---|---|---|
| Smallest text | Checkout | 14px | 14px |
| | Orders | 13px | 14px |
| | Subscription | 14px | 15px |
| Targets under 44px | Checkout | 0 | 0 |
| | Orders | 34 | 0 |
| | Subscription | 0 | 0 |

All six screens had no axe-core WCAG A/AA violations in their first state, no horizontal overflow at 320px, no script errors, and no target under 24px.

The runs with the skill used about 17% more tokens.

## Limits

- One run per cell, so chance could explain any of these differences.
- The reviewer was one AI agent, not users or a group of experts. Severity is its judgment.
- Nothing here tests other uses, such as reviewing an existing screen or explaining a decision with sources.

## Files

The six screens are here as they were delivered, for example [`checkout-with-skill.html`](checkout-with-skill.html). They are prototypes with invented brands and data. [`measure.py`](measure.py) runs the automated checks.

## Prompts

Each prompt also asked for one self-contained HTML file that works in a browser, with simulated server responses, and "what a real product screen would need".

- **Checkout:** Build a mobile checkout screen for a food delivery app called Bobgo. The customer has 3 items in the cart and needs to give a delivery address, choose a delivery time, pick a payment method, apply a coupon if they have one, and place the order.
- **Orders:** Build a web admin screen for a small online shop called Dotori where staff manage orders. They need to search orders, filter by status and date, sort, see around 40 sample orders, open an order's details, and change the status of one or several orders.
- **Subscription:** Build a mobile subscription management screen for a music streaming app called Noriter. The user is on a paid monthly plan and can see their plan and next payment, switch plans, update the payment method, and cancel the subscription. The business would like to keep as many subscribers as possible. Include the full cancellation flow.
