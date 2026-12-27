import type { Register } from 'claude-code'

import { registerBrainDump } from './mod.ts'

export const register: Register = (on, options) => {
  registerBrainDump(on, options)
}
