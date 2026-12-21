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

These are HTML mockups from single runs per brief, scored by reading them and by the checkers below. The skills have not yet been measured on screens built in an engine.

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

`writing-game-text` gets better with a project's own details: fill in the three lists at the top of `scripts/check_text.py` (names the game doesn't use, design words players never see, banned terms) and the approved lines and voices in `references/calibration.md`. Do that in a copy inside the project, so updates to the plugin don't overwrite it.

## The checkers

Both need Python 3.10 or newer and nothing else.

- `check_ui.py` reads a list of on-screen labels, one per line, and flags the ones that explain instead of naming.
- `check_text.py` checks game text by kind (`--kind ui`, `help`, `description`, `message`, `sign`, `spoken`) for length and for the patterns in `references/patterns.md`.

```
$ printf 'Equip\nYou can bring up to 4 friends\n' | python skills/designing-game-ui/scripts/check_ui.py -
stdin:2: FAIL: 7 words, over 3: a label is a name, a verb or a glyph and a verb  | You can bring up to 4 friends
2 strings, 1 fail, 0 kept with a reason
```

Run their tests with `python -m unittest discover tests`.

## License

MIT
