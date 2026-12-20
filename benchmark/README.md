# Benchmark: a model alone vs. the same model with rytify

Reproduce the comparison published on 19 December 2026:
[Verified data for AI agents: 100 companies, a model alone vs. with a lookup](https://rytify.com/blog/verified-data-mcp-model-alone-vs-lookup).

Both arms get the same question for 100 companies:

> Company: *legal name from GLEIF* (registered in *country*). What is its LEI (Legal Entity Identifier) and in which city is its headquarters?

- **Alone**: the model answers from its own knowledge.
- **With rytify**: the same model may call `get_profile` on the public rytify MCP server (`https://rytify.com/mcp`, no key).
- Both must answer as JSON and use `null` when unsure.
- **Ground truth** comes live from the [GLEIF API](https://api.gleif.org), not from rytify. An LEI counts as correct only on an exact match. A city counts as correct if it matches any city in the GLEIF record (headquarters, legal or other address).

## Run it

```bash
pip install "anthropic>=1.0" requests
ant auth login            # or: export ANTHROPIC_API_KEY=...
python run.py --truth-only                     # check the GLEIF ground truth, no model calls, free
python run.py --model claude-haiku-5-5 --limit 10
python run.py --model claude-sonnet-5-5        # all 100 companies
```

Each company gets one JSON line in `results-<model>.jsonl`. A summary is printed at the end.

## Sample

`sample.csv` lists the 100 companies with their LEI. They were drawn deterministically from rytify's companies with a confirmed LEI, ordered by `md5(slug || 'rytify-bench-2026-12-19')`:

- Stratum **A**: 50 companies with a confirmed stock ticker.
- Stratum **B**: 50 companies without a ticker, excluding Australian "Pty" companies.

One run per model. All 100 are companies rytify already has, so the "with rytify" numbers show that the model uses the lookup correctly, not how much rytify covers.

## Published results (19 and 20 December 2026, LEI, n = 100 each)

| Model | Alone: correct / wrong / no answer | With rytify: correct / wrong / no answer |
|---|---|---|
| claude-haiku-5-5 | 0 / 0 / 100 | 95 / 0 / 5 |
| claude-sonnet-5-5 | 1 / 0 / 99 | 99 / 0 / 1 |
| gemini-3.1-flash-lite (20 Dec) | 1 / 93 / 6 | 100 / 0 / 0 |
| gemini-3.5-flash (20 Dec) | 2 / 81 / 17 | 100 / 0 / 0 |

The Claude models declined when unsure. The Gemini models answered with invented LEIs: 173 of the 174 wrong ones fail the ISO 17442 check digit, and the remaining one does not exist at GLEIF. The Gemini runs used function calling with the same `get_profile` tool, a thinking budget of 512 tokens and no web search. `run.py` currently runs Claude models only.

The city comparison is a side number only. Many US companies list a registered agent in Wilmington, Delaware, as their GLEIF address, so a correct operational headquarters can count as "wrong".

## Differences to the published run

- The published run called `get_profile` inside rytify's own server. This script uses the Claude API's MCP connector against the public server, with only `get_profile` enabled.
- rytify fixed a lookup gap found in the run on the same day: register spellings like "ALPHATEC HOLDINGS, INC." now resolve. The tool arm may therefore score differently from the published run.
- GLEIF and rytify data change over time. Model answers vary between runs.

## Disclosure

rytify built this benchmark and runs the server being tested. The sample, the question and the scoring code are all here, so you can check or change them. The script was written with AI help.

Data from rytify: credit "rytify" (see https://rytify.com/terms). GLEIF LEI data is published by GLEIF under CC0 (https://www.gleif.org).
