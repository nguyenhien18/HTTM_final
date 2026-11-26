# DiaLearn MAS 2.3

## Báo cáo mới nhất

[Tải báo cáo Word cập nhật ngày 27/11/2026](reports/Bao_cao_DiaLearn_MAS_Nguyen_Van_Hien_Nguon_KB_Anh_Code.docx).
Bản này có bảng link của 18 nguồn web và 2 tài liệu PDF dùng xây dựng KB,
nguồn của hai bộ dữ liệu huấn luyện, ảnh chụp code trong JupyterLab và ảnh demo ứng dụng.

Nguyễn Văn Hiển · B23DCCN290 · Project 01.

## Làm việc bằng Jupyter Notebook và KB Cypher

Chạy **`run_notebooks.bat`** để mở bốn notebook trong JupyterLab, chọn kernel
**Python (DiaLearn MAS)**. Máy mới cài thêm bằng `setup_notebooks.bat`.

1. **P1**: dữ liệu, MLP phân loại/hồi quy, baseline và năm seed.
2. **P2**: biên soạn KB, tạo tám tệp Cypher, nạp Neo4j và đánh giá truy xuất.
3. **P3**: Masked MLP, huấn luyện Q-learning và so sánh khảo sát.
4. **P4**: hệ agent, hội thoại, API, audit và demo dịch vụ thật.

Code thực nghiệm, bảng và biểu đồ nằm trong các cell. Xem hướng dẫn ở
[notebooks/README.md](notebooks/README.md). Notebook đã có output của lần chạy
kiểm chứng; mặc định các phần demo dịch vụ ngoài được tắt và ghi rõ trong output.

Ứng dụng lấy **nội dung KB và quan hệ bằng chứng từ `data/kb/*.cypher`**, theo thứ
tự trong manifest. `app/cypher_kb.py` dựng đồ thị từ tập con Cypher được hỗ trợ,
khôi phục snapshot rồi đồng bộ Neo4j khi chạy chế độ đầy đủ. Các JSON tri thức là
tư liệu đầu vào của P2, không còn là nguồn KB ứng dụng đọc khi khởi động.

Tám tệp: `00_schema`, `01_sources`, `02_entities`, `03_web`, `04_pdf`,
`05_provenance`, `06_relations`, `07_evidence` (đuôi `.cypher`). Có 472 câu lệnh,
213 nút và 256 cạnh; bản gộp cũ vẫn được xuất để tương thích kiểm chứng trước đây.
Xem [data/kb/README.md](data/kb/README.md).

```bat
.venv\Scripts\python scripts\export_kb.py
.venv\Scripts\python scripts\import_kb.py
.venv\Scripts\python scripts\import_kb.py --load
.venv\Scripts\python tools\verify_cypher_bundle.py
.venv\Scripts\python tools\verify_notebooks.py
```

`--load` nạp vào Neo4j đã cấu hình; không có cờ này chỉ kiểm tra file/hash.
Truy vấn demo nằm riêng trong `data/cypher_queries.cypher`. Các artifact mô hình
đang phục vụ được giữ nguyên; đổi cách tổ chức không làm thay đổi số liệu mô hình.

Bản 2.0 bổ sung RAG có LLM cục bộ, embedding đa ngôn ngữ, kho Neo4j có đường dẫn nguồn, Supervisor và Critic với vòng truy xuất/sửa có giới hạn, hội thoại tổng hợp và tiến trình SSE. MLP, Masked MLP và hai chính sách Q-learning đã huấn luyện tiếp tục phục vụ dự đoán và khảo sát. Không cần API key.

## Chạy trên máy đang làm dự án

1. Chạy **`run_full.bat`** để bật Neo4j/Ollama portable và ứng dụng.
2. Mở **http://127.0.0.1:8000**. Tab **Kho tri thức** cho biết backend, mô hình và embedding thực tế.
3. Neo4j Browser: **http://127.0.0.1:7474**; tài khoản `neo4j`, mật khẩu demo cục bộ `demo-local-2026`, hoặc mật khẩu trong `.env`.

