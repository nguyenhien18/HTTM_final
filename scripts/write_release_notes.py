"""Generate the report supplement and test summary from actual result files."""
import json
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / 'results' / f'{name}.json').read_text(encoding='utf-8'))


def main():
    intake, retrieval, system, verification = (read(n) for n in
        ['intake_metrics', 'retrieval_metrics', 'system_metrics', 'verification_current'])
    suite = ET.parse(ROOT / 'results/tests.xml').getroot().find('testsuite')
    count = suite.attrib['tests']
    intake_rows = '\n'.join(f"| {name} | {m['mean_questions']:.2f} | {m['mean_reward']:.4f} | {m['balanced_accuracy']:.4f} | {m['f1']:.4f} | {m['auc']:.4f} |"
                            for name, m in intake['evaluation'].items())
    retrieval_rows = '\n'.join(f"| {name} | {m['hit1']:.4f} | {m['hit3']:.4f} | {m['mrr3']:.4f} |"
                               for name, m in retrieval['results'].items())
    ablation_rows = '\n'.join(f"| {name} | {m['correct']}/{m['n']} | {m['accuracy']:.4f} |"
                              for name, m in system['architectures'].items())
    checks = '\n'.join(f"| {c['name']} | {c['status']} |" for c in verification['checks'])
    supplement = f'''# Phụ lục cập nhật DiaLearn MAS phiên bản 1.1

Nguyễn Văn Hiển · B23DCCN290 · Project 01.

Phụ lục này bổ sung bản báo cáo Word mô tả phiên bản 1.0. Mã hiện tại đã có phiên hội thoại và agent chọn câu hỏi theo trạng thái. Các bảng dưới được tạo từ tệp kết quả của bản 1.1; không thay đổi hoặc sao chép số liệu từ bài tham khảo.

## 1 Thay đổi trong kiến trúc

Phiên bản 1.1 có 9 vai trò: Coordinator, SafetyAgent, DataAgent, PredictionAgent, RetrievalAgent, PolicyAgent, AnswerAgent, VerificationAgent và IntakeAgent. Các vai trò chạy trong một tiến trình Python. Context giới hạn **24 bản ghi**, tính cả REQUEST và INFORM/FAILURE; mọi lần gọi chừa đủ chỗ cho hai bản ghi.

Hai MLP gốc vẫn phục vụ đầu vào đầy đủ 16 biến phân loại hoặc 10 biến hồi quy. Mạng mới Masked MLP có đầu vào 32 chiều: 16 giá trị chuẩn hóa nhân mặt nạ và 16 cờ đã biết. Hai lớp ẩn 32 và 16 neuron; suy luận NumPy từ trọng số xuất bằng scikit-learn. Không đưa vector thiếu vào mạng 16 biến cũ.

Hình bổ sung: `architecture_v1.1.png`, `intake_results.png`, `system_ablation.png`. Các ảnh `demo_*.png` cũ là minh chứng bản 1.0; không đại diện giao diện 1.1 đã được kiểm tra trực quan.

## 2 Phiên hội thoại và xử lý lỗi

POST `/api/sessions` tạo phiên hỏi đáp hoặc khảo sát, trả UUID và turn 0. POST `/api/sessions/{{id}}/messages` nhận message và turn kế tiếp. Dữ liệu được cập nhật theo giao dịch: chỉ commit khi mọi bước thành công. Câu trả lời sai kiểu hoặc không rõ trả 422 và giữ nguyên câu hỏi đang chờ; lượt trùng trả 409; phiên hết hạn hoặc đã xóa trả 404. Có kiểm thử hai yêu cầu đồng thời với cùng turn để xác nhận chỉ một yêu cầu được commit.

Phiên hỏi đáp nhớ chủ đề và yêu cầu làm rõ: “tiểu đường” → “triệu chứng”; “HbA1c là gì?” → “nó phản ánh bao lâu?”. Khả năng nối ngữ cảnh dùng các luật giới hạn, chưa phải hiểu hội thoại ngôn ngữ tự nhiên tổng quát. Câu hỏi mới ngoài phạm vi không được tự động gắn chủ đề cũ.

Phiên khảo sát bắt đầu bằng IntakeAgent chọn một câu hỏi. Câu trả lời được kiểm tra, bổ sung vào thông tin đã biết, mô hình tính điểm mới và chính sách chọn hỏi tiếp hoặc dừng. SafetyAgent chạy trước khi ghi nhận câu trả lời; một lần gián đoạn do luật an toàn không làm mất câu hỏi đang chờ. Khi dừng, kết quả mô hình đi cùng nhánh RetrievalAgent → PolicyAgent → AnswerAgent → VerificationAgent và nguồn từ kho tri thức.

Mỗi phiên giữ trạng thái trong RAM, tối đa 200 phiên. Sau 30 phút không hoạt động, phiên không còn truy cập được; tác vụ dọn chạy mỗi phút. DELETE xóa ngay, dừng ứng dụng cũng xóa toàn bộ phiên. Không lưu thông tin khảo sát hoặc lịch sử vào DB/file. Giao diện giữ ID phiên trong bộ nhớ trang. Triển khai dùng một tiến trình localhost; nhiều worker cần thiết kế kho phiên khác và kiểm soát truy cập riêng.

## 3 Huấn luyện và đánh giá Masked MLP

Dùng đúng 250 mẫu UCI sau loại trùng và loại người dưới 18 tuổi; giữ split seed 42 của mô hình gốc: train {intake['train_n']}, validation {intake['validation_n']}, test {intake['test_n']}. Mẫu tăng cường bằng mặt nạ chỉ sinh từ train, không làm tăng số người độc lập. Scaler chỉ fit trên train. Mỗi hàng train được lặp với 24 mặt nạ; mặt nạ được lấy lại mỗi epoch. Một phần mặt nạ giữ đầy đủ biến.

Checkpoint chọn bằng AUC validation trên bộ mặt nạ cố định, seed 71, patience 25, tối đa 200 epoch. Epoch tốt trong lần chạy đóng gói: **{intake['checkpoint_epoch']}**. Ngưỡng nhãn **{intake['threshold']:.3f}** chọn bằng balanced accuracy validation. So sánh suy luận NPZ với mô hình scikit-learn trên toàn bộ các hàng validation tăng cường đạt sai số số học của NumPy.

## 4 MDP khảo sát và Q-learning

Tập câu hỏi gồm tiểu nhiều, khát nhiều, tuổi, giới tính, sụt cân, mệt yếu, ăn nhiều và nhìn mờ. Trạng thái gồm bitmask 8 câu đã biết và điểm Masked MLP chia 8 khoảng: 256 × 8 = **2.048 trạng thái**. Có **9 hành động**: hỏi một trong 8 câu chưa hỏi hoặc dừng. Chỉ cho phép dừng sau ít nhất 2 câu; không hỏi lại câu đã có. Khi biết đủ 8 câu thì bắt buộc dừng.

Q-learning huấn luyện **{intake['episodes']:,} episode**, gamma 1 cho quỹ đạo hữu hạn; epsilon giảm 0,6 xuống tối thiểu 0,05. Learning rate theo số lượt thăm là N(s,a)^−0,6. Mỗi câu tốn {intake['question_cost']}; khi dừng: đúng nhãn +1, sai âm −1, sai dương −0,25. Đây là **reward kỹ thuật do tác giả đặt**, không phải hiệu quả sàng lọc hoặc chi phí lâm sàng. Nhãn kết thúc do điểm Masked MLP và ngưỡng validation quyết định.

Chỉ dùng hàng và nhãn train để cập nhật Q. Trạng thái chưa gặp dùng thứ tự câu hỏi dự phòng và được ghi rõ trong phản hồi. Không cập nhật trọng số hoặc Q-table trong lúc người dùng thao tác. Baseline confidence chọn cặp ngưỡng dừng chỉ trên validation; test không dùng tuning.

### Kết quả trên {intake['test_n']} mẫu test

| Chính sách | Số câu TB | Reward TB | Balanced accuracy | F1 | AUC |
|---|---:|---:|---:|---:|---:|
{intake_rows}

RL giảm số câu so với hỏi đủ 8 câu và có reward cao hơn trong lần chia này. Baseline confidence hỏi ít hơn RL và có balanced accuracy cao hơn; vì thế không kết luận RL tốt hơn mọi cách viết luật. Reward không đồng nhất với AUC hoặc balanced accuracy vì có trọng số lỗi và chi phí hỏi. Mỗi chính sách dùng đúng cùng 38 hàng test. Cỡ mẫu nhỏ, một seed, dữ liệu một quần thể và điểm chưa hiệu chuẩn; chưa có kiểm chứng độc lập.

## 5 Truy xuất và kiểm tra vai trò các thành phần

Sửa khớp thực thể theo ranh giới từ để tránh alias nằm giữa một từ khác. AnswerAgent trả tối đa 3 thẻ để thống nhất với đánh giá top 3. Bộ kiểm tra gốc vẫn gồm 32 câu có ID đích và 8 câu ngoài phạm vi.

| Phương pháp | Hit@1 | Hit@3 | MRR@3 |
|---|---:|---:|---:|
{retrieval_rows}

Backend lần chạy mới: **{retrieval['backend']}**. Không dùng số liệu Neo4j cũ để khẳng định đã chạy lại bản mới trên Neo4j. Bộ câu hỏi gốc do tác giả biên soạn cùng kho, chưa phải đánh giá độc lập. Việc trả đúng ID nguồn trong top 3 không chứng minh mọi câu trong câu trả lời đều phù hợp.

Thêm 22 tình huống phát triển: kiến thức, câu hỏi thuốc, gián đoạn khẩn cấp, phủ định và ngoài phạm vi. Chấm đúng hành động; với câu kiến thức, phải có ít nhất một ID nguồn được gán hợp lệ.

| Cấu hình | Đúng / tổng | Tỷ lệ |
|---|---:|---:|
{ablation_rows}

`retrieval_only` chỉ lấy tài liệu; `without_safety` bỏ riêng lớp an toàn trong script đánh giá; `full` dùng toàn bộ luồng. Các biến thể bỏ an toàn **không được cung cấp qua API**. Đây là bộ audit được tạo trong lúc phát triển nên kết quả cao mang tính kiểm tra chức năng, không phải mức chất lượng dự kiến trên câu hỏi mới hoặc khả năng xử lý y khoa thực tế.

## 6 Bằng chứng kiểm thử và giới hạn xác nhận

Lượt kiểm tra: {verification['checked_at']}. Python {verification['python']}. Pytest **{count} ca**, lỗi {suite.attrib['errors']}, thất bại {suite.attrib['failures']}.

| Kiểm tra | Trạng thái |
|---|---|
{checks}

Có 5 ca DOM giao diện khi đã cài thư viện Node.js tùy chọn. Các ca thực hiện biểu mẫu dự đoán, hỏi đáp, khảo sát theo nhiều lượt, xóa phiên và nhập sai trên máy chủ Python riêng. Có thử thêm HTTP thật từ tạo phiên đến dự đoán và xóa. DOM kiểm tra hành vi JavaScript, không thay thế kiểm tra bố cục bằng trình duyệt.

Chưa kiểm tra trực quan giao diện 1.1 vì host trình duyệt không khả dụng trong lượt này; Docker/Neo4j mới chưa được chạy. Các tệp xác nhận Neo4j/trình duyệt và ảnh giao diện trước đây là lịch sử 1.0. Cảnh báo deprecation của TestClient về httpx không làm test thất bại.

## 7 Những mục cần cập nhật trong báo cáo Word

- Tổng quan và bảng vai trò: thêm IntakeAgent; 9 vai trò, 3 mạng và 2 Q-table.
- Kiến trúc và luồng dự đoán: thêm phiên RAM và mô hình thiếu biến; giữ nhánh đầy đủ riêng biệt.
- Mục trace: 24 bản ghi; AnswerAgent tối đa 3 thẻ.
- Huấn luyện: bổ sung Masked MLP, MDP khảo sát, phương pháp chia tập và reward kỹ thuật.
- Thực nghiệm: dùng các bảng hiện tại trong phụ lục này, giữ rõ trade-off và cỡ mẫu.
- API: bổ sung phiên, lượt giao dịch, mã lỗi, TTL và xóa.
- Quyền riêng tư: phân biệt không lưu đầu vào của tra cứu riêng lẻ với trạng thái phiên tạm trong RAM.
- Kiểm thử: cập nhật số ca và ghi riêng phần chưa kiểm tra trực quan/hạ tầng.

Ứng dụng phục vụ minh họa kỹ thuật và học tập; không chẩn đoán, kê đơn, điều chỉnh điều trị hoặc kết luận cá nhân có/không mắc bệnh.
'''
    (ROOT / 'docs/REPORT_UPDATE_v1.1.md').write_text(supplement, encoding='utf-8')
    summary = f'''# Kết quả kiểm tra DiaLearn MAS 1.1

Kết quả được tạo từ `results/verification_current.json` và `results/tests.xml`.

- Lượt kiểm tra: {verification['checked_at']}.
- Python: {verification['python']}; backend SQLite.
- Pytest: {count} ca; lỗi {suite.attrib['errors']}; thất bại {suite.attrib['failures']}.
- Kiểm tra DOM: 5 ca khi đã cài jsdom; đây là kiểm tra hành vi, không phải ảnh trình duyệt.
- Thử HTTP thật: `results/runtime_smoke.json`.
- Masked MLP / Q-learning: `results/intake_metrics.json`, test {intake['test_n']} hàng giữ riêng.
- Kiểm tra vai trò: `results/system_metrics.json`, 22 tình huống phát triển.

| Kiểm tra | Trạng thái |
|---|---|
{checks}

Các tệp `browser_verification.json`, `neo4j_verification.json`, `retrieval_neo4j.json` và ảnh `demo_*.png` là lịch sử 1.0. Lượt hiện tại chưa xác nhận trực quan giao diện 1.1 hoặc Docker/Neo4j. Không dùng chúng như bằng chứng mới.

Chạy lại: `python scripts/verify_submission.py`. Tái lập mô hình mới trước đó nếu cần: `python scripts/train_intake.py`. Xem `docs/REPORT_UPDATE_v1.1.md` cho phương pháp và giới hạn.
'''
    (ROOT / 'docs/TEST_RESULTS.md').write_text(summary, encoding='utf-8')
    print('Updated docs/REPORT_UPDATE_v1.1.md and docs/TEST_RESULTS.md from actual results.')


if __name__ == '__main__':
    main()
