## Khối 1: Cổng vào và bản đồ hội chứng

```matrix
title: "Hội chứng suy tim: Khối 1 — Cổng vào & bản đồ"
note: "Dấu * = ngoài trích đoạn sách, cần kiểm chứng. (Y3) = giáo trình Tiếp cận các vấn đề Nội khoa thường gặp."
cellStyle: fill
sections:
  - title: "1. Xác thực: có đúng là hội chứng suy tim?"
    columns:
      - { id: dinh-nghia, label: "Định nghĩa toàn cầu 2021", sub: "khung bắt buộc" }
      - { id: framingham, label: "Framingham", sub: "chốt trên lâm sàng" }
      - { id: suc-nang, label: "Dấu nặng ký", sub: "LR+ / LR-" }
      - { id: gia-dang, label: "Giả dạng", sub: "loại trừ ban đầu", dot: amber }
    rows:
      - name: "Cần thấy"
        cells:
          dinh-nghia:
            - { k: LS, t: "Triệu chứng và dấu do bất thường cấu trúc/chức năng tim" }
            - { k: CLS, t: "Kèm ≥ 1: peptid lợi niệu natri tăng, hoặc bằng chứng khách quan sung huyết phổi/hệ thống" }
          framingham:
            - { k: LS, t: "Chính: khó thở kịch phát về đêm/khi nằm, TM cảnh nổi, ran, tim to, phù phổi cấp, T3, áp lực TM > 16 cmH₂O, phản hồi gan-cảnh" }
            - { k: LS, t: "Phụ: phù mắt cá, ho đêm, khó thở gắng sức, gan to, tràn dịch màng phổi, dung tích sống giảm 1/3, tim > 120/phút" }
            - { k: LS, t: "Chính hoặc phụ: giảm > 4,5 kg/5 ngày khi điều trị" }
          suc-nang:
            - { k: LS, t: "T3 (LR+ 11); phản hồi bụng-cảnh (6,4)" }
            - { k: LS, t: "Mỏm tim lệch, tiền sử suy tim (5,8); nhịp nhanh > 100 (5,5); TM cảnh nổi (5,1)" }
          gia-dang:
            - { k: LS, t: "Phổi: COPD, hen, viêm phổi, thuyên tắc phổi" }
            - { k: LS, t: "Phù/báng ngoài tim: thận, xơ gan, suy tĩnh mạch, thuốc (Y3)" }
            - { k: LS, t: "Thiếu máu, béo phì, suy giảm thể lực (Y3)" }
      - name: "Chốt / bác bỏ"
        cells:
          dinh-nghia:
            - { k: CLS, t: "Ngoài cấp: NT-proBNP < 125 hoặc BNP < 35 pg/mL thì ít khả năng" }
          framingham:
            - { k: LS, t: "≥ 2 chính, hoặc 1 chính + 2 phụ" }
            - { k: LS, t: "Phụ chỉ tính khi không quy được cho bệnh khác" }
          suc-nang:
            - { k: LS, t: "Không dấu đơn lẻ nào đủ loại trừ: LR- tốt nhất chỉ 0,45 (tiền sử suy tim)" }
          gia-dang:
            - { k: LS, t: "Tìm thấy bệnh giả dạng không loại được suy tim đồng mắc*" }
  - title: "2. Nguy kịch: có phải xử trí ngay?"
    columns:
      - { id: phu-phoi, label: "Phù phổi cấp", dot: red, highlight: true }
      - { id: tuoi-mau, label: "Sốc / giảm tưới máu", dot: red }
      - { id: tac-nhan, label: "Tác nhân tối cấp", sub: "CHAMPIT", dot: red }
    rows:
      - name: "Nhận diện"
        cells:
          phu-phoi:
            - { k: LS, t: "Khó thở rất nặng, phải ngồi, ran hai phế trường, khạc bọt hồng" }
          tuoi-mau:
            - { k: LS, t: "Tụt HA, áp lực mạch hẹp, chi mát, tím" }
            - { k: LS, t: "Rối loạn tri giác, thiểu niệu*" }
          tac-nhan:
            - { k: LS, t: "HC vành cấp, tăng huyết áp, rối loạn nhịp, biến chứng cơ học" }
            - { k: LS, t: "Thuyên tắc phổi, nhiễm trùng, chèn ép tim" }
      - name: "Rẽ nhánh ngay"
        cells:
          phu-phoi:
            - { k: LS, t: "Cấp cứu trước, hỏi bệnh chi tiết sau" }
            - { k: CLS, t: "SpO₂/khí máu, ECG, X-quang, siêu âm tại giường*" }
          tuoi-mau:
            - { k: CLS, t: "Siêu âm tim khẩn: hai thất, chèn ép tim, biến chứng cơ học" }
          tac-nhan:
            - { k: CLS, t: "ECG + troponin, siêu âm tim" }
            - { k: CLS, t: "Theo nghi ngờ: xét nghiệm nhiễm trùng, CTA phổi*" }
  - title: "3. Phân nhánh"
    columns:
      - { id: thoi-gian, label: "Theo thời gian" }
      - { id: ef, label: "Theo EF" }
      - { id: ben, label: "Theo bên tim" }
      - { id: do-nang, label: "Theo độ / giai đoạn" }
    rows:
      - name: "Phân thể"
        cells:
          thoi-gian:
            - "Cấp mới khởi phát (de novo)"
            - "Đợt mất bù cấp trên nền mạn"
            - "Mạn ổn định"
          ef:
            - "Giảm: ≤ 40%"
            - "Giảm nhẹ: 41–49%"
            - "Bảo tồn: ≥ 50%"
          ben:
            - "Trái"
            - "Phải"
            - "Toàn bộ"
          do-nang:
            - "NYHA I–IV"
            - "ACC/AHA A–D (A, B chưa có triệu chứng suy tim)"
      - name: "Chốt bằng"
        cells:
          thoi-gian:
            - { k: LS, t: "Tiền sử và tốc độ khởi phát" }
          ef:
            - { k: CLS, t: "Siêu âm tim" }
          ben:
            - { k: LS, t: "Kiểu sung huyết phổi hay hệ thống" }
            - { k: CLS, t: "Siêu âm tim" }
          do-nang:
            - { k: LS, t: "Mức hạn chế gắng sức" }
            - { k: CLS, t: "Có hay không bệnh tim cấu trúc" }
```