Runtime portable, model và log nằm trong `.runtime-v2/`, không nằm trong gói mã nộp. Java 21 cần cho Neo4j 5.26; launcher tự tìm `C:\Program Files\Java\jdk-21*`, hoặc nhận `--java-home` trong script dịch vụ. Các dịch vụ chỉ lắng nghe localhost. Dừng Uvicorn bằng Ctrl+C; Neo4j/Ollama portable tiếp tục chạy cho lần demo sau. PID và lệnh khởi động nằm trong `.runtime-v2/processes.json`.

Máy mới: cài Python 3.12/3.13 và Java 21, chạy **`setup_full.bat`** một lần, sau đó `run_full.bat`. Lần đầu tải khoảng vài GB cho runtime và hai model, nên cần Internet và dung lượng trống. Không đóng gói các model vào ZIP mã nguồn.

Chạy tối giản không dùng dịch vụ ngoài: `run_local.bat`. Chế độ này dùng SQLite + TF-IDF + trích đoạn có nguồn; giao diện ghi rõ chế độ thực thi. Chế độ này không chứng minh đã chạy Neo4j hoặc LLM.

## Luồng và tác tử

`Safety → Supervisor → Retrieval → Policy → Answer → Critic → Verification`.

- Supervisor có thể viết lại truy vấn bằng LLM, nhưng không được đổi chủ đề ngoài các điều kiện hợp lệ.
- Retrieval kết hợp TF-IDF, quan hệ thực thể và embedding `bge-m3`. Trên Neo4j, vector được truy vấn trong vector index, còn nội dung tài liệu và đường dẫn nguồn được đọc trực tiếp từ DB.
- Nếu bằng chứng yếu, thử mở rộng truy vấn tối đa hai vòng. Policy Q-learning cũ tiếp tục chọn trả lời/hỏi rõ/từ chối.
- Answer dùng `qwen2.5:3b` soạn tiếng Việt từ tối đa ba đoạn bằng chứng. Mỗi ý phải có ID trích dẫn.
- Critic kiểm ID, con số, khẳng định cá nhân và liều; dùng LLM kiểm căn cứ khi bản nháp do LLM sinh. Lỗi cố định vẫn được giữ khi dịch vụ mô hình lỗi. Cho phép sửa hai lần.
- Bản nháp vẫn lỗi hoặc dịch vụ lỗi được thay bằng trích đoạn có nguồn. Provider và lý do dự phòng hiện trong phản hồi; không gắn nhãn Ollama cho câu mẫu.
- Data/Prediction xử lý hai mô hình đầy đủ. Intake dùng Masked MLP và Q-table chọn câu hỏi; không đưa hồ sơ thiếu vào mạng 16 biến đầy đủ.

Các vai trò chạy cùng tiến trình, dùng trạng thái có cấu trúc và lời gọi công cụ; chưa phải MAS phân tán. Mỗi lượt có ngân sách 48 bản ghi REQUEST/INFORM/FAILURE. SSE phát sự kiện ngay tại bước thực thi.

## Kho tri thức và dữ liệu

KB gồm **55 thẻ tiếng Việt từ 18 trang web và 2 tài liệu PDF**. Danh mục web gồm 10 trang NIDDK, 4 trang NHS và 4 trang Vinmec. Bản 2.1 giữ 16 thẻ ban đầu và thêm 39 thẻ từ các mục web cùng trang PDF NIDDK đã trích đối chiếu. Năm thẻ từ PDF WHO vẫn giữ đường dẫn và chỉ dẫn trang cũ. Mỗi thẻ mới có vị trí, liên kết nguồn, hash đoạn gốc và hash nội dung tiếng Việt.

