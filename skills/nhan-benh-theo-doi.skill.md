---
name: nhan-benh-theo-doi
description: "Biên soạn phần 2 của file hội chứng: nhận bệnh nhân đã được chẩn đoán hoặc đang điều trị từ bác sĩ, khoa hay bệnh viện khác, rà chẩn đoán, đánh giá đáp ứng, thuyên giảm, biến chứng và rà phác đồ. Dùng khi người dùng nói «nhận bệnh», «theo dõi nhận bệnh», «bàn giao», «chuyển viện», «chuyển khoa», «theo dõi tiếp», «đánh giá đáp ứng», «rà phác đồ», kể cả khi không gọi tên skill. Không dùng cho bệnh nhân mới tiếp cận từ đầu (dùng tiep-can-hoi-chung hoặc tiep-can-benh-hoc)."
---

# Nhận bệnh và theo dõi tiếp

Phần này nối sau phần `tiep-can-hoi-chung` hoặc `tiep-can-benh-hoc` và tận dụng nó: không lập lại bảng phân thể, chẩn đoán phân biệt hay đề nghị cận lâm sàng. Định dạng theo `references/dinh-dang-matrix.md` của skill `tiep-can-hoi-chung`. Nguồn, nhãn `*`, thuật ngữ và cách xử lý nguồn mâu thuẫn cũng theo skill đó.

Chưa có phần 1 cho hội chứng hoặc bệnh này thì nói một câu và đề nghị làm trước.

## Sản phẩm mặc định

Matrix hướng dẫn cho một hội chứng, dùng để ôn và tra khi nhận bệnh. Không xử lý một ca cụ thể, không yêu cầu dữ kiện bệnh nhân, không viết tóm tắt ca.

## Mở rộng theo ca (chỉ khi được yêu cầu)

Người dùng đưa một ca thật và yêu cầu phân tích hoặc bổ sung điều học được: nhắc xóa họ tên, số hồ sơ, địa chỉ; ghi rõ mục đã có, còn thiếu, mâu thuẫn; không tự điền dữ kiện. Phần học được từ ca ghi riêng, đánh dấu `*`, chỉ sửa matrix hướng dẫn khi người dùng yêu cầu.

## Nguyên tắc

1. Không chép lại kết luận nơi chuyển; kiểm lại chẩn đoán và phân độ tại thời điểm nhận.
2. Mốc giờ tính từ lúc khởi phát và lúc bắt đầu điều trị, không tính lại từ lúc nhận.
3. Đánh giá xu hướng, không đọc một trị số đơn lẻ: đối chiếu lúc khởi phát → trước điều trị → trong điều trị → lúc nhận bệnh. Chỉ có một kết quả thì ghi là chưa đánh giá được xu hướng, không suy diễn.
4. Cận lâm sàng không thay được khám lại.
5. Khi rà soát cận lâm sàng, kế thừa nhóm xét nghiệm, nội dung và vai trò đã xác định ở Bảng 5 của phần 1; không lập lại danh sách chỉ định hoặc tự gán lại vai trò CLS.

**Quy ước vai trò CLS:** nếu cần dẫn lại vai trò từ phần 1, dùng thống nhất sáu mã: `cd` (Chẩn đoán), `pb` (Phân biệt), `lt` (Loại trừ), `md` (Đánh giá mức độ), `nn` (Tìm nguyên nhân), `td` (Theo dõi). Một xét nghiệm có thể có nhiều vai trò. Không gắn `cls` cho ba cột `Đang đỡ` | `Bất thường cần bắt` | `Nghĩ đến` của Bảng 1: đây là các góc nhìn khi đánh giá tình trạng tại thời điểm nhận bệnh, không phải vai trò của xét nghiệm. Khi đánh giá xu hướng hoặc đáp ứng, đối chiếu với mục `td` ở Bảng 5 phần 1 nếu có.

## Đầu ra, theo thứ tự

### A. Rà soát chẩn đoán chuyển đến
Danh sách đánh số trong Markdown (không mermaid, không bảng). Mỗi bước một dòng: câu cần trả lời → bảng ở phần 1 cần mở. Thứ tự mặc định: đúng hội chứng → đe dọa tính mạng → phân thể → mức độ → bệnh nguyên → chẩn đoán phân biệt → bệnh đồng mắc.

