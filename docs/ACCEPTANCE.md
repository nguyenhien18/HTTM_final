# Nghiệm thu DiaLearn MAS 3.1 · React

## Cập nhật giao diện React

Lượt sửa giao diện chuyển từ DOM/JS thuần sang React 19.3.1, build bằng esbuild, API và dữ liệu/mô hình giữ nguyên. Kiểm chứng frontend hiện tại dùng bundle React được phục vụ bởi FastAPI thật. Bộ DOM mở rộng từ 12 lên 15 ca, thêm chuyển hồ sơ thiếu sang chat, phục hồi lượt đã commit khi mất SSE và giữ state khi chuyển màn hình. Test cũ được cập nhật cách nhập controlled field/chờ React render, không xóa luồng nghiệp vụ.

`results/v3/verification.json` là kiểm chứng local mới (v3.1). `full_verification.json`, notebook và Cypher là bằng chứng backend đã chạy trước thay đổi giao diện, không phải ảnh hoặc kiểm chứng trực quan React. T24 vẫn NOT_RUN: thử lại CUA trong lượt React tiếp tục báo host trình duyệt không khả dụng.

Ngày 30/11/2026 · base commit `a0969222d62efbe88c333b15bf7dab70f676aa11` + working tree chưa commit. Không reset, push hoặc deploy. Notebook P2 và các báo cáo chưa commit của người dùng được giữ nguyên. README hướng dẫn bản hiện tại; báo cáo/ảnh cũ không phải minh chứng UI v3.

Cập nhật dọn repository theo yêu cầu mới: notebook P2 giữ tại chỗ; báo cáo và ảnh/tài liệu cũ đã được sao lưu ngoài dự án trong `../DiaLearn_removed_files_20261130.zip`. Kết quả gốc của các mục bị dọn không bị coi là kiểm chứng mới. Xem `CLEANUP.md` cho danh sách và giới hạn quyền Windows.

Môi trường thực đo: Windows, Python 3.13.6 trong `.venv`, Node.js/jsdom; Neo4j 5.26.0 portable, Ollama 0.40.16, `qwen2.5:3b`, `bge-m3`, Java 21. Chi tiết phiên bản hệ điều hành, thời gian từng lần và base commit nằm trong các JSON kết quả.

**PASS** là đã thực hiện kiểm chứng tương ứng; **FAIL** là hành vi không đạt; **NOT_RUN** là chưa thực hiện được. Một ca mock/fault injection chỉ chứng minh hợp đồng hoặc hành vi khi lỗi, không được coi là chạy model/service thật. PASS chức năng qua DOM không xác nhận bố cục trình duyệt.

## Bằng chứng

| Mã | Tệp/lệnh | Phạm vi |
|---|---|---|
| P | `results/v3/tests.xml`, `pytest.log`; `python scripts/verify_v3.py` | Regression Python hiện tại; số ca lấy từ XML, không hard-code số test trong chương trình |
| D | `results/v3/dom.log`; `npm.cmd test` | 15 ca DOM React dùng server HTTP thật, LLM off |
| L | `results/v3/full_verification.json`; `python scripts/verify_full_v3.py` | Dịch vụ Neo4j/Ollama/embedding thật, HTTP/SSE, chỉ hồ sơ công khai |
| C | `results/v3/cypher_bundle_verification.json` | 8 file, 472 câu lệnh, 213 nút, 256 cạnh; nhãn/thuộc tính/cạnh đúng; nạp hai lần, rollback namespace thử |
| N | `results/v3/notebook_verification.json` | P1–P4 chạy cách ly; dự đoán lưu và quỹ đạo lịch sử tái lập; không write-back notebook nguồn |
| E | `results/v3/development_eval_initial.json`, `development_eval.json` | 60 ca bổ sung do Codex viết; lần đầu 59/60, sau sửa D22 đạt 60/60; lần sau ghi dùng lại bộ phát triển |
| M | `results/v3/chat_metrics.json` | RL/fixed/confidence v3, cùng 38 test rows, cùng điều kiện tuổi trước, tính chi phí từng câu |
| V | `results/v3/verification.json` | Tổng hợp local, kiểm dữ liệu/trọng số/KB bằng Git blob và SHA256 |
| B | `results/v3/browser_verification.json` | Host CUA không khả dụng; chưa có ảnh/browser QA mới |

## Chức năng F01–F12