Schema: `Document -MENTIONS-> Entity` và `Document -SOURCED_FROM-> Source`. Bản 2.2 thêm 7 quan hệ chuyên ngành được biên soạn từ thẻ bằng chứng, gồm `MAY_CAUSE_COMPLICATION` và `ASSESSED_WITH`. Khi chọn Đồ thị hoặc Kết hợp, truy xuất có thể đi từ thực thể qua quan hệ, cạnh `SUPPORTED_BY`, thẻ kiến thức và nguồn. Chỉ thẻ đi vào kết quả truy xuất mới hiện trong **Đường đi tìm bằng chứng**. Các nút thuộc namespace `dialearn-v2` và đồng bộ trong một giao dịch.

- `data/kb/*.cypher`: tám tệp KB mà ứng dụng nạp khi khởi động.
- `data/kb/manifest.json`: thứ tự, số câu lệnh và hash của từng tệp Cypher.
- `data/cypher_queries.cypher`: truy vấn chỉ đọc để trình diễn trên Neo4j Browser.
- `data/knowledge.json`: tư liệu biên soạn của 16 thẻ gốc.
- `data/kb_ingest_sources.json`: danh mục URL nguồn của pipeline.
- `data/kb_passages.json`: mục/trang được chọn, bản tóm lược tiếng Việt và thực thể của từng thẻ.
- `data/kb_imported.json`: 39 thẻ nhập được và vị trí nguồn bổ sung của K04/K09.
- `data/kb_relations.json`: quan hệ chuyên ngành và ID thẻ hỗ trợ từng quan hệ.
- `data/knowledge_sources.json`: danh mục nguồn và vị trí.
- `data/knowledge_graph.cypher`: bản xuất có thể đọc/nhập bằng Cypher.
- `scripts/build_kb.py`: tái tạo các bản tóm lược đã biên soạn.
- `scripts/ingest_kb.py`: tải nguồn, lọc cấu trúc HTML, đọc PDF theo trang, kiểm tra đoạn được chọn và tạo dữ liệu nhập.
- `scripts/export_kb.py`: xuất tám tệp Cypher, bản gộp và danh mục nguồn.
- `scripts/import_kb.py`: kiểm tra bộ tệp hoặc nạp vào Neo4j thật.

Ứng dụng sử dụng bộ Cypher đã tạo sẵn. Khi muốn nhập lại từ nguồn, cài gói bổ sung một lần và chạy:

```bat
.venv\Scripts\python -m pip install -r requirements-kb.txt
.venv\Scripts\python scripts\ingest_kb.py
.venv\Scripts\python scripts\export_kb.py
```

Script dùng curl có sẵn trên Windows để tải. Có thể chạy `--inspect` để xem mục/trang của nguồn đã tải, và `--offline` để dùng lại file trong `tmp/kb_sources`. Dữ liệu nhập chỉ được thay khi toàn bộ nguồn và vị trí được kiểm tra. Khi hash đoạn nguồn đổi, đọc lại nội dung và cập nhật bản tóm lược trước khi chạy `--accept-source-changes`. Các bản tóm lược, chủ đề và thực thể được biên soạn có chủ đích. Script tự động hóa tải, trích và xác định vị trí, kiểm tra trùng và chuyển thành thẻ. Không cần tải lại nguồn để chạy demo.

Neo4j Browser có thể mở quan hệ từ thẻ PDF mới tới thực thể và nguồn bằng truy vấn chỉ đọc:

```cypher
MATCH (d:DLDocument {kb_id:'dialearn-v2', card_id:'K55'})-[r:MENTIONS|SOURCED_FROM]->(n)
RETURN d,r,n;
```

Trong tab **Kho tri thức**, lọc theo **NIDDK Diabetes in America Handout**, chọn **K55** và mở nguồn tới trang 2. Có thể hỏi “Nghiên cứu DPP trong tài liệu Diabetes in America nói gì?” để xem đoạn PDF trong bằng chứng RAG.

Demo luồng mới: mở **Hỏi đáp → Tùy chọn tìm kiếm → Đồ thị tri thức**. Hỏi “Tiểu đường liên quan thế nào đến bệnh võng mạc?”. Mục **Đường đi tìm bằng chứng** hiển thị G01 và thẻ tìm được qua quan hệ. Bấm trích dẫn trong câu trả lời để mở bản tóm lược cạnh trích đoạn gốc đã đối chiếu. Bản này chuẩn bị trích đoạn cho 11 thẻ; các thẻ còn lại mở được tài liệu tại liên kết nguồn hiện có. Chọn **Từ khóa (TF-IDF)** để chạy cùng câu hỏi bằng phương pháp từ khóa.

