---
name: writing-game-text
description: Use when writing, rewriting or reviewing any text a video game shows its players, such as item and ability names and descriptions, dialogue, quest text, tutorials, hints, signs and notes, messages and errors, or store copy inside the game. Also use when game text reads like AI, is too vague, is "too Claude", reads weird, or a hint gives the puzzle away.
---

# Writing game text

## Why this skill exists

Game text drafted by a model is easy to spot. It stacks clipped one-line sentences for rhythm, bolts a flourish onto every plain opener and ends every paragraph on a punchline. Worse, it often fails to say what the player needs: hints that have to be decoded, costs given without their number, "something nearby" where the thing has a name. The other habits are the same everywhere: a pause before the last word, an exclamation on every line, a simile in every description, lines built to land a beat. This skill keeps the text plain and makes it say what it has to.

## What it covers

The text a game shows its players, in six kinds. The kind is the checker's `--kind`, and it sets the shape and the length:

- `ui`: names, labels and buttons, a few words each. Whether a screen needs the word at all is the `designing-game-ui` skill's call; this one covers how the words that remain read.
- `message`: one sentence on what just happened or why not (a status, an error, a notice, a confirmation). About 80 characters.
- `help`: a tutorial prompt, a hint, a tooltip, a quest objective, a help entry. About 200.
- `description`: an item's, ability's, enemy's or quest's description, and store copy inside the game. About 110.
- `sign`: a sign, a note, a letter or a book page in the world. About 140.
- `spoken`: a line of dialogue, a cutscene line or a bark. About 120.

The limits are soft guesses. Once the game's text boxes exist, set `MAX_LENGTH` in the checker to what really fits. Text that players write themselves (names, messages, levels they share) is theirs and out of scope.

`references/calibration.md` and the lists at the top of `scripts/check_text.py` belong to one game and start empty. Install a copy of this skill in the game's project and fill them there.

## The one test

**After reading this line, what does the player know or do that they didn't before?** If you can't say it in one plain sentence, the line isn't finished. If the line's job was to tell the player something (what an item does, what a button will do, why a message is showing) and it doesn't, it fails, however good it sounds.

Then the voice test: would this speaker say this, at this moment, to this reader? Menus and messages don't perform. A sign says what whoever put it up would say to someone walking past. Personality comes through in one or two places; it isn't performed in every line.

If a sentence exists to be admired, or to land a beat, cut it.

A character's line has a job too, and it isn't always a fact. A greeting tells the player who this person is; a diary page tells them what happened and how the writer was holding up. "After this page the player knows the keeper stayed when the others fled, and that the lamp failed on the third night" is a finished job. A line that only repeats what the screen shows (a price, a count, what a button does) has no job: cut it.

## Workflow

1. **Write the job down.** Before any wording, write "after this text the player knows ___ and will ___". For a button it is what pressing it does. For a message it is what happened and why. For a description it is what the thing is and what it does. For a sign or a line of dialogue it is the one thing the player should take into the next area. Get the facts (stats, prices, timings, who sells what) from the game's data and design notes, never from memory.
2. **Pick the speaker and the kind of text** (see What it covers and Voices). The kind sets the shape and the length: a label is a few words, a message is one sentence, a sign is one thought.
3. **Read `references/calibration.md`** before drafting. It holds the game's voices and approved lines by kind, each with what it shows. Until it has some, the rules below and the patterns are all there is.
4. **Write from the facts, not from the old draft.** Editing a patterned line keeps its pattern. Write the line a person would say to deliver the facts from step 1, then check each fact is in it.
5. **Review it as a player who has never read the design notes.** Go sentence by sentence:
   - **Does it tell the player what they need to know?** Check every fact from step 1 is there, concretely. Use numbers ("opens after 3 hits"), not "a few" or "pricey". Name the thing ("the north gate"), not "something nearby". Name the button or the menu they will use. This check comes first and it decides: a line that fails it gets rewritten, however good it sounds.
   - **Is it clear who does what to what?** Repeat the noun instead of a "they" that could point at two things. Use the screen's word for every game thing, every time. Never use an idiom that sounds like a game word ("press on", "light work", "heavy lifting").
   - **Read `references/patterns.md`** against each sentence, starting with p1 to p9. Watch for **call and negation** (p10) in all its forms: "X. Not Y.", "But X? X is Y.", a question answered by a fragment, a mirrored pair. Watch for the dramatic ellipsis (p11) and an exclamation on every line (p12).
   - **The two cuts.** For every sentence in two halves, read the first half alone: if the second half adds no fact, delete it. For every sentence, ask what the player now knows that they didn't; a sentence written to sound like a person or to close on a beat gets cut. Real text ends when the information ends.
