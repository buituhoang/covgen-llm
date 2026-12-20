# Sinh kiểm thử đơn vị bằng LLM có phản hồi nhánh chưa bao phủ

**Bản thảo đang thực hiện. Có pilot LLM thật ban đầu và pilot v2 hai seed kèm đối chứng không feedback; chưa có thực nghiệm chính thức hoặc review độc lập.** Các chỗ chưa có dữ liệu được ghi rõ, không dùng số liệu giả định thay thế thực nghiệm.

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

Xem [phân tích năm công trình và cơ sở nền tảng](../docs/RELATED_WORK.md): TestPilot, CodaMOSA, CoverUp, TestGen-LLM, ChatTESTER. Danh mục ở [references.bib](references.bib) có thêm Jia–Harman 2011 về mutation, Barr và cộng sự 2015 về oracle, Kushigian và cộng sự 2024 về equivalent mutants. Nhóm vẫn cần đọc toàn văn, không dùng survey cũ thay năm công trình LLM gần đây.

## Chapter 3. Proposed Approach

### 3.1. Overall Architecture

Generator → schema/oracle validation → pytest renderer → isolated worker → coverage → feedback → bộ cuối → mutation/aggregation. Các module nằm trong `src/covgen`.

### 3.2. Direct LLM-based Test Generation

Mô hình nhận source/spec và sinh case JSON có input, expected, objective, branch. Pipeline giữ assertion ban đầu, kiểm tra với oracle và ghi lại quyết định chấp nhận/loại; không tự sửa expected output.

### 3.3. Coverage-guided Test Generation

Bắt đầu từ đúng phản hồi ban đầu của P3 trong cặp seed. Đo coverage, đưa missing arcs cùng source context vào prompt, xác thực ứng viên và gộp bộ test. Luôn đo lại sau lượt bổ sung cuối. Điều kiện dừng mặc định: 95% BC, 5 lượt bổ sung hoặc 2 lượt không cải thiện; sẽ khóa sau pilot.

Pilot v2 dùng hai lượt bổ sung cố định thay vì dừng sớm; mỗi lượt tối đa 6 case. Đối chứng Unguided cũng chạy hai lượt bổ sung, chỉ nhận source/spec và các case đã được giữ, không nhận coverage/validation feedback. Cùng số lượt/case không đồng nghĩa cùng số token: feedback làm prompt Guided dài hơn. Thiết kế này nhằm đánh giá vai trò feedback, không được trình bày là thuật toán coverage-guided mới.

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

Môi trường lúc triển khai: Python 3.10.12; runtime packages trong `requirements.lock`. Mỗi manifest lưu phiên bản thực tế, platform và mã băm source. Pilot đầu dùng `gpt-6.1-sol` qua Responses, reasoning medium, cap 16384 output token. Pilot v2 giữ model/reasoning, cap 8192 output token và 6 case/lượt, prompt chỉ có hợp đồng trước bảng worked examples. Cấu hình BytePlus có sẵn nhưng chưa gọi. Chi tiết tại [pilot đầu](../docs/LLM_PILOT_RESULTS.md) và [pilot v2](../docs/PILOT_V2_RESULTS.md).

### 4.3. Baseline Methods

P1 hiện là Manual draft do trợ lý hỗ trợ, cần review và mô tả đúng nguồn gốc. P2 uniform Random có reference oracle. P3 Direct, P4 Coverage-guided chia sẻ test khởi đầu. Cần phân tích lợi thế oracle của P2 và lợi thế số lượt gọi của P4.

Pilot v2 thêm Unguided để so với P4 cùng số lượt/candidate cap; bộ đầu dùng chung với P3/P4. Đây là đối chứng ablation bổ sung, không thay P1–P4 bắt buộc. Formal dự kiến 10 seed nhưng chưa chạy; người dùng xác nhận chưa có review độc lập.

### 4.4. Evaluation Metrics

SC, BC, FC, mutation score bảo thủ, số ứng viên/test, tỷ lệ lỗi xác thực, generation/execution time, token/cost. Giá trị không đo được giữ null. Không gộp thời gian người dùng nhập file vào latency sinh của LLM.

### 4.5. Experimental Procedures

Xem [giao thức](../docs/EXPERIMENT_PROTOCOL.md). Pilot và formal tách riêng. Dự kiến 10 lần cho P2/P3/P4 nếu ngân sách cho phép; một bộ Manual cố định. Dùng cùng tập mutant, review và source. Lưu toàn bộ kết quả, không chọn riêng lần chạy tốt nhất.

## Chapter 5. Experimental Results and Discussion

### 5.1. Test Generation Results

Một lượt GPT-6.1 Sol sinh 30 ứng viên: 30 được chấp nhận, không có schema_error, oracle_mismatch hoặc duplicate. P4 dùng lại đúng phản hồi khởi đầu của P3. Đây là một mẫu pilot, không đại diện tỷ lệ chất lượng chung của mô hình. Bảng chính thức phải ghi đủ dữ liệu từng seed và tỷ lệ bị loại.

