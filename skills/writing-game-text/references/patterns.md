# Patterns that mark text as machine-written

Read a draft against this list one sentence at a time. Section A comes first because it is the commonest fault in drafted game text: the text doesn't say what it needs to say. Section B is about sentence shapes. The fix column gives the default. The one test in SKILL.md overrides it when a real speaker would actually talk that way (a sign on a notice board is terse because signs are).

Every example below is a short line invented for an ordinary game: an RPG shop, a quest log, a tutorial prompt, a sign, an NPC. None of them is approved text.

The tags `[p1]` to `[p34]` are the ones `scripts/check_text.py` prints. It can only see the shapes a pattern match finds; the other patterns take a reader. The numbers p30 to p34 came after the first 29, which is why they follow p9.

## A. Does it say what the player needs to know?

| # | Pattern | Example | Fix |
|---|---|---|---|
| 1 | **The missing fact.** The line has a job (a description says what the thing does; a button says what pressing it does; a message says what happened and why), and it doesn't do it | Shop description: "A sturdy shield for any traveler." Nothing says what it blocks or how well. Message: "You can't do that." (why not?) | Write the job down first: "after this line the player knows ___ and will ___". Then check that the line does it: "You can't rest here while enemies are nearby." |
| 2 | **A cost without the number** | "Sells potions for a few coins." "Pricey, but worth it." "Costs extra." | Say the price: "Costs 25 gold." If the number can change with tuning, say where the price is shown ("the price is on the tag") or note where the line is quoted (SKILL.md, step 8) so tuning updates it. |
| 3 | **A vague amount, time or thing** | "Sometimes drops something." "Takes a while to recharge." "Reacts to things nearby." | Say the real amount, the real thing and the real moment: "Recharges in 8 seconds." "Wakes up when you step within 3 tiles of it." |
| 4 | **The riddle hint.** A line meant to hint at a rule that the player has to decode | A gauntlet's description: "Strength for those who ask." | Even in a sign's or a character's voice, say the effect plainly, in the things the player sees: "Lets you lift boulders and throw them." This is about the rules of the game's systems, which are always said plainly. The solution to one particular puzzle is a different case (p33). |
| 5 | **An unclear "they" or "it"** | "Show the ring to the guard. It opens the gate when it sees it." (what opens, and who sees what?) | Name the thing again: "Show the ring to the guard, and the guard opens the gate." Repeating a noun is not a style fault. |
| 6 | **Idioms that clash with game words, and private slang** | "Press on to the next area." (press is what you do to a button) "Light work for a mage." (in a game where light is an element) "Needs a handshake from the lever." | Plain words. Never use a figure of speech built on one of the game's own verbs, systems or stats: in many games that means press, charge, burn, freeze, stun, light, heavy, critical, level. |
| 7 | **Two names for one thing** | "gold" and "coins"; "quest" and "mission"; "health" and "HP" | Use the name the screen shows, every time. Reusing a name is clear, not repetitive. The checker's list for this, `WRONG_NAMES` at the top of `check_text.py`, starts empty for each game to fill. |
| 8 | **Design words in player text; mechanics named in a sign or a line of dialogue** | Tooltip: "Applies Burn for 3 ticks." (a tick is the engine's word, not the player's) A sign: "Interact with the lever to toggle the gate." (a menu's words in the world) | Menu and tooltip text says what the player sees: "Burns the target for 3 seconds." A sign or a line of dialogue says what the player will see and do in the world ("Pull the lever and the gate opens"), and never uses the interface's words (interact, toggle, cooldown) or the engine's (tick, spawn, hitbox). The checker's list for this, `DESIGN_WORDS`, starts empty for each game to fill. |
| 9 | **Stakes without the consequence** | "Careful, this could cause problems!" "This can't end well." | Say what happens: "Selling this sword also sells the 2 gems set in it." |
| 30 | **Describing what isn't there** | A wolf's description: "Its white coat hides it in the snow." (the sprite's coat is grey, and wolves don't hide) | Look at the sprite or the model before describing it, and check the behavior in the game's data. |
| 31 | **Restating what the screen already shows** | "Iron Sword. Costs 120 gold." beside a price tag that says 120 | The text ends where the art and the numbers already speak. |
| 32 | **The inventory list:** things and numbers run together as a list in prose | "Potions 3, ethers 2, keys 1." | Don't list. A number the screen already shows stays out of the prose. One number that matters goes in a sentence: "You can carry 10 potions." |
| 33 | **Solving the puzzle in the text.** The opposite of the missing fact: a hint that lays out every step, so there is nothing left to find | A sign: "Push the block onto the switch, light the east torch, step on the plate, and the door opens." | Write the reminder that people who already knew the answer would leave each other, and name the effect, not the object: "The door wants weight and fire." How a thing works is said plainly (p4); the way through this puzzle is not said at all. |
| 34 | **The subjectless fragment,** and stacks of them: a sentence that drops its subject and starts on the verb, often two or three in a row of the same shape | "Charges forward. Stuns on hit." "Flies at night. Drains health." | One whole sentence that names the thing: "A charge that stuns the first enemy it hits." "A bat that comes out at night and drains your health with each bite." |

## B. Shapes that read as model-written

| # | Pattern | Example | Fix |
|---|---|---|---|
| 10 | **Call and negation**, and its cousins. A statement, then a short line that turns it around or denies it, timed like a joke. It reads as cheesy. Its cousins: **the "But X? X is Y." pivot**; **the clipped "Not X." / "Only Y."**; **the question answered by a fragment**; **the mirrored pair** | "The key opens the chest. The sword does not." "The bridge is gone. But the river? The river is still there." "The gate stays shut. Only the lever opens it." "Want it open? Pull the lever." "Keys for the locked, bombs for the cracked." | Say both facts in one plain sentence, in the order they matter: "The gate stays shut until you pull the lever beside it." A question in dialogue is fine when the answer carries information; it's the quip-sized answer that makes the snap. |
| 11 | **The dramatic ellipsis.** A pause placed before the last word, a reply that opens on "...", a line that trails off for mood | "I found... nothing." "...the gate is open." "Beyond this door lies..." | Finish the sentence. A real pause in speech is rare and earns its dots; a message never trails off. |
| 12 | **An exclamation on every line**, and the exclamation opener | "Welcome to my shop! Take a look around!" "A chest!" | Cheer comes from what the text notices, not from the punctuation. One exclamation in a text at most, and most texts need none. Open on the news itself: "This chest is locked." |
| 13 | **Telegram sentences** | "Door. Locked. Needs a key." (fine on a notice board sign; wrong anywhere else) | Join them into the sentence a person would say: "The door is locked and needs a key." |
| 14 | **The decorative second sentence:** a plain opener, then a flourish | "Restores 50 HP. A traveler's oldest friend." | Delete it, or replace it with a fact the player needs. |
| 15 | **Epigrams:** the two-adjective opener and the aphorism | "Small and sturdy." "Quick and quiet." "Cool and quiet, like a cave in summer." | Say what the thing is or does: "Blocks one hit, then breaks." |
| 16 | **Negative parallelism**, "not X but Y" | "Not just a key, but a way forward." (models reach for it in descriptions) | State what is true: "Opens one locked door." |
| 17 | **The rule of three** | "Bright, bold, and unforgettable." | One or two, or a list that really is a list. |
| 18 | **A simile per text** | "Hits like a hammer." "Moves as quietly as a cat." | At most one in a whole screen, and only if that speaker talks that way. |
| 19 | **Announcing before saying** | "Here's the thing: the door needs a key." "Fun fact:" "Pro tip:" | Cut it. Say the thing. |
| 20 | **Setup and punchline**, across speakers or at the end of every line | One villager: "Know what's in that cave?" The next: "Nothing good." | One joke per screen at most, and it has to carry a fact. The second speaker adds something new; they don't just top the first. |
| 21 | **Templates, and the same voice for everyone** | Five enemy descriptions that end "...and it never stops"; every villager in the first town quips | Each speaker has their own voice (SKILL.md, Voices). A sentence frame that repeats across rows is a template; rewrite each row from its own facts. |
| 22 | **The doubled clause:** one idea said twice in two balanced halves | "Nobody gets in, and nobody gets out." | Delete the second half. |
| 23 | **The zero-information sentence** | "What a day for an adventure!" "Exciting things await in the next area!" | Ask what the player now knows that they didn't. If nothing, cut it or replace it with the fact. |
| 24 | **Compressed until the meaning's gone** | "When the room is clear, it knows." (who knows what?) | Name who does what to what: "The gate opens when every enemy in the room is defeated." |
| 25 | **A flat run of facts:** one fact per sentence, all the same length, in an order nobody would say them | "This is a Potion. It heals you. It heals 50 HP. You can hold 10." | Order the facts the way the speaker would tell them (what it is, what it does, what to do with it), and join the related ones with because, so, when: "A Potion restores 50 HP, and you can carry up to 10." |
| 26 | **Shouting and stretched words** | "This is SO useful." "Sooo slow." | None in menu and message text. In dialogue, at most one, and only where that speaker would really shout. |
| 27 | **Em dashes** (and en dashes or spaced hyphens standing in for them) | none here; `check_text.py` fails on the dashes | A comma, a period, a colon, parentheses, "so", "and". |
| 28 | **Repetition for weight** | "Every room. Every single room." | Once. |
| 29 | **Meme and reference jokes** | "We're going to need a bigger boat." "Step 3: profit." "It's dangerous to go alone." (a line from another game) | The joke should come from the world and the character, not from the internet or from another game. |

## What the patterns have in common

Most of section B is a line written to land rather than to inform: it's built so the reader reacts on the last word. Section A is the other half of the same habit: when a line is shaped for effect, the facts get squeezed out first. Fix A and most of B fixes itself, because a sentence that has to say what opens the gate, what it costs and where to find it has no room left for a snap.

The one case that runs the other way is p33. A line that must be plain about how a thing works must still leave the answer to a puzzle for the player to find.