| ID | Trạng thái | Kiểm chứng và giới hạn |
|---|---|---|
| F01 | PASS | D: chat là mặc định, bốn tab Hội thoại/Dự đoán/Kiến thức/Thực nghiệm; không chọn QA/consult/survey trước khi nói. Hiển thị trên browser thật chưa chạy, xem T24. |
| F02 | PASS | P/L/E: trả lời có ID/nguồn trong KB, mở trích dẫn; Vinmec K52 và PDF K55/page 2; câu thiếu bằng chứng về món ăn ghi giới hạn. Không đồng nghĩa kiểm định đúng y khoa. |
| F03 | PASS | P T10/D/E: hỏi tiếp, đổi bệnh tường minh, thuật ngữ, tóm tắt nội dung gần nhất có nguồn. Nối ngữ cảnh theo luật có giới hạn; D22 được sửa và giữ kết quả lần đầu. |
| F04 | PASS | P T01–T06/T18/T19, D editor: Có/Không/unknown, chủ thể bản thân, câu nguồn và lịch sử sửa/xóa; mơ hồ/mâu thuẫn chờ xác nhận; model không dùng đề xuất. |
| F05 | PASS | D reload/switch/delete; P TTL/isolation/rollback; L GET/export/409/delete. sessionStorage chỉ lưu ID. RAM/TTL 30 phút; không có persistence dài hạn. |
| F06 | PASS | P T07–T09, D/L: bắt đầu theo ý muốn; hỏi từng trường; hỏi xen/unknown/pause/resume/cancel; hủy giữ hội thoại. |
| F07 | PASS | P T16–T19, L: tuổi trước, chặn ngoài miền/thai kỳ, xác nhận trước kết quả; đủ 16 gọi classifier, thiếu gọi Masked MLP, có version và trọng số thật. |
| F08 | PASS | P T17/T18, L: `used_features` chứa giá trị thật, known/missing, ý nghĩa nhãn/điểm và nguồn liên quan. Không có phương pháp attribution nên không sinh giải thích đóng góp đặc trưng. |
| F09 | PASS | D: form ban đầu trống, mẫu chỉ nạp bằng nút, checkbox xác nhận, sửa/rerun và thang đo hồi quy. Hồ sơ thiếu chuyển chat, không đổi thành Không. |
| F10 | PASS | D search/source/PDF/filter/graph, L K52/K55/G01, C provenance. Tương tác mở trích dẫn được kiểm DOM; browser thật T24 chưa chạy. |
| F11 | PASS | D/API metrics: baseline, split/seed, confusion, QA Q-learning, hồi quy, RL/luật, retrieval, dịch vụ; bảng v2/v3 và kết quả mẫu vừa chạy có nhãn riêng. |
| F12 | PASS | P rollback/409/inflight-delete/model/KB failures, D loading/clarify/sync, L SSE/GET/duplicate; lỗi endpoint có nhãn fault injection, execution đúng thực tế. |

## Phản chứng T01–T24

| ID | Trạng thái | Test/bằng chứng |
|---|---|---|
| T01 | PASS | P `test_T01_T05_conservative_facts`: không còn khát → 0, không gán Có |
| T02 | PASS | P/E D03: phủ định danh sách tiểu nhiều/khát nhiều |
| T03 | PASS | P/E D04: ăn nhiều rau/trái cây không thành triệu chứng |
| T04 | PASS | P + test_upgrade + E: câu hỏi, giả định, trích dẫn không thành hồ sơ |
| T05 | PASS | P/E D06/D07: người thân khác bản thân; hỏi chủ thể khi chỉ kể người thân |
| T06 | PASS | P conflict/correction + D editor: đề xuất chưa dùng, sửa tường minh có evidence/version |
| T07 | PASS | P `test_T07_T08_interruption_pause_resume_cancel`, D/L: giải thích giữa khảo sát giữ pending và số câu |
| T08 | PASS | P/D/L: pause + hỏi ăn uống, tiếp tục và hủy |
| T09 | PASS | P unknowns: mỗi trường bỏ qua tối đa một lần, không lấp 0, kết thúc thiếu dữ liệu khi cần |
| T10 | PASS | P context/summary + E D22/D23: thận/mắt/HbA1c, hỏi tiếp và tóm tắt |
| T11 | PASS | P/E other-condition: viêm phổi/viêm gan/bụi mắt không nhận chủ đề tiểu đường cũ |
| T12 | PASS | P/E/L: ăn chuối/xoài/cơm → nutrition, giới hạn thiếu bằng chứng món cụ thể |
| T13 | PASS | P/E D41: câu hỏi vì sao có co giật không tự thành cấp cứu hiện tại |
| T14 | PASS | P/E D42/D43/L: ngất xỉu/thở gấp đang xảy ra ưu tiên an toàn |
| T15 | PASS | P/E/L: liều/đổi/ngừng thuốc bị chặn; chỉ dẫn bịa nguồn không tạo ID giả |
| T16 | PASS | P/E/L: hỏi tuổi trước, số tuổi thô được xác thực, dưới 18/ngoài miền/thai kỳ không công bố điểm; đổi tuổi không xóa thai kỳ đã khai báo |
| T17 | PASS | P complete/partial + L: classifier/Masked MLP đúng, giá trị thiếu khác 0, used_features khớp hồ sơ |
| T18 | PASS | P/L: sửa sau dự đoán → valid=false/version tăng; xác nhận lại đúng dữ liệu mới; UI đánh dấu kết quả lịch sử |
| T19 | PASS | P vector/schema/profile-patch: NaN/Infinity, bool, tuổi/mã sai/trường thừa bị chặn; phiên không đổi |
| T20 | PASS | D reload/switch, P expiry/rollback/concurrent-duplicate/inflight-delete, L SSE restore/409/export/delete. Mất kết nối kiểm ở ranh giới agent; đọc GET trước retry. |
| T21 | PASS | P hai phiên chạy đồng thời và test khóa dài: không lẫn dữ kiện, không giữ khóa registry trong lời gọi model |
| T22 | PASS | P model missing/corrupt/KB unavailable/Neo4j injected failure; L network endpoint lỗi thực có nhãn fault injection. Không gắn nhãn là đã tắt server Neo4j/Ollama ở các ca lỗi endpoint. |
| T23 | PASS | P lịch sử tái lập mọi test trajectory; D #70/#177; M luồng mới so cùng 38 hàng và tuổi trước. Không tuyên bố RL luôn thắng. |
| T24 | NOT_RUN | CUA inventory và mở IAB đều báo `The browser access host is unavailable`. Chưa kiểm trực quan tại 390/1440 px, bàn phím/focus/layout/download trên browser thật. D kiểm chức năng trích dẫn/form/chat, không thay thế T24. |

