## Bảng 1. Xác định hội chứng và mức độ khẩn

```matrix
title: "Tràn dịch màng phổi: xác định và mức độ khẩn"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
layout: { min: 640 }
sections:
  - title: "A. Xác định hội chứng và phân biệt ban đầu"
    columns:
      - { id: dau-hieu, label: "Dấu hiệu" }
      - { id: gia-tri, label: "Giá trị chẩn đoán" }
      - { id: phan-biet, label: "Cần phân biệt" }
    rows:
      - name: "Triệu chứng cơ năng"
        cells:
          dau-hieu:
            - { k: LS, t: "Khó thở, đau ngực kiểu màng phổi, ho khan" }
            - { k: LS, t: "Có thể không triệu chứng khi lượng ít" }
          gia-tri:
            - { t: "Không đặc hiệu, cần bệnh sử để thu hẹp chẩn đoán" }
          phan-biet:
            - { t: "Bệnh tim phổi đồng mắc làm khó thở nặng hơn mức dịch" }
      - name: "Khám"
        cells:
          dau-hieu:
            - { k: LS, t: "Ba giảm: rung thanh giảm, gõ đục, rì rào phế nang giảm" }
            - { k: LS, t: "Khó phát hiện khi 250-300 mL, điển hình khi khoảng 500 mL" }
          gia-tri:
            - { k: LS, t: "Gõ đục: LR+ 4,82; LR- 0,13" }
            - { k: LS, t: "Giảm giãn nở một bên: LR+ 8,14; LR- 0,29" }
            - { k: LS, t: "Cọ màng phổi: độ nhạy 5%, độ đặc hiệu 99%" }
          phan-biet:
            - { t: "Vòm hoành nâng cao, xẹp thùy phổi" }
            - { t: "U phổi lớn ngoại biên, dày màng phổi, u thành ngực" }
      - name: "X-quang ngực"
        cells:
          dau-hieu:
            - { k: CLS, t: "Mờ góc sườn hoành" }
            - { k: CLS, t: "Mờ đồng nhất, giới hạn trên là đường cong lõm (câu lượng giá 9)" }
          gia-tri:
            - { k: CLS, t: "Phim đứng sau trước: cần 200-300 mL; phim nghiêng: 50 mL" }
            - { k: CLS, t: "Phim nằm: cần ít nhất 200 mL, mờ hơn đối bên, còn thấy mạch máu" }
          phan-biet:
            - { t: "Đông đặc, xẹp phổi, u, dày màng phổi*" }
      - name: "Siêu âm màng phổi"
        cells:
          dau-hieu:
            - { k: CLS, t: "Khoảng trống echo giữa hai lá, đổi hình dạng theo hô hấp" }
          gia-tri:
            - { k: CLS, t: "Tốt hơn X-quang để xác định và định lượng dịch" }
            - { k: CLS, t: "Hướng dẫn chọc dò an toàn" }
          phan-biet:
            - { t: "Thể dưới phổi với tụ dịch dưới hoành, liệt cơ hoành" }
  - title: "B. Tình trạng đe dọa tính mạng hoặc cần xử trí sớm"
    columns:
      - { id: nhan-dien, label: "Nhận diện" }
      - { id: tiep-theo, label: "Định hướng tiếp theo" }
    rows:
      - name: "Suy hô hấp, rối loạn huyết động"
        dot: red
        cells:
          nhan-dien:
            - { k: LS, t: "Nhịp tim > 120, nhịp thở > 30, SpO2 < 90% (TCVĐ)" }
            - { k: LS, t: "Co kéo cơ hô hấp phụ, nói không thành câu, rối loạn tri giác (TCVĐ)" }
          tiep-theo:
            - { t: "Ổn định hô hấp, chọc tháo giải áp*" }
      - name: "Lượng rất nhiều gây đẩy ép"
        dot: red
        cells:
          nhan-dien:
            - { k: CLS, t: "Mờ toàn bộ một nửa lồng ngực, trung thất đẩy sang đối bên" }
          tiep-theo:
            - { t: "Trung thất không bị đẩy: nghĩ tắc phế quản gây xẹp phổi hoặc trung thất cố định" }
      - name: "Mủ, cận viêm có biến chứng"
        dot: red
        cells:
          nhan-dien:
            - { k: LS, t: "Sốt, ho đàm mủ, viêm phổi không đáp ứng điều trị (bài 9)" }
            - { k: CLS, t: "Dịch đục hoặc mủ, vách hóa, glucose thấp" }
          tiep-theo:
            - { t: "Chọc dịch trong 24 giờ (bài 9)" }
            - { t: "Dẫn lưu màng phổi*" }
      - name: "Tràn máu màng phổi"
        dot: red
        cells:
          nhan-dien:
            - { k: CLS, t: "Hct dịch / Hct máu > 0,5" }
          tiep-theo:
            - { t: "Dẫn lưu, hội chẩn ngoại lồng ngực*" }
      - name: "Vỡ thực quản"
        dot: red
        cells:
          nhan-dien:
            - { k: LS, t: "Sau nong thực quản, nôn dữ dội hoặc chấn thương ngực, kèm đau thượng vị hay ngực thấp" }
            - { k: CLS, t: "pH, glucose giảm; đo amylase dịch" }
          tiep-theo:
            - { t: "Hội chẩn ngoại khẩn*" }
      - name: "Thuyên tắc phổi"
        dot: amber
        cells:
          nhan-dien:
            - { k: LS, t: "Khó thở mới khởi phát, bất động, ho ra máu" }
          tiep-theo:
            - { t: "Thang điểm Wells, D-dimer hoặc CT mạch máu phổi theo nguy cơ (TCVĐ)" }
  - title: "C. Các trục phân loại"
    columns:
      - { id: nhom, label: "Các nhóm" }
      - { id: y-nghia, label: "Ý nghĩa" }
    rows:
      - name: "Bản chất dịch"
        cells:
          nhom:
            - { t: "Dịch thấm, dịch tiết (tiêu chuẩn Light)" }
          y-nghia:
            - { t: "Trục chính để tìm bệnh nguyên" }
      - name: "Tính chất đặc biệt"
        cells:
          nhom:
            - { t: "Mủ, máu, dưỡng trấp, giả dưỡng trấp" }
          y-nghia:
            - { t: "Quyết định mức độ khẩn" }
      - name: "Tế bào ưu thế"
        cells:
          nhom:
            - { t: "Neutrophil, lympho, eosinophil" }
          y-nghia:
            - { t: "Định hướng cấp, mạn, có máu hoặc khí" }
      - name: "Lượng dịch"
        cells:
          nhom:
            - { t: "Ít: < 1/3 nửa lồng ngực; trung bình: 1/3 đến 1/2" }
            - { t: "Nhiều: > 1/2; rất nhiều: toàn bộ" }
          y-nghia:
            - { t: "Đối chiếu với mức khó thở và bệnh phổi nền" }
      - name: "Hình thái"
        cells:
          nhom:
            - { t: "Tự do, dạng lớp, khu trú (kén), rãnh liên thùy, dưới phổi" }
          y-nghia:
            - { t: "Ảnh hưởng cách phát hiện và vị trí chọc" }
```

