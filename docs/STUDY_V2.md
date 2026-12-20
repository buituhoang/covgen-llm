# Thiết kế pilot v2 và đối chứng feedback

## Quyết định trước khi gọi API mới

Pilot cũ có 30 case và đạt 100% BC ngay từ Direct. Pilot v2 dùng hai seed liên tiếp 0, 1, giới hạn 6 case mỗi lượt; `--spec-mode contract` chỉ gửi phần hợp đồng API, bỏ bảng worked examples và phần thảo luận oracle phía sau. Mã subject và hợp đồng nghiệp vụ giữ nguyên. Không cắt test đã sinh, không chọn riêng seed kém.

`experiments/pilot-v2.json` khai báo hai lượt bổ sung cố định. P4 dùng `--fixed-rounds` nên không dừng sớm ở target/patience trong thiết kế này. Pilot kiểm tra ceiling và định dạng/usage trước; đo coverage được ưu tiên, mutation của pilot API sẽ được chạy sau bằng cache trên cùng source nếu cần. Đây là pilot, chưa có cấu hình formal đã khóa.

Người dùng đã cấp tối đa **5 USD tổng cho pilot và formal** trong phiên làm việc này. Health check API trả 200 ở cả model access và generation, dùng 11 input + 5 output token, estimate 0,000072 USD. Không biết ngày hết hạn tương lai hay số dư tài khoản từ health check này.

Người dùng sau đó xác nhận chưa review độc lập và yêu cầu tiếp tục pilot. Formal chưa chạy. Pilot hai seed đã tránh trần coverage; giai đoạn ablation tiếp theo giữ nguyên cả hai seed và model/prompt/config sinh, thêm đúng bốn continuation không feedback. `api.pilot-v2-ablation.json` nâng cap ledger từ 6 lên 10 (tính cả sáu request trước), trần dự phòng tổng khoảng 2,3192 USD theo công thức dưới. Giới hạn chi phí 5 USD vẫn được giữ; không có retry hoặc thay model âm thầm. Kết quả tại [PILOT_V2_RESULTS.md](PILOT_V2_RESULTS.md).

Cấu hình `experiments/api.pilot-v2.json` giới hạn sáu yêu cầu dùng chung ledger, 8192 output token/yêu cầu và 30000 byte prompt. Với đơn giá Standard đã đối chiếu tại [trang model](https://developers.openai.com/api/docs/models/gpt-6.1-sol), dùng dự phòng tối đa 5 USD/M input/cache-write và 10 USD/M output: sáu lượt có trần dự phòng khoảng 1,39152 USD khi lấy một token cho mỗi byte prompt. Đây là dự phòng phía client cho prompt text, không phải hóa đơn hoặc cam kết mức phí tài khoản. Không tự tăng cap, không bật fast/ultrafast/region premium; chi phí thực tế vẫn cần dashboard xác nhận. Ledger mới ghi mọi yêu cầu; health check được giữ riêng trong `responses/budget-20261220/healthcheck.json`.

## Đối chứng không feedback

Method `unguided` dùng chung đúng phản hồi round 0 của Direct/Guided; continuation có cache riêng `seed-N/unguided/round-R.json`. Các vòng sau chỉ nhận source/spec, lời nhắc sinh thêm và các case đã chấp nhận. Không nhận coverage, missing arcs hay chi tiết validation. Các phương pháp cùng dùng validator; danh sách accepted vẫn cho biết case nào được giữ.

Để so sánh Guided–Unguided, dùng cùng `case_limit`, `max_rounds`, spec mode, model/config/token cap và `--fixed-rounds`. Công cụ từ chối bảng ablation nếu khác giới hạn hoặc không chung phản hồi khởi tạo. Ngân sách bằng nhau về số lượt và số ứng viên tối đa; prompt feedback dài hơn nên token/cost thực tế có thể khác, phải báo riêng. `formal-v2.draft.json` dự kiến 10 seed và tối đa 50 request mới: mỗi seed một lượt chung, hai guided, hai unguided. Đây là bản nháp; chưa chạy hoặc freeze khi thiếu review độc lập.

Xem lệnh trước khi chạy:

```bash
.venv/bin/python scripts/run_study.py --plan experiments/pilot-v2.json --out artifacts/pilot-v2 --responses responses/pilot-v2 --api-config experiments/api.pilot-v2.json
```

Chỉ `--execute` mới chạy; file mode tạm dừng nếu thiếu phản hồi, API mode tạm dừng nếu hết cap. Chạy tuần tự, P1 đúng một lần, các seed theo thứ tự. Formal cần `--lock` và metadata review P1 thực tế. Không gán thời gian thiết kế P1 hoặc tên người review khi chưa có.

## Thống kê đã định nghĩa

`statistics.json` xuất delta trung bình/trung vị, percentile bootstrap CI 95% với 10000 resample, RNG seed 2026. Guided–Direct và Guided–Unguided resample theo seed block. Wilcoxon hai phía bỏ zero theo quy ước Wilcox, dùng average rank cho ties và tính phân phối tất cả dấu bằng quy hoạch động; không dùng xấp xỉ chuẩn. Dấu giả định độc lập giữa các seed và phân phối delta đối xứng dưới null. Xem [ghi chú SciPy về zeros/ties và sign permutations](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html).

Direct–Random dùng bootstrap độc lập và permutation nhãn Monte Carlo của chênh lệch trung bình, không ghép cặp chỉ vì cùng số seed. P-value dùng hiệu chỉnh cộng một; Holm điều chỉnh trên các phép kiểm định có đủ dữ liệu trong cùng output. CI không hiệu chỉnh cho nhiều so sánh. Dưới hai quan sát mỗi nhóm/cặp thì CI/p-value để null; dưới 10 ghi `small_sample`. Pilot là exploratory; CI suy biến ở ceiling không chứng minh chắc chắn không có hiệu ứng.

## Mutation và phạm vi áp dụng

Engine mới tạo **131 mutant**, trong đó **42 statement deletion**, mở rộng khỏi bốn `+=/-=` trước đây. Deletion áp dụng Assign/AnnAssign/AugAssign, Return, Raise, Assert, Delete, Break, Continue và expression không phải literal/docstring; không xóa toàn hàm hoặc toàn khối điều khiển. Vẫn là một sửa đổi/mutant, giữ số dòng và báo riêng invalid/not_covered/timeout/error.

Boolean literal replacement đã có và được kiểm thử True↔False. Subject hiện không có literal boolean, nên số vị trí áp dụng là **0**; boolean input `damaged` không phải literal trong source. Không thêm nhánh giả để tạo mutant. Bảng operator cần ghi N/A này; chưa thể nói đã đo đủ cả năm nhóm trên subject hiện tại. Muốn có số liệu boolean mutation phải chọn subject phù hợp trước freeze và chạy lại toàn bộ phương pháp.

Pilot cũ vẫn có mẫu số 93. Không so sánh score 93 và 131 như cùng tập lỗi, không sửa hash cũ. Bộ test LLM cũ có thể được replay trên engine mới để audit, nhưng không làm tăng số lượt sinh LLM hoặc biến thành formal. Hướng dẫn review thật tại [INDEPENDENT_REVIEW.md](INDEPENDENT_REVIEW.md).
