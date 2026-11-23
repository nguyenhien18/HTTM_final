/* DOM integration tests against a private Python server, not visual browser QA. */
const {test, before, after} = require('node:test');
const assert = require('node:assert/strict');
const {spawn} = require('node:child_process');
const {existsSync} = require('node:fs');
const net = require('node:net');
const path = require('node:path');
const {JSDOM, VirtualConsole} = require('jsdom');

const root = path.resolve(__dirname, '..');
let server, base, serverLog = '';
const errors = [];
async function waitFor(predicate, description, timeout = 8000) {
  const start = Date.now();
  while (!predicate()) {
    if (Date.now() - start > timeout) throw Error(`Timed out: ${description}. ${errors.join('\n')} ${serverLog.slice(-1000)}`);
    await new Promise(resolve => setTimeout(resolve, 20));
  }
}
before(async () => {
  const probe = net.createServer();
  const port = await new Promise(resolve => probe.listen(0, '127.0.0.1', () => resolve(probe.address().port)));
  await new Promise(resolve => probe.close(resolve));
  base = `http://127.0.0.1:${port}`;
  const local = path.join(root, '.venv', process.platform === 'win32' ? 'Scripts/python.exe' : 'bin/python');
  server = spawn(existsSync(local) ? local : 'python', ['-m', 'uvicorn', 'app.main:app', '--host', '127.0.0.1', '--port', String(port)],
    {cwd: root, windowsHide: true, env: {...process.env, GRAPH_BACKEND: 'sqlite', LLM_PROVIDER: 'off'}, stdio: ['ignore', 'pipe', 'pipe']});
  server.stderr.on('data', data => { serverLog += data; });
  server.stdout.on('data', data => { serverLog += data; });
  await waitFor(() => serverLog.includes('Application startup complete'), 'API startup', 15000);
});
after(() => { if (server) server.kill(); });

async function page() {
  const virtualConsole = new VirtualConsole();
  virtualConsole.on('jsdomError', error => errors.push(error.message));
  const dom = await JSDOM.fromURL(base, {
    runScripts: 'dangerously', resources: 'usable', virtualConsole,
    beforeParse(window) {
      window.fetch = (url, options) => fetch(new URL(url, base), options);
      window.TextDecoder = TextDecoder;
      window.HTMLElement.prototype.scrollIntoView = function () {};
    },
  });
  await waitFor(() => dom.window.document.querySelector('#extended-metrics .panel') &&
    dom.window.document.querySelector('#feature-form input') &&
    dom.window.document.querySelector('#metrics table'), 'interface initialization');
  return dom;
}

function submit(window, id) {
  window.document.querySelector(id).dispatchEvent(new window.Event('submit', {bubbles: true, cancelable: true}));
}

test('loads all tabs and both generations of metrics without script errors', async () => {
  const dom = await page();
  try {
    const doc = dom.window.document;
    assert.equal(doc.querySelectorAll('nav button').length, 7);
    assert.match(doc.querySelector('#backend').textContent, /sqlite/);
    assert.match(doc.querySelector('#extended-metrics').textContent, /38 mẫu/);
    assert.match(doc.querySelector('#metrics').textContent, /0.8158/);
    assert.deepEqual(errors, []);
  } finally { dom.window.close(); }
});

test('survey comparison reruns both strategies when the public sample changes', async () => {
  const dom = await page();
  try {
    const doc = dom.window.document;
    doc.querySelector('[data-tab=comparison]').click();
    const select = doc.querySelector('#compare-sample');
    await waitFor(() => !select.disabled, 'public samples');
    select.value = '70';
    submit(dom.window, '#compare-form');
    const counts = () => [...doc.querySelectorAll('.compare-run')].map(run => run.querySelectorAll('li').length);
    await waitFor(() => counts().length === 2, 'comparison result');
    assert.deepEqual(counts(), [5, 8]);
    assert.match(doc.querySelector('#compare-output').textContent, /Khác nhãn mẫu/);
    select.value = '177';
    select.dispatchEvent(new dom.window.Event('change'));
    assert.equal(counts().length, 0);
    submit(dom.window, '#compare-form');
    await waitFor(() => counts().length === 2, 'second comparison');
    assert.deepEqual(counts(), [8, 4]);
    assert.match(doc.querySelectorAll('.compare-stop')[1].textContent, /thấp hơn 20/);
    assert.deepEqual(errors, []);
  } finally { dom.window.close(); }
});

