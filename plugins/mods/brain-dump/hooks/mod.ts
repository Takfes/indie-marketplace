import type { Register } from 'claude-code'

import { buildRewritePrompt, parseQuestions, QUESTION_SYSTEM, REWRITE_SYSTEM, wordCount } from './shape.ts'

/** Prompts shorter than this many words pass through untouched. */
const MIN_WORDS = 120
/** Start a prompt with this to send it as typed, prefix removed. */
const RAW_PREFIX = 'raw:'
/** Model used for the questions and the rewrite (an alias, like --model). */
const MODEL = 'sonnet'

/** Only prompts the person typed (at the terminal, or via a phone/web bridge) are shaped. */
const HUMAN_ORIGINS = new Set(['composer', 'bridge'])

export const registerBrainDump: Register = on => {
  on('prompt.submit', async ($, e, next) => {
    if (e.command || e.isMeta || !HUMAN_ORIGINS.has(e.origin.kind)) {
      return next(e)
    }

    const trimmed = e.text.trimStart()
    if (trimmed.toLowerCase().startsWith(RAW_PREFIX)) {
      return next({ ...e, text: trimmed.slice(RAW_PREFIX.length).trimStart() })
    }

    const words = wordCount(e.text)
    if (words < MIN_WORDS) {
      return next(e)
    }

    // Work out the rewrite first; `next` is called exactly once, below.
    let brief: string | undefined
    try {
      $.ui.toast(`Brain dump (${words} words): a few questions first. Esc sends it as typed.`)

      const asked = await $.model.complete({
        model: MODEL,
        system: QUESTION_SYSTEM,
        prompt: e.text,
        maxTokens: 1200,
        effort: 'low',
      })
      const questions = asked.isAnswered ? parseQuestions(asked.text) : []

      const answers: { question: string; answer: string }[] = []
      let isDismissed = false
      for (const q of questions) {
        try {
          const answer = await $.ui.ask(q.question, { options: q.options, header: q.header })
          answers.push({ question: q.question, answer })
        } catch {
          isDismissed = true
          break
        }
      }

      if (isDismissed) {
        $.ui.log('brain-dump: questions dismissed, sent your prompt as typed')
      } else {
        const rewritten = await $.model.complete({
          model: MODEL,
          system: REWRITE_SYSTEM,
          prompt: buildRewritePrompt(e.text, answers),
          maxTokens: 2500,
          effort: 'low',
        })
        if (rewritten.isAnswered && rewritten.text.trim()) {
          brief = rewritten.text.trim()
          $.ui.log(`brain-dump: ${words}-word dump reshaped into a brief (${answers.length} answer${answers.length === 1 ? '' : 's'})`)
        } else {
          $.ui.log(`brain-dump: rewrite failed (${rewritten.isAnswered ? 'empty reply' : rewritten.reason}), sent your prompt as typed`)
        }
      }
    } catch (error) {
      $.ui.log(`brain-dump: ${error instanceof Error ? error.message : 'error'}, sent your prompt as typed`)
    }

    if (!brief) {
      return next(e)
    }

    return next({
      ...e,
      text: brief,
      context: [
        ...(e.context ?? []),
        `The brain-dump mod restructured the user's prompt above. Their original words, for anything the brief may have lost:\n\n${e.text}`,
      ],
    })
  })
}
