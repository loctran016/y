---
name: tiep-can-hoi-chung
description: "Biên soạn ghi chú ma trận (Markdown, khối matrix YAML cho Isolde) ở mức Hội chứng và Chẩn đoán Nội khoa từ giáo trình Tiếp cận chẩn đoán bệnh Nội khoa. Dùng khi người dùng yêu cầu lập bảng, ma trận hoặc ghi chú cho một hội chứng nội khoa (suy tim, hội chứng mạch vành cấp, hội chứng thận hư, tràn dịch màng phổi...), kể cả khi chỉ nói «làm hội chứng X» hoặc «tạo bảng cho bài X». Không dùng cho tiếp cận một triệu chứng đơn lẻ, bệnh học chi tiết hay điều trị."
---

# Ma trận tiếp cận hội chứng nội khoa

Trước khi viết bảng, đọc `references/dinh-dang-matrix.md`.

## 1. Phạm vi

Mạch suy luận của ghi chú: triệu chứng chỉ điểm → xác định hội chứng → phân thể → tiêu chuẩn chẩn đoán → chẩn đoán phân biệt → bệnh nguyên, yếu tố thúc đẩy, bệnh đồng mắc.

Ngoài phạm vi, vì đã có ghi chú riêng:
- Kỹ thuật khai thác triệu chứng và khám cơ bản (triệu chứng học tiếp cận).
- Giải phẫu bệnh, sinh lý bệnh chuyên sâu, miễn dịch, phân tử (Bệnh học). Chỉ ghi tên nhóm bệnh nguyên.
- Liều thuốc, phác đồ, kỹ thuật thủ thuật (Điều trị).

## 2. Nguồn và độ tin cậy

Thứ tự ưu tiên:
1. Bài tương ứng trong giáo trình Tiếp cận chẩn đoán bệnh Nội khoa.
2. Bài khác cùng giáo trình (ghi số bài).
3. Giáo trình Tiếp cận các vấn đề Nội khoa thường gặp, ghi «(TCVĐ)».
4. Kiến thức ngoài tài liệu, đánh dấu `*`.

Nhãn trạng thái:
- `*`: chưa có trong tài liệu, cần kiểm chứng.
- `"chưa nêu"`: tài liệu không đề cập.
- `[]`: không áp dụng về mặt y khoa.
- `[bổ sung từ Bệnh học]`: phần sẽ hoàn thiện ở mức Bệnh học.

Không tự đặt ra đặc điểm phân biệt để lấp ô. Ô `"chưa nêu"` trung thực hơn một dấu hiệu suy đoán.

Với mỗi giá trị ngưỡng, ghi đủ: đơn vị, chiều bất đẳng thức, bối cảnh áp dụng (cấp hay không cấp, tuổi, nhịp tim, chức năng thận...), và giá trị đó dùng để xác định hay để loại trừ.

Đối chiếu nội tại trước khi viết: so văn bản, bảng, sơ đồ và đáp án câu hỏi lượng giá. Chỗ không thống nhất thì chọn một phương án, nêu lý do ở mục «Điểm cần đối chiếu trong tài liệu». Tài liệu có thể in sai đơn vị hoặc khoảng giá trị.

## 3. Bộ bảng

Không nói rõ thì chỉ làm Bảng 2. «Làm đầy đủ» hoặc «tạo hết» thì làm cả bốn. Mỗi bảng là một khối `matrix` riêng.

### Bảng 1. Xác định hội chứng và mức độ khẩn
Ba mục (`sections`):
- A. Tiêu chuẩn xác định, dấu hiệu có giá trị chẩn đoán cao (kèm tỉ số khả dĩ nếu có), chẩn đoán phân biệt ban đầu.
- B. Tình trạng đe dọa tính mạng: nhận diện và định hướng tiếp theo.
- C. Các trục phân loại, đến mức hội chứng, không liệt kê bệnh lẻ.

### Bảng 2. Phân thể và tiêu chuẩn chẩn đoán
- `tabs`: mỗi tab là một trục phân loại của bài. Đúng một tab `default: true`, là trục quyết định mức độ khẩn.
- 2–5 cột mỗi tab, theo phân loại thật của bài, không thêm cột cho đủ số. Từ 6 thể trở lên thì tách tab.
- Màu cột: `red` cấp cứu hoặc nguy cơ tử vong cao; `amber` cần phân tầng hoặc loại trừ bệnh nặng; `blue` ít khẩn hơn. Tối đa một cột `highlight` mỗi tab.

| Nhóm (`group`) | Hàng (`name`) | Nội dung |
|:--|:--|:--|
| Định hướng lâm sàng | Triệu chứng chỉ điểm | Tổ hợp triệu chứng gợi ý hội chứng |
| Định hướng lâm sàng | Dấu hiệu cảnh báo | Dấu hiệu buộc xử trí cấp |
| Định hướng lâm sàng | Đặc điểm lâm sàng phân biệt | Chỉ dấu hiệu khác nhau giữa các cột |
| Chẩn đoán xác định | Cận lâm sàng ban đầu | Phương tiện đầu tay |
| Chẩn đoán xác định | Tiêu chuẩn chẩn đoán và giá trị ngưỡng | Con số, tổ hợp tiêu chuẩn, năm của khuyến cáo |
| Chẩn đoán xác định | Phân độ và phân tầng nguy cơ | Tên thang điểm và trục phân độ |
| Bệnh nguyên và phân biệt | Bệnh nguyên thường gặp | Danh sách ngắn, kết thúc bằng [bổ sung từ Bệnh học] |
| Bệnh nguyên và phân biệt | Yếu tố gây nhiễu chẩn đoán | Âm tính giả, dương tính giả, thể không điển hình, bệnh đồng mắc |