test('original QA and both full-input prediction forms still work', async () => {
  const dom = await page();
  try {
    const doc = dom.window.document;
    submit(dom.window, '#qa-form');
    await waitFor(() => doc.querySelector('#qa-output .sources a'), 'QA answer');
    assert.match(doc.querySelector('#qa-output').textContent, /ba tháng/);
    for (const task of ['classifier', 'regressor']) {
      doc.querySelector('#task').value = task;
      doc.querySelector('#task').dispatchEvent(new dom.window.Event('change'));
      await waitFor(() => !!doc.querySelector(task === 'classifier' ? '#f-polyuria' : '#f-bmi'), 'prediction fields');
      doc.querySelector('#prediction-output').innerHTML = '';
      submit(dom.window, '#prediction-form');
      await waitFor(() => doc.querySelector('#prediction-output .score'), 'prediction');
      assert.equal(doc.querySelector('#prediction-output .error'), null);
    }
  } finally { dom.window.close(); }
});

test('QA clarification persists through turns and deletion clears the interface', async () => {
  const dom = await page();
  try {
    const doc = dom.window.document;
    doc.querySelector('[data-tab=conversation]').click();
    doc.querySelector('#start-session').click();
    await waitFor(() => !doc.querySelector('#chat-input').disabled, 'QA session');
    for (const [i, message] of ['tiểu đường', 'triệu chứng'].entries()) {
      doc.querySelector('#chat-input').value = message;
      submit(dom.window, '#chat-form');
      await waitFor(() => doc.querySelectorAll('.chat-message').length === 3 + i * 2, 'QA message');
    }
    assert.match(doc.querySelector('#chat-log').textContent, /K06/);
    doc.querySelector('#delete-session').click();
    await waitFor(() => doc.querySelector('#chat-log').textContent.includes('Đã kết thúc'), 'deleted session');
    assert.equal(doc.querySelectorAll('.chat-message').length, 0);
    assert.match(doc.querySelector('#chat-log').textContent, /Đã kết thúc/);
  } finally { dom.window.close(); }
});

test('survey accepts a public example across multiple turns and renders sources', async () => {
  const dom = await page();
  try {
    const doc = dom.window.document;
    doc.querySelector('#session-kind').value = 'survey';
    doc.querySelector('#session-kind').dispatchEvent(new dom.window.Event('change'));
    assert.equal(doc.querySelector('#strategy-field').hidden, false);
    doc.querySelector('#start-session').click();
    await waitFor(() => !doc.querySelector('#chat-input').disabled, 'survey session');
    let count = 0;
    while (!doc.querySelector('#chat-input').disabled && count < 8) {
      doc.querySelector('#fill-public-example').click();
      await waitFor(() => !!doc.querySelector('#chat-input').value && !doc.querySelector('#chat-input').disabled, 'public example answer');
      const messages = doc.querySelectorAll('.chat-message').length;
      submit(dom.window, '#chat-form');
      await waitFor(() => doc.querySelectorAll('.chat-message').length === messages + 2, 'survey answer');
      count++;
    }
    assert.ok(count >= 2 && count <= 8);
    assert.ok(doc.querySelector('#chat-log .chat-score'));
    assert.ok(doc.querySelector('#chat-log .sources a'));
    assert.match(doc.querySelector('#session-trace').textContent, /VerificationAgent/);
    assert.match(doc.querySelector('#chat-status').textContent, /hoàn tất/);
    assert.deepEqual(errors, []);
  } finally { dom.window.close(); }
});

test('invalid survey answer stays visible and does not erase the pending question', async () => {
  const dom = await page();
  try {
    const doc = dom.window.document;
    doc.querySelector('#session-kind').value = 'survey';
    doc.querySelector('#start-session').click();
    await waitFor(() => !doc.querySelector('#chat-input').disabled, 'survey session');
    doc.querySelector('#chat-input').value = 'không rõ';
    submit(dom.window, '#chat-form');
    await waitFor(() => doc.querySelector('#chat-error .error'), 'invalid response');
    assert.equal(doc.querySelector('#chat-input').value, 'không rõ');
    assert.equal(doc.querySelectorAll('.chat-message').length, 1);
    assert.equal(doc.querySelector('#chat-input').disabled, false);
  } finally { dom.window.close(); }
});

