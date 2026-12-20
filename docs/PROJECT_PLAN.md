# Kế hoạch bài tập lớn: CovGen-LLM

## 1. Bối cảnh và mục tiêu

- Căn cứ: `Dinh_huong_1_LLM_based_Test_Generation.pdf` trong thư mục gốc.
- Thời hạn người học cung cấp: 3 tuần; bài nhóm, một người thực hiện phần lớn công việc ban đầu.
- Hiện trạng khi lập kế hoạch: chưa có mã nguồn triển khai.
- Mô hình LLM và ngân sách chưa được chốt. Thiết kế không phụ thuộc nhà cung cấp.
- Các con số về số lần chạy, số vòng và ngưỡng dưới đây là đề xuất của nhóm, không phải yêu cầu cứng của đề.

Tên đề tài đề xuất: **Sinh kiểm thử đơn vị bằng LLM có phản hồi nhánh chưa bao phủ: đánh giá thực nghiệm trên chương trình tính giá đơn hàng**.

Mục tiêu là xây dựng công cụ chạy được và nghiên cứu có đối chứng, đo cả độ bao phủ lẫn khả năng phát hiện lỗi. Không giả định Coverage-guided luôn tốt hơn Direct hoặc Random.

## 2. Phạm vi cố định cho ba tuần

### Bắt buộc hoàn thành

1. Tổng quan ít nhất 5 công trình liên quan, ưu tiên trong 5 năm gần đây; xác minh thông tin xuất bản.
2. Một chương trình Python chạy được, khoảng 6 hàm nghiệp vụ; đặc tả đầu vào, đầu ra và ngoại lệ đầy đủ.
3. P1 Manual, P2 Random, P3 Direct LLM và P4 Coverage-guided LLM.
4. Statement, branch và function coverage; phân tích nhánh còn thiếu.
5. Mutation testing trên cùng tập mutant cho mọi phương pháp.
6. Đo số test, thời gian sinh, thời gian chạy, token và chi phí nếu có.
7. Chạy lặp các phương pháp ngẫu nhiên, lưu dữ liệu thô và cấu hình.
8. Script chạy lại, báo cáo khoa học sáu chương, bảng kết quả và demo.

### Chỉ làm nếu phần bắt buộc đã ổn định

- Đối chứng bổ sung sinh nhiều vòng nhưng không có phản hồi coverage, với ngân sách tương đương P4.
- Chương trình đối tượng thứ hai để kiểm tra khả năng khái quát.
- Chọn bộ test nhỏ hơn theo mức đóng góp coverage và mutation.

Không đưa UI web, nhiều nhà cung cấp LLM, search-based testing hoặc mutation-guided generation vào phạm vi ban đầu.

## 3. Chương trình đối tượng đề xuất

Chọn miền tính giá đơn hàng, dùng số nguyên biểu diễn đơn vị tiền để tránh nhập nhằng làm tròn số thực. Chưa triển khai trước khi viết hợp đồng hàm và bảng quyết định.

| Hàm dự kiến | Tình huống cần kiểm thử |
|---|---|
| `calculate_subtotal(items)` | Giỏ rỗng, nhiều mặt hàng, giá/số lượng không hợp lệ, vòng lặp |
| `apply_discount(subtotal, coupon, customer_tier)` | Mã hợp lệ/không hợp lệ, điều kiện tối thiểu, giới hạn giảm giá |
| `calculate_shipping(subtotal, region, weight)` | Ngưỡng miễn phí, vùng giao hàng, khối lượng, đầu vào lỗi |
| `calculate_tax(amount, category)` | Loại thuế, miễn thuế, quy tắc làm tròn |
| `calculate_total(order)` | Kết hợp các quy tắc, thứ tự giảm giá/thuế/phí, lỗi lan truyền |
| `calculate_refund(order, returned_items)` | Hoàn toàn phần/một phần, hàng trả không hợp lệ, giới hạn hoàn |

