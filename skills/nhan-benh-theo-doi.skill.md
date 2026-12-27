---
name: nhan-benh-theo-doi
description: Rà soát khi nhận bệnh nhân đã được chẩn đoán hoặc đang điều trị từ bác sĩ, khoa hay bệnh viện khác, và theo dõi tiếp. Dùng khi người dùng nói "nhận bệnh", "bàn giao", "chuyển viện", "chuyển khoa", "theo dõi tiếp", "đánh giá đáp ứng", "rà soát phác đồ" cho một hội chứng hoặc bệnh, kể cả khi không gọi tên skill. Không dùng cho triệu chứng chưa có chẩn đoán hoặc cho bệnh nhân mới tiếp cận từ đầu.
---

# Nhận bệnh và theo dõi tiếp

## 1. Đầu vào
- Tên **hội chứng** và **bệnh** (ví dụ: viêm đường mật cấp / sỏi ống mật chủ).
- Giáo trình, giấy chuyển viện, y lệnh, kết quả cận lâm sàng nếu có.
- Nếu là ca thật, nhắc người dùng xóa họ tên, số hồ sơ, địa chỉ trước khi dán.

Hai chế độ:
- **Khung theo bệnh** (để học): điền những gì cần kiểm cho mọi ca.
- **Ca cụ thể:** mở đầu bằng 3 dòng tóm tắt và việc cần làm ngay. Trong bảng, ghi rõ mục nào *đã có*, *còn thiếu*, *mâu thuẫn*. Không tự điền dữ kiện bệnh nhân.

Chỉ có triệu chứng, chưa có chẩn đoán: không dùng khung này, chuyển sang tiếp cận triệu chứng.

## 2. Nguyên tắc
1. **Hội chứng quyết định độ khẩn. Bệnh quyết định cách giải quyết nguyên nhân.** Trả lời cả hai.
2. **Không chép lại kết luận của nơi chuyển.** Kiểm lại chẩn đoán và phân độ lại tại thời điểm nhận.
3. **Mốc giờ tính từ lúc khởi phát và lúc bắt đầu điều trị**, không tính lại từ lúc nhận.
4. **Xem xu hướng**, so số mới với số cũ, không đọc một trị số đơn lẻ.
5. **Cận lâm sàng không thay được khám lại.** Chỉ giữ câu hỏi, động tác khám nào làm đổi quyết định. Nói rõ "thấy thì gợi ý gì, không thấy có loại trừ được không". Không tự gán độ nhạy, độ đặc hiệu.
6. Giáo trình trước, guideline hiện hành sau (tìm kiếm nếu có công cụ, ghi tên và năm). Hai nguồn khác nhau thì ghi cả hai. Ý ngoài nguồn gắn `*`, nguồn không nói ghi "chưa nêu".
7. Rà liều theo tuổi, cân nặng, chức năng gan thận, dị ứng. Chỉ ghi số liều khi có nguồn.

## 3. Bốn câu hỏi, mỗi câu một tab

| Tab | Cột | Hàng tối thiểu |
|---|---|---|
| 1. Chẩn đoán | Cần đối chiếu / Nghĩ lại khi | Hội chứng; bệnh nguyên; mức độ; biến chứng đã có lúc đến; chẩn đoán giả dạng |
| 2. Đáp ứng | Đang đỡ / Phải đổi hướng | Triệu chứng; sinh hiệu và nước tiểu; dấu khám; xét nghiệm; hình ảnh; ống dẫn lưu |
| 3. Biến chứng | Do bệnh / Do điều trị | Tại chỗ; toàn thân; từng cơ quan; thủ thuật và thuốc |
| 4. Phác đồ | Cần kiểm / Phải sửa khi | Kiểm soát nguyên nhân; thuốc chính; dịch và hỗ trợ cơ quan; thuốc nền và tương tác; thủ thuật đã làm, còn chờ; kế hoạch và người quyết định |

"Không đáp ứng" phải kèm câu hỏi **vì sao**: sai chẩn đoán, nguyên nhân chưa được giải quyết, có biến chứng mới, hay điều trị chưa đủ.

## 4. Đầu ra
- Đúng **một** khối mã `matrix` (YAML) có 4 tab, `default: true` ở tab 1, `cellStyle: fill`, `layout: { head: 92, min: 520 }`.
- Theo `references/dinh-dang-matrix.md` nếu có. Tối thiểu: chuỗi bọc `"..."`, không lồng nháy kép, thụt 2 dấu cách, mục dạng `{ k: LS, t: "..." }` hoặc `{ k: CLS, t: "..." }`, mỗi ô 1–3 ý ngắn.
- Ưu tiên đọc trên điện thoại: 2 cột mỗi tab.
- Ngoài bảng, ngắn gọn: nguồn, mục `*` và "chưa nêu", chỗ giáo trình và guideline khác nhau.
- **Không vẽ lưu đồ** (không mermaid, không HTML). Người dùng tự làm lưu đồ. Nếu có guideline chứa lưu đồ, ghi tên, năm và link trang chính chủ đã mở được. Không tự ghép link.

## 5. Ví dụ định hướng: viêm đường mật cấp do sỏi ống mật chủ
Đối chiếu lại với giáo trình và guideline trước khi dùng.

- **Chẩn đoán:** Tokyo Guidelines 2018 (A viêm toàn thân, B ứ mật, C hình ảnh). Phân độ lại I, II, III lúc nhận. Sỏi còn hay đã thoát. Có viêm tụy, áp xe gan, viêm túi mật đi kèm không.
- **Đáp ứng:** sốt, đau, tri giác, huyết áp và nhu cầu vận mạch, nước tiểu, bạch cầu, CRP, bilirubin, creatinin, INR, tiểu cầu, lượng và tính chất dịch dẫn lưu.
- **Biến chứng do bệnh:** sốc nhiễm khuẩn, suy cơ quan, áp xe gan đường mật, viêm tụy cấp.
- **Biến chứng do điều trị:** sau ERCP (viêm tụy, chảy máu, thủng tá tràng, viêm đường mật); sau PTBD (chảy máu, rò mật, viêm phúc mạc mật); dẫn lưu Kehr (tuột, rò mật).
- **Phác đồ:** đã dẫn lưu mật chưa và có thông không; cấy máu, cấy mật; kháng sinh theo kháng sinh đồ và chức năng thận; ngày bắt đầu và ngày dự kiến ngưng; thuốc kháng đông; kế hoạch lấy sỏi, cắt túi mật.

## 6. Tự rà trước khi trả lời
- [ ] Đã trả lời đủ cả hội chứng và bệnh?
- [ ] Mỗi mục "Phải đổi hướng" và "Phải sửa khi" có dẫn tới hành động không?
- [ ] Có dấu nguy hiểm nào bị để chờ đến lần đánh giá sau không?
- [ ] Số, đơn vị, chiều `<, >, ≤, ≥` đúng chưa? Có mượn mốc của bệnh khác không?