## Khối 2: Định danh, phân thể và ngưỡng CLS

```matrix
title: "Hội chứng suy tim: Khối 2 — Định danh & phân thể"
note: "Đỏ = cấp cứu/nguy cơ tử vong cao; vàng = cần phân tầng/loại trừ; xanh = ít tối cấp hơn. Dấu * = ngoài trích đoạn sách cần kiểm chứng; [chờ bệnh học] = khe cắm sẽ đắp sau."
cellStyle: fill
layout: { head: 112, min: 760 }
tabs:
  - label: "Cấp – mạn"
    sub: "nhánh quyết định khẩn"
    default: true
    caption: "Tách theo tiền sử và tốc độ khởi phát. Đã là đợt cấp thì luôn phải tìm yếu tố thúc đẩy."
    layout: { min: 760 }
    columns:
      - { id: cap-moi, label: "Cấp mới khởi phát", sub: "de novo", dot: red, highlight: true }
      - { id: mat-bu, label: "Đợt mất bù cấp", sub: "trên nền mạn", dot: red }
      - { id: man, label: "Mạn ổn định", sub: "ngoại trú", dot: blue }
    rows:
      - name: "Triệu chứng cửa ngõ (móc Y3)"
        group: "Cổng vào & Định hướng"
        cells:
          cap-moi:
            - { k: LS, t: "Khó thở đột ngột hoặc tăng nhanh, cả khi nghỉ" }
          mat-bu:
            - { k: LS, t: "Triệu chứng cũ nặng lên đến mức phải đi viện: khó thở, phù, tăng cân" }
          man:
            - { k: LS, t: "Khó thở gắng sức, giảm khả năng gắng sức, mệt" }
      - name: "Dấu nguy kịch / báo động đỏ"
        group: "Cổng vào & Định hướng"
        cells:
          cap-moi:
            - { k: LS, t: "Phù phổi cấp; tụt HA, chi mát, tím" }
            - { k: LS, t: "Nhịp thở > 30, SpO₂ < 90%, tim > 120/phút (Y3)" }
            - { k: LS, t: "Đau ngực, loạn nhịp, âm thổi mới" }
          mat-bu:
            - { k: LS, t: "Các dấu như cấp mới" }
            - { k: LS, t: "Rối loạn tri giác, thiểu niệu*" }
          man:
            - { k: LS, t: "Báo hiệu mất bù: tăng > 2 kg/tuần, phải tăng liều lợi tiểu" }
            - { k: LS, t: "Khó thở khi nghỉ, ngất*" }
      - name: "Đặc điểm lâm sàng phân thể"
        group: "Cổng vào & Định hướng"
        cells:
          cap-moi:
            - { k: LS, t: "Chưa từng được chẩn đoán suy tim" }
            - { k: LS, t: "Thường có biến cố khởi phát rõ, sung huyết phổi trội*" }
          mat-bu:
            - { k: LS, t: "Đã có chẩn đoán suy tim (LR+ 5,8)" }
            - { k: LS, t: "Có yếu tố làm nặng: không tuân thủ thuốc/ăn uống, thuốc, stress" }
          man:
            - { k: LS, t: "Ran phổi thường vắng dù áp lực đổ đầy cao" }
            - { k: LS, t: "Diễn tiến lâu: suy kiệt, da vùng phù sậm cứng" }
      - name: "CLS bước đầu (cửa ngõ)"
        group: "CLS định danh"
        cells:
          cap-moi:
            - { k: CLS, t: "ECG + troponin, NT-proBNP/BNP" }
            - { k: CLS, t: "X-quang ngực, siêu âm tim sớm" }
          mat-bu:
            - { k: CLS, t: "ECG, troponin, NT-proBNP, X-quang ngực" }
            - { k: CLS, t: "Công thức máu, creatinin, điện giải, TSH: tìm yếu tố thúc đẩy" }
          man:
            - { k: CLS, t: "ECG → NT-proBNP/BNP → siêu âm tim" }
            - { k: CLS, t: "Xét nghiệm nền: công thức máu, thận, điện giải, gan, tuyến giáp" }
      - name: "Ngưỡng CLS định danh / Tiêu chuẩn"
        group: "CLS định danh"
        cells:
          cap-moi:
            - { k: CLS, t: "Ủng hộ: NT-proBNP > 450 (< 50 tuổi), > 900 (50–75), > 1.800 (> 75) pg/mL" }
            - { k: CLS, t: "Bộ điểm cắt trên: nhạy 90%, đặc hiệu 84%, NPV chỉ 66%" }
            - { k: CLS, t: "Hướng loại trừ: NT-proBNP < 300* hoặc BNP < 100 pg/mL (Y3)" }
          mat-bu:
            - { k: CLS, t: "BNP > 500 rất gợi ý; 100–500 là vùng xám (Y3)" }
            - { k: CLS, t: "So NT-proBNP với trị số nền lúc ổn định*" }
          man:
            - { k: CLS, t: "NT-proBNP ≥ 125 hoặc BNP ≥ 35 pg/mL → siêu âm tim" }
            - { k: CLS, t: "Khẳng định: lâm sàng phù hợp + bất thường cấu trúc/chức năng tim" }
      - name: "Thang điểm / Phân tầng nặng"
        group: "CLS định danh"
        cells:
          cap-moi:
            - { k: LS, t: "Killip I–IV nếu do nhồi máu cơ tim cấp (Bài 4)" }
            - { k: LS, t: "Hình thái ấm/lạnh × ướt/khô*" }
          mat-bu:
            - { k: LS, t: "NYHA so với mức nền" }
            - { k: LS, t: "Hình thái ấm/lạnh × ướt/khô*" }
          man:
            - { k: LS, t: "NYHA I–IV (chức năng)" }
            - { k: CLS, t: "ACC/AHA A–D (giai đoạn)" }
      - name: "Bệnh nguyên gợi ý (→ Bệnh học)"
        group: "Nối tầng & Bẫy"
        cells:
          cap-moi: "HC vành cấp, biến chứng cơ học, viêm cơ tim, loạn nhịp, hở van cấp*, thuyên tắc phổi, chèn ép tim [chờ bệnh học]"
          mat-bu: "Yếu tố thúc đẩy: CHAMPIT; không tuân thủ, thuốc/độc chất, đột quỵ, rối loạn chuyển hóa/hormon, phẫu thuật, thấp tim tái phát [chờ bệnh học]"
          man: "Bệnh mạch vành, tăng huyết áp, van tim, bệnh cơ tim, màng ngoài tim, bẩm sinh, loạn nhịp [chờ bệnh học]"
      - name: "Bẫy chồng lấp & Loại trừ bắt buộc"
        group: "Nối tầng & Bẫy"
        cells:
          cap-moi:
            - { k: CLS, t: "X-quang bình thường không loại: khoảng 20% mất bù cấp không thấy trên phim (Y3)" }
            - { k: LS, t: "Hen tim khò khè dễ gọi nhầm là hen phế quản" }
          mat-bu:
            - { k: LS, t: "Quy hết cho suy tim sẵn có mà bỏ sót viêm phổi, thuyên tắc phổi" }
            - { k: CLS, t: "NT-proBNP nền có thể vốn đã cao*" }
          man:
            - { k: LS, t: "Đang dùng lợi tiểu: hết phù, hết ran không loại suy tim" }
            - { k: CLS, t: "NPs thấp giả do béo phì, có thể về bình thường sau điều trị (Y3)" }
  - label: "Theo EF"
    sub: "siêu âm tim"
    caption: "Triệu chứng không tách được nhóm EF; phải đo trên siêu âm. Sơ đồ 3.2 dùng mốc 41–49% cho nhóm giảm nhẹ."
    layout: { min: 760 }
    columns:
      - { id: hfref, label: "EF giảm", sub: "LVEF ≤ 40%", dot: amber }
      - { id: hfmref, label: "EF giảm nhẹ", sub: "41–49%", dot: blue }
      - { id: hfpef, label: "EF bảo tồn", sub: "≥ 50% + bằng chứng", dot: amber }
    rows:
      - name: "Triệu chứng cửa ngõ (móc Y3)"
        group: "Cổng vào & Định hướng"
        cells:
          hfref:
            - { k: LS, t: "Hội chứng suy tim: khó thở, mệt, giảm gắng sức, phù" }
          hfmref:
            - { k: LS, t: "Như trên, không có triệu chứng riêng*" }
          hfpef:
            - { k: LS, t: "Thường nổi bật khó thở khi gắng sức*" }
      - name: "Dấu nguy kịch / báo động đỏ"
        group: "Cổng vào & Định hướng"
        cells:
          hfref:
            - { k: LS, t: "Giảm tưới máu: HA tụt, áp lực mạch hẹp" }
            - { k: LS, t: "Ngất, loạn nhịp thất*" }
          hfmref: "chưa nêu"
          hfpef:
            - { k: LS, t: "Phù phổi cấp khi cơn tăng huyết áp hoặc rung nhĩ nhanh*" }
      - name: "Đặc điểm lâm sàng phân thể"
        group: "Cổng vào & Định hướng"
        cells:
          hfref:
            - { k: LS, t: "Mỏm tim lệch xuống ngoài, T3" }
            - { k: LS, t: "Tiền sử nhồi máu cơ tim*" }
          hfmref: "chưa nêu"
          hfpef:
            - { k: LS, t: "T4 (suy chức năng tâm trương)" }
            - { k: LS, t: "Hay gặp: lớn tuổi, nữ, tăng huyết áp, rung nhĩ, béo phì*" }
      - name: "CLS bước đầu (cửa ngõ)"
        group: "CLS định danh"
        cells:
          hfref:
            - { k: CLS, t: "ECG: sóng Q, QRS rộng" }
            - { k: CLS, t: "Siêu âm: LVEF, buồng thất, vận động vùng" }
          hfmref:
            - { k: CLS, t: "Siêu âm đo LVEF" }
            - { k: CLS, t: "Đối chiếu EF cũ để biết chiều thay đổi*" }
          hfpef:
            - { k: CLS, t: "Siêu âm: phì đại thất trái, lớn nhĩ trái, chức năng tâm trương" }
            - { k: CLS, t: "NT-proBNP/BNP" }
      - name: "Ngưỡng CLS định danh / Tiêu chuẩn"
        group: "CLS định danh"
        cells:
          hfref:
            - { k: CLS, t: "Lâm sàng phù hợp + LVEF ≤ 40%" }
          hfmref:
            - { k: CLS, t: "Lâm sàng phù hợp + LVEF 41–49%" }
            - { k: CLS, t: "Có bệnh tim cấu trúc hoặc NPs tăng làm chắc hơn*" }
          hfpef:
            - { k: CLS, t: "LVEF ≥ 50% + bằng chứng cấu trúc: LVMI ≥ 95 (nữ) / ≥ 115 (nam) g/m², RWT > 0,42, LAVI > 34 (xoang) / > 40 (rung nhĩ) mL/m²" }
            - { k: CLS, t: "Huyết động: E/e' > 9, PAPs > 35 mmHg, vận tốc hở ba lá > 2,8 m/s" }
            - { k: CLS, t: "NT-proBNP > 125 (xoang) / > 365 (rung nhĩ) pg/mL" }
      - name: "Thang điểm / Phân tầng nặng"
        group: "CLS định danh"
        cells:
          hfref:
            - { k: LS, t: "NYHA, ACC/AHA" }
          hfmref:
            - { k: LS, t: "NYHA, ACC/AHA" }
          hfpef:
            - { k: LS, t: "NYHA, ACC/AHA" }
            - { k: CLS, t: "Khi còn nghi ngờ: H2FPEF, HFA-PEFF*" }
      - name: "Bệnh nguyên gợi ý (→ Bệnh học)"
        group: "Nối tầng & Bẫy"
        cells:
          hfref: "Bệnh mạch vành, bệnh cơ tim giãn, viêm cơ tim, độc chất/hóa trị; 20–30% không rõ nguyên nhân [chờ bệnh học]"
          hfmref: "Chồng lấp hai nhóm còn lại, gồm EF đang hồi phục hoặc đang giảm* [chờ bệnh học]"
          hfpef: "Tăng huyết áp, bệnh cơ tim phì đại/hạn chế, bệnh thâm nhiễm [chờ bệnh học]"
      - name: "Bẫy chồng lấp & Loại trừ bắt buộc"
        group: "Nối tầng & Bẫy"
        cells:
          hfref:
            - { k: CLS, t: "EF thấp mà chưa từng có triệu chứng là giai đoạn B, chưa gọi hội chứng suy tim" }
            - { k: CLS, t: "EF đã cải thiện không có nghĩa hết suy tim*" }
          hfmref:
            - { k: CLS, t: "Sai số đo EF quanh mốc 40% và 50% có thể đổi nhóm*" }
          hfpef:
            - { k: CLS, t: "EF bình thường không loại suy tim" }
            - { k: LS, t: "Loại: COPD, thiếu máu, béo phì, suy giảm thể lực, co thắt màng ngoài tim*" }
            - { k: CLS, t: "Tuổi, rung nhĩ, suy thận làm NPs tăng; béo phì làm NPs thấp" }
  - label: "Trái – phải"
    sub: "kiểu sung huyết"
    caption: "Trái cho sung huyết phổi và giảm cung lượng; phải cho sung huyết hệ thống; toàn bộ là phối hợp."
    layout: { min: 760 }
    columns:
      - { id: trai, label: "Suy tim trái", sub: "sung huyết phổi", dot: red, highlight: true }
      - { id: phai, label: "Suy tim phải", sub: "sung huyết hệ thống", dot: amber }
      - { id: toan-bo, label: "Suy tim toàn bộ", sub: "phối hợp", dot: amber }
    rows:
      - name: "Triệu chứng cửa ngõ (móc Y3)"
        group: "Cổng vào & Định hướng"
        cells:
          trai:
            - { k: LS, t: "Khó thở gắng sức, khi nằm, kịch phát về đêm, ho đêm" }
          phai:
            - { k: LS, t: "Phù, gan to, TM cảnh nổi, mau no, đầy bụng" }
          toan-bo:
            - { k: LS, t: "Cả khó thở và ứ dịch hệ thống" }
      - name: "Dấu nguy kịch / báo động đỏ"
        group: "Cổng vào & Định hướng"
        cells:
          trai:
            - { k: LS, t: "Phù phổi cấp, mạch xen kẽ, HA giảm" }
          phai:
            - { k: LS, t: "Tụt HA + TM cảnh nổi: nghĩ thuyên tắc phổi, chèn ép tim, nhồi máu thất phải*" }
          toan-bo:
            - { k: LS, t: "Cung lượng thấp: chi mát, tím, áp lực mạch hẹp" }
      - name: "Đặc điểm lâm sàng phân thể"
        group: "Cổng vào & Định hướng"
        cells:
          trai:
            - { k: LS, t: "Mỏm tim lệch xuống ngoài, T3, hở hai lá cơ năng" }
          phai:
            - { k: LS, t: "Nảy trước ngực, Harzer (+), hở ba lá cơ năng" }
          toan-bo:
            - { k: LS, t: "Tràn dịch màng phổi hai bên hoặc bên phải" }
            - { k: LS, t: "Báng bụng, vàng da là dấu muộn" }
            - { k: LS, t: "Khó thở có thể bớt khi thất phải suy thêm" }
      - name: "CLS bước đầu (cửa ngõ)"
        group: "CLS định danh"
        cells:
          trai:
            - { k: CLS, t: "X-quang: sung huyết phổi, tái phân bố, Kerley B" }
            - { k: CLS, t: "ECG, siêu âm tim: thất trái, van" }
          phai:
            - { k: CLS, t: "Siêu âm tim: thất phải, áp lực động mạch phổi" }
            - { k: CLS, t: "Tìm bệnh phổi, thuyên tắc phổi" }
          toan-bo:
            - { k: CLS, t: "Siêu âm tim hai thất" }
            - { k: CLS, t: "Chức năng gan, thận, điện giải" }
      - name: "Ngưỡng CLS định danh / Tiêu chuẩn"
        group: "CLS định danh"
        cells:
          trai:
            - { k: CLS, t: "Phân nhóm theo LVEF (tab Theo EF)" }
          phai:
            - { k: CLS, t: "TAPSE < 17 mm, FAC < 35%*" }
          toan-bo:
            - { k: CLS, t: "Không có ngưỡng riêng: có bằng chứng suy cả hai bên*" }
      - name: "Thang điểm / Phân tầng nặng"
        group: "CLS định danh"
        cells:
          trai:
            - { k: LS, t: "NYHA; Killip nếu do nhồi máu cơ tim cấp" }
          phai: "chưa nêu"
          toan-bo:
            - { k: LS, t: "NYHA; ACC/AHA D nếu suy tim trơ" }
      - name: "Bệnh nguyên gợi ý (→ Bệnh học)"
        group: "Nối tầng & Bẫy"
        cells:
          trai: "Bệnh mạch vành, tăng huyết áp, bệnh van hai lá/động mạch chủ, bệnh cơ tim [chờ bệnh học]"
          phai: "Thuyên tắc phổi, tâm phế mạn, tăng áp phổi*, hẹp van hai lá, thông liên nhĩ* [chờ bệnh học]"
          toan-bo: "Suy trái kéo dài đưa đến suy phải*, bệnh cơ tim giãn, bệnh van tim hậu thấp nhiều van [chờ bệnh học]"
      - name: "Bẫy chồng lấp & Loại trừ bắt buộc"
        group: "Nối tầng & Bẫy"
        cells:
          trai:
            - { k: CLS, t: "Hẹp hai lá gây sung huyết phổi dù chức năng thất trái không bị ảnh hưởng" }
          phai:
            - { k: LS, t: "Phù, báng, gan to còn do xơ gan, thận hư, suy tĩnh mạch" }
            - { k: CLS, t: "Chèn ép tim, co thắt màng ngoài tim giả suy tim phải" }
          toan-bo:
            - { k: CLS, t: "Báng bụng do tim dễ nhầm xơ gan; SAAG cao ở cả hai (Y3)" }
```

