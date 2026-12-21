# Game dev skills

Skills for Claude Code and other agents that read `SKILL.md` files, for the parts of making a game that agents tend to get wrong. They work with any engine and any art direction, and a project's own theme, type sizes and voices always come first.

| Skill | Use it for |
|---|---|
| [`designing-game-ui`](skills/designing-game-ui/SKILL.md) | Menus, HUDs, inventories, shops, logs and their mockups. It decides what a screen must show before drawing anything, then keeps it to pictures first and few words, with nothing on screen without a job, text sized for where the player sits, and a focus nobody can miss. A screen's rules go in the notes beside it, not on the screen. |
| [`writing-game-text`](skills/writing-game-text/SKILL.md) | Item descriptions, dialogue, quest text, hints, tutorials and messages. The text says what the player needs, once, in plain words; characters keep their own voice, menus have none, and hints never give the puzzle away. |

Use them together: the first decides whether a screen needs words at all, and the second makes the words it keeps read well.

## How they work

There are no checkers or word lists. Each skill gives a few general principles, with one example each.

**Before drawing,** `designing-game-ui` writes a short brief (genre, pace, platform, input, where the player sits, what they already know, the decision the screen is for). Then it lists every piece of information the screen could carry, ranks it, and puts each item always on screen, shown when it matters, one press away, or not on this screen. Then it sketches the flow and controller navigation. At the start it offers to go over these with you before drawing, and a full pass that adds every state of the screen (empty, locked, full, a long translated string) and the riskiest assumptions with a cheap test for each. With no one to ask, it goes straight through and writes its guesses in the notes.

**Before showing anything,** both skills ask for a fresh read: an agent that hasn't seen the brief or the notes looks at the finished screen or text as a player would, and says what it understood, what it had to look at twice and what it could do without. What the fresh reader missed or would skip gets fixed. It stands in for players, not for a playtest.

## What they change

Each pair below is the same brief given to an agent twice, once with no skills and once with both. Neither was told what size its text came out at.

![Three game screens, each made without the skills and with them](docs/images/before-after.jpg)

- **Fewer words, and a clear first thing.** The pause map went from 91 words to 23, the card reward from 161 to 75 and the farm summary from 98 to 46. Each skilled screen leads with the top of its ranked list: the map itself, the three cards, the day's earnings.
- **Text that reads from where the player sits.** Without the skills, the TV map's text came out at about 17 px cap height at 1080p and the card screen's labels at 9 to 11 px. With them, the TV screens stayed at 18 px or more and the desk-played card screen at 16 px or more.
- **No filler.** "The spoils are yours", "COLLECTED" twice and a legend for icons the cursor already names are gone.
- **What it still gets wrong.** The skills lean towards moving things one press away: the map moved mask shards to the Inventory tab, and the farm screen dropped item names in favour of icons. Each choice was explained only in the notes, so the skill now also asks the agent to say so when it hands the screen over.

These are HTML mockups from single runs per brief. The skills have not yet been measured on screens built in an engine, or with real players.

## Install

**As a Claude Code plugin:**

```
/plugin marketplace add bouscs/game-dev-skills
/plugin install game-dev-skills@game-dev-skills
```

**Or copy the skills** into one project's `.claude/skills/`, or into `~/.claude/skills/` for every project:

```
git clone https://github.com/bouscs/game-dev-skills
cp -r game-dev-skills/skills/* ~/.claude/skills/
```

The agent picks the skills up by itself when it works on a game's screens or text.

Both skills defer to what a project already has: its UI theme and type sizes, its names, its written voices and its approved lines. Keep those in the project, where the agent will read them.

## License

MIT
