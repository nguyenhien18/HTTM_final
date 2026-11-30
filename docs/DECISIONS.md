# Quyết định triển khai DiaLearn 3.0

Ngày 30/11/2026. Base commit `a0969222d62efbe88c333b15bf7dab70f676aa11`; thay đổi bàn giao trong working tree, không commit/push/deploy tự động.

## Cập nhật theo yêu cầu train lại

Yêu cầu huấn luyện lại tiếp theo thay thế quy tắc giữ trọng số của giai đoạn nâng cấp giao diện bên dưới. Đã huấn luyện ensemble classifier, regressor, Masked MLP và Q-table khảo sát; không đổi dữ liệu/split/KB. Quy trình, đánh đổi, backup và cách tái lập ở [MODEL_TRAINING.md](MODEL_TRAINING.md). Release có SHA-256 riêng, số liệu hiện tại tách khỏi lịch sử. Chọn theo train/validation; test đã lộ được ghi đúng phạm vi benchmark phát triển. Không nâng accuracy bằng sửa nhãn, lọc các ca sai hoặc thử seed theo test.

Đã tái lập độc lập các bước huấn luyện trong workspace tạm và so toàn bộ tensor/Q-table với bản đang phục vụ (sai số tối đa cho phép 1e-10); không thay artifact production. Notebook P1–P4 vẫn tái lập nghiên cứu gốc trong vùng cách ly. Lệnh train gốc được chặn khi release mới đang hoạt động để tránh trộn số liệu và trọng số khác phiên bản.

## Giữ kiến trúc và artifact

Giữ FastAPI, Neo4j/SQLite, Ollama, ba mạng và hai Q-table. Giao diện v3.1 chuyển sang React theo yêu cầu mới; bản v3.0 trước đó dùng JS thuần. Nguồn phục vụ vẫn là tám Cypher có manifest; không thay dữ liệu huấn luyện, split, threshold, trọng số hay nguồn để làm đẹp số liệu. Kiểm chứng dùng Git blob (có xét chuẩn hóa LF/CRLF của checkout Windows) và SHA256 tệp thực. Mọi kết quả mới ghi riêng ở `results/v3/`.

## Giao diện React v3.1

React 19.3.1 và React DOM được bundle bằng esbuild 0.28.2, không dùng CDN hoặc framework giao diện. Nguồn trong `frontend/src/`, output trong `app/static/`. Giữ FastAPI và cách chạy local/full hiện có; không cần server Node riêng khi sử dụng bản build.

Component tách theo bốn màn hình và các thành phần dùng chung: nguồn/trích dẫn, bảng, mô hình, đồ thị, trường nhập liệu. Không dựng HTML bằng `innerHTML`. Dữ liệu phản hồi được React escape; state điều khiển biểu mẫu, xác nhận và trạng thái bận. Các màn hình giữ state khi chuyển tab; hồ sơ vẫn chỉ giữ RAM phía server và browser chỉ lưu ID phiên. Mất SSE giữ bản nháp, khóa gửi tiếp đến khi đồng bộ, không tự gửi lại một lượt đã commit.

Thiết kế dùng nền trắng/xám, đường viền nhẹ, một màu nhấn xanh trầm, không gradient/ảnh trang trí/animation. Khung chat và hồ sơ tách rõ; thiết lập kỹ thuật/đồ thị/trace gói trong disclosure. Bỏ dropdown chỉ có một lựa chọn ở biểu mẫu dự đoán.

Đã bỏ các file giao diện cũ `app/static/app.js`, `conversation.js`, `inspector.js`, `intake_compare.js`, `style.css`; chức năng đã được chuyển sang component React. Bỏ `tools/update_notebook_v3.py`, công cụ chuyển đổi dùng một lần đã hoàn thành, và bốn log rỗng `syntax_*.log` kiểm tra những script đã bỏ (thay bằng kiểm tra bundle). Không xóa dữ liệu, trọng số, notebook, báo cáo chưa commit hoặc bằng chứng thực nghiệm của người dùng. Giữ `frontend/index.html` làm nguồn và `app/static/index.html` làm output vì người sử dụng Python cần bản chạy sẵn.

