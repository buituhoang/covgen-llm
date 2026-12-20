# Sinh kiểm thử đơn vị bằng LLM có phản hồi nhánh chưa bao phủ

**Bản thảo đang thực hiện. Có một pilot LLM thật, chưa đủ thực nghiệm chính thức để kết luận RQ1–RQ6.** Các chỗ chưa có dữ liệu được ghi rõ, không dùng số liệu giả định thay thế thực nghiệm.

## Chapter 1. Introduction

### 1.1. Research Motivation

Sinh test bằng LLM có thể giảm thao tác viết test nhưng chất lượng đầu ra cần kiểm chứng: test có thể sai assertion, trùng hoặc không đi qua nhánh mong muốn. Coverage phản ánh mã đã thực thi; mutation bổ sung bằng chứng về khả năng phát hiện sai khác hành vi.

### 1.2. Problem Statement

Nghiên cứu kiểm tra hiệu quả của sinh test lặp với thông tin nhánh chưa phủ trên một chương trình nghiệp vụ Python có hợp đồng rõ ràng. So sánh với Manual, uniform Random và Direct LLM trên cùng subject, oracle và tập mutant.

### 1.3. Research Objectives

Xây dựng nguyên mẫu chạy lại được; đo SC/BC/FC, mutation, số test, thời gian/chi phí; phân tích ảnh hưởng của vòng phản hồi và giới hạn của kết quả.

### 1.4. Research Questions

- RQ1: Direct LLM đạt mức statement/branch coverage nào?
- RQ2: Quy trình Coverage-guided có cải thiện coverage so với Direct?
- RQ3: Test do LLM sinh phát hiện mutant tốt hơn Random trong thiết lập này không?
- RQ4: Test bổ sung sau feedback phủ được nhánh và phát hiện thêm mutant nào?
- RQ5: Số lượng test liên hệ với coverage và mutation score ra sao?
- RQ6: Lợi ích đạt được có tương xứng thời gian và chi phí?

Giả thuyết định hướng: P4 tăng BC so với P3, nhưng mức tăng mutation có thể không tương ứng; chất lượng không chỉ phụ thuộc số test. Đây là giả thuyết chờ dữ liệu, không phải kết luận.

### 1.5. Research Contributions

Đóng góp hiện có là nguyên mẫu có log xác thực test, oracle tách riêng, phản hồi nhánh và phép đo tái lập. Đóng góp thực nghiệm và kết luận sẽ được xác định từ dữ liệu chính thức; không tuyên bố phát minh coverage-guided generation.

## Chapter 2. Background and Related Work

### 2.1. Automated Test Generation

