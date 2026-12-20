# Pilot API đầu tiên: GPT-6.1 Sol

Tài liệu này giữ số liệu và quyền gọi API của giai đoạn pilot đầu. Sau đó người dùng đã cấp ngân sách mới và có [pilot v2 hai seed kèm đối chứng](PILOT_V2_RESULTS.md); không gộp hai cấu hình/catalog thành một mẫu thực nghiệm.

Kết quả đo thật của một cặp seed 0, không phải thực nghiệm chính thức hay trung bình nhiều lần. Người dùng cho phép một yêu cầu API mới; P4 dùng lại phản hồi khởi đầu của P3. Lựa chọn BytePlus đã được sửa thành Seed 2.1 Turbo (`dola-seed-2-1-turbo-260628`); chưa gọi BytePlus.

## Đầu ra và chất lượng

| Chỉ số | P3 Direct | P4 Coverage-guided |
|---|---:|---:|
| Ứng viên | 30 | 30 |
| Hợp lệ và được chấp nhận | 30 | 30 |
| Sai schema / oracle / trùng | 0 / 0 / 0 | 0 / 0 / 0 |
| Statement coverage | 100% | 100% |
| Branch coverage | 100% | 100% |
| Function coverage | 100% | 100% |
| Mutant bị phát hiện | 82 / 93 | 82 / 93 |
| Mutation score bảo thủ | 88,17% | 88,17% |
| Lượt bổ sung theo feedback | — | 0 |

P4 dừng với `coverage_target` ngay sau bộ khởi đầu, vì BC=100% đã vượt ngưỡng 95%. Không diễn giải hai hàng trên là hai phản hồi LLM độc lập, và không tuyên bố P4 cải thiện coverage trong pilot này.

Mutation score dùng mẫu số 93 như các lần pilot trước, chưa loại mutant tương đương theo file review. Không có mutant invalid, not_covered, timeout hoặc execution_error trong kết quả P3. Còn 11 mutant sống; không mặc định tất cả là tương đương.

## Usage và ước tính chi phí

- Model yêu cầu và model trả về: `gpt-6.1-sol`.
- Giao thức OpenAI Responses, reasoning medium, cap output 16384, không gửi temperature.
- **Số yêu cầu API thực tế: 1.** Lần chạy P4 dùng cache chung seed 0.
- Latency HTTP: 47,3617 giây.
- Input: 2323 token, trong đó cached read 0, cache write 30 phút 2320, ordinary input 3.
- Output: 2903 token.
- Estimated cost: **0,034836 USD**, theo đơn giá đã lưu; `cost_usd` thực tế vẫn null.

Công thức estimate: `(3 × 2 + 2320 × 2,5 + 2903 × 10) / 1000000` USD. Đây không phải hóa đơn của nhà cung cấp. Không cộng hai hàng P3/P4 để tính tiền thực chi vì chúng dùng chung một yêu cầu.

## Artifact và tái lập

- `responses/gpt61/api-usage.json`: ledger yêu cầu thực tế.
- `responses/gpt61/seed-0/round-0.api-raw.json`: phản hồi gốc.
- `responses/gpt61/seed-0/round-0.json`: case và metadata chuẩn hóa.
- `artifacts/api-gpt61-check/direct/seed-0/result.json` và `guided/seed-0/result.json`: kết quả từng chiến lược.
- `artifacts/api-gpt61-check/analysis/comparison.md`: bảng sau khi các baseline cùng revision hoàn tất.

Chạy lại đúng lệnh trong `API_GUIDE.md` đọc cache/kết quả sẵn có. Không xóa ledger để gọi lại. Mã nguồn, oracle và phạm vi mutation không được sửa giữa các phương pháp. P1/P2 đã được chạy lại trên cùng revision adapter API; bảng pilot cũ không được gộp bằng cách sửa hash. Các bước CPU của pilot có chạy đồng thời, nên không dùng timing pilot này làm kết luận so sánh hiệu năng; formal cần kiểm soát tải hệ thống và đo lặp.

Bảng cùng revision có P1 n=1 (38 test, BC 100%, score bảo thủ 87,10%); P2 n=3 (trung bình 97,67 test, BC 85,71%, score 66,67%); P3/P4 mỗi phương pháp n=1 (30 test, BC 100%, score 88,17%). Chỉ chênh lệch trong pilot này, không chứng minh ưu thế tổng quát hay ý nghĩa thống kê.

## Bài học cho thiết kế chính thức

1. **Chạm trần coverage:** một lượt đã phủ hết nhánh, nên pilot hiện tại không phân biệt được tác dụng coverage feedback. Delta P4–P3 bằng 0 trong cấu hình này là kết quả trung thực.
2. **Coverage chưa thay mutation:** vẫn có mutant sống ở 100% SC/BC/FC. Ví dụ đổi `return 0` của thuế exempt thành `return 1` không bị phát hiện: đi qua mã trong một luồng tích hợp chưa chắc làm assertion cuối thay đổi.
3. **Cần pilot cấu hình khác trước formal:** có thể chốt ngân sách 10 case ban đầu thay vì 30, giữ hợp đồng/source/model cố định và công bố cấu hình trước khi chạy; hoặc mở rộng subject theo quy tắc nghiệp vụ độc lập. Không cắt bỏ các test đã sinh để tạo mức tăng giả và không chọn riêng seed xấu.
4. **Kiểm soát ngân sách:** nếu P4 được nhiều lượt/case hơn, mức tăng phản ánh cả quy trình lặp. Muốn kết luận riêng về feedback cần đối chứng không-feedback cùng ngân sách.
5. Chưa có dữ liệu nhiều seed/model để kết luận LLM luôn tốt hơn Random/Manual. P1 vẫn là bản trợ lý hỗ trợ, cần review của nhóm; formal và các RQ chưa hoàn tất.

Ở giai đoạn pilot đầu chỉ thực hiện một yêu cầu LLM được cho phép. Các yêu cầu thuộc ngân sách mới được ghi riêng trong tài liệu pilot v2.
