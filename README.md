# CovGen-LLM

Công cụ thực nghiệm sinh test có phản hồi coverage cho bài tập lớn Kiểm chứng và Thẩm định Phần mềm. Chương trình đối tượng là sáu hàm tính giá đơn hàng Python; xem [đặc tả](docs/SUBJECT_SPEC.md) và [kế hoạch ba tuần](docs/PROJECT_PLAN.md).

## Trạng thái

- Chạy được Manual draft, Random, Direct LLM, Coverage-guided LLM và đối chứng lặp `unguided` không feedback.
- Direct/Guided hỗ trợ file exchange và API tự động: OpenAI Responses hoặc Chat Completions tương thích BytePlus. API chỉ được gọi khi chọn backend và đã cấu hình khóa; xem [hướng dẫn API](docs/API_GUIDE.md).
- Đo statement, branch, function coverage; tạo mutant xác định và lưu test phát hiện từng mutant.
- Lưu prompt/response, quyết định xác thực, test pytest, báo cáo JSON/HTML, thời gian và bảng tổng hợp.
- Pilot Manual/Random là kết quả đo thật. Dữ liệu kiểm tra quy trình P3/P4 chỉ tồn tại trong kiểm thử, được gắn `pipeline_test` và bị chặn khỏi bảng nghiên cứu.
- Bộ Manual ban đầu do trợ lý hỗ trợ viết. Cần con người rà soát và ghi nhận nguồn gốc trước khi dùng làm baseline chính thức.
- Đã có [pilot API GPT-6.1 Sol thật](docs/LLM_PILOT_RESULTS.md): một yêu cầu, 30 test hợp lệ, 100% SC/BC/FC, mutation score bảo thủ 88,17%. P4 dùng lại bộ khởi đầu và dừng ngay ở ngưỡng coverage; chưa chứng minh lợi ích feedback.
- [Thiết kế pilot v2](docs/STUDY_V2.md) giới hạn 6 case/lượt, bỏ worked examples trong prompt và thêm đối chứng ngân sách cố định. Người dùng đã cấp tối đa 5 USD; formal chưa chạy vì chưa review độc lập.
- [Dữ liệu pilot v1 được đưa vào Git](results/pilot-v1/) gồm response chuẩn hóa, test, coverage và bảng mutant; có thể tổng hợp lại mà không gọi API. Đây là gói bằng chứng có chọn lọc, không gồm raw provider/ledger/HTML/toàn bộ log mutant.
- [Pilot v2 đã có kết quả thật](docs/PILOT_V2_RESULTS.md): hai seed LLM, đối chứng không feedback, 10 Random seed và mutation cùng 131 mutant. Guided tăng BC nhưng không có mutation score cao hơn Unguided trong mẫu này. [Bảng và dữ liệu cuối](results/pilot-v2-comparison/) được lưu để reviewer tính lại offline.

## Cài đặt và kiểm tra

Python >= 3.10, khuyến nghị dùng môi trường ảo. Nếu đã có `.venv`, bỏ bước tạo:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.lock
.venv/bin/python -m pip install --no-deps -e .
.venv/bin/python -m pytest -q
```

Pip có thể cần tải build dependency setuptools khi cài editable. `requirements.lock` khóa phiên bản runtime được sử dụng khi triển khai; không hứa kết quả generative giống hệt giữa các lần gọi mới LLM.

Mọi lệnh bên dưới chạy tại thư mục gốc của repository. Công cụ cần các thư mục `docs/`, `data/`, `prompts/` cạnh `src/`; hiện hỗ trợ chạy từ checkout này, chưa đóng gói wheel độc lập.

## Chạy pilot không cần LLM

```bash
.venv/bin/python scripts/run_baselines.py --out artifacts/pilot --runs 3 --count 100 --mutation
```

Lệnh chạy một bộ Manual và Random với seed 0, 1, 2; mỗi bộ Random có 100 ứng viên. Mọi phương pháp dùng cùng tập mutant. Kết quả hoàn tất không bị ghi đè khi chạy lại cùng cấu hình; dùng `--out` mới khi cần đo lại thời gian.

```text
artifacts/pilot/
  manual/seed-0/
    manifest.json             # mã băm source, môi trường, tham số
    round-0/candidates.json
    round-0/validation.json
    round-0/execution/
      test_generated.py
      pytest.log
      coverage.json
      htmlcov/index.html
      execution.json
    mutation/mutation.json
    final_suite.json
    history.json
    result.json
  random/seed-0/ ...
  analysis/
    runs.csv
    summary.json
    comparison.md
    coverage.svg
