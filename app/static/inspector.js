/* Same backend responses feed the evidence, graph and live workflow views. */
window.streamApi = async function(url, data, onStep) {
  const response = await fetch(url, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data)});
  if (!response.ok) {
    const error = await response.json();
    throw Error(typeof error.detail === 'string' ? error.detail : JSON.stringify(error.detail));
  }
  // jsdom and older fetch implementations may not expose a ReadableStream.
  let buffer = '', result = null;
  function consume(frame) {
    const event = frame.split('\n').find(line => line.startsWith('event:'))?.slice(6).trim();
    const raw = frame.split('\n').filter(line => line.startsWith('data:')).map(line => line.slice(5).trim()).join('\n');
    if (!raw) return;
    const value = JSON.parse(raw);
    if (event === 'step' && onStep) onStep(value);
    if (event === 'done') result = value;
    if (event === 'error') throw Error(value.detail || 'Không hoàn tất lượt.');
  }
  if (!response.body?.getReader) {
    (await response.text()).replace(/\r/g, '').split('\n\n').forEach(consume);
  } else {
    const reader = response.body.getReader(), decoder = new TextDecoder();
    try {
      while (true) {
        const part = await reader.read();
        buffer += decoder.decode(part.value || new Uint8Array(), {stream: !part.done}).replace(/\r/g, '');
        let index;
        while ((index = buffer.indexOf('\n\n')) >= 0) {
          consume(buffer.slice(0, index)); buffer = buffer.slice(index + 2);
        }
        if (part.done) break;
      }
    } finally { reader.releaseLock(); }
  }
  if (!result) throw Error('Kết nối bị ngắt. Bấm Đồng bộ phiên trước khi gửi lại.');
  return result;
};

window.progressPanel = row => `<div class="panel workflow-progress" role="status"><span class="running-dot"></span><strong>${esc(row.kind === 'REQUEST' ? row.receiver : row.sender)}</strong><p>${esc(row.detail)}</p></div>`;

function graphView(graph) {
  if (!graph?.nodes?.length) return '<p class="small">Không có đồ thị cho lượt này.</p>';
  const kinds = ['entity', 'document', 'source'];
  const anchors = new Set(graph.edges.filter(e => e.relation_id).flatMap(e => [e.source, e.target]));
  const pick = (kind, max, preferred) => graph.nodes.filter(n => n.kind === kind)
    .sort((a, b) => Number(preferred.has(b.uid)) - Number(preferred.has(a.uid))).slice(0, max);
  const cards = pick('document', 8, anchors);
  const cardIds = new Set(cards.map(n => n.uid));
  const sourceIds = new Set(graph.edges.filter(e => e.type === 'SOURCED_FROM' && cardIds.has(e.source)).map(e => e.target));
  const visible = [...pick('entity', 12, anchors), ...cards, ...pick('source', 8, sourceIds)];
  const positions = new Map();
  kinds.forEach((kind, col) => {
    const rows = visible.filter(n => n.kind === kind);
    rows.forEach((n, i) => positions.set(n.uid, {x: 125 + col * 300, y: 45 + i * (470 / Math.max(rows.length, 1))}));
  });
  const colors = {entity: '#16827b', document: '#2858a5', source: '#a76c19'};
  const edges = graph.edges.filter(e => positions.has(e.source) && positions.has(e.target)).map(e => {
    const a = positions.get(e.source), b = positions.get(e.target);
    const width = e.relation_id ? 2 : 1.2;
    const color = e.relation_id ? '#247565' : '#b7c6d8';
    return `<line x1="${a.x}" y1="${a.y}" x2="${b.x}" y2="${b.y}" stroke="${color}" stroke-width="${width}"><title>${esc(e.type)}</title></line>`;
  }).join('');
  const nodes = visible.map(n => {
    const p = positions.get(n.uid); if (!p) return '';
    const label = n.label.length > 31 ? n.label.slice(0, 29) + '…' : n.label;
    return `<g><title>${esc(n.label)}</title><circle cx="${p.x}" cy="${p.y}" r="7" fill="${colors[n.kind]}"></circle><text x="${p.x}" y="${p.y + 21}" text-anchor="middle" font-size="11" fill="#24364f">${esc(label)}</text></g>`;
  }).join('');
  return `<p class="small graph-origin">${graph.live ? 'Đọc trực tiếp từ Neo4j' : 'Sơ đồ từ kho cục bộ'} · ${graph.nodes.length} nút · ${graph.edges.length} cạnh</p><div class="graph-scroll"><svg class="knowledge-graph" viewBox="0 0 860 560" role="img" aria-label="Đồ thị tài liệu, thực thể và nguồn"><text x="125" y="18" text-anchor="middle">Thực thể</text><text x="425" y="18" text-anchor="middle">Tài liệu</text><text x="725" y="18" text-anchor="middle">Nguồn</text>${edges}${nodes}</svg></div><p class="small">${graph.edges.some(edge => edge.relation_id) ? 'Các cạnh đậm biểu thị quan hệ chuyên ngành và liên kết bằng chứng. ' : ''}Đang vẽ ${visible.length}/${graph.nodes.length} nút.</p>`;
}