test('knowledge tab renders service status, provenance graph and source catalogue', async () => {
  const dom = await page();
  try {
    const doc = dom.window.document;
    doc.querySelector('[data-tab=knowledge]').click();
    const kb = await (await fetch(base + '/api/knowledge')).json();
    await waitFor(() => doc.querySelector('#kb-graph svg') && doc.querySelectorAll('.catalog-card').length === kb.cards.length, 'knowledge explorer');
    assert.equal(doc.querySelector('#knowledge').classList.contains('active'), true);
    assert.match(doc.querySelector('#service-status').textContent, /sqlite/);
    assert.match(doc.querySelector('#kb-graph').textContent, /SOURCED_FROM/);
    assert.ok(doc.querySelector('#kb-catalog a[href^="https://"]'));
    const sourceFilter = doc.querySelector('#kb-source-filter');
    assert.equal(sourceFilter.options.length, kb.stats.sources + 1);
    const pdfOption = [...sourceFilter.options].find(option => option.textContent.includes('Diabetes in America Handout'));
    sourceFilter.value = pdfOption.value;
    sourceFilter.dispatchEvent(new dom.window.Event('change'));
    assert.equal(doc.querySelectorAll('.catalog-card').length, 3);
    assert.ok(doc.querySelector('#kb-catalog a[href$="#page=2"]'));
    doc.querySelector('#kb-filter').value = 'K04';
    doc.querySelector('#kb-filter').dispatchEvent(new dom.window.Event('change'));
    await waitFor(() => doc.querySelector('#kb-graph').textContent.includes('5 nút'), 'filtered provenance graph');
    assert.deepEqual(errors, []);
  } finally { dom.window.close(); }
});

test('graph retrieval shows a trace and an inline citation opens the original excerpt', async () => {
  const dom = await page();
  try {
    const doc = dom.window.document;
    doc.querySelector('#method').value = 'kg';
    doc.querySelector('#question').value = 'Tiểu đường liên quan thế nào đến bệnh võng mạc?';
    submit(dom.window, '#qa-form');
    await waitFor(() => doc.querySelector('#qa-output .relation-trace') && doc.querySelector('#qa-output .inline-citation'), 'typed graph trace');
    assert.match(doc.querySelector('#qa-output .relation-trace').textContent, /G01.*\[K33\]/s);
    const citation = [...doc.querySelectorAll('#qa-output .inline-citation')].find(link => link.textContent === '[K33]');
    assert.ok(citation);
    citation.click();
    const evidence = doc.querySelector('#qa-output .citation-evidence[open]');
    assert.match(evidence.textContent, /Tóm lược tiếng Việt/);
    assert.match(evidence.querySelector('blockquote').textContent, /Damaged blood vessels/);
    assert.match(evidence.querySelector('a').href, /diabetic-eye-disease/);
    assert.deepEqual(errors, []);
  } finally { dom.window.close(); }
});

test('combined conversation extracts facts, completes a survey and accepts followup knowledge', async () => {
  const dom = await page();
  try {
    const doc = dom.window.document;
    doc.querySelector('#session-kind').value = 'consult';
    doc.querySelector('#session-kind').dispatchEvent(new dom.window.Event('change'));
    doc.querySelector('#start-session').click();
    await waitFor(() => !doc.querySelector('#chat-input').disabled, 'combined session');
    doc.querySelector('#chat-input').value = 'Tôi 45 tuổi, nam, không tiểu nhiều, có khát nhiều. Tôi muốn đánh giá khảo sát.';
    submit(dom.window, '#chat-form');
    await waitFor(() => doc.querySelectorAll('.chat-message').length === 3, 'extracted profile');
    assert.match(doc.querySelector('#session-profile').textContent, /45/);
    for (let count = 0; count < 8 && !doc.querySelector('.chat-score'); count++) {
      doc.querySelector('#fill-public-example').click();
      await waitFor(() => !!doc.querySelector('#chat-input').value && !doc.querySelector('#chat-input').disabled, 'combined answer ready');
      const previous = doc.querySelectorAll('.chat-message').length;
      submit(dom.window, '#chat-form');
      await waitFor(() => doc.querySelectorAll('.chat-message').length === previous + 2, 'combined answer');
    }
    assert.ok(doc.querySelector('.chat-score'));
    assert.equal(doc.querySelector('#chat-input').disabled, false);
    const previous = doc.querySelectorAll('.chat-message').length;
    doc.querySelector('#chat-input').value = 'HbA1c phản ánh bao lâu?';
    submit(dom.window, '#chat-form');
    await waitFor(() => doc.querySelectorAll('.chat-message').length === previous + 2, 'combined followup');
    const last = [...doc.querySelectorAll('.chat-message')].at(-1);
    assert.match(last.textContent, /K04/);
    assert.match(last.querySelector('.agent-route').textContent, /CriticAgent/);
    assert.ok(last.querySelector('.knowledge-graph'));
    assert.deepEqual(errors, []);
  } finally { dom.window.close(); }
});