Quy tắc phải đủ tự nhiên để tạo nhánh có ý nghĩa; không thêm điều kiện giả chỉ để tăng độ khó. Chuẩn hóa kiểu dữ liệu, miền giá trị, thứ tự áp dụng và ngoại lệ. Nếu tích hợp hoàn tiền làm đặc tả quá lớn, thay bằng một hàm nghiệp vụ độc lập đơn giản hơn trước khi khóa chương trình.

Chỉ đo coverage trên các hàm của chương trình đối tượng. Không tính mã công cụ, oracle, script và test vào mẫu số.

## 4. Oracle và tính hợp lệ của test

- Viết đặc tả và bộ ví dụ chuẩn trước khi chạy LLM.
- Xây oracle từ đặc tả/bảng quyết định, tách khỏi mã chương trình đối tượng; người khác trong nhóm kiểm tra độc lập nếu có thể.
- Không dùng kết quả chạy chương trình đối tượng làm đáp án đúng một cách mặc định.
- Không dùng oracle đang bị mutation để chấm kết quả. Mutation chỉ áp dụng lên chương trình đối tượng.
- P1 được thiết kế trước khi xem test của P3/P4 và được khóa trước thực nghiệm chính thức.
- Kiểm tra độ đúng của expected output do LLM cung cấp. Test có bất đồng oracle phải được lưu và phân loại; điều tra nguyên nhân từ test, đặc tả, oracle hay chương trình.
- Phát hiện lỗi thật ở chương trình phải sửa và chạy lại các phương pháp trên phiên bản đã khóa; không sửa riêng để lợi cho một phương pháp.

Đầu ra LLM dự kiến là JSON có schema cố định: hàm mục tiêu, input, expected output hoặc expected exception, mục tiêu kiểm thử, nhánh nhắm tới. Renderer chuyển dữ liệu sang pytest. Phạm vi nghiên cứu vì vậy là test cho các API nghiệp vụ và kiểu dữ liệu đã đặc tả, không phải sinh mã pytest tùy ý cho mọi chương trình.

Tách hai góc nhìn khi so sánh:

1. Chất lượng test nguyên bản: tỷ lệ hợp lệ, đúng oracle, chạy được; sai expected output phải thể hiện trong thống kê.
2. Hiệu quả bộ test được chấp nhận: coverage và mutation trên bộ test qua cùng quy trình xác thực.

Nếu bổ sung phép đo dùng oracle chung để đánh giá riêng chất lượng lựa chọn đầu vào, phải báo cáo riêng, không thay thế âm thầm assertion do LLM sinh.

Random dùng miền đầu vào được công bố và oracle độc lập. Ghi rõ Random cũng được hỗ trợ oracle này; phân tích đó là một điều kiện thực nghiệm, không mặc định mọi kỹ thuật sinh test đều tự giải được bài toán oracle.

## 5. Kiến trúc công cụ

```text
Subject source + specification + experiment config
                       |
          P1 / P2 / P3 / P4 generators
                       |
        schema validation + oracle validation
                       |
             deterministic pytest renderer
                       |
              isolated test execution
                       |
           coverage + execution artifacts
                       |
          missing branch feedback for P4
                       |
           repeat within declared budget
                       |
       final suite -> mutation -> aggregation
```

Các thành phần dự kiến:

- `subject`: mã nguồn chương trình đối tượng.
- `oracle`: hợp đồng, bảng quyết định và bộ kiểm tra độc lập.
- `generators`: manual loader, random, direct, coverage-guided.
- `llm`: giao diện adapter, giới hạn ngân sách, lưu request/response, hỗ trợ phát lại dữ liệu đã lưu.
- `validation`: schema, oracle, thống kê test bị loại, loại bản sao thực sự.
- `runner`: dựng pytest, chạy bằng tiến trình riêng, timeout, thu thập báo cáo.
- `metrics`: coverage, function calls, mutation, thời gian và chi phí.
- `experiments`: cấu hình, seed, vòng lặp, dữ liệu mỗi lần chạy.
- `analysis`: tổng hợp bảng CSV, đồ thị và dữ liệu cho báo cáo.

