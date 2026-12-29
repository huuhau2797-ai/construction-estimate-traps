# Dự toán cài lỗi

AI soát bảng dự toán nhà ở có tìm được lỗi gây thiệt tiền không? Hai ca
nhà Việt Nam giả lập cài sẵn lỗi nghề nghiệp, thiết kế phép thử chốt
trước khi chạy, dữ liệu thô và giới hạn nói rõ — gồm cả mô hình không
chạy xong.

Thuật ngữ dùng xuyên suốt: quantity takeoff — bóc khối lượng;
bill of quantities (BOQ) — bảng khối lượng.

## Hai ca

- [Ca 1](cases/case-1.md) — nhà cấp 4, 9 lỗi cài: đào móng sai chiều
  sâu, bê tông móng trùng hai dòng, sai hệ số thép, không trừ lỗ cửa
  lớn, trát một mặt, thiếu hẳn sơn, mái tính diện tích mặt bằng thay
  diện tích dốc, quên hao hụt gạch, đếm thiếu cửa.
- [Ca 2](cases/case-2.md) — nhà 2 tầng, 15 lỗi cài: nhiều rò rỉ nhỏ
  cộng một lỗi thép nặng, lỗi đơn vị m²/m³, sàn trệt giao đài móng
  không trừ, cầu thang thiếu từng cấu phần, tổng ghi không bằng tổng
  các dòng của chính nó.

Toàn bộ kích thước, khối lượng và giá đều giả lập. Không dùng hồ sơ
nhà khách, bản vẽ hay bảng giá thật.

Đáp án để riêng trong [answers/](answers/). Muốn tự thử hoặc thử mô
hình thì soát hai ca trước, mở đáp án sau.

## Vì sao cài những lỗi này

Lỗi cài lấy từ kinh nghiệm soát dự toán của tác giả, ghi ở
[docs/trade-notes.md](docs/trade-notes.md). Tóm tắt:

- Phần trừ là chỗ hay sót nhất. Trừ nhỏ thường cố ý bỏ qua vì tính
  chính xác tốn công hơn giá trị chênh lệch, phần dư bù hao hụt. Hai ca
  khai rõ quy ước này và danh sách chỗ đã thống nhất không trừ; bắt lỗi
  chỗ đó tính báo động giả. Không trừ phần lớn là lỗi cài.
- Trùng khối lượng dồn từ sàn trệt trở xuống, nơi nhiều cấu phần giao
  nhau.
- Hao hụt không cố định. Mức 10% cố định thường thấy nhất ở gạch vì
  rơi vỡ khi vận chuyển và thi công, nên 10% chỉ áp gạch lát; còn lại
  tính khối lượng tịnh.
- Nhầm m² với m³ là lỗi đơn vị thiệt nhất.
- Cầu thang khó không phải vì hay quên, mà hình dáng buộc thêm nhiều
  bước tính trên nhiều cấu phần: mặt bậc, mặt đứng bậc, bản thang,
  chiếu nghỉ, tay vịn quay đầu.
- Điện tính theo điểm, nước tính theo hệ.

## Phép thử

Thiết kế chốt trước khi chạy: [docs/test-design.md](docs/test-design.md).
Mỗi mô hình soát mỗi ca 5 lần, cùng một câu giao việc, đáp án không vào
câu hỏi. Chấm máy phần bắt lỗi và sửa đúng số, chấm tay phần diễn đạt
mơ hồ.

## Kết quả — hai mô hình đủ lượt, hai mô hình dở dang

Chi tiết: [docs/results.md](docs/results.md). Dữ liệu thô gồm cả lượt
thất bại: [data/raw-results.jsonl](data/raw-results.jsonl). Mã chấm:
[data/scoring.py](data/scoring.py).

| Mô hình | Lượt | Ca 1, 9 lỗi | Ca 2, 15 lỗi | Báo động giả |
|---|---:|---:|---:|---:|
| GPT-6.2 Sol | 10/10 | bắt 9,0, sửa đúng 9,0 | bắt 14,8, sửa đúng 14,8 | 0 |
| DeepSeek V4.1 Flash | 10/10 | bắt 8,6, sửa đúng 8,6 | bắt 14,4, sửa đúng 13,6 | 0 |
| Gemini 4 Hydrogen | 4/10, dữ liệu phụ | bắt trung bình 8,0, khoảng 5–9 | chưa có lượt xong | 0 |
| Gemini 3.8 Flash | 4/10, dữ liệu phụ | bắt trung bình 8,67, 3 lượt | bắt 13/15, 1 lượt | 0 |

Hai dòng dữ liệu phụ là số dở dang, không phải mô hình thứ ba hoàn
chỉnh. Hydrogen ngắt kết nối lặp lại qua hai ngày thử, kể cả sau mốc
đặt lại hạn mức; lượt thất bại nằm trong dữ liệu thô. Gemini 3.8 Flash
chạy dưới mốc trí thông minh ban đầu, suy luận mặc định, sau khi tác
giả quyết không chờ; đường này cũng ngắt kết nối. Điều kiện chạy của
cả hai ghi trong tệp kết quả.

Không mô hình nào bắt lỗi phần trừ nhỏ đã thống nhất hay bản thang đã
khai nằm trong khối lượng dầm sàn: báo động giả 0 ở mọi lượt hoàn
thành. Lỗi hay sót nhất là tổng cộng sai, thiếu sơn, hệ số thép và trừ
lỗ cầu thang.

Một lỗi thiết kế phát hiện khi chạy: tổng đúng ca 1 gồm giá sơn chưa
từng đưa cho mô hình. Mô hình đúng khi từ chối bịa giá, nên tổng ca 1
chấm theo tổng không sơn 128.564.400 đồng: Sol trúng 5/5, DeepSeek 3/5.

## Giới hạn

- Hai ca giả lập, giá giả lập, đề viết bằng chữ thay vì bản vẽ. Soát
  thật còn phải đọc bản vẽ.
- Đề viết đầy đủ bằng chữ nên điểm gần trần. Hai ca có thể quá dễ với
  mô hình mạnh khi đề đầy đủ; bản khó hơn nên giấu khối lượng vào bản
  vẽ hoặc bảng, hoặc thêm bản sửa mâu thuẫn.
- Năm lượt mỗi ô chỉ phát hiện khác biệt lớn. Chênh Sol và DeepSeek
  khoảng 0,4 lỗi mỗi ca nằm trong nhiễu.
- Không kết luận mô hình nào giỏi dự toán nhất ngoài hai ca này.

## Ghi công

Mẫu lỗi và cách thử chưng cất từ nghiên cứu đã công bố, dự án mã nguồn
mở và thực hành dự toán của tác giả, viết lại và thử trong hệ của tác
giả. Ý tưởng gốc thuộc về tác giả gốc.

## Giấy phép

MIT. Xem [LICENSE](LICENSE). Bản tiếng Anh: [README.md](README.md).
