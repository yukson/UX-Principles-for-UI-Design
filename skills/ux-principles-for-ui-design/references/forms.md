# Forms, Errors, Login, and Checkout

Forms have some of the best evidence in this skill. Improved versions of three real registration forms (65 people) needed fewer submission attempts. They were 18-33% faster, though the difference was not significant for one form. The study covered registration forms in a lab, not long or mobile forms. [A] [Seckler2014]

## Structure

- Ask only what is needed, in an order that makes sense to the user. [A] [Seckler2014]
- One column, one question per row, label above the field. [A] [Seckler2014]
- Match the field width to the expected answer. [A] [Seckler2014]
- Mark required and optional fields consistently. [A/B] [Seckler2014] [KRDS2024]
- Never use a placeholder as the label. It disappears, and filled-looking fields are easier to miss. [C/B] [NNPlaceholder] [KRDS2024]
- Accept input in any unambiguous format and normalize it yourself. [A] [Seckler2014]
- Avoid a reset button. [A] [Seckler2014]
- Offer to save drafts of long applications, and check eligibility before asking for details. [B] [KRDS2024]
- Reuse information already given in the same process. [B] [WCAG22] [KWCAG22]

## Choosing an input

| Options | Control |
|---|---|
| Up to 4 | Radio buttons |
| 5-7 | Radio buttons if there is room, otherwise a select |
| 8 or more | Select; consider search for long lists |
| Several answers | Checkboxes |

The two sources differ (4 versus about 7), so this table satisfies both. [A/B] [Seckler2014] [KRDS2024]

Do not preselect a value when the exact answer matters, and never for gender or consent. [B] [KRDS2024]

## Validation timing

- User names and passwords: while typing.
- Values that need to be complete, such as dates: on leaving the field.
- Everything else: on submit. Always validate on the server too. [B] [KRDS2024] [CMSValidation]

On submit, show an error next to each field. Then move focus to the first invalid field in a short form, or to an error summary at the top of a long one. [B] [KRDS2024] [NHSSummary]

## Error messages

- Say what went wrong and how to fix it, in plain words that reuse the label. [B] [GOVUKError]
- For an empty field, give an instruction: "Enter your email address". For a broken rule, describe it: "Password must be at least 8 characters". [B] [GOVUKError]
- Avoid "An error occurred", "Invalid input", codes, blame, and jokes. [B] [GOVUKError]
- Do not apologize for ordinary input errors. An apology may fit when the service itself failed and the harm is serious. [B/C] See `conflicts.md`.
- Use text and an icon as well as color. Keep every value the user entered. [A/B] [Seckler2014] [GOVUKError]
- In Korean, use a polite, direct style: "이메일 주소를 입력하세요."

## Passwords and login

- Favor length over composition rules. Allow spaces and all characters, and block common or breached passwords. Follow local security rules when they are stricter. [B] [NIST80063B]
- Allow paste and password managers, and offer a show-password control. [B] [KRDS2024]
- Never make memory, a puzzle, or a calculation the only way to authenticate. [B] [WCAG22] [KWCAG22]
- Warn at least 20 seconds before a session expires and let people extend it. [B] [KWCAG22]
- Return people to where they were after login. [B] [KRDS2024]

## High-stakes submissions

For legal, financial, or data-deleting actions, provide at least one of: reversal, checking with a chance to correct, or a final review. [B] [WCAG22]

## Checkout

- State the full cost, including fees, from the start. [B] [COGA] [KFTC]
- Make guest checkout easy to find. [C] [Baymard]
- Cut fields hard. Baymard estimates that 12 form elements can be enough, against an average of 23.48 on US sites. [C] [Baymard]
- About 70% of carts are abandoned, but that includes people who were only browsing. Do not blame the design for all of it. [C] [Baymard]
