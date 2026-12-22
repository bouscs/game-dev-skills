---
name: writing-game-text
description: Use when writing, rewriting or reviewing any text a video game shows its players, such as item and ability names and descriptions, dialogue, quest text, tutorials, hints, signs and notes, messages and errors, or store copy inside the game. Also use when game text reads like AI, is too vague, is "too Claude", reads weird, or a hint gives the puzzle away.
---

# Writing game text

## Overview

Game text says what the player needs, once, in the voice of whoever is speaking, and stops. Text drafted by a model tends to fail in two ways: it leaves out what the player needs (vague costs, hints that have to be decoded, "something nearby" where the thing has a name), and it performs (lines built for rhythm, inflated importance, a flourish on every line). Both come from writing to sound good instead of writing to tell someone something.

Whether a screen needs words at all is the designing-game-ui skill's question. This one covers the words that remain.

## The one test

**After reading this line, what does the player know or do that they didn't before?** If you can't say it in one sentence, the line isn't finished. If its job was to tell the player something (what an item does, what a button does, why a message is showing) and it doesn't, it fails, however good it sounds.

A character's line has a job too, and it isn't always a fact. A greeting shows the player who this person is; a diary page tells them what happened and shows how the writer was holding up, without the writer saying so. "After this page the player knows the keeper stayed when the others fled, and that the lamp failed on the third night" is a finished job. A line that only repeats what the screen shows has no job: cut it.

## Principles

**It says what the player needs.** Numbers, names and the real moment: "Potions cost 10 coins", not "a few coins"; "the north gate", not "somewhere nearby"; "opens 2 seconds after you step off", not "after a while". Say how two things are connected instead of that they are "associated". Describe only what is there: look at the sprite or the model, and check the behavior in the game's data. This is for what the player has to act on. Characters aren't spec sheets: they mention a number only when that person would, and the way they'd say it ("nearly five hours", "half the crew").

**It says it once.** Not what the screen already shows, not what the line before just said, and not the same point a second way. Real text ends when the information ends.

**No inflated words.** "Is" and "has", not "serves as", "stands as" or "boasts"; "used", "tried", "died", not "utilized", "attempted", "passed away". Nothing stands as a testament, and nothing is pivotal, enduring or vibrant unless the player could check it. This is about inflated words, not jargon: the game's own terms and the ones its genre always uses (HP, XP, Lv, cooldown, crit, respawn) are the right words, because players read them at a glance.

**Labels aren't sentences.** A label, a button, a heading or a status is a name or a state, written the way games write them: "Quest complete", "Sold out", "Map updated", "HP 40", "Equip". It doesn't explain itself in a phrase ("Can now equip", "You can open this now"): the picture and where it sits do that. One label says one thing; two facts are two labels, never one string joined with a dot, bar or slash ("Day 4 · 12:30"). Only messages, help, descriptions and characters write in sentences.

**No performance.** A sentence written to sound impressive, land a beat or carry rhythm, instead of to tell someone something, gets cut. In practice that means a stack of short fragments, a line that answers its own "not X, but Y", a list of three when one thing matters, a clause tacked on to say what the first half means, a dramatic pause, a simile in every description, and lore that inflates importance. Any part of a sentence that the player doesn't need and the speaker wouldn't say goes.

**One name per thing.** Each thing on screen has one exact name, used everywhere. A slightly technical word the player already knows beats a vague one: "Respawn", not "Comes back". Keep a list of the game's names, and of the words it must never use (another game's terms, a dropped working title, design words like "aggro" or "proc" that players never see).

**Each speaker sounds like themselves.** Labels, buttons, messages and help speak in the game's UI voice: if the project gives its UI a character, use it; if not, they're short and direct, with no jokes or cheering. Every other speaker gets a voice before anyone writes for them, written down in a few lines: who speaks, to whom and when; what they know and care about; how they talk; what sets them apart from the other characters; what they never do. Personality colours the whole line; it isn't a quirk added to it. If no voice is written yet but the brief gives the character or the mood, draft one from it, put it in the notes as a proposal, and write to it. Never fall back to menu language for a character. A voice changes how the facts are said, not whether.

