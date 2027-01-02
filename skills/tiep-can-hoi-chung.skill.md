---
name: tiep-can-hoi-chung
description: "Biên soạn phần 1 của file hội chứng: ghi chú ma trận (Markdown, khối matrix YAML cho Isolde) ở mức Hội chứng và Chẩn đoán, nội khoa hoặc ngoại khoa, gồm bảng phân thể, chẩn đoán phân biệt và cận lâm sàng theo vai trò. Dùng khi người dùng yêu cầu lập bảng, ma trận hoặc ghi chú cho một hội chứng (suy tim, hội chứng mạch vành cấp, tắc ruột...), đề nghị cận lâm sàng cho hội chứng đó, kể cả khi chỉ nói «làm hội chứng X» hoặc «tạo bảng cho bài X». Không dùng cho một triệu chứng đơn lẻ, một bệnh cụ thể (dùng tiep-can-benh-hoc), điều trị, hay nhận bệnh đã được chẩn đoán (dùng nhan-benh-theo-doi)."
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

Bảng giúp người học hiểu vì sao chỉ định, kết quả trả lời câu hỏi gì, đổi suy luận và quyết định ra sao, và có giới hạn gì.

Một khối, chia `sections` theo nhóm cận lâm sàng. Mỗi xét nghiệm hoặc phương tiện là một hàng, chỉ xuất hiện một lần, dù có nhiều vai trò. Chỉ đưa vào cận lâm sàng liên quan trực tiếp đến hội chứng.

Sections (bỏ section không dùng; section chứa phương tiện khẳng định đặt đầu):
1. Nội soi và thăm dò chức năng.
2. Hình ảnh học.
3. Giải phẫu bệnh.
4. Tổng phân tích tế bào máu.
5. Đánh giá chức năng gan.
6. Chức năng thận và điện giải.
7. Xét nghiệm: các xét nghiệm đơn lẻ khác (men tụy, LDH, khí máu, đông máu, ECG...), mỗi loại một hàng.

Gốc khối khai báo `filters: [cls]`.

#### Cột `Ý nghĩa cận lâm sàng`

Mỗi mục trả lời một câu hỏi lâm sàng, viết theo dạng:

«Câu hỏi? Kết quả cần tìm → ảnh hưởng đến suy luận hoặc bước tiếp theo»

- Kết quả cần tìm là dấu hiệu, kiểu bất thường, tổ hợp kết quả hoặc ngưỡng. Không chỉ liệt kê tên bất thường.
- Gộp các kết quả cùng trả lời một câu hỏi; không tách từng chỉ số.
- Sắp xếp theo giá trị đối với quyết định, không theo thứ tự trong giáo trình.
- Với hình ảnh học, ghi rõ cấu trúc cần khảo sát và dấu hiệu cần tìm.
- Ngưỡng phải có đơn vị, chiều bất đẳng thức, bối cảnh và ý nghĩa sử dụng.

#### Vai trò `cls`

Dùng thống nhất sáu vai trò dưới đây trong tất cả các bảng CLS của Isolde. Chỉ gán vai trò có căn cứ; một xét nghiệm có thể mang nhiều vai trò, nhưng không cố gán đủ sáu. Nếu không thuộc vai trò nào thì không gán `cls`.

- `cd`, **Chẩn đoán**: cung cấp căn cứ xác định hội chứng hoặc chẩn đoán đang xét.
- `pb`, **Phân biệt**: giúp phân biệt rõ những chẩn đoán/khả năng cụ thể nào, dựa vào dấu hiệu hoặc kiểu kết quả nào.
- `lt`, **Loại trừ**: hỗ trợ loại một bệnh hoặc tình trạng cụ thể; phải nói rõ loại điều gì và trong điều kiện nào. Kết quả bình thường chỉ làm bệnh ít khả năng hơn thì không gán `lt`.
- `md`, **Đánh giá mức độ**: đánh giá mức độ nặng, phạm vi tổn thương, rối loạn chức năng cơ quan, biến chứng hoặc phân tầng nguy cơ khi nguồn có căn cứ.
- `nn`, **Tìm nguyên nhân**: tìm căn nguyên, yếu tố liên quan, yếu tố thúc đẩy hoặc bệnh đồng mắc có ý nghĩa giải thích hội chứng/đợt bệnh.
- `td`, **Theo dõi**: đánh giá diễn tiến, đáp ứng điều trị, thuyên giảm, tái phát hoặc biến chứng. Chú ý xu hướng và thời điểm đo; một trị số bất thường đơn lẻ không đồng nghĩa diễn tiến xấu.

Không đồng nhất vai trò với mức độ trực tiếp của bằng chứng: dấu hiệu gián tiếp không tự động trở thành căn cứ `cd`; chỉ gán theo câu hỏi lâm sàng mà xét nghiệm thực sự trả lời.

Trình hiển thị tự thêm chấm màu và tên vai trò, nên không viết lại tên vai trò trong `t`, không dùng `c`, `legend`, `courseLabels` thay cho `cls`.

#### Cột `Giới hạn và thay thế`

Ghi khi phù hợp:
- Hạn chế về độ nhạy, độ đặc hiệu, khả năng phát hiện.
- Thời điểm thực hiện làm kết quả chưa có giá trị hoặc dễ âm tính giả.
- Yếu tố gây nhiễu, chống chỉ định, tình huống khó diễn giải.
- Khi nào không nên chỉ định hoặc không được dựa vào kết quả.
- Phương tiện thay thế.

Giới hạn, chống chỉ định, hiệu năng và phương tiện thay thế chỉ lấy từ tài liệu. Tài liệu không đề cập thì ghi `"chưa nêu"`; không áp dụng về y khoa thì `[]`.

#### Tránh diễn giải quá mức

- Một kết quả bất thường không đủ xác lập chẩn đoán nếu tiêu chuẩn còn đòi dữ kiện khác.
- Kết quả âm tính không đủ loại trừ nếu tài liệu không chứng minh.
- Phân biệt dấu hiệu đặc hiệu, gợi ý và không đặc hiệu.
- Kết quả phụ thuộc thời điểm lấy mẫu, giai đoạn bệnh hoặc điều kiện thực hiện thì ghi rõ bối cảnh.
- Nội dung ngoài tài liệu (trừ các mục chỉ được lấy từ tài liệu ở trên) đánh dấu `*`.

#### Ví dụ một hàng

```
- name: "CLVT bụng"
  cells:
    y:
      - { cls: cd, t: "Có tắc cơ học không? Ruột dãn cạnh ruột xẹp, có vùng chuyển tiếp → xác nhận tắc, định vị trí, tìm nguyên nhân" }
      - { cls: pb, t: "Đơn thuần hay thắt nghẹt? Thành bắt cản quang kém, mạc treo phù, dấu xoáy nước → gợi ý thắt nghẹt, đánh giá mổ khẩn" }
    thay:
      - "Chống chỉ định: suy thận, dị ứng cản quang, có thai"
      - "Siêu âm khi huyết động không ổn định hoặc cần tránh tia X"
```

Khai báo cột: `{ id: y, label: "Ý nghĩa cận lâm sàng" }`, `{ id: thay, label: "Giới hạn và thay thế" }`.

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