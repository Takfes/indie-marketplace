# mods

Claude Code mods: changes to Claude Code's own behaviour and interface. One folder per
mod, each its own plugin. `mods-bundle/` holds no code; it only lists the others as
dependencies, so one command installs them all:

```
/plugin install mods-bundle@indie-marketplace
```

Restart Claude Code afterwards. Needs Claude Code 2.1.347 or newer. Installing or updating
dependencies through an update needs 2.1.319 or newer.

"You should know" is built into Claude Code, so it can't be listed as a dependency:

```
/plugin enable cc-plugin-you-should-know@builtin
```

## What you get

| Mod | What it does | Command | Author and licence |
|---|---|---|---|
| `brain-dump` | Rewrites long dictated prompts into a brief | | ours |
| `filetree` | File tree with git status and what Claude is touching | `/filetree` | [Kurt Buhler](https://github.com/data-goblin/claude-code-filetree), MIT |
| `savvy-progress` | Progress bar and subagent panel | `/agents-info` | [johnnyvizz](https://github.com/JohnnyVizz/claude-kit), MIT |
| `cache-tax` | Shows the cost of a cold cache, can keep it warm | `/keepwarm` | [Karan Bansal](https://github.com/karanb192/cache-tax), MIT |
| `blast-radius` | Holds risky shell commands until you approve | | [Anthropic playground](https://github.com/anthropics/claude-code-playground), Apache-2.0 |
| `replay-theater` | Steps through the last turn's edits | `/replay` | [Anthropic playground](https://github.com/anthropics/claude-code-playground), Apache-2.0 |
| `skins` | New look for tool rows and replies, usage band, skins | `/skin` | [hellosverre](https://github.com/hellosverre/claude-skins), MIT |
| `chat-inventory` | To-dos, connectors, skills and files in this chat | `/inventory` | [Ben AI, via kasuken](https://github.com/kasuken/claude-mods), no licence: linked |
| `mods-panel` | Lists installed mods | `/mods` | [Ben AI, via kasuken](https://github.com/kasuken/claude-mods), no licence: linked |

Two defaults are changed from the authors' own: filetree's **Follow work** and cache-tax's
**Auto keepwarm** start off. Change them in `/config`.

`skins` turns its **noir** look on at install: `/skin <name>` changes it and `/skin off`
brings back Claude Code's own. Ignore the update commands in its own README; this copy
updates like the others here. It still asks GitHub once a day for the author's latest
version number, but shows no notice.

The `/mods` panel can switch `chat-inventory` on and off. For the others use `/plugin`.
The bundle needs all its members enabled, so to drop one, remove it from the list in
`bundles.yaml`. Uninstalling `mods-bundle` leaves the others in place; `claude plugin prune` removes them.

## Updating a third-party mod

`bundles.yaml` records each mod's repo and exact commit (`ref:` for copies, `sha:` for
links). Change the commit, run `./build.py`, and review the diff before merging: mods run
with your permissions. Each copied mod's `SOURCE.md` lists what was changed here.

## Adding a mod

1. Add a plugin to `bundles.yaml` with `dir: mods/<name>` (and a `vendor:` or `link:`
   block if it isn't yours), and add its name to `mods-bundle`'s `dependencies`.
2. Run `./build.py`.
3. For your own mod, write `plugins/mods/<name>/hooks/` (see `brain-dump`), then check it
   with `claude plugin validate` and `claude plugin test`.

---

## brain-dump

Catches long, voice-dictated brain dumps before Claude processes them, asks up to three
clarifying questions in the normal question dialog, then rewrites the prompt into:

- **Task**
- **Why**
- **Guardrails**
- **Done looks like**

Your original words are attached as hidden context, so nothing is lost.

**Left alone:** prompts under 120 words; slash commands; prompts you didn't type
(background notifications, other sessions, scheduled tasks); any prompt starting with
`raw:` (the prefix is removed and the rest is sent as typed).

**Escape hatches:** press **Esc** on any question to send your prompt exactly as typed.
If a model call fails, the prompt is sent as typed and a dim line says why.

**Settings** (top of `brain-dump/hooks/mod.ts`):
- `MIN_WORDS` (120): length that counts as a brain dump
- `RAW_PREFIX` (`raw:`): skip prefix
- `MODEL` (`sonnet`): model for the questions and the rewrite (`haiku` is faster and cheaper)

Each brain dump costs two small model calls, counted in `/cost`.