Quy tắc giữ hàng, để bảng đủ ngắn khi ôn:
- Chỉ giữ một hàng khi ít nhất hai cột khác nhau. Nội dung chung đưa vào `caption` của tab.
- Bốn hàng nòng cốt: đặc điểm phân biệt, tiêu chuẩn và ngưỡng, bệnh nguyên, yếu tố gây nhiễu. Các hàng còn lại chỉ thêm khi mang thông tin mới.
- Ngưỡng dùng chung cho hai cột thì ghi ở cả hai cột, để người đọc không hiểu là chỉ áp dụng cho một thể.
- Mỗi ô tối đa 2 mục (hàng tiêu chuẩn tối đa 3), mỗi mục một ý.

### Bảng 3. Chẩn đoán phân biệt
- 2–4 cặp, chọn theo khả năng nhầm và hậu quả khi nhầm. Mỗi cặp một khối.
- Ba hàng: «Tiêu chuẩn khẳng định», «Đặc điểm gợi ý», «Tiêu chuẩn loại trừ».
- Chỉ ghi dấu hiệu có giá trị phân biệt. Dấu hiệu gặp ở cả hai thì nói rõ là không phân biệt được.
- Khối này dùng `filters: [display]`, `columnStyle: box` và gộp ba hàng. Đây là ngoại lệ có chủ ý so với quy tắc chung của định dạng.
- Tiêu chuẩn định lượng phải nguyên vẹn: đừng rút «dao động rộng» thành «cao» hay «thấp».

### Bảng 4. Trình tự chẩn đoán và kết luận
Bảng dùng khi làm bệnh án. Hai mục (`sections`):
- A. Trình tự từng bước: xác định hội chứng → diễn tiến → phân thể → mức độ → bệnh nguyên → yếu tố thúc đẩy → bệnh đồng mắc. Cột: phương tiện, căn cứ quyết định, nội dung ghi vào chẩn đoán.
- B. Cận lâm sàng theo hướng bệnh nguyên.
- `caption` của mục A hoặc `note`: mẫu câu chẩn đoán đầy đủ.

## 4. Thuật ngữ

Dùng thuật ngữ y khoa trang trọng, viết đầy đủ ở lần đầu.

| Không dùng | Dùng |
|:--|:--|
| cửa ngõ | chỉ điểm, ban đầu |
| móc Y3 | liên hệ triệu chứng học |
| CLS (trong tên hàng, tiêu đề) | cận lâm sàng |
| ngưỡng định danh | tiêu chuẩn chẩn đoán |
| bẫy | yếu tố gây nhiễu, cạm bẫy chẩn đoán |
| giả dạng | chẩn đoán phân biệt |
| báo động đỏ, nguy kịch | dấu hiệu cảnh báo, đe dọa tính mạng |
| dấu nặng ký | dấu hiệu có giá trị chẩn đoán cao |
| rẽ nhánh, chốt | định hướng tiếp theo, căn cứ xác định |
| khe cắm, chờ bệnh học | [bổ sung từ Bệnh học] |
| sổ nợ | danh mục cần kiểm chứng |
| âm giả, dương giả | âm tính giả, dương tính giả |

Khóa `k: LS` và `k: CLS` là mã của trình hiển thị, giữ nguyên. Đặt `kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }` để hiển thị đầy đủ.

## 5. Lỗi hiển thị cần tránh

- Chuỗi thay cho danh sách hiển thị thành ô nét đứt, nên chỉ dùng cho `"chưa nêu"`. Bệnh nguyên và mọi nội dung thật đều viết dạng danh sách.
- Không áp dụng thì viết `[]`, không viết `"—"`.
- `*` chỉ được nhận khi đứng cuối `t`. Ý cần kiểm chứng tách thành mục riêng.
- `id` trong `cells` khớp `id` cột; các hàng cùng `group` đứng liền nhau.

## 6. Phần viết ngoài bảng (`### Ghi chú`)

1. Nguồn đối chiếu: bài, bảng, sơ đồ, khuyến cáo được bài trích dẫn.
2. Điểm cần đối chiếu trong tài liệu.
3. Danh mục cần kiểm chứng, ghi theo vị trí «Bảng – tab – hàng: nội dung».
4. Thể không lập cột.
5. Đề xuất bước tiếp theo, một dòng.

## 7. Tự kiểm tra trước khi trả

- Có hàng nào các cột giống nhau không?
- Ngưỡng nào thiếu đơn vị, bối cảnh, hoặc bị gán sai phạm vi?
- Tiêu chuẩn nhiều thành phần đã nói rõ cần «tất cả» hay «ít nhất một» chưa?
- Dấu hiệu của một bệnh có bị gán cho cả nhóm không?
- Đọc được YAML, không có chuỗi nào ngoài `"chưa nêu"` thay cho danh sách?