**Characters talk like people.** Each line should sound like that person, in that moment, saying it to that listener, written in correct sentences. Drafted dialogue tends to fall into one shape and repeat it: clipped fragments that try to sound cool, clauses chained with commas, or two halves joined by "and" in every line. Real speech has no fixed shape. One line is a single short sentence, the next a question, the next a long one that wanders, and few lines in a row look alike. Punctuation follows what the person feels right then, and most lines need nothing but full stops and commas. Never join two sentences with only a comma. Read the lines aloud in the order the player meets them; if they share a rhythm, or any of them sounds like a caption or a trailer, rewrite them.

**Characters show; they don't tell.** What the player needs to know is told outright: the cost, the place, the rule. Everything about the character and the moment is shown: what they feel, what they're like, how much the moment matters. A character never names their own trait or feeling, and never repeats the words of their brief ("I'm not used to asking for help", "I was so worried"). The listener should be able to tell anyway. How it comes through depends on the person and the moment, and it should vary from line to line: a worried parent might say "Your dinner's been in the oven since six," and a cook whose stew just got praised "Have the last bowl, then. I can always make more."

Drafted lines often tell anyway, with an extra part whose only job is to make the moment matter more:
- a tag that makes the first half sound bigger ("…, and I did it alone");
- the character spelling out what the moment means ("Now the town can sleep again");
- a borrowed legacy ("My mother never missed a harvest");
- hardships stacked up before the point.

Ask of each part: would this person say it, to this listener, right now? If it's there to tell the player what to feel or how much the moment matters, cut it and let the situation and the character's behaviour carry that. When pride or vanity is part of the voice, the character boasts once, in their own way, not with the stock version. The same goes for notes, diaries and lore: the writer's state shows in what they chose to write down, not in them naming it.

**Hints leave the answer to the player,** unless the project wants direct help. How an item or a system works is stated outright. The way through one particular puzzle is not: a hint is the reminder that people who already knew the answer would leave each other, and names the effect, not the object.

**The player's character is whoever the game says.** If the player makes their own character, write "you", their chosen name or a neutral title, with no gendered address the game doesn't know. A fixed protagonist, like every named character, keeps their own name and pronouns.

**It fits where it goes:** the box it sits in, the time the player has to read it, and the project's own limits.

**Don't solve the design in the text.** If a rule can't be explained in two short sentences, the problem may be the rule or the UI. Say so instead of covering it with prose.

## Workflow

1. **Write the job down** for each piece of text: "after this the player knows ___ and will ___". Get the facts from the game's data and design notes, never from memory.
2. **Pick the speaker and the kind**, and read the game's written voices, names and approved lines if it keeps them.
3. **Write from the facts, not from an old draft.** Editing a patterned line keeps its pattern.
4. **Get a fresh read.** Start an agent that hasn't seen the brief or the design notes. Give it the text where the player meets it (on the screen if there is one) and one line on who the player is and what they were doing. Ask it, for each piece: what does this tell you, and what will you do next? What did you have to read twice? What reads as filler or as written to sound good? Where is a speaker out of voice? Where does a character tell you what they feel, what they're like or how much the moment matters, instead of showing it? Then hold its answers against the jobs from step 1. A job it didn't get back is a line to rewrite; a line it calls filler goes. If you can't start a fresh agent, set the brief aside and read it yourself as that player, one line at a time.
5. **Look at it in place,** at its real size, to see that it fits and says what the screen shows.
6. **Keep the record in step.** When a name, a number or an approved line changes, change it everywhere it's quoted.

## Reviewing someone else's text

Start with the one test: say what the line fails to tell the player, if anything. Then say which principle it breaks, quote it, and give the fixed version. Don't swap one flourish for another. If the text is the user's own, say what you'd change and why, and leave the change to them unless they ask.