## Khối 3: Các cặp dễ nhầm

```matrix
title: "Suy tim cấp và đợt cấp COPD"
filters: [display]
columnStyle: box
layout: { head: 78, min: 580 }
columns:
  - { id: suy-tim, label: "Suy tim cấp", sub: "sung huyết phổi do tim", highlight: true }
  - { id: copd, label: "Đợt cấp COPD", sub: "tắc nghẽn nặng lên" }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      suy-tim:
        - { k: CLS, t: "NT-proBNP vượt điểm cắt theo tuổi (450/900/1.800)" }
        - { k: CLS, t: "Siêu âm tim có bất thường cấu trúc/chức năng" }
      copd:
        - { k: LS, t: "Triệu chứng nặng lên cấp tính, phải điều trị thêm" }
        - { k: CLS, t: "Nền COPD: FEV1/FVC < 0,7 sau giãn phế quản, đo lúc ổn định*" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      suy-tim:
        - { k: LS, t: "Khó thở khi nằm, kịch phát về đêm, T3, TM cảnh nổi" }
        - { k: CLS, t: "X-quang: bóng tim to, tái phân bố, Kerley B" }
      copd:
        - { k: LS, t: "Hút thuốc, đàm tăng hoặc hóa mủ, thở ra kéo dài" }
        - { k: CLS, t: "X-quang: ứ khí; khí máu có thể tăng CO₂" }
  - name: "Loại trừ"
    dot: red
    cells:
      suy-tim:
        - { k: CLS, t: "NT-proBNP < 300* hoặc BNP < 100 (Y3) làm ít khả năng" }
        - { k: CLS, t: "X-quang bình thường không loại trừ" }
      copd:
        - { k: LS, t: "Không có dấu đơn lẻ loại chắc chắn" }
        - { k: LS, t: "Khò khè có ở cả hai (hen tim); có COPD vẫn có thể kèm suy tim" }
note: "Nguồn: Bài 3, Bài 8 sách chẩn đoán; (Y3) Bài 3. Dấu * cần kiểm chứng."
```