function relationTrace(paths) {
  if (!paths?.length) return '';
  return `<h3>Đường đi tìm bằng chứng</h3><ul class="relation-trace">${paths.map(path =>
    `<li><span class="small">${esc(path.relation_id)} · ${path.backend === 'neo4j' ? 'Neo4j' : 'Kho cục bộ'}</span>
        <p><strong>${esc(path.subject)}</strong> → ${esc(path.label.toLowerCase())} → <strong>${esc(path.object)}</strong></p>
        <p class="small">Bằng chứng [${esc(path.card_id)}] · ${esc(path.source_title)}</p></li>`
  ).join('')}</ul>`;
}

window.renderInspector = function(result) {
  const knowledge = result.knowledge || result;
  const retrieved = knowledge.retrieval;
  const steps = (result.trace || []).filter(t => t.kind !== 'REQUEST');
  const route = `<ol class="agent-route">${steps.map(t => `<li><strong>${esc(t.sender)}</strong><span>${esc(t.detail)}</span><small>${Number(t.elapsed_ms).toFixed(1)} ms</small></li>`).join('')}</ol>`;
  const documents = retrieved?.documents || [];
  const evidence = documents.map(d => `<article class="evidence-card"><strong>[${esc(d.id)}] ${esc(d.title)}</strong><p>${esc(d.text)}</p><div class="small">${esc((d.retrievers || []).join(' + '))} · cosine ${Number(d.cosine).toFixed(3)} · dense ${Number(d.dense_score || 0).toFixed(3)}</div><a href="${esc(d.source_link || d.url)}" target="_blank" rel="noopener noreferrer">${esc(d.source_title)}</a><div class="small">${esc(d.locator)}</div></article>`).join('');
  const generation = knowledge.generation || {};
  const rounds = knowledge.retrieval_rounds || [];
  return `<details class="inspector"><summary>Cách xử lý và bằng chứng${generation.provider ? ' · ' + esc(generation.provider === 'ollama' ? generation.model : 'trích đoạn / luật') : ''}</summary><div class="inspector-content"><h3>Đường đi tác tử</h3>${route}${retrieved ? `<h3>Quá trình truy xuất</h3><p><strong>Câu tìm kiếm:</strong> ${esc(retrieved.normalized_query)}</p><p class="small">${rounds.length} vòng · ${esc(retrieved.content_backend)} · ${esc(retrieved.executed_retrievers.join(', '))}</p>${retrieved.warnings.map(w => `<p class="note">${esc(w)}</p>`).join('')}${relationTrace(retrieved.semantic_paths)}<h3>Bằng chứng được lấy</h3>${evidence || '<p>Chưa có bằng chứng phù hợp.</p>'}<h3>Đồ thị của lượt này</h3>${graphView(knowledge.graph || result.graph)}` : ''}${knowledge.critique ? `<h3>Kiểm tra bản nháp</h3><p>${knowledge.critique.passed ? 'Đạt các phép kiểm hiện có' : esc(knowledge.critique.issues.join(', '))} · ${knowledge.revision_history?.length || 0} bản nháp</p><p class="small">Đối chiếu ID, số liệu và giới hạn nội dung; kiểm tra bằng LLM khi có. Chưa thay thế thẩm định chuyên môn.</p>` : ''}${generation.fallback_reason ? `<p class="note">${esc(generation.fallback_reason)}</p>` : ''}</div></details>`;
};

