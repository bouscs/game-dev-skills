# Game UI skill

`designing-game-ui` is a skill for Claude Code and other agents that read `SKILL.md` files. It helps an agent design, mock up and review game screens that look like a game and not like a web app: little text, pictures first, type that reads from a couch, and a focus nobody can miss. How a screen's rules work goes in the notes beside it, not on the screen.

It works with any engine and any art direction. A project's own theme and type sizes come first.

## Install

Clone the repo, then copy the skill's folder to where you want it:

- **One project:** `.claude/skills/designing-game-ui/` in that project.
- **Every project on this computer:** `~/.claude/skills/designing-game-ui/`.

```
git clone https://github.com/bouscs/game-ui-skill
cp -r game-ui-skill/skills/designing-game-ui ~/.claude/skills/
```

The agent picks it up by itself when it works on a game's screens. To call it yourself, type `/designing-game-ui`.

## The label checker

`check_ui.py` reads a list of on-screen labels, one per line, and flags the ones that explain instead of naming. It needs Python 3.10 or newer and nothing else.

```
$ printf 'Equip\nYou can bring up to 4 friends\n' | python skills/designing-game-ui/scripts/check_ui.py -
stdin:2: FAIL: 7 words, over 3: a label is a name, a verb or a glyph and a verb  | You can bring up to 4 friends
2 strings, 1 fail, 0 kept with a reason
```

Run its tests with `python -m unittest discover tests`.
