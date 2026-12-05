import { test } from 'node:test';
import assert from 'node:assert/strict';
import { rytifyTools } from '../dist/index.js';

const base = process.env.RYTIFY_BASE_URL;
test('tool names', () => {
  assert.deepEqual(Object.keys(rytifyTools()), ['getProfile', 'searchFacts', 'getFact']);
});
test('getProfile exact and ambiguous', { skip: !base }, async () => {
  const t = rytifyTools({ baseUrl: base });
  const sap = await t.getProfile.execute({ subject: 'SAP' }, { toolCallId: '1', messages: [] });
  assert.equal(sap.resolution.status, 'exact');
  const c = await t.getProfile.execute({ subject: 'Continental' }, { toolCallId: '2', messages: [] });
  assert.equal(c.resolution.status, 'ambiguous');
});