MAS tiếp tục là Coordinator tập trung cùng tiến trình. QA Q-learning có 8 trạng thái/3 hành động và reward theo luật kỹ thuật; không gọi đây là bằng chứng ưu thế điều trị. Chính sách khảo sát 2.048 trạng thái/9 hành động được giữ nguyên trọng số.

## Phân tách module

- `sessions.py` chỉ quản lý dữ liệu phiên, TTL, registry và khóa/giao dịch.
- `profile.py` trích dữ kiện bảo thủ theo mệnh đề/chủ thể, lưu chứng cứ và xử lý thay đổi.
- `dialogue.py` nhận diện nhiều hành động ưu tiên, nối chủ đề và tóm tắt trích xuất từ nội dung đã trả lời có nguồn.
- `conversation.py` thực hiện trạng thái khảo sát, trả lời hỏi xen, xác nhận và suy luận.
- `workflow.py` giữ ngân sách agent, truy xuất, soạn và kiểm chứng. HTTP không tự suy đoán ý định từ chuỗi câu trả lời.

Không thêm LLM trích hồ sơ vì cần hành vi xác định khi offline và vì dữ kiện nhạy cảm mơ hồ không nên được đoán. Câu hỏi, giả định, câu trích dẫn và thông tin người thân được loại khỏi hồ sơ bản thân; mâu thuẫn/giảm cân chủ đích/quá khứ được đề xuất chờ xác nhận. Quy tắc tiếng Việt vẫn có giới hạn; chưa phải bộ hiểu ngôn ngữ tổng quát.

## Trạng thái, xác nhận và phiên bản

Trạng thái khảo sát: `not_started`, `asking`, `paused`, `awaiting_confirmation`, `completed`, `cancelled`, cùng kết thúc `insufficient`/`unsupported`. Ghi nhận dữ kiện không tự bắt đầu khảo sát. Hỏi xen vẫn commit một lượt chat, giữ câu khảo sát chờ. “Chưa biết” đưa trường vào danh sách bỏ qua, không đưa 0 vào mạng và không hỏi lặp vô hạn.

Dữ kiện tường minh được xác nhận ở cấp trường; hồ sơ tổng hợp còn phải xác nhận trước khi công bố kết quả. `profile_version`, `confirmed_version`, `input_profile_version` phân biệt dữ liệu hiện tại với dữ liệu đã dùng. Thay đổi thật sự làm kết quả trước `valid=false`, kể cả thông báo trong lịch sử UI. Không hứa rằng sửa một triệu chứng làm score luôn tăng/giảm.

Thu tuổi trước để kiểm tra miền 18–100. Khai báo thai kỳ chặn dự đoán và không bị xóa chỉ vì sửa tuổi. Dự đoán đầy đủ dùng classifier; thiếu biến dùng Masked MLP với mask. Truyền `used_features` và giá trị thực cho phần kiến thức, không yêu cầu LLM giải thích đóng góp đặc trưng chưa được tính toán.

## Benchmark mới và lịch sử

`IntakeAgent.run()` và `compare()` giữ nguyên đường chạy lịch sử v2, gồm mẫu #70 và #177. Luồng chat dùng `run_available()`: tuổi trước, loại trường bỏ qua khỏi hành động hợp lệ. Thay đổi thứ tự có thể làm chất lượng tăng hoặc giảm; không dùng bảng cũ chứng minh luồng mới.

`evaluate_chat_v3.py` dùng cùng 38 hàng test, cùng profile rỗng và cùng cách tính chi phí cho RL/fixed/confidence, tính cả câu tuổi. Không train lại/chọn chính sách theo test. Xác nhận hồ sơ là bước thao tác, không tính thành câu thu thập dữ kiện. Bỏ qua unknown chưa được đại diện trong benchmark tất-cả-giá-trị-đã-biết này; được kiểm tra bằng test hành vi riêng.

