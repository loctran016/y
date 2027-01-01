## Bảng 1. Xác định hội chứng và mức độ khẩn

```matrix
title: "Bảng 1. Suy tim: xác định hội chứng và mức độ khẩn"
note: "Dấu * = chưa có trong tài liệu, cần kiểm chứng. (TCVĐ) = giáo trình Tiếp cận các vấn đề Nội khoa thường gặp. LR = tỉ số khả dĩ."
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
cellStyle: fill
sections:
  - title: "A. Tiêu chuẩn xác định"
    columns:
      - { id: toan-cau, label: "Định nghĩa toàn cầu 2021" }
      - { id: framingham, label: "Tiêu chuẩn Framingham" }
      - { id: gia-tri, label: "Dấu hiệu giá trị cao" }
      - { id: phan-biet, label: "Chẩn đoán phân biệt ban đầu", dot: amber }
    rows:
      - name: "Thành phần"
        cells:
          toan-cau:
            - { k: LS, t: "Triệu chứng và dấu hiệu do bất thường cấu trúc hoặc chức năng tim" }
            - { k: CLS, t: "Kèm ít nhất 1: tăng peptid lợi niệu natri, hoặc bằng chứng khách quan sung huyết phổi hay hệ thống" }
          framingham:
            - { k: LS, t: "Chính: khó thở kịch phát về đêm hoặc khi nằm, tĩnh mạch cảnh nổi, ran phổi, tim to, phù phổi cấp, T3, áp lực tĩnh mạch > 16 cmH₂O, phản hồi gan – tĩnh mạch cảnh" }
            - { k: LS, t: "Phụ: phù mắt cá, ho về đêm, khó thở gắng sức, gan to, tràn dịch màng phổi, dung tích sống giảm 1/3, nhịp tim > 120/phút" }
            - { k: LS, t: "Chính hoặc phụ: giảm > 4,5 kg trong 5 ngày khi điều trị" }
          gia-tri:
            - { k: LS, t: "T3 (LR+ 11); phản hồi bụng – tĩnh mạch cảnh (6,4)" }
            - { k: LS, t: "Mỏm tim lệch, tiền sử suy tim (5,8); nhịp nhanh > 100/phút (5,5); tĩnh mạch cảnh nổi (5,1)" }
          phan-biet:
            - { k: LS, t: "Hô hấp: COPD, hen, viêm phổi, thuyên tắc phổi" }
            - { k: LS, t: "Ứ dịch ngoài tim: bệnh thận, xơ gan, suy tĩnh mạch, do thuốc (TCVĐ)" }
      - name: "Cách áp dụng"
        cells:
          toan-cau:
            - { k: CLS, t: "Bối cảnh không cấp: NT-proBNP < 125 hoặc BNP < 35 pg/mL thì ít khả năng" }
          framingham:
            - { k: LS, t: "Đủ khi có ≥ 2 tiêu chuẩn chính, hoặc 1 chính + 2 phụ" }
            - { k: LS, t: "Tiêu chuẩn phụ chỉ tính khi không do bệnh khác" }
          gia-tri:
            - { k: LS, t: "Không dấu hiệu đơn lẻ nào đủ loại trừ (LR- thấp nhất 0,45)" }
          phan-biet:
            - { k: LS, t: "Xác định được bệnh khác không loại trừ suy tim đồng mắc*" }
  - title: "B. Tình trạng đe dọa tính mạng"
    columns:
      - { id: phu-phoi, label: "Phù phổi cấp", dot: red, highlight: true }
      - { id: giam-tuoi-mau, label: "Choáng tim, giảm tưới máu", dot: red }
      - { id: thuc-day, label: "Yếu tố thúc đẩy tối cấp", sub: "CHAMPIT", dot: red }
    rows:
      - name: "Nhận diện"
        cells:
          phu-phoi:
            - { k: LS, t: "Khó thở rất nặng, phải ngồi, khạc bọt hồng" }
            - { k: LS, t: "Ran ở cả hai phế trường" }
          giam-tuoi-mau:
            - { k: LS, t: "Tụt huyết áp, áp lực mạch hẹp, chi mát, tím" }
            - { k: LS, t: "Rối loạn tri giác, thiểu niệu*" }
          thuc-day:
            - { k: LS, t: "Hội chứng vành cấp, tăng huyết áp, rối loạn nhịp, biến chứng cơ học" }
            - { k: LS, t: "Thuyên tắc phổi, nhiễm trùng, chèn ép tim" }
      - name: "Định hướng tiếp theo"
        cells:
          phu-phoi:
            - { k: LS, t: "Ổn định người bệnh trước, khai thác chi tiết sau" }
            - { k: CLS, t: "SpO₂ hoặc khí máu, điện tâm đồ, X-quang ngực" }
          giam-tuoi-mau:
            - { k: CLS, t: "Siêu âm tim khẩn: chức năng hai thất, chèn ép tim, biến chứng cơ học" }
          thuc-day:
            - { k: CLS, t: "Điện tâm đồ, troponin, siêu âm tim" }
            - { k: CLS, t: "Theo nghi ngờ: xét nghiệm nhiễm trùng, CT mạch máu phổi*" }
  - title: "C. Trục phân loại"
    columns:
      - { id: dien-tien, label: "Diễn tiến" }
      - { id: ef, label: "Phân suất tống máu" }
      - { id: buong-tim, label: "Buồng tim" }
      - { id: muc-do, label: "Mức độ và giai đoạn" }
    rows:
      - name: "Phân thể"
        cells:
          dien-tien:
            - "Cấp mới khởi phát"
            - "Đợt mất bù cấp"
            - "Mạn"
          ef:
            - "Giảm: ≤ 40%"
            - "Giảm nhẹ: 41–49%"
            - "Bảo tồn: ≥ 50%"
          buong-tim:
            - "Trái"
            - "Phải"
            - "Toàn bộ"
          muc-do:
            - "NYHA I–IV"
            - "ACC/AHA A–D (A, B chưa có triệu chứng)"
      - name: "Căn cứ xác định"
        cells:
          dien-tien:
            - { k: LS, t: "Tiền sử và tốc độ khởi phát" }
          ef:
            - { k: CLS, t: "Siêu âm tim" }
          buong-tim:
            - { k: LS, t: "Kiểu sung huyết" }
            - { k: CLS, t: "Siêu âm tim" }
          muc-do:
            - { k: LS, t: "Mức hạn chế gắng sức" }
            - { k: CLS, t: "Bệnh tim cấu trúc" }
```

## Bảng 2. Phân thể và tiêu chuẩn chẩn đoán

