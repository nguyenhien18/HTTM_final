# DiaLearn MAS 3.1 · React

**Trợ lý hội thoại hỗ trợ tìm hiểu và dự đoán tiểu đường bằng đồ thị tri thức, RAG và Deep Learning.**

Nguyễn Văn Hiển · B23DCCN290 · Project 01. Ứng dụng tiếng Việt phục vụ học tập trên Windows/localhost. Điểm mô hình dự đoán nhãn khảo sát Sylhet; chưa hiệu chuẩn thành xác suất mắc bệnh. Nhãn Negative không kết luận không mắc bệnh. Không kê đơn, chẩn đoán hoặc điều chỉnh điều trị.

Giao diện React 19.3.1 dùng nền trắng/xám, chữ tối và một màu nhấn xanh trầm. Bốn màn hình: Hội thoại, Dự đoán, Kiến thức và Thực nghiệm. Mã nguồn nằm trong `frontend/src/`; bản build đi kèm ở `app/static/`. Các script DOM và CSS giao diện cũ đã được thay thế, không chạy song song hai giao diện.

## Cài và chạy

### Local — không cần Neo4j/Ollama

Python 3.12/3.13. Chạy `setup.bat` một lần rồi `run_local.bat`. Hoặc:

```bat
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-lock.txt
run_local.bat
```

Mở **http://127.0.0.1:8000**. Chế độ local dùng SQLite trong RAM dựng từ KB Cypher, TF-IDF/đồ thị và trích đoạn có nguồn. Có thể chạy offline sau khi dependency đã cài; mở tài liệu gốc trên Internet vẫn cần mạng. Dữ liệu, trọng số NPZ và Q-table đã đi kèm; không phải train lại để demo.

### Full — dịch vụ và mô hình thật

Cần Python 3.12/3.13, Java 21, Internet và vài GB dung lượng cho lần chuẩn bị đầu. Chạy `setup_full.bat` rồi `run_full.bat`. Launcher giữ Neo4j/Ollama/model trong `.runtime-v2/` và chỉ lắng nghe localhost. File `.env.example` là cấu hình mẫu; `setup_full.bat` tạo `.env` nếu chưa có và không ghi đè `.env` hiện hữu.

Mô hình chat: `qwen2.5:3b`; embedding: `bge-m3`; Neo4j 5.26. Sau khi chuẩn bị đủ runtime, model và dependency, chạy lại `run_full.bat` không cần tải model. Không đưa `.runtime-v2/`, `.venv/` hoặc model lớn vào gói nguồn.

Kiểm tra **Kiến thức → Trạng thái thực tế** hoặc `/api/health`. `full` chỉ biểu thị Neo4j, chat và embedding sẵn sàng. Mỗi phản hồi còn ghi dịch vụ thực sự được dùng: một lượt trích đoạn dự phòng vẫn được ghi `degraded`/`local`, dù dịch vụ toàn cục đang sẵn sàng. Neo4j lỗi có thể chuyển sang SQLite; Ollama lỗi chuyển sang trích đoạn có nguồn. Mô hình dự đoán thiếu/hỏng bị tắt riêng, không sinh điểm giả. KB Cypher thiếu/hỏng được báo rõ, không thay bằng nguồn giả.

Ctrl+C dừng ứng dụng. Neo4j/Ollama portable tiếp tục chạy để dùng lại; dừng riêng bằng:

```bat
.venv\Scripts\python scripts\services.py stop
```

Lệnh dừng chỉ kiểm tra và dừng đúng PID/command của runtime dự án được ghi trong `.runtime-v2/processes.json`; không dừng một dịch vụ ngoài dự án.

## Sử dụng

