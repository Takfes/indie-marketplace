import { expect, test } from 'claude-code/testing'

import { buildRewritePrompt, parseQuestions, wordCount } from './shape.ts'

const LONG = Array.from({ length: 200 }, (_, i) => `word${i}`).join(' ')

test('word count ignores extra whitespace', async () => {
  expect(wordCount('  one   two\nthree ')).toBe(3)
  expect(wordCount('')).toBe(0)
})

test('questions are parsed leniently and cleaned', async () => {
  const reply = `Sure, here you go:
[
  {"question": "Which part first", "header": "A very long header", "options": ["UI", "API", "Other"]},
  {"question": "Broken?", "options": ["only one"]},
  {"question": "Deadline?", "options": ["Today", "This week", "Today"]},
  {"question": "Scope?", "options": ["Small", "Big"]},
  {"question": "Fourth?", "options": ["a", "b"]}
]`
  const qs = parseQuestions(reply)

  expect(qs.length).toBe(3)
  expect(qs[0]).toEqual({ question: 'Which part first?', header: 'A very long ', options: ['UI', 'API'] })
  expect(qs[1].options).toEqual(['Today', 'This week'])
  expect(qs[2].question).toBe('Scope?')
})

test('a reply that is not JSON gives no questions', async () => {
  expect(parseQuestions('Nothing is unclear.')).toEqual([])
  expect(parseQuestions('[not json')).toEqual([])
  expect(parseQuestions('[]')).toEqual([])
})

test('the rewrite prompt carries the dump and the answers', async () => {
  const p = buildRewritePrompt('do the thing', [{ question: 'When?', answer: 'Today' }])
  expect(p).toContain('<brain_dump>\ndo the thing\n</brain_dump>')
  expect(p).toContain('Q: When?\nA: Today')
  expect(buildRewritePrompt('x', [])).toContain('(none)')
})

test("a plugin's own prompt is never reshaped, however long", async ($, on) => {
  const entered: string[] = []
  on('prompt.submit', (_, e) => {
    entered.push(e.text)
    return { text: e.text }
  })
  on('model.complete', () => {
    throw new Error('the mod should not call the model for a plugin prompt')
  })

  await $.prompt.submit({ text: LONG })

  expect(entered).toEqual([LONG])
})
