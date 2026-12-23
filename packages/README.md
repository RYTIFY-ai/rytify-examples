# Packages

Thin client packages for frameworks that list integrations only as published packages. They call the public rytify JSON API (`/api/profile`, `/api/ask`, `/api/atom/{id}`), need no API key and have no dependencies beyond the framework itself.

| Package | Registry | Framework |
| --- | --- | --- |
| [`langchain-rytify`](langchain-rytify/) | PyPI | LangChain (`RytifyProfileTool`, `RytifySearchTool`, `RytifyFactTool`) |
| [`llama-index-tools-rytify`](llama-index-tools-rytify/) | PyPI | LlamaIndex (`RytifyToolSpec`) |
| [`ai-sdk`](ai-sdk/) (`@rytify/ai-sdk`) | npm | Vercel AI SDK (`rytifyTools()`) |

Releases are published from GitHub Actions with trusted publishing (no tokens stored): push a tag `langchain-rytify-v0.1.0`, `llama-index-tools-rytify-v0.1.0` or `ai-sdk-v0.1.0`.

First npm release only: npm needs the package to exist before a trusted publisher can be added, so that one release uses the repository secret `NPM_TOKEN`. Delete the secret once the trusted publisher works.
