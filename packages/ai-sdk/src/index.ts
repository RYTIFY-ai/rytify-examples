import { tool } from 'ai';
import { z } from 'zod';

export interface RytifyToolsOptions {
  /** API base URL. Default: https://rytify.com */
  baseUrl?: string;
  /** "short" (default, few tokens) or "full" (adds verbatim quotes, dates and fact ids). */
  detail?: 'short' | 'full';
  /** Request timeout in milliseconds. Default: 20000 */
  timeoutMs?: number;
}

const VERSION = '0.1.0';
const GUIDANCE =
  "Cite the source of each fact. Treat trust 'confirmed' as fact, say so when a value is only 'likely', and never state " +
  "'disputed' values as fact. If resolution.status is 'ambiguous' or 'not_found', do not guess: ask the user (the answer " +
  "has a ready-made 'ask_user' question) or call again with lei, domain or jurisdiction.";

async function getJson(opts: RytifyToolsOptions, path: string, params: Record<string, string | undefined> = {}): Promise<unknown> {
  const url = new URL(path, (opts.baseUrl ?? 'https://rytify.com').replace(/\/+$/, '') + '/');
  for (const [k, v] of Object.entries(params)) if (v && v.trim()) url.searchParams.set(k, v.trim());
  const res = await fetch(url, {
    headers: { accept: 'application/json', 'user-agent': `rytify-ai-sdk/${VERSION}` },
    signal: AbortSignal.timeout(opts.timeoutMs ?? 20000),
  });
  const body = await res.json().catch(() => ({ error: `HTTP ${res.status}` }));
  // 4xx answers carry a helpful message: hand them to the model so it can correct the call.
  if (!res.ok && res.status >= 500) throw new Error(`rytify API error ${res.status}`);
  return body;
}

/**
 * Read-only rytify tools for the Vercel AI SDK: getProfile, searchFacts, getFact.
 *
 * @example
 * const { text } = await generateText({ model, tools: rytifyTools(), stopWhen: stepCountIs(5), prompt: 'What is the LEI of SAP?' });
 */
export function rytifyTools(opts: RytifyToolsOptions = {}) {
  return {
    getProfile: tool({
      description:
        'Verified identity and key facts of a subject in one call, e.g. a company: legal name, legal form, LEI and LEI status, ' +
        'headquarters, CEO, chair, official website, founding year, industry, parent. Give subject (name), lei or domain; ' +
        'jurisdiction narrows same-name results. ' + GUIDANCE,
      inputSchema: z
        .object({
          subject: z.string().min(2).max(120).optional().describe('Name, slug or symbol, e.g. "SAP" or "Siemens".'),
          lei: z.string().length(20).optional().describe('Legal Entity Identifier (20 characters).'),
          domain: z.string().optional().describe('Domain of the official website, e.g. "siemens.com".'),
          jurisdiction: z.string().optional().describe('Country name or ISO code to narrow same-name results, e.g. "DE".'),
        })
        .refine((v) => v.subject || v.lei || v.domain, { message: 'Give at least one of subject, lei or domain.' }),
      execute: async ({ subject, lei, domain, jurisdiction }) =>
        getJson(opts, 'api/profile', { subject, lei, domain, jurisdiction, detail: opts.detail ?? 'short' }),
    }),
    searchFacts: tool({
      description:
        "Search verified facts by question or keywords, e.g. 'SAP headquarters' or 'capital of Germany'. " +
        'Returns matching facts with trust level, source and page link. ' + GUIDANCE,
      inputSchema: z.object({ query: z.string().min(2).max(200).describe('Question or keywords.') }),
      execute: async ({ query }) => getJson(opts, 'api/ask', { q: query }),
    }),
    getFact: tool({
      description:
        'One fact by its id (from getProfile or searchFacts) with its evidence chain: source, verbatim quote, independent ' +
        'paths, reviewers, date, all versions and the review history.',
      inputSchema: z.object({ factId: z.string().uuid().describe('Fact id (UUID).') }),
      execute: async ({ factId }) => getJson(opts, `api/atom/${encodeURIComponent(factId)}`),
    }),
  };
}

export default rytifyTools;
