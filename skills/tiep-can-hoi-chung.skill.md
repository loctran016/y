---
name: tiep-can-hoi-chung
description: "Biên soạn phần 1 của file hội chứng: ghi chú ma trận (Markdown, khối matrix YAML cho Isolde) ở mức Hội chứng và Chẩn đoán, nội khoa hoặc ngoại khoa, gồm bảng phân thể, chẩn đoán phân biệt và cận lâm sàng theo vai trò. Dùng khi người dùng yêu cầu lập bảng, ma trận hoặc ghi chú cho một hội chứng (suy tim, hội chứng mạch vành cấp, tắc ruột...), đề nghị cận lâm sàng cho hội chứng đó, kể cả khi chỉ nói «làm hội chứng X» hoặc «tạo bảng cho bài X». Không dùng cho một triệu chứng đơn lẻ, bệnh học chi tiết, điều trị, hay nhận bệnh đã được chẩn đoán (dùng nhan-benh-theo-doi)."
---

# Ma trận tiếp cận hội chứng

Trước khi viết bảng, đọc `references/dinh-dang-matrix.md`.

## Phạm vi

Mạch suy luận: triệu chứng chỉ điểm → xác định hội chứng → phân thể → tiêu chuẩn chẩn đoán → chẩn đoán phân biệt → bệnh nguyên, yếu tố thúc đẩy, bệnh đồng mắc → cận lâm sàng.

Ngoài phạm vi, vì đã có ghi chú riêng: kỹ thuật khai thác và khám cơ bản; giải phẫu bệnh, sinh lý bệnh chuyên sâu (Bệnh học, chỉ ghi tên nhóm bệnh nguyên); liều thuốc, phác đồ, kỹ thuật thủ thuật (Điều trị). Tiếp nhận và theo dõi bệnh nhân đã điều trị thuộc skill `nhan-benh-theo-doi`.

## Nguồn và độ tin cậy

Thứ tự ưu tiên:
1. Bài tương ứng trong giáo trình của Project (Tiếp cận chẩn đoán bệnh Nội khoa, hoặc Bệnh học Ngoại khoa với hội chứng ngoại khoa).
2. Bài khác cùng giáo trình (ghi số bài).
3. Giáo trình Tiếp cận các vấn đề Nội khoa thường gặp, ghi «(TCVĐ)».
4. Kiến thức ngoài tài liệu, đánh dấu `*`.

Nhãn trạng thái:
- `*`: chưa có trong tài liệu, cần kiểm chứng.
- `"chưa nêu"`: tài liệu không đề cập.
- `[]`: không áp dụng về mặt y khoa.
- `[bổ sung từ Bệnh học]`: phần sẽ hoàn thiện ở mức Bệnh học.

Không tự đặt ra đặc điểm phân biệt để lấp ô. Ô `"chưa nêu"` trung thực hơn một dấu hiệu suy đoán.

Mỗi giá trị ngưỡng ghi đủ: đơn vị, chiều bất đẳng thức, bối cảnh áp dụng, và dùng để xác định hay loại trừ.

Đối chiếu nội tại trước khi viết: so văn bản, bảng, sơ đồ và đáp án câu hỏi lượng giá. Chỗ không thống nhất thì ghi cả hai, nêu phương án tạm chọn và lý do ở mục «Điểm cần đối chiếu trong tài liệu».

## Bộ bảng

Không nói rõ thì chỉ làm Bảng 2. «Làm đầy đủ» hoặc «tạo hết» thì làm cả năm. Mỗi bảng là một khối `matrix` riêng.

### Bảng 1. Xác định hội chứng và mức độ khẩn
Ba mục (`sections`):
- A. Tiêu chuẩn xác định, dấu hiệu có giá trị chẩn đoán cao (kèm tỉ số khả dĩ nếu có), chẩn đoán phân biệt ban đầu.
- B. Tình trạng đe dọa tính mạng: nhận diện và định hướng tiếp theo.
- C. Các trục phân loại, đến mức hội chứng, không liệt kê bệnh lẻ.

### Bảng 2. Phân thể và tiêu chuẩn chẩn đoán
- `tabs`: mỗi tab là một trục phân loại của bài. Đúng một tab `default: true`, là trục quyết định mức độ khẩn (ví dụ tắc ruột: cơ chế tắc, không phải vị trí).
- 2–5 cột mỗi tab, theo phân loại thật của bài. Từ 6 thể trở lên thì tách tab.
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