```matrix
title: "Suy tim cấp và thuyên tắc phổi"
filters: [display]
columnStyle: box
layout: { head: 78, min: 580 }
columns:
  - { id: suy-tim, label: "Suy tim cấp", sub: "sung huyết phổi" }
  - { id: ttp, label: "Thuyên tắc phổi", sub: "khó thở, phổi thường trong", highlight: true }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      suy-tim:
        - { k: CLS, t: "Siêu âm tim: rối loạn thất trái hoặc bệnh van, kèm NPs tăng" }
      ttp:
        - { k: CLS, t: "CT mạch máu phổi thấy huyết khối" }
        - { k: CLS, t: "Xạ hình thông khí/tưới máu khi không dùng được CT*" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      suy-tim:
        - { k: LS, t: "Khó thở khi nằm, ran hai đáy, T3" }
      ttp:
        - { k: LS, t: "Đột ngột, đau ngực kiểu màng phổi, ho ra máu, nhịp nhanh" }
        - { k: LS, t: "Yếu tố nguy cơ: bất động, phẫu thuật, ung thư, sưng một chân" }
        - { k: CLS, t: "Thất phải giãn trên siêu âm*" }
  - name: "Loại trừ"
    dot: red
    cells:
      suy-tim:
        - { k: CLS, t: "NPs tăng cũng gặp trong thuyên tắc phổi, không đủ phân biệt" }
      ttp:
        - { k: CLS, t: "Xác suất thấp + D-dimer âm tính thì loại được (Y3)" }
        - { k: CLS, t: "Xác suất cao: không dựa vào D-dimer" }
note: "Nguồn: Bảng 3.2 và 3.9; Tiêu chuẩn Wells ở Y3 Bài 3. Dấu * cần kiểm chứng."
```