```matrix
title: "Bảng 2. Suy tim: phân thể và tiêu chuẩn chẩn đoán"
note: "Đỏ = cấp cứu hoặc nguy cơ tử vong cao; vàng = cần phân tầng, loại trừ; xanh = ít khẩn hơn. Dấu * = cần kiểm chứng."
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
cellStyle: fill
layout: { head: 112, min: 760 }
tabs:
  - label: "Diễn tiến"
    sub: "quyết định mức độ khẩn"
    default: true
    caption: "Hai thể cấp có chung dấu hiệu cảnh báo: phù phổi cấp, tụt huyết áp, giảm tưới máu, nhịp thở > 30/phút, SpO₂ < 90% (TCVĐ)."
    columns:
      - { id: cap-moi, label: "Cấp mới khởi phát", dot: red, highlight: true }
      - { id: mat-bu, label: "Đợt mất bù cấp", dot: red }
      - { id: man, label: "Mạn ổn định", dot: blue }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          cap-moi:
            - { k: LS, t: "Khó thở đột ngột hoặc tăng nhanh, cả khi nghỉ" }
          mat-bu:
            - { k: LS, t: "Triệu chứng đã có nặng lên đến mức phải nhập viện" }
          man:
            - { k: LS, t: "Khó thở gắng sức, mệt, giảm khả năng gắng sức" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          cap-moi:
            - { k: LS, t: "Chưa từng được chẩn đoán suy tim" }
            - { k: LS, t: "Thường có biến cố khởi phát rõ*" }
          mat-bu:
            - { k: LS, t: "Đã được chẩn đoán suy tim" }
            - { k: LS, t: "Có yếu tố làm nặng: không tuân thủ điều trị, thuốc, căng thẳng" }
          man:
            - { k: LS, t: "Thường không có ran phổi dù áp lực đổ đầy cao" }
            - { k: LS, t: "Theo dõi mất bù: tăng > 2 kg/tuần, phải tăng liều lợi tiểu" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          cap-moi:
            - { k: CLS, t: "Điện tâm đồ, troponin, NT-proBNP hoặc BNP" }
            - { k: CLS, t: "X-quang ngực, siêu âm tim sớm" }
          mat-bu:
            - { k: CLS, t: "Như cấp mới, đối chiếu kết quả cũ*" }
            - { k: CLS, t: "Công thức máu, creatinin, điện giải, TSH" }
          man:
            - { k: CLS, t: "Điện tâm đồ → NT-proBNP hoặc BNP → siêu âm tim" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          cap-moi:
            - { k: CLS, t: "Ủng hộ: NT-proBNP > 450 (< 50 tuổi), > 900 (50–75), > 1.800 (> 75) pg/mL; NPV chỉ 66%" }
            - { k: CLS, t: "Loại trừ: BNP < 100 pg/mL (TCVĐ)" }
            - { k: CLS, t: "Loại trừ: NT-proBNP < 300 pg/mL*" }
          mat-bu:
            - { k: CLS, t: "Ủng hộ: NT-proBNP > 450 (< 50 tuổi), > 900 (50–75), > 1.800 (> 75) pg/mL; NPV chỉ 66%" }
            - { k: CLS, t: "Loại trừ: BNP < 100 pg/mL (TCVĐ)" }
            - { k: CLS, t: "Loại trừ: NT-proBNP < 300 pg/mL*" }
          man:
            - { k: CLS, t: "NT-proBNP ≥ 125 hoặc BNP ≥ 35 pg/mL thì siêu âm tim" }
            - { k: CLS, t: "Xác định: lâm sàng phù hợp và bất thường cấu trúc hoặc chức năng tim" }
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          cap-moi:
            - { k: LS, t: "Killip I–IV nếu do nhồi máu cơ tim cấp (Bài 4)" }
            - { k: LS, t: "Kiểu huyết động ấm/lạnh, ướt/khô*" }
          mat-bu:
            - { k: LS, t: "NYHA so với mức nền" }
            - { k: LS, t: "Kiểu huyết động ấm/lạnh, ướt/khô*" }
          man:
            - { k: LS, t: "NYHA I–IV" }
            - { k: CLS, t: "Giai đoạn ACC/AHA A–D" }
      - name: "Bệnh nguyên và yếu tố thúc đẩy"
        group: "Bệnh nguyên và phân biệt"
        cells:
          cap-moi:
            - "Hội chứng vành cấp, biến chứng cơ học, viêm cơ tim, rối loạn nhịp, thuyên tắc phổi, chèn ép tim"
            - "[bổ sung từ Bệnh học]"
          mat-bu:
            - "CHAMPIT; không tuân thủ, thuốc và độc chất, rối loạn chuyển hóa và nội tiết, phẫu thuật, đột quỵ, thấp tim"
            - "[bổ sung từ Bệnh học]"
          man:
            - "Bệnh mạch vành, tăng huyết áp, bệnh van tim, bệnh cơ tim, màng ngoài tim, tim bẩm sinh, rối loạn nhịp"
            - "[bổ sung từ Bệnh học]"
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          cap-moi:
            - { k: CLS, t: "Khoảng 20% mất bù cấp không thấy trên X-quang ngực (TCVĐ)" }
            - { k: LS, t: "Hen tim có khò khè, dễ nhầm với hen phế quản" }
          mat-bu:
            - { k: LS, t: "Quy hết cho suy tim sẵn có, bỏ sót viêm phổi hoặc thuyên tắc phổi" }
            - { k: CLS, t: "NT-proBNP nền có thể đã cao*" }
          man:
            - { k: LS, t: "Đang dùng lợi tiểu: hết phù, hết ran không loại trừ suy tim" }
            - { k: CLS, t: "Béo phì làm peptid lợi niệu thấp giả; sau điều trị có thể về bình thường (TCVĐ)" }
  - label: "Phân suất tống máu"
    sub: "siêu âm tim"
    caption: "Ba nhóm không phân biệt được bằng triệu chứng; đều cần siêu âm tim và đều phân độ theo NYHA, ACC/AHA."
    columns:
      - { id: giam, label: "Giảm", sub: "LVEF ≤ 40%", dot: amber }
      - { id: giam-nhe, label: "Giảm nhẹ", sub: "41–49%", dot: blue }
      - { id: bao-ton, label: "Bảo tồn", sub: "≥ 50%", dot: amber }
    rows:
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          giam:
            - { k: LS, t: "Mỏm tim lệch xuống ngoài, T3" }
            - { k: LS, t: "Tiền sử nhồi máu cơ tim*" }
          giam-nhe: "chưa nêu"
          bao-ton:
            - { k: LS, t: "T4" }
            - { k: LS, t: "Thường lớn tuổi, nữ, tăng huyết áp, rung nhĩ, béo phì*" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          giam:
            - { k: CLS, t: "Lâm sàng phù hợp và LVEF ≤ 40%" }
          giam-nhe:
            - { k: CLS, t: "Lâm sàng phù hợp và LVEF 41–49%" }
          bao-ton:
            - { k: CLS, t: "Lâm sàng phù hợp, LVEF ≥ 50% và có bằng chứng cấu trúc hoặc chức năng dưới đây (không đòi hỏi đủ tất cả)" }
            - { k: CLS, t: "Cấu trúc: LVMI ≥ 95 (nữ), ≥ 115 (nam) g/m²; bề dày thành tương đối > 0,42; chỉ số thể tích nhĩ trái > 34 (xoang), > 40 (rung nhĩ) mL/m²" }
            - { k: CLS, t: "Chức năng: E/e' > 9; áp lực động mạch phổi tâm thu > 35 mmHg; vận tốc hở ba lá > 2,8 m/s; NT-proBNP > 125 (xoang), > 365 (rung nhĩ) pg/mL" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          giam:
            - "Bệnh mạch vành, bệnh cơ tim giãn, viêm cơ tim, độc chất; 20–30% không rõ nguyên nhân"
            - "[bổ sung từ Bệnh học]"
          giam-nhe: "chưa nêu"
          bao-ton:
            - "Tăng huyết áp, bệnh cơ tim phì đại hoặc hạn chế, bệnh thâm nhiễm"
            - "[bổ sung từ Bệnh học]"
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          giam:
            - { k: CLS, t: "Phân suất tống máu giảm nhưng chưa từng có triệu chứng: giai đoạn B" }
            - { k: CLS, t: "Phân suất tống máu cải thiện không đồng nghĩa hết suy tim*" }
          giam-nhe:
            - { k: CLS, t: "Sai số đo quanh mốc 40% và 50% có thể làm đổi nhóm*" }
          bao-ton:
            - { k: LS, t: "Cần loại trừ: COPD, thiếu máu, béo phì, suy giảm thể lực, viêm màng ngoài tim co thắt*" }
            - { k: CLS, t: "Tuổi cao, rung nhĩ, suy thận làm peptid lợi niệu tăng; béo phì làm giảm" }
  - label: "Buồng tim"
    sub: "kiểu sung huyết"
    caption: "Suy tim trái: sung huyết phổi, giảm cung lượng. Suy tim phải: sung huyết hệ thống."
    columns:
      - { id: trai, label: "Suy tim trái", dot: red, highlight: true }
      - { id: phai, label: "Suy tim phải", dot: amber }
      - { id: toan-bo, label: "Suy tim toàn bộ", dot: amber }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          trai:
            - { k: LS, t: "Khó thở gắng sức, khi nằm, kịch phát về đêm; ho về đêm" }
          phai:
            - { k: LS, t: "Phù, gan to, tĩnh mạch cảnh nổi, mau no" }
          toan-bo:
            - { k: LS, t: "Phối hợp khó thở và ứ dịch hệ thống" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          trai:
            - { k: LS, t: "Phù phổi cấp, mạch so le" }
          phai:
            - { k: LS, t: "Tụt huyết áp kèm tĩnh mạch cảnh nổi: nghĩ thuyên tắc phổi, chèn ép tim, nhồi máu thất phải*" }
          toan-bo:
            - { k: LS, t: "Cung lượng thấp: chi mát, tím, áp lực mạch hẹp" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          trai:
            - { k: LS, t: "Mỏm tim lệch, T3, hở van hai lá cơ năng" }
          phai:
            - { k: LS, t: "Dấu nảy trước ngực, Harzer dương tính, hở van ba lá cơ năng" }
          toan-bo:
            - { k: LS, t: "Tràn dịch màng phổi hai bên hoặc bên phải" }
            - { k: LS, t: "Báng bụng, vàng da xuất hiện muộn" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          trai:
            - { k: CLS, t: "X-quang: tái phân bố tuần hoàn phổi, đường Kerley B" }
            - { k: CLS, t: "Siêu âm tim: thất trái, bộ máy van" }
          phai:
            - { k: CLS, t: "Siêu âm tim: thất phải, áp lực động mạch phổi" }
            - { k: CLS, t: "Khảo sát bệnh phổi và thuyên tắc phổi" }
          toan-bo:
            - { k: CLS, t: "Siêu âm tim hai thất" }
            - { k: CLS, t: "Chức năng gan, thận, điện giải" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          trai:
            - { k: CLS, t: "Phân nhóm theo LVEF (tab Phân suất tống máu)" }
          phai:
            - { k: CLS, t: "Suy chức năng tâm thu thất phải: TAPSE < 17 mm*" }
          toan-bo: "chưa nêu"
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          trai:
            - "Bệnh mạch vành, tăng huyết áp, bệnh van hai lá và động mạch chủ, bệnh cơ tim"
            - "[bổ sung từ Bệnh học]"
          phai:
            - "Thuyên tắc phổi, tâm phế mạn, hẹp van hai lá"
            - "Tăng áp phổi, thông liên nhĩ*"
            - "[bổ sung từ Bệnh học]"
          toan-bo:
            - "Bệnh cơ tim giãn, bệnh van tim hậu thấp nhiều van"
            - "Suy tim trái tiến triển đến suy tim phải*"
            - "[bổ sung từ Bệnh học]"
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          trai:
            - { k: CLS, t: "Hẹp van hai lá gây sung huyết phổi dù chức năng thất trái bình thường" }
          phai:
            - { k: LS, t: "Phù, báng bụng, gan to còn do xơ gan, bệnh thận, suy tĩnh mạch" }
          toan-bo:
            - { k: LS, t: "Khó thở có thể giảm khi xuất hiện suy thất phải" }
```

