---
name: designing-game-ui
description: Use when designing, mocking up, building or reviewing a video game's screens (menus, HUD, inventory, shop, quest log, dialogue box, button prompts, in-game editor), before writing the text that appears on them, and when a game screen reads as dense, wordy, self-explaining, cluttered, too small for a TV, or like a web app or dashboard.
---

# Designing game UI

## Overview

A game screen shows each fact once, in the picture if the picture can carry it, with nothing on it that doesn't help the player right now, at a size that reads from a couch. How the screen works is explained beside it, in its notes, and the screen itself looks the way the player will see it.

The project's own UI theme, art direction and type sizes win over anything here about looks. Read them first.

## Principles

### Picture first, then the fewest words

Text on a game screen is content (dialogue, a sign, lore), a name, a verb on a button, a prompt (a glyph and a verb), a number beside its icon, or a message: one sentence on what just happened or why not, in the one place messages appear, when the player acts.

Everything else is drawn: who and what as a face or the thing itself, how much is left as pips or slots, locked as a padlock beside what opens it, refused as the icon struck through or greyed, what goes with what as the same frame on both. When the drawing alone would be ambiguous, add the fewest words that settle it. State never rests on colour alone; pair it with a shape.

### Each fact once

For each fact, pick the one place that shows it and take it out of the others. A lit medal says earned, so the word "Earned" goes. Five hearts with two empty say how much health is left, so the count goes. A prompt says what a button does, so a tip beside it doesn't say it again. This holds for words, pictures and characters' lines alike.

### Everything earns its place

Before adding anything, say what the player loses without it. If the answer is nothing, leave it out: a panel, a stat, an icon, a border, a flourish or a mascot as much as a word.

- **Empty space is fine.** A bare corner is not a slot to fill, and the space around the first thing is what makes it first.
- **Decoration belongs to the world,** in the background and the frames. It never looks like something to select or read, and never sits where a message or a prompt will appear.
- **Show what this moment needs.** What the player doesn't need now waits one press away.

### Rules go in the notes, not on the screen

"The team needs to understand the rules" is a request for notes beside the mockup: each rule, and the picture that carries it on screen. In the game, a player learns a rule by meeting it, from a message when they try, or from help they choose to open. A rule with no picture and no message is a gap in the design: say so in the notes.

### Readable from a couch

Cap height is the height of a capital letter; font size is about cap height / 0.7, but check your font.

| Role | Cap, share of screen height | Cap at 1080p |
|---|---|---|
| Title | 3.3% | 36 |
| Dialogue | 2.8% | 30 |
| Names, labels, buttons | 2.6% | 28 |
| Prompt label, beside a 40 px glyph | 2.4% | 26 |
| Small text | 2.0% | 22 |
| **Floor: nothing smaller** | 1.85% | 20 |

These are typical of Nintendo's Switch games, and the floor matches [Xbox's guideline for consoles](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101). A game played only at a desk can go down to about 14 at 1080p. When text doesn't fit, cut words or things, then split the screen; the size stays.

### It feels like a game

- **Few, big things,** 4 to 12 to look at, with one clear first.
- **Loud focus:** from across the room, anyone can point at the selected thing.
- **Prompts together,** two to four in one corner, for the device in use.
- **Made of the game's world:** panels, frames and icons come from its art direction. A cheerful game can use solid colour and thick outlines, a grim one leather, iron and candlelight. Panels are solid enough to read over, and nothing looks like a dashboard of hairline cards.

## Before you show it

1. **Look at it.** Render the screen and look at it at full size and at a third of its size. At a third, the first thing, the selected thing and the prompts should still be clear.
2. **Measure the smallest text** against the floor.
3. **Get a fresh read.** Start an agent that hasn't seen the brief, the notes or your reasoning. Give it only the rendered screen and one line on who the player is and what they were doing. Ask it to answer as that player:
   - What is this screen for, and what would you do first?
   - What does each thing on it tell you?
   - What did you have to look at twice, couldn't work out, or would skip?
   - What could go without you missing it?

   Then hold its answers against the notes. Every rule the notes say the screen shows should come back in what it says; anything it missed or misread is the screen's fault, so fix the screen. Whatever it would skip or not miss, take out. If you can't start a fresh agent, set the brief aside and do the same yourself, one thing on the screen at a time.
4. **Words:** if the screen has dialogue, descriptions, hints or messages, write them with the writing-game-text skill, or the project's own guide for game text.
