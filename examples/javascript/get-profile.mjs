// Look up a verified profile on rytify (https://rytify.com).
// Usage: node get-profile.mjs SAP
// Data returned by rytify is governed by https://rytify.com/terms (not by this repository's MIT license).

const BASE_URL = process.env.RYTIFY_BASE_URL ?? 'https://rytify.com';

export async function getProfile({ subject, lei, domain, jurisdiction } = {}) {
  const params = new URLSearchParams(Object.entries({ subject, lei, domain, jurisdiction }).filter(([, v]) => v));
  if (![...params.keys()].length) throw new Error('Give subject, lei or domain.');
  const headers = { Accept: 'application/json' };
  if (process.env.RYTIFY_KEY) headers['x-rytify-key'] = process.env.RYTIFY_KEY; // optional free key
  const res = await fetch(`${BASE_URL}/api/profile?${params}`, { headers });
  if (!res.ok) throw new Error(`rytify answered HTTP ${res.status}`);
  return res.json();
}

const subject = process.argv[2] ?? 'SAP';
const data = await getProfile({ subject });
const { status, candidates = [] } = data.resolution ?? {};

if (status === 'ambiguous') {
  // Never guess: ask the user or call again with a candidate's slug, lei or domain.
  console.log('Several subjects match:');
  for (const c of candidates) console.log(`  - ${c.name} (slug: ${c.slug})${c.lei ? ` LEI ${c.lei}` : ''}`);
} else if (status !== 'exact') {
  console.log(data.hint ?? 'Not found.');
} else {
  console.log(`${data.entity.name} - ${data.entity.page}\n`);
  for (const [field, f] of Object.entries(data.facts ?? {})) {
    console.log(`${field.padEnd(18)} ${f.trust.padEnd(10)} ${f.statement}`);
    console.log(`${''.padEnd(18)} source: ${f.source?.url ?? ''}`);
  }
  for (const a of data.alerts ?? []) console.log(`\nALERT ${a.type} (${a.field}): ${a.note}`);
  console.log(`\n${data.meta.cite}`);
}
