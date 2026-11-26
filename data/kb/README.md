# KB chia thành tám tệp Cypher

Các tệp được sinh trong notebook **P2** hoặc bằng `python scripts/export_kb.py`.
Nạp theo thứ tự trong `manifest.json`:

| Tệp | Nội dung |
|---|---|
| `00_schema.cypher` | Ràng buộc UID duy nhất |
| `01_sources.cypher` | Nguồn web và PDF |
| `02_entities.cypher` | Các thực thể đã chuẩn hóa |
| `03_web.cypher` | Nội dung thẻ từ web |
| `04_pdf.cypher` | Nội dung thẻ từ tài liệu PDF |
| `05_provenance.cypher` | Thẻ nhắc thực thể và trỏ tới nguồn |
| `06_relations.cypher` | Quan hệ chuyên ngành G01–G07 |
| `07_evidence.cypher` | Các thẻ bằng chứng hỗ trợ từng quan hệ |

Kiểm tra hash và thứ tự: `python scripts/import_kb.py`.
Nạp vào Neo4j demo đã cấu hình trong `.env`: `python scripts/import_kb.py --load`.
Schema chạy trước; bảy tệp dữ liệu được nạp trong cùng một giao dịch. MERGE cho
phép nạp lại, nhưng không xóa các nút cũ đã bị bỏ khỏi dữ liệu biên soạn. Luồng đồng
bộ khi ứng dụng khởi động vẫn quản lý việc xóa dữ liệu cũ trong namespace.

Các tệp này là **nguồn KB mà ứng dụng đọc khi khởi động**. `app/cypher_kb.py`
đọc tập con Cypher đã xuất, dựng nút/cạnh và khôi phục thẻ, quan hệ bằng chứng.
Ứng dụng không đọc các JSON biên soạn để thay thế khi Cypher lỗi hoặc bị thiếu.
Ở chế độ Neo4j, snapshot đọc từ Cypher được đồng bộ vào DB trong một giao dịch;
RAG tiếp tục đọc nội dung, quan hệ và vector từ Neo4j thật.

JSON vẫn là tư liệu đầu vào của bước biên soạn trong P2, giống cách dùng một tệp
Python chứa tư liệu trước khi tạo KB. Muốn chỉnh tri thức, sửa dữ liệu biên soạn
hoặc các cell P2 rồi xuất lại để cập nhật hash manifest. Nếu sửa Cypher bằng tay,
cần giữ nhất quán `body` với thuộc tính thẻ và cập nhật manifest trước khi nạp.
`data/knowledge_graph.cypher` vẫn là bản gộp tương thích các lệnh kiểm chứng cũ.

Truy vấn minh họa nằm riêng trong `data/cypher_queries.cypher`, không trộn với
các câu lệnh tạo KB.
