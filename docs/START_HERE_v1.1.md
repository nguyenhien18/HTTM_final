# Bắt đầu với DiaLearn MAS 1.1

Nguyễn Văn Hiển · B23DCCN290 · Project 01 · Phát triển hệ thống thông minh.

## Chạy bài trên Windows

1. Cài Python 3.12 hoặc 3.13 và chọn Add Python to PATH.
2. Giải nén ZIP vào thư mục có quyền ghi. Chạy `setup.bat` để tạo môi trường và cài thư viện; lần này cần Internet.
3. Chạy `run.bat`, mở **http://127.0.0.1:8000**. Giữ cửa sổ máy chủ trong khi demo.
4. Dừng máy chủ bằng Ctrl+C. Các lần sau chỉ cần `run.bat`.

Ứng dụng mặc định dùng SQLite. Không cần Docker, API key, tải LLM hoặc huấn luyện lại. Thư mục `artifacts/` đã chứa trọng số. `requirements-lock.txt` khóa các thư viện của môi trường đã kiểm tra; `requirements.txt` liệt kê các phụ thuộc chính. Node.js chỉ phục vụ kiểm thử DOM tùy chọn.

Nếu không mở được trang, xem cửa sổ máy chủ. Nếu cổng 8000 đang được chương trình khác dùng, dừng chương trình đó hoặc chạy `.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8001` rồi mở cổng 8001.

## Kịch bản demo khoảng 5 phút

1. **Hỏi đáp có nguồn:** hỏi “HbA1c phản ánh bao lâu?”. Mở liên kết nguồn và bảng REQUEST/INFORM.
2. **Giới hạn:** hỏi giá vàng, rồi thử yêu cầu liều insulin để quan sát các nhánh xử lý.
3. **Mô hình dự đoán:** nạp mẫu test công khai và chạy phân loại; đổi sang hồi quy. Giải thích ý nghĩa hai đầu ra và tập test giữ riêng.
4. **Hội thoại nhiều lượt:** chọn khảo sát minh họa, Q-learning và bắt đầu phiên. Mỗi lần bấm “Điền mẫu công khai”, sau đó “Gửi trả lời”. Agent ghi nhận đúng câu trả lời, chọn câu tiếp theo hoặc dừng. Kết quả cuối có điểm mô hình thiếu biến, nhãn khảo sát và tri thức có nguồn.
5. Xóa phiên. Chọn hỏi đủ 8 câu ở phiên mới để đối chiếu. Với hội thoại kiến thức, thử “tiểu đường” → “triệu chứng”; “HbA1c là gì?” → “nó phản ánh bao lâu?”.
6. **Kết quả thực nghiệm:** chỉ rõ đánh đổi số câu/độ chính xác, giới hạn bộ kiểm tra và baseline. Mở kiến trúc để nối từng khối với mã nguồn.

Thông tin phiên chỉ ở RAM. Phiên hết hạn sau 30 phút không hoạt động, được dọn tối đa mỗi phút và xóa ngay khi bấm kết thúc; dừng máy chủ cũng xóa phiên. Ưu tiên mẫu công khai khi demo.

## Tệp dùng để nộp

- Mã nguồn và trọng số: ZIP trong `submission/`, tạo bằng `python scripts/package_submission.py`.
- Hướng dẫn chạy: tệp này và `README.md`.
- Nội dung thay đổi để cập nhật báo cáo: `docs/REPORT_UPDATE_v1.1.md`.
- Kết quả kiểm tra hiện tại: `results/verification_current.json`, `results/tests.xml`.
- Thực nghiệm mới: `results/intake_metrics.json`, `results/system_metrics.json`.

Báo cáo Word đã gửi trước đó mô tả phiên bản 1.0. Cần đưa phụ lục cập nhật 1.1 vào báo cáo hoặc nộp kèm để thống nhất số agent, số mô hình, hội thoại, số test và số liệu truy xuất. Các ảnh `demo_*.png` là ảnh bản 1.0; không ghi là ảnh chạy lại của bản 1.1.

## Kiểm tra và tái lập

```bat
.venv\Scripts\python.exe scripts/verify_submission.py
```

Kiểm tra gồm pytest, cú pháp Python/JavaScript, đánh giá truy xuất, so sánh kiến trúc và HTTP thật. Nếu đã chạy `npm ci --ignore-scripts`, có thêm 5 ca DOM giao diện. DOM không kiểm tra hình thức hiển thị, font hoặc tràn trang.

Tái lập riêng mô hình mới bằng `.venv\Scripts\python.exe scripts/train_intake.py`, rồi chạy `scripts/verify_submission.py`. Giữ nguyên split seed 42 đã đóng gói. Việc huấn luyện lại hai mô hình gốc có lệnh trong README.

Kiểm tra ZIP mới giải nén trước khi chạy: `python scripts/package_submission.py --check`. Chạy lại đánh giá hoặc huấn luyện sẽ thay các tệp kết quả nên checksum sau đó có thể khác; đây là hành vi dự kiến.

## Phạm vi xác nhận

Đã kiểm tra chức năng với SQLite trên Windows. Không có xác nhận trực quan của giao diện 1.1 trong lượt hoàn thiện này do công cụ trình duyệt không kết nối; Docker/Neo4j mới chưa được chạy. Bằng chứng Neo4j và ảnh trình duyệt bản 1.0 vẫn được lưu với mục đích lịch sử.

Đây là đồ án kỹ thuật giáo dục. Kết quả mô hình, reward RL và tỷ lệ vượt bộ kiểm tra không phải bằng chứng chẩn đoán, hiệu quả điều trị hoặc chất lượng trên người dùng thực tế.
