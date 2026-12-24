---
name: check-company-list
description: Check a list of companies (names, LEIs, websites or stock tickers) against official registers through rytify. Use when the user has a supplier, customer or portfolio list and wants the exact legal name, LEI, LEI status, headquarters or parent company of each entry, or wants to know which entries are ambiguous or outdated.
---

# Check a company list

1. Read the list. If it has more than 50 entries, ask which 50 to check first. rytify does not allow bulk extraction.
2. Call `get_profile` once per company. Use the strongest identifier you have, in this order: `lei`, `domain`, `subject` with an exchange prefix (`NYSE:FIS`), `subject` with the name. If the list has a country column, pass it as `jurisdiction`.
3. Sort each result by its resolution status:
   - `exact`: use it. Compare the name on the list with the legal name that came back. A match by ticker or short name can be a different company from the one the user means.
   - `ambiguous`: do not choose. Keep the candidates for the end.
   - `not_found`: write "not in rytify". Do not fill the row from memory.
4. Reply with one table: name on the list, legal name, LEI, LEI status, headquarters, parent, trust level, rytify page. Leave a cell empty when rytify has no value.
5. Below the table, list only what needs a decision:
   - ambiguous entries with their candidates, as one question
   - LEIs that are lapsed, retired or otherwise not active
   - entries where the name on the list and the legal name differ in more than spelling
   - any alert that `get_profile` returned

Mark values with trust level `likely` as likely. Name the source of the values. A lapsed LEI only means that its registration was not renewed. Do not draw conclusions about creditworthiness, and do not give investment or legal advice.
