# JavaScript (Node.js 18+ or browser)

```bash
node get-profile.mjs SAP
node get-profile.mjs Volvo     # ambiguous: lists candidates instead of guessing
```

No dependencies: uses the built-in `fetch`. `/api/profile` sends CORS headers, so `getProfile()` also works in a browser.
