# Kiểm chứng DiaLearn MAS 2.3

- 87 kiểm thử Python đạt, với một cảnh báo về API cũ của TestClient.
- 9 kiểm thử DOM đạt, bao gồm đổi hồ sơ mẫu để chạy lại hai chiến lược và bấm trích dẫn để xem trích đoạn gốc cùng tóm lược tiếng Việt.
- Chạy lại các chuỗi khảo sát của ba chiến lược (thứ tự cố định, dừng theo độ tin cậy và RL) trên toàn bộ 38 hồ sơ tập kiểm tra. Thứ tự câu hỏi, điểm và nhãn dự đoán khớp với số liệu đã lưu.
- Audit phát triển: luồng đầy đủ đạt 22/22 tình huống. Đây là bộ kiểm do tác giả xây dựng, chưa phải đánh giá độc lập.
- Kiểm tra HTTP/SSE thật với Neo4j 5.26.0, Ollama 0.40.16, qwen2.5:3b và bge-m3 đã đạt.
- Đã kiểm tra đọc nội dung từ Neo4j, vector index, sinh trả lời thật, đồng bộ KB và giữ namespace khác, hội thoại bổ sung dữ liệu, lượt trùng và xóa phiên.
- Tái nhập file Cypher trong một giao dịch thử rồi rollback. Có đủ 55 tài liệu và 256 cạnh, gồm 7 quan hệ chuyên ngành và 9 cạnh nối bằng chứng.
- Truy vấn đồ thị cho câu hỏi về võng mạc đi qua G01 và lấy thẻ K33 từ Neo4j. Chạy câu hỏi đó bằng TF-IDF cho danh sách đường đi chuyên ngành rỗng, đúng với phương pháp truy xuất đã chọn.
- Đối chiếu 11 trích đoạn nguyên văn với mục web hoặc trang PDF bằng pipeline nhập nguồn. Câu trả lời có thể mở trích đoạn ngay trong giao diện.
- Edge headless kiểm tra trực tiếp với Neo4j/Ollama ở 390×844 và 1440×844. Bấm `[K33]` mở đúng bằng chứng, mục đường đi hiện G01. Hai đoạn xếp dọc trên điện thoại và nằm cạnh nhau trên máy tính. Trang không bị tràn ngang và không ghi lỗi JavaScript trong hai lượt kiểm tra.
- Mục So sánh khảo sát chạy trên Edge ở 390×844 và 1440×844. Mẫu #70 cho kết quả RL 5 câu và luật 8 câu. Mẫu #177 cho kết quả RL 8 câu và luật 4 câu. Hai kết quả xếp dọc trên màn hình nhỏ và nằm cạnh nhau trên màn hình lớn. Cả hai kích thước đều kiểm tra được việc mở và xóa phiên theo luật trong Hội thoại.

Bằng chứng nằm trong `results/verification_current.json` và `results/live_verification_v2.json`. Chạy lại bằng `scripts/verify_submission.py` và `scripts/verify_live.py --require-llm`.

Các thẻ tiếng Việt được biên soạn từ đoạn nguồn đã chọn. Kiểm ID và đánh giá bằng LLM đo hành vi kỹ thuật. Lần xác nhận hiện tại dùng dịch vụ portable trên Windows.