Cypher kiểm tra riêng đường đi G01 trong Neo4j Browser:

```cypher
MATCH p=(a:DLEntity {kb_id:'dialearn-v2'})
    -[r:MAY_CAUSE_COMPLICATION {relation_id:'G01'}]->(b:DLEntity)
    -[e:SUPPORTED_BY]->(d:DLDocument)-[:SOURCED_FROM]->(s:DLSource)
WHERE e.relation_id = r.relation_id AND e.kb_id = r.kb_id
RETURN p, d.card_id;
```

Phân loại: 520 dòng UCI gốc → bỏ trùng và người dưới 18 tuổi → 250 dòng; seed 42 chia 175/37/38. Hồi quy: 442 dòng Diabetes, chia 309/66/67. Scaler fit trên train; checkpoint và ngưỡng chọn trên validation. Kết quả cũ của các mạng/Q-table được giữ trong `results/model_metrics.json`, `results/intake_metrics.json`. Không thay đổi số liệu bằng cách lấy kết quả của bài tham khảo.

## Hội thoại và giao diện

Tab Hội thoại có ba chế độ:

1. Hỏi đáp có ngữ cảnh: làm rõ chủ đề và nối các lượt hỏi tiếp được hỗ trợ.
2. Hội thoại tổng hợp: nhận câu như “Tôi 45 tuổi, nam, không tiểu nhiều, có khát nhiều. Tôi muốn đánh giá khảo sát.” Hệ thống chỉ ghi nhận dữ kiện tường minh, hỏi phần còn lại, dự đoán bằng Masked MLP và bổ sung kiến thức có nguồn. Sau đó có thể hỏi tiếp.
3. Khảo sát minh họa: Q-learning, luật dừng theo độ tin cậy hoặc hỏi đủ tám câu. Có mẫu công khai để demo.

Tab **So sánh khảo sát** chạy Q-learning và luật dừng theo độ tin cậy trên cùng một hồ sơ công khai. Hai bên dùng chung Masked MLP và bắt đầu với các trường đều chưa biết. Mỗi lượt chỉ lấy câu trả lời cho trường mà chiến lược đã chọn. Luật hỏi theo thứ tự cố định, hỏi ít nhất hai câu và dừng nếu điểm nhỏ hơn 20 hoặc lớn hơn 90 trên thang 100, hoặc khi đã hỏi đủ tám câu. Hai ngưỡng dừng lấy từ kết quả lựa chọn trên validation. Ngưỡng quyết định nhãn phân loại của Masked MLP là 72,5 điểm.

Với mẫu #70, RL hỏi 5 câu và khớp nhãn, còn luật hỏi 8 câu và khác nhãn. Với mẫu #177, RL hỏi 8 câu, luật dừng sau 4 câu và cả hai khớp nhãn. Bảng 38 mẫu bên dưới là kết quả thực nghiệm đã lưu, tách biệt với kết quả chạy lại từng hồ sơ trong demo.

Mỗi kết quả có mục **Cách xử lý và bằng chứng**: đường đi agent, số vòng, nguồn dữ liệu, các đoạn được lấy và graph của lượt đó. Tab Kho tri thức có danh mục nguồn và graph tổng. Đây là đồ thị đọc trực tiếp Neo4j khi backend Neo4j hoạt động; SQLite được ghi nhãn riêng.

Phiên giữ RAM, tối đa 200 phiên, TTL 30 phút; không ghi hồ sơ/lịch sử người dùng vào file hoặc DB. Giao dịch dùng khóa theo phiên để các phiên không chờ chung một khóa khi LLM chạy. Nhập sai không tiêu thụ lượt; gửi trùng trả 409. Khi kết nối SSE bị ngắt, dùng **Đồng bộ phiên** trước khi gửi lại. Xóa phiên đang xử lý không làm nó xuất hiện lại khi lượt hoàn tất. Khởi động lại ứng dụng xóa các phiên.