Giữ bảng đủ ngắn khi ôn:
- Chỉ giữ một hàng khi ít nhất hai cột khác nhau. Nội dung chung đưa vào `caption` của tab.
- Bốn hàng nòng cốt: đặc điểm phân biệt, tiêu chuẩn và ngưỡng, bệnh nguyên, yếu tố gây nhiễu.
- Ngưỡng dùng chung cho hai cột thì ghi ở cả hai cột.
- Mỗi ô tối đa 2 mục (hàng tiêu chuẩn tối đa 3), mỗi mục một ý.

### Bảng 3. Chẩn đoán phân biệt
- 2–4 cặp (hoặc bộ ba), chọn theo khả năng nhầm và hậu quả khi nhầm. Mỗi cặp một khối.
- Ba hàng: «Tiêu chuẩn khẳng định», «Đặc điểm gợi ý», «Tiêu chuẩn loại trừ».
- Chỉ ghi dấu hiệu có giá trị phân biệt. Dấu hiệu gặp ở cả hai thì nói rõ là không phân biệt được.
- Khối này dùng `filters: [display]`, `columnStyle: box`.
- Tiêu chuẩn định lượng giữ nguyên vẹn.

### Bảng 4. Trình tự chẩn đoán và kết luận
Bảng dùng khi làm bệnh án: xác định hội chứng → diễn tiến → phân thể → mức độ → bệnh nguyên → yếu tố thúc đẩy → bệnh đồng mắc. Cột: phương tiện, căn cứ quyết định, nội dung ghi vào chẩn đoán. `note`: mẫu câu chẩn đoán đầy đủ.

### Bảng 5. Cận lâm sàng theo vai trò
Một khối, chia `sections` theo nhóm cận lâm sàng. Mỗi xét nghiệm là một hàng, chỉ xuất hiện một lần.

Sections gợi ý (bỏ section không dùng):
1. Tổng phân tích tế bào máu (hàng: hồng cầu, bạch cầu, tiểu cầu).
2. Đánh giá chức năng gan.
3. Chức năng thận và điện giải.
4. Hình ảnh học (mỗi phương tiện một hàng; ghi cấu trúc cần xem).
5. Xét nghiệm: gom mọi xét nghiệm đơn lẻ khác (men tụy, LDH, khí máu, đông máu, ECG...), mỗi loại một hàng.

Cột:
- `Ý nghĩa cận lâm sàng`: mỗi vai trò một mục, ghi rõ trả lời câu gì và kết quả nào đổi quyết định. Chỉ ghi vai trò mà xét nghiệm thật sự có.
- `Không làm được`: khi nào và thay bằng gì. Không áp dụng thì `[]`.

Mỗi mục ghi vai trò bằng trường `cls`: `cd` chẩn đoán, `lt` loại trừ, `pb` phân biệt, `td` theo dõi. Trình hiển thị tự thêm chấm màu và chữ «Chẩn đoán:», «Loại trừ:»..., nên không viết lại tên vai trò trong `t`, không dùng `c`, `legend`, `courseLabels` cho việc này. Gốc khối khai báo `filters: [cls]`.

```
- name: "CLVT bụng"
  cells:
    y-nghia:
      - { cls: cd, t: "Quai dãn cạnh quai xẹp, có vùng chuyển tiếp" }
      - { cls: pb, t: "Liệt ruột, giả tắc đại tràng, nhồi máu mạc treo" }
```

Vai trò «Loại trừ» chỉ ghi khi kết quả thật sự loại được; nói rõ loại được gì.

## Thuật ngữ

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

Khóa `k: LS` và `k: CLS` là mã của trình hiển thị, giữ nguyên, đặt `kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }`.

## Lỗi hiển thị cần tránh

- Chuỗi thay cho danh sách hiển thị thành ô nét đứt, nên chỉ dùng cho `"chưa nêu"`.
- Không áp dụng thì viết `[]`.
- `*` chỉ được nhận khi đứng cuối `t`.
- `id` trong `cells` khớp `id` cột; các hàng cùng `group` đứng liền nhau.

## Phần viết ngoài bảng (`### Ghi chú`)

1. Nguồn đối chiếu.
2. Điểm cần đối chiếu trong tài liệu.
3. Danh mục cần kiểm chứng, ghi theo vị trí «Bảng – tab – hàng: nội dung».
4. Thể không lập cột.
5. Đề xuất bước tiếp theo, một dòng.

## Tự kiểm tra trước khi trả

- Dò lại cột trái của bảng thuật ngữ, thay hết từ còn sót.
- Tab mở sẵn có đúng là trục quyết định độ khẩn không?
- Có hàng nào các cột giống nhau không?
- Ngưỡng nào thiếu đơn vị, bối cảnh, hoặc bị gán sai phạm vi?
- Tiêu chuẩn nhiều thành phần đã nói rõ cần «tất cả» hay «ít nhất một» chưa?
- Bảng 5: có xét nghiệm nào bị lặp hàng không?
