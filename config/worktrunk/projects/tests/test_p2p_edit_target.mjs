import { test } from 'node:test';
import assert from 'node:assert/strict';
import register from '/home/q/.omp/agent/extensions/p2p-edit-target.js';

const root = '/home/q/dev/work/p2p-frontend';
const linked = '/home/q/dev/work/.worktrees/p2p-frontend/DEV-capitalism-slave-worktrunk-form-check';
function session() {
  const events = new Map();
  register({ on: (name, cb) => events.set(name, cb) });
  const ctx = { cwd: root, sessionManager: { getSessionId: () => 'test' }, agent: { id: 'Main' } };
  return { call: (toolName, input) => events.get('tool_call')({ toolName, input }, ctx),
    input: text => events.get('input')?.({ source: 'interactive', text }, ctx) };
}
test('read root, edit linked path, block a root write or move even after a linked edit', async () => {
  const s = session();
  assert.equal(await s.call('read', { path: 'package.json' }), undefined);
  assert.equal(await s.call('write', { path: linked + '/file.vue' }), undefined);
  assert.equal((await s.call('write', { path: 'lib/new.vue' }))?.block, true);
  assert.equal((await s.call('edit', { input: `*** Begin Patch\n[${linked}/test.ts#ABCD]\nMV ${root}/bad.ts\n*** End Patch` }))?.block, true);
});
test('only an explicit direct-dev directive for this prompt permits root source writes', async () => {
  const s = session();
  s.input('Не работай прямо в dev');
  assert.equal((await s.call('edit', {path: 'file.vue'}))?.block, true);
  s.input('В корневом dev: исправь этот файл');
  assert.equal(await s.call('edit', {path: 'file.vue'}), undefined);
  s.input('Следующая задача');
  assert.equal((await s.call('write', {path: 'file.vue'}))?.block, true);
  s.input('Работай сразу в деве');
  assert.equal(await s.call('write', {path: 'lib/test.vue'}), undefined);
});
