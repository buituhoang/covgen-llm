# Tiến độ

## Đã thực hiện

- Đặc tả sáu hàm nghiệp vụ và miền dữ liệu; chương trình đối tượng Python.
- Oracle riêng dùng công thức/bảng tra, không gọi subject.
- 38 case Manual draft có giá trị literal; Random theo seed và phân phối công bố.
- Hai chiến lược LLM qua file: xuất prompt, kiểm tra hash, tạm dừng/tiếp tục, phản hồi nhánh và điều kiện dừng.
- API tự động cho Responses/Chat Completions: cache chung P3/P4, ledger request cap, raw response, latency/usage và ước tính cost tách khỏi hóa đơn.
- Cấu hình GPT-6.1 Sol và Seed 2.1 Turbo (`dola-seed-2-1-turbo-260628`) đã chuẩn bị. Đã chạy một lượt GPT thật; P3/P4 dùng chung phản hồi seed 0, có usage/cost estimate và mutation. Xem `LLM_PILOT_RESULTS.md`.
- Phân loại schema/oracle/duplicate, giữ expected output gốc.
- Pytest subprocess, JSON/HTML coverage, đo function calls thực tế.
- 93 mutant xác định, log test kill, phân biệt timeout/error/not-covered/equivalent.
- Script pilot, CSV/thống kê/biểu đồ SVG, snapshot source và chặn trộn revision/config.
- Kiểm thử quy trình gồm hồi quy coverage, sai assertion và dừng/tiếp tục LLM; đã chạy thành công.
- Pilot Manual + 3 Random có mutation; xem `PILOT_RESULTS.md`.
- Tổng quan ban đầu 5 công trình có liên kết nguồn; khung báo cáo sáu chương và kịch bản demo.
- Có 30 test LLM thật cho seed 0: SC/BC/FC=100%, score bảo thủ 88,17%. P4 dừng ngay sau khởi tạo; các seed khác và BytePlus chưa chạy API.
- Bổ sung export `validation.csv`, `rounds.csv`, `mutants.csv`, chênh lệch mutant theo cặp và số liệu thời gian/chi phí; chặn so sánh khác catalog/equivalence policy trước khi ghi bảng. Tổng hợp lại artifact cũ vào `analysis-rq/`, giữ revision đo gốc và ghi riêng hash mã phân tích.
- Có [phân tích pilot RQ1–RQ6](PILOT_RQ_ANALYSIS.md), cập nhật chương kết quả; 85 kiểm thử qua sau phần mở rộng phân tích. Không gọi thêm API và không đổi pilot thành formal.

## Cần thực hiện tiếp

1. Thành viên nhóm rà soát đặc tả/oracle và nguồn gốc P1; ghi người review thực tế.
2. Xem kết quả một lượt GPT-6.1 Sol trước: 0,034836 USD ước tính, 100% coverage ngay từ Direct. Lựa chọn BytePlus đã được sửa thành Seed 2.1 Turbo.
3. Chốt cấu hình pilot để xử lý trần coverage rồi xác định ngân sách lượt tiếp theo; chưa gọi thêm khi mới được cho phép một lượt.
4. Chốt cấu hình, review mutant và freeze trước khi chạy chính thức. Không chỉ đổi nhãn pilot thành formal.
5. Thực nghiệm lặp và kiểm chứng các quan sát pilot RQ1–RQ6; hoàn thiện tài liệu nền tảng/BibTeX và kết luận báo cáo chính thức.
6. Tái lập bởi thành viên khác, chụp kết quả thực tế, diễn tập demo và đóng gói artifact nộp.

## Điều chỉnh so với kế hoạch

- Dùng mutation engine nhỏ có thể audit thay mutmut; tập operator giới hạn được công bố.
- Hợp đồng refund được đơn giản hóa; ghi rõ trong đặc tả và báo cáo.
- Giữ file exchange và đã chạy API thật một lượt. Các baseline pilot cũ giữ nguyên revision cũ; chạy lại P1/P2 cùng revision khi lập bảng với API mới.
- P1 do trợ lý hỗ trợ, không gọi là baseline tự thiết kế độc lập của con người. Muốn chứng minh baseline human-authored cần thiết kế/ghi chép riêng.