Random chọn đầu vào theo phân phối đã công bố; Search-based tối ưu tiêu chí như coverage; Symbolic Execution suy ra ràng buộc đường đi. Ví dụ nền tảng: [EvoSuite, Fraser–Arcuri 2011](https://doi.org/10.1145/2025113.2025179) và [DART, Godefroid–Klarlund–Sen 2005](https://doi.org/10.1145/1065010.1065036). Trong phần triển khai chỉ dùng Random làm baseline truyền thống tự động; không trình bày CovGen là tái lập hai công cụ này.

### 2.2. Code Coverage Criteria

SC đo executable lines theo công cụ; BC đo nhánh điều khiển; FC đo hàm có lời gọi. Coverage không đảm bảo assertion đủ mạnh và không đồng nghĩa kiểm thử mọi tổ hợp điều kiện.

### 2.3–2.4. Large Language Models and LLM-based Test Generation

Prompt gồm mã nguồn, hợp đồng và yêu cầu JSON. P3 sinh một lượt; P4 thêm coverage feedback theo vòng. Chọn mô hình cụ thể, phiên bản và cấu hình sau pilot; hiện chưa có dữ liệu để so sánh mô hình.

### 2.5. Mutation Testing

Mỗi mutant chứa một thay đổi nhỏ. Bộ test kill mutant khi có test thất bại trên phiên bản thay đổi trong khi pass trên bản gốc. Equivalent mutant không thay đổi hành vi trong miền hợp đồng; mutant còn sống không tự động là equivalent. Dự án lưu score bảo thủ và quyết định review có giải thích.

### 2.6. Related Work

Xem [phân tích năm công trình và cơ sở nền tảng](../docs/RELATED_WORK.md): TestPilot, CodaMOSA, CoverUp, TestGen-LLM, ChatTESTER. Danh mục ban đầu ở [references.bib](references.bib); nhóm cần đối chiếu và bổ sung tài liệu chuyên sâu về mutation/oracle trước khi nộp.

## Chapter 3. Proposed Approach

### 3.1. Overall Architecture

Generator → schema/oracle validation → pytest renderer → isolated worker → coverage → feedback → bộ cuối → mutation/aggregation. Các module nằm trong `src/covgen`.

### 3.2. Direct LLM-based Test Generation

Mô hình nhận source/spec và sinh case JSON có input, expected, objective, branch. Pipeline giữ assertion ban đầu, kiểm tra với oracle và ghi lại quyết định chấp nhận/loại; không tự sửa expected output.

### 3.3. Coverage-guided Test Generation

Bắt đầu từ đúng phản hồi ban đầu của P3 trong cặp seed. Đo coverage, đưa missing arcs cùng source context vào prompt, xác thực ứng viên và gộp bộ test. Luôn đo lại sau lượt bổ sung cuối. Điều kiện dừng mặc định: 95% BC, 5 lượt bổ sung hoặc 2 lượt không cải thiện; sẽ khóa sau pilot.

### 3.4. Prompt Design

Prompt version được khóa bằng hash; file `prompts/direct.txt` và `prompts/feedback.txt`. Phản hồi nhà cung cấp phải đi kèm prompt hash tương ứng. Prompt seed là định danh lần lặp, không đảm bảo seed của model.

### 3.5. Test Execution and Feedback Mechanism

Pytest chạy trong tiến trình riêng có timeout. Coverage.py chỉ include subject; runtime profiler đếm lời gọi 6 hàm. Oracle nằm ngoài subject và không bị mutation.

### 3.6. Test Case Selection and Optimization

Loại ứng viên sai schema/oracle và bản sao có cùng function/input/expected. Không loại test chỉ vì không tăng coverage, vì test đó vẫn có thể phát hiện thêm mutant. Chưa tối ưu tập test theo mutation.

## Chapter 4. Experimental Design

### 4.1. Subject Programs

Một chương trình tính giá đơn hàng với sáu hàm, integer money và các ngưỡng trong [đặc tả](../docs/SUBJECT_SPEC.md). Hợp đồng hoàn tiền được đơn giản hóa thành paid/returned/days/damaged để phù hợp thời gian. Cần thành viên khác review đặc tả và oracle.

### 4.2. Experimental Environment

Môi trường lúc triển khai: Python 3.10.12; runtime packages trong `requirements.lock`. Mỗi manifest lưu phiên bản thực tế, platform và mã băm source. Đã chạy một lượt pilot `gpt-6.1-sol` qua OpenAI Responses, reasoning medium, cap output 16384 token. Cấu hình BytePlus dùng `dola-seed-2-1-turbo-260628`, chưa gọi BytePlus. Chi tiết kết quả tại [LLM_PILOT_RESULTS.md](../docs/LLM_PILOT_RESULTS.md).

### 4.3. Baseline Methods

P1 hiện là Manual draft do trợ lý hỗ trợ, cần review và mô tả đúng nguồn gốc. P2 uniform Random có reference oracle. P3 Direct, P4 Coverage-guided chia sẻ test khởi đầu. Cần phân tích lợi thế oracle của P2 và lợi thế số lượt gọi của P4.

### 4.4. Evaluation Metrics

SC, BC, FC, mutation score bảo thủ, số ứng viên/test, tỷ lệ lỗi xác thực, generation/execution time, token/cost. Giá trị không đo được giữ null. Không gộp thời gian người dùng nhập file vào latency sinh của LLM.

### 4.5. Experimental Procedures

Xem [giao thức](../docs/EXPERIMENT_PROTOCOL.md). Pilot và formal tách riêng. Dự kiến 10 lần cho P2/P3/P4 nếu ngân sách cho phép; một bộ Manual cố định. Dùng cùng tập mutant, review và source. Lưu toàn bộ kết quả, không chọn riêng lần chạy tốt nhất.

## Chapter 5. Experimental Results and Discussion

### 5.1. Test Generation Results

Một lượt GPT-6.1 Sol sinh 30 ứng viên: 30 được chấp nhận, không có schema_error, oracle_mismatch hoặc duplicate. P4 dùng lại đúng phản hồi khởi đầu của P3. Đây là một mẫu pilot, không đại diện tỷ lệ chất lượng chung của mô hình. Bảng chính thức phải ghi đủ dữ liệu từng seed và tỷ lệ bị loại.

### 5.2. Statement, Branch and Function Coverage Results

Pilot P3 đạt SC/BC/FC=100%. P4 đạt cùng kết quả và dừng `coverage_target` sau khởi tạo, không có vòng feedback bổ sung. Chênh lệch coverage bằng 0 trong mẫu này; cần xử lý trần coverage ở thiết kế pilot tiếp theo trước khi kết luận RQ2. Chưa đủ nhiều lần chạy để trả lời RQ1/RQ2 tổng quát.

### 5.3. Mutation Testing Results

P3/P4 trong pilot cùng phát hiện 82/93 mutant, score bảo thủ 88,17%; 11 mutant sống, không có invalid/not_covered/timeout/execution_error. Chưa áp dụng loại equivalent bằng file review. Đây là bằng chứng thực tế rằng 100% coverage chưa đồng nghĩa phát hiện mọi mutant.

### 5.4. Comparison with Baseline Methods

Kết quả chính thức chưa có. Bảng pilot cùng revision và dữ liệu dẫn chứng nằm ở [phân tích RQ](../docs/PILOT_RQ_ANALYSIS.md). P1 có 38 test, mutation 87,10%; P2 có trung bình 97,67 test, SC 89,91%, BC 85,71%, mutation 66,67%; P3/P4 mỗi bộ 30 test, SC/BC/FC 100%, mutation 88,17%. P1 và P2 đều đạt FC 100%. P2 có ba seed, các phương pháp còn lại mỗi phương pháp một bộ; P3/P4 chia sẻ đầu ra nên không độc lập. Không gọi bảng ít mẫu này là kết quả chính thức hoặc bằng chứng LLM luôn tốt hơn baseline.

### 5.5. Discussion of Research Questions

RQ1–RQ6 **chưa được trả lời bằng dữ liệu chính thức**. Các quan sát pilot cho thấy:

- RQ1: Direct đạt 100% SC/BC/FC ở một seed, chưa đo được biến thiên giữa các lượt LLM.
- RQ2: Delta P4–P3 bằng 0; P4 dừng sau khởi tạo vì đã chạm trần coverage.
- RQ3: Direct có score cao hơn trung bình Random 21,51 điểm phần trăm trong mẫu này; không đủ kết luận tổng quát.
- RQ4: Không có lượt feedback hay mutant phát hiện thêm; chưa có bằng chứng về tác dụng riêng của feedback.
- RQ5: Random có nhiều test hơn nhưng score thấp hơn; không suy ra quan hệ nhân quả từ số test.
- RQ6: Một yêu cầu HTTP mất 47,3617 giây, ước tính 0,034836 USD. P4 dùng chung đầu ra; chi phí hóa đơn chưa biết và timing pilot chưa đủ kiểm soát để so sánh hiệu năng.

Script tổng hợp xuất `validation.csv`, `rounds.csv`, `mutants.csv` và chênh lệch mutant theo cặp để truy vết các quan sát. Dữ liệu pilot tái phân tích nằm tại `artifacts/api-gpt61-check/analysis-rq/`; phép đo gốc và hash mã tổng hợp được lưu riêng, không thay đổi revision thực nghiệm.

### 5.6. Threats to Validity

- Internal: subject/oracle có thể cùng hiểu sai hợp đồng; Manual do trợ lý hỗ trợ; can thiệp khi trích phản hồi JSON; lỗi hoặc cache của pipeline.
- Construct: coverage không đảm bảo oracle tốt; FC dễ bão hòa; mutation không đại diện đầy đủ lỗi thật; equivalent chưa xác định; định nghĩa generation time khác giữa phương pháp.
- External: một subject nhỏ tự xây dựng, một model, kiểu dữ liệu có schema, không đại diện ứng dụng thực tế.
- Conclusion: ít lần chạy, ngẫu nhiên model khó kiểm soát, P4 có thêm ngân sách; không khẳng định quan hệ nhân quả riêng cho feedback khi thiếu đối chứng cùng ngân sách.

## Chapter 6. Conclusion and Future Work

### 6.1. Research Conclusions

Đã có nguyên mẫu và một pilot LLM thật; chưa có đủ thực nghiệm để kết luận LLM hay Coverage-guided tốt hơn các baseline. Một lượt Direct đã chạm trần coverage nên chưa quan sát được lợi ích feedback. API dùng 2323 input, 2903 output token và estimate 0,034836 USD; chi phí thực tế chưa đối chiếu hóa đơn.

### 6.2. Limitations

Chỉ có một lượt LLM thật, chưa hoàn thành human review/P1 độc lập, chưa khóa formal và chưa hoàn thiện thư mục tài liệu nền tảng. Mutation engine có tập operator giới hạn; cấu hình hiện tại chạm trần coverage, chưa đủ để đánh giá tác dụng feedback. Timing pilot chưa kiểm soát tải hệ thống và không dùng làm kết luận hiệu năng.

### 6.3. Future Research Directions

Đối chứng không-feedback cùng ngân sách; thêm subject độc lập; bổ sung provider nếu cần; lựa chọn test theo mutation/coverage; nghiên cứu mutation feedback sau khi hoàn thành phạm vi bắt buộc.
