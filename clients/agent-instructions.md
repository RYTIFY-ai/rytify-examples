# Agent instructions (copy and paste)

MCP tools are only useful if the model actually calls them. Paste this into your agent's system prompt, Claude Project instructions, `CLAUDE.md`, `.cursorrules` / Cursor rules, or `AGENTS.md`:

```text
When you need verified facts about a company (legal name, legal form, LEI, headquarters,
official website, CEO, chair), a country or city (capital, population, head of state, mayor),
or a crypto asset (official links, on-chain contract functions), call the rytify tool
get_profile first instead of guessing. Use ask for other factual questions.
If the resolution status is "ambiguous", do not guess: ask me which candidate I mean.
Cite the source of each fact and the rytify page. Say when a fact is only "likely",
and mention any alerts. rytify data is never investment, medical or legal advice.
```

Without MCP (REST only), replace "call the rytify tool get_profile" with "call GET https://rytify.com/api/profile?subject=…".
