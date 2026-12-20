# Pilot v2: ngân sách nhỏ và đối chứng không feedback

Đây là pilot hai seed, không phải formal. Người dùng đã cấp tổng ngân sách tối đa 5 USD và xác nhận nhóm chưa review độc lập nên chỉ tiếp tục pilot. API model access và generation đã được kiểm tra thành công (HTTP 200); khóa sử dụng được ở thời điểm kiểm tra, chưa biết ngày hết hạn tương lai.

## Thiết kế trước khi sinh

Giữ nguyên subject/hợp đồng, dùng GPT-6.1 Sol reasoning medium, tối đa 8192 output token, tối đa 6 case mỗi lượt. `spec_mode=contract` loại worked examples khỏi prompt. Hai seed liên tiếp 0, 1, không chọn bỏ seed. Guided chạy đúng hai vòng bổ sung; đối chứng Unguided dùng cùng bộ đầu, cùng số vòng và giới hạn case. Unguided không nhận coverage hoặc chi tiết validation; vẫn nhận các case đã chấp nhận để tránh trùng. Xem [STUDY_V2.md](STUDY_V2.md) và các cấu hình trong `experiments/`.

Pilot coverage đầu tiên gồm sáu API request; sau khi xác nhận Direct không chạm trần, thêm bốn request không feedback cho đúng cả hai seed. Các phản hồi cũ được tái sử dụng, không sinh lại để chọn đầu ra tốt hơn. Hai giai đoạn dùng chung ledger. Đối chứng cân bằng số lượt/candidate cap, chưa cân bằng token thực tế.

## Coverage và chất lượng ứng viên

| Seed | Direct SC / BC % | Guided SC / BC % | Unguided SC / BC % | Test D / G / U |
|---|---|---|---|---|
| 0 | 71,05 / 57,14 | 94,74 / 92,86 | 88,16 / 83,93 | 6 / 18 / 18 |
| 1 | 72,37 / 58,93 | 93,42 / 91,07 | 88,16 / 83,93 | 6 / 18 / 18 |

FC đạt 100% ở cả sáu bộ cuối; total gọi nhiều hàm thành phần nên FC dễ bão hòa. Hai bộ đầu có 12 ứng viên; Guided thêm 24, Unguided thêm 24, tổng **60 ứng viên LLM duy nhất**, tất cả được chấp nhận. Không cộng P3/P4/Unguided thành 84 phản hồi độc lập vì ba phương pháp dùng chung 12 case đầu. Các bảng theo chiến lược vẫn tính lại bộ đầu khi báo số test của từng phương pháp.

BC Guided tăng 35,71 và 32,14 điểm phần trăm so với Direct. Guided vượt Unguided 8,93 và 7,14 điểm phần trăm. Đây là quan sát phù hợp với lợi ích feedback trong hai seed; không chứng minh ưu thế tổng quát. Các vòng kết thúc do `round_budget`, không phải dừng ở 95% target. Nhánh chưa phủ và nhánh phủ thêm từng vòng có trong `rounds.csv`.

BC Guided seed 0 qua ba vòng: 57,14 → 82,14 → 92,86%; seed 1: 58,93 → 80,36 → 91,07%. Đây là bộ test tích lũy được chạy lại thực tế sau từng vòng.

## Mutation và baseline cùng revision

Sau khi sinh, chạy lại toàn bộ case v2 qua **file mode từ cache**, không gọi thêm API, trên catalog mới 131 mutant. Không loại equivalent bằng file assistant review; mẫu số giữ nguyên cho mọi phương pháp. Manual chạy một bộ, Random chạy đủ seed 0–9 với 100 ứng viên/seed. Revision và catalog đã được so khớp trước khi ghép; bảng cuối tại [`results/pilot-v2-comparison/analysis/`](../results/pilot-v2-comparison/analysis/).

| Phương pháp | n bộ | Test trung bình | SC % | BC % | FC % | Mutation bảo thủ % |
|---|---:|---:|---:|---:|---:|---:|
| Manual draft | 1 | 38 | 100 | 100 | 100 | 90,08 |
| Random | 10 | 97,60 | 88,42 | 83,39 | 100 | 69,01 |
| Direct | 2 | 6 | 71,71 | 58,04 | 100 | 52,67 |
| Guided | 2 | 18 | 94,08 | 91,96 | 100 | 79,01 |
| Unguided | 2 | 18 | 88,16 | 83,93 | 100 | 80,15 |

Random kill theo seed 0–9: 89, 91, 97, 88, 95, 85, 82, 94, 83, 100 trên 131. Mutation score mean 69,01%, median 68,70%, sample stdev 4,64 điểm phần trăm. Các mutant not_covered vẫn nằm trong mẫu số. P1 kill 118/131, vẫn là bản trợ lý hỗ trợ chưa review và không có design time thật.

| Seed | Direct killed | Guided killed | Unguided killed | Guided − Direct | Guided − Unguided |
|---|---:|---:|---:|---:|---:|
| 0 | 69 | 105 | 105 | +36 | 0 |
| 1 | 69 | 102 | 105 | +33 | −3 |

