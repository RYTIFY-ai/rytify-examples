# curl

```bash
# Profile by name, LEI or domain
curl "https://rytify.com/api/profile?subject=SAP"
curl "https://rytify.com/api/profile?lei=529900D6BF99LW9R2E68"
curl "https://rytify.com/api/profile?domain=sap.com"

# Same-name subjects: "Volvo" is ambiguous, pick a candidate by its slug
curl "https://rytify.com/api/profile?subject=Volvo"
curl "https://rytify.com/api/profile?subject=ab-volvo"

# Ask a question
curl "https://rytify.com/api/ask?q=capital+of+Germany"

# One fact with its evidence chain and history (id from any answer: fact_id / id)
curl "https://rytify.com/api/atom/7fda44a4-8c78-4115-8c82-17e51afeeabf"
```

With [`jq`](https://jqlang.github.io/jq/), show only the confirmed facts of a profile:

```bash
curl -s "https://rytify.com/api/profile?subject=SAP" \
  | jq '.facts | to_entries[] | select(.value.trust=="confirmed") | {field: .key, statement: .value.statement, source: .value.source.url}'
```
