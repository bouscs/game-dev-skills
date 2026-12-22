---
name: designing-game-ui
description: Use when designing, mocking up, building or reviewing a video game's screens (menus, HUD, inventory, shop, map, quest log, dialogue box, button prompts, in-game editor), before writing the text that appears on them, and when a game screen is cluttered, repeats itself, explains itself in text, is hard to read on its platform, or looks like a web app instead of part of the game.
---

# Designing game UI

## Overview

A game screen shows what the player needs for what they're doing right now, each fact once, in a form they read without effort, and looks like part of its game. How the screen works is explained beside it, in its notes.

The project's own design philosophy, design system, UI theme, art direction and type sizes win over anything here. Read them first. This skill has no house style: a dense strategy screen and a bare action HUD can both be right.

## Before you draw

Decide what the screen is for and what it must show before deciding how it looks.

**At the start, ask the user one short question:** whether to go over the brief and the list with them before you draw, whether they want the full pass below as well, and whether they have any ideas or preferences for the screen. If they say no, or no one is there to ask (for example, you are running as a subagent), go straight through and write your guesses in the notes.

1. **The brief, in a few lines:**
   - The game and its genre.
   - The pace: is the player under pressure on this screen, or at rest?
   - The platform, the input device, and where the player sits.
   - How much the player already knows.
   - The decision or job this screen exists for.

   Take what you can from the project and the request; mark anything you guessed.
2. **What the screen must show.** List every piece of information the screen could carry, before choosing how to show any of it. Write this list before you draw anything, the first sketch included: the list decides the layout, and a list written after a drawing only describes it. For each item, write:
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

### Clarity first

When style and clarity pull apart, clarity wins, and style is laid over a screen that already reads. If something can't be made clear on screen, the problem may be the rule behind it, not the screen: say so in the notes.

### Each fact once

For each fact, pick the one place that shows it and take it out of the others: a word, a number, a picture or a character's line. A label that says what a number is ("HP", "×") is part of the number, not a second copy of it.

### Everything earns its place

Before adding anything, say what the player loses without it; if nothing, leave it out, whether it's a panel, a stat, an icon, a border or a word. A bare area is not a slot to fill.

### Picture or words: whichever reads faster here

For each piece of information, choose the form this player reads fastest and most surely in this game: a picture, a number, a word or a combination. Neither is the default. Whatever is drawn has to read one way only: if a row of icons could mean used or left, or a symbol could be two things, it isn't done. Never carry a state by colour alone.

Text on a game screen is content (dialogue, a sign, lore), a name, a verb on a button, a state ("Quest complete", "Sold out"), a prompt (a glyph and a verb), a number with its label ("HP 40", "×3"), or a message about what just happened or why not. Only content and messages are sentences. Everything else is written the way games of this genre write it. Each piece is its own element, with its own place, size and weight: a name, a class and a level are three things laid out on the card, not one string glued together with dots, bars or slashes ("Iron Sword · Rare · 12 dmg").

### Consistent

One term, one icon and one colour per concept, the same on every screen. Button prompts sit in the same place and mean the same thing throughout, and they match the input device in use.

### Rules go in the notes

"The team needs to understand the rules" is a request for notes beside the mockup: each rule, and what on screen carries it. Put a rule on the screen itself only where the player needs it at that moment.

### Readable on its platform

Text meets the platform's minimum size for the device and the distance it's played from (for example, [Xbox's accessibility guideline](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101)), and the project's type scale comes first if it has one. Size and weight follow the screen's ranking, from the top of the list down. Leave room for translations, which can run much longer than the source text.

### Controller and focus

If the game is played with a controller, every action on the screen works with it. The focused item is always clear, and focus moves in the order the screen is laid out.

### Part of its game

Panels, frames, icons and type come from this game's setting and art direction, not from a generic look. Without art direction, pick one, say why, and mark it in the notes as a placeholder.

## Before you show it

1. **Look at it.** Render the screen and look at it the way the player will see it.
2. **Check the smallest text** against the platform's minimum.
3. **Get a fresh read.** You already know what everything means, so you can't judge whether it reads. Start an agent that hasn't seen the brief, the notes or your reasoning. Give it only the rendered screen and one line on who the player is, which games like this they've played, and what they were doing. Ask it to answer as that player:
   - What is this screen for, and what would you do first?
   - What does each thing on it tell you?
   - What did you have to look at twice, couldn't work out, or would skip?
   - What could go without you missing it?

   Then hold its answers against the list from before you drew and the notes. Everything the list puts on screen, and every rule the notes say the screen shows, should come back in what it says. Anything it missed or misread that a player of this genre would also miss is the screen's fault: fix the screen, often with the genre's usual word or picture rather than more words. Whatever it would skip or not miss, take out, but keep the labels that say what a number is. If you can't start a fresh agent, set the brief aside and do the same yourself, one thing on the screen at a time.
4. **Words:** if the screen has dialogue, descriptions, hints or messages, write them with the writing-game-text skill, or the project's own guide for game text.
