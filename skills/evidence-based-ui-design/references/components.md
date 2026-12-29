# Components, Loading, and Motion

## Choosing a component

| Component | Use it for | Avoid it for |
|---|---|---|
| Primary button | The main action, one per screen | Choosing between options (use radios) |
| Warning button | Serious actions that are hard to undo, with a confirmation step | Signalling danger by red alone |
| Modal | A decision that needs full attention, session expiry | Multi-step flows, long content, form fields, automatic pop-ups |
| Tabs | Switching quickly between related sections | Content that must be read in order |
| Accordion | Many sections, or several open at once | Content everyone needs, nesting inside other hidden content |
| Details/disclosure | One or two short, less important items | Key information |
| Toast | Short confirmations that are safe to miss | Errors or anything that must be read or acted on |
| Carousel | Optional browsing | Important information |

[B] [GOVUKButton] [GOVUKAccordion] [USWDSModal] [CMSButton] [KRDS2024]; toast row [C] [PrimerToast]

## Buttons

- Start labels with a verb that names the result: "Save and continue", not "OK". [B] [GOVUKButton]
- Do not disable the submit button while a form is incomplete. Let people submit, then show what is missing. [B] [CMSButton] [GOVUKButton]
- After submission, prevent duplicates, show progress, and also protect against duplicates on the server. [A/B] [Seckler2014] [GOVUKButton]
- In forms, put Back on the left and Next on the right. When stacked on mobile, put the primary action on top. [B] [CMSButton]
- The order of OK and Cancel matters little. Follow the platform and stay consistent. [C] [NNOkCancel]
- Make buttons and links look interactive. Flat designs with weak signifiers took 22% longer in a 71-person study. [C] [NNFlat]

## Modals

- Treat them as a last resort. [B] [USWDSModal] [KRDS2024]
- Name each outcome. For "Cancel this order?" use "Yes, cancel" and "No, keep it", never "Yes" and "Cancel". [B] [USWDSModal]
- Trap focus while open, return it on close, and always provide a working close control. [B] [USWDSModal]

## Confirmation and undo

- Prefer undo. Confirm only when an action is severe or cannot be reversed. [C/D]
- People tune out repeated warnings. In a three-week field study, adherence fell from 87% to 55% with a static warning and to 76% with one that changed its appearance. [A] [Vance2018]

## Toasts

- Show for at least 5 seconds; design systems use 5-10. Never auto-dismiss a toast that contains an action. [C/D] [ToastTiming]
- Some systems advise against toasts altogether because of accessibility problems. Prefer an inline message near the change. [C] [PrimerToast]

## Empty states

Say why it is empty, what will appear, and what to do next. Never show "No items" while data is still loading. [C] [NNEmpty]

## Icons

- Pair icons with text. Icon-only screens were much worse in the first session and nearly caught up in the second. [A] [Wiedenbeck1999]
- Do not add decorative images only to fill space. People ignored generic stock photos and studied product photos and photos of real people. [C] [NNPhotos]

## Loading

| Wait | Response |
|---|---|
| Up to 0.1s | Show the result; it feels instantaneous |
| Up to 1s | Usually no indicator needed |
| 1-10s | Show a loading state |
| Over 10s | Show progress and let people do something else or cancel |

[C] [NNResponse]; choices per row [D]

- Do not let a progress bar slow down or stall near the end. Constant and accelerating bars felt faster than decelerating ones in 5-second trials. Do not fake completion. [A] [Harrison2007] [Progress2022]
- Skeleton screens can help, but the evidence is mixed. Use them when the layout is predictable. [A, weak] [Skeleton]

## Motion

- Most transitions: 100-500ms. The more often it is seen, the shorter and subtler it should be. [C] [NNAnimation]
- Animate to explain a change, not to decorate. Appropriate transitions improved understanding of changing charts. [A] [Heer2007]
- Honor `prefers-reduced-motion`; motion can cause dizziness and nausea in people with vestibular disorders. [B] [WCAG233]
- Give anything that moves automatically for more than 5 seconds beside other content a pause control, and never flash more than three times per second. [B] [WCAG22]
