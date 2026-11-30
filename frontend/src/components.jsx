import React, {useId, useRef, useState} from 'react';
import {bounds, labels, valueText} from './fields';

export function ErrorNotice({error, children}) { return error ? <div className="error" role="alert">{error.message || error}{children}</div> : null; }
export function Table({headings, rows}) { return <div className="table-scroll"><table><thead><tr>{headings.map(h => <th key={h} scope="col">{h}</th>)}</tr></thead><tbody>{rows.map((row,i) => <tr key={i}>{row.map((cell,j) => <td key={j}>{cell ?? '—'}</td>)}</tr>)}</tbody></table></div>; }
export function Heading({title, children, action}) { return <header className="page-heading"><div><h1>{title}</h1><p>{children}</p></div>{action}</header>; }

export function Answer({text, sources = []}) {
  const prefix = useId(), [opened, setOpened] = useState({}), references = useRef({});
  const safeSources = sources || [], byId = Object.fromEntries(safeSources.map(s => [s.id,s]));
  function open(id) { setOpened(previous => ({...previous,[id]:true})); references.current[id]?.querySelector('summary')?.focus(); }
  return <><div className="answer">{String(text || '').split(/(\[K\d+\])/g).map((part,i) => {
    const id = part.slice(1,-1);
    return /^\[K\d+\]$/.test(part) && byId[id] ? <a className="inline-citation" key={i} href={`#${prefix}-${id}`} onClick={event => {event.preventDefault();open(id);}}>{part}</a> : <React.Fragment key={i}>{part}</React.Fragment>;
  })}</div>{safeSources.length > 0 && <div className="sources"><p className="caption">Tài liệu tham khảo</p>{safeSources.map(s => <details key={s.id} id={`${prefix}-${s.id}`} className="citation-evidence" open={opened[s.id] || false} ref={node => {references.current[s.id] = node;}} onToggle={event => {const value=event.currentTarget.open;setOpened(previous => previous[s.id] === value ? previous : {...previous,[s.id]:value});}}>
    <summary>[{s.id}] {s.title}</summary><p className="muted">{s.source_title} · {s.locator}</p><div className="citation-columns"><div><h4>Trích đoạn gốc</h4>{s.quote_excerpt ? <blockquote lang={s.quote_lang}>{s.quote_excerpt}</blockquote> : <p className="muted">Xem nội dung gốc tại liên kết nguồn.</p>}</div><div><h4>Tóm lược tiếng Việt</h4><p>{s.summary}</p></div></div><a href={s.source_link || s.url} target="_blank" rel="noopener noreferrer">Mở tài liệu gốc</a>
  </details>)}</div>}</>;
}

export function Prediction({prediction:p}) {
  if (!p) return null;
  return <div className="prediction-result">{p.valid === false && <p className="note">Kết quả lịch sử đã hết hiệu lực do hồ sơ thay đổi.</p>}<p className="caption">{p.model}</p><p className="score chat-score">{p.score === undefined ? Number(p.prediction).toFixed(2) : `${(p.score*100).toFixed(2)} điểm / 100`}</p><strong>{p.label_text || 'Chỉ số tiến triển sau một năm'}</strong><p className="muted">{p.meaning}</p>{p.score !== undefined && <p className="muted">Ngưỡng phân loại: {p.threshold}. Negative không kết luận không mắc bệnh.</p>}
    {p.used_features && <details><summary>Thông tin đã dùng và phiên bản mô hình</summary><Table headings={['Thông tin','Giá trị']} rows={Object.entries(p.used_features).map(([key,value]) => [labels[key] || key,valueText(key,value)])}/><p className="muted">Hồ sơ v{p.input_profile_version ?? '—'} · mô hình {p.model_version}. Chưa biết: {p.missing_fields?.map(k => labels[k]).join(', ') || 'không'}.</p></details>}
  </div>;
}

