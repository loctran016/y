---
name: tiep-can-benh-hoc
description: "Biên soạn phần 1 của file bệnh học: ghi chú ma trận (Markdown, khối matrix YAML cho Isolde) cho MỘT bệnh cụ thể, nội khoa hoặc ngoại khoa, gồm lâm sàng kinh điển kèm tần suất, tiêu chuẩn chẩn đoán, phân thể, phân độ, chẩn đoán phân biệt, cận lâm sàng theo vai trò, biến chứng và theo dõi đáp ứng. Dùng khi người dùng yêu cầu lập bảng, ma trận, ghi chú hoặc tiếp cận một bệnh (co thắt tâm vị, viêm ruột thừa cấp, thủng ổ loét dạ dày tá tràng, ung thư thực quản...), kể cả khi chỉ nói «làm bài X». Không dùng cho hội chứng (dùng tiep-can-hoi-chung), triệu chứng đơn lẻ (dùng tiep-can-trieu-chung), liều thuốc, phác đồ, kỹ thuật mổ, hay bệnh nhân đã được chẩn đoán cần theo dõi (dùng nhan-benh-theo-doi)."
---

# Ma trận tiếp cận bệnh học

Trước khi viết bảng, đọc `references/dinh-dang-matrix.md`.

## Phạm vi

Mạch suy luận: bệnh và cơ chế cốt lõi → biểu hiện kinh điển → cận lâm sàng gợi ý, khẳng định → tiêu chuẩn chẩn đoán → phân thể, phân độ → chẩn đoán phân biệt → biến chứng → theo dõi đáp ứng.

Khác với hội chứng: không đi từ triệu chứng để mở rộng tìm bệnh nguyên, mà xác nhận một bệnh đã được nghĩ đến và tìm lý do có thể không phải bệnh đó.

Trong phạm vi: cơ chế bệnh sinh ở mức giải thích được triệu chứng, hình ảnh và biến chứng; phân độ; biến chứng của bệnh; công cụ theo dõi đáp ứng.

Ngoài phạm vi: kỹ thuật khai thác và khám cơ bản; giải phẫu, sinh lý, giải phẫu bệnh chi tiết; liều thuốc, phác đồ, kỹ thuật thủ thuật và phẫu thuật; biến chứng sau mổ hoặc sau thủ thuật (trừ khi người dùng yêu cầu). Phân độ quyết định hướng xử trí thì chỉ ghi tên hướng xử trí.

Ranh giới với `nhan-benh-theo-doi`: skill này ghi kiến thức chung của bệnh (có biến chứng gì, theo dõi bằng gì, thế nào là đáp ứng); đánh giá một người bệnh cụ thể thuộc skill kia.

Đã có file hội chứng liên quan thì điền phần `[bổ sung từ Bệnh học]` của file đó, dẫn chiếu sang, không chép lại.

## Nguồn và độ tin cậy

Thứ tự ưu tiên:
1. Bài tương ứng trong giáo trình Bệnh học của Project.
2. Bài khác cùng giáo trình (ghi số bài hoặc tên bài).
3. Giáo trình cơ sở hoặc tiếp cận trong Project (Ngoại cơ sở, ghi «(NCS)»; Tiếp cận các vấn đề Nội khoa thường gặp, ghi «(TCVĐ)»).
4. Kiến thức ngoài tài liệu, đánh dấu `*`.

Nhãn trạng thái:
- `*`: chưa có trong tài liệu, cần kiểm chứng.
- `"chưa nêu"`: tài liệu không đề cập.
- `[]`: không áp dụng về mặt y khoa.

Tài liệu nói rõ là không có hoặc nghèo nàn (ví dụ «ít có triệu chứng thực thể») thì đó là dữ kiện: ghi thành mục, không ghi `"chưa nêu"`.

Không tự đặt ra đặc điểm phân biệt để lấp ô.

Mỗi giá trị ngưỡng ghi đủ: đơn vị, chiều bất đẳng thức, bối cảnh áp dụng, phương pháp đo, và dùng để làm gì.

Đối chiếu nội tại trước khi viết: so văn bản, bảng, sơ đồ và đáp án câu hỏi lượng giá. Chỗ không thống nhất thì ghi cả hai, nêu phương án tạm chọn và lý do ở mục «Điểm cần đối chiếu trong tài liệu».

Tiêu chuẩn hoặc thang điểm trong giáo trình khác khuyến cáo mới hơn hoặc bản gốc: giữ nội dung giáo trình, ghi thêm bản kia kèm `*` và nguồn. Không âm thầm thay. Có công cụ tìm kiếm thì kiểm tra trước khi ghi.

