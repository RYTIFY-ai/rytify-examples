// Takes the JSON snippet from llms-install.md verbatim and writes it as Cline's MCP settings file.
import fs from 'node:fs';
const md = fs.readFileSync(process.argv[2], 'utf8');
const m = md.match(/```json\n([\s\S]*?)```/);
if (!m) throw new Error('no json block in llms-install.md');
JSON.parse(m[1]);
fs.mkdirSync(process.argv[3], { recursive: true });
fs.writeFileSync(process.argv[3] + '/cline_mcp_settings.json', m[1]);
console.log(m[1]);
