---
date: 2026-12-22
slug: stop-disabling-buttons
tags:
    - Accessibility
    - UX
    - Design systems
hide:
    - toc
description: "Why a greyed-out button is a dead end for so many people, and the six-step ladder I use to choose something better."
---

# Stop _disabling_ buttons

There is nothing more frustrating than filling in a long form, finally getting to the bottom and finding the submit button is still greyed out - or worse, looks fine but does nothing when you click it! Something's missing, but the page won't tell you what, so you have to scroll back up and check every field.

When building my design system, I was conscious of how easily frustrations like this can ruin a user's experience. I'm the kind of person who will just cancel the form entirely if it isn't immediately obvious what it needs from me. No one has the time or desire to sit there guessing what's missing.

So, before I built a single control, I researched the options and decided how each one should show that it can't be used right now. The answer is rarely `disabled`.

## What's wrong with `disabled`

`disabled` is the obvious choice. It's built into HTML, it's one word, and the browser blocks the click for you. But it also takes things away from the people using the page:

- **Keyboard users can't reach it:** It's taken out of the tab order, so pressing Tab skips straight past it.
- **Screen reader users can miss it:** Someone tabbing through the form may never find out there's a submit button at all.
- **It doesn't tell the user why:** Clicking it does nothing, and the button itself can't tell you what's missing.

HTML and ARIA, the set of attributes that describe a page to assistive technology such as screen readers, already have gentler options:

- **`aria-disabled="true"`:** Tells assistive technology that a control is unavailable, but keeps it focusable, so people can still reach it.
- **`readonly`:** Stops a field being edited, but people can still read and copy its value.

The hard part is knowing when to use which, so I put them in order.

## The ladder

Take a page for creating a profile, with a name, an age and a photo. For each control, I start at the top and use the first step that fits:

1. **Leave it enabled:** If the user can fix the problem on this page, let them click, then show them everything that's missing, such as their name and age, in one go. Nobody wants to fix one field, submit again, and find there's another.
2. **Don't show it:** If a control can't be used until something else happens, leave it out until then. A "Change photo" button has no reason to be there before a photo is added.
3. **Show text, not a field:** If a value can never be edited on this screen, it isn't a field. The email address someone signed up with is just text.
4. **Make it read-only:** If a field can't be changed right now, but its value is still useful, use `readOnly`. While the profile is saving, people can still focus each field, read it and copy it.
5. **Block it, and say why:** If clicking can't help, but people need to know the control exists, use `aria-disabled="true"`, keep it focusable, and show the reason next to it. A "Publish profile" button could say "Confirm your email address first, using the link we sent you".
6. **Use `disabled`, as a last resort:** Only when the reason is obvious and the user can undo it, such as the plus button on a number field that's already at its maximum.

The order matters. The first four steps avoid a blocked control altogether, the fifth explains it, and only the last leaves the user to work it out.

## Leaving it enabled: show every problem at once

Step 1 only works if the click does something useful. An enabled button that fails silently is worse than a grey one, because it looks like it should work.

So when someone submits a form with problems, they should see all of them:

- **A message beside each field:** It says how to fix the problem, not only that there is one. "Enter your name" is more helpful than "Required".
- **A summary at the top of a long form:** It lists every problem and links each one to its field. Focus moves to it, so a keyboard or screen reader user lands on the list instead of having to hunt for each error.
- **Messages that clear as you go:** Once a field is fixed, its message disappears, so you can see what's left without submitting again.

A short form doesn't need the summary. Moving focus to the first problem is enough, as long as every message still shows.

!!! warning "The catch"

    The browser's built-in validation doesn't work this way. It only has to tell people about one problem, so you can't rely on it to show them all. A form needs `noValidate` and its own error messages.

If a form regularly ends in a long list of errors, the button isn't the problem. I'd mark the required fields, or split the form into steps.

## Not showing it: when nobody will miss it

The simplest unavailable control is one that isn't there. There's nothing to explain, and less on the page to read.

The question I ask is: **would someone look for it?** Nobody goes looking for "Change photo" before they've added one, so it can stay hidden. But if someone has filled in their whole profile and there's no "Publish profile" button, they'll think they're in the wrong place, or that something's broken. That button should stay, and say why it's blocked.

!!! warning "The catch"

    Swapping one control for another can lose someone's place. Once a photo is added, "Change photo" replaces "Add photo", and if the button they were on disappears, keyboard focus goes with it. Focus needs to move to the new button.

## Fields: read-only, never disabled

I wanted the accessible choice to be the only choice, so my fields don't have a `disabled` prop at all. They take `readOnly` instead: text, number and date inputs, selects, checkboxes, radio groups and switches.

That leaves two states to design, build and test: you can edit a field, or you can't. With `disabled` as well, there would be two kinds of "can't", and people would have to work out the difference. A disabled field can't be focused, and the browser leaves its value out when the form is submitted.

Read-only text also keeps its normal colour. If a value is worth showing, it should be easy to read, so it doesn't get the faded grey of a disabled field. It still needs to look different from a field you can edit, or people will click into it and wonder why they can't type.

!!! warning "The catch"

    HTML's own `readonly` attribute works on text, number and date inputs, but not on a `<select>` or a checkbox. Base UI, the component library I build on, has its own `readOnly` prop for both, but test it in a browser and with a screen reader before you rely on it.

## A blocked control has to say why

Accessibility rules are easy to forget when you're in a hurry, so I wanted this one built into the component. There's no `unavailable` flag. There's one prop, `unavailableReason`, and giving a reason is the only way to block a control:

```tsx
<Button
    label="Publish profile"
    unavailableReason="Confirm your email address first"
/>
```

The button stays focusable, does nothing when it's clicked, and shows the reason underneath. Four details matter:

- **An empty reason throws an error:** I can't block a control and leave the explanation for later.
- **The reason is visible text:** It's linked to the button with `aria-describedby`, so a screen reader can read it out with the button's name.
- **The reason is easy to read:** The button uses faded colours, but the reason meets normal text contrast.
- **The component ignores the click:** `aria-disabled` only tells assistive technology that a button is unavailable. It doesn't stop the click, so that needs its own code and its own test.

!!! question "Why not a tooltip?"

    It was tempting, because it keeps the page tidy. But you can't hover on a touchscreen, and Base UI turns its tooltips off on touch devices. Its guidance says not to put anything in one that people can't afford to miss, and why a button is blocked is exactly that.

    An info button that opens a popover works on touch, but everyone has to find it and press it.

    Plain text does take up more room, and a tight layout, such as a row of buttons, needs planning for it. But everyone gets the reason without doing anything.

The same prop covers a short wait. While the profile is saving, its fields are read-only, and "Create profile" is blocked with the reason "Saving your profile".

If a page ends up with several blocked controls, each with its own reason, I'd go back to step 2 and ask whether they need to be there at all.

## Two questions to ask

You don't need a design system to use any of this. Next time you're about to add `disabled`, ask two questions:

1. **Can clicking it help?** If so, leave it enabled and show people what needs fixing.
2. **Would someone look for it?** If not, don't show it. If they would, keep it there and say why they can't use it.

Whichever you choose, it's only there to help the person using the page, not to protect anything. Someone can always get around a blocked button, so the server still has to check what they're allowed to do.

I'm the person who gives up on the form, so I'd love to know: what's the worst one you've had to fill in?
