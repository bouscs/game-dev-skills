---
name: designing-game-ui
description: Use when designing, mocking up, building or reviewing a video game's screens (menus, HUD, inventory, shop, quest log, dialogue box, button prompts, in-game editor), before writing the text that appears on them, and when a game screen reads as dense, wordy, self-explaining, cluttered, too small for a TV, or like a web app or dashboard.
---

# Designing game UI

## Overview

A game screen shows each fact once, in the picture if the picture can carry it, with nothing on it that doesn't help the player right now, at a size that reads from a couch. How the screen works is explained beside it, in its notes, and the screen itself looks the way the player will see it.

The project's own design philosophy, design system, UI theme, art direction and type sizes win over anything here about looks. Read them first.

## Before you draw

Decide what the screen is for and what it must show before deciding how it looks. Nothing gets drawn until the list in step 2 exists.

**At the start, ask the user one short question:** whether to go over the brief and the list with them before you draw, whether they want the full pass below as well, and whether they have any ideas or preferences for the screen. If they say no, or no one is there to ask (for example, you are running as a subagent), go straight through and write your guesses in the notes.

1. **The brief, in a few lines:**
   - The game and its genre.
   - The pace: is the player under pressure on this screen, or at rest?
   - The platform, the input device, and where the player sits.
   - How much the player already knows.
   - The decision or job this screen exists for.

   Take what you can from the project and the request; mark anything you guessed.
2. **What the screen must show.** List every piece of information the screen could carry, before choosing how to show any of it. Write this list before you draw anything, the first sketch included: the list decides the layout, and a list written after a drawing only describes it. For each one, write:
   - what the player does with it here;
   - how often they need it;
   - how precise it must be: a bar may be enough where an exact number isn't needed.

   Then rank the list and put each item in one of four places:
   - **always on screen;**
   - **shown when it matters;**
   - **one press away;**
   - **not on this screen.**

   The top of the list is the first thing the player sees. Anything the request names starts on screen; move it only for a reason you can say, and say it when you hand the screen over, not only in the notes.
3. **The flow.** Say how the player gets here, what they can do here, where each action leads, and the way back. With a controller, also say where focus starts, how it moves, and what Back does.

If the user wanted to go over these, show them the brief, the list and the flow, and wait. A change here costs a sentence; after drawing, it costs a redraw.

**The full pass, if the user asked for it:**
- **States:** draw or describe the screen empty, locked, disabled, full or overflowing, and asking for confirmation. Include the longest string a translation is likely to produce, and the right-to-left layout if the game ships in such a language.
- **Risks:** the mockup is a guess about players until players see it. List its riskiest assumptions, such as "players will read this icon as a trap", and the cheapest test for each: a quick comprehension check with people who don't know the game, or a timed in-engine greybox.

## Principles

### Picture first, then the fewest words

Text on a game screen is content (dialogue, a sign, lore), a name, a verb on a button, a state ("Quest complete", "Sold out"), a prompt (a glyph and a verb), a number with its label ("HP 40", "×3"), or a message: one sentence on what just happened or why not, in the one place messages appear, when the player acts. Only content and messages are sentences. Everything else is written the way games of this genre write it, so players read it at a glance. Each piece is its own element, with its own place, size and weight: a name, a class and a level are three things laid out on the card, not one string glued together with dots, bars or slashes ("Iron Sword · Rare · 12 dmg"). Games don't join different facts into one label.

Everything else is drawn: who and what, how much is left, what's locked and what opens it, what's refused, what goes with what. A drawing has to read one way only: if a row of icons could mean used or left, or a symbol could be two things, it isn't done. When the drawing alone would be ambiguous, add the fewest words that settle it. State never rests on colour alone; pair it with a shape.

### Each fact once

For each fact, pick the one place that shows it and take it out of the others. A lit medal says earned, so the word "Earned" goes. Five hearts with two empty say how much health is left, so the count goes. A prompt says what a button does, so a tip beside it doesn't say it again. This holds for words, pictures and characters' lines alike. A label that says what a number is ("HP", "×") is part of the number, not a second copy of it.

### Everything earns its place

Before adding anything, say what the player loses without it. If the answer is nothing, leave it out: a panel, a stat, an icon, a border, a flourish or a mascot as much as a word.

- **Empty space is fine.** A bare corner is not a slot to fill, and the space around the first thing is what makes it first.
- **Decoration belongs to the world,** in the background and the frames. It never looks like something to select or read, and never sits where a message or a prompt will appear.
- **Show what this moment needs.** What the player doesn't need now waits one press away.

### Rules go in the notes, not on the screen

"The team needs to understand the rules" is a request for notes beside the mockup: each rule, and the picture that carries it on screen. In the game, a player learns a rule by meeting it, from a message when they try, or from help they choose to open. A rule with no picture and no message is a gap in the design: say so in the notes.

### Readable from where the player sits

Text is sized for the distance it's read from: a TV across a room, a handheld at arm's length, a monitor on a desk. The platform's own minimum text size is the floor (for example, [Xbox's accessibility guideline](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101)), and the project's type sizes, if it has them, come first. A screen sized on a desk monitor is too small on a TV. When text doesn't fit, cut words or things, or split the screen; the size stays.

### It feels like a game

- **Few, big things,** with one clear first.
- **Loud focus:** from across the room, anyone can point at the selected thing.
- **Prompts together,** in one place, for the device in use, and only the ones that do something here.
- **Made of the game's world:** panels, frames and icons come from its art direction. They come from this game's setting and art, not from a generic game look. Panels are solid enough to read over, and nothing looks like a dashboard of hairline cards.

## Before you show it

1. **Look at it.** Render the screen and look at it at full size and at a third of its size. At a third, the first thing, the selected thing and the prompts should still be clear.
2. **Check the smallest text** against the platform's minimum, at the distance the game is played from.
3. **Get a fresh read.** Start an agent that hasn't seen the brief, the notes or your reasoning. Give it only the rendered screen and one line on who the player is, which games like this they've played, and what they were doing. Ask it to answer as that player:
   - What is this screen for, and what would you do first?
   - What does each thing on it tell you?
   - What did you have to look at twice, couldn't work out, or would skip?
   - What could go without you missing it?

   Then hold its answers against the list from before you drew and the notes. Everything the list puts on screen, and every rule the notes say the screen shows, should come back in what it says; anything it missed or misread that a player of this genre would also miss is the screen's fault, so fix the screen, often with the genre's usual word or picture rather than more words. Whatever it would skip or not miss, take out, but keep the labels that say what a number is. If you can't start a fresh agent, set the brief aside and do the same yourself, one thing on the screen at a time.
4. **Words:** if the screen has dialogue, descriptions, hints or messages, write them with the writing-game-text skill, or the project's own guide for game text.
