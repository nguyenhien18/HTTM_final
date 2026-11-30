/* Real local API + jsdom: functional contracts, separate from visual browser QA. */
const {test,before,after} = require('node:test');
const assert = require('node:assert/strict');
const {spawn} = require('node:child_process');
const {existsSync} = require('node:fs');
const net = require('node:net'), path = require('node:path');
const {JSDOM,VirtualConsole} = require('jsdom');
const root = path.resolve(__dirname,'..');
let server,base,serverLog = ''; const errors = [];
async function waitFor(predicate,description,timeout=10000) {
  const start = Date.now(); while (!predicate()) { if (Date.now()-start>timeout) throw Error(`Timed out: ${description}. ${errors.join('\n')} ${serverLog.slice(-500)}`); await new Promise(r => setTimeout(r,20)); }
}
before(async () => {
  const probe = net.createServer(); const port = await new Promise(r => probe.listen(0,'127.0.0.1',() => r(probe.address().port))); await new Promise(r => probe.close(r)); base = `http://127.0.0.1:${port}`;
  const local = path.join(root,'.venv',process.platform === 'win32' ? 'Scripts/python.exe' : 'bin/python');
  server = spawn(existsSync(local) ? local : 'python',['-m','uvicorn','app.main:app','--host','127.0.0.1','--port',String(port)],{cwd:root,windowsHide:true,env:{...process.env,GRAPH_BACKEND:'sqlite',LLM_PROVIDER:'off'},stdio:['ignore','pipe','pipe']});
  server.stderr.on('data',d => { serverLog += d; }); server.stdout.on('data',d => { serverLog += d; });
  await waitFor(() => serverLog.includes('Application startup complete'),'startup',15000);
});
after(() => { if (server) server.kill(); });
async function page(storage={}) {
  const virtualConsole = new VirtualConsole(); virtualConsole.on('jsdomError',e => errors.push(e.message));
  const dom = await JSDOM.fromURL(base,{runScripts:'dangerously',resources:'usable',virtualConsole,beforeParse(w) {
    w.fetch = (url,options) => fetch(new URL(url,base),options); w.TextDecoder = TextDecoder; w.HTMLElement.prototype.scrollIntoView = function(){};
    for (const [key,value] of Object.entries(storage)) w.sessionStorage.setItem(key,value);
  }});
  await waitFor(() => dom.window.document.querySelector('#extended-metrics .panel') && dom.window.document.querySelector('#metrics table') && !dom.window.document.querySelector('#chat-input')?.disabled,'initialization'); return dom;
}
function submit(w,id) { w.document.querySelector(id).dispatchEvent(new w.Event('submit',{bubbles:true,cancelable:true})); }
async function fill(w,selector,value) {
  const control=w.document.querySelector(selector);
  control.focus();
  const prototype=control.tagName==='TEXTAREA' ? w.HTMLTextAreaElement.prototype : control.tagName==='SELECT' ? w.HTMLSelectElement.prototype : w.HTMLInputElement.prototype;
  Object.getOwnPropertyDescriptor(prototype,'value').set.call(control,String(value));
  control.dispatchEvent(new w.Event(control.tagName==='SELECT' ? 'change' : 'input',{bubbles:true}));
  await new Promise(resolve=>setTimeout(resolve,0));
}
async function send(dom,message) {
  const doc = dom.window.document, before = doc.querySelectorAll('.chat-message').length;
  await fill(dom.window,'#chat-input',message);
  await waitFor(() => !doc.querySelector('#chat-form button[type=submit]').disabled,'controlled chat input').catch(error=>{
    throw Error(error.message+' UI: '+JSON.stringify({draft:doc.querySelector('#chat-input').value,inputDisabled:doc.querySelector('#chat-input').disabled,status:doc.querySelector('#chat-status').textContent,error:doc.querySelector('#chat-error')?.textContent,button:doc.querySelector('#chat-form button[type=submit]').outerHTML}));
  });
  submit(dom.window,'#chat-form');
  await waitFor(() => doc.querySelectorAll('.chat-message').length === before+2 && !doc.querySelector('#chat-input').disabled, message);
  assert.equal(doc.querySelector('#chat-error .error'),null);
}
function snapshotStorage(w) { return Object.fromEntries(Array.from({length:w.sessionStorage.length},(_,i) => { const k=w.sessionStorage.key(i); return [k,w.sessionStorage.getItem(k)]; })); }