### 5.2. Statement, Branch and Function Coverage Results

Pilot P3 đạt SC/BC/FC=100%. P4 đạt cùng kết quả và dừng `coverage_target` sau khởi tạo, không có vòng feedback bổ sung. Chênh lệch coverage bằng 0 trong mẫu này; cần xử lý trần coverage ở thiết kế pilot tiếp theo trước khi kết luận RQ2. Chưa đủ nhiều lần chạy để trả lời RQ1/RQ2 tổng quát.

Pilot v2 đã xử lý trần khởi tạo bằng cấu hình khai báo trước khi sinh: hai seed 0/1, Direct BC 57,14%/58,93%; Guided sau hai vòng BC 92,86%/91,07%; Unguided với cùng số lượt/case BC 83,93%/83,93%. FC đều 100%. Các số này đến từ `results/pilot-v2-ablation/analysis/runs.csv`; không phải test bị cắt chọn từ pilot đầu.

### 5.3. Mutation Testing Results

P3/P4 trong pilot cùng phát hiện 82/93 mutant, score bảo thủ 88,17%; 11 mutant sống, không có invalid/not_covered/timeout/execution_error. Chưa áp dụng loại equivalent bằng file review. Đây là bằng chứng thực tế rằng 100% coverage chưa đồng nghĩa phát hiện mọi mutant.

Pilot v2 được đo lại từ cache trên catalog mới 131 mutant, cùng revision với Manual và 10 Random seed. Số kill D/G/U ở seed 0 là 69/105/105; seed 1 là 69/102/105. Mean mutation tương ứng 52,67%/79,01%/80,15%; Manual draft 118/131=90,08%, Random mean 69,01% (median 68,70%, sample stdev 4,64 điểm phần trăm). Not-covered vẫn ở mẫu số, không loại equivalent dựa trên review assistant. Bảng/dữ liệu cuối: `results/pilot-v2-comparison/analysis/`. Không so score 93 và 131 như cùng một phép đo.

### 5.4. Comparison with Baseline Methods

Kết quả chính thức chưa có. Bảng pilot cùng revision và dữ liệu dẫn chứng nằm ở [phân tích RQ](../docs/PILOT_RQ_ANALYSIS.md). P1 có 38 test, mutation 87,10%; P2 có trung bình 97,67 test, SC 89,91%, BC 85,71%, mutation 66,67%; P3/P4 mỗi bộ 30 test, SC/BC/FC 100%, mutation 88,17%. P1 và P2 đều đạt FC 100%. P2 có ba seed, các phương pháp còn lại mỗi phương pháp một bộ; P3/P4 chia sẻ đầu ra nên không độc lập. Không gọi bảng ít mẫu này là kết quả chính thức hoặc bằng chứng LLM luôn tốt hơn baseline.

Bảng trên thuộc pilot lịch sử. Ở v2 với 6 case Direct và 18 case Guided/Unguided, Random có 100 ứng viên/seed (97,60 test cuối trung bình), BC trung bình 83,39%; Direct 58,04%, Guided 91,96%, Unguided 83,93%. Direct v2 có mutation thấp hơn trung bình Random 16,34 điểm phần trăm, trái chiều quan sát pilot lịch sử có ngân sách 30 case. Đây là khác cấu hình, không phải lý do chọn bỏ seed hoặc bảng bất lợi. [PILOT_V2_RESULTS.md](../docs/PILOT_V2_RESULTS.md) ghi đủ bảng và giới hạn ngân sách/oracle.

### 5.5. Discussion of Research Questions

RQ1–RQ6 **chưa được trả lời bằng dữ liệu chính thức**. Phân biệt hai cấu hình pilot:

- RQ1: Pilot đầu Direct đạt 100% coverage với 30 case; v2 với 6 case chỉ đạt BC 57,14%/58,93%. Chất lượng phụ thuộc cấu hình/ngân sách, không dùng một mẫu đại diện mọi lượt sinh.
- RQ2: Pilot đầu delta bằng 0; v2 delta BC Guided–Direct là 35,71/32,14 điểm phần trăm. Kết quả v2 đã có feedback thực thi, nhưng chỉ hai cặp.
- RQ3: Bảng 93 mutant lịch sử có Direct cao hơn trung bình ba Random 21,51 điểm phần trăm. V2 đã đo cùng 131 mutant, Direct thấp hơn trung bình 10 Random seed 16,34 điểm; Guided cao hơn Random trung bình 10 điểm. Ngân sách input/case khác nhau và LLM chỉ hai seed, không trộn mẫu số hoặc kết luận tổng quát.
- RQ4: V2 Guided hơn Unguided 8,93/7,14 điểm phần trăm với cùng số lượt/case. Wilcoxon hai phía p=0,5 cho hai cặp BC, chưa có ý nghĩa thống kê. Mean delta 8,04 có CI bootstrap [7,14; 8,93], nhưng với hai cặp CI không đủ bằng chứng chắc chắn về hiệu ứng.
- RQ5: V2 Guided/Unguided đều 18 test cuối mỗi seed nhưng BC khác nhau; Direct có 6 test. Không suy ra số lượng test đơn thuần quyết định chất lượng.
- RQ6: Mười request v2 ước tính 0,1494925 USD; health check thêm 0,000072 USD. Chỉ cộng request duy nhất, không cộng các hàng chiến lược vì dùng chung bộ đầu. Guided dùng nhiều input token hơn Unguided; timing CPU pilot chưa kiểm soát để so sánh hiệu năng.