Stack dự kiến: Python, pytest, Coverage.py và mutmut. Cần chạy thử khả năng tương thích trước khi khóa phiên bản. Nếu mutation tool không đáp ứng điều kiện thời gian/tái lập, dùng tập mutant được tạo và rà soát với script nhỏ; công bố rõ cách tạo, operator và hạn chế.

Coverage.py dùng chế độ branch để lấy dữ liệu statement/branch. Function coverage phải có cách đo được kiểm chứng, ví dụ ghi nhận sự kiện gọi hàm trong danh sách hàm mục tiêu; không suy ra một hàm đã được gọi chỉ vì dòng `def` chạy khi import. Báo cáo rõ quy ước statement theo công cụ, không khẳng định đếm mọi câu lệnh AST riêng biệt.

Nguồn công cụ đã kiểm tra khi lập kế hoạch:
- https://docs.pytest.org/en/stable/example/parametrize.html
- https://coverage.readthedocs.io/en/latest/commands/cmd_run.html
- https://mutmut.readthedocs.io/en/latest/index.html

## 6. Thiết kế P1–P4 và vòng phản hồi

| Phương pháp | Cách thực hiện | Điều kiện kiểm soát |
|---|---|---|
| P1 Manual | Viết test từ đặc tả, điều kiện biên, bảng quyết định | Khóa bộ test trước khi xem đầu ra LLM; ghi thời gian tạo thực tế |
| P2 Random | Sinh input theo miền giá trị và seed đã định | Công bố phân phối, tỷ lệ input lỗi, số lượng ứng viên và cơ chế oracle |
| P3 Direct | Sinh test từ mã nguồn + đặc tả với prompt cố định | Cùng model/config như P4; lưu đầu ra nguyên bản |
| P4 Coverage-guided | Bắt đầu từ bộ P3 cùng lần chạy, bổ sung test theo nhánh thiếu | Tính cả chi phí tạo bộ ban đầu; lưu dữ liệu từng vòng |

Phản hồi P4 gồm hàm, nhánh chưa phủ, đoạn mã liên quan, điều kiện và tóm tắt kết quả vòng trước. Nhắm nhánh được cung cấp không đồng nghĩa đã phủ; phải xác nhận bằng chạy test.

Giá trị khởi đầu cho pilot: tối đa 5 vòng bổ sung, dừng nếu đạt 95% branch coverage, hết ngân sách hoặc 2 vòng liên tiếp không tăng coverage. Đây là tham số thử; chốt sau pilot, trước thực nghiệm chính thức. Luôn đo lại sau vòng bổ sung cuối cùng.

Để tránh kết luận quá mức: P4 có nhiều lượt gọi hơn P3. So sánh cơ bản cho biết lợi ích của cả quy trình lặp. Muốn quy tác dụng riêng cho feedback, cần đối chứng ngân sách tương đương không nhận feedback; nếu không đủ thời gian, nêu rõ giới hạn này.

## 7. Kế hoạch thực nghiệm

### Pilot và khóa cấu hình

Chạy thử 2–3 lần để kiểm tra định dạng đầu ra, chi phí token, runtime và mutation. Dữ liệu pilot không gộp vào kết quả chính thức. Chốt model/version khả dụng, cấu hình, prompt, ngân sách, mã nguồn và tập mutant sau pilot.

### Thực nghiệm chính thức