- **Hội thoại** là màn hình đầu tiên, không yêu cầu chọn thuật toán hay loại phiên. Hỏi HbA1c, mở trích dẫn, hỏi tiếp và yêu cầu tóm tắt.
- Nói “Tôi muốn làm khảo sát”. Tuổi được thu trước để kiểm tra phạm vi người trưởng thành. Hồ sơ có nguồn từng dữ kiện; Có, Không và Chưa biết khác nhau. Hỏi xen, tạm dừng, tiếp tục hoặc hủy đều là lượt chat hợp lệ.
- Kiểm tra và **xác nhận hồ sơ** trước khi công bố dự đoán. Đủ 16 biến dùng classifier, thiếu biến dùng Masked MLP. Sửa dữ kiện sau kết quả làm kết quả cũ hết hiệu lực; cần xác nhận lại phiên bản mới.
- **Dự đoán** cho nhập tay và chạy lại; các trường bắt đầu trống. Mẫu test công khai chỉ nạp khi bấm nút, có nhãn riêng. Hồ sơ thiếu có thể chuyển sang hội thoại để bổ sung.
- **Kiến thức** tìm/lọc 55 thẻ, xem nguồn web/PDF, vị trí, hash và đồ thị bằng chứng. Ví dụ Vinmec: hỏi “Microalbumin niệu có ý nghĩa gì?”. Ví dụ PDF: hỏi về DPP trong *Diabetes in America*, mở K55 tại trang 2.
- **Thực nghiệm** chứa phương pháp truy xuất, trace agent, baseline, confusion matrix, hồi quy, hai chính sách Q-learning và so sánh khảo sát. Kết quả lưu lịch sử v2 được phân biệt với đánh giá mới v3 và kết quả mẫu vừa chạy.

Trong một tab có thể tạo/chuyển nhiều phiên. F5 khôi phục phiên còn hạn qua ID trong `sessionStorage`; hồ sơ/tin nhắn không nằm trong browser storage. Phiên giữ RAM, TTL 30 phút, tối đa 200 phiên; khởi động lại máy chủ sẽ xóa phiên. Khi lỗi/mất SSE, **Đồng bộ** trước khi gửi lại. Kết thúc/xóa một phiên không ảnh hưởng phiên khác. “Tải tóm tắt” chỉ tải khi người dùng bấm; nội dung tệp có hồ sơ và nguồn của phiên đó.

## Kiến trúc và dữ liệu

FastAPI + React; scikit-learn huấn luyện, NumPy/NPZ suy luận. Một Coordinator trung tâm gọi module an toàn, hồ sơ, hội thoại, truy xuất, dự đoán và kiểm chứng. Đây là **MAS tập trung cùng tiến trình**, không phải các dịch vụ agent độc lập.

`app/profile.py`: dữ kiện, chủ thể, phủ định, đề xuất và lịch sử chứng cứ. `app/dialogue.py`: ý định/ngữ cảnh/tóm tắt. `app/conversation.py`: trạng thái khảo sát, xác nhận và dự đoán. `app/sessions.py`: giao dịch/khóa/TTL. `app/workflow.py`: Safety → Supervisor → Retrieval → Policy → Answer → Critic → Verification, tối đa hai vòng truy xuất và hai lần sửa bản nháp.

KB phục vụ vẫn là **tám file `data/kb/*.cypher`**: 55 thẻ, 18 nguồn web + 2 PDF, 138 thực thể, 7 quan hệ chuyên ngành. Manifest kiểm tra hash, thứ tự và số câu lệnh. JSON là tư liệu biên soạn; không tự chấp nhận hash mới từ website. Bộ dự đoán đã được train lại ngày 30/11/2026; KB giữ nguyên. Quy trình và giới hạn được ghi trong [docs/MODEL_TRAINING.md](docs/MODEL_TRAINING.md).

Bộ đang phục vụ `retraining_20261130`: classifier là ensemble 5 MLP 16–32–16–1, cùng split 175/37/38; accuracy **81,58%**, balanced accuracy **77,56%**, recall **88,46%**, specificity **66,67%**, AUC **0,9391**, threshold **0,2**. Accuracy không tăng; recall giảm so với bản trước. Random Forest trên cùng split vẫn có accuracy **89,47%**. Đây là đầu ra ensemble thật, không phải trung bình accuracy của năm seed.

