# Đặc tả chương trình đối tượng v1

Đây là chương trình nghiệp vụ giả định phục vụ thực nghiệm, không phải quy định thương mại thực tế. Mọi phép tính tiền dùng số nguyên VND. Input đi qua schema của công cụ; các trường sai kiểu JSON, boolean thay integer và trường thừa bị loại ở lớp schema, không thuộc miền hợp đồng của subject. Giá trị ngoài miền nghiệp vụ đúng kiểu thuộc phạm vi kiểm thử và gây `ValueError`.

## Hợp đồng API

1. `calculate_subtotal(items) -> int`
   - `items`: list các object đúng hai trường `price`, `quantity`, đều integer.
   - Giá >= 0, số lượng từ 1 đến 100. Sai miền gây ValueError.
   - Tổng là Σ price × quantity; giỏ rỗng có tổng 0.
2. `apply_discount(subtotal, coupon, customer_tier) -> int`
   - Kết quả là **tiền hàng sau giảm**, không phải số tiền được giảm.
   - subtotal >= 0; tier là `regular`, `silver`, `gold`; coupon là `NONE`, `SAVE10`, `FLAT50`. Giá trị khác gây ValueError.
   - NONE: không giảm coupon. SAVE10: subtotal >= 200000, giảm floor(subtotal/10), tối đa 100000. FLAT50: subtotal >= 500000, giảm 50000. Không đạt ngưỡng: giảm coupon 0.
   - Tiếp tục giảm theo tier trên số tiền còn lại: regular 0%, silver 3%, gold 5%; làm tròn xuống số tiền giảm. Kết quả không âm.
3. `calculate_shipping(subtotal, region, weight) -> int`
   - subtotal >= 0; region là `local`, `remote`; weight là số nguyên kg từ 1 đến 30. Ngoài miền gây ValueError.
   - Dùng subtotal **sau giảm giá**. Miễn phí nếu region local và subtotal >= 500000.
   - Trường hợp khác: phí cơ bản local 20000, remote 40000; cộng 5000 × max(weight−2, 0).
   - Remote không được miễn phí. Đầu vào vẫn phải hợp lệ kể cả khi đủ ngưỡng miễn phí.
4. `calculate_tax(amount, category) -> int`
   - amount >= 0; category là `standard`, `reduced`, `exempt`; ngoài miền gây ValueError.
   - Thuế suất lần lượt 10%, 5%, 0%. Thuế bằng floor(amount × rate / 100).
5. `calculate_total(order) -> int`
   - order đúng các trường `items`, `coupon`, `customer_tier`, `region`, `weight`, `category` theo hợp đồng trên.
   - total = discounted_subtotal + tax(discounted_subtotal) + shipping(discounted_subtotal).
   - Nếu items rỗng, vẫn kiểm tra các trường còn lại, sau đó trả 0 (không tính vận chuyển).
   - Truyền tiếp ValueError từ các quy tắc thành phần.
6. `calculate_refund(paid_amount, returned_amount, days_since_delivery, damaged) -> int`
   - Đơn giản hóa hợp đồng hoàn tiền so với ý tưởng ban đầu: paid_amount >= 0, returned_amount từ 0 đến paid_amount, days_since_delivery >= 0; damaged là boolean. Sai miền gây ValueError.
   - Quá 30 ngày: hoàn 0; ngày 30 vẫn được hoàn.
   - Hàng hỏng: hoàn toàn bộ returned_amount; còn lại khấu trừ phí 10% làm tròn xuống, tức returned_amount − floor(returned_amount/10).
   - Không hoàn phí vận chuyển/thuế riêng; returned_amount là số tiền được phân bổ cho phần trả hàng theo đặc tả này.

## Bảng ví dụ chuẩn (không lấy từ chương trình đối tượng)

| API / đầu vào | Kết quả | Lý do |
|---|---:|---|
| subtotal: [] | 0 | Giỏ rỗng |
| subtotal: [{price:12000, quantity:2},{price:5000, quantity:1}] | 29000 | Cộng tiền nhiều mặt hàng |
| discount: 199999, SAVE10, regular | 199999 | Chưa đủ ngưỡng |
| discount: 200000, SAVE10, regular | 180000 | Đúng ngưỡng |
| discount: 2000000, SAVE10, gold | 1805000 | Coupon chạm trần, rồi giảm 5% |
| shipping: 500000, local, 3 | 0 | Đúng ngưỡng miễn phí |
| shipping: 500000, remote, 3 | 45000 | Remote không miễn phí |
| tax: 19, reduced | 0 | floor(19×5/100) |
| refund: 1000, 999, 30, false | 900 | Trừ floor(999/10)=99 |
| refund: 1000, 999, 31, true | 0 | Quá hạn |

## Oracle và phạm vi

Oracle dùng công thức/bảng tra và điều kiện miền độc lập, không import subject. Bộ test golden xác minh ví dụ tính tay và các ngưỡng ±1. Lớp schema cố định chữ ký và kiểu; không yêu cầu subject xử lý mọi object Python tùy ý. Không dùng oracle để cung cấp expected output bí mật cho LLM; chỉ đối chiếu expected output mà LLM đã đề xuất. P2 Random được cấp oracle, phải công bố điều kiện này trong báo cáo.

Function coverage có 6 hàm mục tiêu, chỉ ghi nhận gọi thực sự. Statement coverage dùng định nghĩa executable line của Coverage.py; không phải đếm từng AST statement trên cùng dòng. Branch coverage dùng số nhánh do Coverage.py báo cáo, không đánh đồng với MC/DC hoặc path coverage.

Đặc tả/subject/manual cần được nhóm rà soát và khóa sau pilot. Bộ Manual hiện do trợ lý hỗ trợ xây dựng, phải ghi đúng nguồn gốc; chưa được gọi là đánh giá độc lập do con người tự thiết kế.