### Tần suất triệu chứng

- Ghi đúng con số hoặc khoảng của nguồn («60-70%», không rút thành một số).
- Tần suất không phải giá trị chẩn đoán: triệu chứng hay gặp có thể không đặc hiệu. Triệu chứng làm dễ nhầm thì nói rõ nhầm với bệnh nào.
- Không gán độ nhạy, độ đặc hiệu từ tần suất.

## Bộ bảng

Không nói rõ thì chỉ làm Bảng 2. «Làm đầy đủ» hoặc «tạo hết» thì làm cả sáu. Mỗi bảng là một khối `matrix` riêng. Phần nào bệnh không có thì bỏ, ghi một dòng ở `### Ghi chú`; không dựng bảng hay tab cho đủ khuôn.

Màu (`dot` của cột hoặc hàng): `red` cấp cứu hoặc nguy cơ tử vong cao; `amber` cần loại trừ bệnh nặng hoặc cần phân tầng; `blue` ít khẩn hơn. Bệnh mạn không buộc phải có `red`.

### Bảng 1. Bức tranh bệnh
`sections`:
- A. Đại cương. Hàng: định nghĩa; dịch tễ; căn nguyên và yếu tố nguy cơ; chuỗi cơ chế cốt lõi. Một cột nội dung.
- B. Lâm sàng kinh điển. Mỗi triệu chứng hoặc dấu hiệu một hàng, `group`: Cơ năng, Thực thể, Toàn thân. Cột: `Đặc điểm và tần suất` | `Cơ chế` | `Giá trị và cạm bẫy`. Xếp theo tần suất hoặc giá trị gợi ý. Nguyên nhân chưa rõ thì ghi đúng như vậy.
- C. Dấu hiệu cảnh báo. Chỉ lập khi có tình trạng cần xử trí sớm (đe dọa tính mạng hoặc nghi bệnh ác tính): dấu hiệu → nghĩ đến → định hướng tiếp theo.

### Bảng 2. Phân thể, phân độ và tiêu chuẩn chẩn đoán
Tab «Chẩn đoán xác định» (một cột, tên bệnh). Hàng: lâm sàng gợi ý; phương tiện đầu tay; phương tiện khẳng định; tiêu chuẩn và ngưỡng; điều phải loại trừ trước khi kết luận.

Mỗi trục phân thể có thật trong bài là một tab thêm (nguyên phát và thứ phát, phân loại theo thăm dò chức năng, theo vị trí...). Các hệ thống phân độ, giai đoạn gom vào tab «Phân độ». Không có trục phân thể lẫn phân độ thì bỏ `tabs`.
- Đúng một tab `default: true`: trục làm thay đổi xử trí nhiều nhất (bệnh cấp cứu: trục quyết định độ khẩn). Không có trục như vậy thì mở tab phân thể đầu tiên; không có phân thể thì mở tab «Phân độ».
- Cột là các thể, 2–5 cột. Hàng: đặc điểm phân biệt; tiêu chuẩn và ngưỡng; căn nguyên; ý nghĩa của việc phân thể (xử trí, tiên lượng).
- Phân loại cũ không còn dùng để quyết định thì ghi ở `caption`, không lập tab.
- Chỉ giữ một hàng khi ít nhất hai cột khác nhau. Mỗi ô tối đa 2 mục (hàng tiêu chuẩn tối đa 3).

Thể thứ phát và bệnh giả: thể thứ phát là chính bệnh đó do một căn nguyên xác định; bệnh giả (ví dụ giả co thắt tâm vị) là bệnh khác cho hình ảnh giống, thuộc chẩn đoán phân biệt. Nguồn gộp hai thứ thì ghi theo nguồn và nêu ở «Điểm cần đối chiếu».

**Tab «Phân độ».** Mỗi hệ thống một hàng, không trộn các hệ thống. Cột: `Trục đo` | `Mức và ngưỡng` | `Dùng để làm gì`.
- Trục đo, ví dụ: diễn tiến bệnh sinh theo thời gian (3 giai đoạn Silen); tổn thương đại thể, hình ảnh hoặc trong mổ (Gomes 2015, Hinchey, Wasvary/Kaiser, WSES 2020); giải phẫu bệnh, TNM; độ nặng triệu chứng (Eckardt).
- Mục đích: chọn xử trí, tiên lượng, theo dõi đáp ứng, phân tầng độ khẩn. Chỉ ghi mục đích nguồn nêu; không mặc định là phân tầng độ khẩn.
- Ghi tên, năm hoặc phiên bản, thời điểm áp dụng. Thang tính điểm thì ghi đủ các thành phần và điểm cắt.

