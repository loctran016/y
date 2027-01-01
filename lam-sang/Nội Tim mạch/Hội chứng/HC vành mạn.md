## Chẩn đoán & Phân thể

```matrix
title: "Hội chứng mạch vành mạn: phân thể và tiêu chuẩn chẩn đoán"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
tabs:
  - label: "Cơ chế thiếu máu"
    sub: "tắc nghẽn, vi mạch, co thắt"
    default: true
    caption: "Trước khi phân thể phải loại trừ hội chứng mạch vành cấp: đau lúc nghỉ kéo dài (thường > 20 phút), đau mới xuất hiện (ít nhất CCS III) hoặc tăng dần; dùng troponin, ưu tiên loại độ nhạy cao. Nền chung: ECG 12 chuyển đạo, siêu âm tim, công thức máu, creatinine, lipid máu, HbA1c và đường huyết đói. CCS (Hội Tim mạch Canada): I đau khi gắng sức nhiều; II gắng sức trung bình; III gắng sức nhẹ; IV khi nghỉ. CCTA: chụp cắt lớp vi tính động mạch vành. CAG: chụp động mạch vành xâm lấn."
    columns:
      - { id: tac-nghen, label: "Hẹp tắc nghẽn", sub: "động mạch vành thượng tâm mạc", dot: amber, highlight: true }
      - { id: vi-mach, label: "Vi mạch", sub: "đau thắt ngực do vi mạch", dot: blue }
      - { id: co-that, label: "Co thắt mạch vành", sub: "Prinzmetal", dot: amber }
    rows:
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          tac-nghen:
            - { k: LS, t: "Đau thắt ngực và/hoặc khó thở khi gắng sức, giảm khi nghỉ hoặc dùng nitrate; thường < 20 phút" }
            - { k: LS, t: "Khả năng mắc tăng khi lớn tuổi, nam giới, có yếu tố nguy cơ tim mạch" }
          vi-mach:
            - { k: LS, t: "Đau thắt ngực khi gắng sức" }
            - { k: LS, t: "Triệu chứng đơn thuần không phân biệt được với hẹp tắc nghẽn*" }
          co-that:
            - { k: LS, t: "Đau khi nghỉ, khả năng gắng sức bình thường; theo chu kỳ, nhiều cơn về đêm và sáng sớm" }
            - { k: LS, t: "Trẻ, ít yếu tố nguy cơ ngoại trừ hút thuốc lá; cũng nghĩ đến khi đã đặt stent mà còn đau dai dẳng" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          tac-nghen:
            - { k: CLS, t: "Hẹp ≥ 50% đường kính lòng mạch là đáng kể; thường gây triệu chứng khi ≥ 70%" }
            - { k: CLS, t: "Hẹp 50–90% trên CCTA hoặc CAG: cần đánh giá thêm chức năng (thiếu máu cục bộ, FFR)" }
            - { k: CLS, t: "Hẹp > 90%: không bắt buộc thăm dò chức năng thêm" }
          vi-mach:
            - { t: "Bộ ba điển hình: đau thắt ngực gắng sức; thiếu máu cơ tim trên thăm dò không xâm lấn; không hẹp hoặc hẹp nhẹ đến trung bình" }
            - { k: CLS, t: "Đánh giá vi mạch: dự trữ lưu lượng mạch vành, kháng lực vi tuần hoàn tối thiểu, chức năng nội mô" }
            - { k: CLS, t: "Ngưỡng bất thường: CFR < 2,0 hoặc IMR ≥ 25*" }
          co-that:
            - { k: CLS, t: "ST chênh lên hoặc chênh xuống thoáng qua trong cơn (thường lúc nghỉ) trên ECG hoặc Holter" }
            - { k: CLS, t: "CCTA hoặc CAG để loại trừ hẹp cố định" }
            - { k: CLS, t: "Nghiệm pháp kích thích khi CAG: tiêm acetylcholine hoặc ergonovine vào động mạch vành" }
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          tac-nghen:
            - { k: CLS, t: "Nguy cơ cao theo chức năng: SPECT/PET thiếu máu > 10% thất trái; siêu âm gắng sức ≥ 3/16 vùng; cộng hưởng từ giảm tưới máu ≥ 2/16 vùng hoặc ≥ 3 vùng rối loạn khi dùng dobutamine; ECG gắng sức tử vong > 3%/năm (thang Duke)" }
            - { k: CLS, t: "Nguy cơ cao theo giải phẫu và xâm lấn: ba nhánh hẹp đoạn gần, thân chung, đoạn gần liên thất trước; FFR ≤ 0,8 hoặc iwFR ≤ 0,89" }
          vi-mach: "chưa nêu"
          co-that: "chưa nêu"
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          tac-nghen:
            - { t: "Mảng xơ vữa động mạch vành ổn định" }
            - { t: "[bổ sung từ Bệnh học]" }
          vi-mach:
            - { t: "Rối loạn dẫn truyền vi tuần hoàn; rối loạn điều hòa tiểu động mạch" }
            - { t: "[bổ sung từ Bệnh học]" }
          co-that:
            - { t: "Co thắt động mạch vành; liên quan hút thuốc lá" }
            - { t: "Cocaine*" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          tac-nghen:
            - { k: CLS, t: "ECG gắng sức (độ nhạy 45–50%): nữ hay dương tính giả, cao tuổi hay âm tính giả; khó đọc ST khi block nhánh trái, Wolff-Parkinson-White, máy tạo nhịp, dùng digitalis, ST chênh xuống ≥ 0,1 mV lúc nghỉ" }
            - { k: CLS, t: "CCTA kém tin cậy khi vôi hóa lan tỏa, nhịp không đều, béo phì nặng, không nín thở được" }
          vi-mach:
            - { t: "Dễ bị quy là đau không do tim vì động mạch vành không hẹp đáng kể*" }
            - { t: "Cần loại trừ thiếu máu, bệnh van tim, bệnh cơ tim phì đại, rối loạn nhịp" }
          co-that:
            - { t: "Đau lúc nghỉ dễ trùng đau thắt ngực không ổn định: loại trừ hội chứng mạch vành cấp trước" }
            - { t: "Co thắt thực quản cũng giảm đau với nitroglycerin (TCVĐ)" }
  - label: "Bệnh cảnh phát hiện"
    sub: "đau, suy tim, không triệu chứng"
    caption: "Đau thắt ngực điển hình khi đủ ba đặc điểm: sau xương ức với tính chất và thời gian điển hình; khởi phát do gắng sức hoặc xúc cảm; giảm khi nghỉ hoặc dùng nitrate trong vài phút. Không điển hình: có hai đặc điểm. Không phải đau thắt ngực: có một hoặc không có. Đích chung của ba cột là xác định bệnh động mạch vành."
    columns:
      - { id: dau, label: "Đau thắt ngực hoặc khó thở", dot: blue, highlight: true }
      - { id: suy-tim, label: "Suy tim mới", sub: "hoặc rối loạn chức năng thất trái", dot: amber }
      - { id: khong, label: "Không triệu chứng", sub: "thầm lặng, tầm soát", dot: blue }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          dau:
            - { k: LS, t: "Đau thắt ngực gắng sức, điển hình hoặc không điển hình" }
            - { k: LS, t: "Tương đương đau ngực: khó thở, tức nặng ngực, cứng hàm khi gắng sức" }
          suy-tim:
            - { k: LS, t: "Triệu chứng suy tim hoặc rối loạn chức năng thất trái mới, nghi do bệnh động mạch vành" }
          khong:
            - { k: LS, t: "Thiếu máu cục bộ cơ tim thầm lặng hoặc phát hiện khi tầm soát" }
            - { k: LS, t: "Chú ý: đái tháo đường, tiền sử gia đình; phi công, tài xế, vận động viên chuyên nghiệp" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          dau:
            - { k: CLS, t: "ECG lúc nghỉ, siêu âm tim, xét nghiệm cơ bản" }
          suy-tim:
            - { k: CLS, t: "BNP hoặc NT-proBNP, siêu âm tim (Bài 3)" }
            - { k: CLS, t: "Rối loạn chức năng thất trái gợi ý bệnh mạch vành: cân nhắc ưu tiên CAG" }
          khong:
            - { k: CLS, t: "Holter ECG" }
            - { k: CLS, t: "Nguy cơ tim mạch cao: cân nhắc hình ảnh chức năng hoặc CCTA" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          dau:
            - { t: "Xác suất tiền nghiệm > 15%: chọn thăm dò không xâm lấn" }
            - { t: "5–15%: cân nhắc sau khi xét thêm yếu tố nguy cơ, ECG, vôi hóa mạch vành" }
            - { t: "< 5%: chỉ thăm dò khi có lý do bắt buộc (ví dụ trước phẫu thuật)" }
          suy-tim:
            - { k: CLS, t: "Phân suất tống máu ≤ 40%: giảm; 41–49%: giảm nhẹ; ≥ 50%: bảo tồn (Bài 3)" }
            - { k: CLS, t: "Ngoài bối cảnh cấp: NT-proBNP < 125 pg/mL hoặc BNP < 35 pg/mL thì ít khả năng suy tim (Bài 3)" }
          khong:
            - { k: CLS, t: "Holter phát hiện khoảng 70% cơn thiếu máu cơ tim thoáng qua không đau" }
            - { k: CLS, t: "Bài không nêu ngưỡng xác định trên Holter" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          dau:
            - { k: LS, t: "Đau < 1 phút: tìm nguyên nhân khác" }
            - { k: LS, t: "Hiện tượng «hâm nóng»: đau giảm khi lặp lại gắng sức cùng cường độ" }
          suy-tim:
            - { k: CLS, t: "Natriuretic peptide tăng do tuổi cao, suy thận, rung nhĩ; có thể thấp giả ở người béo phì (TCVĐ)" }
            - { t: "Suy tim có thể do nhiều nguyên nhân phối hợp: tăng huyết áp, bệnh van tim, bệnh cơ tim" }
          khong:
            - { k: CLS, t: "Thay đổi ST trên Holter (hay gặp ở nữ) không tương quan với nghiệm pháp gắng sức" }
            - { k: CLS, t: "ST chênh xuống trong cơn nhịp nhanh trên thất không phải bằng chứng bệnh mạch vành" }
```