TODO (cần trình hiển thị hỗ trợ): mục lục sáng theo vị trí cuộn.

### B. Bảng 1: Rà soát bất thường khi nhận bệnh
Đánh giá tình trạng hiện tại: đáp ứng, thuyên giảm, biến chứng.

- `sections`: «Lâm sàng», rồi các nhóm cận lâm sàng kế thừa từ Bảng 5 của phần 1 (ví dụ: Tổng phân tích tế bào máu; Đánh giá chức năng gan; Chức năng thận và điện giải; Hình ảnh học; Nội soi/thăm dò chức năng; Giải phẫu bệnh; Xét nghiệm khác). Chỉ dùng nhóm có liên quan; giữ tên nhóm phù hợp với phần 1, không tạo nhóm chỉ để đủ khuôn.
- Hàng lâm sàng: sinh hiệu và nước tiểu; triệu chứng chính; dấu khám; ống thông, dẫn lưu; hô hấp và cơ quan khác.
- Cột: `Đang đỡ` | `Bất thường cần bắt` | `Nghĩ đến`.
- `Đang đỡ`: dấu hiệu cải thiện, đáp ứng điều trị, mô tả theo chiều thay đổi so với trước. Một dấu hiệu cải thiện không đồng nghĩa đã khỏi.
- `Bất thường cần bắt`: dấu hiệu còn tồn tại, mới xuất hiện hoặc diễn tiến xấu.
- `Nghĩ đến`: nguyên nhân có thể gây ra bất thường ở cột trước. Mở đầu bằng «Bệnh:» (biến chứng do bệnh hoặc diễn tiến bệnh) hoặc «Điều trị:» (do thuốc, thủ thuật, phẫu thuật, can thiệp hỗ trợ). Có cả hai khả năng thì ghi thành hai mục. Nguồn chưa đủ căn cứ thì không suy diễn nguyên nhân, ghi «chưa nêu».
- Dấu hiệu đe dọa tính mạng hoặc gợi ý biến chứng cấp đặt đầu ô `Bất thường cần bắt`, kèm ngay trong mục đó hướng xử trí hoặc hội chẩn khẩn khi có căn cứ. Không để chờ đến mốc theo dõi định kỳ.
- `layout: { head: 92, min: 640 }`.

### C. Bảng 2: Không đỡ và rà phác đồ
Không đưa đề nghị cận lâm sàng vào đây; cần theo dõi bằng gì thì dẫn sang mục «Theo dõi» ở Bảng 5 phần 1.

`sections`:
1. «Vì sao không đỡ»: hàng sai chẩn đoán, nguyên nhân chưa giải quyết, biến chứng mới, điều trị chưa đủ. Cột `Gợi ý` | `Việc cần làm`.
2. «Rà phác đồ»: hàng kiểm soát nguyên nhân; thuốc chính; dịch và hỗ trợ cơ quan; thuốc nền và tương tác; thủ thuật đã làm, còn chờ; mốc và người quyết định. Cột `Cần kiểm` | `Phải sửa khi`.

Mỗi mục «Phải sửa khi» viết theo dạng «điều kiện: hành động cụ thể», nêu rõ đổi phác đồ theo hướng nào (bắt đầu, ngưng, thay, tăng, giảm, chuyển can thiệp, hội chẩn khẩn). Không dùng câu chung chung như «cân nhắc điều chỉnh», «theo dõi thêm». Không tự bổ sung liều thuốc, ngưỡng can thiệp hay mốc điều trị ngoài nguồn; nguồn không nêu hướng thay đổi thì nói rõ «chưa nêu».

Dấu hiệu nguy hiểm trong bảng này cũng xử trí ngay, không chờ đủ mốc.

### D. Ngoài bảng
Ngắn gọn: nguồn, mục `*` và «chưa nêu», chỗ nguồn mâu thuẫn. Không vẽ lưu đồ.

## Tự rà trước khi trả lời

- Có chép lại bảng nào của phần 1 không?
- Biến chứng đã tách do bệnh và do điều trị chưa?
- Có dấu nguy hiểm nào bị để chờ lần đánh giá sau không?
- Số, đơn vị, chiều bất đẳng thức đúng chưa?
- Có xu hướng nào được kết luận từ chỉ một kết quả không?
- Mỗi mục «Phải sửa khi» đã có hành động cụ thể chưa?