Không có invalid, timeout hoặc execution_error trong 17 bộ của bảng cuối. Guided không mất mutant đã kill ở Direct. Tuy nhiên, Guided không có mutation score cao hơn Unguided dù BC cao hơn ở cả hai seed. Mean delta mutation Guided–Unguided là −1,15 điểm phần trăm, CI bootstrap [−2,29; 0], signed-rank p=1. Không diễn giải tăng coverage thành tăng khả năng phát hiện mọi lỗi.

Ví dụ truy vết: mutant `ae84a2bd75ff` đổi `discount = 0` ở coupon NONE thành 1. Direct seed 0 không phủ; Guided kill bằng `test_case_0007` (case thứ 8 trong final_suite), một đơn local 500000, NONE/regular, weight 30, exempt, expected 500000. Mutant làm subtotal sau giảm tụt dưới ngưỡng miễn phí nên assertion tích hợp phát hiện. Unguided seed 0 vẫn để mutant này sống dù tổng số kill cũng là 105; cùng score không đồng nghĩa cùng tập lỗi phát hiện. Bằng chứng trạng thái/killing_tests có trong JSON của từng mutant và case literal trong final_suite.

Direct v2 với 6 case có score thấp hơn trung bình Random 100 ứng viên 16,34 điểm phần trăm. Không được dùng chênh lệch +21,51 của pilot 30 case/catalog 93 để mô tả cấu hình mới. Ngân sách/miền sinh và oracle Random khác nhau phải được xét cùng kết quả.

## Thống kê pilot

Mean delta BC Guided–Direct là 33,93 điểm phần trăm, bootstrap CI percentile 95% [32,14; 35,71]. Mean delta BC Guided–Unguided là 8,04, CI [7,14; 8,93]. Cả hai signed-rank tests có p hai phía 0,5; Holm bằng 1 trong bảng coverage-stage. Mẫu chỉ có hai cặp, bootstrap chủ yếu lặp lại hai giá trị quan sát, không có cơ sở tuyên bố ý nghĩa thống kê dù CI không cắt 0. Bootstrap và Wilcoxon dùng giả định/phép đo khác nhau; không chọn kết quả thuận lợi hơn làm kết luận.

Bảng cuối có thêm phép so sánh Direct hai mẫu và Random 10 mẫu độc lập: p permutation thô khoảng 0,0165 nhưng Holm khoảng 0,1485 trên family chín phép kiểm định, nên không tuyên bố ý nghĩa ở ngưỡng 0,05. CI và p-value đầy đủ lưu trong `results/pilot-v2-comparison/analysis/statistics.json`; các mẫu LLM vẫn quá ít để suy rộng.

## Token, thời gian và chi phí

| Seed / phương pháp | Input token | Output token | Generation HTTP (s) | Estimate USD |
|---|---:|---:|---:|---:|
| 0 Direct | 1827 | 565 | 11,69 | 0,010216 |
| 0 Guided | 10927 | 2066 | 37,44 | 0,047973 |
| 0 Unguided | 6931 | 1709 | 33,86 | 0,034413 |
| 1 Direct | 1827 | 798 | 13,95 | 0,012546 |
| 1 Guided | 10728 | 2281 | 39,30 | 0,0496255 |
| 1 Unguided | 7003 | 2274 | 39,90 | 0,040243 |

Các hàng là chi phí quy trình đầy đủ, bao gồm bộ đầu. Tổng thực chi ước tính phải lấy từ **10 request duy nhất trong ledger: 0,1494925 USD**. Cộng health check 0,000072 USD thành **0,1495645 USD trong ngân sách mới 5 USD**; không cộng sáu hàng phía trên vì sẽ đếm bộ đầu ba lần. Hóa đơn thực tế chưa được đối chiếu, `cost_usd` giữ null. Pilot lịch sử một lượt 0,034836 USD được báo riêng.

Guided dùng nhiều input token hơn Unguided do feedback dài hơn. Cân bằng số lượt chưa cân bằng chi phí; cần xét mức tăng coverage cùng token/cost. Thời gian pytest/CPU chưa dùng kết luận hiệu năng vì các tác vụ pilot CPU có chạy đồng thời.

## Bằng chứng và phạm vi kết luận

Gói [`results/pilot-v2-ablation/`](../results/pilot-v2-ablation/) lưu giai đoạn coverage trước mutation (mutation null). Gói [`results/pilot-v2-comparison/`](../results/pilot-v2-comparison/) có bảng cuối đủ P1–P4 và Unguided, 10 Random seed và mutation cùng catalog. Cả hai chứa response chuẩn hóa, prompt, test, validation, history và bảng có thể tổng hợp lại offline. Giai đoạn mutation dùng lại cache qua file mode, không tạo thêm lượt LLM; timing execution có thể khác do chạy lại.

RQ1/RQ2 đã có feedback thực thi; RQ3 có bảng cùng catalog cho các phương pháp; RQ4 có đối chứng cùng số lượt/case và kết quả khác nhau giữa coverage với mutation. RQ5 vẫn cần đủ biến thiên; RQ6 mới có usage/cost estimate và hai mẫu LLM. Vẫn chưa có review độc lập, P1 tự thiết kế/timing thật hoặc formal 10 seed LLM. Không đổi nhãn pilot thành formal.