- Mục tiêu ban đầu: 10 lần chạy cho P2, P3 và P4, điều chỉnh theo chi phí pilot trước khi khóa cấu hình.
- Ghép cặp P3/P4 bằng bộ test ban đầu chung trong mỗi lần chạy. Đây là lựa chọn thiết kế cần công bố.
- P1 là một bộ test cố định; không giả lập 10 lần thiết kế độc lập. Có thể đo lặp runtime với cùng bộ test.
- Công bố số lần chạy thực tế và trung bình, trung vị, độ lệch chuẩn; tính chênh lệch coverage/mutation theo cặp P3–P4. Với mẫu nhỏ, không khẳng định ý nghĩa thống kê khi chưa đủ căn cứ.
- Cùng mã nguồn, môi trường, phạm vi đo, oracle, tập mutant và quy ước timeout.
- Loại dữ liệu coverage/caching cũ giữa các phương pháp để tránh lẫn kết quả.
- Đếm số trường hợp test thực thi sau parameterization; tách số ứng viên, số test hợp lệ, số test cuối cùng và số test trùng.

### Mutation

- Khóa tập mutant trước thực nghiệm chính thức; mọi bộ test được đánh giá trên cùng tập này.
- Rà soát mutant còn sống; loại tương đương chỉ khi có giải thích. Trường hợp chưa xác định phải được ghi riêng và công bố quy ước tính score.
- Ghi nhận riêng killed, survived, not covered, invalid, timeout và equivalent theo khả năng công cụ.
- Không loại mutant không được thực thi chỉ để tăng mutation score; không mặc định timeout là phát hiện lỗi nếu chưa có quy tắc và kiểm tra.
- Chạy mutation trên bộ test cuối mỗi lần chạy; chưa cần chạy ở mọi vòng P4 để giảm tải.

### Dữ liệu cần lưu

`run_id`, phương pháp, seed, source hash, cấu hình/model, prompt và response, số vòng, input/test, lý do loại test, statement/branch/function coverage, nhánh còn thiếu, mutation states, số test, generation time, execution time, validation/repair time, token và chi phí.

Chi phí P4 bao gồm bộ ban đầu, vòng bổ sung và các lượt sửa. Nếu không có đơn giá/token usage đáng tin cậy, ghi không xác định và báo lượng token/lượt gọi có thể đo được; không tự giả định chi phí bằng 0. Replay giúp tái lập việc phân tích, không chứng minh gọi mới LLM sẽ sinh lại cùng kết quả.

## 8. Lịch ba tuần và điều kiện hoàn thành

| Ngày | Công việc chính | Kết quả để chuyển bước |
|---|---|---|
| 1–2 | Chốt câu hỏi nghiên cứu, đặc tả, môi trường, bảng tài liệu liên quan | Hợp đồng hàm, phạm vi, định nghĩa phép đo rõ ràng |
| 3–4 | Subject, oracle, P1, P2, chạy test và ba loại coverage | Chứng minh phép đo nhận biết được test có/không gọi hàm và nhánh |
| 5–7 | Mutation thử, adapter LLM, P3, P4 tối thiểu | Một lần chạy hoàn chỉnh từ sinh test đến bảng coverage/mutation |
| 8–9 | Pilot, sửa lỗi quy trình, chọn model và ngân sách | Khóa source/config/prompts/mutants; tách dữ liệu pilot |
| 10–12 | Chạy thí nghiệm chính thức và lưu artifact | Kết quả đủ phương pháp/lần chạy hoặc lý do thiếu rõ ràng |
| 13–14 | Tổng hợp, kiểm tra bất thường, rà soát mutant còn sống | Bảng chính, biểu đồ, ví dụ nhánh khó và assertion yếu |
| 15–17 | Viết hoàn chỉnh sáu chương, trả lời RQ1–RQ6 | Mọi nhận định định lượng truy được về dữ liệu |
| 18–19 | Tái lập từ môi trường sạch, chuẩn bị slide và demo | Người khác làm theo README chạy được |
| 20–21 | Dự phòng lỗi, diễn tập, đóng gói nộp | Sản phẩm khớp báo cáo, không còn thiếu artifact bắt buộc |

