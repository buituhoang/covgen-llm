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