## Bảng 2. Phân thể và tiêu chuẩn chẩn đoán

```matrix
title: "Tràn dịch màng phổi: phân thể và tiêu chuẩn"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
tabs:
  - label: "Thể cần nhận diện sớm"
    sub: "tính chất dịch"
    default: true
    caption: "Cả bốn thể xác nhận bằng chọc dịch; quan sát đại thể ngay khi chọc."
    layout: { min: 720 }
    columns:
      - { id: mu, label: "Cận viêm biến chứng, mủ", dot: red, highlight: true }
      - { id: mau, label: "Tràn máu", dot: red }
      - { id: duong-trap, label: "Dưỡng trấp", dot: amber }
      - { id: chol, label: "Giả dưỡng trấp", sub: "cholesterol", dot: blue }
    rows:
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          mu:
            - { k: LS, t: "Sốt, ho đàm mủ sau hoặc kèm viêm phổi" }
          mau:
            - { k: LS, t: "Sau chấn thương hoặc thủ thuật*" }
          duong-trap:
            - { k: LS, t: "Sau phẫu thuật lồng ngực, chấn thương hoặc có lymphoma*" }
          chol:
            - { k: LS, t: "Tràn dịch kéo dài nhiều năm*" }
      - name: "Tiêu chuẩn và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          mu:
            - { k: CLS, t: "Mủ đại thể, hoặc nhuộm Gram, cấy vi khuẩn dương*" }
            - { k: CLS, t: "pH < 7,2 gợi ý cần dẫn lưu*" }
            - { k: CLS, t: "Glucose < 60 mg/dL hoặc tỉ số dịch/huyết thanh < 0,5" }
          mau:
            - { k: CLS, t: "Hct dịch / Hct máu > 0,5" }
          duong-trap:
            - { k: CLS, t: "Triglycerid dịch > 110 mg/dL" }
            - { k: CLS, t: "Đại thể trắng sữa" }
          chol:
            - { k: CLS, t: "Cholesterol dịch > 200 mg/dL" }
            - { k: CLS, t: "Trắng sữa nhưng triglycerid thấp" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          mu:
            - { t: "Viêm phổi, áp-xe phổi*" }
            - { t: "[bổ sung từ Bệnh học]" }
          mau:
            - { t: "Chấn thương, thủ thuật, ung thư*" }
            - { t: "[bổ sung từ Bệnh học]" }
          duong-trap:
            - { t: "Tổn thương ống ngực, lymphoma*" }
            - { t: "[bổ sung từ Bệnh học]" }
          chol:
            - { t: "Lao, viêm đa khớp dạng thấp mạn*" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          mu:
            - { k: CLS, t: "ADA cũng tăng, dễ nhầm lao" }
          mau:
            - { k: CLS, t: "Dịch đỏ chưa chắc là tràn máu, cần đo Hct" }
          duong-trap:
            - { k: CLS, t: "Màu trắng sữa cũng gặp ở giả dưỡng trấp" }
          chol:
            - { k: CLS, t: "Giống dưỡng trấp, phân biệt bằng triglycerid và cholesterol" }
  - label: "Dịch thấm, dịch tiết"
    sub: "tiêu chuẩn Light"
    caption: "Định lượng protein và LDH trong dịch và huyết thanh lấy cùng lúc."
    layout: { min: 520 }
    columns:
      - { id: tham, label: "Dịch thấm", dot: blue }
      - { id: tiet, label: "Dịch tiết", dot: amber, highlight: true }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          tham:
            - { k: LS, t: "Khó thở khi nằm, kịch phát về đêm, phù" }
            - { k: LS, t: "Báng bụng và dấu hiệu bệnh gan mạn" }
          tiet:
            - { k: LS, t: "Sốt, đau ngực (kiểu màng phổi hoặc âm ỉ)" }
            - { k: LS, t: "Ho đàm mủ, ho ra máu, đổ mồ hôi đêm" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          tham:
            - { k: LS, t: "Suy tim: thường hai bên, nếu một bên thường bên phải (bài 3)" }
          tiet:
            - { k: LS, t: "Thường một bên*" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          tham:
            - { k: CLS, t: "Siêu âm: dịch tự do, không hồi âm, không vách" }
          tiet:
            - { k: CLS, t: "Siêu âm: dịch có hồi âm, vách hóa" }
            - { k: CLS, t: "Dày hoặc nốt màng phổi, nốt cơ hoành gợi ý ác tính" }
      - name: "Tiêu chuẩn và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          tham:
            - { k: CLS, t: "Không có tiêu chuẩn Light nào trong ba tiêu chuẩn" }
            - { k: CLS, t: "Suy tim, xơ gan có Light dương: xếp lại là thấm nếu chênh protein huyết thanh - dịch > 3,1 g/dL hoặc chênh albumin > 1,2 g/dL" }
          tiet:
            - { k: CLS, t: "Ít nhất 1 trong 3: protein dịch/huyết thanh > 0,5" }
            - { k: CLS, t: "Hoặc LDH dịch/huyết thanh > 0,6" }
            - { k: CLS, t: "Hoặc LDH dịch > 2/3 giới hạn trên bình thường của LDH huyết thanh" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          tham:
            - { t: "Suy tim, xơ gan, hội chứng thận hư" }
            - { t: "[bổ sung từ Bệnh học]" }
          tiet:
            - { t: "Viêm phổi, ung thư, lao, thuyên tắc phổi" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          tham:
            - { t: "15-20% suy tim, xơ gan đạt tiêu chuẩn dịch tiết, nhất là sau dùng lợi tiểu" }
          tiet:
            - { t: "1-10% tràn dịch ác tính biểu hiện là dịch thấm" }
            - { t: "Thuyên tắc phổi có thể là thấm hoặc tiết" }
  - label: "Dịch theo tế bào"
    sub: "tế bào ưu thế"
    layout: { min: 620 }
    columns:
      - { id: neu, label: "Neutrophil", dot: amber }
      - { id: lym, label: "Lympho", dot: amber, highlight: true }
      - { id: eos, label: "Eosinophil", dot: blue }
    rows:
      - name: "Đặc điểm phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          neu:
            - { k: LS, t: "Quá trình cấp tính ở màng phổi" }
          lym:
            - { k: LS, t: "Quá trình mạn tính" }
          eos:
            - { k: LS, t: "Có máu hoặc khí trong khoang màng phổi" }
      - name: "Tiêu chuẩn và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          neu:
            - { k: CLS, t: "Neutrophil ưu thế" }
            - { k: CLS, t: "Thường > 50%*" }
          lym:
            - { k: CLS, t: "Lympho ưu thế" }
            - { k: CLS, t: "Thường > 50%*" }
          eos:
            - { k: CLS, t: "Eosinophil ≥ 10%" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          neu:
            - { t: "Viêm phổi, thuyên tắc phổi" }
            - { t: "[bổ sung từ Bệnh học]" }
          lym:
            - { t: "Lao, ung thư" }
            - { t: "[bổ sung từ Bệnh học]" }
          eos:
            - { t: "Máu, khí, bệnh ác tính" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          neu:
            - { t: "Lao giai đoạn sớm có thể neutrophil ưu thế*" }
          lym:
            - { t: "Dịch thấm cũng có thể lympho ưu thế*" }
          eos:
            - { t: "Chọc dò nhiều lần làm tăng eosinophil*" }
```

