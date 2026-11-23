const $ = selector => document.querySelector(selector);
const esc = value => String(value).replace(/[&<>"']/g, character => ({
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
}[character]));

async function api(url, data) {
  const response = await fetch(url, data ? {
    method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data)
  } : {});
  const result = await response.json();
  if (!response.ok) throw Error(typeof result.detail === 'string' ? result.detail : JSON.stringify(result.detail));
  return result;
}

function activateTab(button) {
  document.querySelectorAll('nav button').forEach(item => {
    item.classList.remove('active');
    item.removeAttribute('aria-current');
  });
  document.querySelectorAll('.tab').forEach(item => item.classList.remove('active'));
  button.classList.add('active');
  button.setAttribute('aria-current', 'page');
  $('#' + button.dataset.tab).classList.add('active');
}
document.querySelectorAll('nav button').forEach(button => {
  button.onclick = () => activateTab(button);
});

function table(headings, rows, className = '') {
  return `<div class="table-scroll"><table class="${className}"><thead><tr>${headings.map(heading =>
    `<th scope="col">${esc(heading)}</th>`).join('')}</tr></thead><tbody>${rows.map(row =>
    `<tr>${row.map(value => `<td>${esc(value)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
}

function trace(rows) {
  return `<details class="trace-details"><summary>Chi tiết xử lý · ${rows.length} thông điệp</summary>${table(
    ['Gửi → nhận', 'Loại', 'Thời gian'], rows.map(row => [
      `${row.sender} → ${row.receiver}`, row.kind, `${row.elapsed_ms} ms`
    ]), 'trace')}</details>`;
}

let evidenceSequence = 0;
function answerWithSources(answer, rows = []) {
  rows ??= [];
  const prefix = `answer-evidence-${++evidenceSequence}-`;
  const byId = new Map(rows.map(row => [row.id, row]));
  const text = String(answer ?? '').split(/(\[K\d+\])/g).map(part => {
    const id = part.slice(1, -1);
    return /^\[K\d+\]$/.test(part) && byId.has(id)
      ? `<a class="inline-citation" data-open-citation href="#${prefix}${id}">${esc(part)}</a>`
      : esc(part);
  }).join('');
  const references = rows.map(source => {
    const excerpt = source.quote_excerpt
      ? `<blockquote lang="${esc(source.quote_lang || '')}">${esc(source.quote_excerpt)}</blockquote>`
      : '<p class="small">Bấm mở nguồn để xem nội dung gốc.</p>';
    return `<details class="citation-evidence" id="${prefix}${esc(source.id)}">
      <summary>[${esc(source.id)}] ${esc(source.title)}</summary>
      <p class="small">${esc(source.source_title)} · ${esc(source.locator)}</p>
      <div class="citation-columns">
        <div><strong>Trích đoạn gốc</strong>${excerpt}</div>
        <div><strong>Tóm lược tiếng Việt</strong><p>${esc(source.summary || '')}</p></div>
      </div>
      <a href="${esc(source.source_link || source.url)}" target="_blank" rel="noopener noreferrer">Mở tài liệu gốc</a>
    </details>`;
  }).join('');
  return `<div class="answer">${text}</div>${references ? `<div class="sources"><div class="label">Tài liệu tham khảo</div>${references}</div>` : ''}`;
}

document.addEventListener('click', event => {
  const link = event.target.closest?.('[data-open-citation]');
  if (!link) return;
  const target = document.getElementById(link.getAttribute('href').slice(1));
  if (!target) return;
  event.preventDefault();
  target.open = true;
  target.querySelector('summary').focus();
});

const statusLabels = {
  answer: 'Đã trả lời', clarify: 'Cần làm rõ', abstain: 'Chưa có thông tin phù hợp',
  refused: 'Không hỗ trợ yêu cầu này', urgent: 'Cần trợ giúp y tế', ok: 'Hoàn tất'
};
function output(result) {
  let prediction = '';
  if (result.prediction) {
    const item = result.prediction;
    prediction = `<div class="label">${esc(item.model)}</div>
      <div class="score">${item.task === 'classifier' ? (item.score * 100).toFixed(2) + ' điểm / 100' : item.prediction.toFixed(2)}</div>
      <p>${esc(item.label_text || item.meaning)}</p>
      ${item.task === 'classifier' ? `<p class="small">Ngưỡng phân loại: ${item.threshold}. Điểm chưa hiệu chuẩn thành nguy cơ cá nhân.</p>` : ''}`;
  }
  return `<div class="panel result-panel">
    <div class="result-head"><strong>Kết quả</strong><span class="badge">${esc(statusLabels[result.status] || result.status)}</span></div>
    ${prediction}${answerWithSources(result.answer, result.sources)}
    ${result.knowledge ? `<div class="related-knowledge"><h3>Thông tin liên quan</h3>${answerWithSources(result.knowledge.answer, result.knowledge.sources)}</div>` : ''}
    <p class="small result-notice">${esc(result.notice)}</p>${window.renderInspector ? window.renderInspector(result) : trace(result.trace)}</div>`;
}

$('#qa-form').onsubmit = async event => {
  event.preventDefault();
  const button = event.target.querySelector('button[type=submit]');
  button.disabled = true;
  $('#qa-output').innerHTML = '<p class="small">Đang tìm tài liệu…</p>';
  try {
    const result = await streamApi('/api/consult/stream', {question: $('#question').value, method: $('#method').value}, row => {
      $('#qa-output').innerHTML = progressPanel(row);
    });
    $('#qa-output').innerHTML = output(result);
  } catch (error) {
    $('#qa-output').innerHTML = `<div class="error">${esc(error.message)}</div>`;
  } finally {
    button.disabled = false;
  }
};
document.querySelectorAll('[data-question]').forEach(button => {
  button.onclick = () => {
    $('#question').value = button.dataset.question;
    $('#qa-form').requestSubmit();
  };
});

const labels = {
  age: 'Tuổi', gender: 'Giới tính theo dữ liệu', polyuria: 'Tiểu nhiều', polydipsia: 'Khát nhiều',
  weight_loss: 'Sụt cân đột ngột', weakness: 'Mệt yếu', polyphagia: 'Ăn nhiều', thrush: 'Nhiễm nấm sinh dục',
  blurred_vision: 'Nhìn mờ', itching: 'Ngứa', irritability: 'Dễ kích thích', delayed_healing: 'Chậm lành',
  paresis: 'Yếu / liệt một phần', stiffness: 'Cứng cơ', alopecia: 'Rụng tóc', obesity: 'Béo phì',
  sex: 'Giới tính mã 1/2', bmi: 'BMI', bp: 'Huyết áp trung bình', s1: 's1 · TC', s2: 's2 · LDL',
  s3: 's3 · HDL', s4: 's4 · TCH', s5: 's5 · LTG', s6: 's6 · GLU'
};
let current = {};
function featureInput(field, value, task) {
  const control = task === 'classifier' && field !== 'age'
    ? `<select id="f-${field}" data-field="${field}">
      <option value="0" ${value === 0 ? 'selected' : ''}>${field === 'gender' ? 'Nữ' : 'Không'}</option>
      <option value="1" ${value === 1 ? 'selected' : ''}>${field === 'gender' ? 'Nam' : 'Có'}</option></select>`
    : `<input id="f-${field}" data-field="${field}" type="number" step="any" value="${value}" required>`;
  return `<div class="field"><label for="f-${field}">${esc(labels[field] || field)}</label>${control}</div>`;
}
async function loadExample() {
  const task = $('#task').value;
  const rows = await api('/api/examples/' + task);
  if ($('#task').value !== task) return;
  current = rows[0].features;
  $('#task-meaning').textContent = task === 'classifier'
    ? 'Phân loại nhãn Positive/Negative của bộ khảo sát, không kết luận chẩn đoán. Giới tính được mã hóa nam = 1, nữ = 0.'
    : 'Dự đoán chỉ số tiến triển sau một năm của bộ Diabetes. Nhập s1–s6 và huyết áp đúng thang đo của bộ dữ liệu; đầu ra không phải đường huyết hay phần trăm.';
  const basicFields = task === 'classifier' ? ['age', 'gender'] : ['age', 'sex', 'bmi', 'bp'];
  const groups = [
    ['Thông tin chung', Object.entries(current).filter(([key]) => basicFields.includes(key))],
    [task === 'classifier' ? 'Biểu hiện theo khảo sát' : 'Chỉ số xét nghiệm theo bộ dữ liệu', Object.entries(current).filter(([key]) => !basicFields.includes(key))]
  ];
  $('#feature-form').innerHTML = groups.map(([title, fields]) =>
    `<fieldset class="feature-group"><legend>${title}</legend><div class="feature-fields">${fields.map(([key, value]) => featureInput(key, value, task)).join('')}</div></fieldset>`
  ).join('');
}
$('#task').onchange = loadExample;
$('#load-example').onclick = loadExample;
$('#prediction-form').onsubmit = async event => {
  event.preventDefault();
  const button = event.target.querySelector('button');
  button.disabled = true;
  try {
    const features = {};
    document.querySelectorAll('[data-field]').forEach(input => {
      if (input.value === '') throw Error('Hãy nhập đủ các trường');
      features[input.dataset.field] = Number(input.value);
    });
    const result = await api('/api/consult', {
      task: $('#task').value, features, question: 'Xét nghiệm chẩn đoán được thực hiện thế nào?'
    });
    $('#prediction-output').innerHTML = output(result);
  } catch (error) {
    $('#prediction-output').innerHTML = `<div class="error">${esc(error.message)}</div>`;
  } finally {
    button.disabled = false;
  }
};

const fmt = number => Number(number).toFixed(4);
async function init() {
  try {
    const health = await api('/api/health');
    $('#backend').textContent = health.knowledge.backend;
    await loadExample();
    const data = await api('/api/metrics');
    const classifier = data.model_metrics.classifier[0];
    const regressor = data.model_metrics.regressor[0];
    $('#metrics').innerHTML = `<div class="metrics-grid">
      <div class="panel"><h3>Phân loại khảo sát</h3><p>Khảo sát Sylhet · ${classifier.test_n} mẫu test · seed 42</p>
      ${table(['Mô hình', 'Accuracy', 'F1', 'AUC'], [
        ['MLP', fmt(classifier.mlp.accuracy), fmt(classifier.mlp.f1), fmt(classifier.mlp.auc)],
        ...Object.entries(classifier.baselines).filter(([name]) => name !== 'Majority').map(([name, item]) => [name, fmt(item.accuracy), fmt(item.f1), fmt(item.auc)])])}
      <p>520 dòng gốc, còn 250 mẫu người trưởng thành sau xử lý trùng và tuổi.</p></div>
      <div class="panel"><h3>Dự đoán tiến triển</h3><p>Diabetes · ${regressor.test_n} mẫu test · seed 42</p>
      ${table(['Mô hình', 'MAE', 'RMSE', 'R²'], [
        ['MLP', fmt(regressor.mlp.mae), fmt(regressor.mlp.rmse), fmt(regressor.mlp.r2)],
        ...Object.entries(regressor.baselines).map(([name, item]) => [name, fmt(item.mae), fmt(item.rmse), fmt(item.r2)])])}
      <p>Đầu ra là chỉ số tiến triển sau một năm. MLP chưa vượt Ridge trong cấu hình này.</p></div></div>
      <details class="panel report-section"><summary>Chất lượng truy xuất tài liệu</summary>
      <p>32 câu có nguồn và 8 câu ngoài phạm vi.</p>
      ${table(['Phương pháp', 'Hit@1', 'Hit@3', 'MRR@3'], Object.entries(data.retrieval_metrics.results).map(([name, item]) => [name, fmt(item.hit1), fmt(item.hit3), fmt(item.mrr3)]))}
      <p>Bộ câu hỏi do tác giả biên soạn, chưa đại diện cho người dùng độc lập.</p></details>
      <details class="panel report-section"><summary>Q-learning điều phối hỏi đáp</summary>
      <p>8 trạng thái, 3 hành động: trả lời, hỏi rõ hoặc từ chối. Huấn luyện 10.000 episode trong môi trường mô phỏng.</p>
      ${table(['Chính sách', 'Reward trung bình · seed 101'], Object.entries(data.policy_metrics.evaluation[0]).filter(([key]) => key !== 'seed').map(([name, item]) => [name, fmt(item.mean_reward)]))}
      <p>Chính sách không quyết định thuốc hoặc điều trị.</p></details>`;
  } catch (error) {
    $('#backend').textContent = 'Chưa kết nối';
    $('#metrics').innerHTML = `<div class="error">${esc(error.message)}</div>`;
  }
}
init();