## Bảng 3. Chẩn đoán phân biệt

```matrix
title: "Bảng 3. Suy tim cấp và đợt cấp COPD"
note: "Bài 3 và Bài 8; (TCVĐ) bài khó thở. Dấu * = cần kiểm chứng."
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
layout: { head: 92, min: 580 }
columns:
  - { id: suy-tim, label: "Suy tim cấp" }
  - { id: copd, label: "Đợt cấp COPD", highlight: true }
rows:
  - name: "Tiêu chuẩn khẳng định"
    dot: green
    cells:
      suy-tim:
        - { k: CLS, t: "NT-proBNP vượt điểm cắt theo tuổi" }
        - { k: CLS, t: "Siêu âm tim bất thường cấu trúc hoặc chức năng" }
      copd:
        - { k: LS, t: "Trên nền COPD, triệu chứng nặng lên cấp tính cần điều trị thêm" }
        - { k: CLS, t: "Nền COPD: FEV1/FVC < 0,7 sau giãn phế quản, đo khi ổn định*" }
  - name: "Đặc điểm gợi ý"
    dot: gray
    cells:
      suy-tim:
        - { k: LS, t: "Khó thở khi nằm, kịch phát về đêm, T3, tĩnh mạch cảnh nổi" }
        - { k: CLS, t: "X-quang: bóng tim to, tái phân bố, Kerley B" }
      copd:
        - { k: LS, t: "Hút thuốc lá, đàm tăng hoặc hóa mủ, thì thở ra kéo dài" }
        - { k: CLS, t: "X-quang: ứ khí phế nang; khí máu có thể tăng CO₂" }
  - name: "Tiêu chuẩn loại trừ"
    dot: red
    cells:
      suy-tim:
        - { k: CLS, t: "BNP < 100 pg/mL làm ít khả năng (TCVĐ)" }
        - { k: CLS, t: "X-quang bình thường không loại trừ" }
      copd:
        - { k: LS, t: "Khò khè gặp ở cả hai, không phân biệt được" }
        - { k: LS, t: "Có tiền sử COPD không loại trừ suy tim đồng mắc" }
```

```matrix
title: "Bảng 3. Suy tim cấp và thuyên tắc phổi"
note: "Bảng 3.2, 3.9; thang Wells và D-dimer theo bài khó thở (TCVĐ). Dấu * = cần kiểm chứng."
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
layout: { head: 92, min: 580 }
columns:
  - { id: suy-tim, label: "Suy tim cấp" }
  - { id: ttp, label: "Thuyên tắc phổi", highlight: true }
rows:
  - name: "Tiêu chuẩn khẳng định"
    dot: green
    cells:
      suy-tim:
        - { k: CLS, t: "Siêu âm tim: rối loạn thất trái hoặc bệnh van, kèm peptid lợi niệu tăng" }
      ttp:
        - { k: CLS, t: "CT mạch máu phổi thấy huyết khối" }
        - { k: CLS, t: "Xạ hình thông khí – tưới máu khi không dùng được CT*" }
  - name: "Đặc điểm gợi ý"
    dot: gray
    cells:
      suy-tim:
        - { k: LS, t: "Khó thở khi nằm, ran hai đáy phổi, T3" }
      ttp:
        - { k: LS, t: "Đột ngột, đau ngực kiểu màng phổi, ho ra máu, nhịp nhanh" }
        - { k: LS, t: "Bất động, sau phẫu thuật, ung thư, sưng một chân" }
  - name: "Tiêu chuẩn loại trừ"
    dot: red
    cells:
      suy-tim:
        - { k: CLS, t: "Peptid lợi niệu tăng cũng gặp ở thuyên tắc phổi, không phân biệt được" }
      ttp:
        - { k: CLS, t: "Xác suất lâm sàng thấp và D-dimer âm tính (TCVĐ)" }
        - { k: CLS, t: "Xác suất cao: không dùng D-dimer để loại trừ" }
```

```matrix
title: "Bảng 3. Suy tim phải và chèn ép tim cấp"
note: "Bảng 3.2; bài khó thở (TCVĐ). Dấu * = cần kiểm chứng."
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
layout: { head: 92, min: 580 }
columns:
  - { id: suy-tim, label: "Suy tim phải hoặc toàn bộ" }
  - { id: chen-ep, label: "Chèn ép tim cấp", highlight: true }
rows:
  - name: "Tiêu chuẩn khẳng định"
    dot: green
    cells:
      suy-tim:
        - { k: CLS, t: "Siêu âm tim: bất thường cơ tim, van hoặc thất phải" }
      chen-ep:
        - { k: CLS, t: "Siêu âm tim: dịch màng ngoài tim kèm đè sụp thất phải thì tâm trương" }
  - name: "Đặc điểm gợi ý"
    dot: gray
    cells:
      suy-tim:
        - { k: LS, t: "T3, mỏm tim lệch, âm thổi hở van" }
      chen-ep:
        - { k: LS, t: "Tụt huyết áp, tĩnh mạch cảnh nổi, tiếng tim mờ, mạch nghịch" }
        - { k: CLS, t: "Điện tâm đồ điện thế thấp, so le điện thế; bóng tim to" }
  - name: "Tiêu chuẩn loại trừ"
    dot: red
    cells:
      suy-tim:
        - { k: LS, t: "Không có dấu hiệu đơn lẻ nào loại trừ chắc chắn" }
      chen-ep:
        - { k: CLS, t: "Siêu âm không có dịch màng ngoài tim: rất ít khả năng*" }
        - { k: LS, t: "Không đủ tam chứng Beck không loại trừ" }
```

