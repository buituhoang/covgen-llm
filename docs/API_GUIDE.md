# Chạy LLM qua API

## Quyết định hiện tại

Pilot đầu tiên đã hoàn tất một lượt GPT-6.1 Sol: 2323 input token, 2903 output token, ước tính 0,034836 USD; xem [kết quả pilot](LLM_PILOT_RESULTS.md). Sau review mới, người dùng đã cấp **tối đa 5 USD tổng cho pilot và formal**, rồi xác nhận **chưa review độc lập, tiếp tục pilot**. Formal chưa được thực hiện. Thiết kế và giới hạn pilot mới ở [STUDY_V2.md](STUDY_V2.md). Khóa được cấu hình riêng trong `.env`; không dùng kết quả test HTTP mô phỏng làm dữ liệu nghiên cứu.

Kiểm tra API trong phiên hiện tại: model access HTTP 200; generation HTTP 200, `completed`, 11 input + 5 output token, estimate 0,000072 USD. API sử dụng được tại thời điểm kiểm tra; không suy ra ngày hết hạn tương lai hoặc số dư tài khoản. Health check tách riêng khỏi kết quả nghiên cứu tại `responses/budget-20261220/healthcheck.json` và tính trong ngân sách mới.

Hỗ trợ hai giao thức text generation không streaming:

| Cấu hình | Giao thức | Thông tin đã xác minh |
|---|---|---|
| `experiments/api.openai-gpt61.example.json` | OpenAI Responses | ID `gpt-6.1-sol`, reasoning medium, JSON mode, không gửi temperature |
| `experiments/api.byteplus-seed21.example.json` | Chat Completions | Seed 2.1 Turbo: `dola-seed-2-1-turbo-260628`, base URL Singapore |

