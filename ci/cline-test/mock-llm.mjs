// Scripted OpenAI-compatible "model": proves Cline itself lists and calls the rytify MCP tool.
import http from 'node:http';
import fs from 'node:fs';
const LOG = process.env.MOCK_LOG || 'mock-llm.log';
const log = (o) => fs.appendFileSync(LOG, JSON.stringify(o) + '\n');
function sse(res, chunks) {
  res.writeHead(200, { 'content-type': 'text/event-stream' });
  for (const c of chunks) res.write('data: ' + JSON.stringify(c) + '\n\n');
  res.write('data: [DONE]\n\n'); res.end();
}
function chunk(delta, finish = null) {
  return { id: 'mock', object: 'chat.completion.chunk', created: 0, model: 'mock', choices: [{ index: 0, delta, finish_reason: finish }] };
}
http.createServer((req, res) => {
  let body = '';
  req.on('data', (d) => (body += d));
  req.on('end', () => {
    if (req.method === 'GET') { res.writeHead(200, {'content-type':'application/json'}); return res.end(JSON.stringify({ data: [{ id: 'mock', object: 'model' }] })); }
    let j = {}; try { j = JSON.parse(body); } catch {}
    const tools = (j.tools || []).map((t) => t.function?.name || t.name);
    const msgs = j.messages || [];
    const toolMsgs = msgs.filter((m) => m.role === 'tool');
    log({ path: req.url, stream: j.stream, tools, nMsgs: msgs.length, toolResults: toolMsgs.map((m) => String(typeof m.content === 'string' ? m.content : JSON.stringify(m.content)).slice(0, 4000)) });
    const profileTool = tools.find((n) => /get_profile/.test(n || ''));
    const doneTool = tools.find((n) => /submit_and_exit|attempt_completion/i.test(n || ''));
    let delta, finish;
    if (toolMsgs.length === 0 && profileTool) {
      delta = { role: 'assistant', tool_calls: [{ index: 0, id: 'call_1', type: 'function', function: { name: profileTool, arguments: JSON.stringify({ subject: 'SAP' }) } }] };
      finish = 'tool_calls';
    } else if (toolMsgs.length >= 1 && doneTool && !msgs.some(m => (m.tool_calls||[]).some(tc => tc.function?.name === doneTool))) {
      const last = String(toolMsgs[toolMsgs.length - 1].content).slice(0, 300);
      delta = { role: 'assistant', tool_calls: [{ index: 0, id: 'call_2', type: 'function', function: { name: doneTool, arguments: JSON.stringify({ summary: 'rytify answered: ' + last, verified: true, result: 'rytify answered: ' + last }) } }] };
      finish = 'tool_calls';
    } else {
      delta = { role: 'assistant', content: profileTool ? 'Done.' : 'NO_RYTIFY_TOOL_FOUND' };
      finish = 'stop';
    }
    if (j.stream) sse(res, [chunk(delta), chunk({}, finish)]);
    else { res.writeHead(200, {'content-type':'application/json'}); res.end(JSON.stringify({ id:'mock', object:'chat.completion', created:0, model:'mock', choices:[{ index:0, message:{ role:'assistant', content: delta.content ?? null, tool_calls: delta.tool_calls?.map(({index, ...t}) => t) }, finish_reason: finish }], usage:{prompt_tokens:1,completion_tokens:1,total_tokens:2} })); }
  });
}).listen(Number(process.env.MOCK_PORT || 8787), () => console.log('mock llm up'));
