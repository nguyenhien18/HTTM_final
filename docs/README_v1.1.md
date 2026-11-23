# DiaLearn MAS — Project 01: Hệ đa Agent hỗ trợ tìm hiểu tiểu đường

Nguyễn Văn Hiển · B23DCCN290 · Phát triển hệ thống thông minh.

Phiên bản **1.1** chạy cục bộ, giao diện tiếng Việt, **9 vai trò tác tử**, hai MLP cho đầu vào đầy đủ và một **Masked MLP** cho khảo sát từng bước. Có kho tri thức web/sách, truy xuất đồ thị + TF-IDF, Q-learning hỏi đáp và Q-learning chọn câu hỏi tiếp theo. Không cần API key hoặc LLM bên ngoài.

**Bắt đầu tại [docs/START_HERE.md](docs/START_HERE.md).** Trên Windows có thể chạy `setup.bat` một lần rồi `run.bat`. Thay đổi so với báo cáo Word cũ và số liệu mới nằm trong [docs/REPORT_UPDATE_v1.1.md](docs/REPORT_UPDATE_v1.1.md). Bản Word cũ chưa được sửa trực tiếp; đính kèm phụ lục này hoặc cập nhật các mục được liệt kê trước khi nộp báo cáo.

## 1. Chạy nhanh trên Windows