## Bảng 3. Chẩn đoán phân biệt

```matrix
title: "Cặp 1: dịch thấm bị xếp nhầm và dịch tiết thật"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
columns:
  - { id: gia-tiet, label: "Dịch thấm bị xếp nhầm" }
  - { id: tiet, label: "Dịch tiết thật" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      gia-tiet:
        - { k: CLS, t: "Light dương nhưng chênh protein > 3,1 g/dL hoặc chênh albumin > 1,2 g/dL" }
        - { k: CLS, t: "Suy tim: NT-proBNP dịch > 1.500 pg/mL" }
      tiet:
        - { k: CLS, t: "Light dương và chênh protein, albumin không vượt ngưỡng" }
  - name: "Đặc điểm gợi ý"
    cells:
      gia-tiet:
        - { k: LS, t: "Nền suy tim hoặc xơ gan, đã dùng lợi tiểu trước chọc" }
      tiet:
        - { k: LS, t: "Sốt, đau ngực, một bên hoặc không phù hợp với suy tim*" }
        - { k: CLS, t: "Siêu âm có hồi âm, vách hóa" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      gia-tiet:
        - { k: CLS, t: "Cả hai độ chênh đều không vượt ngưỡng: không đủ để xếp lại là thấm" }
      tiet:
        - { k: CLS, t: "Cả ba tiêu chuẩn Light âm (lưu ý ác tính vẫn có thể là dịch thấm)" }
```

```matrix
title: "Cặp 2: lao màng phổi và ác tính màng phổi"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
note: "Cả hai thường là dịch tiết lympho ưu thế, có thể glucose thấp, nên các đặc điểm này không phân biệt được."
columns:
  - { id: lao, label: "Lao màng phổi" }
  - { id: ac, label: "Ác tính" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      lao:
        - { k: CLS, t: "AFB, PCR hoặc cấy lao dương trong dịch hay mô màng phổi*" }
        - { k: CLS, t: "Sinh thiết màng phổi có u hạt hoại tử bã đậu*" }
      ac:
        - { k: CLS, t: "Tế bào ác tính trong khối tế bào hoặc mô sinh thiết" }
  - name: "Đặc điểm gợi ý"
    cells:
      lao:
        - { k: LS, t: "Sốt, đổ mồ hôi đêm (cũng gặp ở lymphoma, mesothelioma)" }
        - { k: CLS, t: "ADA > 40 U/L trong dịch tiết lympho ưu thế; interferon-γ tăng" }
      ac:
        - { k: LS, t: "Đau âm ỉ, ngón tay dùi trống, hội chứng Horner, hạch to" }
        - { k: LS, t: "Phơi nhiễm asbestos" }
        - { k: CLS, t: "Dày, nốt màng phổi; mesothelin khi nghi mesothelioma" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      lao:
        - { k: CLS, t: "Không có tiêu chuẩn đơn độc; ADA thấp làm giảm khả năng*" }
      ac:
        - { k: CLS, t: "Một lần tế bào học âm không loại trừ: cần sinh thiết nếu còn nghi*" }
```

