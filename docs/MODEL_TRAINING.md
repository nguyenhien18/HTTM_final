# Huấn luyện bộ demo ngày 30/11/2026

Bộ `retraining_20261130` đã được huấn luyện và đặt trong `artifacts/`; FastAPI dùng trực tiếp các NPZ này. Khởi động lại server sau khi cập nhật để nạp trọng số mới. Không cần train khi mở demo.

## Dữ liệu và cách chọn

- Sylhet: loại dòng trùng trước khi chia, còn 250 hồ sơ người trưởng thành; split gốc 175 train / 37 validation / 38 test. Không nhân bản hồ sơ qua các tập. Diabetes hồi quy: 309/66/67.
- Giữ nguyên dữ liệu, chỉ số split và hash dữ liệu. Scaler và thang đích hồi quy fit trên train; mỗi fold CV fit scaler riêng. Bốn fold nằm hoàn toàn trong train.
- Thử tám cấu hình MLP cho mỗi bài toán đầy đủ. Phân loại chọn bằng balanced accuracy OOF; hồi quy chọn RMSE OOF, sau đó phải cải thiện validation so với bộ cũ.
- MLP đơn không qua ràng buộc recall validation. Thử ensemble với năm seed cố định 42/11/22/33/44 và bốn cấu hình cố định. Cấu hình được chọn từ OOF: Adam, alpha 0,01, learning rate 0,001, 150 epoch mỗi mạng; suy luận lấy trung bình năm sigmoid.
- Ngưỡng OOF của ensemble vẫn không qua ràng buộc recall. Giữ nguyên trọng số và cấu hình, chọn lại ngưỡng trên validation trong khoảng 0,1–0,9, bước 0,025: tối đa balanced accuracy với recall giảm không quá 0,10 so với bản cũ. Ngưỡng cuối **0,2**. Đây là ngưỡng phân lớp của đồ án, không phải ngưỡng lâm sàng.
- Masked MLP: 16 giá trị chuẩn hóa có mask + 16 cờ đã biết, kiến trúc 32–32–16–1; 24 mask/hồ sơ train. So ba cấu hình; checkpoint theo AUC validation, ngưỡng theo trung bình balanced accuracy của nhóm 2/4/6/8 trường khảo sát. Chọn alpha 0,1, lr 0,001, checkpoint epoch 18, ngưỡng 0,625.
- Hồi quy: MLP 10–32–16–1, L-BFGS, alpha 10, tối đa 600 vòng. Cảnh báo đạt giới hạn vòng lặp vẫn được giữ trong log; không tuyên bố đã hội tụ tối ưu. Ensemble dùng ngân sách epoch cố định, không dùng cảnh báo hết epoch như chứng nhận hội tụ.
- Q-table khảo sát được học lại 40.000 episode từ nhãn train và Masked MLP mới. Confidence band chọn bằng validation của luồng thu tuổi trước; test chỉ dùng báo cáo sau khi cố định lựa chọn.

Các bước phát triển đã có nhiều lần xem cùng test, gồm lần đánh giá MLP đơn rồi thử ensemble/ngưỡng validation. Dù lựa chọn dựa trên train/validation, **test này đã lộ trong lịch sử dự án**, nên kết quả chỉ là benchmark phát triển trên split cũ. Không xem đó là test độc lập, không cam kết accuracy khi dùng thực tế. Cần tập ngoài mới để xác nhận khả năng khái quát.

## Kết quả và đánh đổi

Phân loại đủ 16 biến, cùng 38 hồ sơ (26 Positive, 12 Negative):

| Chỉ số | Bộ cũ | Bộ đang phục vụ |
|---|---:|---:|
| Accuracy | 81,58% | 81,58% |
| Balanced accuracy | 73,08% | 77,56% |
| Recall Positive | 96,15% | 88,46% |
| Specificity Negative | 50,00% | 66,67% |
| F1 | 87,72% | 86,79% |
| AUC | 0,9327 | 0,9391 |
| Log loss (thấp tốt hơn) | 0,3416 | 0,3888 |
| Brier (thấp tốt hơn) | 0,0943 | 0,0980 |
| Confusion [[TN, FP], [FN, TP]] | [[6, 6], [1, 25]] | [[8, 4], [3, 23]] |

Như vậy giảm hai dương tính giả nhưng tăng hai âm tính giả. Không gọi bộ mới là cải thiện toàn diện; accuracy Random Forest gốc vẫn cao hơn (89,47%). Điểm chưa hiệu chuẩn thành xác suất nguy cơ cá nhân, không dùng để loại trừ bệnh.

| Hồi quy, 67 hồ sơ | Bộ cũ | Bộ mới |
|---|---:|---:|
| MAE | 48,94 | 44,89 |
| RMSE | 59,94 | 54,77 |
| R² | 0,3671 | 0,4716 |

