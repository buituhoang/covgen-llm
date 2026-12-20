# Giao thức thực nghiệm

## Trước pilot

- Đọc hợp đồng sáu hàm và giới hạn schema: integer |x| <= 10^12, array <= 100 phần tử; boolean không phải integer.
- Kiểm tra ví dụ golden tính tay; oracle không import subject.
- Công bố nguồn gốc Manual do trợ lý hỗ trợ. Nhờ thành viên khác review trước khi dùng chính thức.
- Kiểm tra baseline test gốc pass trước mutation; không đổi expected output để che lỗi subject.

## P1–P4

P1 là bộ test cố định trong `data/manual.json`. Thời gian thiết kế chưa được ghi nhận đầy đủ, nên là null; không dùng thời gian load file làm thời gian con người thiết kế test.

P2 chọn đều một trong sáu hàm mỗi ứng viên. Items có 0–4 phần tử, price uniform integer −1..600000, quantity 0..101. Subtotal/amount uniform −1..2000000. Coupon, tier, region, category chọn đều các giá trị hợp lệ cộng một nhãn INVALID. Weight uniform 0..31. Refund: paid 0..2000000, returned −1..paid+1, days −1..45 và damaged boolean đều. Các biến được sinh bằng `random.Random(seed)`. Đây là uniform baseline, không tự bias vào ngưỡng sau khi xem kết quả; expected output do oracle độc lập cung cấp. Các ứng viên trùng vẫn được ghi nhận nhưng chỉ giữ một test trong bộ cuối.

P3 sinh tối đa 30 case từ source/spec bằng một lượt LLM. P4 dùng cùng phản hồi ban đầu P3 theo seed, sau đó tối đa 5 lượt bổ sung, mỗi lượt tối đa 30 case. Dừng ở 95% BC, hết lượt hoặc 2 lượt liên tiếp không cải thiện BC. Các con số này là cấu hình pilot mặc định; thay đổi phải dùng thư mục kết quả mới và khóa trước chính thức.

Sau pilot đầu chạm trần, [pilot v2](STUDY_V2.md) khai báo trước 6 case/lượt, hợp đồng không kèm worked examples, hai vòng bổ sung cố định. Đây là cấu hình mới ở thư mục riêng. `unguided` là đối chứng lặp không feedback: cùng bộ đầu, số lượt và giới hạn case với Guided `--fixed-rounds`; số token thực tế vẫn có thể khác. Formal v2 mới là bản nháp; người dùng đã xác nhận chưa review độc lập nên chỉ chạy pilot.

Giữ cùng model, phiên bản quan sát được và config giữa các vòng/lần chạy. Replication seed trong prompt chỉ là định danh; nó không đảm bảo kiểm soát ngẫu nhiên phía nhà cung cấp. API/web settings, temperature, token cap nếu không quan sát được phải ghi rõ không biết.

## Chất lượng đầu ra

Ghi riêng schema_error, oracle_mismatch, duplicate và accepted. Công cụ không sửa assertion LLM. Trường hợp sai oracle có thể do mô hình, đặc tả hoặc oracle, nên cần điều tra thủ công trước khi kết luận. Với phản hồi sai định dạng toàn bộ, giữ file gốc và ghi số lần sửa/chi phí vào sổ thực nghiệm; không coi đó là lượt sinh thành công miễn phí.

Nếu nhóm tự sửa phản hồi để trích JSON hoặc sửa lỗi định dạng, lưu cả bản gốc, bản nhập và thời gian can thiệp; không gọi quy trình đó là hoàn toàn tự động.

## Phép đo

- SC = covered executable lines / executable lines theo Coverage.py.
- BC = covered branches / total branches theo Coverage.py, không dùng con số combined coverage làm SC/BC.
- FC = số hàm mục tiêu có sự kiện gọi / 6; hàm gọi qua `calculate_total` cũng được tính.
- Num tests = số case pytest được chạy sau xác thực và dedup; lưu riêng số ứng viên và số bị loại.
- Final execution time = thời gian chạy pytest trên bộ cuối, có instrumentation; total execution time cộng các vòng. Không đánh đồng với thời gian người dùng chờ nhập phản hồi.
- Generation time = Random gồm sinh input và oracle; file LLM lấy latency được người chạy ghi nhận, API LLM đo thời gian HTTP bằng đồng hồ monotonic. Manual unknown nếu chưa ghi nhận đúng. So sánh phải giải thích khác biệt định nghĩa này.
- Chi phí không biết để null; không tự coi web miễn phí/token không quan sát được là 0 USD.
- Mutation score bảo thủ = killed / (valid mutants − equivalent đã xác nhận); mutant không phủ vẫn thuộc mẫu số. Timeout/error không phải kill.

Chỉ source subject được đo/mutation. Oracle, công cụ và test không nằm trong mẫu số coverage và không bị mutation.

## Chốt chính thức

Pilot ban đầu gồm 1 Manual + 3 Random × 100 ứng viên; chưa đủ trả lời RQ về LLM. Mục tiêu chính thức là 10 lần cho P2/P3/P4 nếu ngân sách cho phép. Không tạo nhiều bản sao P1 để giả tăng cỡ mẫu.

Khóa source/env bằng `freeze`, lưu cấu hình từng run trong manifest. Chọn model và tổng token/tiền sau pilot LLM; chưa có con số chi phí để cam kết trước. Cùng tập mutant và file review cho mọi phương pháp. Không gộp pilot với formal, khác source, khác config trong một phương pháp hay response `pipeline_test` vào bảng nghiên cứu.

P3/P4 cùng seed phải chia sẻ đúng phản hồi round-0. Phân tích chênh lệch theo cặp, báo trung bình/trung vị/độ lệch chuẩn và số lần quan sát thật. Không diễn giải 10 lần chạy thành chứng cứ khái quát cho mọi phần mềm.

## Ghi chép và hạn chế

Lưu toàn bộ thư mục artifact, phản hồi nguyên bản từ model, nhật ký các lần thử lỗi và cấu hình dịch vụ. File mode có thể audit prompt/cases nhưng không tự kiểm chứng được nguồn gốc model hoặc usage do người dùng nhập. Freeze source không chứng minh oracle đúng; cần review của nhóm.

API mode có raw response, request payload không chứa khóa và ledger các attempt. Cap số lượt dùng chung giữa P3/P4/seed; tính cả thất bại và không retry tự động. Estimated cost tách riêng cost_usd thực tế; không cộng các hàng phương pháp để tính hóa đơn vì P3/P4 chia sẻ lượt đầu. Xem `API_GUIDE.md` để cấu hình ngân sách và cache đúng.

Đối chứng chính P4–P3 có chênh lệch số lượt gọi. Nếu chưa làm đối chứng không-feedback cùng ngân sách, kết luận là lợi ích của quy trình lặp, chưa quy nguyên nhân riêng cho phản hồi nhánh.

## Phân tích thống kê

Paired LLM comparisons dùng bootstrap theo seed block và Wilcoxon hai phía theo sign permutations chính xác với average ties, bỏ zero (Wilcox). Direct–Random không ghép cặp theo số seed; dùng bootstrap độc lập và permutation nhãn. 10000 resample, RNG 2026, CI percentile 95%; p-value thô và Holm được lưu riêng trong `statistics.json`. Dưới hai mẫu/cặp không ước lượng CI/p-value. Pilot, mẫu nhỏ hoặc CI suy biến phải được diễn giải thận trọng. Chi tiết giả định tại [STUDY_V2.md](STUDY_V2.md).