Hồi quy MLP 10–32–16–1 mới có **MAE 44,89, RMSE 54,77, R² 0,4716**, cải thiện từ MAE 48,94/RMSE 59,94. Đích là chỉ số tiến triển sau một năm, không phải glucose/phần trăm.

Masked MLP và Q-table cũng đã train lại. Luồng chat thu tuổi trước: RL trung bình **5,63 câu**, balanced accuracy **87,82%**, reward **0,6882**; confidence **3,39 câu**, **85,90%**, reward **0,6914** trên 38 hàng. Một số chỉ số Masked MLP/khảo sát giảm so với bản cũ; không tuyên bố mọi mô hình đều tốt hơn. Bảng đang phục vụ: `results/current_model_metrics.json`, `results/current_intake_metrics.json`, `results/v3/chat_metrics.json`. Bảng gốc ở `results/model_metrics.json`/`intake_metrics.json` là lịch sử. Test nhỏ và đã được xem ở các vòng phát triển trước, chưa phải đánh giá độc lập.

## Kiểm chứng và bàn giao

```bat
.venv\Scripts\python scripts\verify_v3.py
.venv\Scripts\python scripts\verify_full_v3.py
.venv\Scripts\python tools\verify_cypher_bundle.py
.venv\Scripts\python tools\verify_notebooks.py
```

`verify.bat` và `scripts/verify_submission.py` chuyển tới kiểm chứng local v3; `scripts/verify_live.py --require-llm` chuyển tới kiểm chứng full v3. Kiểm chứng hiện tại build React rồi chạy DOM test, cần Node.js và `npm.cmd ci --ignore-scripts`; ứng dụng không cần Node khi vận hành với bản build đã đi kèm. Notebook cần `setup_notebooks.bat`. Công cụ notebook mặc định chỉ ghi đầu ra chạy thật vào thư mục kiểm chứng, không ghi đè notebook nguồn; chỉ dùng `--write-back` khi chủ động muốn cập nhật output.

### Phát triển giao diện React

```bat
npm.cmd ci --ignore-scripts
npm.cmd run build
npm.cmd test
```

`npm.cmd run watch` tự build lại khi sửa `frontend/src/`; chạy FastAPI bằng `run_local.bat` và tải lại trang để xem thay đổi. React/React DOM được bundle nội bộ bằng esbuild, không tải thư viện từ CDN. `frontend/index.html` là template; `app/static/index.html` và `app/static/assets/app.js`, `app.css` là đầu ra build, không sửa tay. Tệp CSS nguồn được chia theo bố cục/component và có quy tắc responsive; không thêm thư viện giao diện hoặc icon nặng.

Kết quả mới nằm riêng trong **`results/v3/`**. Báo cáo chấp nhận: [docs/ACCEPTANCE.md](docs/ACCEPTANCE.md); kịch bản 5–7 phút: [docs/DEMO.md](docs/DEMO.md); lựa chọn kỹ thuật: [docs/DECISIONS.md](docs/DECISIONS.md). Kiểm tra trình duyệt thật 390/1440 px chưa chạy vì host trình duyệt không khả dụng; DOM không được dùng để thay thế phần đó. Các ảnh/report cũ là lịch sử.

## API

Swagger: `/docs`. Giữ các route consult, stream, session, knowledge, graph, health, metrics và intake comparison.

`POST /api/sessions` mặc định `kind=consult`; các giá trị `qa/survey` và chiến lược `rl/fixed/confidence` vẫn dùng được cho thực nghiệm. Tin nhắn nhận `message` và `turn` kế tiếp. `GET /api/sessions/{id}` trả history, hồ sơ, nguồn, trạng thái khảo sát và phiên bản để phục hồi UI. `PATCH /api/sessions/{id}/profile` nhận `{turn, values, deletes}` hoặc `{turn, public_sample_id}`. `GET .../summary` xuất JSON theo thao tác tải của người dùng.