RMSE giảm khoảng 8,63%; Ridge trên cùng split có RMSE 56,55. Đây là dự đoán chỉ số tiến triển định lượng sau một năm, không phải đường huyết.

Masked MLP qua cổng validation, nhưng balanced accuracy test trung bình các nhóm mask giảm nhẹ **81,70% → 81,22%**. Luồng chat thu tuổi trước cũng có đánh đổi: RL balanced accuracy **90,06% → 87,82%**, reward **0,6849 → 0,6882**, số câu **4,97 → 5,63**; confidence hiện tại dùng 3,39 câu với balanced accuracy 85,90%. Các mô hình này được nhận theo tiêu chí validation đã ghi, không lựa chọn lại sau khi nhìn test. Dữ liệu nhỏ nên không suy rộng các chênh lệch vài hồ sơ thành kết luận thống kê.

## Tệp cần dùng

- `artifacts/{classifier,regressor,masked_classifier}.{npz,json}` và hai `intake_*.npy`: trọng số đang chạy; metadata có cấu hình và phiên bản.
- `artifacts/release.json`: SHA-256 của trọng số và số liệu đang phục vụ.
- `results/current_model_metrics.json`, `results/current_intake_metrics.json`, `results/v3/chat_metrics.json`: số liệu giao diện hiện tại.
- `results/retraining_20261130/`: protocol, kết quả CV/validation, lựa chọn bị loại, test predictions và bằng chứng xuất mô hình. Classifier cuối xem `ensemble/serving_evaluation.json`; classifier trong `evaluation.json` là MLP đơn đã bị loại.
- `results/retraining_20261130/before/`: bộ trước huấn luyện để đối chiếu/khôi phục. `results/model_metrics.json`, `intake_metrics.json`, các history/predictions gốc và notebook P1/P3 mô tả thí nghiệm lịch sử, không phải bộ phục vụ mới.

API `/api/metrics` trả số liệu hiện tại trong `model_metrics`/`intake_metrics`; số cũ nằm ở `historical_*`. Trang Thực nghiệm ghi rõ mô hình và bộ lịch sử.

## Tái lập và kiểm tra

Chạy từ thư mục gốc bằng PowerShell:

```powershell
.\.venv\Scripts\python.exe -B -X utf8 scripts\reproduce_training.py
.\.venv\Scripts\python.exe -B -X utf8 scripts\verify_v3.py
```

Lệnh đầu dựng workspace mới trong `tmp/`, phục hồi bản trước từ backup rồi chạy đúng bốn bước `retrain_demo.py`, `train_classifier_ensemble.py`, `confirm_validation_threshold.py`, `promote_retrained.py`. So sánh toàn bộ tensor và Q-table với bộ đang phục vụ ở sai số tuyệt đối 1e-10; không thay trọng số production. Báo cáo ở `results/retraining_20261130/reproducibility.json`. Đây là kiểm tra tái lập, không tạo bằng chứng đánh giá độc lập mới. Không xóa thư mục release để thử thêm seed/ngưỡng tìm điểm test cao.

Lệnh hai build React, chạy kiểm thử Python/DOM, kiểm tra mô hình, các luồng chat, truy xuất, audit và hash release. Kiểm thử so toàn bộ 38 dự đoán classifier và 67 dự đoán regressor với bản xuất từ huấn luyện, đồng thời chặn trọng số ensemble hỏng.

`train_models.py` và `train_intake.py` gốc được bảo vệ khi release mới đang hoạt động để tránh ghi đè nhầm. Tái lập nghiên cứu notebook gốc qua `tools/verify_notebooks.py` trong workspace cách ly. Không chạy cell huấn luyện trực tiếp tại production.

Demo: dừng server cũ bằng Ctrl+C, chạy `run_local.bat`, mở http://127.0.0.1:8000 và tạo phiên mới. Giao diện Thực nghiệm phải ghi `retraining_20261130`, ensemble 5 mạng và ngưỡng 0,2. Khi cần khôi phục, sao chép tám file trong `before/artifacts/` về `artifacts/`, bỏ `artifacts/release.json` và hai `results/current_*metrics.json`, chạy lại `scripts/evaluate_chat_v3.py` rồi khởi động lại server.

## Kiểm chứng đã thực hiện

Local verification PASS: 166 test Python, 15 test DOM, build React và kiểm tra hash release; 60/60 tình huống phát triển. Full verification PASS 13 hạng mục với Neo4j/Ollama thật và HTTP/SSE. Tái lập huấn luyện PASS, toàn bộ tensor và Q-table khớp trong sai số 1e-10. P1–P4 tái lập nghiên cứu gốc thành công trong workspace riêng. Kiểm tra trực quan trình duyệt thật vẫn có phạm vi NOT_RUN như ACCEPTANCE.md; không thay thế bằng DOM test.