```matrix
title: "Suy tim phải / toàn bộ và chèn ép tim cấp"
filters: [display]
columnStyle: box
layout: { head: 78, min: 580 }
columns:
  - { id: suy-tim, label: "Suy tim phải / toàn bộ", sub: "bệnh cơ tim, van" }
  - { id: chen-ep, label: "Chèn ép tim cấp", sub: "dịch đè buồng tim", highlight: true }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      suy-tim:
        - { k: CLS, t: "Siêu âm: bất thường cơ tim, van hoặc thất phải" }
      chen-ep:
        - { k: CLS, t: "Siêu âm: dịch màng ngoài tim kèm đè sụp thất phải thì tâm trương" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      suy-tim:
        - { k: LS, t: "T3, mỏm tim lệch, âm thổi hở van, phù" }
      chen-ep:
        - { k: LS, t: "Tụt HA, TM cảnh nổi, tim mờ, mạch nghịch" }
        - { k: CLS, t: "ECG điện thế thấp, so le điện thế; bóng tim to" }
  - name: "Loại trừ"
    dot: red
    cells:
      suy-tim:
        - { k: LS, t: "Không có dấu đơn lẻ nào loại trừ chắc chắn" }
      chen-ep:
        - { k: CLS, t: "Siêu âm không có dịch màng ngoài tim: rất ít khả năng*" }
        - { k: LS, t: "Thiếu tam chứng Beck không loại trừ" }
note: "Nguồn: Bảng 3.2 sách chẩn đoán; Y3 Bài 3 (chèn ép tim). Dấu * cần kiểm chứng."
```