`POST /api/consult` với task dự đoán cần `confirmed=true` và đối tượng áp dụng hợp lệ; dữ liệu thiếu không được đi vào classifier đầy đủ. HTTP 422 dành cho schema/giá trị API sai; 409 cho lượt trùng/xung đột; 404 cho phiên hết hạn; 503 cho chức năng chưa sẵn sàng. Lỗi sau khi mở SSE ở event `error` với trường `status`. Hồ sơ, lịch sử và kết quả commit nguyên tử; lỗi không làm tiêu thụ lượt hoặc sửa một phần hồ sơ.

## Lỗi thường gặp

- Port 8000 bận: dừng server cũ hoặc dùng `python -m uvicorn app.main:app --host 127.0.0.1 --port 8001` với biến môi trường mong muốn.
- Thiếu Java: cài Java 21 hoặc truyền `--java-home` cho `scripts/services.py start`.
- Ollama thiếu model: chạy `scripts/services.py models` khi có Internet. Dịch vụ không sẵn sàng được ghi đúng trên UI.
- KB báo hash sai: kiểm tra/khôi phục đủ bộ Cypher và manifest; không tự sửa hash để bỏ qua kiểm tra.
- Phiên hết hạn/khởi động lại: bấm **Phiên mới**. SSE lỗi: **Đồng bộ** để xem lượt đã commit trước khi thử lại.
- PowerShell chặn `npm.ps1`: dùng `npm.cmd`; không cần đổi ExecutionPolicy.

Báo cáo Word, ảnh giao diện cũ và tài liệu nhiều phiên bản đã được đưa ra khỏi thư mục dự án; bản sao lưu ở thư mục cha: `../DiaLearn_removed_files_20261130.zip`. Các tài liệu hiện tại giữ trong `docs/`.

## Cấu trúc dự án sau dọn dẹp

| Thư mục | Nội dung cần giữ |
|---|---|
| `app/` | Backend Python và bản build React chạy sẵn |
| `frontend/` | Mã nguồn React và công cụ build |
| `data/` | Dataset, KB Cypher, nguồn biên soạn và bộ đánh giá |
| `artifacts/` | Trọng số mô hình và Q-table đã huấn luyện |
| `scripts/` | Huấn luyện, xây KB, đánh giá, dịch vụ và đóng gói |
| `notebooks/` | P1–P4 để học, chạy lại và trình bày thực nghiệm |
| `tests/`, `tools/` | Test và công cụ kiểm chứng KB/notebook |
| `results/` | Chỉ số mô hình, split, dự đoán và bằng chứng kiểm chứng hiện tại |
| `docs/` | Hướng dẫn demo, nghiệm thu, quyết định và ghi nhận dọn dẹp |

`.venv/`, `node_modules/`, `.runtime-v2/` và `.env` giữ nguyên để máy hiện tại chạy được ngay; đây là môi trường cục bộ, không đưa vào Git/gói nguồn. Các thư mục `tmp/`, `submission/`, `.pytest_cache/`, `__pycache__/` có thể được tạo lại khi chạy kiểm thử/đóng gói và không phải mã nguồn. Xem [docs/CLEANUP.md](docs/CLEANUP.md) để biết phần đã dọn và thư mục Windows còn khóa quyền.

Đóng gói nguồn và artifact nhẹ: `python scripts/package_submission.py`, tạo `submission/DiaLearn_MAS_NguyenVanHien_v3.1_React.zip` và manifest hash. Gói không chứa `.env`, runtime/model Ollama, môi trường Python/Node hoặc log vận hành. Các log kiểm thử công khai trong `results/v3/` được giữ để đối chiếu. `python scripts/package_submission.py --check` kiểm hash của gói đã giải nén.
