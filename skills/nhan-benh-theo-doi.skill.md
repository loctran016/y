---
name: nhan-benh-theo-doi
description: "Biên soạn phần 2 của file hội chứng: nhận bệnh nhân đã được chẩn đoán hoặc đang điều trị từ bác sĩ, khoa hay bệnh viện khác, rà chẩn đoán, đánh giá đáp ứng, thuyên giảm, biến chứng và rà phác đồ. Dùng khi người dùng nói «nhận bệnh», «theo dõi nhận bệnh», «bàn giao», «chuyển viện», «chuyển khoa», «theo dõi tiếp», «đánh giá đáp ứng», «rà phác đồ», kể cả khi không gọi tên skill. Không dùng cho bệnh nhân mới tiếp cận từ đầu (dùng tiep-can-hoi-chung hoặc tiep-can-benh-hoc)."
---

# Nhận bệnh và theo dõi tiếp

Phần này nối sau phần `tiep-can-hoi-chung` hoặc `tiep-can-benh-hoc` và tận dụng nó: không lập lại bảng phân thể, chẩn đoán phân biệt hay đề nghị cận lâm sàng. Định dạng theo `references/dinh-dang-matrix.md` của skill `tiep-can-hoi-chung`. Nguồn, nhãn `*`, thuật ngữ và cách xử lý nguồn mâu thuẫn cũng theo skill đó.

Chưa có phần 1 cho hội chứng hoặc bệnh này thì nói một câu và đề nghị làm trước.

## Đầu vào

- Tên hội chứng và bệnh; giấy chuyển viện, y lệnh, kết quả nếu có.
- Ca thật: nhắc xóa họ tên, số hồ sơ, địa chỉ.
- Ca cụ thể: mở đầu bằng 3 dòng tóm tắt và việc cần làm ngay; ghi rõ mục *đã có*, *còn thiếu*, *mâu thuẫn*. Không tự điền dữ kiện.

## Nguyên tắc

1. Không chép lại kết luận nơi chuyển; kiểm lại chẩn đoán và phân độ tại thời điểm nhận.
2. Mốc giờ tính từ lúc khởi phát và lúc bắt đầu điều trị, không tính lại từ lúc nhận.
3. Đọc xu hướng, không đọc một trị số đơn lẻ.
4. Cận lâm sàng không thay được khám lại.

## Đầu ra, theo thứ tự

### A. Rà soát chẩn đoán chuyển đến
Danh sách đánh số trong Markdown (không mermaid, không bảng). Mỗi bước một dòng: câu cần trả lời → bảng ở phần 1 cần mở. Thứ tự mặc định: đúng hội chứng → đe dọa tính mạng → phân thể → mức độ → bệnh nguyên → chẩn đoán phân biệt → bệnh đồng mắc.

TODO (cần trình hiển thị hỗ trợ): mục lục sáng theo vị trí cuộn.

### B. Bảng 1: Rà soát bất thường khi nhận bệnh
Đánh giá tình trạng hiện tại: đáp ứng, thuyên giảm, biến chứng.

- `sections`: «Lâm sàng», rồi các nhóm cận lâm sàng như Bảng 5 của phần 1 (Tổng phân tích tế bào máu; Đánh giá chức năng gan; Chức năng thận và điện giải; Hình ảnh học; Xét nghiệm).
- Hàng lâm sàng: sinh hiệu và nước tiểu; triệu chứng chính; dấu khám; ống thông, dẫn lưu; hô hấp và cơ quan khác.
- Cột: `Đang đỡ` | `Bất thường cần bắt` | `Nghĩ đến`.
- Cột `Nghĩ đến`: mỗi mục mở đầu bằng «Bệnh:» hoặc «Điều trị:» để tách biến chứng.
- Bất thường đòi xử trí ngay đặt đầu ô.
- `layout: { head: 92, min: 640 }`.

### C. Bảng 2: Không đỡ và rà phác đồ
Không đưa đề nghị cận lâm sàng vào đây; cần theo dõi bằng gì thì dẫn sang mục «Theo dõi» ở Bảng 5 phần 1.

`sections`:
1. «Vì sao không đỡ»: hàng sai chẩn đoán, nguyên nhân chưa giải quyết, biến chứng mới, điều trị chưa đủ. Cột `Gợi ý` | `Việc cần làm`.
2. «Rà phác đồ»: hàng kiểm soát nguyên nhân; thuốc chính; dịch và hỗ trợ cơ quan; thuốc nền và tương tác; thủ thuật đã làm, còn chờ; mốc và người quyết định. Cột `Cần kiểm` | `Phải sửa khi`.

Mỗi mục «Phải sửa khi» dẫn tới một hành động. Chỉ ghi liều khi có nguồn.

### D. Ngoài bảng
Ngắn gọn: nguồn, mục `*` và «chưa nêu», chỗ nguồn mâu thuẫn. Không vẽ lưu đồ.

## Tự rà trước khi trả lời

- Có chép lại bảng nào của phần 1 không?
- Biến chứng đã tách do bệnh và do điều trị chưa?
- Có dấu nguy hiểm nào bị để chờ lần đánh giá sau không?
- Số, đơn vị, chiều bất đẳng thức đúng chưa?