### Bảng 3. Chẩn đoán phân biệt
- Đối tượng là bệnh cụ thể ngang hàng hoặc có triệu chứng, hình ảnh chồng lấp, không phải cây bệnh nguyên.
- 2–4 cặp (hoặc bộ ba) «bệnh đang học và bệnh dễ nhầm», chọn theo khả năng nhầm và hậu quả khi nhầm. Mỗi cặp một khối. Bệnh còn lại trong danh sách của nguồn thì liệt kê ở `### Ghi chú`.
- Ba hàng: «Tiêu chuẩn khẳng định», «Đặc điểm gợi ý», «Tiêu chuẩn loại trừ».
- Chỉ ghi dấu hiệu có giá trị phân biệt. Dấu hiệu gặp ở cả hai thì nói rõ là không phân biệt được.
- Khối này dùng `filters: [display]`, `columnStyle: box`.

### Bảng 4. Trình tự chẩn đoán và kết luận
Bảng dùng khi làm bệnh án: nghĩ đến bệnh → loại trừ tình trạng nguy hiểm hoặc bệnh giả → khẳng định → phân thể → phân độ → căn nguyên → biến chứng → bệnh đồng mắc. Cột: phương tiện, căn cứ quyết định, nội dung ghi vào chẩn đoán. Bỏ bước không áp dụng. `note`: mẫu câu chẩn đoán đầy đủ, ghi tên phân loại hoặc thang điểm đi kèm mỗi thể, độ.

### Bảng 5. Cận lâm sàng theo vai trò
Một khối, chia `sections` theo nhóm; mỗi phương tiện là một hàng, chỉ xuất hiện một lần. Chỉ đưa vào cận lâm sàng liên quan trực tiếp đến bệnh.

Sections (bỏ section không dùng; section chứa phương tiện khẳng định đặt đầu):
1. Nội soi và thăm dò chức năng.
2. Hình ảnh học.
3. Giải phẫu bệnh.
4. Tổng phân tích tế bào máu.
5. Đánh giá chức năng gan.
6. Chức năng thận và điện giải.
7. Xét nghiệm: các xét nghiệm đơn lẻ khác (men tụy, LDH, khí máu, đông máu, ECG...), mỗi loại một hàng.

Cột: `{ id: y, label: "Ý nghĩa cận lâm sàng" }`, `{ id: thay, label: "Giới hạn và thay thế" }`. Gốc khối khai báo `filters: [cls]`.

#### Cột `Ý nghĩa cận lâm sàng`
Mỗi mục: «Mức giá trị: câu hỏi? Kết quả cần tìm → ảnh hưởng đến suy luận hoặc bước tiếp theo».

Mức giá trị (bắt đầu mục bằng một trong ba cụm):
- «Khẳng định»: đủ hoặc là thành phần bắt buộc để xác lập chẩn đoán theo nguồn. Chỉ ghi «tiêu chuẩn vàng» khi nguồn nói vậy.
- «Gợi ý»: thấy được hình ảnh, dấu hiệu trực tiếp của bệnh nhưng chưa đủ kết luận.
- «Gợi ý gián tiếp»: chỉ thấy hậu quả của bệnh ở cơ quan hoặc phương tiện không khảo sát trực tiếp tổn thương. Không gán `cd`.

Mục không nhằm chẩn đoán (loại trừ, theo dõi) thì không cần cụm mức giá trị.

Gộp các kết quả cùng trả lời một câu hỏi. Sắp theo giá trị đối với quyết định. Với hình ảnh học và nội soi, ghi rõ cấu trúc cần khảo sát và dấu hiệu cần tìm.

#### Vai trò `cls`
Dùng thống nhất sáu vai trò dưới đây trong tất cả các bảng CLS của Isolde. Chỉ gán vai trò có căn cứ; một xét nghiệm có thể mang nhiều vai trò, nhưng không cố gán đủ sáu. Nếu không thuộc vai trò nào thì không gán `cls`.

