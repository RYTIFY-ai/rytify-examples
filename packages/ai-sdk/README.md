# @rytify/ai-sdk

[Vercel AI SDK](https://ai-sdk.dev) tools for [rytify](https://rytify.com), the verified memory for AI. Every fact comes with a trust level (`confirmed`, `likely`, `disputed`), a source link and a date. Companies are covered best (legal name, legal form, LEI, headquarters, official website, parent), with facts from official registers such as GLEIF and SEC EDGAR. When rytify has no verified data or a name is ambiguous, it says so instead of guessing.

No API key and no sign-up are needed.

```bash
npm install @rytify/ai-sdk
```

## Usage

```ts
import { generateText, stepCountIs } from 'ai';
import { rytifyTools } from '@rytify/ai-sdk';

const { text } = await generateText({
  model: 'anthropic/claude-sonnet-5-5',
  tools: rytifyTools(),
  stopWhen: stepCountIs(5),
  system:
    "Answer questions about companies with the rytify tools. Cite the source of every fact. " +
    "If rytify says 'ambiguous' or 'not_found', ask the user instead of guessing.",
  prompt: 'What is the LEI of SAP and where is it headquartered?',
});
```

Tools: `getProfile` (by name, LEI or website domain), `searchFacts` (question or keywords), `getFact` (one fact with evidence chain). Options: `rytifyTools({ detail: 'full' })` adds verbatim quotes, dates and fact ids; `baseUrl`, `timeoutMs`.

rytify is also a remote MCP server at `https://rytify.com/mcp` (Streamable HTTP, no key). More examples: [rytify-examples](https://github.com/RYTIFY-ai/rytify-examples).

Facts with sources only: no prices, no investment, medical or legal advice. Data terms: [rytify.com/terms](https://rytify.com/terms). Code: MIT.
