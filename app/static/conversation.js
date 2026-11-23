/* Session UI keeps the opaque session ID only in this page's memory. */
(() => {
  const nav = document.querySelector('nav');
  const button = document.createElement('button');
  button.type = 'button';
  button.dataset.tab = 'conversation';
  button.innerHTML = '<span>Hội thoại</span>';
  nav.querySelector('[data-tab=ask]').after(button);
  const section = document.createElement('section');
  section.id = 'conversation';
  section.className = 'tab';
  section.setAttribute('aria-labelledby', 'conversation-title');
  section.innerHTML = `
    <div class="page-heading"><h1 id="conversation-title">Hội thoại</h1>
    <p class="lead">Hỏi tiếp theo ngữ cảnh hoặc làm khảo sát minh họa từng bước.</p></div>
    <div class="panel session-controls">
      <div class="field"><label for="session-kind">Chức năng</label><select id="session-kind"><option value="qa">Hỏi đáp có ngữ cảnh</option><option value="consult">Hội thoại tổng hợp · hỏi và khảo sát</option><option value="survey">Khảo sát minh họa</option></select></div>
      <div class="field" id="strategy-field" hidden><label for="session-strategy">Cách chọn câu hỏi</label><select id="session-strategy"><option value="rl">Học tăng cường (Q-learning)</option><option value="confidence">Luật dừng theo độ tin cậy</option><option value="fixed">Hỏi đủ 8 câu theo thứ tự</option></select></div>
      <button class="primary" id="start-session">Bắt đầu phiên mới</button>
      <button class="quiet-button" id="delete-session" disabled>Kết thúc và xóa</button>
      <button class="quiet-button" id="sync-session" disabled>Đồng bộ phiên</button>
      <details class="session-privacy"><summary>Thông tin phiên và dữ liệu</summary><p class="small">Thông tin được giữ tạm trong bộ nhớ của máy chạy ứng dụng. Phiên hết hạn sau 30 phút không hoạt động hoặc được xóa khi bạn kết thúc; không ghi vào cơ sở dữ liệu. Ưu tiên mẫu công khai khi demo.</p></details>
    </div>
    <div class="conversation-grid qa-mode"><div>
      <div class="chat-workspace">
      <div id="chat-log" class="chat-log" role="log" aria-label="Nội dung hội thoại" aria-live="polite"><p class="chat-empty">Chọn chức năng, sau đó bấm Bắt đầu phiên mới.</p></div>
      <form id="chat-form" class="panel">
        <label for="chat-input">Tin nhắn của bạn</label><input id="chat-input" maxlength="1000" autocomplete="off" placeholder="Hãy bắt đầu phiên trước" disabled required>
        <div id="answer-choices" class="chips"></div>
        <div class="form-bottom"><button class="primary" type="submit" disabled>Gửi</button><button class="secondary" type="button" id="fill-public-example" hidden disabled>Điền mẫu công khai</button></div>
        <p id="chat-status" class="small" role="status"></p>
      </form>
      </div>
      <div id="chat-error" role="alert"></div>
    </div><div class="conversation-sidebar">
      <div id="profile-panel" class="panel" hidden><h2>Thông tin đã ghi nhận</h2><div id="session-profile"><p>Chưa có phiên đang hoạt động.</p></div></div>
      <div id="session-trace"></div>
      <p class="note survey-note" hidden>Khảo sát trả nhãn của bộ dữ liệu Sylhet. Điểm từ thông tin thiếu không phải xác suất mắc bệnh.</p>
    </div></div>`;
  document.querySelector('footer').before(section);
  button.onclick = () => activateTab(button);
  document.querySelector('#architecture .branches').insertAdjacentHTML('afterend', '<div class="node center"><strong>Khảo sát từng bước</strong><span>IntakeAgent dùng Masked MLP để tính điểm. Q-learning chọn câu tiếp theo hoặc dừng, còn chiến lược theo luật dừng dựa trên điểm.</span></div>');

  let current = null;
  let busy = false;
  const kind = $('#session-kind');
  const input = $('#chat-input');
  const error = $('#chat-error');

  function setBusy(value) {
    busy = value;
    $('#start-session').disabled = value;
    $('#delete-session').disabled = value || !current;
    $('#sync-session').disabled = value || !current;
    kind.disabled = value || !!current;
    $('#session-strategy').disabled = value || !!current;
    input.disabled = value || !current || current.status === 'complete';
    $('#chat-form button[type=submit]').disabled = input.disabled;
    $('#fill-public-example').disabled = input.disabled || !current?.pending_field;
    document.querySelectorAll('#answer-choices button').forEach(b => { b.disabled = input.disabled; });
  }
  function bubble(role, content, result) {
    const node = document.createElement('article');
    node.className = `chat-message ${role}`;
    let detail = '';
    if (result?.prediction) {
      const p = result.prediction;
      detail = `<p class="chat-score">${esc(p.label_text)} · ${(p.score * 100).toFixed(2)} điểm / 100</p><p class="small">Đã biết ${p.known_fields.length}/16 biến. Điểm mô hình chưa hiệu chuẩn thành nguy cơ cá nhân.</p>`;
    }
    if (result?.knowledge) detail += answerWithSources(result.knowledge.answer, result.knowledge.sources);
    if (result && window.renderInspector) detail += window.renderInspector(result);
    node.innerHTML = `<div class="label">${role === 'user' ? 'Bạn' : 'DiaLearn'}</div>${answerWithSources(content, result?.sources)}${detail}`;
    $('#chat-log').append(node);
    node.scrollIntoView({block: 'nearest', behavior: 'smooth'});
  }
  function render(result) {
    current = {...current, ...result};
    $('.conversation-grid').classList.toggle('qa-mode', current.kind === 'qa');
    $('#profile-panel').hidden = current.kind === 'qa';
    $('.survey-note').hidden = current.kind === 'qa';
    $('#fill-public-example').hidden = !current.pending_field;
    const profile = result.profile || {};
    $('#session-profile').innerHTML = Object.keys(profile).length
      ? table(['Thông tin', 'Giá trị'], Object.entries(profile).map(([k, v]) => [labels[k] || k, k === 'age' ? v : k === 'gender' ? (v ? 'Nam' : 'Nữ') : (v ? 'Có' : 'Không')]))
      : '<p class="small">Chưa thu thập thông tin khảo sát.</p>';
    if (result.intake_policy) {
      const p = result.intake_policy;
      const strategies = {rl: 'Q-learning', confidence: 'Luật dừng theo độ tin cậy', fixed: 'Thứ tự cố định'};
      $('#session-profile').insertAdjacentHTML('beforeend', `<p class="small">Đã trả lời ${p.answered}/${p.maximum_questions} câu · ${esc(strategies[p.strategy])}${p.unseen_state_fallback ? ' · Trạng thái chưa gặp, dùng thứ tự dự phòng' : ''}</p>`);
    }
    $('#session-trace').innerHTML = result.trace?.length ? trace(result.trace) : '';
    const options = !current.pending_field || current.status === 'complete' ? []
      : current.pending_field === 'age' ? [] : current.pending_field === 'gender' ? ['Nam', 'Nữ'] : ['Có', 'Không'];
    $('#answer-choices').innerHTML = options.map(text => `<button type="button" data-answer="${text}">${text}</button>`).join('');
    document.querySelectorAll('[data-answer]').forEach(b => { b.onclick = () => { input.value = b.dataset.answer; $('#chat-form').requestSubmit(); }; });
    input.placeholder = current.assessment_complete ? 'Bạn có thể hỏi tiếp theo thông tin đã ghi nhận.' : current.status === 'complete' ? 'Khảo sát đã hoàn tất. Bắt đầu phiên mới để làm lại.'
      : current.pending_field === 'age' ? 'Ví dụ: tôi 40 tuổi' : current.kind === 'qa' ? 'Ví dụ: tiểu đường → triệu chứng → HbA1c là gì?' : 'Trả lời câu hỏi đang hiển thị';
    $('#chat-status').textContent = result.assessment_complete ? 'Đã hoàn tất khảo sát minh họa. Bạn có thể hỏi tiếp trong cùng phiên.' : result.status === 'complete' ? 'Đã hoàn tất khảo sát. Bạn có thể kết thúc hoặc bắt đầu phiên mới.'
      : current.turn ? `Đã gửi ${current.turn} lượt.` : 'Phiên đã bắt đầu.';
    bubble('assistant', result.answer, result);
  }
  kind.onchange = () => { $('#strategy-field').hidden = kind.value === 'qa'; };
  $('#start-session').onclick = async () => {
    if (busy) return;
    setBusy(true); error.innerHTML = '';
    try {
      if (current) {
        const deleted = await fetch(`/api/sessions/${current.session_id}`, {method: 'DELETE'});
        if (!deleted.ok) throw Error('Không xóa được phiên cũ. Hãy thử lại.');
        current = null;
      }
      const result = await api('/api/sessions', {kind: kind.value, strategy: $('#session-strategy').value});
      $('#chat-log').innerHTML = ''; input.value = '';
      render(result);
    } catch (e) { error.innerHTML = `<div class="error">${esc(e.message)}</div>`; }
    finally { setBusy(false); }
  };
  $('#delete-session').onclick = async () => {
    if (!current || busy) return;
    setBusy(true); error.innerHTML = '';
    try {
      const response = await fetch(`/api/sessions/${current.session_id}`, {method: 'DELETE'});
      if (!response.ok) throw Error('Không xóa được phiên. Hãy thử lại.');
      current = null;
      $('#chat-log').innerHTML = '<p class="chat-empty">Đã kết thúc và xóa thông tin của phiên. Bạn có thể bắt đầu phiên mới.</p>';
      $('#session-profile').innerHTML = '<p class="small">Chưa có phiên đang hoạt động.</p>';
      $('#session-trace').innerHTML = ''; $('#answer-choices').innerHTML = '';
      $('#profile-panel').hidden = true;
      $('.survey-note').hidden = true;
      $('#fill-public-example').hidden = true;
      $('.conversation-grid').classList.add('qa-mode');
      $('#chat-status').textContent = ''; input.value = '';
    } catch (e) { error.innerHTML = `<div class="error">${esc(e.message)}</div>`; }
    finally { setBusy(false); }
  };
  $('#chat-form').onsubmit = async event => {
    event.preventDefault();
    if (!current || busy || !input.value.trim()) return;
    const message = input.value.trim();
    setBusy(true); error.innerHTML = ''; $('#chat-status').textContent = 'Đang xử lý…';
    try {
      const result = await streamApi(`/api/sessions/${current.session_id}/messages/stream`, {message, turn: current.turn + 1}, row => {
        $('#session-trace').innerHTML = progressPanel(row);
      });
      bubble('user', message); input.value = ''; render(result);
    } catch (e) { error.innerHTML = `<div class="error">${esc(e.message)}</div>`; $('#chat-status').textContent = 'Tin nhắn chưa được ghi nhận. Kiểm tra câu trả lời hoặc bắt đầu phiên mới nếu phiên đã hết hạn.'; }
    finally { setBusy(false); }
  };
  $('#sync-session').onclick = async () => {
    if (!current || busy) return;
    setBusy(true);
    try {
      const result = await api(`/api/sessions/${current.session_id}`);
      if (result.turn > current.turn) render(result);
      else $('#chat-status').textContent = 'Trạng thái đã đồng bộ. Có thể gửi lại tin nhắn.';
    } catch (e) { error.innerHTML = `<div class="error">${esc(e.message)}</div>`; }
    finally { setBusy(false); }
  };
  $('#fill-public-example').onclick = async () => {
    if (!current?.pending_field || busy) return;
    setBusy(true);
    try {
      const example = (await api('/api/examples/classifier'))[0];
      const field = current.pending_field, value = example.features[field];
      input.value = field === 'age' ? String(value) : field === 'gender' ? (value ? 'Nam' : 'Nữ') : (value ? 'Có' : 'Không');
      $('#chat-status').textContent = `Đã điền câu trả lời từ mẫu test công khai #${example.test_id}. Bấm Gửi trả lời để tiếp tục.`;
    } catch (e) { error.innerHTML = `<div class="error">${esc(e.message)}</div>`; }
    finally { setBusy(false); }
  };
  const extra = document.createElement('div');
  extra.id = 'extended-metrics'; $('#results').append(extra);
  api('/api/metrics').then(data => {
    let content = '';
    if (data.intake_metrics) {
      const m = data.intake_metrics;
      const policyNames = {rl: 'Q-learning', fixed: 'Hỏi đủ 8 câu', confidence: 'Luật dừng sớm', random: 'Ngẫu nhiên'};
      content += `<div class="panel"><h3>Khảo sát từng bước</h3><p>Masked MLP + Q-learning · ${m.test_n} mẫu test giữ riêng · ${m.episodes.toLocaleString('vi-VN')} episode huấn luyện</p>${table(['Chính sách','Reward TB','Số câu TB','Balanced acc.','F1'], Object.entries(m.evaluation).map(([name, v]) => [policyNames[name] || name, fmt(v.mean_reward), Number(v.mean_questions).toFixed(2), fmt(v.balanced_accuracy), fmt(v.f1)]))}<p>RL có thể đánh đổi độ chính xác để giảm số câu. Kết quả của một lần chia dữ liệu nhỏ, chưa chứng minh ưu thế trên quần thể khác.</p></div>`;
    }
    if (data.system_metrics) {
      const architectureNames = {retrieval_only: 'Chỉ truy xuất', without_safety: 'Bỏ agent an toàn', full: 'Luồng đầy đủ'};
      content += `<details class="panel report-section"><summary>Kiểm tra vai trò các thành phần</summary>${table(['Cấu hình','Đúng / tổng','Tỷ lệ'], Object.entries(data.system_metrics.architectures).map(([name, v]) => [architectureNames[name] || name, `${v.correct}/${v.n}`, fmt(v.accuracy)]))}<p>22 tình huống phát triển do tác giả xây dựng. Kết quả kiểm tra luồng và nguồn, không đại diện cho hiệu quả y khoa hoặc người dùng độc lập.</p></details>`;
    }
    extra.innerHTML = content;
  }).catch(() => { extra.innerHTML = '<p class="small">Chưa tải được kết quả mở rộng.</p>'; });
})();
