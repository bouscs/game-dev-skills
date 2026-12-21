---
name: designing-game-ui
description: Use when designing, mocking up, building or reviewing a video game's screens (menus, HUD, inventory, shop, quest log, dialogue box, button prompts, in-game editor), before writing the text that appears on them, and when a game screen reads as dense, wordy, self-explaining, too small for a TV, or like a web app or dashboard.
---

# Designing game UI

## Overview

A game screen shows each fact once, in the picture if the picture can carry it, at a size that reads from a couch. How the screen works is explained beside the screen, in its notes, and the screen itself looks the way the player will see it.

The project's own UI theme, art direction and type sizes win over anything here about looks. Read them first.

## What on-screen text is

Every piece of text is one of these:

| Kind | Examples |
|---|---|
| **Content**, read for its own sake | dialogue, a sign, an item's lore |
| **Name**, one to three words | "Old Harbor", "Capt. Reyes" |
| **Verb** on a button | "Equip", "Try it" |
| **Prompt**, a glyph and a verb | Ⓐ Equip, Ⓑ Back |
| **Number** beside its icon | a gem and "150", "7 / 9" |
| **Message**, one sentence on what just happened or why not | "The bridge is out", in the one place messages appear, when the player acts |

Everything else is drawn:

| To say | Draw |
|---|---|
| who, what | a face, the item itself |
| how many, how much is left | pips, filled and empty slots, a bar |
| locked, and by what | a padlock and the thing that opens it |
| missing, broken, refused | the icon struck through, cracked or greyed |
| what a thing does | its icon, an arrow, the icon of what it acts on |
| what goes with what | the same frame or colour on both |
| better now than later | the two values side by side, the live one lit |
| chosen, done, new | focus, a check, a dot |

When the drawing alone would be ambiguous, add the fewest words that settle it. State never rests on colour alone: pair it with a shape or an icon.

## One fact, one place

For each fact, pick the one place that shows it and take it out of the others. A lit medal says earned, so the word goes. Five hearts with two empty say how much health is left, so the count goes. The focused item's panel shows its details, so its tile doesn't.

## Everything earns its place

Before adding anything, say what the player loses without it. If the answer is nothing, leave it out. That goes for a panel, a stat, an icon, a border, a flourish or a mascot as much as a word.

- **Empty space is fine.** A bare corner is not a slot to fill, and the space around the first thing is what makes it first.
- **Decoration belongs to the world,** in the background and the frames. It never looks like something to select or read, and it never sits where a message or a prompt will appear.
- **Show what this moment needs.** A stat nobody compares here, a total nobody acts on or a second way to do the same thing waits elsewhere.

## Rules go in the notes

"The team needs to understand the rules" is a request for notes. Write each rule there, with the picture that carries it on screen:

| Rule | On screen | Words on screen |
|---|---|---|
| At most 4 in the party | 4 seats, 3 filled | none |
| Iron boots sink in water | an anchor on their tile, the same anchor lit by the hero | none |
| Torches burn webs | torch, arrow, burning web | none |

A player learns a rule by meeting it, from a message when they try, or from help they open. If a rule has no picture and no message, the design has a gap: say so in the notes.

## Size

Cap height is the height of a capital letter. Font size is about cap height / 0.7; check your font.

| Role | Cap, share of screen height | Cap at 1080p | Font size at 1080p |
|---|---|---|---|
| Title | 3.3% | 36 | 51 |
| Dialogue | 2.8% | 30 | 43 |
| Names, labels, buttons | 2.6% | 28 | 40 |
| Prompt label, beside a 40 px glyph | 2.4% | 26 | 37 |
| Small text | 2.0% | 22 | 31 |
| **Floor: nothing smaller** | 1.85% | 20 | 29 |

These are typical of Nintendo's Switch games, and the floor matches [Xbox's guideline for consoles](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101). For a game played only on a PC at a desk, that guideline's floor is about 14 at 1080p. When text doesn't fit, cut words or things, then split the screen; the size stays.

## Feel

- **Few, big things:** 4 to 12 to look at, with one clear first. What matters now is shown, and the rest waits one press away.
- **Loud focus:** from across the room, anyone can point at the selected thing.
- **Prompts together:** two to four in one corner, for the device in use.
- **Made of the game's world:** panels, frames and icons come from its art direction. A cheerful game can use solid colour and thick outlines, a grim one leather, iron and candlelight. Either way panels are solid enough to read over, and nothing looks like a dashboard of hairline cards.

## Before you show it

1. List every label, verb, prompt and number on the screen in a text file, one per line. Leave out content and messages.
2. Run `python <this skill's folder>/scripts/check_ui.py FILE`. Fix each FAIL by drawing it or moving it to the notes. If the picture alone would be ambiguous, keep the fewest words and end the line with ` # ` and the reason.
3. Go through the list once more: for each line, what on the screen already says this? If something does, delete the line. Then do the same for each picture, panel and ornament: what does the player lose without it?
4. Measure the smallest text's cap height against the floor.
5. Look at the rendered screen at a third of its size. The first thing, the selected thing and the prompts should still be clear.
6. If the project has its own checker or guide for game text, run the content and messages through it.

## Common mistakes

| On the screen | Instead |
|---|---|
| "Equipped" on the sword in the hero's hand, "Sold out" on an empty shelf | the hand, the empty shelf |
| "You can bring up to 4 friends" | four seats |
| "Poisoned: loses health over time" beside a green, dripping health bar | the bar |
| "Sail" with "Leave for the chosen island" under it | "Sail" |
| Keyboard and pad glyphs on every prompt | the glyph of the device in use |
| A legend that explains the icons | clearer icons; the legend goes in the notes |