- `cd`, **Chẩn đoán**: cung cấp căn cứ xác định bệnh đang xét.
- `pb`, **Phân biệt**: giúp phân biệt rõ những bệnh/chẩn đoán cụ thể nào, dựa vào dấu hiệu hoặc kiểu kết quả nào.
- `lt`, **Loại trừ**: hỗ trợ loại một bệnh hoặc tình trạng cụ thể; phải nói rõ loại điều gì và trong điều kiện nào. Kết quả bình thường chỉ làm bệnh ít khả năng hơn thì không gán `lt`.
- `md`, **Đánh giá mức độ**: đánh giá mức độ nặng, phạm vi tổn thương, rối loạn chức năng cơ quan, biến chứng hoặc phân tầng nguy cơ khi nguồn có căn cứ.
- `nn`, **Tìm nguyên nhân**: tìm căn nguyên, yếu tố liên quan hoặc yếu tố thúc đẩy có ý nghĩa giải thích bệnh/đợt bệnh. Chỉ đưa bệnh đồng mắc vào vai trò này khi nó có liên quan đến câu hỏi lâm sàng đang xét.
- `td`, **Theo dõi**: đánh giá diễn tiến, đáp ứng điều trị, thuyên giảm, tái phát hoặc biến chứng. Chú ý xu hướng và thời điểm đo; một trị số bất thường đơn lẻ không đồng nghĩa diễn tiến xấu.

Không đồng nhất vai trò với mức độ trực tiếp của bằng chứng: dấu hiệu gián tiếp không tự động trở thành căn cứ `cd`; chỉ gán theo câu hỏi lâm sàng mà xét nghiệm thực sự trả lời.

Không viết lại tên vai trò trong `t`; không dùng `c`, `legend`, `courseLabels` thay cho `cls`.

#### Cột `Giới hạn và thay thế`
Độ nhạy, độ đặc hiệu; tỷ lệ phim hoặc kết quả không điển hình; thời điểm dễ âm tính giả; yếu tố gây nhiễu; chống chỉ định; phương tiện thay thế. Chỉ lấy từ tài liệu; không đề cập thì `"chưa nêu"`.

### Bảng 6. Biến chứng và theo dõi
Một khối, hai `sections`.

**A. Diễn tiến và biến chứng.** Mỗi biến chứng một hàng, `group`: Tại chỗ, Toàn thân (hoặc theo cách chia của nguồn). Cột: `Cơ chế và thời điểm` | `Dấu hiệu nhận biết` | `Định hướng tiếp theo`. Biến chứng đe dọa tính mạng đặt đầu nhóm.

**B. Theo dõi đáp ứng.** Mỗi công cụ (triệu chứng, thang điểm, cận lâm sàng) một hàng. Cột: `Thời điểm` | `Đáp ứng` | `Thất bại hoặc tái phát`. Theo dõi nguy cơ lâu dài (ví dụ ung thư hóa) cũng ghi ở đây.

## Ví dụ (chỉ minh họa định dạng)

```matrix
columns:
  - { id: dd, label: "Đặc điểm và tần suất" }
  - { id: cc, label: "Cơ chế" }
  - { id: gt, label: "Giá trị và cạm bẫy" }
rows:
  - name: "Ợ nóng"
    group: "Cơ năng"
    cells:
      dd:
        - { t: "40% người bệnh" }
      cc:
        - { t: "Thức ăn ứ đọng, lên men ở đoạn xa thực quản" }
      gt:
        - { t: "Cũng gặp ở GERD, dễ bỏ sót co thắt tâm vị, nhất là giai đoạn sớm" }
```

```matrix
filters: [cls]
columns:
  - { id: y, label: "Ý nghĩa cận lâm sàng" }
  - { id: thay, label: "Giới hạn và thay thế" }
rows:
  - name: "X quang ngực thẳng"
    cells:
      y:
        - { t: "Gợi ý gián tiếp: thực quản có ứ đọng? Trung thất dãn rộng, mực nước hơi, mất bóng hơi dạ dày → làm thêm phương tiện khảo sát thực quản" }
      thay:
        - "Không giúp xác định chẩn đoán"
```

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
3. Danh mục cần kiểm chứng, ghi theo vị trí «Bảng – tab hoặc mục – hàng: nội dung».
4. Phần không lập (thể, bảng, bệnh phân biệt) và lý do.
5. Đề xuất bước tiếp theo, một dòng.

## Tự kiểm tra trước khi trả

- Dò lại cột trái của bảng thuật ngữ, thay hết từ còn sót.
- Có tab, cột hay màu nào dựng ra cho đủ khuôn không?
- Tần suất có đúng như nguồn, có bị hiểu thành độ nhạy không?
- Dấu hiệu gián tiếp có bị ghi thành khẳng định không?
- Mỗi phân độ đã rõ trục đo và mục đích chưa?
- Ngưỡng nào thiếu đơn vị, phương pháp đo, bối cảnh?
- Tiêu chuẩn nhiều thành phần đã nói rõ cần «tất cả» hay «ít nhất một» chưa?
- Có biến chứng sau điều trị hoặc liều thuốc lọt vào không?
- Bảng 5: có phương tiện nào bị lặp hàng không?