```matrix
title: "Cặp 3: cận viêm, mủ và lao màng phổi"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
note: "ADA tăng ở cả hai. Tình huống trong bài: ADA 94 U/L, neutrophil 95%, glucose 5 mg/dL, pH 7,1 được kết luận là cận viêm phức tạp, không phải lao."
columns:
  - { id: cv, label: "Cận viêm, mủ" }
  - { id: lao, label: "Lao" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      cv:
        - { k: CLS, t: "Tràn dịch kèm viêm phổi trên hình ảnh" }
        - { k: CLS, t: "Mủ: dịch mủ đại thể hoặc Gram, cấy dương*" }
      lao:
        - { k: CLS, t: "Bằng chứng vi sinh hoặc mô bệnh học của lao*" }
  - name: "Đặc điểm gợi ý"
    cells:
      cv:
        - { k: LS, t: "Khởi phát cấp, sốt cao, ho đàm mủ" }
        - { k: CLS, t: "Neutrophil ưu thế, pH và glucose thấp, LDH rất cao" }
      lao:
        - { k: LS, t: "Diễn tiến kéo dài, đổ mồ hôi đêm" }
        - { k: CLS, t: "Lympho ưu thế, ADA > 40 U/L" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      cv:
        - { k: CLS, t: "Không có tiêu chuẩn đơn độc; cấy âm không loại trừ*" }
      lao:
        - { k: CLS, t: "Không loại trừ chỉ dựa vào một lần AFB âm*" }
```

## Bảng 4. Trình tự chẩn đoán và kết luận

```matrix
title: "Trình tự chẩn đoán tràn dịch màng phổi"
layout: { min: 680 }
sections:
  - title: "A. Trình tự từng bước"
    columns:
      - { id: pt, label: "Phương tiện" }
      - { id: cc, label: "Căn cứ quyết định" }
      - { id: ghi, label: "Ghi vào chẩn đoán" }
    rows:
      - name: "1. Xác định hội chứng"
        cells:
          pt:
            - "Khám, X-quang ngực, siêu âm"
          cc:
            - "Ba giảm và hình ảnh có dịch"
          ghi:
            - "Tràn dịch màng phổi, bên phải, trái hay hai bên"
      - name: "2. Diễn tiến"
        cells:
          pt:
            - "Bệnh sử, phim cũ*"
          cc:
            - "Thời điểm khởi phát, tái phát"
          ghi:
            - "Cấp, bán cấp hoặc mạn*"
      - name: "3. Mức độ"
        cells:
          pt:
            - "Sinh hiệu, SpO2, X-quang, siêu âm"
          cc:
            - "Tỉ lệ chiếm lồng ngực, suy hô hấp"
          ghi:
            - "Lượng dịch, tự do hay khu trú, có suy hô hấp không"
      - name: "4. Phân thể"
        cells:
          pt:
            - "Chọc dịch dưới hướng dẫn siêu âm"
            - "Xét nghiệm: tế bào, protein, LDH, glucose, pH, Gram, cấy"
          cc:
            - "Đại thể, tiêu chuẩn Light, tế bào ưu thế"
          ghi:
            - "Dịch thấm hoặc tiết, tế bào ưu thế, mủ, máu, dưỡng trấp"
      - name: "5. Bệnh nguyên"
        cells:
          pt:
            - "Xét nghiệm theo mục B"
            - "CT ngực có cản quang, sinh thiết hoặc nội soi màng phổi"
          cc:
            - "Lâm sàng khớp với tính chất dịch"
          ghi:
            - "Nghĩ do..., chẩn đoán phân biệt"
      - name: "6. Yếu tố thúc đẩy"
        sub: "khi nguyên nhân là suy tim, xơ gan"
        cells:
          pt:
            - "Bệnh sử: tuân thủ thuốc, ăn mặn, nhiễm khuẩn"
          cc:
            - "Sự kiện xảy ra trước đợt nặng"
          ghi:
            - "Yếu tố thúc đẩy đợt mất bù"
      - name: "7. Bệnh đồng mắc"
        cells:
          pt:
            - "Tiền căn, thuốc đang dùng"
          cc:
            - "Bệnh tim phổi, thận, gan, tự miễn"
          ghi:
            - "Trên nền..."
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: khi, label: "Nghĩ đến khi" }
      - { id: xn, label: "Xét nghiệm" }
    rows:
      - name: "Suy tim"
        cells:
          khi:
            - "Khó thở khi nằm, tĩnh mạch cổ nổi, phù"
          xn:
            - "NT-proBNP máu hoặc dịch, siêu âm tim, ECG"
      - name: "Xơ gan"
        cells:
          khi:
            - "Báng bụng, bệnh gan mạn"
          xn:
            - "Albumin, INR, siêu âm bụng"
      - name: "Bệnh thận"
        cells:
          khi:
            - "Phù toàn thân, tiểu bọt, suy thận"
          xn:
            - "Tổng phân tích nước tiểu, protein niệu 24 giờ, albumin, creatinin"
      - name: "Nhiễm khuẩn"
        cells:
          khi:
            - "Sốt, ho đàm mủ"
          xn:
            - "Công thức máu, CRP, cấy máu, Gram và cấy dịch"
      - name: "Lao"
        cells:
          khi:
            - "Dịch tiết lympho ưu thế, đổ mồ hôi đêm"
          xn:
            - "ADA, AFB, cấy lao, sinh thiết màng phổi"
      - name: "Ác tính"
        cells:
          khi:
            - "Đau âm ỉ, hạch to, tiếp xúc asbestos, tái phát*"
          xn:
            - "Khối tế bào, CT ngực, sinh thiết, mesothelin"
      - name: "Thuyên tắc phổi"
        cells:
          khi:
            - "Khó thở mới, bất động, ho ra máu"
          xn:
            - "Wells, D-dimer hoặc CT mạch máu phổi (TCVĐ)"
      - name: "Tụy, thực quản"
        cells:
          khi:
            - "Đau bụng, nôn dữ dội, sau thủ thuật thực quản"
          xn:
            - "Amylase dịch"
      - name: "Tự miễn, thuốc"
        cells:
          khi:
            - "Đau khớp, ban da, dùng thuốc như methotrexat, nitrofurantoin"
          xn:
            - "ANA, RF*; rà soát thuốc"
note: "Mẫu: Tràn dịch màng phổi (bên), lượng ..., (tự do hay khu trú), dịch (thấm hay tiết), (tế bào) ưu thế, nghĩ do ..., biến chứng ..., trên nền .... Dấu * là nội dung cần kiểm chứng."
```

