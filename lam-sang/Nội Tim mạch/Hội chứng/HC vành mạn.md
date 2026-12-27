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