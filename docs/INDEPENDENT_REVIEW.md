# Ghi nhận review độc lập

Đây là biểu mẫu để thành viên thực hiện review, chưa phải bằng chứng đã review. Không điền tên/ngày/thời gian giả hoặc sửa tác giả Git để tạo đóng góp không có thật. Thành viên commit phần mình thực hiện bằng tài khoản thật; commit count không tự chứng minh tính đúng đắn khoa học.

| Nội dung | Người review | Ngày ISO | Bằng chứng/phát hiện và cách xử lý |
|---|---|---|---|
| Hợp đồng/ma trận quyết định | Chưa thực hiện | — | Đối chiếu PDF và SUBJECT_SPEC.md |
| Oracle | Chưa thực hiện | — | Tính tay từ hợp đồng trước khi xem subject; kèm phép tính |
| P1 | Chưa thực hiện | — | Giữ nguồn gốc trợ lý hỗ trợ; nếu tự viết bộ mới thì lưu riêng |
| Equivalent mutant | Chưa thực hiện | — | Lập luận cho toàn miền hợp đồng, không chỉ vài input |
| Tái lập | Chưa thực hiện | — | Môi trường sạch, lệnh và hash artifact |

Người review cần kiểm tra ngưỡng ±1, lỗi ưu tiên khi có nhiều trường sai, thứ tự coupon/tier/thuế/shipping, rounding, đơn rỗng vẫn xác thực, refund ngày 30/31 và giới hạn amount. Tính kết quả từ công thức/hợp đồng trước khi so với mã nguồn; ghi cả bất đồng và quyết định sửa đặc tả/oracle/subject.

Khi hoàn tất P1, ghi `reviewed_by`, `reviewed_at`, `review_evidence` vào `data/manual_provenance.json`. `design_time_s` chỉ ghi thời gian thiết kế thật; không dùng thời gian review hay thời gian load file thay thế, không hồi tưởng rồi gán số chính xác. Nếu người review chỉ duyệt bộ cũ, vẫn giữ `origin: assistant_authored_manual_draft`.

Khi hoàn tất mutant review, cập nhật `experiments/mutation_review.json` với tên/ngày thực tế và lý do equivalent. Tạo lại catalog mới vì engine hiện đã mở rộng deletion; không dùng số 93 của pilot cũ làm mẫu số cho thực nghiệm mới. Mutant sống chưa xác định vẫn ở mẫu số bảo thủ. Fuzz subject khớp oracle chỉ là bằng chứng nhất quán giữa hai cài đặt, không thay việc kiểm tra hợp đồng độc lập.
