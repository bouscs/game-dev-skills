# Game dev skills

Skills for Claude Code and other agents that read `SKILL.md` files, for the parts of making a game that agents tend to get wrong. They work with any engine and any art direction, and a project's own theme, type sizes and voices always come first.

| Skill | Use it for |
|---|---|
| [`designing-game-ui`](skills/designing-game-ui/SKILL.md) | Designing or reviewing a game's screens and their mockups: menus, HUDs, inventories, shops, maps, logs. You get screens that show what the player needs, read from where they sit, and look like the game they belong to, not a web app. |
| [`writing-game-text`](skills/writing-game-text/SKILL.md) | Writing or reviewing anything a game says to its players: item descriptions, dialogue, quest text, hints, tutorials, messages. You get text that tells the player something, in the voice of whoever is speaking, without reading as machine-written. |

Use them together: the first decides whether a screen needs words at all, and the second makes the words it keeps read well.

## Before and after

The same brief given to an agent twice, once with no skills and once with both.

![Three game screens, each made without the skills and with them](docs/images/before-after.jpg)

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