### Ghi chú

**Nguồn:** Bài 5 (Bảng 5.2–5.8, Hình 5.1, theo ESC 2019). Bổ sung từ Bài 3, Bài 4 và Tiếp cận các vấn đề Nội khoa thường gặp (TCVĐ).

**Điểm cần đối chiếu trong tài liệu**

- Phân suất tống máu giảm: Bài 5 ghi < 40%, Bài 3 ghi ≤ 40%. Bảng dùng ngưỡng của Bài 3 vì đó là bài chuyên về suy tim.
- Bảng 5.7 ghi «dạng dốc đặc hiệu hơn dạng đi ngang hoặc đi lên», nhiều khả năng in thiếu chữ «xuống».
- Bài 5 dẫn khuyến cáo AHA/ACC 2021 không nên dùng «đau ngực không điển hình». Bảng vẫn giữ phân loại này vì bảng xác suất tiền nghiệm dựa trên nó.
- FFR ≤ 0,8 và iwFR ≤ 0,89 được Bảng 5.8 xếp là nguy cơ cao. Thực hành còn dùng làm ngưỡng hẹp có ý nghĩa huyết động*.

**Cần kiểm chứng**

- Cơ chế, vi mạch: không phân biệt được bằng triệu chứng; CFR, IMR; dễ bị quy là đau không do tim.
- Cơ chế, co thắt: vai trò của cocaine.