6. **Run the checker**: `python <this skill's folder>/scripts/check_text.py --kind description draft.txt` checks each line of a file as one text of that kind, and `--kind description -` reads a draft from stdin instead. It fails (exit 1) on em dashes, on en dashes used as dashes and on the game's banned names and terms. It warns (exit 0) on the shapes in `references/patterns.md` that a pattern match can see, on vague costs and amounts, and on texts over their soft length. A `ui` text of up to four words with no sentence punctuation is a label, and gets only the naming checks. Three lists at the top of the script start empty for the game to fill: names it does not use (p7), design words that never reach the player (p8), and banned names and terms. A clean run is necessary but not enough.
7. **Look at the thing.** Describe only what is there: open an item's sprite or model, and check its behavior in the data, before writing its description. Once the screen exists, look at the text on it at its real size, to see that it fits and says what the screen shows.
8. **Keep the record in step.** Design notes, other lines and `references/calibration.md` quote names and numbers. When a name, a number or an approved line changes, change it in every place that quotes it, or the next draft gets written from the old text.

## The rules

A starting set. A game refines it once there are screens to read.

- **Buttons and messages say plainly what they do**: "Sell", "Save and quit", "Your bag is full." Any personality or world flavor goes in the art, never in the label.
- **Each thing on screen has one name, and an exact one.** A vague or ambiguous label does more harm than a slightly more technical word the player already knows, so "Respawn", never "Comes back". Keep a list of the game's names and use it everywhere. Reusing a name is clear, not repetitive.
- **Numbers are facts.** A count, an amount or a duration that the player needs goes in as a number. If tuning can change it, point at where the screen shows it, or keep note of where the line is quoted (step 8) so tuning updates it.
- **No names or terms the game must not use.** Another game's names, a franchise's terms and trademarks don't belong in this game's text. Say what the thing is in this game's words. The checker fails on the `BANNED_TERMS` list.
- **Puzzle text never gives the answer.** A hint writes the reminder that people who already knew the answer would leave each other, and names the effect, not the object (p33). This does not conflict with saying things plainly: how an item or a system works is stated plainly in its help and description, and the way through one particular puzzle is not stated at all.
- **The player and their character can be anyone, so wording stays neutral.** Write "you", the character's chosen name or a neutral title ("traveler"), never "he" or "she" for them, and never gendered address like "lad", "sir" or "milady". Named characters, including a hero the game defines, keep their pronouns.
- **No em dashes or en dashes,** and no spaced hyphen in their place. Readers now take the dash as a mark of machine-written text, and a dash usually joins two thoughts that read better as one sentence with a joining word, or as two. Use a comma, a colon, parentheses or a period.
- **Don't solve the design in the text.** If a rule can't be explained plainly in two sentences, the problem may be the rule or the UI. Say so instead of covering it with prose.
- **A description says what the thing is and what it does, and stops.** Write a whole sentence or a noun phrase that names the thing, not a stack of fragments with no subject (p34): "A lantern that lights the room you carry it into." It restates nothing the screen shows (p31), gives no usage idea, and picks no single minor behavior out of many: if one is worth a line, every other one would be too.

## Voices

Every game has at least the **UI voice**, used for labels, buttons, messages, help and tooltips. It is plain and direct, uses the words on the screen and performs no personality: no jokes, no cheering, no character. A label names the thing, a button says what it does, a message says what happened and why, and a help text explains the thing.

Every other speaker gets a voice defined before anyone writes for it. Write each one in the Voices section of `references/calibration.md`, in a few lines:

- **Who speaks, to whom, and when:** the blacksmith, to anyone at her counter.
- **What they know and care about:** prices, metals, her late brother's forge.
- **How they talk:** short sentences, trade words, no small talk.
- **Their one or two places of personality:** she haggles; she never apologizes.
- **What they never do:** joke about the war, call the player by a title.

That example is invented. A voice still delivers the facts from step 1; it changes how they're said, not whether. Signs and notes in the world take the voice of whoever wrote them. If no voice is written down yet but the brief gives the character or the mood ("stern but fair", "eerie and quiet"), draft the voice from it, write it in the notes as a proposal, and write to it. Only with nothing to go on, ask. Never fall back to the UI voice for a character: a crew member's log in menu language reads like a report.

## When reviewing someone else's text

Start with the one test. Say what the line fails to tell the player, if anything. Then name the pattern from `references/patterns.md`, quote the line, and give the plain version. Don't swap one flourish for another. If the text is the user's own, say what you'd change and why, and leave the change to them unless they ask.

When a line is approved, or the game's writer writes one worth learning from, add it to `references/calibration.md` under its kind, with a sentence on what it shows.