test('loads main chat, four product tabs and historical metrics without errors',async () => {
  const dom = await page(); try { const doc=dom.window.document;
    assert.equal(doc.querySelectorAll('nav button').length,4); assert.ok(doc.querySelector('#conversation.active'));
    assert.equal(doc.querySelector('#session-kind'),null); assert.match(doc.querySelector('#backend').textContent,/sqlite/);
    assert.match(doc.querySelector('#extended-metrics').textContent,/lịch sử/); assert.match(doc.querySelector('#metrics').textContent,/0.8158/);
    const metrics=await (await fetch(base+'/api/metrics')).json();
    if (metrics.model_release) {
      assert.match(doc.querySelector('#metrics').textContent,/retraining_20261130/);
      assert.match(doc.querySelector('#metrics').textContent,/5 mạng MLP/);
      assert.match(doc.querySelector('#metrics').textContent,/0.7756/);
    }
    assert.equal(doc.querySelector('#f-polyuria').value,''); assert.equal(doc.querySelector('#f-age').value,''); assert.deepEqual(errors,[]);
  } finally { dom.window.close(); }
});
test('comparison renders both current policy runs and replaces the selected sample',async () => {
  const dom=await page(); try { const doc=dom.window.document; const select=doc.querySelector('#compare-sample'); await waitFor(() => !select.disabled,'samples');
    const counts=() => [...doc.querySelectorAll('.compare-run')].map(r => r.querySelectorAll('li').length);
    const reference70=await (await fetch(base+'/api/intake/compare/70')).json();
    select.value='70'; submit(dom.window,'#compare-form'); await waitFor(() => counts().length===2,'comparison70'); assert.deepEqual(counts(),reference70.runs.map(r=>r.question_count));
    const reference177=await (await fetch(base+'/api/intake/compare/177')).json();
    await fill(dom.window,'#compare-sample','177'); await waitFor(()=>counts().length===0,'clear old comparison'); submit(dom.window,'#compare-form'); await waitFor(() => counts().length===2,'comparison177'); assert.deepEqual(counts(),reference177.runs.map(r=>r.question_count));
  } finally { dom.window.close(); }
});
test('technical QA and confirmed classifier/regressor forms use explicit public sample buttons',async () => {
  const dom=await page(); try { const doc=dom.window.document;
    submit(dom.window,'#qa-form'); await waitFor(() => doc.querySelector('#qa-output .sources a'),'QA'); assert.match(doc.querySelector('#qa-output').textContent,/ba tháng/);
    doc.querySelector('#load-example').click(); await waitFor(() => doc.querySelector('#f-age').value!=='','explicit classifier sample');
    doc.querySelector('#confirm-features').click(); await new Promise(resolve=>setTimeout(resolve,0)); submit(dom.window,'#prediction-form'); await waitFor(() => doc.querySelector('#prediction-output .score'),'classification');
    doc.querySelector('#load-regression-example').click(); await waitFor(() => doc.querySelector('#reg-f-bmi').value!=='','regressor sample');
    doc.querySelector('#confirm-regression').click(); await new Promise(resolve=>setTimeout(resolve,0)); submit(dom.window,'#regression-form'); await waitFor(() => doc.querySelector('#regression-output .score'),'regression'); assert.deepEqual(errors,[]);
  } finally { dom.window.close(); }
});
test('QA clarification persists through turns and deletion clears the interface',async () => {
  const dom=await page(); try { const doc=dom.window.document;
    await send(dom,'tiểu đường'); await send(dom,'triệu chứng'); assert.match(doc.querySelector('#chat-log').textContent,/K06/);
    doc.querySelector('#delete-session').click(); await waitFor(() => doc.querySelector('#chat-log').textContent.includes('Đã kết thúc'),'delete'); assert.equal(doc.querySelectorAll('.chat-message').length,0); assert.equal(doc.querySelector('#chat-input').disabled,true);
  } finally { dom.window.close(); }
});
test('survey uses age first, explicit sample, confirmation and real classifier sources',async () => {
  const dom=await page(); try { const doc=dom.window.document;
    await send(dom,'Bắt đầu khảo sát'); assert.match(doc.querySelector('#chat-status').textContent,/bao nhiêu tuổi/);
    doc.querySelector('#fill-public-example').click(); await waitFor(() => doc.querySelector('#chat-status').textContent.includes('Chờ xác nhận') && !doc.querySelector('#chat-input').disabled,'sample profile');
    assert.equal(doc.querySelector('.chat-score'),null); assert.match(doc.querySelector('#chat-sample-label').textContent,/Mẫu|mẫu/);
    await send(dom,'Xác nhận hồ sơ'); assert.ok(doc.querySelector('.chat-score')); assert.ok(doc.querySelector('#chat-log .sources a')); assert.match(doc.querySelector('#session-trace').textContent,/PredictionAgent/);
  } finally { dom.window.close(); }
});
test('unclear natural text is a chat clarification and preserves pending age',async () => {
  const dom=await page(); try { const doc=dom.window.document;
    await send(dom,'Bắt đầu khảo sát'); await send(dom,'tôi chưa hiểu câu hỏi');
    assert.match(doc.querySelector('#chat-log').textContent,/chưa hiểu rõ/); assert.match(doc.querySelector('#chat-status').textContent,/bao nhiêu tuổi/); assert.ok(!doc.querySelector('#chat-input').disabled);
  } finally { dom.window.close(); }
});
test('knowledge catalogue supports search, PDF location and provenance graph',async () => {
  const dom=await page(); try { const doc=dom.window.document;
    await waitFor(() => doc.querySelector('#kb-graph svg') && doc.querySelectorAll('.catalog-card').length===55,'knowledge');
    assert.match(doc.querySelector('#kb-graph').textContent,/SOURCED_FROM/); const filter=doc.querySelector('#kb-source-filter');
    await fill(dom.window,'#kb-source-filter',[...filter.options].find(o => o.textContent.includes('Diabetes in America Handout')).value);
    await waitFor(()=>doc.querySelectorAll('.catalog-card').length===3,'PDF filter'); assert.ok(doc.querySelector('#knowledge a[href$="#page=2"]'));
    await fill(dom.window,'#kb-source-filter',''); await fill(dom.window,'#kb-search','Vinmec'); await waitFor(()=>doc.querySelectorAll('.catalog-card').length>0 && doc.querySelectorAll('.catalog-card').length<55,'source search');
  } finally { dom.window.close(); }
});
test('graph retrieval retains technical trace and citation opens original excerpt',async () => {
  const dom=await page(); try { const doc=dom.window.document;
    await fill(dom.window,'#method','kg'); await fill(dom.window,'#question','Tiểu đường liên quan thế nào đến bệnh võng mạc?'); submit(dom.window,'#qa-form');
    await waitFor(() => doc.querySelector('#qa-output .relation-trace'),'typed path'); const link=[...doc.querySelectorAll('#qa-output .inline-citation')].find(n => n.textContent==='[K33]'); assert.ok(link); link.click();
    await waitFor(()=>doc.querySelector('#qa-output .citation-evidence[open]'),'open original excerpt'); const evidence=doc.querySelector('#qa-output .citation-evidence[open]'); assert.match(evidence.querySelector('blockquote').textContent,/Damaged blood vessels/); assert.match(evidence.querySelector('a').href,/diabetic-eye-disease/);
  } finally { dom.window.close(); }
});
test('combined conversation accepts interruptions and confirmation before masked prediction',async () => {
  const dom=await page(); try { const doc=dom.window.document;
    await send(dom,'Tôi 45 tuổi, nam, không tiểu nhiều, có khát nhiều. Tôi muốn làm khảo sát.');
    await send(dom,'Sụt cân là gì?'); assert.match(doc.querySelector('#session-profile').textContent,/45/);
    for (let i=0;i<8 && !doc.querySelector('#chat-status').textContent.includes('Chờ xác nhận');i++) await send(dom,'Không');
    assert.equal(doc.querySelector('.chat-score'),null); await send(dom,'Xác nhận hồ sơ'); assert.ok(doc.querySelector('.chat-score'));
    await send(dom,'HbA1c phản ánh bao lâu?'); const last=[...doc.querySelectorAll('.chat-message')].at(-1); assert.match(last.textContent,/K04/);
  } finally { dom.window.close(); }
});
test('reload restores transcript and profile using only session IDs in storage',async () => {
  let dom=await page(), saved; try { await send(dom,'Tôi 44 tuổi. HbA1c là gì?'); saved=snapshotStorage(dom.window); assert.ok(!JSON.stringify(saved).includes('44')); assert.ok(!JSON.stringify(saved).includes('HbA1c')); } finally { dom.window.close(); }
  dom=await page(saved); try { assert.match(dom.window.document.querySelector('#chat-log').textContent,/HbA1c/); assert.match(dom.window.document.querySelector('#session-profile').textContent,/44/); } finally { dom.window.close(); }
});
test('new session and selector preserve isolated conversations in same tab',async () => {
  const dom=await page(); try { const doc=dom.window.document; await send(dom,'Tôi 35 tuổi.'); const first=dom.window.sessionStorage.getItem('dialearn.active_session');
    doc.querySelector('#start-session').click(); await waitFor(() => [...doc.querySelector('#session-select').options].filter(option=>option.value).length===2 && doc.querySelector('#session-select').value!==first && doc.querySelectorAll('.chat-message').length===1 && !doc.querySelector('#chat-input').disabled,'second session'); await send(dom,'Tôi 60 tuổi.');
    await fill(dom.window,'#session-select',first); await waitFor(() => doc.querySelector('#session-profile').textContent.includes('35') && !doc.querySelector('#chat-input').disabled,'switch back'); assert.ok(!doc.querySelector('#session-profile').textContent.includes('60 tuổi'));
  } finally { dom.window.close(); }
});
test('profile editor updates value and retains source evidence',async () => {
  const dom=await page(); try { const doc=dom.window.document; await send(dom,'Tôi 45 tuổi, có khát nhiều.'); doc.querySelector('#edit-profile').click(); await waitFor(()=>doc.querySelector('#edit-polydipsia'),'profile editor'); await fill(dom.window,'#edit-polydipsia','0'); submit(dom.window,'#edit-profile-form');
    await waitFor(() => /Khát nhiềuKhông/.test(doc.querySelector('#session-profile').textContent) && !doc.querySelector('#chat-input').disabled,'profile correction'); assert.match(doc.querySelector('#session-profile').textContent,/Giao diện chỉnh sửa hồ sơ/); assert.deepEqual(errors,[]);
  } finally { dom.window.close(); }
});