### Ghi chú

**Nguồn đối chiếu**

- Giáo trình Tiếp cận chẩn đoán: Bài 7 (Bảng 7.1–7.3, Sơ đồ 7.1 theo BTS 2010), Bài 3 và Bài 9.
- TCVĐ: Bài 3 (khó thở).

**Điểm cần đối chiếu trong tài liệu**

- **Đáp án câu 3 (tình huống câu 1–4) không khớp quy tắc của bài.** Đáp án cho là dịch thấm bị nhầm thành tiết. Nhưng chênh protein chỉ 5,7 − 4,4 = 1,3 g/dL (< 3,1), tỉ số protein 0,77 và LDH 0,67. Mình theo quy tắc ở phần nội dung, tức vẫn là dịch tiết và cần tìm nguyên nhân.
- Số lượng tế bào ghi «/mL», nhiều khả năng phải là /µL.
- «Phổi nhớt» ở Bảng 7.3 nhiều khả năng là «phổi nhốt».
- Thuyên tắc phổi và phổi nhốt nằm ở cả hai cột thấm và tiết, nên không dùng để phân biệt.

**Danh mục cần kiểm chứng**

- Bảng 1: xử trí chọc tháo, dẫn lưu, hội chẩn ngoại.
- Bảng 2, tab thể cần nhận diện sớm: pH < 7,2, tiêu chuẩn mủ, lâm sàng và bệnh nguyên của tràn máu, dưỡng trấp, giả dưỡng trấp.
- Bảng 2, tab tế bào: ngưỡng > 50% và hàng yếu tố gây nhiễu.
- Bảng 3: tiêu chuẩn vi sinh, mô học của lao và các tiêu chuẩn loại trừ.
- Sơ đồ của bài dựa trên BTS 2010. BTS đã có bản 2023, mình chưa đối chiếu.

**Thể không lập cột:** tràn nước tiểu màng phổi, phù niêm, hội chứng Meigs, sarcoidosis, hội chứng tổn thương sau nhồi máu cơ tim, tăng urê máu.

**Bước tiếp theo:** bạn có thể ôn bằng hai tình huống cuối Bài 7, đi theo đúng trình tự Bảng 4.

## Ý nghĩa CLS

Mình đọc lại hướng dẫn của project và phần sách liên quan trước khi làm bảng 5 và phần nhận bệnh – theo dõi.

## Phần 1: Bảng 5. Cận lâm sàng theo vai trò

