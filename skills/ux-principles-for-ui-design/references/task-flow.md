# Task Flow: What the Work Needs Around the Screen

Read this before drawing a new screen or flow. A screen can pass every contrast and label check and still waste people's time because it ignores what happens before and after it.

Rules marked [D] here are working questions, not findings. Most were added after a small blind test in which screens lost mainly on gaps like these. Skip any question that does not fit, and do not add features only to satisfy the list.

## 1. Who arrives, and with what?

- Is this person new, returning, or both? Decide it, state it, and design the more common case first. [D]
- Within one process, do not ask for the same information twice. [B] [WCAG22] [KRDS2024]
- Across visits, what does the product already know, such as addresses, payment methods, or past choices? Offer it, visible and easy to change. [D]
- Fill in only values you have good reason to trust, and make them easy to notice and correct. In an online tax-form experiment (554 people), a correct prefilled value raised correct entries in that field from 75% to 99%, but many people kept an inflated one. Prefilling did not make filing faster. [A] [Fonseca2017]
- How few steps does the common case need? A returning user with nothing to change should reach the main action almost at once. [D]
- Can someone act for another person, such as a parent or an assistant? If that is common for this task, let them say who it is for. [D]
- Using known data is not permission to preselect consent or paid extras. See `ethical-design.md`.

## 2. What does the next step need?

- Follow the item after this screen: who handles it next, and what must they know? Ask for that at the moment it is created, not on a separate screen later. [D]
- When a status changes, check what the new status implies, such as a reference number, a date, a reason, or a message to someone. Ask for it there, or show clearly that it is missing. [D]
- Say what will happen outside the screen, such as an email being sent, before it happens. An undo cannot recall it. [D]
- What will people do with the thing they just made? Give a way to view, change, and withdraw it, or say where that happens. [D]
- Problems that remain, such as a conflict or a missing detail, need a mark that stays on the item. A brief message is not enough. [D]

## 3. What survives an interruption?

List the state the user builds up: typed text, choices, applied codes, selections, filters, scroll position. For each, decide what happens on:

- reload, back, and returning later
- a failed request and a retry
- searching, filtering, sorting, or changing page while items are selected
- a price, stock, or permission change made by someone else

Show people where they were. After a 45-second interruption in a lab task, errors fell from 47% with no cue to about 5% when the last completed step was marked, and 1% when the next step was. The two cues did not differ significantly. One simulated task, 38 people analyzed. [A] [Jones2012]

Every way back in should lead to the saved work, not only a "Continue" button. A saved draft must not block starting something new. [D]

Keep the state by default. If it must be lost, say so. Never change a total or a selection silently. Do not store card numbers or passwords to achieve this. [D]

## 4. What is half done?

- Do not put a required step after something that looks like success. In a lab task, 51% of people interrupted just before the last step forgot it, against 3% without an interruption (38 students). Make that step part of reaching the goal, or save the success message until it is done. [A] [Ratwani2008]
- Look for input that was typed but not applied, selected but not saved, or edited but not submitted. When the user moves on, apply it, or stop and ask. [D]
- After a failure, let people retry with what they already gave, and offer another way to finish. [D]

## 5. What about many, and what about odd input?

- If one item can be handled, will someone need to handle twenty? Show how many are selected, including those out of view, and report partial failures item by item. [D]
- Search by what people have in hand: any identifier on the screen, with or without prefixes, spaces, or a particular name order. [D]
- Accept codes and numbers with stray spaces or different letter case. [A] [Seckler2014]

## 6. Where could the design get in the way?

- Messages must not cover the control the user needs next. [D]
- Keep an undo until the user moves on, and offer a lasting way to restore what was cancelled. If an action notifies people, wait briefly before sending so that an undo can stop it. [D]
- Every extra screen needs a reason that helps the user. Put consequences and alternatives on the screen where the decision is made. [D]

## 7. What can be removed?

These questions add things. In a blind test, screens made with them worked better, but some were longer, wordier, and more crowded than the versions made without them. So cut before finishing: [D]

- Remove any text that repeats what the layout already says, and helper text that only a few people need. Show it when they need it.
- Move rare options out of the main path, with a visible hint that they exist. [A] [Carroll1984] [Findlater2007]
- Keep fixed bars and headers from filling a small screen.
- When many fields are wrong, keep the summary short and link to the fields.
- Never win back space by shrinking text below the defaults.

## Before finishing

Walk through the flow three times in a browser if one is available: as a returning user in a hurry, as someone who makes a mistake at each step, and as someone interrupted halfway. Fix what you find.
