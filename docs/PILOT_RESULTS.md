# Kết quả pilot baseline

Đây là phép đo thật từ công cụ hiện tại, **chưa phải thực nghiệm chính thức và chưa có LLM thật**. Kết quả gốc ở `artifacts/pilot/`, môi trường/source hash trong mỗi manifest. Manual là bộ do trợ lý hỗ trợ xây dựng, chưa được thành viên độc lập xác nhận. Random được cấp oracle tham chiếu.

Lệnh chạy:

```bash
.venv/bin/python scripts/run_baselines.py --out artifacts/pilot --runs 3 --count 100 --mutation
```

| Phương pháp | Seed | Ứng viên | Test cuối | SC % | BC % | FC % | Mutant killed / 93 | Score bảo thủ % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Manual draft | 0 | 38 | 38 | 100.00 | 100.00 | 100.00 | 81 | 87.10 |
| Random | 0 | 100 | 96 | 89.47 | 85.71 | 100.00 | 59 | 63.44 |
| Random | 1 | 100 | 100 | 90.79 | 85.71 | 100.00 | 60 | 64.52 |
| Random | 2 | 100 | 97 | 89.47 | 85.71 | 100.00 | 67 | 72.04 |

Random trung bình có 97,67 test, SC 89,91%, BC 85,71%, FC 100%, score bảo thủ 66,67%. Số ứng viên và số test cuối khác nhau do dedup. Không suy ra 3 lần này đủ đại diện phân phối tất cả seed.

## Vì sao 100% coverage vẫn bỏ sót mutant?

Manual chạy mọi nhánh theo Coverage.py nhưng còn 12 mutant sống. Một số ví dụ:

- SAVE10: trần giảm 100000 → 100001. Case gold với subtotal 2000000 không phát hiện vì làm tròn giảm tier che mất khác biệt 1 VND. Tier regular làm khác biệt lộ ra.
- FLAT50: 50000 → 50001. Case silver cho cùng đầu ra do làm tròn; regular ở đúng ngưỡng phân biệt được.
- Reduced tax: mẫu số 100 → 101. Case amount=19 đều trả 0 nên không phát hiện; amount=20 phân biệt được.
- Refund: đã chạy nhánh hợp lệ/không hợp lệ nhưng chưa có paid=0, returned=0, returned=paid hoặc days=0 để phát hiện các thay đổi điều kiện biên.
- Shipping weight > 2 → >= 2 là tương đương theo hợp đồng: tại weight=2 phần phí cộng thêm bằng 0, các giá trị khác không đổi hành vi.

`data/survivor_witnesses.json` chứa các case hậu kiểm riêng để phân biệt 11 mutant còn lại. Chúng **không được tự động thêm vào P1** hoặc đưa cho LLM. Script `scripts/check_witnesses.py` kiểm tra chúng pass trên bản gốc và fail trên từng mutant; bằng chứng nằm trong `artifacts/survivor-review/evidence.json` sau khi chạy.

`experiments/mutation_review.json` ghi chứng minh cho một equivalent mutant. Bảng pilot trên giữ nguyên mẫu số 93 của lần đo ban đầu, chưa áp dụng review để tránh âm thầm thay đổi kết quả. Muốn có bảng score đã áp dụng review, chạy lại **mọi phương pháp** với cùng review trong thư mục mới và công bố chính sách mẫu số.

## Chưa thể kết luận

Pilot này xác nhận công cụ chạy được và minh họa giới hạn coverage. Chưa trả lời được Direct/Guided tốt hơn Random hay không, mức tăng coverage qua vòng LLM, hoặc hiệu quả chi phí. P3/P4 đã có prompt seed 0–2 và đang chờ phản hồi mô hình thật.