```matrix
title: "Tràn dịch màng phổi: cận lâm sàng"
filters: [cls]
layout: { head: 92, min: 640 }
sections:
  - title: "1. Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Hồng cầu, Hct"
        cells:
          y:
            - { cls: pb, t: "Tràn máu hay dịch lẫn máu? Hct dịch / Hct máu > 0,5 → tràn máu màng phổi" }
            - { cls: td, t: "Còn chảy máu? Hct, hemoglobin giảm dần sau dẫn lưu hoặc thủ thuật → tìm chảy máu*" }
          thay: "chưa nêu"
      - name: "Bạch cầu"
        cells:
          y:
            - { cls: td, t: "Nhiễm khuẩn có đáp ứng? Bạch cầu, neutrophil giảm dần → ủng hộ đáp ứng*" }
          thay: "chưa nêu"
      - name: "Tiểu cầu"
        cells:
          y:
            - { cls: td, t: "Chọc dịch, sinh thiết có an toàn? Tiểu cầu thấp → cân nhắc nguy cơ chảy máu*" }
          thay: "chưa nêu"
  - title: "2. Đánh giá chức năng gan"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Albumin máu"
        cells:
          y:
            - { cls: pb, t: "Thấm bị xếp nhầm? Chênh albumin máu - dịch > 1,2 g/dL ở suy tim, xơ gan có Light dương → xếp là dịch thấm" }
          thay: "chưa nêu"
      - name: "AST, ALT, bilirubin"
        cells:
          y:
            - { cls: td, t: "Thuốc kháng lao có gây độc gan? Trị số tăng so với nền → rà thuốc*" }
          thay: "chưa nêu"
      - name: "INR"
        cells:
          y:
            - { cls: td, t: "Thủ thuật có an toàn? Rối loạn đông máu → cân nhắc trước khi chọc, dẫn lưu*" }
          thay: "chưa nêu"
  - title: "3. Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Creatinin, ure"
        cells:
          y:
            - { cls: td, t: "Lợi tiểu có quá mức? Creatinin tăng → giảm thể tích, chỉnh liều" }
          thay: "chưa nêu"
      - name: "Natri, kali"
        cells:
          y:
            - { cls: td, t: "Lợi tiểu có gây rối loạn điện giải? Natri, kali lệch → chỉnh thuốc*" }
          thay: "chưa nêu"
  - title: "4. Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "X-quang ngực"
        cells:
          y:
            - { cls: cd, t: "Có dịch không, lượng bao nhiêu? Mờ góc sườn hoành, đường cong lõm, trung thất bị đẩy → xác định, ước lượng mức độ" }
            - { cls: td, t: "Có biến chứng thủ thuật, dịch còn không? Chụp sau đặt và sau rút ống dẫn lưu, hoặc khi hút ra khí" }
          thay:
            - "Phim đứng sau trước cần 200-300 mL, phim nghiêng 50 mL, phim nằm 200 mL"
            - "Sau chọc dịch thường không cần chụp nếu không nghi tràn khí"
      - name: "Siêu âm màng phổi"
        cells:
          y:
            - { cls: cd, t: "Có dịch không? Khoảng trống echo đổi theo hô hấp → xác định dịch, chọn vị trí chọc" }
            - { cls: pb, t: "Thấm hay tiết, có ác tính? Có hồi âm, vách hóa gợi ý tiết; dày, nốt màng phổi gợi ý ung thư" }
            - { cls: td, t: "Có vách hóa, dịch tái lập? → cân nhắc đổi cách dẫn lưu" }
          thay:
            - "Hình ảnh chỉ gợi ý bản chất dịch"
            - "Vùng sau xương sườn, xương vai khó tiếp cận, dùng CT"
      - name: "CT ngực có cản quang"
        cells:
          y:
            - { cls: pb, t: "Chưa rõ nguyên nhân? Khảo sát nhu mô, màng phổi, trung thất → tìm nguyên nhân, hướng dẫn sinh thiết" }
          thay:
            - "Bức xạ ion hóa, giá cao hơn siêu âm"
            - "Kém siêu âm trong phát hiện vách hóa cận viêm"
  - title: "5. Phân tích dịch màng phổi"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Đại thể"
        cells:
          y:
            - { cls: pb, t: "Loại dịch đặc biệt? Mủ, máu, trắng sữa → chọn xét nghiệm tiếp, đánh giá độ khẩn" }
          thay:
            - "Trắng sữa cần định lượng triglycerid, cholesterol mới phân biệt được"
      - name: "Protein, LDH (kèm máu)"
        cells:
          y:
            - { cls: pb, t: "Thấm hay tiết? Có ≥ 1 tiêu chuẩn Light → dịch tiết, tìm nguyên nhân" }
            - { cls: td, t: "Nhiễm khuẩn nặng? LDH > 1.000 U/L → cân nhắc đặt ống dẫn lưu" }
          thay:
            - "15-20% suy tim, xơ gan đạt tiêu chuẩn tiết, nhất là sau lợi tiểu"
            - "1-10% dịch ác tính là dịch thấm"
      - name: "pH"
        cells:
          y:
            - { cls: td, t: "Cần dẫn lưu không? pH < 7,2 trong nhiễm khuẩn → đặt ống dẫn lưu" }
          thay:
            - "Đo bằng máy phân tích khí máu"
            - "Cũng giảm ở bệnh lý không nhiễm khuẩn"
      - name: "Glucose"
        cells:
          y:
            - { cls: pb, t: "Nhóm nguyên nhân nào? < 60 mg/dL hoặc tỉ số < 0,5 → cận viêm, mủ, vỡ thực quản, thấp, lao, ung thư" }
            - { cls: td, t: "Cần dẫn lưu không? < 60 mg/dL trong nhiễm khuẩn → đặt ống" }
          thay:
            - "Thấp không đặc hiệu cho nhiễm khuẩn"
      - name: "Tế bào"
        cells:
          y:
            - { cls: pb, t: "Cấp hay mạn? Neutrophil: viêm phổi, thuyên tắc phổi; lympho: lao, ung thư; eosinophil ≥ 10%: máu, khí, ác tính" }
          thay:
            - "Số lượng tế bào hiếm khi có giá trị chẩn đoán"
      - name: "Khối tế bào (cell block)"
        cells:
          y:
            - { cls: cd, t: "Có ác tính? Tế bào ung thư → xác nhận tràn dịch ác tính" }
          thay:
            - "Còn nghi ngờ thì sinh thiết màng phổi"
      - name: "Gram, cấy, AFB, cấy lao"
        cells:
          y:
            - { cls: cd, t: "Tác nhân gì? Dương tính → xác nhận nhiễm khuẩn hoặc lao, làm kháng sinh đồ" }
            - { cls: td, t: "Cần dẫn lưu không? Gram hoặc cấy vi khuẩn dương → đặt ống" }
          thay: "chưa nêu"
      - name: "ADA, interferon-γ"
        cells:
          y:
            - { cls: pb, t: "Có phải lao? ADA > 40 U/L ở dịch tiết lympho ưu thế, hoặc IFN-γ tăng → khả năng cao là lao" }
          thay:
            - "ADA cũng tăng ở mủ, cận viêm, một số ung thư"
      - name: "NT-proBNP (máu hoặc dịch)"
        cells:
          y:
            - { cls: pb, t: "Do suy tim? Dịch > 1.500 pg/mL → gợi ý dịch thấm do suy tim" }
          thay:
            - "Dùng khi chẩn đoán chưa rõ"
      - name: "Amylase"
        cells:
          y:
            - { cls: pb, t: "Do tụy hay vỡ thực quản? Amylase dịch tăng → đánh giá hai nguyên nhân này" }
          thay: "chưa nêu"
      - name: "Triglycerid, cholesterol"
        cells:
          y:
            - { cls: cd, t: "Dịch trắng sữa là gì? Triglycerid > 110 mg/dL: dưỡng trấp; cholesterol > 200 mg/dL: giả dưỡng trấp" }
          thay:
            - "Có thể dùng chylomicron thay triglycerid"
      - name: "Mesothelin"
        cells:
          y:
            - { cls: pb, t: "Có mesothelioma? Tăng khi tế bào học nghi ngờ → tiến tới mô học" }
          thay: "chưa nêu"
  - title: "6. Mô học và xét nghiệm khác"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Sinh thiết, nội soi màng phổi"
        cells:
          y:
            - { cls: cd, t: "Chưa rõ nguyên nhân hoặc nghi ác tính? Mô bệnh học → xác định nguyên nhân" }
          thay:
            - "Xâm lấn"
            - "Sinh thiết mù, dưới siêu âm hoặc CT; nội soi cho quan sát trực tiếp"
      - name: "Khí máu, SpO2"
        cells:
          y:
            - { cls: td, t: "Có suy hô hấp? SaO2 giảm, PaCO2 tăng → chỉnh oxy theo đích*" }
          thay: "chưa nêu"
      - name: "D-dimer, CT mạch máu phổi"
        cells:
          y:
            - { cls: pb, t: "Có thuyên tắc phổi? Chọn theo xác suất Wells → xác định hoặc làm giảm khả năng (TCVĐ)" }
          thay: "chưa nêu"
```