```matrix
title: "Bảng 3. Ứ dịch do suy tim và do xơ gan"
note: "Bảng 3.9; bài bụng to và bài phù (TCVĐ)."
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
layout: { head: 92, min: 580 }
columns:
  - { id: suy-tim, label: "Do suy tim" }
  - { id: xo-gan, label: "Do xơ gan", highlight: true }
rows:
  - name: "Tiêu chuẩn khẳng định"
    dot: green
    cells:
      suy-tim:
        - { k: LS, t: "Tĩnh mạch cảnh nổi, phản hồi bụng – tĩnh mạch cảnh dương tính" }
        - { k: CLS, t: "Siêu âm tim bất thường, peptid lợi niệu tăng" }
      xo-gan:
        - { k: LS, t: "Hội chứng suy tế bào gan và tăng áp lực tĩnh mạch cửa" }
        - { k: CLS, t: "Hình ảnh hoặc độ đàn hồi gan phù hợp xơ gan; giãn tĩnh mạch thực quản" }
  - name: "Đặc điểm gợi ý"
    dot: gray
    cells:
      suy-tim:
        - { k: CLS, t: "SAAG ≥ 1,1 g/dL; protein dịch báng dao động 1,5–5,3 g/dL (TCVĐ)" }
      xo-gan:
        - { k: CLS, t: "SAAG ≥ 1,1 g/dL; protein dịch báng thường < 2,5 g/dL (TCVĐ)" }
        - { k: LS, t: "Tĩnh mạch cảnh bình thường hoặc thấp (TCVĐ)" }
  - name: "Tiêu chuẩn loại trừ"
    dot: red
    cells:
      suy-tim:
        - { k: CLS, t: "NT-proBNP cũng tăng ở xơ gan báng bụng, tăng đơn độc chưa đủ khẳng định" }
      xo-gan:
        - { k: CLS, t: "Có xơ gan không loại trừ suy tim: xơ gan tim hoặc bệnh đồng mắc" }
```

## Bảng 4. Trình tự chẩn đoán và kết luận

```matrix
title: "Bảng 4. Suy tim: trình tự chẩn đoán và kết luận"
note: "Mẫu kết luận: Suy tim [diễn tiến], [buồng tim], phân suất tống máu [nhóm, %], NYHA [độ], giai đoạn [ACC/AHA], do [bệnh nguyên], yếu tố thúc đẩy [...]; bệnh đồng mắc [...]."
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
cellStyle: fill
sections:
  - title: "A. Trình tự từng bước"
    columns:
      - { id: phuong-tien, label: "Phương tiện" }
      - { id: can-cu, label: "Căn cứ quyết định" }
      - { id: ghi, label: "Ghi vào chẩn đoán" }
    rows:
      - name: "1. Có suy tim không"
        cells:
          phuong-tien:
            - { k: LS, t: "Tiền sử, yếu tố nguy cơ, triệu chứng, khám" }
            - { k: CLS, t: "Điện tâm đồ, NT-proBNP hoặc BNP, siêu âm tim" }
          can-cu:
            - { k: CLS, t: "NT-proBNP ≥ 125 hoặc BNP ≥ 35 pg/mL: siêu âm tim" }
            - { k: LS, t: "Rất nghi ngờ hoặc không đo được: siêu âm tim ngay" }
            - { k: CLS, t: "Siêu âm không bất thường: tìm nguyên nhân khác" }
          ghi:
            - "Suy tim"
      - name: "2. Diễn tiến"
        cells:
          phuong-tien:
            - { k: LS, t: "Tiền sử, thời điểm khởi phát" }
          can-cu:
            - { k: LS, t: "Đã biết suy tim hay chưa; nặng lên nhanh hay ổn định" }
          ghi:
            - "Cấp mới, đợt mất bù cấp, hoặc mạn"
      - name: "3. Buồng tim"
        cells:
          phuong-tien:
            - { k: LS, t: "Kiểu sung huyết" }
            - { k: CLS, t: "Siêu âm tim" }
          can-cu:
            - { k: LS, t: "Sung huyết phổi, hệ thống, hoặc cả hai" }
          ghi:
            - "Trái, phải, hoặc toàn bộ"
      - name: "4. Phân suất tống máu"
        cells:
          phuong-tien:
            - { k: CLS, t: "Siêu âm tim" }
          can-cu:
            - { k: CLS, t: "≤ 40%, 41–49%, ≥ 50% kèm bằng chứng" }
          ghi:
            - "Giảm, giảm nhẹ, hoặc bảo tồn"
      - name: "5. Mức độ"
        cells:
          phuong-tien:
            - { k: LS, t: "Khả năng gắng sức trước và hiện tại" }
          can-cu:
            - { k: LS, t: "NYHA theo gắng sức; ACC/AHA theo cấu trúc và triệu chứng" }
          ghi:
            - "NYHA và giai đoạn ACC/AHA"
      - name: "6. Bệnh nguyên"
        cells:
          phuong-tien:
            - { k: CLS, t: "Theo mục B" }
          can-cu:
            - { k: LS, t: "Có thể phối hợp nhiều nguyên nhân" }
          ghi:
            - "Do ..."
      - name: "7. Yếu tố thúc đẩy"
        cells:
          phuong-tien:
            - { k: LS, t: "Rà CHAMPIT, tuân thủ điều trị, thuốc đang dùng" }
          can-cu:
            - { k: LS, t: "Bắt buộc rà ở mọi đợt cấp" }
          ghi:
            - "Thúc đẩy bởi ..."
      - name: "8. Bệnh đồng mắc"
        cells:
          phuong-tien:
            - { k: CLS, t: "Đường huyết, lipid, thận, điện giải, sắt, TSH, chức năng gan" }
          can-cu:
            - { k: LS, t: "Tăng huyết áp, đái tháo đường, bệnh thận mạn, COPD, thiếu máu thiếu sắt, béo phì, bệnh tuyến giáp, ngưng thở khi ngủ" }
          ghi:
            - "Liệt kê sau chẩn đoán chính"
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: khao-sat, label: "Cận lâm sàng định hướng" }
    rows:
      - name: "Bệnh mạch vành"
        cells:
          khao-sat:
            - { k: CLS, t: "Chụp mạch vành, CT mạch vành, nghiệm pháp gắng sức" }
      - name: "Tăng huyết áp"
        cells:
          khao-sat:
            - { k: CLS, t: "Huyết áp lưu động 24 giờ; khi nghi thứ phát: metanephrin, renin, aldosteron" }
      - name: "Bệnh van tim"
        cells:
          khao-sat:
            - { k: CLS, t: "Siêu âm tim qua thực quản hoặc gắng sức" }
      - name: "Rối loạn nhịp"
        cells:
          khao-sat:
            - { k: CLS, t: "Holter điện tâm đồ, thăm dò điện sinh lý" }
      - name: "Bệnh cơ tim, viêm cơ tim"
        cells:
          khao-sat:
            - { k: CLS, t: "Cộng hưởng từ tim; xét nghiệm gen hoặc huyết thanh học theo bối cảnh" }
      - name: "Bệnh thâm nhiễm"
        cells:
          khao-sat:
            - { k: CLS, t: "Điện di huyết thanh, chuỗi nhẹ tự do, xạ hình xương, sinh thiết" }
      - name: "Chuyển hóa, tự miễn"
        cells:
          khao-sat:
            - { k: CLS, t: "Chức năng tuyến giáp, vi chất, ANA, ANCA" }
```

### Ghi chú

**Nguồn đối chiếu**

- Tiếp cận chẩn đoán bệnh Nội khoa: Bài 3 (Bảng 3.1–3.11, Sơ đồ 3.2, câu hỏi lượng giá); bổ trợ Bài 4, Bài 8.
- Tiếp cận các vấn đề Nội khoa thường gặp (TCVĐ): bài khó thở, bụng to, phù.
- Khuyến cáo được bài trích dẫn: Định nghĩa suy tim toàn cầu 2021, ESC 2021, Hội Tim mạch Việt Nam 2022, ACC/AHA/HFSA 2022.

**Điểm cần đối chiếu trong tài liệu**

- Phân suất tống máu giảm nhẹ: Bảng 3.5 ghi 40–49%, Sơ đồ 3.2 ghi 41–49%. Chọn 41–49% để không chồng mốc ≤ 40%.
- Vận tốc hở van ba lá in «> 2,8 /s»; đơn vị đúng là m/s.
- Đáp án câu 8 coi bệnh van tim không ảnh hưởng NT-proBNP, trái với Bảng 3.9.
- Bảng 3.3 ghi ran phổi ở cột suy tim phải; suy tim phải đơn thuần thường không gây ran sung huyết*.

**Danh mục cần kiểm chứng**

- Bảng 1: bệnh đồng mắc khi đã tìm được bệnh khác; rối loạn tri giác, thiểu niệu; CT mạch máu phổi.
- Bảng 2, Diễn tiến: biến cố khởi phát; đối chiếu kết quả cũ; NT-proBNP < 300; kiểu huyết động; NT-proBNP nền.
- Bảng 2, Phân suất tống máu: tiền sử nhồi máu; đặc điểm nhóm bảo tồn; phân suất tống máu cải thiện; sai số đo; danh sách cần loại trừ.
- Bảng 2, Buồng tim: nhồi máu thất phải; TAPSE; tăng áp phổi, thông liên nhĩ; suy trái tiến triển đến suy phải.
- Bảng 3: đo FEV1/FVC khi ổn định; xạ hình thông khí – tưới máu; giá trị loại trừ của siêu âm trong chèn ép tim.