Viết báo cáo và tổng quan song song từ tuần đầu. Cuối ngày 7 phải có quy trình hoàn chỉnh dù kết quả chưa tốt. Sau ngày 14 không thêm tính năng ngoài phần cần sửa để bảo đảm đúng số liệu.

Nếu có thành viên hỗ trợ, giao việc có đầu ra độc lập: (1) bảng so sánh ít nhất 5 nghiên cứu và trích dẫn đã xác minh; (2) kiểm tra đặc tả/oracle/P1 trước khi xem test LLM; (3) rà soát mutant, tái lập, slide và biên tập báo cáo. Người triển khai chính giữ kiến trúc, vòng coverage-guided và điều phối thực nghiệm.

## 9. Bảng liên kết RQ và sản phẩm

| RQ | Phân tích chính | Sản phẩm |
|---|---|---|
| RQ1 | Coverage của test LLM trực tiếp | Bảng SC/BC/FC theo lần chạy |
| RQ2 | Mức tăng P4 so với P3 | Chênh lệch theo cặp và đường coverage qua vòng |
| RQ3 | Khả năng phát hiện mutant của LLM so với Random | Bảng mutation score và trạng thái mutant |
| RQ4 | Vai trò của feedback | Nhánh phủ mới, test tương ứng, mutant mới bị phát hiện; đối chứng phụ nếu đủ nguồn lực |
| RQ5 | Quan hệ số test với chất lượng | Biểu đồ số test–coverage và số test–mutation; tránh diễn giải tương quan thành nhân quả |
| RQ6 | Thời gian và chi phí so với hiệu quả | Bảng generation/execution time, token, chi phí và mức tăng chất lượng |

## 10. Hồ sơ nộp và tiêu chí hoàn tất

- [ ] Mã nguồn subject và đặc tả, danh sách hàm/nhánh mục tiêu.
- [ ] Bộ test chuẩn/P1 và mô tả oracle đã kiểm tra.
- [ ] Prompt, cấu hình LLM và đầu ra nguyên bản.
- [ ] P2/P3/P4 có script chạy, test sinh và kết quả thực thi.
- [ ] Báo cáo statement, branch, function coverage và nhánh chưa phủ.
- [ ] Tập mutant, trạng thái, mutation score và phân tích lỗi bị bỏ sót.
- [ ] Bảng so sánh đủ bốn phương pháp, đủ tiêu chí trong đề.
- [ ] Dữ liệu từng lần chạy, script tổng hợp và hình minh họa.
- [ ] Báo cáo sáu chương, trả lời đủ RQ và threats to validity.
- [ ] README tái lập, phiên bản môi trường và hướng dẫn demo.
- [ ] Demo sinh test → chạy → coverage ban đầu → feedback → coverage mới → mutation → so sánh.

Kết quả trung thực vẫn có giá trị nếu P4 không thắng: phân tích trần coverage, nhánh bất khả thi, oracle, lỗi đầu ra LLM, giới hạn subject và chi phí. Không thay số liệu thật bằng dữ liệu minh họa và không chọn riêng lần chạy tốt nhất để đại diện.

## 11. Bước triển khai tiếp theo

Đặc tả, subject/oracle, khung Python và vòng đo coverage/mutation đã được triển khai. Pilot v2 giới hạn 6 case đã tránh trần coverage, có đối chứng không feedback trên hai seed và đã đo mutation cùng 10 seed Random. Bước tiếp theo là nhóm review đặc tả/oracle/P1/mutant, chốt cấu hình rồi freeze trước thực nghiệm chính thức. Người dùng đã cấp tối đa 5 USD nhưng xác nhận chưa review độc lập và chỉ tiếp tục pilot. Không chuyển dữ liệu pilot thành formal bằng cách đổi nhãn.

## 12. Cập nhật triển khai

