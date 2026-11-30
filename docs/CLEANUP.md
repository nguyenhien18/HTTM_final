# Rà soát và dọn dự án — 30/11/2026

Đã đối chiếu đường dẫn được dùng trong backend, frontend, script huấn luyện, notebook và test trước khi dọn. Mục tiêu là giữ bộ nguồn chạy/phát triển/tái lập đầy đủ, không chỉ giữ bản build khó sửa.

## Đã bỏ khỏi thư mục dự án

- `reports/`: nhiều bản Word và ảnh minh chứng của các phiên bản cũ, bao gồm file chưa commit; tất cả đã sao lưu trước khi xóa.
- Ảnh giao diện, biểu đồ xuất sẵn và hướng dẫn phiên bản cũ trong `docs/`. Giữ `ACCEPTANCE.md`, `DECISIONS.md`, `DEMO.md` và tài liệu này.
- Các ZIP nộp bài, bản giải nén kiểm tra và file sinh ra trong `submission/`; các ảnh render, nguồn tải cache, lần chạy thử trong `tmp/` được dọn tối đa theo quyền truy cập hiện tại.
- Checkpoint Jupyter và Python bytecode của mã nguồn; cache pytest được dọn tối đa theo quyền hiện tại.
- `data/knowledge.sqlite`: cache cũ, ứng dụng hiện dựng SQLite trong RAM từ bộ Cypher. Giữ `data/datasets.sqlite` vì notebook/huấn luyện vẫn sử dụng.
- `scripts/create_figures.py`, `create_submission_figures.py`, `write_release_notes.py`, `normalize_utf8.py`: công cụ xuất ảnh/báo cáo hoặc chuyển mã dùng cho bản cũ, không còn phục vụ luồng chạy hiện tại.
- `requirements-figures.txt`: gộp dependency vẽ biểu đồ cần cho notebook vào `requirements-notebooks.txt`; không làm mất khả năng chạy P1–P4.
- `MANIFEST_SHA256.json` của gói phát hành trước. Manifest được tạo lại khi chủ động chạy script đóng gói, không phải đầu vào ứng dụng.
- Báo cáo kiểm chứng root cũ: browser, Neo4j, runtime smoke, integration và XML test cũ. Giữ bằng chứng hiện tại trong `results/v3/`, cùng các split/metrics/history/prediction mà mô hình, giao diện, notebook và test còn dùng.

Khoảng **419 MiB** file truy cập được đã được dọn (số đo trước dọn; không tính dung lượng của những nhánh Windows không cho đọc).

## Sao lưu trước khi xóa

Bản sao lưu nằm ngoài repository:

`../DiaLearn_removed_files_20261130.zip`

ZIP có **111 tệp** báo cáo/tài liệu/công cụ/kết quả cũ, kèm `CLEANUP_MANIFEST.json` và SHA256 từng tệp. Đã đọc lại ZIP, kiểm CRC và hash trước khi xóa bản trong dự án. Không lưu môi trường, bí mật, model runtime, cache có thể tái tạo hay ZIP nộp bài lặp vào bản sao lưu này.

## Các phần giữ lại có chủ đích

`app/`, `frontend/`, `artifacts/`, `data/`, `scripts/`, `notebooks/`, `tests/`, `tools/`, `results/`, tài liệu hiện tại và các lệnh setup/run/verify. Giữ Docker Compose và config mẫu để còn chạy full hoặc trên máy khác.

Giữ nguyên `.venv/`, `node_modules/`, `.runtime-v2/`, `.env` và `.git/`: xóa các phần này sẽ làm máy hiện tại phải cài/tải lại dependency hoặc mất model/dịch vụ/Git. Chúng không thuộc gói mã nguồn và đã được ignore khi thích hợp. Notebook P2 đang chỉnh sửa được giữ nguyên tại chỗ.

## Giới hạn quyền Windows

Một số nhánh cũ trong `.pytest_cache/`, `submission/unpack_check_l87iim9v/` và `tmp/` vẫn báo **Access is denied**, kể cả khi chạy ngoài sandbox. Đã thử dọn riêng những thư mục sinh ra và sửa quyền kế thừa trong chính chúng; tài khoản hiện tại không có quyền sở hữu cần thiết. Không báo đã xóa sạch các nhánh này. Những file khác truy cập được trong ba thư mục đã được xóa từng file, không bỏ cả thư mục lớn chỉ vì một mục bị khóa.

Nếu muốn xóa nốt, dùng tài khoản Windows có quyền sở hữu/Administrator và chỉ xử lý đúng ba đường dẫn trên. Không cần làm bước đó để chạy ứng dụng. Khi test/đóng gói lại, `tmp/`, `submission/` hoặc cache có thể được tạo lại bình thường.

## Kiểm tra sau dọn

- `python -m pytest tests -q -p no:cacheprovider --basetemp=tmp/cleanup_verification_20261130`: **162 passed**, 0 failed; còn một cảnh báo deprecation TestClient/httpx.
- `npm.cmd test`: build React thành công và **15/15 test DOM** với server FastAPI thật đạt.
- `git diff --check`: không có lỗi whitespace.
- Không đổi dữ liệu huấn luyện, trọng số, Q-table, Cypher KB hoặc API trong lần dọn này.

Chạy: `run_local.bat` hoặc `run_full.bat`; mở `http://127.0.0.1:8000`.
