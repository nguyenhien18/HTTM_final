export async function request(url, body, method = 'POST') {
  const response = await fetch(url, body === undefined ? {headers: {'Accept': 'application/json'}} : {
    method, headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body)
  });
  const data = response.status === 204 ? null : await response.json();
  if (!response.ok) {
    const error = new Error(typeof data?.detail === 'string' ? data.detail : 'Dữ liệu chưa hợp lệ. Hãy kiểm tra lại.');
    error.status = response.status; throw error;
  }
  return data;
}

export async function stream(url, body, onStep) {
  const response = await fetch(url, {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body)});
  if (!response.ok) {
    const data = await response.json(), error = new Error(typeof data.detail === 'string' ? data.detail : 'Không gửi được yêu cầu.');
    error.status = response.status; throw error;
  }
  let buffer = '', result;
  function consume(frame) {
    const kind = frame.split('\n').find(line => line.startsWith('event:'))?.slice(6).trim();
    const raw = frame.split('\n').filter(line => line.startsWith('data:')).map(line => line.slice(5).trim()).join('\n');
    if (!raw) return;
    const data = JSON.parse(raw);
    if (kind === 'step') onStep?.(data);
    if (kind === 'done') result = data;
    if (kind === 'error') { const error = new Error(data.detail || 'Không hoàn tất lượt.'); error.status = data.status; throw error; }
  }
  if (response.body?.getReader) {
    const reader = response.body.getReader(), decoder = new TextDecoder();
    try {
      while (true) {
        const part = await reader.read();
        buffer += decoder.decode(part.value || new Uint8Array(), {stream:!part.done}).replace(/\r/g, '');
        let index;
        while ((index = buffer.indexOf('\n\n')) >= 0) { consume(buffer.slice(0,index)); buffer = buffer.slice(index+2); }
        if (part.done) { if (buffer.trim()) consume(buffer); break; }
      }
    } finally { reader.releaseLock(); }
  } else (await response.text()).replace(/\r/g,'').split('\n\n').forEach(consume);
  if (!result) throw new Error('Kết nối bị ngắt. Hãy đồng bộ phiên trước khi gửi lại.');
  return result;
}

export const sessionKey = 'dialearn.session_ids';
export const activeKey = 'dialearn.active_session';
export function savedSessions() {
  try { const rows = JSON.parse(sessionStorage.getItem(sessionKey) || '[]'); return Array.isArray(rows) ? rows.filter(id => typeof id === 'string' && /^[a-f\d-]{36}$/.test(id)).slice(-20) : []; }
  catch { return []; }
}
export function saveSessions(ids, active) {
  try { sessionStorage.setItem(sessionKey, JSON.stringify(ids.slice(-20))); if (active) sessionStorage.setItem(activeKey, active); else sessionStorage.removeItem(activeKey); } catch {}
}
export function savedActive() { try { return sessionStorage.getItem(activeKey); } catch { return null; } }
