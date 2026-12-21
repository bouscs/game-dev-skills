# Game dev skills

Skills for Claude Code and other agents that read `SKILL.md` files, for the parts of making a game that agents tend to get wrong. They work with any engine and any art direction, and a project's own theme, type sizes and voices always come first.

| Skill | Use it for |
|---|---|
| [`designing-game-ui`](skills/designing-game-ui/SKILL.md) | Menus, HUDs, inventories, shops, logs and their mockups. Little text, pictures first, nothing on screen without a job, type that reads from a couch, and a focus nobody can miss. A screen's rules go in the notes beside it, not on the screen. |
| [`writing-game-text`](skills/writing-game-text/SKILL.md) | Item descriptions, dialogue, quest text, hints, tutorials and messages. The text says what the player needs, characters keep their own voice, hints never give the puzzle away, and the habits that make text read as machine-written stay out. |

Use them together: the first decides whether a screen needs words at all, and the second makes the words it keeps read well.

## What they change

Each pair below is the same brief given to an agent twice, once without the skill and once with it.

**`designing-game-ui`.** Without it, the rules get written on the screen ("Hold up to 3 at once", "Heavy: slows you") in text too small for a TV. With it, the rules are drawn (three clips with one empty, a weight on the hammer's slot) and the explanations move to the notes. The horror screen keeps its own look.

![Two game screens made without the skill and with it](docs/images/ui-skill-before-after.jpg)

**Adding `writing-game-text`.** The layouts barely change; the words do. The blacksmith's greeting gets a voice ("Come in and shut the door, you're letting the heat out"), descriptions say what an item does, and the logbook's description loses its dramatic last beat.

![Two text-heavy screens made with the UI skill alone and with both skills](docs/images/text-skill-before-after.jpg)

These are HTML mockups from single runs per brief, made with an earlier version of the skills. The skills have not yet been measured on screens built in an engine.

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

## How they work

There are no checkers or word lists. Each skill gives a few principles, and ends by asking for a fresh read: an agent that hasn't seen the brief or the notes looks at the finished screen or text as a player would, and says what it understood, what it had to read twice and what it could do without. What the fresh reader missed or would skip is what gets fixed.

## License

MIT