**Không lập cột:** bệnh cảnh ≤ 1 năm và > 1 năm sau hội chứng mạch vành cấp hoặc tái thông, vì bài chỉ liệt kê, không nêu tiêu chuẩn riêng.


## Cơn đau thắt ngực không ổn định

Cơn đau thắt ngực không ổn định trên nền hội chứng mạch vành mạn **không còn được xem là hội chứng mạch vành mạn**. Đó là chuyển sang hội chứng mạch vành cấp, còn hội chứng mạch vành mạn trở thành bệnh nền.

Cách nhận diện là so với cơn đau trước đây của chính người bệnh:

| | Cơn ổn định | Cơn không ổn định |
|:--|:--|:--|
| Khởi phát | Khi gắng sức | Khi nghỉ, hoặc gắng sức nhẹ hơn trước |
| Thời gian | Thường < 20 phút | Lúc nghỉ, thường > 20 phút |
| Diễn tiến | Ít thay đổi | Dày hơn, dài hơn, nặng hơn |
| Nghỉ, nitrate | Giảm | Đáp ứng kém |

- **Tiêu chuẩn gợi ý:** chỉ cần một trong ba: đau lúc nghỉ kéo dài; đau mới xuất hiện ít nhất CCS III; hoặc đau tăng dần (tăng ít nhất 1 độ CCS hoặc ít nhất CCS III).
- **Xác định thể:** không ST chênh lên và troponin không thay đổi động học. Nếu troponin tăng hoặc giảm, kèm bằng chứng thiếu máu cục bộ, thì là nhồi máu cơ tim cấp không ST chênh lên. ECG bình thường không loại trừ.
- **Cơ chế:** thường do mảng xơ vữa mất ổn định tạo huyết khối. Cũng có thể do mất cân bằng cung cầu trên chỗ hẹp sẵn có (thiếu máu, nhịp nhanh, huyết áp cao), gọi là thể thứ phát*.
- **Nguy cơ:** theo giáo trình, 5–10% tử vong và 10–20% tiến triển đến nhồi máu trong vài ngày đến vài tuần. Người đã biết hẹp ≥ 50% và đang dùng aspirin có sẵn 2 điểm TIMI.
- **Cạm bẫy:** không làm nghiệm pháp gắng sức khi chưa loại trừ hoặc chưa xử trí cơn không ổn định.

```matrix
title: "Bảng 4. Trình tự chẩn đoán và kết luận"
note: "Mẫu ổn định: Hội chứng mạch vành mạn, đau thắt ngực CCS II, do xơ vữa (hẹp … nhánh), nguy cơ …, biến chứng …; bệnh đồng mắc …. Mẫu không ổn định: Hội chứng mạch vành cấp, đau thắt ngực không ổn định, giờ thứ …, nguy cơ … (GRACE …, TIMI …), biến chứng …, yếu tố thúc đẩy …, trên nền hội chứng mạch vành mạn; bệnh đồng mắc …. Khi chưa có kết quả troponin chỉ ghi: hội chứng mạch vành cấp không ST chênh lên. Dấu * là ý cần kiểm chứng."
sections:
  - title: "A. Trình tự từng bước"
    columns:
      - { id: pt, label: "Phương tiện" }
      - { id: cc, label: "Căn cứ quyết định" }
      - { id: ghi, label: "Ghi vào chẩn đoán", highlight: true }
    rows:
      - name: "1. Xác định hội chứng"
        cells:
          pt:
            - "Bệnh sử, tiền căn, khám"
            - "ECG 12 chuyển đạo, siêu âm tim"
          cc:
            - "Đặc điểm đau thắt ngực và xác suất tiền nghiệm"
            - "Hoặc đã biết: nhồi máu cũ, đã tái thông, hẹp mạch vành"
          ghi:
            - "Hội chứng mạch vành mạn"
      - name: "2. Diễn tiến"
        dot: red
        cells:
          pt:
            - "So với cơn đau nền"
            - "ECG lặp lại, troponin độ nhạy cao theo phác đồ"
          cc:
            - "Lúc nghỉ, mới ≥ CCS III hoặc tăng dần: chuyển hướng hội chứng mạch vành cấp"
            - "Troponin có động học: nhồi máu; không: đau thắt ngực không ổn định"
          ghi:
            - "Ổn định, hoặc thể hội chứng mạch vành cấp kèm thời điểm khởi phát"
      - name: "3. Phân thể"
        cells:
          pt:
            - "CCTA, CAG, thăm dò chức năng"
            - "ECG trong cơn nếu nghi co thắt"
          cc:
            - "Mức độ hẹp và bằng chứng thiếu máu cục bộ"
            - "Không hẹp đáng kể: xét vi mạch, co thắt"
          ghi:
            - "Hẹp tắc nghẽn (số nhánh), vi mạch hoặc co thắt"
      - name: "4. Mức độ đau"
        cells:
          pt:
            - "Hỏi ngưỡng gắng sức gây đau"
          cc:
            - "Phân độ CCS I–IV"
          ghi:
            - "CCS …"
      - name: "5. Phân tầng nguy cơ"
        cells:
          pt:
            - "Ổn định: ECG gắng sức, hình ảnh chức năng, giải phẫu mạch vành"
            - "Cấp: TIMI, GRACE, tiêu chuẩn ESC 2020"
          cc:
            - "Ổn định: tiêu chuẩn nguy cơ cao (Bảng 2)"
            - "Cấp: rất cao (can thiệp < 2 giờ), cao (< 24 giờ) hoặc thấp"
          ghi:
            - "Mức nguy cơ, kèm điểm số nếu là cấp"
      - name: "6. Bệnh nguyên"
        cells:
          pt:
            - "Yếu tố nguy cơ, xét nghiệm, hình ảnh mạch vành"
          cc:
            - "Thường là xơ vữa"
            - "[bổ sung từ Bệnh học]"
          ghi:
            - "Do xơ vữa động mạch vành, hoặc nguyên nhân khác"
      - name: "7. Yếu tố thúc đẩy"
        cells:
          pt:
            - "Sinh hiệu, công thức máu, ECG"
            - "TSH nếu lâm sàng nghi ngờ"
          cc:
            - "Tăng nhu cầu hoặc giảm cung cấp oxy: nhịp nhanh, huyết áp cao, thiếu máu"
            - "Ngưng thuốc, nhiễm khuẩn*"
          ghi:
            - "Ghi yếu tố thúc đẩy khi có cơn nặng lên"
      - name: "8. Biến chứng và đồng mắc"
        cells:
          pt:
            - "Khám, siêu âm tim, ECG, xét nghiệm cơ bản"
          cc:
            - "Suy tim, rối loạn nhịp, biến chứng cơ học"
            - "Tăng huyết áp, đái tháo đường, bệnh thận mạn, COPD"
          ghi:
            - "Liệt kê biến chứng và bệnh đồng mắc"
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: xn, label: "Cận lâm sàng" }
      - { id: kq, label: "Kết quả định hướng" }
    rows:
      - name: "Xơ vữa"
        cells:
          xn:
            - "Lipid máu, HbA1c, đường huyết đói, creatinine"
            - "CCTA hoặc CAG; siêu âm động mạch cảnh"
          kq:
            - "Có yếu tố nguy cơ, có mảng xơ vữa hoặc hẹp"
      - name: "Vi mạch, co thắt"
        cells:
          xn:
            - "CFR, kháng lực vi tuần hoàn"
            - "Holter; nghiệm pháp kích thích khi CAG"
          kq:
            - "Rối loạn chức năng vi mạch"
            - "ST thay đổi thoáng qua trong cơn, không hẹp cố định"
      - name: "Thiếu máu, cường giáp"
        cells:
          xn:
            - "Công thức máu; TSH khi nghi ngờ"
          kq:
            - "Hemoglobin giảm, chức năng giáp bất thường"
      - name: "Rối loạn nhịp"
        cells:
          xn:
            - "ECG, Holter"
          kq:
            - "Nhịp nhanh, rung nhĩ hoặc rối loạn dẫn truyền"
      - name: "Bệnh tim khác"
        cells:
          xn:
            - "Siêu âm tim"
          kq:
            - "Bệnh van tim, bệnh cơ tim phì đại, rối loạn vận động vùng"
```

