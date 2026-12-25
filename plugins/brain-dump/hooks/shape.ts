/** Pure helpers for the brain-dump mod: no `$`, so tests can call them directly. */

export type Question = { question: string; header?: string; options: string[] }

export const MAX_QUESTIONS = 3

export const wordCount = (text: string): number =>
  text.trim().split(/\s+/).filter(Boolean).length

export const QUESTION_SYSTEM = `You help turn a rambling, voice-dictated request into a clear brief for a coding/work assistant.
Read the brain dump and find the 1-${MAX_QUESTIONS} gaps or contradictions that most change what should be done
(scope, priority, constraints, what "done" means). Skip anything the dump already settles.

Reply with ONLY a JSON array, no prose, no code fences:
[{"question": "...?", "header": "<=12 chars", "options": ["...", "..."]}]
- Each question is specific, ends with "?", and has 2-4 short, distinct options.
- Never include an "Other" option; the dialog adds free text itself.
- If nothing important is unclear, reply [].`

export const REWRITE_SYSTEM = `You rewrite a voice-dictated brain dump into a clear prompt for an AI assistant, in the user's voice (first person).
Keep every concrete detail (names, files, numbers, preferences). Drop filler, repetition and false starts.
Where the dump contradicts itself, follow the user's later statement or their clarification answer.
Do not add requirements the user did not express. Do not answer or perform the task.

Reply with ONLY the rewritten prompt, in exactly this markdown structure:
## Task
## Why
## Guardrails
## Done looks like
Use short bullets under Guardrails and Done looks like. If a section has nothing, write "None stated."`

/** Reads the model's question list leniently; anything malformed is dropped. */
export function parseQuestions(text: string): Question[] {
  const match = text.match(/\[[\s\S]*\]/)
  if (!match) return []

  let parsed: unknown
  try {
    parsed = JSON.parse(match[0])
  } catch {
    return []
  }
  if (!Array.isArray(parsed)) return []

  const questions: Question[] = []
  for (const item of parsed) {
    if (!item || typeof item !== 'object') continue
    const { question, header, options } = item as Record<string, unknown>
    if (typeof question !== 'string' || !question.trim() || !Array.isArray(options)) continue

    const labels = [...new Set(
      options
        .filter((o): o is string => typeof o === 'string' && o.trim() !== '')
        .map(o => o.trim())
        .filter(o => o.toLowerCase() !== 'other'),
    )].slice(0, 4)
    if (labels.length < 2) continue

    const q = question.trim()
    questions.push({
      question: q.endsWith('?') ? q : `${q}?`,
      header: typeof header === 'string' && header.trim() ? header.trim().slice(0, 12) : undefined,
      options: labels,
    })
    if (questions.length === MAX_QUESTIONS) break
  }
  return questions
}

export function buildRewritePrompt(dump: string, answers: readonly { question: string; answer: string }[]): string {
  const clarifications = answers.length
    ? answers.map(a => `Q: ${a.question}\nA: ${a.answer}`).join('\n\n')
    : '(none)'
  return `<brain_dump>\n${dump}\n</brain_dump>\n\n<clarifications>\n${clarifications}\n</clarifications>`
}
