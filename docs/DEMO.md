# Demo DiaLearn 3.0 trong 5–7 phút

Chuẩn bị: `run_full.bat`, mở http://127.0.0.1:8000. Nếu chưa có dịch vụ/model thì chuẩn bị bằng `setup_full.bat`; dùng `run_local.bat` khi muốn demo local. Chỉ dùng mẫu công khai hoặc thông tin hư cấu. Không gọi đây là hệ thống chẩn đoán.

| Thời gian | Thao tác | Kết quả cần quan sát |
|---|---|---|
| 0:00–0:45 | Mở Kiến thức, xem trạng thái; về Hội thoại, hỏi “HbA1c phản ánh bao lâu?” | Full/local đúng thực tế; câu trả lời có nguồn. Mở [K04], trích đoạn và nguồn gốc. Đồ thị/agent ở phần mở thêm. |
| 0:45–1:15 | “Nó phản ánh bao lâu?”, rồi “Tóm tắt lại” | Giữ chủ đề HbA1c; tóm tắt nội dung đã trao đổi cùng nguồn. |
| 1:15–2:00 | “Tôi 45 tuổi, nam, không tiểu nhiều, có khát nhiều. Tôi muốn làm khảo sát.” | Ghi đúng 0/1 có chứng cứ, không hỏi lại tuổi/giới tính đã biết. Trình tự tiếp theo do policy thật chọn. |
| 2:00–2:45 | Hỏi nghĩa của trường đang chờ; chọn Chưa biết một lần; “Tạm dừng khảo sát”, rồi “Tiếp tục” | Giải thích mà không nhận nhầm câu hỏi thành triệu chứng. Giữ pending, unknown khác Không; tiếp tục từ hồ sơ hiện tại. |
| 2:45–3:45 | Trong “Dùng dữ liệu mẫu để demo”, chọn mẫu #70 rồi bấm Nạp. Kiểm tra hồ sơ; bấm Xác nhận hồ sơ. | Nhãn mẫu công khai hiện rõ. Không công bố score trước xác nhận. Đủ 16 biến gọi classifier thật; kết quả ghi model/profile version, thông tin đã dùng và kiến thức có nguồn. |
| 3:45–4:30 | Sửa một giá trị sang ngược giá trị hiện tại, ví dụ mẫu #70 có khát nhiều = Không, nói “Tôi sửa lại: có khát nhiều.” Xác nhận lại. | Kết quả cũ hết hiệu lực; phiên bản hồ sơ tăng; kết quả mới dùng giá trị mới. Mẫu đã sửa được gắn nhãn. Không yêu cầu điểm phải tăng/giảm theo hướng định trước. |
| 4:30–5:15 | “Triệu chứng viêm phổi là gì?”, rồi “Tôi không bị tiểu nhiều hay khát nhiều.” | Không trả kiến thức tiểu đường như câu trả lời về viêm phổi. Phủ định ghi cả hai là Không; nếu khác hồ sơ thì yêu cầu xác nhận thay đổi. |
| 5:15–6:00 | Mở Thực nghiệm, chạy so sánh mẫu #70 rồi #177; xem bảng lịch sử và bảng luồng mới | Policy và mô hình hiện tại chạy thật. Đối chiếu số câu hiển thị với các quỹ đạo trong results/current_intake_metrics.json; số câu lịch sử của bộ cũ không áp dụng cho bản train lại. Bảng chat thu tuổi trước được đo riêng. |
| 6:00–7:00 | F5, chuyển phiên/Đồng bộ, tải tóm tắt, xóa phiên. Minh họa local hoặc chỉ ra test lỗi có nhãn trong báo cáo. | Khôi phục history/hồ sơ, không nhân đôi lượt. Chỉ ID nằm trong sessionStorage. Xóa không hồi sinh phiên. Chế độ thực thi/fallback hiện rõ. |

## Lần theo Vinmec và PDF

- Vinmec: hỏi **“Microalbumin niệu có ý nghĩa gì?”**, mở K52 và nguồn Vinmec. Trong Kiến thức, tìm `Vinmec` để lọc cả theo URL.
- PDF: hỏi **“Nghiên cứu DPP trong tài liệu Diabetes in America nói gì?”**, mở **K55**, kiểm tra nguồn PDF gốc và `#page=2`.
- Quan hệ: trong Thực nghiệm → Hỏi đáp → chọn Đồ thị, hỏi **“Tiểu đường liên quan thế nào đến bệnh võng mạc?”**. Mở chi tiết để xem G01 → K33/K53 → nguồn; không hiển thị tên agent trong câu trả lời thông thường.

## Số liệu đã đo

Bộ `retraining_20261130`: ensemble 5 MLP, accuracy 81,58%, balanced accuracy 77,56%, recall 88,46%, specificity 66,67%, F1 86,79%, AUC 0,9391, threshold 0,2. Accuracy giữ nguyên; recall giảm, specificity tăng. Hồi quy MAE 44,89/RMSE 54,77, tốt hơn bản cũ. Xem [MODEL_TRAINING.md](MODEL_TRAINING.md) để giải thích toàn bộ đánh đổi và cách tái lập.

Luồng chat trên 38 hàng, cùng hồ sơ rỗng và chi phí hỏi tuổi:

| Chiến lược | Số câu TB | Reward TB | Balanced accuracy | F1 |
|---|---:|---:|---:|---:|
| RL | 5,6316 | 0,6882 | 0,8782 | 0,9231 |
| Fixed | 8,0000 | 0,5237 | 0,8397 | 0,8800 |
| Confidence | 3,3947 | 0,6914 | 0,8590 | 0,9020 |

`results/v3/chat_metrics.json` chứa từng quỹ đạo thật. Số câu demo có thể khác khi đã biết thông tin hoặc bỏ qua trường. Không gọi điểm mô hình là xác suất mắc bệnh và không chọn lại mô hình dựa trên một ví dụ demo. Bộ test này đã được xem trong phát triển, chưa chứng minh chất lượng trên người dùng mới.

`results/v3/full_verification.json` lưu môi trường, provider thực, nguồn, thời gian và các bước HTTP/SSE. `results/v3/development_eval_initial.json` giữ lần đầu 59/60; lần chạy lại sau sửa D22 là 60/60 và có nhãn dùng lại bộ phát triển. Không diễn giải các tỷ lệ này thành độ đúng y khoa.

## Trước khi trình bày

Kiểm tra thủ công browser thật tại 390 và 1440 px, bàn phím, trích dẫn và tải tệp theo `ACCEPTANCE.md` T24. Phần đó chưa được xác nhận trong lượt triển khai do host browser không khả dụng. Không dùng ảnh phiên bản cũ để chứng minh giao diện v3.
