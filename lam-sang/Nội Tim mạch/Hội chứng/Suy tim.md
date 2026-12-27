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
