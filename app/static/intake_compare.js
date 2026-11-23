(() => {
  const form = $('#compare-form');
  const select = $('#compare-sample');
  const button = form.querySelector('button');
  const status = $('#compare-status');
  const output = $('#compare-output');
  const number = new Intl.NumberFormat('vi-VN', {maximumFractionDigits: 2});
  const score = value => number.format(value * 100);
  const label = value => value ? 'Positive' : 'Negative';
  const names = {rl: 'Học tăng cường (RL)', confidence: 'Luật dừng theo độ tin cậy'};

  function formatValue(step) {
    if (step.field === 'age') return `${step.value} tuổi`;
    if (step.field === 'gender') return step.value ? 'Nam' : 'Nữ';
    return step.value ? 'Có' : 'Không';
  }

  function renderRun(run, data) {
    const [low, high] = data.confidence_band;
    const why = {
      all_questions_answered: `Đã hỏi đủ ${data.maximum_questions} câu.`,
      q_table: 'Bảng Q chọn hành động dừng với thông tin đã biết.',
      score_below_band: `Điểm mô hình thấp hơn ${score(low)} trên 100.`,
      score_above_band: `Điểm mô hình cao hơn ${score(high)} trên 100.`,
    };
    return `<article class="panel compare-run">
      <h2>${esc(names[run.strategy])}</h2>
      <p class="compare-outcome"><strong>${esc(run.question_count)} câu</strong> · ${label(run.prediction.label)} · ${score(run.prediction.score)} điểm / 100</p>
      <p class="small">${run.matches_label ? 'Khớp nhãn mẫu' : 'Khác nhãn mẫu'}</p>
      <ol class="compare-steps">${run.steps.map(step => `<li>
        <strong>${esc(step.question)}</strong>
        <span>Trả lời ${esc(formatValue(step))} · Điểm sau khi trả lời ${score(step.score_after)} / 100</span>
      </li>`).join('')}</ol>
      <p class="compare-stop"><strong>Dừng</strong> · ${esc(why[run.stop_reason] || 'Đã kết thúc khảo sát.')}</p>
    </article>`;
  }

  function render(data) {
    const [low, high] = data.confidence_band;
    const stats = data.benchmark;
    const benchmark = stats.rl && stats.confidence
      ? `<section class="panel"><h2>Kết quả trên ${esc(stats.rl.n)} mẫu kiểm tra</h2>
        ${table(['Chiến lược', 'Số câu trung bình', 'Độ chính xác cân bằng', 'Điểm thưởng trung bình'],
          Object.entries(stats).map(([strategy, row]) => [
            names[strategy], number.format(row.mean_questions),
            `${score(row.balanced_accuracy)}%`, number.format(row.mean_reward)
          ]))}
        <p class="small">Độ chính xác cân bằng lấy trung bình tỷ lệ đoán đúng của từng lớp.</p></section>`
      : '';
    return `<p class="compare-sample-label"><strong>Mẫu #${esc(data.test_id)}</strong> · Nhãn có sẵn trong dữ liệu ${label(data.truth)}</p>
      <p class="small">Luật dừng sớm sau ít nhất ${esc(data.minimum_questions)} câu nếu điểm dưới ${score(low)} hoặc trên ${score(high)}. Ngưỡng phân loại là ${score(data.runs[0].prediction.threshold)} điểm / 100.</p>
      <div class="compare-runs">${data.runs.map(run => renderRun(run, data)).join('')}</div>
      <p class="small">Điểm dùng để phân loại nhãn khảo sát, chưa hiệu chuẩn thành nguy cơ cá nhân.</p>${benchmark}`;
  }

  api('/api/examples/classifier').then(samples => {
    if (!samples.length) throw Error('Hiện chưa có hồ sơ mẫu.');
    select.innerHTML = samples.map(sample => `<option value="${esc(sample.test_id)}">Mẫu kiểm tra #${esc(sample.test_id)}</option>`).join('');
    select.disabled = button.disabled = false;
  }).catch(error => { status.textContent = error.message; });

  select.onchange = () => {
    output.replaceChildren();
    status.textContent = '';
  };

  form.onsubmit = async event => {
    event.preventDefault();
    if (button.disabled) return;
    select.disabled = button.disabled = true;
    output.replaceChildren();
    status.textContent = 'Đang chạy hai chiến lược…';
    try {
      const result = await api('/api/intake/compare/' + encodeURIComponent(select.value));
      output.innerHTML = render(result);
      status.textContent = 'Đã chạy xong cả hai chiến lược.';
    } catch (error) {
      status.textContent = error.message;
    } finally {
      select.disabled = button.disabled = false;
    }
  };
})();