Script tổng hợp xuất `validation.csv`, `rounds.csv`, `mutants.csv` và chênh lệch mutant theo cặp để truy vết các quan sát. Dữ liệu pilot tái phân tích nằm tại `artifacts/api-gpt61-check/analysis-rq/`; phép đo gốc và hash mã tổng hợp được lưu riêng, không thay đổi revision thực nghiệm.

Về mutation của RQ4, Guided bằng Unguided ở seed 0 và thấp hơn ba mutant ở seed 1; mean delta −1,15 điểm phần trăm, CI [−2,29; 0], signed-rank p=1. Coverage tăng không đồng nghĩa mutation tăng. Ví dụ mutant `ae84a2bd75ff` và test phát hiện cụ thể được truy vết trong tài liệu pilot v2; cùng số kill cũng có thể là các tập mutant khác nhau.

Gói bằng chứng `results/pilot-v1/`, `results/pilot-v2-ablation/` và bảng cuối `results/pilot-v2-comparison/` có thể tổng hợp offline từ Git; không gồm raw provider/toàn bộ log mutant. `statistics.json` có bootstrap, signed-rank sign permutations chính xác theo cặp LLM, so sánh độc lập Direct–Random và Holm. Các giả định, ties/zeros và giới hạn CI với mẫu nhỏ nằm trong [STUDY_V2.md](../docs/STUDY_V2.md).

### 5.6. Threats to Validity

- Internal: subject/oracle có thể cùng hiểu sai hợp đồng; Manual do trợ lý hỗ trợ; can thiệp khi trích phản hồi JSON; lỗi hoặc cache của pipeline.
- Construct: coverage không đảm bảo oracle tốt; FC dễ bão hòa; mutation không đại diện đầy đủ lỗi thật; equivalent chưa xác định; định nghĩa generation time khác giữa phương pháp.
- External: một subject nhỏ tự xây dựng, một model, kiểu dữ liệu có schema, không đại diện ứng dụng thực tế.
- Conclusion: ít lần chạy, ngẫu nhiên model khó kiểm soát, P4 có thêm ngân sách; không khẳng định quan hệ nhân quả riêng cho feedback khi thiếu đối chứng cùng ngân sách.

## Chapter 6. Conclusion and Future Work

### 6.1. Research Conclusions

Đã có nguyên mẫu, pilot lịch sử và pilot v2 hai seed kèm đối chứng không feedback. Pilot v2 tránh ceiling khởi tạo và quan sát Guided có BC cao hơn Direct và Unguided, song cỡ mẫu chưa đủ kết luận tổng quát hay ý nghĩa thống kê. Mười request v2 có estimate 0,1494925 USD; chi phí thực tế chưa đối chiếu hóa đơn. Giá trị hiện tại là quy trình có thể audit, dữ liệu vòng feedback thật và đối chứng rõ ngân sách, không phải một thuật toán coverage-guided mới.

Đo mutation trên cùng 131 mutant cho thấy Guided không có score cao hơn Unguided trong hai seed, dù BC cao hơn. Nghiên cứu cần giữ kết quả bất lợi này cùng dữ liệu Random 10 seed, thay vì chỉ báo mức tăng coverage hoặc chọn cấu hình cũ có lợi cho LLM.

### 6.2. Limitations

Chưa hoàn thành review độc lập/P1 thiết kế và đo thời gian thật, chưa khóa formal 10 seed. V2 mới có hai seed; đối chứng cân bằng lượt/candidate cap nhưng chưa cân bằng token. Engine đã mở rộng statement deletion và hỗ trợ BooleanLiteral, nhưng subject không có literal boolean nên nhóm operator này chưa có số liệu. Timing pilot chưa kiểm soát tải hệ thống; tương đương mutant vẫn cần con người review. Không tạo tên người review, thời gian thiết kế hoặc lịch sử commit giả để lấp chỗ thiếu.

### 6.3. Future Research Directions

Đối chứng không-feedback cùng ngân sách; thêm subject độc lập; bổ sung provider nếu cần; lựa chọn test theo mutation/coverage; nghiên cứu mutation feedback sau khi hoàn thành phạm vi bắt buộc.
