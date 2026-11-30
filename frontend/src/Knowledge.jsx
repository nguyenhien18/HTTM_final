import React, {useEffect, useMemo, useState} from 'react';
import {request} from './api';
import {ErrorNotice, Graph, Heading} from './components';

const fold=value=>String(value).normalize('NFD').replace(/\p{M}/gu,'').replace(/đ/g,'d').toLowerCase();
export default function Knowledge({health}) {
  const [kb,setKb]=useState(null), [graph,setGraph]=useState(null), [error,setError]=useState(null), [graphError,setGraphError]=useState(null);
  const [query,setQuery]=useState(''), [source,setSource]=useState(''), [card,setCard]=useState('');
  useEffect(()=>{request('/api/knowledge').then(setKb).catch(setError);},[]);
  useEffect(()=>{let active=true;setGraphError(null);request(`/api/graph${card ? '?ids='+encodeURIComponent(card) : ''}`).then(value=>{if(active)setGraph(value);}).catch(failure=>{if(active)setGraphError(failure);});return()=>{active=false;};},[card]);
  const sources=useMemo(()=>[...new Map((kb?.cards || []).map(c=>[c.url,c.source_title])).entries()],[kb]);
  const cards=useMemo(()=>(kb?.cards || []).filter(c=>(!source || c.url===source) && fold([c.id,c.title,c.text,c.source_title,c.url].join(' ')).includes(fold(query))),[kb,query,source]);
  return <><Heading title="Kho kiến thức">Tra cứu thẻ kiến thức, đối chiếu tài liệu gốc và xem bằng chứng.</Heading><ErrorNotice error={error}/>
    <section className="panel" id="service-status"><div className="section-heading"><h2>Trạng thái dịch vụ</h2><span className="badge">{health?.execution_mode || 'Đang kiểm tra'}</span></div><dl className="service-list"><div><dt>Kho dữ liệu</dt><dd>{health?.knowledge?.backend || '—'}</dd></div><div><dt>Trả lời</dt><dd>{health?.llm?.chat_ready ? health.llm.chat_model : 'Trích đoạn có nguồn'}</dd></div><div><dt>Truy xuất</dt><dd>{health?.knowledge?.dense_ready ? health.llm?.embedding_model : 'Từ khóa và đồ thị'}</dd></div></dl>{health?.knowledge?.graph_warning && <p className="note">{health.knowledge.graph_warning}</p>}</section>
    <section className="panel"><div className="section-heading"><h2>Danh mục tài liệu</h2><span className="muted">{kb ? `${kb.stats.documents} thẻ · ${kb.stats.web_sources} web · ${kb.stats.pdf_sources} PDF` : 'Đang tải…'}</span></div>
      <div className="filter-row"><div className="field"><label htmlFor="kb-search">Tìm thẻ hoặc nguồn</label><input id="kb-search" type="search" value={query} onChange={event=>setQuery(event.target.value)} placeholder="Ví dụ: HbA1c, Vinmec, K55"/></div><div className="field"><label htmlFor="kb-source-filter">Lọc theo nguồn</label><select id="kb-source-filter" value={source} onChange={event=>setSource(event.target.value)}><option value="">Tất cả nguồn</option>{sources.map(([url,title])=><option key={url} value={url}>{title}</option>)}</select></div></div>
      <div id="kb-cards">{cards.map(c=><details className="catalog-card" key={c.id}><summary><span className="card-id">{c.id}</span><span>{c.title}</span><span className="muted card-kind">{c.kind==='book' ? 'PDF' : 'Web'}</span></summary><p>{c.text}</p><p className="muted">{c.source_title} · {c.locator}</p><a href={c.source_link || c.url} target="_blank" rel="noopener noreferrer">Mở tài liệu gốc</a><details className="source-metadata"><summary>Dấu vết nguồn</summary><code>{c.passage_sha256 || c.content_sha256}</code><p className="muted">Đối chiếu: {c.source_checked || c.accessed}</p></details></details>)}{kb && !cards.length && <p className="empty-state">Không có thẻ phù hợp. Hãy đổi từ khóa hoặc bộ lọc.</p>}</div>
    </section>
    <details className="panel"><summary>Đồ thị và quan hệ bằng chứng</summary><div className="details-body"><label htmlFor="kb-filter">Xem đồ thị của tài liệu</label><select id="kb-filter" value={card} onChange={event=>setCard(event.target.value)}><option value="">Tổng quan kho</option>{kb?.cards.map(c=><option key={c.id} value={c.id}>{c.id} · {c.title}</option>)}</select><ErrorNotice error={graphError}/><div id="kb-graph"><Graph graph={graph}/></div></div></details>
  </>;
}
