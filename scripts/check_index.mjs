// Run the application's pure TypeScript index functions with this catalog.
import { execFileSync } from 'node:child_process'
import assert from 'node:assert/strict'
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'

const app = resolve(process.argv[2] ?? '../tukigrowth/application')
const runtime = await import(pathToFileURL(resolve(app, 'lib/ai/assistant/platform-skills-index.ts')))
const source = `
import json, sys
sys.path.insert(0, 'scripts')
from validate import ROOT, validate
print(json.dumps([validate(p) for p in (ROOT/'skills').glob('marketing-*')]))
`
const skills = JSON.parse(execFileSync('python3', ['-c', source])).map(m => ({
  eligibility: {}, ...m, key: m.name, files: [], version: 1
}))
const modules = [...new Set(skills.flatMap(s => s.eligibility.modules ?? []))]
const sections = new Set(['general', ...skills.flatMap(s => s.eligibility.sections ?? [])])
const profiles = new Map()
for (let mask = 0; mask < 2 ** modules.length; mask++) {
  const active = new Set(modules.filter((_, i) => mask & (1 << i)))
  const eligible = skills.filter(s => !s.eligibility.modules?.length || s.eligibility.modules.some(m => active.has(m)))
  profiles.set(eligible.map(s => s.key).join(','), active)
}
for (const modules of profiles.values()) {
  for (const section of sections) {
    const eligible = runtime.eligiblePlatformSkills(skills, { modules, section, level: 'beginner' })
    const index = runtime.buildPlatformSkillsSection(eligible, section)
    for (const s of skills) {
      const { modules: enabled, sections } = s.eligibility
      const available = (!enabled?.length || enabled.some(m => modules.has(m))) &&
        (!sections?.length || s.loading.mode === 'section' || sections.includes(section))
      assert.equal(index.includes('- ' + s.key + ': '), available, s.key)
      assert.equal(index.includes('summary for this section: ' + s.key + '\n'),
        Boolean(available && sections?.includes(section) && s.loading.mode === 'section'))
    }
  }
}
console.log(profiles.size, 'distinct module profiles ×', sections.size, 'sections passed')