## Phần 2: Nhận bệnh và theo dõi

### A. Rà soát chẩn đoán chuyển đến

1. Có đúng là tràn dịch màng phổi? → Bảng 1A
2. Có suy hô hấp, đẩy trung thất, mủ, máu, vỡ thực quản? → Bảng 1B
3. Dịch thấm, tiết hay thể đặc biệt, kết quả lấy trước hay sau lợi tiểu? → Bảng 2
4. Lượng dịch hiện tại so với lúc khởi phát? → Bảng 1C
5. Nguyên nhân đã có bằng chứng hay mới là giả định? → Bảng 4, Bảng 5
6. Đã loại trừ bệnh dễ nhầm? → Bảng 3
7. Bệnh đồng mắc và thuốc đang dùng? → Bảng 4

### B. Bảng 1: Rà soát bất thường khi nhận bệnh

```matrix
title: "Đáp ứng và biến chứng"
layout: { head: 92, min: 640 }
sections:
  - title: "Lâm sàng"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bt, label: "Bất thường cần bắt" }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Sinh hiệu, nước tiểu"
        cells:
          do:
            - "Hết sốt, mạch và nhịp thở ổn"
          bt:
            - "Tụt huyết áp, SpO2 giảm, thiểu niệu"
            - "Sốt kéo dài hoặc sốt lại"
          bc:
            - "Bệnh: nhiễm khuẩn chưa kiểm soát"
            - "Điều trị: giảm thể tích, tổn thương thận do lợi tiểu"
      - name: "Triệu chứng chính"
        cells:
          do:
            - "Bớt khó thở, bớt đau ngực"
          bt:
            - "Khó thở hoặc đau ngực tăng đột ngột"
          bc:
            - "Bệnh: dịch tái lập, thuyên tắc phổi"
            - "Điều trị: tràn khí, chảy máu sau thủ thuật*"
      - name: "Dấu khám"
        cells:
          do:
            - "Hội chứng ba giảm thu hẹp"
          bt:
            - "Ba giảm lan rộng, hoặc gõ vang mới"
          bc:
            - "Bệnh: dịch tăng, vách hóa"
            - "Điều trị: tràn khí màng phổi"
      - name: "Ống dẫn lưu"
        cells:
          do:
            - "Lượng dịch giảm dần, dịch trong hơn*"
          bt:
            - "Ra máu, mủ, khí mới"
            - "Ngừng ra đột ngột khi còn dịch"
          bc:
            - "Bệnh: vách hóa"
            - "Điều trị: tắc hoặc lệch ống*, viêm mô tế bào với ống đường hầm"
      - name: "Cơ quan khác"
        cells:
          do:
            - "Bớt phù, bớt báng, cân nặng giảm hợp lý"
          bt:
            - "Rối loạn tri giác, vàng da, tiêu chảy mới"
          bc:
            - "Bệnh: bệnh nền tim, gan tiến triển"
            - "Điều trị: rối loạn điện giải, độc gan, tiêu chảy do kháng sinh*"
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bt, label: "Bất thường cần bắt" }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Bạch cầu, hồng cầu"
        cells:
          do:
            - "Bạch cầu giảm dần, Hct ổn định*"
          bt:
            - "Hct giảm, bạch cầu tăng lại*"
          bc:
            - "Bệnh: ổ nhiễm chưa dẫn lưu"
            - "Điều trị: chảy máu sau thủ thuật*"
  - title: "Đánh giá chức năng gan"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bt, label: "Bất thường cần bắt" }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "AST, ALT, bilirubin, albumin"
        cells:
          do:
            - "Ổn so với nền"
          bt:
            - "Men gan, bilirubin tăng*"
          bc:
            - "Bệnh: xơ gan mất bù"
            - "Điều trị: độc gan do thuốc kháng lao*"
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bt, label: "Bất thường cần bắt" }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Creatinin, natri, kali"
        cells:
          do:
            - "Creatinin, điện giải ổn"
          bt:
            - "Creatinin tăng, natri hoặc kali lệch"
          bc:
            - "Bệnh: suy tim, xơ gan ảnh hưởng thận*"
            - "Điều trị: lợi tiểu quá mức, mất dịch qua ống dẫn lưu ở xơ gan"
  - title: "Hình ảnh học"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bt, label: "Bất thường cần bắt" }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "X-quang, siêu âm"
        cells:
          do:
            - "Dịch giảm, phổi nở lại"
          bt:
            - "Tràn khí, dịch tăng nhanh"
            - "Vách hóa mới, phổi không nở"
          bc:
            - "Bệnh: mủ màng phổi, phổi nhốt, ác tính tái lập"
            - "Điều trị: tràn khí, phù phổi do nở lại*"
  - title: "Xét nghiệm"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bt, label: "Bất thường cần bắt" }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Dịch màng phổi chọc lại"
        cells:
          do:
            - "Vi khuẩn âm tính, glucose và pH cải thiện*"
          bt:
            - "Mủ, Gram hoặc cấy dương, pH < 7,2, glucose < 60 mg/dL, LDH > 1.000 U/L"
          bc:
            - "Bệnh: cận viêm có biến chứng, mủ"
            - "Điều trị: nhiễm khuẩn do chọc dịch nhiều lần"
```

