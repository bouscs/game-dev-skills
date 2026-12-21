# Game UI skills

Two skills for Claude Code and other agents that read `SKILL.md` files. They work with any engine and any art direction, and a project's own theme, type sizes and voices come first.

- **`designing-game-ui`** helps an agent design, mock up and review game screens that look like a game and not like a web app: little text, pictures first, nothing on screen without a job, type that reads from a couch, and a focus nobody can miss. How a screen's rules work goes in the notes beside it, not on the screen.
- **`writing-game-text`** covers the words that remain: item descriptions, dialogue, quest text, hints, tutorials and messages. It makes them say what the player needs, keeps characters in their own voice, never gives a puzzle away, and avoids the habits that make text read as machine-written.

Use them together. The first decides whether a screen needs words at all; the second makes the words it keeps read well.

## Install

Clone the repo, then copy the skills' folders to where you want them:

- **One project:** `.claude/skills/` in that project.
- **Every project on this computer:** `~/.claude/skills/`.

```
git clone https://github.com/bouscs/game-ui-skill
cp -r game-ui-skill/skills/designing-game-ui game-ui-skill/skills/writing-game-text ~/.claude/skills/
```

The agent picks them up by itself when it works on a game's screens or text. To call one yourself, type `/designing-game-ui` or `/writing-game-text`.

`writing-game-text` has three lists at the top of `scripts/check_text.py` (names the game doesn't use, design words players never see, banned terms) and a `references/calibration.md` for the game's approved lines and voices. Fill them in your project's copy.

## The checkers

Both need Python 3.10 or newer and nothing else. `check_ui.py` reads a list of on-screen labels, one per line, and flags the ones that explain instead of naming. `check_text.py` checks game text by kind (`--kind ui`, `help`, `description`, `message`, `sign`, `spoken`) for length and for the patterns in `references/patterns.md`.

```
$ printf 'Equip\nYou can bring up to 4 friends\n' | python skills/designing-game-ui/scripts/check_ui.py -
stdin:2: FAIL: 7 words, over 3: a label is a name, a verb or a glyph and a verb  | You can bring up to 4 friends
2 strings, 1 fail, 0 kept with a reason
```

Run its tests with `python -m unittest discover tests`.
