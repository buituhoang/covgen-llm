# Kịch bản trình diễn

## Chuẩn bị

Kiểm tra môi trường bằng pytest. Chọn một seed LLM thực tế đã lưu đủ prompt/response và xác định kết quả của nó. Không giả định chắc chắn coverage sẽ tăng; nếu P4 dừng ngay ở round-0, giải thích điều kiện dừng hoặc dùng seed khác có dữ liệu thực tế, công bố rõ tiêu chí chọn demo. Không loại test ban đầu để tạo mức cải thiện giả.

1. Mở `docs/SUBJECT_SPEC.md` và `src/covgen/subject.py`, giới thiệu 6 hàm và các ngưỡng.
2. Cho xem `data/manual.json`, nguồn gốc baseline và oracle tách riêng.
3. Chạy pilot baseline theo README hoặc mở báo cáo đã đo, giải thích đây là P1/P2.
4. Chạy Direct với một `--out` mới và thư mục response thật. Nếu chưa có response thì mở prompt/request và mô tả bước lấy phản hồi.
5. Mở `round-0/validation.json`: test nào được chấp nhận, test nào sai expected output hoặc trùng.
6. Mở `round-0/execution/htmlcov/index.html`, chỉ nhánh chưa phủ.
7. Chạy Guided cùng seed/response ban đầu, mở prompt có missing arcs và source context.
8. Lấy phản hồi bổ sung thực tế hoặc phát lại phản hồi đã ghi; nói rõ đang live hay replay.
9. Mở `history.json`, so sánh BC/SC qua vòng và điều kiện dừng.
10. Mở `mutation/mutation.json`, một mutant killed với killing_tests và một survived/equivalent đã phân tích.
11. Mở bảng comparison và biểu đồ, giải thích số lượng test, mutation, thời gian, chi phí.
12. Trình bày hạn chế: một subject, oracle, nguồn gốc Manual, ngân sách P4 và tính ngẫu nhiên.

Không có LLM thật thì chỉ demo được công cụ/baseline; không mô tả đó là nghiệm thu đầy đủ bài tập lớn. Kết quả kiểm thử nội bộ `pipeline_test` không thay cho kết quả nghiên cứu.

## Demo bằng pilot v2 đã lưu

Mở `results/pilot-v2-comparison/guided/seed-0/history.json`: BC qua ba vòng là 57,14 → 82,14 → 92,86%. Xem prompt vòng 1 và `rounds.csv` để đối chiếu missing arcs với nhánh phủ thêm. So với Unguided cùng seed: BC cuối 83,93%, cùng 18 case và ba lượt.

Mở mutant `ae84a2bd75ff` trong JSON mutation: Direct seed 0 not_covered, Guided killed bởi `test_case_0007`, Unguided survived. Đối chiếu case thứ 8 trong final_suite và điều kiện miễn phí shipping. Sau đó chỉ bảng số kill: Guided/Unguided seed 0 cùng 105, seed 1 là 102/105. Giải thích vì sao tăng coverage chưa đảm bảo score cao hơn; không chỉ trình diễn con số có lợi.

Tổng hợp lại offline bằng `covgen summarize --input results/pilot-v2-comparison --out artifacts/demo-review`. Nói rõ đây là replay artifact đo thật, không phải gọi model live hoặc thêm lượt sinh độc lập.
