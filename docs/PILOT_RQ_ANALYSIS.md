# Phân tích pilot theo RQ1–RQ6

Phân tích artifact đo thật trong `artifacts/api-gpt61-check`, gồm một Manual draft, ba Random và một cặp Direct/Guided seed 0 trên cùng revision. Đây là quan sát pilot; chưa đủ thực nghiệm chính thức hoặc review độc lập để kết luận tổng quát. P3/P4 dùng chung một phản hồi API.

## Bảng đối chiếu

| Phương pháp | Số bộ test | Ứng viên/bộ | Test cuối trung bình | SC % | BC % | FC % | Mutation bảo thủ % |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 Manual draft | 1 | 38 | 38 | 100 | 100 | 100 | 87,10 |
| P2 Random | 3 | 100 | 97,67 | 89,91 | 85,71 | 100 | 66,67 |
| P3 Direct | 1 | 30 | 30 | 100 | 100 | 100 | 88,17 |
| P4 Coverage-guided | 1 | 30 | 30 | 100 | 100 | 100 | 88,17 |

Các phần trăm là trung bình theo phương pháp; mutation cùng mẫu số 93, chưa loại equivalent. P1 có nguồn gốc trợ lý hỗ trợ. Random dùng oracle tham chiếu, nên accepted không thể được hiểu là Random tự suy ra expected output đúng.

## RQ1: Coverage của Direct

Seed 0 đạt 100% SC/BC/FC với 30/30 ứng viên được chấp nhận; không có schema_error, oracle_mismatch hoặc duplicate. Đây là một quan sát, chưa ước lượng được độ biến thiên giữa các lần sinh LLM. Không suy ra độ đúng tuyệt đối của oracle từ việc test pass.

## RQ2: Mức tăng Guided so với Direct

Chênh lệch theo cặp SC và BC đều bằng 0 điểm phần trăm. P4 dừng `coverage_target` ở round 0, không có lượt bổ sung. Không thể đánh giá chất lượng phản hồi nhánh từ mẫu đã đạt trần coverage này. Không loại bớt test Direct sau khi xem kết quả để tạo mức tăng giả.

## RQ3: Mutation của LLM và Random

P3/P4 kill 82/93 mutant. Random seed 0/1/2 lần lượt kill 59/60/67; score trung bình 66,67%, trung vị 64,52%, độ lệch chuẩn mẫu 4,69 điểm phần trăm. Mỗi seed Random có một mutant not_covered vẫn được tính trong mẫu số. P1 kill 81/93.

LLM có score cao hơn trung bình Random 21,51 điểm phần trăm trong pilot này. Cỡ mẫu và ngân sách khác nhau không cho phép khẳng định LLM luôn tốt hơn. Còn 11 mutant sống ở P3 dù coverage đạt 100%; đây là lý do cần đánh giá assertion và mutation cùng coverage.

## RQ4: Đóng góp của feedback

ID mutant được P4 phát hiện thêm và ID mutant bị mất so với P3 đều là danh sách rỗng. Không có vòng feedback được thực thi, nên không có bằng chứng về nhánh hay mutant mới do feedback. `rounds.csv` ghi nhánh phủ thêm bởi bộ tích lũy qua từng vòng; trường này để trống ở vòng khởi tạo. Mutation chỉ được đo trên bộ cuối, không cung cấp diễn biến mutant theo từng vòng hay quy nguyên nhân cho từng test bổ sung.

## RQ5: Số test và chất lượng

Random có 96/100/97 test cuối ở ba seed; 7/300 ứng viên là duplicate (2,33%), không có schema/oracle rejection. Dù nhiều test hơn, Random có coverage/mutation thấp hơn Direct trong mẫu này. Số test đơn thuần chưa mô tả được chất lượng lựa chọn input và assertion. Sáu hàng kết quả có một cặp P3/P4 phụ thuộc nhau, nên không coi là sáu quan sát độc lập để suy ra tương quan hay nhân quả.

## RQ6: Thời gian và chi phí

Lượt API duy nhất mất 47,3617 giây HTTP, dùng 2323 input và 2903 output token, chi phí ước tính 0,034836 USD; chi phí thực tế chưa đối chiếu hóa đơn và giữ null. P4 tái dùng phản hồi khởi đầu, nên không cộng hai hàng P3/P4 thành hai yêu cầu hoặc gấp đôi tiền. Thời gian thiết kế P1 chưa biết. Timing chạy pytest của pilot chưa kiểm soát tải hệ thống; chưa dùng để kết luận phương pháp nhanh hơn hay hiệu quả chi phí hơn.

## Tái lập phân tích và việc còn thiếu

Không cần API để chạy:

```bash
.venv/bin/python -m covgen.cli summarize --input artifacts/api-gpt61-check --out artifacts/api-gpt61-check/analysis-rq
```

`runs.csv` chứa số test/ứng viên/vòng, coverage/mutation, timing, token/cost; `validation.csv` chứa số lượng/tỷ lệ quyết định; `rounds.csv` chứa coverage và missing arcs từng vòng; `mutants.csv` chứa trạng thái/killing tests. `summary.json` chứa mean/median/stdev, số giá trị biết được, delta và mutant theo cặp. Revision đo gốc được giữ nguyên, hash mã phân tích ghi riêng trong `analysis_sha256`. Artifact được gitignore và cần đóng gói riêng khi nộp.

Cần nhóm review oracle/P1/mutant; chọn ngân sách/cấu hình trước pilot mới để xử lý trần coverage; freeze rồi chạy lặp chính thức. Muốn tách tác dụng feedback cần đối chứng cùng ngân sách. Không thay quan sát pilot bằng kết luận formal hoặc tự ghi người review chưa thực hiện.
