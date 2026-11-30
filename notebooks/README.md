# Thực nghiệm DiaLearn bằng Jupyter Notebook

Bản ứng dụng v3: P3 giữ benchmark lịch sử và thêm đánh giá tuổi-trước ở cuối;
P4 thu tuổi và chờ xác nhận hồ sơ trước khi công bố kết quả. Kết quả mới nằm ở
`results/v3/`. Chạy `python tools/verify_notebooks.py` để thực thi cả bốn notebook
trong đầu ra cách ly; mặc định không ghi đè notebook nguồn, chỉ dùng `--write-back`
khi chủ động muốn thay output. Notebook P2 đang được chỉnh sửa được giữ nguyên.

Chạy `run_notebooks.bat` ở thư mục gốc. Máy này đã cài JupyterLab và kernel
**Python (DiaLearn MAS)** trong `.venv`. Máy mới chạy `setup_notebooks.bat` trước.
Cũng có thể mở `.ipynb` trong VS Code và chọn Python của `.venv`.

| Thứ tự | Notebook | Code và đầu ra |
|---|---|---|
| P1 | `P1_Du_lieu_va_Deep_Learning.ipynb` | Đọc DB, tiền xử lý, chia tập; MLP phân loại/hồi quy, baseline, năm seed, trọng số NPZ, bảng và biểu đồ |
| P2 | `P2_KB_Cypher_va_RAG.ipynb` | Tư liệu web/PDF, tám tệp Cypher, đọc lại đồ thị, nạp Neo4j tùy chọn, so sánh truy xuất |
| P3 | `P3_Masked_MLP_va_Q_Learning.ipynb` | Masked MLP, Q-learning từng bước, baseline, quỹ đạo khảo sát và Q-learning hỏi đáp |
| P4 | `P4_He_Agent_Demo_va_Danh_gia.ipynb` | Hệ agent, audit ba cấu hình, hội thoại nhiều lượt, API và demo Neo4j/Ollama tùy chọn |

Chọn **Restart Kernel and Run All** khi cần chạy lại một notebook từ đầu. Có thể
mở riêng P2/P4 bằng artifact đã đóng gói. P3 cần split của P1. Code huấn luyện và
đánh giá nằm ngay trong cell; thư mục `scripts/` tiếp tục cung cấp cách chạy CLI.
P2 chứa mã tạo các tệp Cypher tương ứng với exporter CLI và dùng bộ đọc Cypher
của ứng dụng để đối chiếu dữ liệu ngay sau khi xuất.

P1/P3 ghi đè artifact và kết quả thí nghiệm khi chạy trong workspace chính.
`python tools/verify_notebooks.py` chạy cả bốn bằng kernel thật, giữ bản notebook
đã thực thi cùng dữ liệu/mô hình sinh ra trong `tmp/` để đối chiếu với kết quả
đang phục vụ. Bằng chứng mới ở `results/v3/notebook_verification.json`.

Để demo dịch vụ thật, bật `RUN_NEO4J` trong P2 hoặc `RUN_LIVE` trong P4 sau khi
Neo4j/Ollama đã chạy. Output mặc định ghi rõ các cell này chưa gọi dịch vụ ngoài.
Kiểm chứng độc lập bộ Cypher với Neo4j: `python tools/verify_cypher_bundle.py`;
script so nhãn/thuộc tính của mọi nút, đầu-cuối/thuộc tính của mọi cạnh, thử nạp
hai lần trong namespace riêng rồi rollback, sau đó kiểm tra RAG trên DB thật.

Luồng: **tư liệu biên soạn → P2 → tám tệp Cypher → ứng dụng đọc KB → Neo4j/RAG**.
JSON chỉ là đầu vào của bước biên soạn, ứng dụng không fallback về JSON khi Cypher
bị thiếu hoặc sai. Không hỗ trợ mọi cú pháp Cypher: xem `app/cypher_kb.py` và
`data/kb/README.md`.