Nguồn: [model GPT-6.1 Sol](https://developers.openai.com/api/docs/models/gpt-6.1-sol), [quickstart](https://developers.openai.com/api/docs/quickstart), [Responses](https://developers.openai.com/api/reference/resources/responses/methods/create), [JSON mode](https://developers.openai.com/api/docs/guides/structured-outputs), [BytePlus Chat API](https://docs.byteplus.com/en/docs/ModelArk/chat-api), [BytePlus catalog](https://docs.byteplus.com/en/docs/modelark/model-list).

Không gửi tools/tool calling, không cho mô hình truy cập oracle hay chạy shell. Mỗi lượt gửi prompt độc lập; P4 tự thêm coverage feedback vào prompt tiếp theo.

## 1. Cấu hình khóa tại máy

```bash
cp .env.example .env
```

Mở `.env` trong IDE và điền khóa của nhà cung cấp đang dùng. Không gửi khóa trong chat và không thêm `.env` vào Git. Công cụ đọc biến môi trường trước, rồi lấy một giá trị literal từ `.env` ở thư mục gốc. Không thực thi shell hoặc nội suy `$()`/`${...}` trong file này.

```dotenv
OPENAI_API_KEY=gia_tri_khoa_tren_may_ban
ARK_API_KEY=
```

Đoạn trên là cấu trúc minh họa, không phải khóa thật. Có thể dùng biến môi trường thay file `.env` khi chạy lệnh trong chính terminal đã export khóa.

## 2. Một lượt kiểm tra GPT-6.1 Sol

Cấu hình mẫu giới hạn `max_calls=1`, `max_output_tokens=16384`, `timeout_s=180`. Giới hạn output bao gồm reasoning theo giao thức API; đầu ra có thể bị cắt nếu không đủ token. Đây là tham số pilot, không khẳng định là cấu hình tối ưu.

Sau khi có khóa, lệnh sau chỉ chạy P3 một seed, có đo coverage và mutation:

```bash
.venv/bin/python -m covgen.cli run --method direct --seed 0 --backend api --api-config experiments/api.openai-gpt61.example.json --api-ledger responses/gpt61/api-usage.json --responses responses/gpt61/seed-0 --out artifacts/api-gpt61-check --mutation
```

Đây là một lượt API mới tối đa, không có paid retry tự động. Lệnh dùng thư mục mới vì pilot baseline cũ thuộc revision trước khi bổ sung adapter API; không gộp trực tiếp hai revision.

Sau khi hoàn tất, xem:

- `responses/gpt61/seed-0/round-0.api-request.json`: URL và payload, không có Authorization/key.
- `responses/gpt61/seed-0/round-0.api-raw.json`: phản hồi JSON nguyên bản từ nhà cung cấp.
- `responses/gpt61/seed-0/round-0.json`: envelope/cases/metadata đã chuẩn hóa.
- `responses/gpt61/api-usage.json`: từng yêu cầu thực tế, trạng thái, latency, usage và ước tính chi phí.
- `artifacts/api-gpt61-check/direct/seed-0/round-0/validation.json`: ứng viên sai schema/oracle, trùng, được chấp nhận.
- `artifacts/api-gpt61-check/direct/seed-0/result.json`: coverage, mutation, thời gian và dữ liệu cuối.

Nếu mô hình trả JSON lỗi, từ chối hoặc bị cắt, raw và usage vẫn được giữ khi đã nhận được. Không có `result.json` hoàn tất trong trường hợp lỗi; không diễn giải thất bại như một lượt miễn phí. Nếu HTTP timeout thì kết quả thanh toán có thể chưa biết, cần đối chiếu dashboard trước khi quyết định một lượt thử mới.

## 3. Ngân sách và chi phí

`max_calls` là giới hạn số yêu cầu **trong ledger chỉ định**, chia sẻ giữa seed và phương pháp; cả attempt failed/in_flight cũng chiếm một lượt. `max_output_tokens` giới hạn output mỗi yêu cầu, còn `max_prompt_bytes` chặn prompt quá lớn ở phía công cụ. Đây không phải hạn mức USD cứng hay giới hạn tổng input token ở nhà cung cấp.

Ledger dùng file lock trên Linux để chống hai tiến trình vượt cap vì cùng đọc số dư. Phản hồi cache phải khớp prompt hash, provider, protocol, URL, model và tham số sinh. P3/P4 cùng seed dùng lại round-0 một lần, không gửi hai yêu cầu cho bộ khởi đầu.

Chạy lại cùng run hoàn tất đọc kết quả có sẵn. Run đang dang dở dùng lại raw/response cache; không tự gọi lại một request đã failed hoặc có kết quả không rõ. Muốn thử lại có chủ ý, dùng cache path mới và **giữ ledger cũ** để lượt lỗi vẫn nằm trong tổng số yêu cầu được phép. Không xóa ledger để che số lượt đã sử dụng.

`cost_usd` giữ null khi không có số tiền thực tế do nhà cung cấp xác nhận. `estimated_cost_usd` tính từ usage và đơn giá cấu hình, có xử lý cached input và hai thời hạn cache-write nếu API cung cấp đủ dữ liệu. Thiếu usage/rate/breakdown cần thiết thì estimate cũng là null.

Cấu hình OpenAI mẫu dùng đơn giá Standard cho prompt không vượt ngưỡng long-context, được đối chiếu khi triển khai: input 2 USD/M, output 10 USD/M, cached read 0,10 USD/M; cache write 30 phút 2,50 USD/M và 12 giờ 5 USD/M. Công thức lấy ordinary input = input − cached read − cache write để không tính trùng. Các tier/region/chiết khấu/hóa đơn thực tế có thể khác; cần xác nhận đơn giá tài khoản trước khi tăng cap. Nguồn: [model pricing](https://developers.openai.com/api/docs/models/gpt-6.1-sol), [cache accounting](https://developers.openai.com/api/docs/guides/prompt-caching).

Khi phân tích từng phương pháp, P4 tính cả chi phí khởi tạo dù round-0 dùng cache chung P3. **Không cộng tổng các hàng P3 và P4 để tính tiền thực chi**, vì sẽ đếm bộ khởi đầu hai lần; ledger mới là danh sách các yêu cầu thực tế duy nhất. Pilot đầu tiên đã xác minh P4 dùng cache và ledger vẫn chỉ có một attempt.

## 4. Mở rộng sau khi đã xem lượt đầu

Chỉ tăng số lượt theo ngân sách tiếp theo được người dùng chốt. Copy cấu hình mẫu sang file khác, đặt cap phù hợp, dùng `--out` mới khi thay cấu hình và tiếp tục chỉ định cùng ledger/cache nếu vẫn là pilot đó. Chẳng hạn 3 seed × (1 lượt đầu + tối đa 5 lượt bổ sung) có tối đa 18 yêu cầu khi P3/P4 chia sẻ round-0. Đây là phép đếm lượt, không phải cam kết giá tiền.

Script batch đã hỗ trợ API:

```bash
.venv/bin/python scripts/run_llm.py --backend api --api-config experiments/api.openai-gpt61.example.json --api-ledger responses/gpt61/api-usage.json --responses responses/gpt61 --out artifacts/api-gpt61-check --runs 1 --mutation
```

Với cap=1, P3 có thể hoàn tất; P4 sẽ dừng `budget_exhausted` nếu cần lượt bổ sung. Chương trình giữ history, không tạo kết quả P4 giả. Khi chạy đủ ngân sách sau này, dùng cấu hình/out mới tương thích và giữ ledger như mô tả trên.

Muốn bảng so sánh P1–P4 trên phiên bản adapter mới, chạy lại baseline trong cùng cây kết quả sau khi khóa cấu hình. Không tái sử dụng bảng từ revision cũ bằng cách sửa hash.

## 5. Seed 2.1 Turbo

Đã đối chiếu [danh mục BytePlus](https://docs.byteplus.com/en/docs/modelark/model-list): model ID là `dola-seed-2-1-turbo-260628`. Mẫu dùng region Singapore và base URL `https://ark.ap-southeast.bytepluses.com/api/v3`.

Cấu hình `ARK_API_KEY` và xác nhận tài khoản đã kích hoạt model ở region tương ứng. Nếu tài khoản dùng inference endpoint ID riêng, thay trường model bằng ID đó. Adapter dùng `max_completion_tokens`; mẫu giữ `json_mode=false` và yêu cầu JSON trong prompt. Các tùy chọn thinking/reasoning_effort/temperature có thể cấu hình sau pilot. Chưa đưa đơn giá Seed vào config; cần xác nhận đúng route và mức giá tài khoản trước khi tính cost.

## Kiểm chứng phần tích hợp

Test transport được mô phỏng hoàn toàn: xác minh hai giao thức, cache P3/P4, giới hạn request sau restart, lỗi/truncation không tự retry, không ghi key vào log, kết quả P4 sau feedback, cost cache read/write và đọc `.env` không thực thi shell. Không có kết quả provider thật hoặc khoản phí phát sinh từ các test này.