test('partial React form transfers known values to the main conversation without filling unknowns',async()=>{
  const dom=await page();try{const doc=dom.window.document;
    await fill(dom.window,'#f-age','45');await fill(dom.window,'#f-polyuria','1');doc.querySelector('#confirm-features').click();await new Promise(r=>setTimeout(r,0));submit(dom.window,'#prediction-form');
    await waitFor(()=>doc.querySelector('#session-profile').textContent.includes('45 tuổi') && !doc.querySelector('#chat-input').disabled,'partial profile transfer');
    assert.equal(doc.querySelector('[data-tab=conversation]').getAttribute('aria-current'),'page');
    const id=dom.window.sessionStorage.getItem('dialearn.active_session');const saved=await(await fetch(base+`/api/sessions/${id}`)).json();assert.deepEqual(saved.profile,{age:45,polyuria:1});assert.equal(saved.prediction,null);
  }finally{dom.window.close();}
});

test('lost SSE preserves draft and sync restores a committed turn exactly once',async()=>{
  const dom=await page();try{const doc=dom.window.document,realFetch=dom.window.fetch;let lost=false;
    dom.window.fetch=async(url,options)=>{const response=await realFetch(url,options);if(!lost && String(url).endsWith('/messages/stream')){lost=true;await response.text();throw Error('Labelled test: connection lost after commit');}return response;};
    await fill(dom.window,'#chat-input','Tôi 43 tuổi. HbA1c là gì?');submit(dom.window,'#chat-form');
    await waitFor(()=>doc.querySelector('#chat-error .error') && !doc.querySelector('#sync-session').disabled,'labelled transport error');
    assert.equal(doc.querySelector('#chat-input').value,'Tôi 43 tuổi. HbA1c là gì?');assert.equal(doc.querySelector('#chat-input').disabled,true);
    doc.querySelector('#sync-session').click();await waitFor(()=>doc.querySelectorAll('.chat-message').length===3 && !doc.querySelector('#chat-input').disabled,'synchronize committed turn');
    assert.equal(doc.querySelectorAll('.chat-message.user').length,1);assert.equal(doc.querySelector('#chat-input').value,'');assert.match(doc.querySelector('#session-profile').textContent,/43 tuổi/);
  }finally{dom.window.close();}
});

test('React tab navigation keeps the current conversation and typed form values',async()=>{
  const dom=await page();try{const doc=dom.window.document;await send(dom,'HbA1c là gì?');const active=dom.window.sessionStorage.getItem('dialearn.active_session');
    doc.querySelector('[data-tab=predict]').click();await fill(dom.window,'#f-age','46');doc.querySelector('[data-tab=knowledge]').click();doc.querySelector('[data-tab=predict]').click();assert.equal(doc.querySelector('#f-age').value,'46');
    doc.querySelector('[data-tab=conversation]').click();await waitFor(()=>doc.querySelector('#conversation').hidden===false,'return to conversation');assert.equal(dom.window.sessionStorage.getItem('dialearn.active_session'),active);assert.match(doc.querySelector('#chat-log').textContent,/HbA1c/);assert.deepEqual(errors,[]);
  }finally{dom.window.close();}
});