### Điểm cần đối chiếu trong tài liệu

- **Đau tăng dần:** Bài 4 viết «tăng ít nhất 1 độ CCS **hoặc** ít nhất CCS III». Định nghĩa thường dùng là tăng ít nhất 1 độ **và đạt** ít nhất CCS III*.
- **Thang GRACE:** các số ở Bảng 4.8 giống hệ số hơn là điểm cộng trực tiếp, nên tính GRACE bằng công cụ tính điểm.

Mình sẽ mở lại hai hướng dẫn trong project để làm Bảng 5 và phần nhận bệnh – theo dõi cho hội chứng mạch vành mạn.

## Bảng 5. Cận lâm sàng theo vai trò

```matrix
title: "Bảng 5. Cận lâm sàng trong hội chứng mạch vành mạn"
filters: [cls]
layout: { head: 92, min: 600 }
sections:
  - title: "1. Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Hồng cầu"
        cells:
          y:
            - { cls: pb, t: "Có yếu tố làm tăng đau thắt ngực không? Hemoglobin giảm → xử trí thiếu máu, tìm nguyên nhân" }
            - { cls: td, t: "Có chảy máu khi dùng thuốc chống huyết khối không? Hemoglobin giảm so với trước → tìm chảy máu tiêu hóa, xét lại phác đồ; người ổn định > 1 năm làm mỗi 2 năm" }
          thay: "chưa nêu"
  - title: "2. Đánh giá chức năng gan"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Chức năng gan"
        cells:
          y:
            - { cls: td, t: "Có suy gan làm tăng nguy cơ chảy máu không? Có → thận trọng khi phối hợp thuốc chống huyết khối" }
            - { cls: td, t: "Theo dõi dài hạn khi đang dùng thuốc: mỗi 2 năm ở người ổn định > 1 năm" }
          thay: "chưa nêu"
  - title: "3. Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Creatinine, eGFR"
        cells:
          y:
            - { cls: td, t: "Thuốc nào phải tránh? eGFR < 30: không dùng ranolazine, trimetazidine; eGFR < 45: thận trọng spironolactone, eplerenone" }
            - { cls: td, t: "Nguy cơ thế nào? eGFR 15–59: tăng nguy cơ thiếu máu cục bộ; eGFR < 15 hoặc lọc máu: nguy cơ chảy máu cao (mL/phút/1,73 m²)" }
          thay: "chưa nêu"
      - name: "Điện giải, kali"
        cells:
          y:
            - { cls: td, t: "Dùng kháng aldosterone được không? Kali ≥ 5 mmol/L → thận trọng" }
            - { cls: pb, t: "Trước ECG gắng sức: có rối loạn điện giải không? Có → chống chỉ định tương đối" }
          thay: "chưa nêu"
  - title: "4. Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Siêu âm tim lúc nghỉ"
        cells:
          y:
            - { cls: cd, t: "Có rối loạn vận động vùng không? Thấy trong hoặc ngay sau cơn → ủng hộ thiếu máu cục bộ" }
            - { cls: pb, t: "Nguyên nhân khác hay bệnh đi kèm? Tìm bệnh van tim, bệnh cơ tim, suy tim" }
            - { cls: td, t: "Chức năng thất trái? Rối loạn trước đó: đánh giá lại sau 8–12 tuần; ổn định: mỗi 3–5 năm" }
          thay:
            - "Cửa sổ kém: dùng chất cản âm"
            - "Không kết luận được: cộng hưởng từ tim"
      - name: "Siêu âm tim gắng sức"
        cells:
          y:
            - { cls: cd, t: "Có thiếu máu cục bộ khi gắng sức không? Rối loạn vận động vùng xuất hiện → chẩn đoán, đồng thời đánh giá sống còn cơ tim" }
            - { cls: td, t: "Nguy cơ cao? Giảm động hoặc vô động ≥ 3/16 vùng → xét chụp mạch vành, tái thông" }
          thay:
            - "Độ nhạy / đặc hiệu (%): thể lực 80–85 / 80–88; dobutamine 79–83 / 82–86; giãn mạch 72–79 / 92–95"
            - "Không phát hiện hẹp nhẹ không gây thiếu máu"
      - name: "Cộng hưởng từ tim"
        cells:
          y:
            - { cls: cd, t: "Có thiếu máu khi gắng sức, có sẹo nhồi máu không? Giảm tưới máu, tăng cản từ muộn → xác định tổn thương" }
            - { cls: td, t: "Nguy cơ cao? Giảm tưới máu ≥ 2/16 vùng hoặc ≥ 3 vùng rối loạn với dobutamine" }
          thay:
            - "Xem xét khi siêu âm tim đã cản âm vẫn không kết luận; loại trừ người có chống chỉ định"
            - "Độ nhạy / đặc hiệu (%): dobutamine 79–88 / 81–91; giãn mạch 67–94 / 61–85"
      - name: "SPECT, PET gắng sức"
        cells:
          y:
            - { cls: cd, t: "Có vùng giảm tưới máu khi gắng sức không? Có → thiếu máu cục bộ" }
            - { cls: td, t: "Vùng thiếu máu rộng? > 10% thất trái → nguy cơ cao, cân nhắc tái thông" }
          thay:
            - "Độ nhạy / đặc hiệu (%): SPECT thể lực 73–92 / 63–87; SPECT giãn mạch 90–91 / 75–84; PET 81–97 / 74–91"
      - name: "CCTA"
        cells:
          y:
            - { cls: cd, t: "Có hẹp ≥ 50% hay mảng xơ vữa không? Hẹp 50–90% → thăm dò chức năng thêm" }
            - { cls: lt, t: "Nghi co thắt: không có hẹp đáng kể → loại trừ hẹp cố định, không loại trừ co thắt hay bệnh vi mạch" }
            - { cls: td, t: "Ba nhánh hẹp đoạn gần, thân chung, đoạn gần liên thất trước → nguy cơ cao" }
          thay:
            - "Tránh khi vôi hóa lan tỏa, nhịp không đều, béo phì nặng, không nín thở được; cần thuốc cản quang"
            - "Không dùng theo dõi hình thái ở người đã biết bệnh, trừ cầu nối"
      - name: "Chụp mạch vành xâm lấn (CAG)"
        cells:
          y:
            - { cls: cd, t: "Giải phẫu hẹp ra sao? Ưu tiên khi khả năng mắc cao kèm triệu chứng kháng trị, đau ở gắng sức thấp hoặc rối loạn chức năng thất trái" }
            - { cls: lt, t: "Nghi co thắt: loại trừ hẹp cố định" }
            - { cls: td, t: "Đang theo dõi: chỉ định khi thăm dò không xâm lấn nguy cơ cao hoặc đau CCS III–IV" }
          thay:
            - "Biến chứng nặng đường đùi 0,5–2%; tử vong, nhồi máu, đột quỵ 0,1–0,2%"
            - "Không làm khi người bệnh từ chối, hoặc tái thông không cải thiện chức năng, chất lượng sống"
      - name: "X-quang ngực"
        cells:
          y:
            - { cls: pb, t: "Có suy tim hay bệnh hô hấp không? Làm khi triệu chứng không điển hình hoặc nghi các bệnh này" }
          thay:
            - "Không đặc hiệu cho hội chứng mạch vành mạn, không phân tầng nguy cơ"
      - name: "Siêu âm động mạch cảnh"
        cells:
          y:
            - { cls: cd, t: "Có xơ vữa ở mạch khác không? Có mảng xơ vữa → ủng hộ bệnh nguyên xơ vữa" }
          thay:
            - "Xem xét khi chưa biết bệnh xơ vữa trước đó"
  - title: "5. Xét nghiệm"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "ECG lúc nghỉ"
        cells:
          y:
            - { cls: cd, t: "Có ST thay đổi động trong cơn không? Có → ủng hộ thiếu máu; chênh thoáng qua lúc nghỉ → nghĩ co thắt" }
            - { cls: pb, t: "Có sóng Q, block nhánh trái, block nhĩ thất, rung nhĩ không? Gợi ý gián tiếp, ảnh hưởng chọn nghiệm pháp và thuốc" }
            - { cls: td, t: "Làm mỗi lần khám: nhịp tim, rối loạn nhịp, thiếu máu cục bộ mới" }
          thay:
            - "Bình thường không loại trừ bệnh mạch vành"
            - "ST chênh xuống trong nhịp nhanh trên thất không phải bằng chứng"
      - name: "Troponin độ nhạy cao"
        cells:
          y:
            - { cls: lt, t: "Nghi hội chứng mạch vành cấp: có nhồi máu không? Không có động học theo phác đồ → loại trừ nhồi máu" }
          thay:
            - "Không loại trừ đau thắt ngực không ổn định"
      - name: "ECG gắng sức"
        cells:
          y:
            - { cls: cd, t: "Có thiếu máu do gắng sức không? ST chênh xuống > 1 mm đi ngang hoặc dốc xuống tại J80 → dương tính" }
            - { cls: td, t: "Nguy cơ và đáp ứng điều trị? Duke > 3%/năm, gắng sức kém, rối loạn nhịp, huyết áp đáp ứng bất thường" }
          thay:
            - "Độ nhạy 45–50%, đặc hiệu 85–90%; nữ hay dương tính giả, cao tuổi hay âm tính giả"
            - "Không diễn giải được khi block nhánh trái, máy tạo nhịp, Wolff-Parkinson-White, digitalis, ST chênh xuống ≥ 0,1 mV lúc nghỉ"
            - "Chống chỉ định: nhồi máu cấp, đau không ổn định chưa điều trị, loạn nhịp gây rối loạn huyết động, hẹp chủ nặng, suy tim có triệu chứng, thuyên tắc phổi, viêm cơ tim hoặc màng ngoài tim, bóc tách chủ"
      - name: "Holter ECG"
        cells:
          y:
            - { cls: cd, t: "Có thiếu máu thầm lặng hay co thắt không? ST thay đổi thoáng qua → ủng hộ" }
            - { cls: pb, t: "Đau ngực kèm nghi rối loạn nhịp: xác định loại loạn nhịp" }
          thay:
            - "Không thay nghiệm pháp gắng sức, không làm thường quy"
      - name: "Lipid máu"
        cells:
          y:
            - { cls: td, t: "LDL-C đạt đích chưa? < 1,4 mmol/L (55 mg/dL) và giảm ≥ 50%; chưa đạt → tăng cường điều trị" }
          thay: "chưa nêu"
      - name: "Đường huyết đói, HbA1c"
        cells:
          y:
            - { cls: cd, t: "Có đái tháo đường type 2 đi kèm không? Có → đổi mức nguy cơ và chọn thuốc" }
          thay:
            - "Không kết luận được: nghiệm pháp dung nạp glucose"
      - name: "TSH"
        cells:
          y:
            - { cls: pb, t: "Có cường giáp làm nặng triệu chứng không? Có → điều trị, chọn thuốc giảm nhịp" }
          thay:
            - "Chỉ làm khi lâm sàng nghi bệnh giáp"
      - name: "BNP, NT-proBNP"
        cells:
          y:
            - { cls: lt, t: "Khó thở ngoài bối cảnh cấp có do suy tim không? NT-proBNP < 125 hoặc BNP < 35 pg/mL → loại trừ (Bài 3)" }
          thay:
            - "Tăng do tuổi, suy thận, rung nhĩ; thấp giả khi béo phì (TCVĐ)"
      - name: "FFR, iwFR"
        cells:
          y:
            - { cls: cd, t: "Chỗ hẹp có ảnh hưởng huyết động không? FFR ≤ 0,8 hoặc iwFR ≤ 0,89 → có, cân nhắc tái thông" }
          thay:
            - "Xâm lấn, đo khi CAG; thay bằng thăm dò chức năng không xâm lấn"
      - name: "CFR, kháng lực vi mạch"
        cells:
          y:
            - { cls: cd, t: "Có rối loạn vi mạch không khi mạch vành không hẹp đáng kể? CFR < 2,0 hoặc IMR ≥ 25 → ủng hộ*" }
          thay: "chưa nêu"
      - name: "Nghiệm pháp kích thích co thắt"
        cells:
          y:
            - { cls: cd, t: "Có co thắt mạch vành không? Tiêm acetylcholine hoặc ergonovine gây co thắt → xác nhận" }
          thay:
            - "Chỉ thực hiện trong CAG"
```