(() => {
  const nav = document.querySelector('nav');
  const tab = document.createElement('button'); tab.type = 'button'; tab.dataset.tab = 'knowledge'; tab.textContent = 'Kho tri thức';
  nav.querySelector('[data-tab=results]').before(tab); tab.onclick = () => activateTab(tab);
  const section = document.createElement('section'); section.id = 'knowledge'; section.className = 'tab';
  section.innerHTML = '<div class="page-heading"><h1>Kho tri thức và nguồn</h1><p class="lead">Xem tài liệu đã biên soạn, quan hệ đồ thị và trạng thái dịch vụ đang dùng.</p></div><div id="service-status" class="panel"></div><div class="panel"><h2>Đồ thị tri thức</h2><label for="kb-filter">Xem quan hệ của tài liệu</label><select id="kb-filter"><option value="">Tổng quan kho</option></select><div id="kb-graph"></div></div><div class="panel"><h2>Danh mục tài liệu</h2><p class="small">Các thẻ tiếng Việt được biên soạn từ nguồn web/sách; mỗi thẻ giữ URL, vị trí và hash nội dung.</p><div id="kb-catalog"></div></div>';
  document.querySelector('footer').before(section);
  Promise.all([api('/api/health'), api('/api/knowledge'), api('/api/graph')]).then(([health, kb, graph]) => {
    const llm = health.llm;
    $('#service-status').innerHTML = `<h2>Trạng thái thực tế · ${esc(health.version)}</h2><div class="service-grid"><div><strong>${esc(health.knowledge.backend)}</strong><span>${health.knowledge.connected ? 'Đã kết nối' : 'Không kết nối'}</span></div><div><strong>${llm.chat_ready ? esc(llm.chat_model) : 'Trích đoạn có nguồn'}</strong><span>${llm.chat_ready ? 'LLM sẵn sàng' : 'LLM chưa sẵn sàng'}</span></div><div><strong>${health.knowledge.dense_ready ? esc(llm.embedding_model) : 'TF-IDF + đồ thị'}</strong><span>${health.knowledge.dense_ready ? 'Embedding đã lập chỉ mục' : 'Chưa có embedding'}</span></div></div>`;
    $('#kb-graph').innerHTML = graphView(graph);
    $('#kb-filter').innerHTML += kb.cards.map(c => `<option value="${esc(c.id)}">[${esc(c.id)}] ${esc(c.title)}</option>`).join('');
    $('#kb-filter').onchange = async () => {
      try { $('#kb-graph').innerHTML = graphView(await api('/api/graph?ids=' + encodeURIComponent($('#kb-filter').value))); }
      catch (error) { $('#kb-graph').innerHTML = `<div class="error">${esc(error.message)}</div>`; }
    };
    const sourceGroups = new Map();
    for (const card of kb.cards) {
      if (!sourceGroups.has(card.url)) sourceGroups.set(card.url, []);
      sourceGroups.get(card.url).push(card);
    }
    const groups = [...sourceGroups.values()];
    const catalog = $('#kb-catalog');
    const counts = kb.stats;
    catalog.innerHTML = `<p class="small">${counts.web_sources} trang web · ${counts.pdf_sources} tài liệu PDF · ${counts.documents} thẻ${counts.kb_source === 'cypher' ? ` · KB nạp từ ${Number(counts.kb_files)} tệp Cypher` : ''}</p><label for="kb-source-filter">Lọc theo nguồn</label><select id="kb-source-filter"><option value="">Tất cả nguồn</option>${groups.map((cards, i) => `<option value="${i}">${esc(cards[0].source_title)} (${cards.length})</option>`).join('')}</select><div id="kb-cards"></div>`;
    const sourceFilter = $('#kb-source-filter');
    const renderCards = () => {
      const cards = sourceFilter.value === '' ? kb.cards : groups[Number(sourceFilter.value)];
      $('#kb-cards').innerHTML = cards.map(c => `<details class="catalog-card"><summary>[${esc(c.id)}] ${esc(c.title)} <span class="badge">${c.kind === 'book' ? 'Sách / PDF' : 'Web'}</span></summary><p>${esc(c.text)}</p><a href="${esc(c.source_link || c.url)}" target="_blank" rel="noopener noreferrer">${esc(c.source_title)}</a><p class="small">${esc(c.locator)} · Đối chiếu ${esc(c.source_checked || c.accessed)}</p><code class="hash">${esc(c.passage_sha256 || c.content_sha256)}</code></details>`).join('');
    };
    sourceFilter.onchange = renderCards;
    renderCards();
  }).catch(error => { $('#service-status').innerHTML = `<div class="error">${esc(error.message)}</div>`; });
})();