**Thể không lập cột**

- Suy tim phân suất tống máu cải thiện (từ ≤ 40% lên > 40%).
- Suy tim cung lượng cao: thiếu máu, nhiễm độc giáp, rò động – tĩnh mạch, Beri Beri, bệnh Paget.
- Suy tim trơ (giai đoạn D).

**Bước tiếp theo:** đối chiếu 4 điểm trên với bản sách in trước khi đưa vào ôn tập.

## Bảng 5. Cận lâm sàng theo vai trò

```matrix
title: "Bảng 5. Suy tim: cận lâm sàng theo vai trò"
note: "Dấu * = chưa có trong tài liệu, cần kiểm chứng. (ĐT) = giáo trình Tiếp cận điều trị bệnh Nội khoa."
filters: [cls]
cellStyle: fill
layout: { head: 112, min: 760 }
sections:
  - title: "1. Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Hồng cầu"
        cells:
          y:
            - { cls: cd, t: "Thiếu máu có thúc đẩy hoặc gây suy tim cung lượng cao? Hemoglobin giảm → tìm nguyên nhân thiếu máu, xử trí song song" }
          thay:
            - "Thiếu máu cũng làm tăng NT-proBNP"
      - name: "Bạch cầu"
        cells:
          y:
            - { cls: cd, t: "Nhiễm trùng có thúc đẩy đợt cấp? Bạch cầu, neutrophil tăng kèm sốt hoặc đông đặc → tìm ổ nhiễm" }
          thay: "chưa nêu"
  - title: "2. Đánh giá chức năng gan"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Bộ xét nghiệm chức năng gan"
        cells:
          y:
            - { cls: pb, t: "Ứ dịch do tim hay do gan? Suy tế bào gan kèm tăng áp lực tĩnh mạch cửa → hướng xơ gan (đối chiếu Bảng 3)" }
            - { cls: td, t: "Có tổn thương gan do sung huyết? Bilirubin trực tiếp và gián tiếp cùng tăng → biểu hiện muộn, suy tim nặng" }
            - { cls: cd, t: "Có bệnh cơ tim do độc chất? GGT, chức năng gan bất thường → khai thác rượu và độc chất" }
          thay:
            - "Xơ gan báng bụng cũng làm tăng NT-proBNP"
  - title: "3. Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Creatinin, BUN, eGFR"
        cells:
          y:
            - { cls: td, t: "Thận có xấu đi khi dùng lợi tiểu, ức chế men chuyển, kháng aldosterone? Creatinin tăng so với nền → đánh giá lại thể tích và thuốc" }
            - { cls: cd, t: "Chức năng thận ảnh hưởng chọn thuốc? eGFR < 30 mL/phút → lợi tiểu thiazide ít hiệu quả (ĐT)" }
          thay:
            - "Suy thận làm tăng NT-proBNP"
            - "Một trị số đơn lẻ không phân biệt được giảm tưới máu, sung huyết hay quá tải lợi tiểu*"
      - name: "Điện giải đồ"
        cells:
          y:
            - { cls: td, t: "Có an toàn khi dùng kháng aldosterone? Kali > 5,0 mmol/L → thận trọng, theo dõi sát (ĐT)" }
            - { cls: td, t: "Lợi tiểu có gây rối loạn điện giải? Hạ natri, hạ kali máu → chỉnh lợi tiểu, bù điện giải" }
          thay: "chưa nêu"
  - title: "4. Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Siêu âm tim qua thành ngực"
        cells:
          y:
            - { cls: cd, t: "Có bất thường cấu trúc, chức năng tim? LVEF ≤ 40%, 41–49% hoặc ≥ 50% kèm bằng chứng → xác định và phân nhóm suy tim" }
            - { cls: pb, t: "Nguyên nhân hoặc yếu tố thúc đẩy nào? Bệnh van, rối loạn vận động vùng, dịch màng tim, biến chứng cơ học → định hướng can thiệp" }
            - { cls: td, t: "Chức năng thất trái thay đổi thế nào? LVEF từ ≤ 40% lên > 40% → phân suất tống máu cải thiện" }
          thay:
            - "Hạn chế đánh giá chức năng tâm trương; phân suất tống máu bình thường không loại trừ phù phổi cấp do suy tim (ĐT)"
            - "Không đánh giá sự sống còn cơ tim; không khảo sát được qua thành ngực thì dùng đường thực quản"
      - name: "X-quang ngực thẳng"
        cells:
          y:
            - { cls: cd, t: "Có sung huyết phổi? Tái phân bố tuần hoàn, Kerley B, mờ hình cánh bướm, tỉ số tim – ngực > 0,5 → ủng hộ suy tim" }
            - { cls: pb, t: "Phù phổi do tim hay không? Cuống mạch > 70 mm, thâm nhiễm trung tâm → do tim; ≤ 70 mm, thâm nhiễm ngoại biên → không do tim (ĐT)" }
            - { cls: pb, t: "Có bệnh phổi, màng phổi? Đông đặc, tổn thương màng phổi → chẩn đoán khác hoặc yếu tố thúc đẩy" }
          thay:
            - "Bóng tim không to không loại trừ, nhất là biến cố cấp trên tim trước đó bình thường (ĐT)"
            - "Tổn thương có thể chỉ ở thùy dưới hoặc một bên (ĐT)"
      - name: "Siêu âm phổi"
        cells:
          y:
            - { cls: pb, t: "Khó thở có do phù phổi do tim? Từ 3 đường B, sâu 13–15 cm, di động theo nhịp thở → ủng hộ; độ nhạy 95%, độ đặc hiệu 97% (ĐT)" }
          thay:
            - "Đường B còn gặp trong tổn thương phổi mô kẽ khác*"
      - name: "Siêu âm tim qua thực quản hoặc gắng sức"
        cells:
          y:
            - { cls: cd, t: "Bệnh van tim có là nguyên nhân? Hình thái và mức độ tổn thương van → cân nhắc can thiệp" }
          thay: "chưa nêu"
      - name: "Chụp mạch vành hoặc CT mạch vành"
        cells:
          y:
            - { cls: cd, t: "Bệnh mạch vành có gây suy tim? Hẹp mạch vành → xét tái thông" }
          thay: "chưa nêu"
      - name: "Nghiệm pháp gắng sức hình ảnh"
        cells:
          y:
            - { cls: cd, t: "Có thiếu máu cơ tim? Bất thường khi gắng sức → hướng nguyên nhân mạch vành" }
          thay: "chưa nêu"
      - name: "CT mạch máu phổi"
        cells:
          y:
            - { cls: pb, t: "Khó thở có do thuyên tắc phổi? Huyết khối trong lòng động mạch phổi → xác định thuyên tắc phổi*" }
          thay:
            - "Thận trọng khi suy thận, dị ứng thuốc cản quang*"
      - name: "Cộng hưởng từ tim"
        cells:
          y:
            - { cls: cd, t: "Bệnh cơ tim, viêm cơ tim hay thâm nhiễm? Đặc điểm mô cơ tim → xác định bệnh nguyên" }
          thay:
            - "Sinh thiết cơ tim khi cần xác định mô học"
      - name: "Xạ hình xương"
        cells:
          y:
            - { cls: cd, t: "Có bệnh cơ tim amyloid? Bắt xạ tại tim → phối hợp điện di và chuỗi nhẹ tự do*" }
          thay: "chưa nêu"
  - title: "5. Xét nghiệm"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "NT-proBNP hoặc BNP"
        cells:
          y:
            - { cls: lt, t: "Bối cảnh không cấp: NT-proBNP < 125 hoặc BNP < 35 pg/mL → ngưỡng loại trừ, tìm nguyên nhân khác" }
            - { cls: cd, t: "Khó thở cấp: NT-proBNP > 450 (< 50 tuổi), > 900 (50–75), > 1.800 (> 75) pg/mL → ủng hộ suy tim cấp" }
            - { cls: pb, t: "Phù phổi do tim? BNP < 100 pg/mL ít nghĩ suy tim; > 500 rất gợi ý; 100–500 không phân biệt được (ĐT)" }
            - { cls: td, t: "Đáp ứng và tiên lượng? Giảm đáng kể sau điều trị → tiên lượng tốt; không có mức đích bắt buộc" }
          thay:
            - "Bị ảnh hưởng bởi tuổi, giới, béo phì, rung nhĩ, suy thận, COPD, nhiễm khuẩn nặng, thuyên tắc phổi, hội chứng vành cấp"
            - "Phù phổi thoáng qua do cơn tăng huyết áp: BNP có thể không tăng (ĐT)"
            - "Rất nghi ngờ hoặc không đo được: siêu âm tim ngay"
      - name: "Điện tâm đồ"
        cells:
          y:
            - { cls: cd, t: "Có tăng khả năng suy tim? Rung nhĩ, sóng Q bệnh lý, tăng gánh thất trái, QRS rộng → ủng hộ; bình thường → ít khả năng" }
            - { cls: cd, t: "Yếu tố thúc đẩy tối cấp? Thay đổi thiếu máu, nhồi máu, rối loạn nhịp → xử trí ngay" }
            - { cls: pb, t: "Nhồi máu vùng dưới có lan thất phải? ST chênh lên > 1 mm ở V4R → gợi ý, tránh nitrate" }
            - { cls: td, t: "Có loạn nhịp, dẫn truyền chậm do thuốc? Loạn nhịp khi dùng dobutamin, nhịp chậm hoặc block khi dùng chẹn beta → chỉnh thuốc" }
          thay:
            - "Chỉ làm thay đổi xác suất, không tự xác định hội chứng suy tim"
      - name: "Troponin"
        cells:
          y:
            - { cls: cd, t: "Nhồi máu cơ tim cấp có thúc đẩy? Troponin tăng trong bệnh cảnh phù hợp → tiếp cận hội chứng vành cấp" }
          thay:
            - "Tăng cả trong nhiễm trùng nặng dù mạch vành bình thường (ĐT)"
      - name: "SpO₂ và khí máu động mạch"
        cells:
          y:
            - { cls: td, t: "Có cần oxy? SpO₂ < 92% → thở oxy, đích 92–96%; COPD đích 88–92% (ĐT)" }
            - { cls: td, t: "Có cần hỗ trợ thông khí? Suy hô hấp, toan, giảm oxy mô dù thở oxy → thông khí không xâm lấn (ĐT)" }
          thay:
            - "Khí máu không xác định nguyên nhân phù phổi*"
      - name: "Chức năng tuyến giáp"
        cells:
          y:
            - { cls: cd, t: "Rối loạn tuyến giáp có thúc đẩy hoặc gây suy tim? TSH giảm trong bệnh cảnh cường giáp → điều trị nguyên nhân" }
          thay: "chưa nêu"
      - name: "Đường huyết, HbA1c, bilan lipid"
        cells:
          y:
            - { cls: cd, t: "Có bệnh đồng mắc, yếu tố nguy cơ? Đái tháo đường, rối loạn lipid → ghi vào chẩn đoán, điều trị kèm" }
          thay: []
      - name: "Sắt, ferritin, độ bão hòa transferrin"
        cells:
          y:
            - { cls: cd, t: "Có thiếu sắt hoặc ứ sắt? Thiếu máu thiếu sắt là bệnh đồng mắc; quá tải sắt → nghĩ bệnh cơ tim do ứ sắt" }
          thay: "chưa nêu"
      - name: "Holter điện tâm đồ, thăm dò điện sinh lý"
        cells:
          y:
            - { cls: cd, t: "Rối loạn nhịp có là nguyên nhân? Nhịp nhanh nhĩ hoặc thất kéo dài, tái diễn → xử trí nhịp" }
          thay:
            - "Thăm dò điện sinh lý chỉ khi có chỉ định"
      - name: "Thông tim phải, đo áp lực mao mạch phổi bít"
        cells:
          y:
            - { cls: pb, t: "Phù phổi do tim hay không? Áp lực bít > 18 mmHg → do tim hoặc quá tải; bình thường hoặc thấp → ngoài tim (ĐT)" }
            - { cls: td, t: "Huyết động đáp ứng ra sao? Theo dõi áp lực đổ đầy, cung lượng tim, kháng lực mạch hệ thống (ĐT)" }
          thay:
            - "Xâm lấn, biến chứng thủ thuật 4,5–9,5% (ĐT)"
            - "Ưu tiên siêu âm tim trước khi lâm sàng, xét nghiệm, X-quang chưa kết luận được (ĐT)"
      - name: "Điện di huyết thanh, chuỗi nhẹ tự do"
        cells:
          y:
            - { cls: cd, t: "Thâm nhiễm amyloid? Protein đơn dòng, chuỗi nhẹ bất thường → khảo sát tiếp, sinh thiết" }
          thay: "chưa nêu"
      - name: "ANA, ANCA, huyết thanh học, xét nghiệm gen"
        cells:
          y:
            - { cls: cd, t: "Nguyên nhân tự miễn, nhiễm trùng, di truyền? Chỉ định theo bối cảnh → xác định bệnh nguyên" }
          thay: "chưa nêu"
```