## API

- GET `/api/health`: backend và trạng thái model thật.
- GET `/api/knowledge`, `/api/graph?ids=K04,K13`: kho và đồ thị nguồn.
- GET `/api/intake/compare/{test_id}`: chạy lại hai chiến lược trên hồ sơ mẫu công khai, trả các câu đã hỏi, điểm từng bước, lý do dừng và nhãn dự đoán.
- POST `/api/consult`, `/api/consult/stream`: hỏi đáp hoặc mô hình đầy đủ; `method`: hybrid/tfidf/kg/dense.
- POST `/api/sessions`: `kind` qa/consult/survey, `strategy` rl/confidence/fixed và `features` tùy chọn cho thông tin khảo sát đã biết.
- POST `/api/sessions/{id}/messages`, `/api/sessions/{id}/messages/stream`: `message` và `turn` kế tiếp.
- GET `/api/sessions/{id}`: khôi phục phản hồi/trạng thái lượt đã commit.
- DELETE `/api/sessions/{id}`: xóa phiên.

SSE dùng `start`, `step`, `done`, `error`, kèm heartbeat. Lỗi sau khi stream mở nằm trong sự kiện `error` với trường `status`; không thể đổi mã HTTP khi header đã gửi. Swagger: `/docs`.

## Kiểm chứng

```bat
.venv\Scripts\python scripts\verify_submission.py
.venv\Scripts\python scripts\verify_live.py --require-llm
```

Lệnh đầu dùng SQLite và LLM off cho kiểm thử xác định, cú pháp, DOM tùy chọn và HTTP. Node/jsdom chỉ cần khi chạy test giao diện: `npm ci --ignore-scripts`.

Lệnh thứ hai cần Neo4j/Ollama thật và hai model sẵn sàng. Nó kiểm tra đồng bộ namespace, nội dung Neo4j, vector và LLM thực, câu hỏi ngoài phạm vi, gián đoạn an toàn, hội thoại tích lũy, SSE, lượt trùng và xóa phiên. Bằng chứng: `results/verification_current.json`, `results/live_verification_v2.json`. Các file browser/Neo4j bản 1.0 là lịch sử, không thay thế kết quả 2.0.

Đóng gói: `python scripts/package_submission.py`. ZIP 2.3 loại môi trường cục bộ, runtime, cache nguồn và log. Các báo cáo Word cũ vẫn cần cập nhật theo kho tri thức, khảo sát và kiểm thử phiên bản hiện tại.

## Giới hạn

KB nhỏ và được biên soạn cùng bộ câu hỏi, chưa có benchmark độc lập. Từ khóa an toàn, chuẩn hóa ngôn ngữ và tự chấm bằng LLM còn có thể sai. Kiểm ID/URL và kiểm số không xác minh mọi ý đúng hay mọi nguồn đủ liên quan. Các ca chạy thật kiểm hành vi kỹ thuật, không phải hiệu quả y khoa.

Điểm phân loại/Masked MLP chưa hiệu chuẩn thành nguy cơ cá nhân. Hồi quy trả chỉ số tiến triển sau một năm, không phải đường huyết hay phần trăm. Reward RL do tác giả thiết kế; baseline dừng theo điểm vẫn tốt hơn ở một số tiêu chí. Ứng dụng phục vụ học tập, không chẩn đoán, kê đơn hoặc điều chỉnh điều trị.

## Tài liệu API sử dụng

- [Ollama chat và structured output](https://docs.ollama.com/api/chat).
- [Ollama embeddings](https://docs.ollama.com/api/embed).
- [Neo4j managed transactions](https://neo4j.com/docs/python-manual/current/transactions/).
- [Neo4j 5 vector indexes](https://neo4j.com/docs/cypher-manual/5/indexes/semantic-indexes/vector-indexes/).