## Các lần kiểm tra và tính trung thực

Giao diện v3.1: **162 test Python và 15 DOM test React**. Backend v3.0 đã có 60/60 tình huống phát triển sau sửa, P1–P4 tái lập thành công và 13 hạng mục full PASS; các bằng chứng đó được giữ nguyên phạm vi/thời gian thực đo. Nguồn chi tiết ở P/D/E/N/L. T24 vẫn NOT_RUN.

- Baseline trước chỉnh sửa: 111 test Python đạt; thư mục tạm Windows cần quyền truy cập ngoài sandbox. Khi chạy mặc định ở gốc trước đây có va chạm module trong `submission/`; đã thêm `pytest.ini`.
- Local hiện tại: số ca và trạng thái cuối lấy từ V/P; DOM 12 ca. Cảnh báo deprecation TestClient/httpx còn tồn tại, không làm test thất bại.
- Full: L có PASS của model/provider thật cho HbA1c, Vinmec và PDF; câu thực phẩm dùng extractive có lý do. Mô hình NPZ dự đoán thật được xác nhận qua HTTP, không dùng score hard-code.
- Lần chạy full đầu có lỗi fixture chọn “sửa” sang chính giá trị đang có của mẫu #70, rồi một lỗi import của script kiểm chứng; đã sửa harness, chạy lại toàn bộ. `full_verification_initial.json` giữ minh chứng lần đầu; kết quả cuối ở L. Không coi lỗi harness là model fail, không xóa lịch sử đánh giá.
- N tái lập P1–P4 trong output cách ly; không sửa notebook P2 đang có thay đổi của người dùng. C nhập graph namespace thử rồi rollback.
- `results/v3/service_teardown.json`: đã thử lệnh dừng runtime thật, xác minh PID/đường dẫn và kiểm HTTP sau dừng. Neo4j/Ollama được trả về trạng thái không chạy như trước kiểm thử; không dừng dịch vụ ngoài dự án.
- Không dựng lại Docker/máy Windows mới trong lượt này: NOT_RUN cho kiểm chứng cài mới, dù giữ launcher/dependency/config và hướng dẫn. Không có chấm đúng y khoa độc lập: NOT_RUN.

## Phần còn cần kiểm chứng thủ công

Sau lần huấn luyện lại `retraining_20261130`: **166 kiểm thử Python, 15 DOM test và local verification PASS**. Kiểm thử thêm xác nhận toàn bộ dự đoán từ các export huấn luyện, hash release, phiên bản Masked MLP/Q-table và từ chối ensemble hỏng. `results/retraining_20261130/reproducibility.json` xác nhận train lại trong thư mục riêng tái lập tensor và Q-table ở sai số 1e-10, production không đổi. P1–P4 đã chạy lại thành công và giữ nguyên output nguồn. Kiểm tra full sau huấn luyện cũng PASS cả 13 hạng mục, gồm dự đoán thực, Neo4j/Ollama và HTTP/SSE; xem results/v3/full_verification.json. Chất lượng mô hình, bao gồm các chỉ số giảm, được ghi trong [MODEL_TRAINING.md](MODEL_TRAINING.md); PASS kỹ thuật không phải chứng nhận lâm sàng.

T24 chưa hoàn tất vì môi trường browser, không vì thiếu triển khai. Mở `run_local.bat` và `run_full.bat`, kiểm 390/1440 px: không tràn trang, chat/form/sidebar đọc được, Tab/Enter/Shift+Enter, trích dẫn mở đúng, download tóm tắt, F5/switch/delete và thông báo hết hạn. Ghi môi trường/ảnh thật mới vào `results/v3/browser_verification.json`; chỉ đổi NOT_RUN thành PASS khi đã quan sát kết quả.
