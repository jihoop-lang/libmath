// Exercise the playground's in-memory WASI filesystem using the built assets.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'

const read = name => readFileSync('out/libmath-site/dist/' + name)
globalThis.self = globalThis
globalThis.fetch = async name => new Response(read(name))
await import('../out/libmath-site/dist/worker.js')

async function compile(data) {
  let result
  globalThis.postMessage = message => { result = message }
  await self.onmessage({data})
  return result
}

const examples = JSON.parse(read('examples.json'))
// The category modules also reach sets.jhp via ../foundations/.
examples['mixed.jhp'] = 'import "@libmath/foundations/sets.jhp" *\n' + examples['examples/yoneda.jhp']
for (const [name, source] of Object.entries(examples)) {
  const result = await compile({name, source})
  assert.equal(result.error, 0, name + '\n' + result.output)
  assert.equal(result.status, 0, name)
  if (name === 'mixed.jhp') assert.match(result.output, /^identity    on   off\n/)
  if (name === 'examples/switches.jhp') assert.equal(result.output, 'false true false\n')
  if (name === 'examples/lamps.jihoop') assert.equal(result.output, '5\n6\n5\n')
  if (name === 'examples/derived.jhp') assert.match(result.output, /2 +e +0 +0 +1\n$/)
  if (name === 'examples/shift.jhp') assert.match(result.output, /\(1,0\) +0 +1\n\(0,1\) +0 +0\n/)
  if (name === 'examples/scheme.jhp') assert.match(result.output, /\(1,1\)   \{L, R\}  \(1,1\)\n$/)
  if (name === 'examples/cardinal.jhp') assert.match(result.output, /diagonal  0100\nmissing   1011\n$/)
}
console.log('Playground examples and mixed library paths passed')