## Phần 2. Nhận bệnh và theo dõi

### A. Rà soát chẩn đoán chuyển đến

1. Có đúng hội chứng mạch vành mạn không? → Bảng 4, bước 1.
2. Có đang chuyển thành hội chứng mạch vành cấp không? → Bảng 4, bước 2; Bảng 5, ECG và troponin.
3. Thể tắc nghẽn, vi mạch hay co thắt, bằng chứng nào? → Bảng 2, tab Cơ chế.
4. CCS mấy, nguy cơ tử vong mỗi năm cao (≥ 3%), trung bình (1–2,9%) hay thấp (< 1%)? → Bảng 2, hàng phân tầng.
5. Bệnh nguyên và yếu tố thúc đẩy đã rõ chưa? → Bảng 4, phần B.
6. Còn chẩn đoán nào giải thích tốt hơn? → Bảng 2, hàng yếu tố gây nhiễu.
7. Biến chứng và bệnh đồng mắc nào? → Bảng 4, bước 8.
8. Hội chứng mạch vành cấp hoặc tái thông cách đây < 1 năm hay > 1 năm? → mốc ở Bảng 2 bên dưới.

```matrix
title: "Nhận bệnh, Bảng 1: rà soát bất thường"
layout: { head: 92, min: 640 }
sections:
  - title: "Lâm sàng"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Sinh hiệu, nước tiểu"
        cells:
          do:
            - "Nhịp nghỉ 55–60 lần/phút nếu dùng chẹn beta"
            - "Huyết áp kiểm soát, không dưới 130/80 mmHg"
          bat:
            - "Tụt huyết áp, mạch không đều"
            - "Nhịp ≤ 50–55 lần/phút"
          bc:
            - "Bệnh: rối loạn nhịp, sốc tim"
            - "Điều trị: chậm nhịp, tụt huyết áp do thuốc"
      - name: "Triệu chứng chính"
        cells:
          do:
            - "Cơn thưa hơn, gắng sức được nhiều hơn, CCS giảm"
            - "Ít phải dùng nitrate tác dụng ngắn"
          bat:
            - "Đau lúc nghỉ > 20 phút, mới xuất hiện từ CCS III hoặc tăng dần: xử trí như hội chứng mạch vành cấp"
            - "Khó thở mới hoặc tăng"
          bc:
            - "Bệnh: hội chứng mạch vành cấp, suy tim"
            - "Điều trị: huyết khối trong stent, nhất là khi ngưng sớm ức chế P2Y12"
      - name: "Dấu khám"
        cells:
          do:
            - "Phổi không ran, không phù, tim đều"
          bat:
            - "Ran ẩm, tiếng T3, âm thổi mới"
            - "Phù mới"
          bc:
            - "Bệnh: suy tim, biến chứng cơ học sau nhồi máu"
            - "Điều trị: phù cổ chân do amlodipine"
      - name: "Ống thông, vị trí chọc mạch"
        cells:
          do:
            - "Khô, không khối máu tụ, mạch xa rõ"
          bat:
            - "Chảy máu, máu tụ lớn dần, mất mạch xa"
          bc:
            - "Điều trị: xuất huyết hoặc tổn thương mạch sau thủ thuật"
      - name: "Hô hấp, cơ quan khác"
        cells:
          do:
            - "Không khó thở, không dấu thần kinh hay tiêu hóa mới"
          bat:
            - "Tiêu phân đen, yếu liệt mới"
            - "Khò khè"
          bc:
            - "Điều trị: xuất huyết tiêu hóa hoặc nội sọ do chống huyết khối"
            - "Điều trị: co thắt phế quản do chẹn beta"
            - "Bệnh: đột quỵ do xơ vữa hoặc rung nhĩ"
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Hemoglobin"
        cells:
          do:
            - "Ổn định so với nền"
          bat:
            - "Giảm so với lần trước"
          bc:
            - "Điều trị: chảy máu do chống huyết khối"
  - title: "Đánh giá chức năng gan"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Men gan"
        cells:
          do:
            - "Không tăng so với nền"
          bat:
            - "Tăng mới*"
          bc:
            - "Điều trị: độc tính gan do statin*"
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Creatinine, kali"
        cells:
          do:
            - "eGFR và kali ổn định"
          bat:
            - "Kali ≥ 5 mmol/L"
            - "eGFR giảm, nhất là xuống < 30"
          bc:
            - "Điều trị: ức chế men chuyển, kháng aldosterone"
            - "Điều trị: tổn thương thận do thuốc cản quang*"
  - title: "Hình ảnh học"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Siêu âm tim"
        cells:
          do:
            - "Phân suất tống máu ổn định hoặc cải thiện"
          bat:
            - "Tràn dịch màng tim sau thủ thuật*"
            - "Vùng rối loạn vận động mới, phân suất tống máu giảm"
          bc:
            - "Bệnh: nhồi máu mới, suy tim"
            - "Điều trị: thủng mạch vành, chèn ép tim*"
      - name: "Thăm dò gắng sức"
        cells:
          do:
            - "Gắng sức tốt hơn, vùng thiếu máu không rộng thêm"
          bat:
            - "Thiếu máu > 10% thất trái, ST chênh ở công tải thấp"
          bc:
            - "Bệnh: xơ vữa tiến triển"
            - "Điều trị: tái hẹp stent hoặc tắc cầu nối*"
  - title: "Xét nghiệm"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "ECG"
        cells:
          do:
            - "Không thay đổi ST-T mới"
          bat:
            - "ST thay đổi mới, sóng Q mới"
            - "Block, rung nhĩ, QT dài"
          bc:
            - "Bệnh: nhồi máu, rối loạn nhịp"
            - "Điều trị: block do thuốc giảm nhịp, QT dài do ranolazine"
      - name: "Troponin"
        cells:
          do:
            - "Không có động học"
          bat:
            - "Tăng hoặc giảm có động học"
          bc:
            - "Bệnh: nhồi máu cơ tim"
            - "Điều trị: nhồi máu quanh thủ thuật*"
      - name: "LDL-C, HbA1c"
        cells:
          do:
            - "Đạt đích"
          bat:
            - "LDL-C ≥ 1,4 mmol/L, HbA1c tăng"
          bc: []
```