Bộ bổ sung 60 ca do Codex tạo, tách khỏi regression. Lần đầu 59/60; D22 bộc lộ lỗi câu hỏi tiếp có thuật ngữ liên quan nhưng mất chủ đề. Sau sửa, thêm regression và chạy lại 60/60. Giữ `development_eval_initial.json`; các lần sau gắn `reuse_after_initial=true`. Không gọi bộ đã dùng lại là đánh giá độc lập, không suy độ chính xác y khoa từ Hit@3 hoặc audit.

## RAG và giới hạn bằng chứng

Không mặc định hybrid tốt nhất. So TF-IDF, KG và hybrid trên cùng câu hỏi. Nhận diện `ăn [thực phẩm] được không` như dinh dưỡng. Khi chưa có thẻ nói riêng về món đó, trả nguyên tắc chung có nguồn và nêu rõ giới hạn; không bịa kết luận cho thực phẩm cụ thể.

Viết lại truy vấn phải bảo toàn số, phủ định, chủ thể, bệnh/tên xét nghiệm được bảo vệ và chủ đề; bản không hợp lệ bị bỏ. Đầu ra Ollama được kiểm schema tại ranh giới tool, kiểm kiểu từng câu tại Answer. Critic kiểm ID, số theo nguồn được trích, liều/chẩn đoán cá nhân, chủ đề và grounding bằng LLM khi có. Việc kiểm chứng này có giới hạn; cùng một model làm judge không tạo đánh giá y khoa độc lập. Fallback trích đoạn cũng được kiểm trước khi dùng.

## Dịch vụ, quyền riêng tư và giao dịch

SQLite cache dựng trong RAM theo từng store để test/khởi động không viết lại `data/knowledge.sqlite`. Neo4j không truy cập được có cảnh báo và chuyển local; KB Cypher hỏng là mất năng lực rõ ràng, không dùng JSON thay nguồn. Thiếu/hỏng mô hình tắt dự đoán tương ứng; không làm mất hỏi đáp.

`full` ở health là trạng thái sẵn sàng của ba dịch vụ. `execution_mode` của phản hồi dựa trên retriever/content/generation thực sự dùng; fallback không được gắn nhãn full. Hệ thống giới hạn tám stream đồng thời, semaphore model, timeout và số vòng xử lý.

Phiên RAM TTL 30 phút/200 phiên; registry khóa ngắn, lời gọi model giữ khóa riêng theo phiên. Copy-on-write commit hồ sơ, kết quả và history cùng nhau. `turn` bảo vệ gửi lặp; disconnect kiểm tra ở ranh giới agent, client đồng bộ GET trước retry. Không lưu hồ sơ vào file/DB/log vận hành. ID phiên là bearer capability trong ứng dụng localhost, chưa có quản trị tài khoản/đa worker.

Browser storage chỉ chứa danh sách ID và ID đang chọn; transcript lấy lại từ server. Tệp tóm tắt chỉ xuất khi bấm tải. Source notebook P2 được bảo toàn. Theo yêu cầu dọn dự án tiếp theo, báo cáo đang sửa và tài liệu cũ được sao lưu có kiểm hash trong ZIP ở thư mục cha trước khi bỏ khỏi repository. Notebook verifier mặc định không write-back.

## Giới hạn kiểm chứng

Full HTTP/SSE, Neo4j/Ollama/embedding và nhập lại Cypher đã chạy thật trong môi trường này. Test lỗi endpoint không truy cập được được gắn nhãn fault injection; không khẳng định đã tắt dịch vụ thật trong các ca đó. Docker/máy mới chưa được dựng lại. Host trình duyệt CUA không khả dụng, nên chưa xác nhận trực quan 390/1440 px hoặc thao tác bàn phím trên browser thật; DOM chỉ kiểm hành vi. Xem trạng thái cụ thể trong `ACCEPTANCE.md`.
