import type { Register } from 'claude-code'

import { registerBrainDump } from './brain-dump/mod.ts'

/**
 * The mods plugin's one hooks module (a plugin names exactly one in hooks.json).
 * Each mod lives in its own folder under hooks/ and exports a Register function.
 * To add a mod: create hooks/<mod-name>/mod.ts, import its function here and call
 * it by name below. The engine only loads calls to functions imported or declared
 * by name, so a loop over a list of mods is refused.
 */
export const register: Register = (on, options) => {
  registerBrainDump(on, options)
}