```matrix
title: "Báng bụng / phù: do suy tim hay do xơ gan"
filters: [display]
columnStyle: box
layout: { head: 78, min: 580 }
columns:
  - { id: suy-tim, label: "Do suy tim", sub: "TM cảnh tăng", highlight: true }
  - { id: xo-gan, label: "Do xơ gan", sub: "suy gan + tăng áp cửa" }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      suy-tim:
        - { k: LS, t: "TM cảnh nổi, phản hồi bụng-cảnh dương" }
        - { k: CLS, t: "Siêu âm tim bất thường, NPs tăng" }
      xo-gan:
        - { k: LS, t: "Hội chứng suy tế bào gan + tăng áp cửa" }
        - { k: CLS, t: "Siêu âm/đo đàn hồi gan phù hợp xơ gan, nội soi có giãn tĩnh mạch" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      suy-tim:
        - { k: CLS, t: "Dịch báng: SAAG ≥ 1,1 g/dL, protein cao (Y3)" }
      xo-gan:
        - { k: CLS, t: "Dịch báng: SAAG ≥ 1,1 g/dL, protein thấp < 2,5 g/dL (Y3)" }
        - { k: LS, t: "TM cảnh bình thường hoặc thấp (Y3)" }
  - name: "Loại trừ"
    dot: red
    cells:
      suy-tim:
        - { k: CLS, t: "NT-proBNP cũng tăng trong xơ gan báng bụng: tăng đơn độc chưa đủ khẳng định" }
      xo-gan:
        - { k: CLS, t: "Thấy xơ gan không loại suy tim: có thể là xơ gan tim hoặc đồng mắc" }
note: "Nguồn: Bảng 3.9 sách chẩn đoán; Y3 Bài 9 và 13."
```

