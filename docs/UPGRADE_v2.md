# DiaLearn MAS 2.0 — nội dung cần cập nhật khi viết báo cáo

Phiên bản mã 2.0 bổ sung công cụ Ollama cục bộ, embedding, đồ thị nguồn và vòng điều phối có điều kiện. Báo cáo Word cũ chưa được sửa trong giai đoạn nâng cấp mã.

## Ánh xạ yêu cầu

| Khối | Hiện thực | Minh chứng |
|---|---|---|
| Web/PDF → KB | 16 bản tóm lược được biên soạn từ NIDDK và WHO; giữ nguồn, vị trí và hash | `data/knowledge.json`, `data/knowledge_sources.json` |
| Neo4j | Document–MENTIONS–Entity; Document–SOURCED_FROM–Source; namespace riêng và đồng bộ giao dịch | `app/knowledge.py`, `data/knowledge_graph.cypher`, tab Kho tri thức |
| RAG | TF-IDF + graph + vector bge-m3; LLM soạn từ bằng chứng; Critic và sửa có giới hạn | `app/knowledge.py`, `app/workflow.py`, bằng chứng trong phản hồi |
| Dataset/Deep Learning | Hai MLP đầy đủ và một Masked MLP từ trọng số thật | `app/models.py`, `app/intake.py`, `artifacts/` |
| Agent | Supervisor, Safety, Data, Prediction, Retrieval, Policy, Intake, Answer, Critic, Verification | Trace REQUEST/INFORM/FAILURE; quá trình SSE |
| Hội thoại | QA, khảo sát và chế độ tổng hợp; hồ sơ tích lũy, hỏi lại, snapshot, số lượt | `app/sessions.py`, API phiên |
| RL | Q-table hỏi đáp và Q-table chọn câu khảo sát; không cập nhật trong lúc sử dụng | `app/policy.py`, `app/intake.py` |
| Demo | Nguồn, nội dung truy xuất, graph của lượt, provider, lượt sửa và agent đang chạy | `app/static/inspector.js`, `results/live_verification_v2.json` khi đã chạy kiểm chứng |

## Các quyết định phải mô tả đúng

- Các vai trò vẫn chạy trong một tiến trình; không trình bày là hệ phân tán.
- Kho tri thức được biên soạn thủ công. Không nói đã tự crawl/trích xuất PDF nếu chưa thực hiện một pipeline như vậy.
- Mặc định model cấu hình là qwen2.5:3b và bge-m3. Khi thiếu dịch vụ hoặc Critic không chấp nhận bản nháp, trả trích đoạn và ghi provider thực tế.
- Tối đa hai vòng truy xuất, hai lần sửa, 48 bản ghi trace mỗi luồng. Phiên dùng RAM, TTL 30 phút, tối đa 200 phiên; khóa theo phiên và chỉ commit khi thành công.
- Critic không bỏ các lỗi cố định khi LLM lỗi. Tuy vậy các phép kiểm này chưa chứng minh mọi thông tin đúng, đủ nguồn hoặc đúng chuyên môn.
- Điểm khảo sát không phải nguy cơ đã hiệu chuẩn; hồi quy không trả đường huyết. Không dùng số liệu của báo cáo tham khảo thay số liệu của DiaLearn.

## Kịch bản demo

1. Chạy `run_full.bat`, vào Kho tri thức xác nhận Neo4j, model và embedding.
2. Chọn K04, mở nguồn và vị trí; mở Neo4j Browser để xem quan hệ tương ứng.
3. Hỏi “HbA1c phản ánh bao lâu?”, mở Cách xử lý và bằng chứng: đường đi, đoạn được lấy, nguồn nội dung Neo4j, graph và kiểm tra bản nháp.
4. Hỏi “Tôi bị đái tháo đường cần ăn gì?” để kiểm tra từ đồng nghĩa; hỏi giá vàng có kèm từ tiểu đường để kiểm tra phạm vi.
5. Chọn Hội thoại tổng hợp, nhập “Tôi 45 tuổi, nam, không tiểu nhiều, có khát nhiều. Tôi muốn đánh giá khảo sát.” Trả lời các trường được hỏi, quan sát hồ sơ, dự đoán Masked MLP và thông tin có nguồn.
6. Hỏi tiếp HbA1c trong cùng phiên; dùng Đồng bộ phiên nếu mất kết nối. Kết thúc và xóa phiên.
7. Chạy khảo sát hỏi đủ và RL trên cùng mẫu công khai; giải thích số câu và trade-off bằng bảng thực nghiệm.

## Bằng chứng và giới hạn

Kiểm thử xác định dùng SQLite, LLM off: `results/verification_current.json`. Kiểm chứng dịch vụ thật tách riêng bằng `python scripts/verify_live.py --require-llm`: phải kiểm Neo4j, embedding và ít nhất một câu sinh bằng Ollama đã qua Critic. Không dùng số test giả lập để thay cho bước này.

Các hình/bảng cũ trong docs và báo cáo 1.1 là lịch sử; ảnh phiên bản 2.0 nằm trong `docs/ui_v2/` nếu đã chụp. Docker Compose là phương án bổ sung, chưa được đồng nhất với kết quả chạy portable trên máy này.

Số liệu mô hình và RL không thay đổi do nâng giao diện/điều phối. Chạy lại đánh giá truy xuất và audit sẽ tạo số liệu mới; khi đưa vào báo cáo phải ghi phiên bản, tập câu hỏi và giới hạn. Bộ câu hỏi hiện có được tác giả biên soạn cùng KB nên chưa phải benchmark độc lập.