## Nhận bệnh và theo dõi tiếp: suy tim

### A. Rà soát chẩn đoán chuyển đến

1. Có đúng hội chứng suy tim? → Bảng 1.A, Bảng 4 bước 1.
2. Hiện còn đe dọa tính mạng? → Bảng 1.B.
3. Diễn tiến, buồng tim, phân suất tống máu nào? → Bảng 2.
4. NYHA và giai đoạn ACC/AHA tại lúc nhận? → Bảng 4 bước 5.
5. Bệnh nguyên, yếu tố thúc đẩy đã xác định và xử trí chưa? → Bảng 1.B, Bảng 4 bước 6–7, Bảng 5.
6. Còn chẩn đoán nào chưa loại? → Bảng 3.
7. Bệnh đồng mắc nào đổi cách theo dõi, dùng thuốc? → Bảng 4 bước 8.

Mốc giờ tính từ lúc khởi phát và lúc bắt đầu điều trị.

### Bảng 1. Rà soát bất thường khi nhận bệnh

```matrix
title: "Suy tim: rà soát bất thường khi nhận bệnh"
note: "So theo xu hướng: lúc khởi phát → trước điều trị → trong điều trị → lúc nhận. Chỉ có một kết quả thì chưa đánh giá được xu hướng. Dấu * = cần kiểm chứng."
cellStyle: fill
layout: { head: 92, min: 640 }
sections:
  - title: "Lâm sàng"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến", dot: amber }
    rows:
      - name: "Sinh hiệu và nước tiểu"
        cells:
          do:
            - "Nhịp tim, nhịp thở giảm; SpO₂ tăng, nhu cầu oxy giảm"
            - "Huyết áp ổn định, nước tiểu tăng, cân nặng giảm dần theo ngày"
          bat:
            - "Tụt huyết áp kèm chi lạnh, lơ mơ, thiểu niệu: ngưng nitrate, hội chẩn hồi sức – tim mạch khẩn*"
            - "SpO₂ < 92% hoặc thở gắng sức tăng: thở oxy, đánh giá thông khí không xâm lấn"
            - "Nước tiểu không tăng, cân nặng không giảm dù dùng lợi tiểu"
          nghi:
            - "Bệnh: choáng tim, hội chứng vành cấp, rối loạn nhịp, biến chứng cơ học"
            - "Điều trị: hạ huyết áp do giãn mạch, lợi tiểu quá mức, sacubitril/valsartan"
            - "Điều trị: nhịp chậm do chẹn beta, ivabradine"
      - name: "Triệu chứng chính"
        cells:
          do:
            - "Hết khó thở khi nghỉ; hết cơn khó thở kịch phát về đêm; nằm đầu thấp hơn được"
            - "Gắng sức được nhiều hơn, NYHA giảm"
          bat:
            - "Khó thở tăng đột ngột, khạc bọt hồng: cho ngồi, thở oxy, xử trí phù phổi cấp ngay"
            - "Đau ngực mới: đo điện tâm đồ, troponin, hội chẩn tim mạch khẩn"
            - "Ngất, hồi hộp mới: gắn theo dõi nhịp liên tục*"
            - "Còn khó thở khi nằm, về đêm"
          nghi:
            - "Bệnh: hội chứng vành cấp, rối loạn nhịp, thuyên tắc phổi, còn sung huyết"
            - "Điều trị: ho khan do ức chế men chuyển"
      - name: "Dấu khám"
        cells:
          do:
            - "Ran phổi giảm, tĩnh mạch cảnh bớt nổi, hết T3"
            - "Phù, gan to, báng bụng giảm"
          bat:
            - "Âm thổi mới kèm huyết động xấu: siêu âm khẩn, hội chẩn phẫu thuật tim"
            - "Tụt huyết áp, tĩnh mạch cảnh nổi, tiếng tim mờ: siêu âm khẩn, xét dẫn lưu màng tim*"
            - "Còn tĩnh mạch cảnh nổi, phản hồi bụng – cảnh, ran, phù"
            - "Môi khô, tĩnh mạch cảnh xẹp, hạ huyết áp tư thế"
          nghi:
            - "Bệnh: biến chứng cơ học, chèn ép tim, còn quá tải"
            - "Điều trị: giảm thể tích do lợi tiểu"
            - "Điều trị: phù cổ chân do chẹn kênh calci nhóm DHP"
      - name: "Ống thông, dẫn lưu"
        cells:
          do:
            - "Thông và đường truyền sạch; dịch đã tháo không tái lập*"
          bat:
            - "Khó thở tăng sau chọc dịch màng phổi: khám lại, chụp X-quang ngay"
            - "Chảy máu, khối máu tụ nơi thông tim: băng ép, gọi ê-kíp thủ thuật*"
            - "Sốt, sưng đỏ chân ống thông*"
            - "Dịch màng phổi tái lập"
          nghi:
            - "Điều trị: tràn khí màng phổi, biến chứng thông tim, nhiễm trùng ống thông"
            - "Bệnh: suy tim chưa kiểm soát"
      - name: "Hô hấp và cơ quan khác"
        cells:
          do:
            - "Tỉnh táo, hết co kéo cơ hô hấp"
            - "Hết chán ăn, buồn nôn, đau hạ sườn phải"
          bat:
            - "Lơ mơ hoặc mỏi cơ hô hấp: xem xét đặt nội khí quản ngay"
            - "Sưng môi, lưỡi, khàn tiếng: ngưng ức chế men chuyển, bảo vệ đường thở khẩn*"
            - "Yếu liệt, nói khó: hội chẩn đột quỵ khẩn*"
            - "Sốt, ho đàm mủ, đau ngực kiểu màng phổi"
            - "Vú to ở nam"
          nghi:
            - "Bệnh: suy hô hấp do phù phổi, biến cố mạch máu não, nhiễm trùng, thuyên tắc phổi"
            - "Điều trị: phù mạch do ức chế men chuyển"
            - "Điều trị: vú to do spironolactone"
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến", dot: amber }
    rows:
      - name: "Hồng cầu, bạch cầu"
        cells:
          do:
            - "Hemoglobin ổn định; bạch cầu về dần bình thường nếu trước đó nhiễm trùng*"
          bat:
            - "Hemoglobin giảm nhanh, nhất là sau thủ thuật hoặc đang dùng kháng đông: tìm chảy máu ngay*"
            - "Bạch cầu tăng mới hoặc tăng tiếp"
          nghi:
            - "Bệnh: thiếu máu đồng mắc, nhiễm trùng thúc đẩy"
            - "Điều trị: chảy máu, nhiễm trùng liên quan ống thông*"
  - title: "Đánh giá chức năng gan"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến", dot: amber }
    rows:
      - name: "Men gan, bilirubin"
        cells:
          do:
            - "Giảm dần theo mức giảm sung huyết*"
          bat:
            - "Men gan tăng vọt kèm tụt huyết áp: đánh giá giảm tưới máu khẩn*"
            - "Bilirubin còn cao hoặc tăng thêm"
          nghi:
            - "Bệnh: gan sung huyết, giảm oxy tế bào gan"
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến", dot: amber }
    rows:
      - name: "Creatinin"
        cells:
          do:
            - "Ổn định hoặc trở về mức nền"
          bat:
            - "Tăng so với trước: đánh giá lại thể tích, huyết áp, liều lợi tiểu và thuốc ức chế hệ renin"
          nghi:
            - "Bệnh: giảm tưới máu thận (tổn thương thận cấp trước thận)"
            - "Điều trị: lợi tiểu quá mức, ức chế men chuyển hoặc thụ thể, kháng viêm không steroid"
      - name: "Kali, natri"
        cells:
          do:
            - "Trong giới hạn bình thường khi tiếp tục thuốc*"
          bat:
            - "Kali > 5,0 mmol/L: đo điện tâm đồ ngay, ngưng nguồn kali và kháng aldosterone, xử trí tăng kali*"
            - "Hạ kali, hạ natri: chỉnh lợi tiểu, bù theo mức độ*"
          nghi:
            - "Điều trị: tăng kali do kháng aldosterone, ức chế men chuyển"
            - "Điều trị: hạ natri, hạ kali do lợi tiểu"
            - "Bệnh: suy thận"
  - title: "Hình ảnh học"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến", dot: amber }
    rows:
      - name: "X-quang, siêu âm phổi"
        cells:
          do:
            - "Hình ảnh sung huyết, tràn dịch giảm; đường B giảm*"
          bat:
            - "Tràn khí màng phổi: xử trí khẩn*"
            - "Sung huyết không giảm hoặc có đám mờ mới"
          nghi:
            - "Bệnh: còn sung huyết, viêm phổi, phù phổi không do tim phối hợp"
            - "Điều trị: tràn khí sau chọc dò"
      - name: "Siêu âm tim"
        cells:
          do:
            - "Chức năng thất cải thiện, áp lực động mạch phổi giảm*"
          bat:
            - "Hở van cấp, thủng vách, dịch màng tim đè sụp buồng tim: hội chẩn tim mạch – phẫu thuật khẩn"
            - "LVEF giảm thêm so với trước"
          nghi:
            - "Bệnh: biến chứng cơ học, chèn ép tim, bệnh nền tiến triển"
            - "Điều trị: tràn máu màng tim sau can thiệp*"
  - title: "Xét nghiệm"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến", dot: amber }
    rows:
      - name: "NT-proBNP hoặc BNP"
        cells:
          do:
            - "Giảm đáng kể so với lúc vào"
          bat:
            - "Không giảm hoặc tăng lại"
          nghi:
            - "Bệnh: còn sung huyết, hội chứng vành cấp, rung nhĩ, suy thận"
            - "Điều trị: BNP tăng do sacubitril/valsartan, ưu tiên theo dõi NT-proBNP*"
      - name: "Điện tâm đồ, troponin"
        cells:
          do:
            - "Nhịp và tần số được kiểm soát; troponin giảm sau đỉnh*"
          bat:
            - "ST thay đổi mới, troponin tăng tiếp: hội chẩn can thiệp mạch vành khẩn*"
            - "Nhịp nhanh thất, block cao độ: theo dõi liên tục, xử trí ngay*"
          nghi:
            - "Bệnh: hội chứng vành cấp, rung nhĩ, nhiễm trùng nặng"
            - "Điều trị: loạn nhịp do dobutamin; nhịp chậm, block do chẹn beta"
      - name: "Khí máu"
        cells:
          do:
            - "Hết toan, oxy máu cải thiện"
          bat:
            - "Toan, tăng CO₂ hoặc giảm oxy dù thông khí không xâm lấn: đặt nội khí quản"
          nghi:
            - "Bệnh: phù phổi nặng, mỏi cơ hô hấp, đợt cấp COPD*"
            - "Điều trị: ứ CO₂ do oxy quá mức ở người COPD*"
```