export function Graph({graph}) {
  if (!graph?.nodes?.length) return <p className="muted">Chưa có đồ thị phù hợp.</p>;
  const priority = new Set(graph.edges.filter(edge => edge.relation_id).flatMap(edge => [edge.source,edge.target]));
  const visible = ['entity','document','source'].flatMap(kind => graph.nodes.filter(n => n.kind === kind).sort((a,b) => Number(priority.has(b.uid))-Number(priority.has(a.uid))).slice(0,kind === 'entity' ? 10 : 7));
  const positions = new Map();
  ['entity','document','source'].forEach((kind,column) => {const nodes=visible.filter(n => n.kind === kind);nodes.forEach((n,i) => positions.set(n.uid,{x:140+column*300,y:65+i*430/Math.max(nodes.length,1)}));});
  return <><p className="muted">{graph.live ? 'Đọc trực tiếp từ Neo4j' : 'Sơ đồ từ kho cục bộ'} · {graph.nodes.length} nút · {graph.edges.length} cạnh</p><div className="graph-scroll"><svg className="knowledge-graph" viewBox="0 0 880 540" role="img" aria-label="Đồ thị thực thể, tài liệu và nguồn">
    {['Thực thể','Tài liệu','Nguồn'].map((label,i) => <text key={label} x={140+i*300} y="24" textAnchor="middle">{label}</text>)}
    {graph.edges.filter(e => positions.has(e.source) && positions.has(e.target)).map((e,i) => {const a=positions.get(e.source),b=positions.get(e.target);return <line key={i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke={e.relation_id ? '#42685f' : '#d4d8d6'} strokeWidth={e.relation_id ? 2 : 1}><title>{e.type}</title></line>;})}
    {visible.map(n => {const p=positions.get(n.uid);return <g key={n.uid}><title>{n.label}</title><circle cx={p.x} cy={p.y} r={6} fill={n.kind === 'document' ? '#42685f' : '#818b87'}/><text x={p.x} y={p.y+20} textAnchor="middle" fontSize="12">{n.label.length>31 ? n.label.slice(0,29)+'…' : n.label}</text></g>;})}
  </svg></div><p className="muted">Quan hệ: {[...new Set(graph.edges.map(e => e.type))].join(', ')}. Hiển thị {visible.length}/{graph.nodes.length} nút.</p></>;
}

export function Inspector({result}) {
  if (!result) return null;
  const evidence=result.knowledge || result, retrieval=evidence.retrieval;
  return <details className="inspector"><summary>Chi tiết xử lý và bằng chứng</summary><div className="details-body">
    {result.trace?.length > 0 && <Table headings={['Thành phần','Kết quả','Thời gian']} rows={result.trace.filter(t => t.kind !== 'REQUEST').map(t => [t.sender,t.detail,`${t.elapsed_ms} ms`])}/>}
    {retrieval && <><p className="muted">{retrieval.content_backend} · {retrieval.executed_retrievers?.join(', ')} · {evidence.retrieval_rounds?.length || 0} vòng</p>{retrieval.warnings?.map(w => <p className="note" key={w}>{w}</p>)}
      {retrieval.semantic_paths?.length > 0 && <><h3>Đường đi tìm bằng chứng</h3><ul className="relation-trace">{retrieval.semantic_paths.map((p,i) => <li key={i}>{p.relation_id} · {p.subject} — {p.label} — {p.object} · [{p.card_id}] {p.source_title}</li>)}</ul></>}
      <Graph graph={evidence.graph || result.graph}/></>}
    {evidence.critique && <p className="muted">Bản nháp: {evidence.critique.passed ? 'đạt các kiểm tra hiện có' : evidence.critique.issues.join(', ')}. Không thay thế thẩm định chuyên môn.</p>}
    {evidence.generation?.fallback_reason && <p className="note">{evidence.generation.fallback_reason}</p>}
  </div></details>;
}

export function Result({result}) {
  return result ? <section className="panel result-panel"><h3>Kết quả</h3><Prediction prediction={result.prediction}/><Answer text={result.answer} sources={result.sources}/>{result.knowledge && <div className="related"><h3>Kiến thức liên quan</h3><Answer text={result.knowledge.answer} sources={result.knowledge.sources}/></div>}<p className="muted">{result.notice}</p><Inspector result={result}/></section> : null;
}

export function FeatureField({field, value, onChange, prefix='f', regression=false}) {
  const id=`${prefix}-${field}`;
  return <div className="field"><label htmlFor={id}>{labels[field] || field}</label>{!regression && field !== 'age' ? <select id={id} value={value ?? ''} onChange={event => onChange(event.target.value)}><option value="">Chưa biết</option><option value="0">{field === 'gender' ? 'Nữ' : 'Không'}</option><option value="1">{field === 'gender' ? 'Nam' : 'Có'}</option></select> : <input id={id} type="number" min={bounds[field]?.[0]} max={bounds[field]?.[1]} step={field === 'age' || field === 'sex' ? '1' : 'any'} value={value ?? ''} onChange={event => onChange(event.target.value)} required={regression}/> }</div>;
}
