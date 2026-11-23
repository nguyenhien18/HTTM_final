# Bắt đầu với DiaLearn 2.3

Chạy `run_full.bat` trong thư mục dự án, rồi mở http://127.0.0.1:8000. Máy này đã có Neo4j và Ollama portable trong `.runtime-v2/`, với qwen2.5:3b và bge-m3. Các lần sau không cần tải lại model.

Máy mới: Python 3.12/3.13, Java 21, rồi `setup_full.bat` một lần. Chạy tối giản bằng `run_local.bat` khi muốn dùng SQLite và trích đoạn; giao diện ghi rõ chế độ.

Demo KB: vào **Kho tri thức**, xem 18 trang web và 2 PDF. Chọn K34 để xem đồ thị và mở mục nguồn web. Lọc theo **NIDDK Diabetes in America Handout**, mở K55 và bấm tới PDF trang 2. Hỏi “Nghiên cứu DPP trong tài liệu Diabetes in America nói gì?” rồi mở **Cách xử lý và bằng chứng** để xem thẻ lấy từ Neo4j.

Demo quan hệ: trong **Hỏi đáp → Tùy chọn tìm kiếm**, chọn **Đồ thị tri thức** rồi hỏi “Tiểu đường liên quan thế nào đến bệnh võng mạc?”. Mở **Đường đi tìm bằng chứng** trong kết quả để xem G01. Bấm trích dẫn trực tiếp trong câu trả lời để đối chiếu trích đoạn gốc với bản tiếng Việt.

Demo mô hình: mở **Hội thoại tổng hợp**, nhập thông tin tường minh và làm khảo sát, hỏi tiếp rồi xóa phiên.

Demo hai tác tử: vào **So sánh khảo sát**, chọn **Mẫu kiểm tra #70** và bấm **Chạy so sánh**. RL hỏi 5 câu và khớp nhãn, luật hỏi 8 câu và khác nhãn. Chạy mẫu **#177** để thấy tình huống ngược lại về số câu: luật hỏi 4 câu, RL hỏi 8 câu và hai bên cùng khớp nhãn. Mỗi cột hiển thị câu hỏi, câu trả lời, điểm sau từng lượt và lý do dừng.

Neo4j Browser: http://127.0.0.1:7474. Mật khẩu demo cục bộ trong `.env`. Chi tiết cấu hình, giới hạn và API xem `README.md`; các thay đổi để cập nhật báo cáo xem `docs/UPGRADE_v2.md`.

Kiểm tra mã: `python scripts/verify_submission.py`. Kiểm tra Neo4j/LLM thật: `python scripts/verify_live.py --require-llm`. Kết quả hiện tại ở `results/verification_current.json` và `results/live_verification_v2.json`; ảnh Edge ở `docs/ui_v2/`.

Ảnh và báo cáo cũ dùng để đối chiếu lịch sử. Số liệu kho và kết quả khảo sát ở bản 2.3 lấy từ ứng dụng và kết quả kiểm thử hiện tại.
