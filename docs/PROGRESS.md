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
- Engine lịch sử dùng 93 mutant; engine mới dùng 131, gồm 42 statement deletion. Có BooleanLiteral replacement nhưng subject không có literal boolean (N/A); log test kill và trạng thái vẫn tách riêng.
- Script pilot, CSV/thống kê/biểu đồ SVG, snapshot source và chặn trộn revision/config.
- Kiểm thử quy trình gồm hồi quy coverage, sai assertion và dừng/tiếp tục LLM; đã chạy thành công.
- Pilot Manual + 3 Random có mutation; xem `PILOT_RESULTS.md`.
- Tổng quan ban đầu 5 công trình có liên kết nguồn; khung báo cáo sáu chương và kịch bản demo.
- Pilot đầu có 30 test LLM thật cho seed 0: SC/BC/FC=100%, score bảo thủ 88,17%. P4 dừng ngay sau khởi tạo. Pilot v2 bên dưới đã chạy thêm hai seed; BytePlus vẫn chưa chạy API.
- Bổ sung export `validation.csv`, `rounds.csv`, `mutants.csv`, chênh lệch mutant theo cặp và số liệu thời gian/chi phí; chặn so sánh khác catalog/equivalence policy trước khi ghi bảng. Tổng hợp lại artifact cũ vào `analysis-rq/`, giữ revision đo gốc và ghi riêng hash mã phân tích.
- Có [phân tích pilot RQ1–RQ6](PILOT_RQ_ANALYSIS.md), cập nhật chương kết quả; 85 kiểm thử qua sau phần mở rộng phân tích. Không gọi thêm API và không đổi pilot thành formal.
- Sau review tiếp theo: bổ sung `unguided`, cấu hình 6 case/contract prompt/fixed rounds, batch plan runner, bootstrap CI và signed-rank exact sign permutations với ties/zeros; Direct–Random dùng mẫu độc lập. Đã có 96 kiểm thử qua.
- [Pilot v2 thật](PILOT_V2_RESULTS.md) đã chạy hai seed và đối chứng không feedback, tổng 10 request mới, estimate 0,1494925 USD (+ health check 0,000072 USD). BC Guided 92,86%/91,07%, Direct 57,14%/58,93%, Unguided 83,93%/83,93%. Không phải formal; mẫu nhỏ chưa có ý nghĩa thống kê.
- `results/pilot-v1/` và `results/pilot-v2-ablation/` đưa bằng chứng đo thật vào Git theo allowlist, kèm checksum và bảng có thể tính lại offline. Không gồm toàn bộ archive/raw provider; phải lưu riêng khi nộp.
- Bổ sung ba nguồn chuyên sâu về mutation/oracle và biểu mẫu review độc lập; xác nhận BibTeX Schäfer đã có escape đúng, không sửa tên tác giả/commit để giả đóng góp.
- Đã hoàn tất pilot CPU: Manual một bộ, Random seed 0–9 và mutation cho hai seed D/G/U trên cùng revision/catalog 131. Bảng cuối trong `results/pilot-v2-comparison/`: mean mutation Direct 52,67%, Guided 79,01%, Unguided 80,15%, Random 69,01%, Manual draft 90,08%. Guided có BC cao hơn Unguided nhưng mutation không cao hơn; không chọn bỏ seed bất lợi. Kèm checksum, thống kê và trường hợp mutant cụ thể trong kết quả v2.

## Cần thực hiện tiếp

1. Thành viên nhóm rà soát đặc tả/oracle và nguồn gốc P1; ghi người review thực tế.
2. Nhóm kiểm tra bảng pilot v2 đã hoàn tất, nhất là kết quả Guided BC cao hơn nhưng mutation thấp hơn Unguided ở seed 1; giữ cả trường hợp bất lợi trong báo cáo.
3. Pilot mới đã tránh ceiling; xem cả hai seed, đối chứng và lỗi còn thiếu trước khi quyết định cấu hình formal. Ngân sách mới tối đa 5 USD đã được cấp, nhưng người dùng xác nhận chưa review độc lập nên chỉ tiếp tục pilot.
4. Chốt cấu hình, review mutant và freeze trước khi chạy chính thức. Không chỉ đổi nhãn pilot thành formal.
5. Thực nghiệm lặp và kiểm chứng các quan sát pilot RQ1–RQ6; hoàn thiện tài liệu nền tảng/BibTeX và kết luận báo cáo chính thức.
6. Tái lập bởi thành viên khác, chụp kết quả thực tế, diễn tập demo và đóng gói artifact nộp.

## Điều chỉnh so với kế hoạch

- Dùng mutation engine nhỏ có thể audit thay mutmut; tập operator giới hạn được công bố.
- Hợp đồng refund được đơn giản hóa; ghi rõ trong đặc tả và báo cáo.
- Giữ file exchange và đã chạy API thật một lượt. Các baseline pilot cũ giữ nguyên revision cũ; chạy lại P1/P2 cùng revision khi lập bảng với API mới.
- P1 do trợ lý hỗ trợ, không gọi là baseline tự thiết kế độc lập của con người. Muốn chứng minh baseline human-authored cần thiết kế/ghi chép riêng.