```matrix
title: "Nhận bệnh, Bảng 2: không đỡ và rà phác đồ"
layout: { head: 92, min: 600 }
sections:
  - title: "Vì sao không đỡ"
    columns:
      - { id: goi, label: "Gợi ý" }
      - { id: lam, label: "Việc cần làm" }
    rows:
      - name: "Sai chẩn đoán"
        cells:
          goi:
            - "Đau không liên quan gắng sức, < 1 phút"
            - "Còn đau dù không hẹp đáng kể"
          lam:
            - "Khai thác lại; tìm co thắt thực quản, hẹp chủ, bệnh cơ tim phì đại"
            - "Xét vi mạch, co thắt: CFR, Holter, nghiệm pháp kích thích"
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          goi:
            - "Còn hút thuốc; huyết áp, đường huyết, LDL-C chưa đạt"
            - "Thiếu máu, cường giáp, rung nhĩ nhanh"
          lam:
            - "Điều trị từng yếu tố rồi đánh giá lại"
      - name: "Biến chứng mới"
        cells:
          goi:
            - "Cơn đổi tính chất, khó thở, loạn nhịp"
          lam:
            - "ECG, troponin, siêu âm tim; hướng hội chứng mạch vành cấp thì hội chẩn ngay"
      - name: "Điều trị chưa đủ"
        cells:
          goi:
            - "Còn đau sau 2–4 tuần; quên thuốc; nhịp nghỉ > 60 lần/phút"
          lam:
            - "Kiểm tra tuân thủ, chỉnh liều, phối hợp thuốc"
            - "Thất bại điều trị nội khoa tối ưu: chụp mạch vành, xét tái thông"
  - title: "Rà phác đồ"
    columns:
      - { id: can, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          can:
            - "Thuốc lá, BMI < 23, vận động 30–60 phút, rượu < 100 g/tuần, tiêm cúm"
            - "Statin, LDL-C, huyết áp, HbA1c"
          sua:
            - "LDL-C chưa đạt: tăng statin tối đa dung nạp, thêm ezetimibe, rồi ức chế PCSK9 nếu nguy cơ rất cao"
            - "Có biến cố thứ hai trong 2 năm: hạ đích còn < 1,0 mmol/L"
            - "Còn hút thuốc: tư vấn cai, thay thế nicotine"
      - name: "Thuốc chính: chống đau"
        cells:
          can:
            - "Nitroglycerin ngậm 0,3–0,6 mg mỗi 5 phút, tối đa 1,2 mg trong 15 phút"
            - "Chẹn beta và/hoặc chẹn kênh calci"
          sua:
            - "Chưa kiểm soát: phối hợp chẹn beta với chẹn calci DHP, rồi thuốc hàng hai"
            - "Nhịp ≤ 50–55: giảm hoặc ngưng thuốc giảm nhịp, dùng DHP, nitrate"
            - "Rối loạn chức năng thất trái: ngưng verapamil, diltiazem"
            - "Co thắt mạch vành: ngưng chẹn beta, dùng chẹn calci, nitrate tác dụng dài"
      - name: "Thuốc chính: phòng biến cố"
        cells:
          can:
            - "Aspirin 75–100 mg/ngày; không dung nạp thì clopidogrel 75 mg/ngày"
            - "Sau stent: aspirin với clopidogrel 6 tháng"
          sua:
            - "Nguy cơ chảy máu đe dọa tính mạng: rút DAPT còn 1–3 tháng"
            - "Nguy cơ xuất huyết tiêu hóa cao: thêm ức chế bơm proton"
            - "Rung nhĩ có chỉ định theo CHA2DS2-VASc: thêm kháng đông, ưu tiên NOAC, chỉnh lại kháng tiểu cầu"
      - name: "Dịch, hỗ trợ cơ quan"
        cells:
          can:
            - "Sung huyết, phân suất tống máu, eGFR, kali"
          sua:
            - "Phân suất tống máu ≤ 40%: thêm ức chế men chuyển và chẹn beta nếu chưa có"
            - "Sau nhồi máu, đã dùng hai thuốc trên, EF ≤ 35% kèm đái tháo đường hoặc suy tim: thêm spironolactone hoặc eplerenone"
      - name: "Thuốc nền, tương tác"
        cells:
          can:
            - "Thuốc ức chế PDE-5, omeprazole, thuốc ảnh hưởng CYP3A, thuốc kéo dài QT"
          sua:
            - "Có dùng PDE-5: không dùng nitrate"
            - "Clopidogrel kèm omeprazole, esomeprazole: đổi thuốc ức chế bơm proton"
            - "Ivabradine kèm rung nhĩ, verapamil hoặc diltiazem: ngưng ivabradine"
            - "Parkinson: ngưng trimetazidine"
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          can:
            - "Kết quả CCTA, CAG, FFR; vị trí và ngày đặt stent, cầu nối"
          sua:
            - "Nguy cơ cao mà chưa chụp mạch: hội chẩn tim mạch can thiệp"
            - "Hẹp > 90%, FFR ≤ 0,8, thiếu máu > 10% hoặc EF ≤ 35% do mạch vành: cân nhắc tái thông"
            - "Cần mổ ngoài tim sau stent: hoãn mổ chương trình, thường 6 tháng"
      - name: "Mốc, người quyết định"
        cells:
          can:
            - "Ngày biến cố, tái thông, khởi trị; bác sĩ điều trị, tim mạch can thiệp, lựa chọn của người bệnh"
          sua:
            - "Mới khởi trị: hẹn đánh giá đáp ứng sau 2–4 tuần"
            - "< 1 năm: tái khám ít nhất 2 lần; rối loạn thất trái thì siêu âm lại sau 8–12 tuần"
            - "> 1 năm: khám hằng năm, xét nghiệm mỗi 2 năm, siêu âm tim mỗi 3–5 năm"
```

### Ghi chú

**Nguồn:** Chẩn đoán Bài 5 (và Bài 3, 4); Điều trị Bài 2 «Tiếp cận điều trị hội chứng mạch vành mạn»; TCVĐ.

**Điểm cần đối chiếu**

- Vùng thiếu máu nguy cơ cao: Bài 5 ghi > 10%, bài Điều trị Bảng 2.2 ghi ≥ 10%. Mình dùng > 10% vì khớp Lưu đồ 2.2.
- Bảng 2.5 có hai dòng clopidogrel 3 tháng gần giống nhau nhưng khác mức khuyến cáo. Dòng sau có thể là 1 tháng*.
- Đoạn PEGASUS ghi «prasugrel 90 hoặc 60 mg × 2», đúng ra là ticagrelor (khớp Bảng 2.6).

**Cần kiểm chứng:** ngưỡng CFR và IMR; các mục có dấu * trong phần nhận bệnh (độc tính gan do statin, tổn thương thận do cản quang, biến chứng thủ thuật, tái hẹp).

Bảng 1 và Bảng 3 của phần 1 chưa làm; nếu cần đủ bộ thì mình làm tiếp hai bảng này.