# Bằng chứng thực nghiệm để review

`pilot-v1/` là dữ liệu đo thật lịch sử (engine 93 mutant), được sao chép theo allowlist từ artifact cục bộ. Đã giữ revision đo gốc, không thay hash để làm dữ liệu tương thích với source mới. Phản hồi P3/P4 cùng seed là một lượt LLM chung, không phải hai lần sinh độc lập.

`pilot-v2-ablation/` lưu hai seed D/G/U sau giai đoạn coverage, mutation chưa đo. `pilot-v2-comparison/` lưu đánh giá từ cache có mutation/catalog 131 và các baseline cùng revision: một Manual draft, 10 Random seed, hai seed Direct/Guided/Unguided. Đây là dữ liệu pilot, không có lượt sinh LLM mới từ bước đọc cache. `pilot-v2-budget.json` tổng hợp các request duy nhất và estimate; `api-healthcheck.json` ghi phép thử kết nối, không chứa khóa.

Mỗi gói có `evidence_manifest.json` ghi checksum các tệp đo được sao chép. Thư mục `analysis/` được tổng hợp bằng mã hiện tại; hash mã phân tích và thống kê được ghi riêng trong summary. Có thể chạy lại:

```bash
.venv/bin/python -m covgen.cli summarize --input results/pilot-v1 --out artifacts/reviewer-pilot-v1
```

Gói bao gồm normalized response, prompt, test cuối, validation, lịch sử, execution/coverage JSON và mutation summary nếu đã đo. Không gồm API credentials, raw provider response, ledger thanh toán, HTML hoặc toàn bộ log/source từng mutant. Vì vậy gói đủ để tính lại các bảng từ kết quả đo, không chứng minh nguồn gốc nhà cung cấp và không thay một archive thực nghiệm đầy đủ. Artifact/raw gốc vẫn cần lưu riêng cho việc nộp và audit sâu.

Các tệp `test_generated.py` là bằng chứng lịch sử, không thuộc test suite công cụ. Chạy `pytest` với cấu hình `testpaths = tests` như README; không xem các test đo lường là kiểm thử hồi quy của engine.
