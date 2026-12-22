---
date: 2026-12-22
slug: stop-disabling-buttons
hide:
    - toc
description: "Why a greyed-out control is a dead end for many users, and the rule my design system uses instead: the least restrictive signal first, and a visible reason when a control is blocked."
---

# Stop disabling buttons: a five-step ladder for unavailable controls

A submit button stays greyed out until the form is complete. It's one of the most common patterns on the web, and it quietly fails a lot of people.

Before building any controls for my personal design system, I wrote down one rule for how a control shows it can't be used right now. This post is that rule and the reasoning behind it.

## What's wrong with `disabled`

The native `disabled` attribute does three things at once:

- **It takes the control out of the tab order,** so a keyboard user never lands on it.
- **It ignores the pointer,** so clicking it does nothing at all.
- **It explains nothing.** A screen reader user may never find out the button exists, and a sighted user sees a grey button with no clue what to do about it.

That third point is the real problem. A greyed-out control with no explanation is a dead end: the user knows they can't continue, but not why, and the interface gives them nothing to act on.

HTML and ARIA already have gentler options. `aria-disabled="true"` marks a control as unavailable while keeping it focusable, so assistive technology can still find it and announce it. `readOnly` keeps a field's value readable and copyable while stopping edits. The question is when to use which.

## The ladder

Work down the list and use the first step that fits:

1. **Don't render it.** If a control can't be used until something else happens, leave it out until it can.
2. **Show text, not a field.** A value that's shown but never editable on this screen is text, not an input.
3. **Read-only.** A field whose value can be read, focused and copied, but not changed, uses `readOnly`.
4. **Blocked, with a reason.** A control that has to stay visible but can't be used gets `aria-disabled="true"`, stays focusable, ignores clicks and changes, and shows why it's blocked.
5. **Native `disabled`, last.** Only for a brief, obvious state the user can undo, such as a number stepper's increase button at its maximum.

The order matters. Each step down takes away more from the user, so the ladder reaches for the least restrictive option first. Most controls that would have been disabled turn out to fit step 1 or step 3.

## Fields: read-only, never disabled

The field components, such as text inputs, number and date fields and selects, take a `readOnly` prop and have no `disabled` prop at all. Read-only covers the usual reason a field was disabled, while keeping the value usable: you can still focus it, read it and copy it.

That gives a field two states, editable or read-only, instead of a third, greyed state that looks almost the same as read-only but behaves differently. A form that's saving makes its fields read-only too.

Read-only text uses the normal text colour, not the faded "disabled" colours, because the user is meant to read it.

## A blocked control has to say why

For step 4, a component doesn't take an `unavailable` flag. It takes one prop, `unavailableReason`, and that prop is what makes it unavailable:

```tsx
<Button label="Submit" unavailableReason="Fill in the start date first" />
```

That renders a button that stays focusable and does nothing when activated, with the sentence shown underneath it. Three details make it work:

- **There's no way to block a control without a reason.** The component throws an error if `unavailableReason` is an empty string, so "blocked, no explanation" can't ship.
- **The reason is visible text,** linked to the control with `aria-describedby`. Mouse, keyboard, touch and screen reader users all get it, without hovering or an extra step.
- **The reason is readable.** It meets normal text contrast, even though the blocked control itself uses the faded colours.

A sketch of how a component might put that together. This is illustrative rather than the real component, which is still to be built:

```tsx
type ButtonProps = { label: string; unavailableReason?: string; onClick?: () => void };

export function Button({ label, unavailableReason, onClick }: ButtonProps) {
    const reasonId = useId();
    if (unavailableReason === '') throw new Error('Button: unavailableReason must not be empty');
    const isUnavailable = unavailableReason !== undefined;

    return (
        <>
            <button
                type="button"
                aria-disabled={isUnavailable || undefined}
                aria-describedby={isUnavailable ? reasonId : undefined}
                onClick={isUnavailable ? undefined : onClick}
            >
                {label}
            </button>
            {isUnavailable && <p id={reasonId}>{unavailableReason}</p>}
        </>
    );
}
```

Because `aria-disabled` on its own doesn't stop a click, the component has to ignore its own click and change handlers while it's blocked, and a test checks that it does.

## Why not a tooltip?

Putting the reason in a tooltip keeps layouts compact, and it was the most tempting alternative. It was rejected for two reasons.

The component library I build on, Base UI, disables tooltips on touch devices, and its own guidance says a user shouldn't miss critical information if they never see one. The reason a control is blocked is exactly that kind of information.

A popover button next to the control would work on touch, but it costs every user an extra step and adds a Tab stop to every blocked control. Showing the reason as text reaches everyone at once.

## The trade-offs

This isn't free, and the decision record says so:

- **Reasons take space.** A blocked button in a row of buttons pushes its reason underneath the row, so dense layouts need designing for it.
- **Authors write a sentence every time.** Every blocked control needs a reason that tells the user what to do.
- **Read-only needs its own styling,** which reads as "not editable" without looking unavailable.

There's also a signal to watch for. A screen with several blocked controls, each with its own reason, usually means step 1 fits better: don't show those controls yet.

## The point of making it a rule

None of these ideas is new on its own. What changes things is putting them into the component API, so the accessible choice is also the easiest one to write. There's no `disabled` prop on a field to reach for, and no way to block a button without explaining why.

Security doesn't change either way. A blocked control still prevents the action in the browser, but an app has to enforce what a user may do on its server, whatever a button looks like.

---

_Drafted with Claude Code (Claude Opus 5.5) from my design system's decision record, then edited by me._