### Bảng 2. Không đỡ và rà phác đồ

```matrix
title: "Suy tim: không đỡ và rà phác đồ"
note: "Chỉ số và phương tiện theo dõi: xem vai trò «Theo dõi» ở Bảng 5. Dấu hiệu nguy hiểm xử trí ngay, không chờ đủ mốc. Dấu * = cần kiểm chứng."
cellStyle: fill
layout: { head: 112, min: 640 }
sections:
  - title: "1. Vì sao không đỡ"
    columns:
      - { id: goi-y, label: "Gợi ý" }
      - { id: lam, label: "Việc cần làm" }
    rows:
      - name: "Sai hoặc thiếu chẩn đoán"
        cells:
          goi-y:
            - "Sung huyết đã giảm mà khó thở không giảm*"
            - "Sốt, khò khè, đau ngực kiểu màng phổi"
          lam:
            - "Rà lại Bảng 3: COPD, thuyên tắc phổi, chèn ép tim, xơ gan"
            - "Tìm bệnh phối hợp, không quy hết cho suy tim"
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          goi-y:
            - "Tái sung huyết sớm sau khi đỡ"
            - "Còn đau ngực, loạn nhịp, huyết áp rất cao"
          lam:
            - "Rà đủ CHAMPIT và các yếu tố thúc đẩy ở Bảng 1.B"
            - "Hỏi lại tuân thủ, chế độ muối*, thuốc tự dùng"
      - name: "Biến chứng mới"
        cells:
          goi-y:
            - "Xấu đi sau giai đoạn đang đỡ: tụt huyết áp, âm thổi mới, sốt, creatinin tăng"
          lam:
            - "Khám lại ngay, đối chiếu Bảng 1 phần này"
            - "Tách do bệnh hay do điều trị trước khi đổi thuốc"
      - name: "Điều trị chưa đủ"
        cells:
          goi-y:
            - "Còn quá tải, cân nặng và nước tiểu không đổi"
          lam:
            - "Kiểm liều thực nhận, đường dùng, giờ dùng lợi tiểu*"
            - "Tăng bậc theo mục Dịch và hỗ trợ cơ quan"
  - title: "2. Rà phác đồ"
    columns:
      - { id: kiem, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          kiem:
            - "Nguyên nhân và yếu tố thúc đẩy đã xử trí đến đâu"
          sua:
            - "Hội chứng vành cấp hoặc biến chứng cơ học: hội chẩn can thiệp, phẫu thuật khẩn"
            - "Rung nhĩ kèm huyết động không ổn định: sốc điện chuyển nhịp"
            - "Cơn tăng huyết áp gây phù phổi: hạ áp bằng giãn mạch tĩnh mạch*"
            - "Chèn ép tim: dẫn lưu khẩn*"
            - "Thuyên tắc phổi, nhiễm trùng, cường giáp: khởi trị đặc hiệu song song*"
      - name: "Thuốc chính"
        cells:
          kiem:
            - "LVEF ≤ 40%: ức chế men chuyển, thụ thể hoặc sacubitril/valsartan; chẹn beta; kháng aldosterone; ức chế SGLT2*"
            - "Liều đang dùng, mức dung nạp: huyết áp, nhịp tim, kali, creatinin"
          sua:
            - "Ho khan do ức chế men chuyển: thay bằng ức chế thụ thể"
            - "LVEF giảm, còn triệu chứng dù đã tối ưu: thay ức chế men chuyển bằng sacubitril/valsartan, ngưng ức chế men chuyển ít nhất 36 giờ trước*"
            - "LVEF ≤ 35%, còn triệu chứng, chưa có kháng aldosterone: thêm spironolactone hoặc eplerenone"
            - "Còn sung huyết hoặc chưa ổn định, chưa dùng chẹn beta: chưa khởi đầu"
            - "Hết sung huyết, huyết động ổn định: khởi đầu chẹn beta liều thấp, tăng dần"
            - "Nhịp xoang > 70/phút dù chẹn beta tối ưu: thêm ivabradine"
            - "Sau phù phổi cấp, huyết động ổn định: bắt đầu ức chế men chuyển hoặc thụ thể sau nhập viện 24–48 giờ"
            - "LVEF ≥ 50%: kiểm soát huyết áp, tần số hoặc nhịp, lợi tiểu khi sung huyết"
      - name: "Dịch và hỗ trợ cơ quan"
        cells:
          kiem:
            - "Cân nặng mỗi ngày, xuất nhập, nước tiểu, chức năng thận"
            - "Oxy, thông khí, thuốc tăng co bóp đang dùng"
          sua:
            - "Quá tải kháng trị: phối hợp lợi tiểu quai với thiazide hoặc metolazone"
            - "Giảm thể tích: giảm hoặc tạm ngưng lợi tiểu*"
            - "Huyết áp tâm thu < 90 mmHg, nhồi máu thất phải, hẹp chủ nặng, mới dùng ức chế phosphodiesterase (24–48 giờ): ngưng hoặc không dùng nitrate"
            - "Hạ huyết áp và giảm tưới máu, thất trái suy: thêm dobutamin; có loạn nhịp thất hoặc rung nhĩ nhanh thì không dùng"
            - "Kém đáp ứng lợi tiểu, giãn mạch, tăng co bóp: siêu lọc"
            - "Vẫn giảm oxy, tăng CO₂ hoặc toan dù thông khí không xâm lấn: đặt nội khí quản"
            - "Tràn dịch màng phổi lượng nhiều gây khó thở: chọc tháo"
            - "Đang dùng morphine thường quy: ngưng"
      - name: "Thuốc nền và tương tác"
        cells:
          kiem:
            - "Kháng viêm không steroid, chẹn kênh calci non-DHP, thuốc độc cho tim"
            - "Phối hợp thuốc làm tăng kali; tình trạng thai"
          sua:
            - "Đang dùng kháng viêm không steroid: ngưng*"
            - "LVEF giảm đang dùng verapamil hoặc diltiazem: ngưng, thay thuốc*"
            - "Dùng đồng thời ức chế men chuyển và sacubitril/valsartan: ngưng ức chế men chuyển ngay"
            - "Có thai hoặc cho con bú: ngưng ức chế men chuyển, thụ thể và sacubitril/valsartan*"
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          kiem:
            - "Can thiệp mạch vành, chọc dịch, nội khí quản, bóng nội động mạch chủ"
            - "Còn chờ: phẫu thuật van, tái đồng bộ tim, máy phá rung*"
          sua:
            - "Đang đặt bóng nội động mạch chủ: xác định phương án xử trí nguyên nhân, vì bóng chỉ hỗ trợ tạm"
            - "QRS rộng, LVEF giảm, còn triệu chứng dù điều trị tối ưu: hội chẩn đặt máy tái đồng bộ*"
            - "Bệnh van nặng là nguyên nhân: hội chẩn tim mạch – phẫu thuật"
      - name: "Mốc và người quyết định"
        cells:
          kiem:
            - "Giờ khởi phát, giờ bắt đầu lợi tiểu, giãn mạch, tăng co bóp"
            - "Cân nặng nền, người quyết định tăng bậc"
          sua:
            - "Không đáp ứng lợi tiểu ở lần đánh giá sớm: tăng liều hoặc phối hợp ngay*"
            - "Đến hạn xuất viện mà còn sung huyết: hoãn xuất viện, chỉnh lợi tiểu*"
            - "Dùng lợi tiểu tiết kiệm kali với ức chế men chuyển: hẹn đo creatinin, kali sau 1 tuần"
            - "Suy tim trơ (giai đoạn D): hội chẩn chuyên sâu về thiết bị hỗ trợ, ghép tim*"
```

