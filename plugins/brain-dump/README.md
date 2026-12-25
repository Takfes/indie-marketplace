# brain-dump

Catches long, voice-dictated brain dumps before Claude processes them, asks up to three clarifying
questions in the normal question dialog, then rewrites the prompt into:

- **Task**
- **Why**
- **Guardrails**
- **Done looks like**

Your original words are attached as hidden context, so nothing is lost.

## What it leaves alone
- Prompts under 120 words
- Slash commands, and prompts not typed by you (background notifications, other sessions, scheduled tasks)
- Any prompt starting with `raw:` (the prefix is removed and the rest is sent as typed)

## Escape hatches
- Press **Esc** on any question: your prompt is sent exactly as typed.
- If a model call fails, the prompt is sent as typed and a dim line says why.

## Settings (top of `hooks/register.ts`)
- `MIN_WORDS` (120): length that counts as a brain dump
- `RAW_PREFIX` (`raw:`): skip prefix
- `MODEL` (`sonnet`): model for the questions and the rewrite (`haiku` is faster and cheaper)

Each brain dump costs two small model calls, counted in `/cost`.
