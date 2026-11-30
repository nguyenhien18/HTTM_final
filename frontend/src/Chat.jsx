import React, {useEffect, useRef, useState} from 'react';
import {request, savedActive, savedSessions, saveSessions, stream} from './api';
import {Answer, ErrorNotice, FeatureField, Heading, Inspector, Prediction} from './components';
import {emptyProfile, fields, labels, numericProfile, valueText} from './fields';

const assessmentLabels={not_started:'Chưa khảo sát',asking:'Đang khảo sát',paused:'Tạm dừng khảo sát',awaiting_confirmation:'Chờ xác nhận hồ sơ',completed:'Đã hoàn tất khảo sát',cancelled:'Đã hủy khảo sát',insufficient:'Chưa đủ dữ liệu',unsupported:'Ngoài phạm vi mô hình'};

export default function Chat({externalSession, onExternalOpened}) {
  const [session,setSession]=useState(null), [ids,setIds]=useState(savedSessions), [busy,setBusy]=useState(true);
  const [draft,setDraft]=useState(''), [error,setError]=useState(null), [notice,setNotice]=useState(''), [needsSync,setNeedsSync]=useState(false);
  const [editing,setEditing]=useState(false), [editValues,setEditValues]=useState({}), [samples,setSamples]=useState([]), [sample,setSample]=useState('');
  const current=useRef(null), registry=useRef(ids), lock=useRef(false), pendingSend=useRef(null), input=useRef(null), end=useRef(null);

  function applyState(state) {
    current.current=state; setSession(state);
    const next=[...new Set([...registry.current,state.session_id])].slice(-20);
    registry.current=next;setIds(next);saveSessions(next,state.session_id);
  }
  async function restore(id) {const state=await request(`/api/sessions/${id}`);applyState(state);return state;}
  async function create() {setDraft('');pendingSend.current=null;setNeedsSync(false);setEditing(false);const state=await request('/api/sessions',{});await restore(state.session_id);setNotice('Đã bắt đầu cuộc trò chuyện mới.');}
  async function perform(operation) {
    if(lock.current)return;
    lock.current=true;setBusy(true);setError(null);
    try {await operation();}
    catch(failure) {
      setError(failure);
      if(failure.status===404) {
        const next=registry.current.filter(id=>id!==current.current?.session_id);registry.current=next;setIds(next);saveSessions(next,null);
        current.current=null;setSession(null);setNeedsSync(false);setNotice('Phiên đã hết hạn hoặc máy chủ đã khởi động lại. Hãy tạo phiên mới.');
      } else if(current.current) setNeedsSync(true);
    } finally {lock.current=false;setBusy(false);}
  }
  useEffect(()=>{
    const active=savedActive();
    perform(async()=>{if(active && registry.current.includes(active))await restore(active);else await create();});
    request('/api/examples/classifier').then(rows=>{setSamples(rows);setSample(String(rows[0]?.test_id ?? ''));}).catch(()=>{});
  },[]);
  useEffect(()=>{if(externalSession && !busy){onExternalOpened?.();setDraft('');perform(async()=>{await restore(externalSession);setNeedsSync(false);setEditing(false);});}},[externalSession,busy]);
  useEffect(()=>{end.current?.scrollIntoView({block:'nearest'});},[session?.turn,session?.session_id]);
  useEffect(()=>{if(!busy && current.current && !editing)input.current?.focus();},[busy]);

  async function synchronize() {
    const state=await restore(current.current.session_id), pending=pendingSend.current;
    if(pending && state.turn>=pending.turn) {setDraft('');pendingSend.current=null;setNotice('Lượt đã được ghi nhận. Trạng thái đã đồng bộ.');}
    else setNotice('Đã đồng bộ. Bạn có thể tiếp tục hoặc gửi lại tin nhắn.');
    setNeedsSync(false);
  }
  function sendMessage(message) {
    const text=message.trim();if(!text || !current.current || needsSync)return;
    perform(async()=>{
      const turn=current.current.turn+1;pendingSend.current={turn,message:text};
      const response=await stream(`/api/sessions/${current.current.session_id}/messages/stream`,{message:text,turn},()=>setNotice('Đang tìm và kiểm tra thông tin…'));
      current.current={...current.current,...response};await restore(response.session_id);
      setDraft('');pendingSend.current=null;setNeedsSync(false);setNotice('');
    });
  }
  async function patch(body) {await request(`/api/sessions/${current.current.session_id}/profile`,{turn:current.current.turn+1,...body},'PATCH');await restore(current.current.session_id);setNeedsSync(false);}
  async function remove() {
    await request(`/api/sessions/${current.current.session_id}`,{},'DELETE');
    const next=registry.current.filter(id=>id!==current.current.session_id);registry.current=next;setIds(next);saveSessions(next,null);
    current.current=null;setSession(null);setEditing(false);setDraft('');setNeedsSync(false);setNotice('Đã kết thúc và xóa cuộc trò chuyện. Bạn có thể tạo phiên mới.');
  }
  async function download() {
    const data=await request(`/api/sessions/${current.current.session_id}/summary`);
    const url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'})), link=document.createElement('a');
    link.href=url;link.download='dialearn-summary.json';link.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
  }
  const profile=session?.profile || {}, evidence=session?.profile_evidence || {};
  const choices=[...new Set([...(session?.pending_field==='gender' ? ['Nam','Nữ'] : session?.pending_field && session.pending_field!=='age' ? ['Có','Không'] : []),...(session?.suggested_actions || [])])];
  return <>
    <Heading title="Hội thoại">Tìm hiểu kiến thức có nguồn hoặc làm khảo sát minh họa từng bước.</Heading>
    <div className="session-toolbar">
      <div className="field session-picker"><label htmlFor="session-select">Cuộc trò chuyện</label><select id="session-select" value={session?.session_id || ''} disabled={busy || !ids.length} onChange={event=>{const id=event.target.value;setDraft('');perform(async()=>{current.current={session_id:id};await restore(id);setNeedsSync(false);setEditing(false);});}}><option value="" disabled>Chọn phiên</option>{ids.map((id,i)=><option key={id} value={id}>Cuộc trò chuyện {i+1}</option>)}</select></div>
      <button id="start-session" disabled={busy} onClick={()=>perform(create)}>Phiên mới</button>
      <button id="sync-session" disabled={busy || !session} onClick={()=>perform(synchronize)}>Đồng bộ</button>
      <details className="toolbar-menu"><summary>Thao tác khác</summary><div><button id="download-summary" disabled={busy || !session} onClick={()=>perform(download)}>Tải tóm tắt</button><button id="delete-session" className="danger-text" disabled={busy || !session} onClick={()=>perform(remove)}>Kết thúc và xóa</button></div></details>
    </div>
    <div className="conversation-grid">
      <div className="chat-column">
        <div id="chat-log" className="chat-log" role="log" aria-live="polite" aria-label="Nội dung hội thoại">
          {session ? session.history?.map(row=><article key={row.id} className={`chat-message ${row.role}`}><p className="message-author">{row.role==='user' ? 'Bạn' : 'DiaLearn'}</p><Answer text={row.content} sources={row.sources}/><Prediction prediction={row.prediction}/>{row.knowledge && <div className="related"><Answer text={row.knowledge.answer} sources={row.knowledge.sources}/></div>}</article>) : <div className="empty-state"><h2>{busy ? 'Đang mở cuộc trò chuyện…' : 'Bắt đầu một cuộc trò chuyện'}</h2><p>{notice || 'Hỏi kiến thức về tiểu đường hoặc yêu cầu làm khảo sát.'}</p>{!busy && <button className="primary" onClick={()=>perform(create)}>Tạo phiên mới</button>}</div>}
          <div ref={end}/>
        </div>
        <div id="chat-error"><ErrorNotice error={error}><p className="muted">{session ? 'Hãy bấm Đồng bộ trước khi thử lại.' : 'Bấm Phiên mới để tiếp tục.'}</p></ErrorNotice></div>
        <form id="chat-form" className="composer" onSubmit={event=>{event.preventDefault();sendMessage(draft);}}>
          <label htmlFor="chat-input">Tin nhắn của bạn</label><textarea ref={input} id="chat-input" rows={3} maxLength={1000} value={draft} disabled={busy || !session || needsSync} onChange={event=>setDraft(event.target.value)} placeholder={session?.pending_question?.text || 'Ví dụ: HbA1c phản ánh điều gì?'} onKeyDown={event=>{if(event.key==='Enter' && !event.shiftKey && !event.nativeEvent.isComposing){event.preventDefault();sendMessage(draft);}}}/>
          <div id="answer-choices" className="chips">{choices.map(text=><button type="button" disabled={busy || needsSync} key={text} onClick={()=>sendMessage(text)}>{text}</button>)}</div>
          <div className="composer-bottom"><span className="muted">Enter để gửi · Shift + Enter để xuống dòng</span><button className="primary" type="submit" disabled={busy || !session || needsSync || !draft.trim()}>{busy ? 'Đang xử lý…' : 'Gửi tin nhắn'}</button></div>
          <p id="chat-status" role="status" className="muted">{busy ? 'Đang xử lý yêu cầu…' : notice || (session && `${assessmentLabels[session.assessment_state] || ''} · lượt ${session.turn} · đã hỏi ${session.question_count || 0} câu. ${session.pending_question?.text || ''}`)}</p>
        </form>
        <div className="chips prompts">{['HbA1c là gì?','Tiểu đường ăn chuối được không?','Bắt đầu khảo sát'].map(text=><button key={text} disabled={busy || !session || needsSync} onClick={()=>sendMessage(text)}>{text}</button>)}</div>
        <p id="chat-execution" className="execution-note">Lượt này: {session?.execution_mode || '—'}{session?.execution?.fallback_reasons?.length ? ' · '+session.execution.fallback_reasons.join(' ') : ''}</p>
      </div>
      <aside className="profile-sidebar">
        <section className="panel"><div className="section-heading"><h2>Hồ sơ đã ghi nhận</h2><span className="counter">{Object.keys(profile).length}/16</span></div><p id="profile-version" className="muted">Phiên bản {session?.profile_version || 0} · {session?.profile_confirmed ? 'đã xác nhận' : 'chưa xác nhận tổng hợp'}</p>
          <div id="session-profile">{Object.keys(profile).length ? <dl className="profile-list">{Object.entries(profile).map(([key,value])=><div key={key}><dt>{labels[key]}</dt><dd><details><summary>{valueText(key,value)}</summary>{evidence[key]?.map((item,i)=><p className="muted" key={i}>{item.source} · bản thân · lượt {item.turn}</p>)}</details></dd></div>)}</dl> : <p className="muted">Chưa có thông tin. Dữ liệu thiếu được giữ là chưa biết.</p>}
            {session?.skipped_fields?.length>0 && <p className="muted">Đã bỏ qua: {session.skipped_fields.map(key=>labels[key]).join(', ')}.</p>}
            {session?.proposed_changes?.length>0 && <p className="note">Có thông tin mơ hồ hoặc thay đổi đang chờ xác nhận; chưa được dùng để dự đoán.</p>}
            {session?.previous_prediction && <p className="note">Kết quả trước đã hết hiệu lực do hồ sơ thay đổi.</p>}
            {Object.keys(evidence).some(key=>!(key in profile)) && <details><summary>Thông tin đã xóa</summary>{Object.keys(evidence).filter(key=>!(key in profile)).map(key=><p className="muted" key={key}>{labels[key]}: {evidence[key].map(item=>item.source).join(' · ')}</p>)}</details>}
          </div>
          <button id="edit-profile" disabled={busy || !session || needsSync} onClick={()=>{setEditing(!editing);setEditValues({...emptyProfile(fields),...profile});}}>Kiểm tra và sửa hồ sơ</button>
          {editing && <form id="edit-profile-form" className="profile-editor" onSubmit={event=>{event.preventDefault();perform(async()=>{await patch({values:numericProfile(editValues),deletes:fields.filter(key=>editValues[key]==='')});setEditing(false);});}}><div className="field-grid">{fields.map(field=><FeatureField key={field} field={field} value={editValues[field]} prefix="edit" onChange={value=>setEditValues(previous=>({...previous,[field]:value}))}/>)}</div><button className="primary" disabled={busy}>Lưu thay đổi</button></form>}
        </section>
        <details className="panel"><summary>Dữ liệu mẫu công khai</summary><p className="muted">Chỉ nạp khi bấm nút. Đây là mẫu test, không phải hồ sơ của bạn.</p><label htmlFor="chat-sample">Chọn mẫu</label><select id="chat-sample" value={sample} onChange={event=>setSample(event.target.value)}><option value="">Chọn mẫu</option>{samples.map(row=><option key={row.test_id} value={row.test_id}>Mẫu công khai #{row.test_id}</option>)}</select><button id="fill-public-example" disabled={busy || !session || !sample || needsSync} onClick={()=>perform(()=>patch({public_sample_id:Number(sample)}))}>Nạp mẫu công khai</button><p id="chat-sample-label" className="muted">{session?.sample_id!=null && `Mẫu công khai #${session.sample_id}${session.sample_modified ? ' · đã chỉnh sửa' : ' · chưa chỉnh sửa'}`}</p></details>
        <details className="panel"><summary>Thông tin về phiên</summary><p className="muted">Hồ sơ và hội thoại giữ trong RAM tối đa 30 phút không hoạt động. Tab này chỉ lưu ID phiên. Khởi động lại máy chủ sẽ xóa phiên.</p></details>
        <div id="session-trace"><Inspector result={session}/></div>
      </aside>
    </div>
  </>;
}