### Ghi chú (Bảng 5 và phần nhận bệnh)

**Nguồn**

- Tiếp cận chẩn đoán bệnh Nội khoa: Bài 3 (Bảng 3.1–3.11, Sơ đồ 3.2, đáp án câu 9), Bài 4 (V4R).
- Tiếp cận điều trị bệnh Nội khoa (ĐT): bài điều trị suy tim mạn, phù phổi cấp, tràn dịch màng phổi, thuốc hạ áp.

**Điểm cần đối chiếu trong tài liệu**

- Bài suy tim mạn (ĐT) ghi không cần ngưng ức chế men chuyển trước khi bắt đầu sacubitril/valsartan, nhưng ngay sau đó lại chống chỉ định phối hợp. Chọn: ngưng ít nhất 36 giờ vì nguy cơ phù mạch*.
- Áp lực mao mạch phổi bít: phần chữ ghi > 18 mmHg là do tim; Lưu đồ 6.1 ghi ≥ 18 cho do tim và ≤ 18 cho không do tim. Chọn > 18.
- BNP < 35, NT-proBNP < 125: Bảng 3.10 gọi là ngưỡng loại trừ, Sơ đồ 3.2 ghi «ít khả năng».
- Kháng aldosterone: bài suy tim mạn ghi LVEF ≤ 35%; bài phù phổi cấp và hội chứng vành ghi ≤ 40% trong bối cảnh sau nhồi máu. Khuyến cáo hiện hành dùng ngưỡng ≤ 40% cho suy tim phân suất tống máu giảm*.
- Bài suy tim mạn không nêu ức chế SGLT2, trong khi khuyến cáo từ 2021 xếp vào nhóm thuốc nền*.

**Cần kiểm chứng**

- Mọi mục có dấu *, nhất là các hướng xử trí khẩn (tăng kali, phù mạch, chèn ép tim, đột quỵ).