### Ghi chú ngoài bảng

**Nguồn đối chiếu chính**

- Sách chẩn đoán: Bài 3 (Bảng 3.1–3.11, Sơ đồ 3.2, câu hỏi lượng giá), bổ trợ Bài 1, 4, 8.
- Guideline bài trích dẫn: Định nghĩa suy tim toàn cầu 2021, ESC 2021, Hội Tim mạch Việt Nam 2022, ACC/AHA/HFSA 2022, QĐ 1857/QĐ-BYT.
- Giáo trình Y3: bài khó thở, bụng to, phù.

**Chỗ sách tự vênh, nên kiểm lại**

- Bảng 3.5 ghi nhóm giảm nhẹ là 40–49% (chồng mốc ≤ 40%), Sơ đồ 3.2 ghi 41–49%. Tôi dùng 41–49%.
- Vận tốc hở ba lá in là "> 2,8 /s", đơn vị đúng là m/s.
- Đáp án câu 8 coi bệnh van tim không ảnh hưởng NT-proBNP, trái với Bảng 3.9.
- Bảng 3.3 ghi ran ở cột suy tim phải. Suy phải đơn thuần thường không gây ran sung huyết.

**Sổ nợ `*`**

- Ngưỡng và phân tầng: NT-proBNP < 300, so trị số nền, ấm/lạnh × ướt/khô, TAPSE và FAC, H2FPEF và HFA-PEFF, tiêu chí làm chắc nhóm giảm nhẹ.
- Lâm sàng: đặc điểm và dấu nguy kịch theo nhóm EF, một số dấu nguy kịch theo cấp/mạn và trái/phải.
- Bẫy, loại trừ và CLS: bệnh đồng mắc, sai số EF, EF cải thiện, siêu âm trong chèn ép tim, xạ hình V/Q, thất phải giãn trong thuyên tắc phổi.
- Bệnh nguyên: hở van cấp, tăng áp phổi, thông liên nhĩ, suy trái đưa đến suy phải, co thắt màng ngoài tim.

**Sổ nợ "chưa nêu"**

- Dấu nguy kịch và đặc điểm riêng của nhóm EF giảm nhẹ.
- Thang phân tầng riêng cho suy tim phải.

**Sổ nợ `[chờ bệnh học]`**

- Toàn bộ hàng bệnh nguyên ở ba tab: cấp/mạn, EF, trái/phải.

**Thể không xếp thành cột**

- Suy tim EF cải thiện: từ ≤ 40% lên > 40% (thường yêu cầu tăng ≥ 10 điểm*).
- Suy tim cung lượng cao: thiếu máu, nhiễm độc giáp, rò động tĩnh mạch, Beri Beri, Paget.
- Suy tim giai đoạn D (suy tim trơ).

**Bước kế tiếp:** nếu muốn mở rộng Khối 3, hai cặp đáng làm thêm là suy tim EF bảo tồn với suy giảm thể lực/béo phì, và co thắt màng ngoài tim với bệnh cơ tim hạn chế.