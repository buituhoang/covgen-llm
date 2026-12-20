# Tổng quan nghiên cứu liên quan

Các ghi chú dưới đây là bản tổng hợp ban đầu từ trang nguồn và bản thảo tác giả, chưa thay thế việc nhóm đọc và thảo luận toàn bộ bài. Không đưa số liệu của công trình khác vào bảng kết quả của dự án.

## 1. TestPilot

Max Schäfer, Sarah Nadi, Aryaz Eghbali, Frank Tip. *An Empirical Evaluation of Using Large Language Models for Automated Unit Test Generation*. IEEE TSE, bản xuất bản 2024; bản thảo arXiv từ 2023. DOI: [10.1109/TSE.2023.3334955](https://doi.org/10.1109/TSE.2023.3334955). [Bản thảo v4](https://arxiv.org/html/2302.06527v4).

Phương pháp dùng chữ ký, mã hàm và ví dụ tài liệu để sinh test JavaScript, bổ sung phản hồi để sửa test lỗi. Đánh giá trên các package npm cho thấy cần phân biệt statement và branch coverage. Điểm áp dụng là lưu ngữ cảnh prompt và lỗi thực thi. Giới hạn khi chuyển sang bài này: khác ngôn ngữ/benchmark; coverage và assertion cần được kiểm tra riêng, không dùng kết quả của bài làm ngưỡng đảm bảo cho subject của nhóm.

## 2. CodaMOSA

Caroline Lemieux, Jeevana Priya Inala, Shuvendu K. Lahiri, Siddhartha Sen. *CodaMosa: Escaping Coverage Plateaus in Test Generation with Pre-trained Large Language Models*. ICSE 2023. DOI: [10.1109/ICSE48619.2023.00085](https://doi.org/10.1109/ICSE48619.2023.00085). [Bản tác giả](https://www.carolemieux.com/codamosa_icse23.pdf), [trang nhà xuất bản](https://ieeexplore.ieee.org/abstract/document/10172800/).

Kết hợp search-based testing với LLM: khi coverage không tiến triển, mô hình cung cấp ví dụ để hướng quá trình tìm kiếm sang vùng khác. Điểm học hỏi là phát hiện đình trệ và không gọi LLM vô hạn. CovGen hiện không triển khai thuật toán tìm kiếm của CodaMOSA; do đó chỉ dùng làm cơ sở lý thuyết và hướng mở rộng, không tuyên bố tái lập hay so sánh trực tiếp với công cụ này.

## 3. CoverUp

Juan Altmayer Pizzorno, Emery D. Berger. *CoverUp: Effective High Coverage Test Generation for Python*. Proceedings of the ACM on Software Engineering, FSE 2025. DOI: [10.1145/3729398](https://doi.org/10.1145/3729398). [Bản thảo v4](https://arxiv.org/html/2403.16218v4).

Tên bản thảo 2024 là *CoverUp: Coverage-Guided LLM-Based Test Generation*; không liệt kê hai tên thành hai công trình khác nhau. Công cụ phối hợp coverage, ngữ cảnh mã và hội thoại sửa test để tăng độ bao phủ. Đây là cơ sở gần nhất với vòng P4. CovGen thu hẹp về API nghiệp vụ với schema cố định và thêm oracle/mutation; chưa có phân đoạn mã và công cụ lấy context phong phú như CoverUp. Phải phân biệt cải thiện coverage với chứng minh phát hiện lỗi.

## 4. TestGen-LLM

Nadia Alshahwan, Jubin Chheda, Anastasia Finogenova, Beliz Gokkaya, Mark Harman, Inna Harper, Alexandru Marginean, Shubho Sengupta, Eddy Wang. *Automated Unit Test Improvement using Large Language Models at Meta*. FSE Companion 2024. DOI: [10.1145/3663529.3663839](https://doi.org/10.1145/3663529.3663839); [metadata xuất bản tại UCL](https://discovery.ucl.ac.uk/id/eprint/10199775/), [bản tác giả](https://arxiv.org/html/2402.09171v1). Bản thảo HTML có placeholder DOI và cách viết tên tác giả khác; danh mục dùng metadata xuất bản đã đối chiếu, không sao chép placeholder.

Công cụ cải thiện test đã có và lọc ứng viên theo khả năng build, thực thi ổn định và đóng góp coverage. Bài học chính là công đoạn kiểm chứng đầu ra quan trọng ngang bước sinh. CovGen ghi nhận riêng schema_error, oracle_mismatch và duplicate để quan sát phần test bị loại. Khác biệt là bài công nghiệp làm việc với test hiện hữu và quy trình kỹ sư; kết quả đó không trực tiếp đại diện cho chương trình nhỏ tự xây.

## 5. ChatTESTER

Zhiqiang Yuan, Mingwei Liu, Shiji Ding, Kaixin Wang, Yixuan Chen, Xin Peng, Yiling Lou. *Evaluating and Improving ChatGPT for Unit Test Generation*. PACMSE, FSE 2024. DOI: [10.1145/3660783](https://doi.org/10.1145/3660783). [Bản camera-ready của tác giả](https://mingwei-liu.github.io/assets/pdf/FSE24_chatTester_cameraReady.pdf), [bản thảo v3](https://arxiv.org/html/2305.04207v3). Tên arXiv có tiền tố “No More Manual Tests?”; BibTeX dùng tên bản camera-ready.

Nghiên cứu đánh giá nhiều khía cạnh chất lượng test Java và đề xuất bộ sinh kết hợp bộ tinh chỉnh lặp. Kết luận áp dụng là test có thể dễ đọc hoặc có coverage nhưng vẫn sai assertion, nên cần oracle và phân loại lỗi. CovGen không mặc định xác thực expected output bằng một lượt LLM khác; dùng hợp đồng và tham chiếu độc lập để tránh việc mô hình tự xác nhận câu trả lời.

## Ma trận tổng hợp và khoảng trống thực nghiệm

| Công trình | Cơ chế đáng chú ý | Quyết định áp dụng trong CovGen |
|---|---|---|
| TestPilot | Ngữ cảnh mã/tài liệu và sửa test | Lưu prompt, phản hồi và lỗi |
| CodaMOSA | LLM hỗ trợ vượt plateau | Điều kiện dừng khi không tiến triển |
| CoverUp | Coverage-guided Python generation | Nhánh thiếu và đoạn mã trong prompt P4 |
| TestGen-LLM | Lọc test theo điều kiện kiểm chứng | Ghi nhận chất lượng trước/sau lọc |
| ChatTESTER | Tinh chỉnh lặp, chú ý assertion | Oracle độc lập và kiểm tra expected output |

Đóng góp dự kiến của bài tập là một quy trình có thể audit và tái lập trên phạm vi nhỏ: cặp Direct/Guided chia sẻ bộ khởi đầu, đánh giá ba loại coverage cùng mutation, lưu chi phí và dữ liệu bị loại. Không tuyên bố thuật toán coverage-guided là mới; cần thực nghiệm thật mới kết luận hiệu quả.

## Cơ sở nền tảng bổ sung

- **Automated Test Generation:** tự động chọn đầu vào, tổ chức lời gọi và xây assertion; khả năng sinh input không tự giải quyết bài toán oracle. Cần phân biệt regression test ghi lại hành vi hiện tại với test kiểm chứng hợp đồng mong muốn.
- **Random:** lấy mẫu theo miền/phân phối; đơn giản và dễ chạy lặp, nhưng xác suất chạm đúng ngưỡng hiếm có thể thấp. Kết quả phụ thuộc miền sinh và cơ chế oracle, nên phải công bố cả hai.
- **Search-based:** dùng mục tiêu tối ưu như coverage để tiến hóa test suite. [EvoSuite](https://www.evosuite.org/publications/) là công cụ cho Java, tối ưu cả bộ test và bổ sung assertion; xem Fraser–Arcuri 2011, DOI [10.1145/2025113.2025179](https://doi.org/10.1145/2025113.2025179). CovGen không triển khai lại EvoSuite.
- **Symbolic/concolic:** phân tích điều kiện đường đi để tạo input cho nhánh khác. [DART](https://patricegodefroid.github.io/public_psfiles/talk-pldi2005.pdf) kết hợp khám phá interface, random driver và phân tích động nhằm hướng sang đường đi khác; Godefroid–Klarlund–Sen 2005, DOI [10.1145/1065010.1065036](https://doi.org/10.1145/1065010.1065036). Độ phức tạp ràng buộc và không gian đường đi là vấn đề cần phân tích khi so với quy trình LLM.
- **Mutation:** sửa nhỏ mã để kiểm tra độ nhạy của test; test chạy qua nhánh chưa chắc phát hiện được thay đổi. Equivalent phụ thuộc miền hợp đồng. Ví dụ thực tế của CovGen được giải thích trong `PILOT_RESULTS.md`, không tự nhận việc còn sống là chứng minh tương đương.

## Tài liệu chuyên sâu về mutation và oracle

Ba nguồn bổ sung đã đối chiếu metadata; hai survey cũ được dùng làm nền tảng, không tính thay năm công trình LLM gần đây:

- Yue Jia và Mark Harman, *An Analysis and Survey of the Development of Mutation Testing*, IEEE TSE 37(5), 649–678, 2011. DOI [10.1109/TSE.2010.62](https://doi.org/10.1109/TSE.2010.62). Survey hệ thống hóa mutation và các vấn đề thực dụng. Áp dụng: công bố operator, chi phí thực thi và phạm vi tập mutant; một engine nhỏ không đại diện toàn bộ không gian lỗi.
- Earl T. Barr, Mark Harman, Phil McMinn, Muzammil Shahbaz, Shin Yoo, *The Oracle Problem in Software Testing: A Survey*, IEEE TSE 41(5), 507–525, 2015. DOI [10.1109/TSE.2014.2372785](https://doi.org/10.1109/TSE.2014.2372785), [metadata](https://dblp.org/rec/journals/tse/BarrHMSY15.html). Oracle là một vấn đề riêng với việc sinh input. Áp dụng: expected output literal, kiểm tra hợp đồng độc lập và ghi rõ Random được hỗ trợ oracle; subject khớp oracle chưa chứng minh cả hai hiểu đúng đặc tả.
- Benjamin Kushigian và cộng sự, *Equivalent Mutants in the Wild: Identifying and Efficiently Suppressing Equivalent Mutants for Java Programs*, ISSTA 2024. DOI [10.1145/3650212.3680310](https://doi.org/10.1145/3650212.3680310), [bản tác giả](https://homes.cs.washington.edu/~rjust/publ/equi_mutants_ems_issta_2024.pdf). Nghiên cứu phân loại tương đương và xây cơ chế suppression có mục tiêu trên Java. Áp dụng: lưu giải thích equivalent và phân biệt với survived; không tự chuyển tỷ lệ equivalent của Java thành giả định cho subject Python.

Danh mục ở `report/references.bib`. Tên Schäfer trong repo đã dùng đúng escape BibTeX `Sch{\"a}fer`; không có lỗi thiếu backslash trong phiên bản đang xét. Nhóm vẫn cần đọc đầy đủ phần thiết kế/threats của các bài trước khi nộp.