Đã xây dựng nguyên mẫu, chạy pilot Manual/Random và một lượt GPT-6.1 Sol thật, có coverage/mutation. Xem [tiến độ](PROGRESS.md), [pilot baseline](PILOT_RESULTS.md), [pilot API](LLM_PILOT_RESULTS.md) và [README](../README.md). Các checkbox nghiệm thu ở trên vẫn là yêu cầu của toàn bài; chưa đánh dấu hoàn tất khi còn thiếu thực nghiệm lặp chính thức, phân tích RQ và review của nhóm.

Đã bổ sung API adapter cho OpenAI Responses và Chat Completions, có request cap/cache/usage. Một lượt GPT-6.1 Sol đã hoàn tất: 30 test, 100% SC/BC/FC, score bảo thủ 88,17%, ước tính 0,034836 USD. P4 dùng cache và dừng ngay sau khởi tạo; không gọi thêm API. Lựa chọn BytePlus đã sửa thành Seed 2.1 Turbo với ID `dola-seed-2-1-turbo-260628`. Xem [hướng dẫn API](API_GUIDE.md). Baseline cũ giữ nguyên; P1/P2 được chạy lại cùng revision trước khi lập bảng với API mới.

Đợt cập nhật tiếp theo đã mở rộng tổng hợp cho RQ1–RQ6: tỷ lệ xác thực ứng viên, đường coverage qua vòng, trạng thái/test phát hiện từng mutant, ID mutant phát hiện thêm hoặc bị mất giữa P3/P4, số ứng viên/vòng và thời gian xác thực. Công cụ từ chối tập mutant hoặc quy tắc tính score không đồng nhất trước khi xuất bảng. Đã tổng hợp lại dữ liệu thật trong `artifacts/api-gpt61-check/analysis-rq/` và `artifacts/pilot/analysis-rq/`, không sửa revision đo gốc; xem [phân tích pilot theo RQ](PILOT_RQ_ANALYSIS.md). 85 kiểm thử đã qua. Phần cập nhật này không gọi API mới; thực nghiệm chính thức và review của nhóm vẫn chưa hoàn tất.

Sau nhận xét mới, đã bổ sung đối chứng `unguided` cùng số vòng/case với Guided, `spec_mode=contract`, pilot 6 case/lượt, bootstrap CI và signed-rank exact sign permutations có xử lý ties/zeros; Direct–Random dùng phép so sánh độc lập. Engine mutation mở rộng lên 131 mutant (42 deletion); BooleanLiteral được hỗ trợ/kiểm thử nhưng không có literal phù hợp trên subject hiện tại, phải báo N/A. Không trộn score với catalog 93 của pilot cũ.

Đã chạy pilot mới hai seed với 10 request API duy nhất (có tái dùng bộ đầu). BC Direct 57,14%/58,93%; Guided 92,86%/91,07%; đối chứng không feedback 83,93%/83,93%. Estimate tổng 0,1494925 USD, health check riêng 0,000072 USD; hóa đơn chưa đối chiếu. Có dữ liệu feedback thực tế nhưng cỡ mẫu nhỏ, chưa kết luận formal. Xem [thiết kế v2](STUDY_V2.md), [kết quả v2](PILOT_V2_RESULTS.md), [review cần thực hiện](INDEPENDENT_REVIEW.md). Đã xuất bằng chứng vào `results/` để reviewer tính lại mà không cần API, bổ sung ba nguồn mutation/oracle; 96 kiểm thử qua. Formal chưa chạy theo xác nhận người dùng chưa có review độc lập.

Đã hoàn tất mutation từ cache và 10 seed Random trên cùng revision/catalog 131; không gọi thêm API. Mean mutation bảo thủ: P1 draft 90,08%, P2 69,01%, P3 52,67%, P4 79,01%, đối chứng Unguided 80,15%. P4 tăng BC so với đối chứng nhưng không tăng mutation score trong hai seed (seed 0 bằng nhau, seed 1 thấp hơn). Bảng cuối và bằng chứng ở `results/pilot-v2-comparison/`; p-value và CI được ghi với cảnh báo mẫu nhỏ. Formal và review độc lập vẫn chưa hoàn tất.
