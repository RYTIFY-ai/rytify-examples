---
name: fact-check-draft
description: Fact-check a draft, article, report or AI answer against rytify's sourced facts. Use when the user asks to verify claims about companies, universities, species, human genes, airports, countries, cities or official codes, or wants a source for each statement in a text.
---

# Fact-check a draft

1. Pull out the checkable statements: names, identifiers, headquarters, chief executives, founding years, parent companies, classifications, capitals, codes. Skip opinions, forecasts, prices and anything about private individuals.
2. Look each one up. Use `get_profile` when several statements concern the same subject, and `ask` for a single question. Send only the subject or a short question, never whole passages of the draft.
3. Give each statement one verdict:
   - **Supported**: a `confirmed` fact says the same.
   - **Probably right**: a `likely` fact says the same.
   - **Contradicted**: rytify has a different value. Quote both values, with the date of the rytify fact (call `get_profile` with `detail: "full"` to see it). Check first whether the draft means an earlier date or a different company with a similar name.
   - **Sources conflict**: the fact is `disputed`.
   - **Not checked**: rytify has nothing on it, or the subject is `ambiguous`. This is not a sign that the statement is wrong.
4. Reply with a table: statement, verdict, value in rytify, source link. Put contradicted statements first.
5. Offer corrected wording for the contradicted statements only. Do not change the user's text unless they ask.

Never present your own memory as a rytify result. If you know something that rytify does not have, say that it is unverified. Do not give investment, medical or legal advice.