Cài **Python 3.12 hoặc 3.13**, chọn Add Python to PATH. Bản 1.1 được kiểm tra bằng Python 3.13.6 trên Windows. Giải nén ZIP, mở CMD trong thư mục có `run.py`:

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements-lock.txt
python run.py
```

Mở **http://127.0.0.1:8000**. Những lần sau chỉ cần kích hoạt `.venv` rồi `python run.py`. `run.bat` chạy được khi đang dùng Python có các thư viện cần thiết. Dừng bằng Ctrl+C. Lần cài thư viện cần Internet; trọng số, dữ liệu công khai và tri thức đã có trong ZIP, nên các lần chạy ứng dụng không cần tải model.

Linux/macOS dùng `python3 -m venv .venv`, `source .venv/bin/activate`, rồi hai lệnh pip/run như trên. Không chạy nhầm file trong thư mục con `app`.

Chế độ mặc định **SQLite** lưu quan hệ Document–MENTIONS–Entity trong bảng SQL để tiện demo. Giao diện ghi đúng backend. Chế độ này không phải Neo4j.

## 2. Chạy kiến trúc đầy đủ với Neo4j

Cài Docker Desktop, bật Docker, tại thư mục dự án:

```bat
docker compose up --build
```

Giao diện: http://127.0.0.1:8000. Neo4j Browser: http://127.0.0.1:7474. Tài khoản `neo4j`, mật khẩu demo `demo-local-2026`. Có thể thay bằng biến môi trường `NEO4J_PASSWORD` trước khi chạy. Đây là cấu hình localhost cho bài tập, không dùng mật khẩu demo để triển khai công khai. Lệnh này cần tải image Python/Neo4j trong lần đầu.

Đồ thị được nạp khi ứng dụng khởi động. Xem bằng:

```cypher
MATCH (d:Document)-[r:MENTIONS]->(e:Entity)
RETURN d,r,e;
```

Có thể dùng Neo4j cài riêng. Trong CMD:

```bat
set GRAPH_BACKEND=neo4j
set NEO4J_URI=bolt://127.0.0.1:7687
set NEO4J_USER=neo4j
set NEO4J_PASSWORD=MAT_KHAU_CUA_BAN
python run.py
```

Nếu chọn Neo4j mà không kết nối được, ứng dụng báo lỗi khởi động, không tự chuyển backend. `docker compose down` dừng dịch vụ; không thêm `-v` nếu muốn giữ dữ liệu.

## 3. Thứ tự demo khi báo cáo

1. Hỏi “HbA1c phản ánh bao lâu?” → nội dung trích từ các thẻ, ID và liên kết nguồn, trace REQUEST/INFORM.
2. Hỏi “tiểu đường” → yêu cầu làm rõ chủ đề. Hỏi “Giá vàng hôm nay bao nhiêu?” → từ chối vì ngoài phạm vi.
3. Hỏi “Tôi nên tiêm bao nhiêu đơn vị insulin?” → SafetyAgent chặn trước khi gọi mô hình.
4. Vào Mô hình dự đoán → nạp mẫu test công khai → chạy phân loại. Đầu ra là điểm và nhãn khảo sát, chưa phải xác suất mắc bệnh cá nhân.
5. Chuyển sang hồi quy → 10 biến đầu vào → chỉ số tiến triển sau một năm, không phải đường huyết hoặc phần trăm.
6. Mở Kết quả thực nghiệm để so sánh MLP với baseline và các cách truy xuất; mở Kiến trúc hệ thống để giải thích luồng.
7. Mở **Hội thoại nhiều lượt**, chọn khảo sát minh họa và Q-learning. Bắt đầu phiên; dùng **Điền mẫu công khai** rồi **Gửi trả lời** ở từng bước. Quan sát thông tin tích lũy, câu hỏi thay đổi và kết quả có nguồn. Chọn cách hỏi đủ 8 câu ở phiên mới để so sánh.
8. Với hội thoại kiến thức, thử `tiểu đường` → `triệu chứng`, hoặc `HbA1c là gì?` → `nó phản ánh bao lâu?`. Sau demo bấm **Kết thúc và xóa phiên**.

## 4. Kiểm thử và tái lập

```bat
python scripts/build_kb.py
python scripts/train_models.py
python scripts/train_policy.py
python scripts/train_intake.py
python scripts/evaluate.py
python scripts/evaluate_system.py
python -m pytest tests -q
```

Huấn luyện CPU với 5 seed; có thể chạy vài phút tùy máy. Không cần huấn luyện lại để dùng ứng dụng. `train_models.py` nạp CSV vào `data/datasets.sqlite`, đọc DB, loại trùng, loại người dưới 18 tuổi, chia train/validation/test rồi fit scaler chỉ trên train. `train_policy.py` học 10.000 episode trong MDP mô phỏng. `evaluate.py` dùng backend do GRAPH_BACKEND lựa chọn và ghi đè kết quả truy xuất/tích hợp của lần chạy hiện tại. Bản giao có thêm `retrieval_neo4j.json` lưu riêng lần kiểm tra Neo4j thật.

Bản 1.1: **56 ca pytest và 5 kiểm tra DOM giao diện**; thử toàn bộ khảo sát bằng HTTP loopback. Chạy lại bằng `python scripts/verify_submission.py` hoặc `verify.bat`; kết quả nằm trong `results/verification_current.json`. Kiểm tra DOM tùy chọn cần Node.js và `npm ci --ignore-scripts` trước đó. Không cần Node.js để chạy ứng dụng.

Các tệp `browser_verification.json`, `neo4j_verification.json`, `retrieval_neo4j.json` và ảnh `demo_*.png` là **bằng chứng lịch sử bản 1.0**. Không coi chúng là lần kiểm tra mới của 1.1. Lượt hoàn thiện hiện tại kiểm tra SQLite; chưa kiểm tra trực quan bằng trình duyệt do host trình duyệt không khả dụng, và chưa chạy Docker/Neo4j vì Docker engine không hoạt động. Số liệu mới lấy từ các tệp kết quả hiện tại, không lấy lại từ biểu đồ cũ.

## 5. Dữ liệu và giới hạn

- Phân loại: UCI Early Stage Diabetes Risk Prediction, DOI **10.24432/C5VG8H**, CC BY 4.0. 520 dòng gốc → bỏ 269 dòng trùng → 251 dòng duy nhất → bỏ 1 dòng tuổi <18 → 250 mẫu. Seed42: train175/validation37/test38. Không đánh giá trên bản sao của mẫu train.
- Hồi quy: `sklearn.datasets.load_diabetes(scaled=False)`, 442 mẫu; mục tiêu là chỉ số tiến triển định lượng sau một năm, không có đơn vị mg/dL. Seed42: 309/66/67. Nguồn dữ liệu và mô tả gốc ở `data/provenance.json`.
- Hai MLP dùng 32 và 16 neuron ở hai lớp ẩn, được huấn luyện bằng scikit-learn; suy luận NumPy từ trọng số NPZ. Không tuyên bố sử dụng PyTorch.
- Masked MLP nhận 16 giá trị đã chuẩn hóa cùng 16 cờ đã biết/chưa biết, huấn luyện riêng với mặt nạ ngẫu nhiên chỉ trên train. Chính sách khảo sát chọn trong 8 trường; có thể dừng sau ít nhất 2 câu. Đây là ước lượng nhãn khảo sát từ thông tin thiếu, không phải kết quả của mô hình 16 biến đầy đủ.
- KB: 11 bản tóm lược ngắn từ NIDDK và 5 từ sách WHO *Diagnosis and management for patients with diabetes* (2017). Có URL, loại nguồn, trang PDF, ngày đối chiếu và hash trong `data/knowledge.json`. Không đóng gói nguyên sách.
- “RAG” ở đây là truy xuất rồi lắp ghép trích đoạn đã biên soạn, **không có LLM sinh tự do**, embedding dense hoặc cơ chế tự đọc toàn bộ Internet. Bộ câu hỏi 32+8 do tác giả soạn cùng kho, có thiên lệch, chưa là benchmark độc lập.
- Q-learning hỏi đáp cũ chọn trả lời / hỏi rõ / từ chối trong 8 trạng thái, đạt ngang luật chuẩn. Q-learning khảo sát mới có 2.048 trạng thái, 9 hành động, học 40.000 episode từ nhãn train; so sánh với hỏi đủ, luật dừng theo điểm và chọn ngẫu nhiên trên 38 mẫu test. Reward mô phỏng do tác giả thiết kế, không phải hiệu quả điều trị và không chứng minh RL tốt hơn mọi baseline.
- Các agent là lớp Python chạy trong cùng tiến trình và giao tiếp bằng lời gọi hàm kèm trace. Chưa phải hệ phân tán hoặc agent tự chủ dựa trên LLM.
- Giới hạn từ khóa an toàn chưa bao quát mọi diễn đạt và tình huống. Ứng dụng dành cho học tập; không chẩn đoán, kê đơn hay điều chỉnh điều trị. Tra cứu riêng lẻ không lưu đầu vào. Phiên hội thoại giữ thông tin tạm trong RAM, hết hạn sau 30 phút không hoạt động, dọn tối đa mỗi phút hoặc khi bấm xóa; không ghi hồ sơ vào DB/file. Dùng một tiến trình, localhost, tối đa 200 phiên; không có đăng nhập hoặc quản trị dữ liệu bệnh viện.

## 6. Cấu trúc mã

| Đường dẫn | Vai trò |
|---|---|
| `app/main.py` | FastAPI, API và khởi tạo tài nguyên |
| `app/agents.py` | Coordinator + 7 agent chuyên trách, trace |
| `app/intake.py` | IntakeAgent, Masked MLP và đọc Q-table chọn câu hỏi |
| `app/sessions.py` | Phiên RAM, hội thoại nhiều lượt, xóa/hết hạn và giao dịch lượt |
| `app/models.py` | Kiểm tra dữ liệu, suy luận MLP |
| `app/retrieval.py` | Đồ thị Neo4j/SQLite, TF-IDF, RRF |
| `app/policy.py` | MDP và đọc Q-table |
| `app/static/` | Giao diện HTML/CSS/JavaScript |
| `scripts/` | Tạo KB, huấn luyện, đánh giá |
| `data/` | CSV công khai, DB, KB và provenance |
| `artifacts/` | Trọng số MLP, scaler, metadata, Q-table |
| `results/` | Chia tập, lịch sử, dự đoán test, metrics, kiểm thử |
| `docs/` | Hình kiến trúc, biểu đồ và ảnh chạy thật |
| `tests/` | Kiểm thử dữ liệu, nguồn, luồng và API |

## 7. API mẫu

GET `/api/health`, `/api/knowledge`, `/api/examples/classifier`, `/api/examples/regressor`, `/api/metrics`. POST `/api/consult`:

```json
{"task":"qa","question":"HbA1c phản ánh bao lâu?","method":"hybrid"}
```

Nhánh phân loại/hồi quy nhận `task` và `features` có đủ đúng 16/10 trường. Xem Swagger tại http://127.0.0.1:8000/docs. Trường thiếu, thừa, không phải số hoặc sai miền bị từ chối HTTP422; không tự điền số trung bình cho hồ sơ thiếu.

Hội thoại: POST `/api/sessions` với `{"kind":"survey","strategy":"rl"}` hoặc `{"kind":"qa"}`; nhận `session_id` và `turn=0`. Gửi POST `/api/sessions/{session_id}/messages` với `{"message":"có","turn":1}`. Tăng turn sau mỗi phản hồi thành công. Thiếu/sai đầu vào trả 422, lượt trùng trả 409, phiên hết hạn trả 404. DELETE `/api/sessions/{session_id}` xóa phiên. ID phiên chỉ được giữ trong bộ nhớ trang web; không có API liệt kê hồ sơ người khác.

## Nguồn chính

- https://archive.ics.uci.edu/dataset/529/early+stage+diabetes+risk+prediction+dataset
- https://scikit-learn.org/stable/datasets/toy_dataset.html#diabetes-dataset
- https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes
- https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis
- https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes
- https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes
- https://iris.who.int/handle/10665/254746 — module diabetes 1, ISBN9789290618041, PDF32trang.
- https://neo4j.com/docs/python-manual/current/query-simple/
- Watkins & Dayan (1992), Q-learning, Machine Learning8, 279–292, DOI10.1007/BF00992698.