```

Mã băm đảm bảo không gộp kết quả giữa các revision khác nhau. Cấu hình/ngân sách/model khác nhau không được xem là các lần lặp của cùng phương pháp. Các thư mục artifact được gitignore vì có nhiều dữ liệu trung gian; phải lưu và đóng gói riêng khi nộp.

## Sinh test với LLM thật qua file

Nếu dùng API tự động, làm theo [API_GUIDE.md](docs/API_GUIDE.md); phần dưới dành cho trao đổi file thủ công. Cấu hình GPT-6.1 Sol và Seed 2.1 Turbo (`dola-seed-2-1-turbo-260628`) đã sẵn sàng, mỗi cấu hình giới hạn một lượt kiểm tra.

1. Xuất prompt ban đầu cho cả P3/P4:

```bash
.venv/bin/python scripts/run_llm.py --out artifacts/pilot --responses responses --runs 3 --mutation
```

Nếu thiếu phản hồi, lệnh trả `awaiting_response`, không tự tạo kết quả thay thế. Prompt ban đầu P3/P4 của cùng seed giống nhau. Ví dụ seed 0:

```text
artifacts/pilot/direct/seed-0/round-0/prompt.txt
artifacts/pilot/direct/seed-0/round-0/request.json
```

2. Gửi **nguyên văn prompt.txt** đến mô hình đã chọn. Chạy mỗi lượt trong phiên không có test Manual/Random hoặc oracle để tránh rò rỉ dữ liệu. Lưu nguyên văn kết quả gốc của nhà cung cấp bên ngoài envelope nếu cần audit. Lấy `cases` do mô hình trả về và thêm metadata do người thực nghiệm ghi nhận.

3. Tạo `responses/seed-0/round-0.json`, gồm đúng hai trường cấp cao:

```json
{
  "metadata": {
    "origin": "llm",
    "model": "TEN_MO_HINH_VA_PHIEN_BAN_THUC_TE",
    "prompt_sha256": "COPY_TU_REQUEST_JSON",
    "model_config": {"interface": "web", "temperature": null, "notes": "Ghi cấu hình quan sát được"},
    "generation_time_s": null,
    "input_tokens": null,
    "output_tokens": null,
    "cost_usd": null
  },
  "cases": []
}
```

Đây chỉ là **mẫu cấu trúc**, không phải phản hồi thực nghiệm. Thay cases rỗng bằng các case thật; giữ expected output do LLM đề xuất. Không tự sửa để test pass. Không biết thời gian/token/chi phí thì để null; không điền 0. Metadata do người chạy cung cấp và cần đối chiếu log gốc; mã băm prompt không chứng minh phản hồi đến từ nhà cung cấp.

Ví dụ cấu trúc một case (không phải dữ liệu để thay cho kết quả LLM):

```json
{"function":"calculate_tax","inputs":{"amount":101,"category":"standard"},"expected":{"value":10},"objective":"Tax rounding","branch":"standard category"}
```

4. Chạy lại đúng lệnh ở bước 1. P3 kết thúc sau lượt đầu; P4 chạy test, xuất prompt vòng kế tiếp nếu chưa đạt ngưỡng. Đọc `guided/seed-0/round-1/prompt.txt`, bổ sung `responses/seed-0/round-1.json` với prompt hash tương ứng, rồi chạy lại. Lặp đến khi P4 hoàn tất. Thực hiện tương tự cho seed khác.

5. Tổng hợp các phương pháp đã hoàn tất:

```bash
.venv/bin/python -m covgen.cli summarize --input artifacts/pilot --out artifacts/pilot/analysis
```

Run chưa có kết quả không xuất hiện trong bảng. Nếu mới có P1/P2 thì bảng chỉ có P1/P2; không suy diễn kết quả P3/P4.

`summarize` xuất thêm `validation.csv` (số lượng/tỷ lệ quyết định), `rounds.csv` (coverage và nhánh phủ thêm theo vòng), `mutants.csv` (trạng thái và test phát hiện mutant). `summary.json` ghi chênh lệch P3/P4 cùng seed và ID mutant phát hiện thêm/bị mất; không đo mutation thì giữ null. Các phương pháp khác tập mutant hoặc quy tắc equivalent/score bị từ chối. `runs.csv` có số ứng viên, số vòng, thời gian xác thực, token và chi phí; không cộng chi phí hai chiến lược thành hóa đơn khi dùng chung phản hồi.

`statistics.json` có bootstrap CI 95%, Wilcoxon theo cặp LLM với xử lý ties/zeros và p-value Holm; Direct–Random dùng bootstrap/permutation độc lập. Dưới hai mẫu thì không tính CI/p-value; pilot ít mẫu chỉ có ý nghĩa thăm dò. Xem giả định và cách ghép cặp trong [STUDY_V2.md](docs/STUDY_V2.md).

Phân tích pilot theo RQ1–RQ6 nằm ở [PILOT_RQ_ANALYSIS.md](docs/PILOT_RQ_ANALYSIS.md). Có thể phân tích lại artifact cũ vào một thư mục mới mà không gọi API; source hash của lần đo gốc được giữ nguyên, hash mã tổng hợp được ghi riêng. Sau khi mã nguồn thay đổi, chạy thí nghiệm mới cần `--out` mới; không sửa manifest cũ để bỏ qua kiểm tra revision.

Tùy chỉnh một run:

```bash
.venv/bin/python -m covgen.cli run --method guided --seed 0 --responses responses/seed-0 --out artifacts/custom --case-limit 30 --max-rounds 5 --target 95 --patience 2 --mutation
```

Giới hạn là số case/lượt, số lượt và timeout; file mode không kiểm soát được ngân sách token bên dịch vụ. Cần đặt ngân sách token/tiền ở quy trình gọi nhà cung cấp và ghi nhận riêng. Thời gian chờ người dùng nhập file không được tính là thời gian sinh của LLM. P4 cộng cả chi phí/thời gian sinh test ban đầu và các vòng bổ sung; thiếu một lượt thì tổng tương ứng là null.

## Mutation và rà soát tương đương

Engine nhỏ tạo một sửa đổi mỗi mutant: quan hệ, số học, logic, hằng integer tăng 1, boolean literal và statement deletion trên các câu lệnh đơn thực thi. Subject hiện tạo 131 mutant, gồm 42 deletion. Boolean literal operator có kiểm thử nhưng không có vị trí áp dụng trên subject này (N/A); không tự tạo nhánh giả. Pilot lịch sử dùng engine cũ với 93 mutant, không so score hai catalog như cùng một phép đo. Chi tiết phạm vi và giới hạn ở [STUDY_V2.md](docs/STUDY_V2.md).

```bash
.venv/bin/python -m covgen.cli review-template --out artifacts/mutation-review.json
```

Xem catalog và `mutation/mutation.json`. Chỉ thêm ID vào object `equivalent` khi có giải thích bằng hợp đồng/miền đầu vào, ví dụ `"id": "Lý do tương đương đã được rà soát"`. Tất cả phương pháp phải dùng cùng file review và source hash. Chạy lại với `--review artifacts/mutation-review.json` và thư mục `--out` mới; thay review làm thay đổi cấu hình.

`mutation_score_conservative` = killed / (mutant cú pháp hợp lệ − equivalent đã rà soát). Mutant chưa rõ tương đương vẫn ở mẫu số; timeout/error không được tính là killed. Vì vậy đây là ước lượng bảo thủ, chưa phải score đã xác nhận loại mọi equivalent. Các trạng thái not_covered, survived, invalid, timeout, execution_error được giữ riêng. Khả năng tương đương phải được nhóm rà soát trước kết luận cuối.

## Chuyển từ pilot sang chính thức

Sau khi nhóm đã duyệt đặc tả, oracle, nguồn gốc P1, model/config, prompt, mutant và ngân sách:

1. Ghi người review thật vào `data/manual_provenance.json`; giữ nguồn gốc trợ lý hỗ trợ nếu đúng. Muốn baseline hoàn toàn do người tự thiết kế cần viết bộ khác độc lập, không chỉ đổi nhãn.
2. Khóa source/môi trường:

```bash
.venv/bin/python -m covgen.cli freeze --out experiments/lock.json
```

3. Mỗi lệnh chính thức dùng `--phase formal --lock experiments/lock.json --out artifacts/formal`. Script `scripts/run_study.py` hỗ trợ cả hai phase và chỉ in lệnh nếu không có `--execute`; dùng kế hoạch formal đã chốt cùng `--lock`. Khóa **trước khi gọi LLM mới**; không chọn lại pilot tốt nhất làm lần chạy chính thức. `experiments/formal-v2.draft.json` mới là bản nháp, chưa được khóa.
4. Formal Manual đòi hỏi người review được ghi nhận; formal P3/P4 từ chối metadata `pipeline_test`. Mô hình và model_config phải giữ cố định giữa các vòng.
5. Tổng hợp bằng `summarize --phase formal --input artifacts/formal --out artifacts/formal/analysis`.

## Tài liệu và giới hạn

- [Tổng quan 5 công trình](docs/RELATED_WORK.md).
- [Khung báo cáo sáu chương](report/REPORT.md).
- [Giao thức thí nghiệm và checklist](docs/EXPERIMENT_PROTOCOL.md).
- [Kịch bản demo](docs/DEMO.md).
- [Tiến độ triển khai](docs/PROGRESS.md).
- [Thiết kế pilot v2, đối chứng và thống kê](docs/STUDY_V2.md).
- [Biểu mẫu review độc lập](docs/INDEPENDENT_REVIEW.md).

Tổng hợp lại bằng chứng được lưu trong Git (không cần khóa/API):

```bash
.venv/bin/python -m covgen.cli summarize --input results/pilot-v1 --out artifacts/reviewer-pilot-v1
```

Xuất một tập kết quả mới để review bằng `scripts/export_evidence.py --input artifacts/TEN_RUN --out results/TEN_GOI_MOI`. Script dùng allowlist tệp, giữ hash đo gốc và xuất manifest checksum; thư mục đích phải mới. Chỉ công bố dữ liệu thật, không xuất fixture kiểm thử vào bảng nghiên cứu.

Một subject tự xây dựng có giới hạn khái quát; oracle và subject cùng được trợ lý hỗ trợ có thể cùng hiểu sai đặc tả. P4 có thêm lượt gọi nên P4–P3 cơ bản đánh giá cả quy trình lặp, chưa tách tác dụng riêng của feedback. Random là uniform theo miền công bố, không phải search-based generator. SC dùng executable lines của Coverage.py, BC không phải MC/DC. FC có thể sớm đạt 100% vì total gọi nhiều hàm, nên cần xét BC và mutation.