### C. Bảng 2: Không đỡ và rà phác đồ

```matrix
title: "Không đỡ và rà phác đồ"
layout: { head: 92, min: 560 }
sections:
  - title: "1. Vì sao không đỡ"
    columns:
      - { id: goi, label: "Gợi ý" }
      - { id: viec, label: "Việc cần làm" }
    rows:
      - name: "Sai chẩn đoán"
        cells:
          goi:
            - "Diễn tiến không khớp nguyên nhân đã ghi"
          viec:
            - "Làm lại Bảng 3; cân nhắc nội soi lồng ngực"
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          goi:
            - "Dịch tái lập sau chọc"
          viec:
            - "Đánh giá lại suy tim, xơ gan, ung thư, lao"
      - name: "Biến chứng mới"
        cells:
          goi:
            - "Sốt lại, khó thở đột ngột, vách hóa"
          viec:
            - "Xử trí ngay tràn khí, chảy máu, mủ; nghĩ thuyên tắc phổi"
      - name: "Điều trị chưa đủ"
        cells:
          goi:
            - "Kháng sinh sai phổ, dẫn lưu kém"
          viec:
            - "Đổi kháng sinh theo cấy; sửa dẫn lưu; hội chẩn ngoại khi dẫn lưu thất bại"
  - title: "2. Rà phác đồ"
    columns:
      - { id: can, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          can:
            - "Cận viêm, mủ: kháng sinh tĩnh mạch, dẫn lưu"
            - "Lao: 2 tháng isoniazid, rifampin, pyrazinamid, ethambutol; 4 tháng rifampin, isoniazid ± ethambutol"
          sua:
            - "Có mủ, Gram hoặc cấy dương, pH < 7,2, glucose < 60, LDH > 1.000, vách hóa mà chưa dẫn lưu → đặt ống"
            - "Lao khác hướng dẫn Chương trình Chống lao → chỉnh theo chương trình"
      - name: "Thuốc chính"
        cells:
          can:
            - "Suy tim: lợi tiểu quai, cân mỗi ngày"
            - "Xơ gan: furosemid 40 mg và spironolacton 100 mg, tối đa 160 mg và 400 mg mỗi ngày"
            - "Nhiễm khuẩn: phủ cả kị khí; bệnh viện phủ thêm MRSA, Pseudomonas"
          sua:
            - "Giảm thể tích, creatinin tăng → giảm lợi tiểu"
            - "Đang dùng aminoglycosid → đổi thuốc"
            - "Macrolid không nghi tác nhân không điển hình → ngừng"
      - name: "Dịch, hỗ trợ cơ quan"
        cells:
          can:
            - "Oxy đích SaO2 94-98%, hoặc 88-92% nếu nguy cơ tăng CO2"
            - "Suy tim khó thở nhiều: chọc tháo 500-1.000 mL thường cải thiện"
          sua:
            - "Ngoài đích → chỉnh oxy"
            - "Ác tính, mỗi lần tháo quá 1,5 L → giảm thể tích tháo"
      - name: "Thuốc nền, tương tác"
        cells:
          can:
            - "Thuốc gây tràn dịch: methotrexat, nitrofurantoin..."
            - "Kháng đông, tương tác của rifampin*"
          sua:
            - "Nghi do thuốc → ngừng hoặc thay"
            - "Sắp làm thủ thuật khi đang dùng kháng đông → xử trí trước*"
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          can:
            - "Ngày chọc, dẫn lưu; kết quả cấy, mô học còn chờ"
            - "Ống nhỏ dẫn lưu mủ: bơm rửa 4 lần/ngày"
          sua:
            - "Xơ gan đang có ống dẫn lưu → xem xét rút, ưu tiên chọc tháo dịch báng"
            - "Sau đặt hoặc rút ống chưa chụp X-quang → chụp"
            - "Phổi nhốt mà định làm xơ hóa → chuyển sang ống dẫn lưu đường hầm"
      - name: "Mốc, người quyết định"
        cells:
          can:
            - "Suy tim: đáp ứng sau vài ngày đến vài tuần"
            - "Lao: thường hết sốt sau 2 tuần, hết dịch sau khoảng 6 tuần; có thể tới 2 và 4 tháng"
          sua:
            - "Quá mốc chưa cải thiện → quay lại mục 1, báo bác sĩ điều trị chính"
```

### D. Ngoài bảng

- **Nguồn:** giáo trình Chẩn đoán Bài 7 và Bài 9, giáo trình Điều trị Bài 18, TCVĐ Bài 3.
- **Cập nhật cho bảng trước:** Điều trị Bài 18 xác nhận các ý trước đây mình đánh dấu `*`: pH < 7,2, mủ hoặc vi khuẩn dương tính, và chỉ định dẫn lưu. Bài này thêm hai tiêu chuẩn là LDH > 1.000 U/L và vách hóa.
- **Thời điểm chọc trong cận viêm:** Bài 9 ghi chọc trong 24 giờ, còn Bài 18 có câu nói tháo dịch khi không cải thiện. Mình chọn chọc chẩn đoán sớm, rồi dẫn lưu theo tiêu chuẩn.
- **Lỗi nghi ngờ:** Bảng 18.1 ghi «phổi nhồi» ở cột dịch thấm, có thể là «phổi nhốt».
- **Cần kiểm chứng:** các mục có `*`, chủ yếu là theo dõi xét nghiệm máu, tác dụng phụ của thuốc và biến chứng thủ thuật.