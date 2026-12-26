# mods

Claude Code mods: changes to Claude Code's own behaviour and interface, written as one
hooks module (`hooks/register.ts`) that loads each mod from its own folder under `hooks/`.
Installing this plugin turns on every mod listed below.

```
/plugin install mods@indie-marketplace
```

## Adding a mod

1. Create `hooks/<mod-name>/mod.ts` exporting a `Register` function (`registerXyz`),
   plus any helpers and a `*.test.ts` beside it.
2. Import it in `hooks/register.ts` and call it by name inside `register`
   (the engine refuses calls through a variable, so no loop over a list).
3. Add a section for it below, then check it:
   `claude plugin validate plugins/mods` and `claude plugin test plugins/mods`.

Everything here is hand-authored and edited in place: `build.py` only regenerates
`.claude-plugin/plugin.json` and the marketplace entry, from `bundles.yaml`.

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

**Settings** (top of `hooks/brain-dump/mod.ts`):
- `MIN_WORDS` (120): length that counts as a brain dump
- `RAW_PREFIX` (`raw:`): skip prefix
- `MODEL` (`sonnet`): model for the questions and the rewrite (`haiku` is faster and cheaper)

Each brain dump costs two small model calls, counted in `/cost`.
