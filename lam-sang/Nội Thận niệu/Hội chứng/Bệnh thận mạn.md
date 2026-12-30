Viết tắt dùng trong bảng: BTM (bệnh thận mạn), GFR (mức lọc cầu thận, mL/phút/1,73 m²), ACR (tỉ lệ albumin:creatinine niệu), TPTNT (tổng phân tích nước tiểu), ĐTĐ (đái tháo đường), THA (tăng huyết áp), AKI (tổn thương thận cấp).

```matrix
title: "Bảng 1. Xác định hội chứng và mức độ khẩn"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
layout: { head: 100, min: 660 }
note: "Tài liệu không nêu tỉ số khả dĩ. Dấu * là ý chưa có trong tài liệu, cần kiểm chứng."
sections:
  - title: "A. Tiêu chuẩn xác định và phân biệt ban đầu"
    columns:
      - { id: td, label: "Tiêu chuẩn xác định" }
      - { id: gt, label: "Giá trị chẩn đoán cao" }
      - { id: pb, label: "Phân biệt ban đầu" }
    rows:
      - name: "Giảm chức năng"
        cells:
          td:
            - { k: CLS, t: "GFR < 60 kéo dài > 3 tháng (G3a–G5), đơn độc đã đủ chẩn đoán" }
          gt:
            - { k: CLS, t: "Kết quả cũ cho thấy GFR giảm kéo dài trên 3 tháng" }
          pb:
            - { t: "AKI (khởi phát trong 7 ngày)" }
            - { t: "Bệnh thận cấp (dưới 3 tháng)" }
      - name: "Tổn thương thận"
        sub: "ít nhất một, > 3 tháng"
        cells:
          td:
            - { k: CLS, t: "Albumin niệu ≥ 30 mg/24 giờ hoặc ACR ≥ 30 mg/g" }
            - { k: CLS, t: "Cặn lắng bất thường, rối loạn do ống thận, bất thường mô học hoặc hình ảnh học" }
            - { k: LS, t: "Tiền sử ghép thận" }
          gt:
            - { k: CLS, t: "Trụ hồng cầu: nguồn gốc cầu thận" }
            - { k: CLS, t: "Thận đa nang, sẹo vỏ thận, thận teo" }
          pb:
            - { t: "Tiểu đạm thoáng qua, chức năng hoặc tư thế" }
            - { t: "Tiểu máu do nhiễm khuẩn, sỏi, dây nhiễm kinh nguyệt" }
      - name: "Tính mạn"
        cells:
          td:
            - { t: "Thời gian > 3 tháng VÀ có ảnh hưởng đến sức khỏe" }
          gt:
            - { k: CLS, t: "Hai thận teo, phản âm dày, mất phân biệt vỏ tủy" }
          pb:
            - { t: "Thận không teo không loại trừ BTM (ĐTĐ, amyloidosis, HIV, thận đa nang)" }
  - title: "B. Tình trạng đe dọa tính mạng"
    columns:
      - { id: nd, label: "Nhận diện", dot: red }
      - { id: dh, label: "Định hướng tiếp theo" }
    rows:
      - name: "Tăng kali máu"
        cells:
          nd:
            - { k: LS, t: "Yếu cơ, dị cảm, rối loạn nhịp, mạch chậm" }
            - { k: CLS, t: "Kali huyết thanh tăng (tài liệu không nêu ngưỡng)" }
          dh:
            - { k: CLS, t: "Điện tâm đồ tại giường ngay" }
            - { t: "Xảy ra trước giai đoạn cuối: tìm ăn uống, tán huyết, nhiễm khuẩn, thuốc" }
      - name: "Quá tải thể tích, phù phổi cấp"
        cells:
          nd:
            - { k: LS, t: "Khó thở, ran ẩm, tĩnh mạch cổ nổi, tăng cân, SpO₂ giảm" }
          dh:
            - { k: CLS, t: "X-quang ngực, điện tâm đồ, siêu âm tim" }
            - { t: "Không đáp ứng điều trị nội: xét điều trị thay thế thận*" }
      - name: "Viêm màng ngoài tim, chèn ép tim"
        cells:
          nd:
            - { k: LS, t: "Đau ngực, tiếng cọ màng ngoài tim" }
            - { k: LS, t: "Tụt huyết áp, tĩnh mạch cổ nổi, tiếng tim mờ" }
          dh:
            - { k: CLS, t: "Siêu âm tim" }
            - { t: "Viêm màng ngoài tim do urea huyết cao là dấu hiệu cần lọc máu" }
      - name: "Hội chứng urea huyết cao"
        cells:
          nd:
            - { k: LS, t: "Lơ mơ, run vẩy, co giật, hôn mê" }
            - { k: LS, t: "Buồn nôn, nôn, xuất huyết tiêu hóa" }
          dh:
            - { t: "Loại trừ nguyên nhân thần kinh và tiêu hóa khác*" }
            - { t: "Đánh giá chỉ định điều trị thay thế thận" }
      - name: "Toan chuyển hóa nặng"
        cells:
          nd:
            - { k: LS, t: "Thở nhanh sâu kiểu Kussmaul" }
          dh:
            - { k: CLS, t: "Khí máu động mạch, khoảng trống anion" }
            - { t: "Tìm acid tăng thêm: ceton, lactate" }
      - name: "Suy giảm chức năng nhanh"
        cells:
          nd:
            - { k: CLS, t: "Creatinine tăng nhanh trong vài ngày đến vài tuần" }
            - { k: LS, t: "Thiểu niệu, tiểu máu" }
          dh:
            - { t: "Tìm yếu tố thúc đẩy có thể đảo ngược" }
            - { t: "Nghi viêm cầu thận tiến triển nhanh: huyết thanh học, sinh thiết sớm" }
  - title: "C. Trục phân loại"
    columns:
      - { id: cc, label: "Căn cứ" }
      - { id: muc, label: "Các mức" }
    rows:
      - name: "C: nguyên nhân"
        cells:
          cc:
            - { t: "Vị trí tổn thương" }
          muc:
            - { t: "Cầu thận, ống thận, mạch máu, nang và bẩm sinh" }
      - name: "G: mức lọc cầu thận"
        cells:
          cc:
            - { t: "GFR" }
          muc:
            - { t: "G1, G2, G3a, G3b, G4, G5" }
      - name: "A: albumin niệu"
        cells:
          cc:
            - { t: "ACR hoặc albumin niệu 24 giờ" }
          muc:
            - { t: "A1, A2, A3" }
      - name: "Tốc độ tiến triển"
        cells:
          cc:
            - { t: "Mức giảm GFR mỗi năm" }
          muc:
            - { t: "Mất nhanh khi giảm > 5 mL/phút/1,73 m²/năm" }
      - name: "Thuật ngữ"
        cells:
          cc:
            - { t: "Suy giảm chức năng không hồi phục" }
          muc:
            - { t: "Suy thận mạn: G3–G5" }
            - { t: "Giai đoạn cuối: G5" }
```

```matrix
title: "Bảng 2. Phân thể và tiêu chuẩn chẩn đoán"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
layout: { head: 100, min: 700 }
tabs:
  - label: "Giai đoạn G"
    sub: "quyết định mức độ khẩn"
    default: true
    caption: "Chung cho mọi giai đoạn: bất thường kéo dài > 3 tháng; bệnh nguyên không phụ thuộc giai đoạn G (xem tab Nguyên nhân). Số lần theo dõi ghi theo thứ tự A1/A2/A3."
    columns:
      - { id: g12, label: "G1–G2", sub: "GFR ≥ 60", dot: blue }
      - { id: g3, label: "G3a–G3b", sub: "30–59", dot: amber }
      - { id: g4, label: "G4", sub: "15–29", dot: red }
      - { id: g5, label: "G5", sub: "< 15", dot: red, highlight: true }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          g12:
            - { k: LS, t: "Không triệu chứng hoặc chỉ có biểu hiện của bệnh căn nguyên" }
          g3:
            - { k: LS, t: "Thường âm thầm, có THA" }
            - { k: CLS, t: "Phát hiện tình cờ creatinine tăng" }
          g4:
            - { k: LS, t: "Bắt đầu có biểu hiện urea huyết cao" }
            - { k: CLS, t: "Thiếu máu phổ biến" }
          g5:
            - { k: LS, t: "Hội chứng urea huyết cao rõ" }
            - { k: LS, t: "Phù, quá tải thể tích" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          g12:
            - { t: "Bắt buộc có dấu tổn thương thận" }
          g3:
            - { t: "Đủ chẩn đoán chỉ bằng GFR" }
          g4:
            - { t: "Nhiều biến chứng phối hợp: máu, xương khoáng, toan kiềm" }
          g5:
            - { t: "Tăng kali, viêm màng ngoài tim, bệnh não" }
            - { t: "Cần điều trị thay thế thận khi có chỉ định" }
      - name: "Tiêu chuẩn và ngưỡng"
        sub: "KDIGO 2012"
        group: "Chẩn đoán xác định"
        cells:
          g12:
            - { k: CLS, t: "G1: GFR ≥ 90; G2: 60–89" }
            - { k: CLS, t: "Kèm ít nhất một dấu tổn thương thận > 3 tháng" }
          g3:
            - { k: CLS, t: "G3a: 45–59, giảm nhẹ đến trung bình, > 3 tháng" }
            - { k: CLS, t: "G3b: 30–44, giảm trung bình đến nặng, > 3 tháng" }
          g4:
            - { k: CLS, t: "GFR 15–29, giảm nặng, > 3 tháng" }
          g5:
            - { k: CLS, t: "GFR < 15, suy thận, > 3 tháng" }
      - name: "Phân tầng theo dõi"
        sub: "lần/năm"
        group: "Chẩn đoán xác định"
        cells:
          g12:
            - { t: "1/1/2 (A1 chỉ tính khi đã là BTM)" }
          g3:
            - { t: "G3a: 1/2/3" }
            - { t: "G3b: 2/3/3" }
          g4:
            - { t: "3/3/4 trở lên" }
          g5:
            - { t: "4 trở lên với mọi mức A" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          g12:
            - { t: "GFR 60–89 không có dấu tổn thương thận thì chưa phải BTM" }
          g3:
            - { t: "Khối cơ bất thường làm sai eGFR theo creatinine: dùng cystatin C" }
            - { t: "AKI chồng lên làm xếp giai đoạn nặng hơn thực" }
          g4:
            - { t: "Thiếu máu có thể do thiếu sắt, xuất huyết, thiếu B12 hoặc folate" }
          g5:
            - { t: "Chưa xếp G5 khi còn yếu tố cấp có thể đảo ngược*" }
  - label: "Albumin niệu A"
    sub: "tiên lượng"
    caption: "Chung: ACR là phép đo phân loại; phân loại A luôn ghi kèm G. Tài liệu chỉ nêu ngưỡng theo albumin."
    layout: { min: 600 }
    columns:
      - { id: a1, label: "A1", sub: "bình thường đến tăng nhẹ", dot: blue }
      - { id: a2, label: "A2", sub: "tăng trung bình", dot: amber }
      - { id: a3, label: "A3", sub: "tăng nặng", dot: red, highlight: true }
    rows:
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          a1:
            - { k: LS, t: "Không có biểu hiện do albumin niệu" }
          a2:
            - { k: CLS, t: "Chỉ phát hiện bằng định lượng" }
          a3:
            - { k: LS, t: "Có thể tiểu bọt, phù" }
            - { k: CLS, t: "Có thể đạt ngưỡng thận hư ≥ 3,5 g/24 giờ" }
      - name: "Tiêu chuẩn và ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          a1:
            - { k: CLS, t: "Albumin niệu < 30 mg/24 giờ" }
            - { k: CLS, t: "ACR < 30 mg/g (< 3 mg/mmol)" }
          a2:
            - { k: CLS, t: "Albumin niệu 30–300 mg/24 giờ" }
            - { k: CLS, t: "ACR 30–300 mg/g (3–30 mg/mmol)" }
          a3:
            - { k: CLS, t: "Albumin niệu > 300 mg/24 giờ" }
            - { k: CLS, t: "ACR > 300 mg/g (> 30 mg/mmol)" }
            - { k: CLS, t: "Tương đương protein/creatinine niệu > 500 mg/g*" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          a1:
            - { t: "Bệnh ống thận, mạch máu, thận đa nang*" }
            - { t: "[bổ sung từ Bệnh học]" }
          a2:
            - { t: "Bệnh thận do ĐTĐ giai đoạn sớm, tổn thương thận do THA" }
            - { t: "[bổ sung từ Bệnh học]" }
          a3:
            - { t: "Bệnh cầu thận, bệnh thận do ĐTĐ toàn phát" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          a1:
            - { t: "A1 không loại trừ BTM, kể cả bệnh thận do ĐTĐ" }
            - { t: "Chuỗi nhẹ niệu không phản ánh qua albumin" }
          a2:
            - { t: "Sốt, gắng sức, nhiễm khuẩn tiểu gây tăng thoáng qua*" }
            - { t: "Cần đo lặp lại để xác nhận kéo dài" }
          a3:
            - { t: "Tiểu máu đại thể lượng nhiều cũng gây tiểu đạm (TCVĐ)" }
  - label: "Nguyên nhân C"
    sub: "vị trí tổn thương"
    caption: "Chung: mọi nhóm đều cần TPTNT, creatinine và siêu âm thận. Bệnh thận ghép không lập cột."
    layout: { min: 760 }
    columns:
      - { id: cau, label: "Cầu thận", dot: amber, highlight: true }
      - { id: ong, label: "Ống thận, mô kẽ", dot: blue }
      - { id: mach, label: "Mạch máu", dot: amber }
      - { id: nang, label: "Nang, bẩm sinh", dot: blue }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          cau:
            - { k: LS, t: "Phù, THA, tiểu bọt, tiểu máu" }
          ong:
            - { k: LS, t: "Tiểu nhiều, tiểu đêm" }
            - { k: CLS, t: "Rối loạn điện giải, toan kiềm" }
          mach:
            - { k: LS, t: "THA khó kiểm soát, bệnh xơ vữa kèm theo" }
          nang:
            - { k: LS, t: "Đau hông lưng, tiểu máu, tiền căn gia đình" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          cau:
            - { k: CLS, t: "Hồng cầu biến dạng, trụ hồng cầu" }
            - { k: CLS, t: "Tiểu đạm nhiều, chủ yếu albumin" }
          ong:
            - { k: CLS, t: "Tiểu đạm thường < 2 g/ngày, trọng lượng phân tử thấp" }
            - { k: CLS, t: "Bạch cầu niệu, trụ bạch cầu" }
          mach:
            - { k: LS, t: "Âm thổi động mạch thận" }
            - { k: CLS, t: "Hai thận chênh > 1,5–2 cm gợi ý hẹp một bên (TCVĐ)" }
          nang:
            - { k: CLS, t: "Thận to, nhiều nang" }
            - { k: LS, t: "Ngoài thận: nang gan, phình mạch não" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          cau:
            - { k: CLS, t: "Soi cặn lắng, định lượng protein niệu" }
            - { k: CLS, t: "Huyết thanh học theo hướng nghi ngờ" }
          ong:
            - { k: CLS, t: "Điện giải, khí máu, cấy nước tiểu" }
          mach:
            - { k: CLS, t: "Siêu âm Doppler động mạch thận" }
          nang:
            - { k: CLS, t: "Siêu âm bụng" }
      - name: "Tiêu chuẩn chẩn đoán"
        group: "Chẩn đoán xác định"
        cells:
          cau:
            - { k: CLS, t: "Sinh thiết thận khi cần xác định tổn thương" }
            - { t: "Bệnh thận do ĐTĐ: chủ yếu dựa lâm sàng" }
          ong:
            - { k: CLS, t: "Bằng chứng rối loạn ống thận hoặc mô học, > 3 tháng" }
          mach:
            - { k: CLS, t: "Hình ảnh mạch máu hoặc mô học phù hợp" }
          nang:
            - { k: CLS, t: "Hình ảnh nhiều nang; xét nghiệm gene khi cần" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          cau:
            - { t: "ĐTĐ, tự miễn, nhiễm khuẩn, bướu và amyloidosis" }
            - { t: "[bổ sung từ Bệnh học]" }
          ong:
            - { t: "Nhiễm khuẩn, sỏi, tắc nghẽn, thuốc, chì, urat, sarcoidosis" }
            - { t: "[bổ sung từ Bệnh học]" }
          mach:
            - { t: "Xơ vữa, THA, viêm mạch, huyết khối vi mạch, xơ cứng hệ thống" }
            - { t: "[bổ sung từ Bệnh học]" }
          nang:
            - { t: "Thận đa nang, loạn sản thận" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          cau:
            - { t: "10–15% người ĐTĐ có tổn thương thận do nguyên nhân khác" }
          ong:
            - { t: "Tắc nghẽn có thể không triệu chứng" }
          mach:
            - { t: "THA vừa là nguyên nhân vừa là hậu quả của BTM" }
          nang:
            - { t: "Khoảng 5% thận đa nang không có tiền căn gia đình" }
            - { t: "Nang đơn thuần theo tuổi không phải thận đa nang*" }
```

**Bảng 3. Chẩn đoán phân biệt**

```matrix
title: "3.1. BTM và tổn thương hoặc bệnh thận cấp"
filters: [display]
columnStyle: box
layout: { head: 92, min: 520 }
columns:
  - { id: man, label: "Bệnh thận mạn" }
  - { id: cap, label: "AKI hoặc bệnh thận cấp" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      man:
        - { t: "GFR < 60 hoặc ít nhất một dấu tổn thương thận, > 3 tháng, ảnh hưởng sức khỏe" }
      cap:
        - { t: "AKI, ít nhất một: creatinine tăng ≥ 0,3 mg/dL trong 48 giờ; tăng ≥ 1,5 lần nền trong 7 ngày; nước tiểu < 0,5 mL/kg/giờ trên 6 giờ" }
        - { t: "Bệnh thận cấp, dưới 3 tháng, ít nhất một: GFR < 60; GFR giảm ≥ 35%; creatinine tăng ≥ 50% so nền; tổn thương cấu trúc" }
  - name: "Đặc điểm gợi ý"
    cells:
      man:
        - { t: "Kết quả cũ bất thường trên 3 tháng" }
        - { t: "Thận teo (< 8 cm, TCVĐ), phản âm dày, mất phân biệt vỏ tủy" }
      cap:
        - { t: "Yếu tố khởi phát gần đây: giảm thể tích, nhiễm khuẩn, thuốc độc thận, tắc nghẽn" }
        - { t: "Thiếu máu, tăng phospho, giảm calci gặp ở cả hai: không phân biệt được" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      man:
        - { t: "Bất thường hồi phục hoàn toàn trong vòng 3 tháng" }
        - { t: "Thận không teo KHÔNG đủ để loại trừ" }
      cap:
        - { t: "Chức năng ổn định nhiều tháng, không đạt tiêu chuẩn thay đổi cấp" }
        - { t: "Đã có BTM KHÔNG loại trừ AKI chồng lên" }
```

```matrix
title: "3.2. Tiến triển của BTM và AKI trên nền BTM"
filters: [display]
columnStyle: box
layout: { head: 92, min: 520 }
columns:
  - { id: tt, label: "Tiến triển tự nhiên" }
  - { id: dc, label: "AKI trên nền BTM" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      tt:
        - { t: "GFR giảm dần qua nhiều lần đo, không đạt tiêu chuẩn AKI" }
        - { t: "Gọi là mất nhanh khi giảm > 5 mL/phút/1,73 m²/năm" }
      dc:
        - { t: "Đạt tiêu chuẩn AKI so với creatinine nền của người bệnh" }
  - name: "Đặc điểm gợi ý"
    cells:
      tt:
        - { t: "Tiểu protein, THA, tăng đường huyết, giảm albumin máu, hút thuốc lá kéo dài" }
      dc:
        - { t: "Mất dịch, mất máu, suy tim sung huyết, HA tăng hoặc hạ" }
        - { t: "Nhiễm khuẩn, tắc nghẽn, NSAIDs, kháng sinh độc thận, thuốc cản quang, tắc hoặc hẹp mạch thận" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      tt:
        - { t: "Chưa kết luận khi chưa tầm soát đủ yếu tố thúc đẩy cấp" }
      dc:
        - { t: "Không hồi phục sau xử trí KHÔNG loại trừ được*" }
```

```matrix
title: "3.3. Trên người ĐTĐ: bệnh thận do ĐTĐ và bệnh thận khác"
filters: [display]
columnStyle: box
layout: { head: 92, min: 520 }
columns:
  - { id: dkd, label: "Bệnh thận do ĐTĐ" }
  - { id: khac, label: "Bệnh thận do nguyên nhân khác" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      dkd:
        - { t: "ACR ≥ 30 mg/g và/hoặc GFR < 60, mạn tính, do tăng đường huyết kéo dài" }
        - { t: "Chủ yếu chẩn đoán lâm sàng sau khi loại trừ bệnh khác; hiếm cần sinh thiết" }
      khac:
        - { t: "Bằng chứng đặc hiệu: huyết thanh học, hình ảnh học, sinh thiết thận" }
  - name: "Đặc điểm gợi ý"
    cells:
      dkd:
        - { t: "ĐTĐ lâu, kiểm soát kém, tiểu đạm không kèm tiểu máu" }
        - { t: "Có bệnh võng mạc hoặc thần kinh ngoại biên; thận bình thường hoặc lớn" }
      khac:
        - { t: "Chỉ định sinh thiết (ít nhất một): tiểu đạm ngưỡng thận hư hoặc suy thận mà không có bệnh võng mạc; hoặc khi mắc ĐTĐ dưới 5 năm" }
        - { t: "Hoặc: tiểu đạm ngưỡng thận hư dù chức năng thận bình thường; tiểu máu vi thể không giải thích được; AKI; chức năng đang ổn định mà giảm nhanh" }
        - { t: "Acanthocyte trong cặn lắng" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      dkd:
        - { t: "Không có albumin niệu KHÔNG đủ để loại trừ" }
      khac:
        - { t: "Đã có ĐTĐ KHÔNG loại trừ được bệnh thận khác đi kèm" }
```

```matrix
title: "Bảng 4. Trình tự chẩn đoán và kết luận"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
layout: { head: 104, min: 680 }
note: "Mẫu câu: Bệnh thận mạn G_ A_, do (hoặc nghĩ do) _, tiến triển _; AKI trên nền BTM do _ (nếu có); biến chứng _; bệnh đồng mắc _. Ví dụ: Bệnh thận mạn G3b A3 nghĩ do THA; biến chứng thiếu máu; đồng mắc suy tim NYHA II, bệnh tim thiếu máu cục bộ. Dấu * là ý cần kiểm chứng."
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
            - { k: CLS, t: "Creatinine và eGFR, ACR, TPTNT, cặn lắng, siêu âm" }
          cc:
            - { t: "GFR < 60 hoặc ít nhất một dấu tổn thương thận" }
          ghi:
            - { t: "Bệnh thận mạn" }
      - name: "2. Diễn tiến"
        cells:
          pt:
            - { k: LS, t: "Hồ sơ cũ" }
            - { k: CLS, t: "Đo lặp lại, siêu âm thận" }
          cc:
            - { t: "Kéo dài > 3 tháng" }
            - { t: "Không suy ra tính mạn từ một trị số đơn độc*" }
          ghi:
            - { t: "Tiến triển nhanh hay không" }
      - name: "3. Phân thể C"
        cells:
          pt:
            - { k: LS, t: "Bệnh sử, tiền căn gia đình" }
            - { k: CLS, t: "Cặn lắng, mức tiểu đạm, hình ảnh" }
          cc:
            - { t: "Vị trí tổn thương nổi bật" }
          ghi:
            - { t: "Nhóm cầu thận, ống thận, mạch máu hoặc nang" }
      - name: "4. Mức độ"
        cells:
          pt:
            - { k: CLS, t: "eGFR khi chức năng ổn định (MDRD hoặc CKD-EPI), ACR" }
            - { k: CLS, t: "Cystatin C khi creatinine kém tin cậy" }
            - { k: CLS, t: "Ưu tiên CKD-EPI không hệ số chủng tộc; KFRE ước tính nguy cơ suy thận*" }
          cc:
            - { t: "Ngưỡng G và A ở Bảng 2" }
          ghi:
            - { t: "G_ A_" }
      - name: "5. Bệnh nguyên"
        cells:
          pt:
            - { t: "Cận lâm sàng theo hướng ở mục B" }
          cc:
            - { t: "Bằng chứng đặc hiệu và đã loại trừ nguyên nhân khác" }
          ghi:
            - { t: "'do' khi đã xác định, 'nghĩ do' khi chưa" }
      - name: "6. Yếu tố thúc đẩy"
        cells:
          pt:
            - { k: LS, t: "Thể tích, huyết áp, nhiễm khuẩn, rà soát thuốc" }
            - { k: CLS, t: "Siêu âm tìm tắc nghẽn" }
          cc:
            - { t: "Đạt tiêu chuẩn AKI so với nền" }
          ghi:
            - { t: "AKI trên nền BTM do _" }
      - name: "7. Bệnh đồng mắc"
        cells:
          pt:
            - { k: LS, t: "Tiền căn, thuốc đang dùng" }
            - { k: CLS, t: "Đường huyết, HbA1c, lipid máu, điện tâm đồ, siêu âm tim" }
          cc:
            - { t: "ĐTĐ, THA, bệnh tim mạch, rối loạn lipid máu" }
          ghi:
            - { t: "Tên bệnh và mức độ" }
      - name: "8. Biến chứng"
        cells:
          pt:
            - { k: CLS, t: "Công thức máu, sắt, ferritin" }
            - { k: CLS, t: "Điện giải, khí máu, calci, phospho, PTH" }
          cc:
            - { t: "Phù hợp giai đoạn G và đã loại trừ nguyên nhân khác" }
            - { t: "Thiếu máu: Hb < 130 g/L (nam), < 120 g/L (nữ)*" }
          ghi:
            - { t: "Thiếu máu, rối loạn khoáng xương, toan, tăng kali, tim mạch" }
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: xn, label: "Cận lâm sàng" }
      - { id: kq, label: "Kết quả định hướng" }
    rows:
      - name: "ĐTĐ"
        cells:
          xn:
            - { k: CLS, t: "Đường huyết, HbA1c, soi đáy mắt, ACR" }
          kq:
            - { t: "Bệnh võng mạc, tiểu đạm không kèm tiểu máu" }
      - name: "Tự miễn, viêm mạch"
        cells:
          xn:
            - { k: CLS, t: "ANA, anti-dsDNA, C3, C4, ANCA, anti-GBM" }
          kq:
            - { t: "C3 và C4 giảm kèm tự kháng thể: nghĩ viêm thận lupus" }
      - name: "Nhiễm khuẩn"
        cells:
          xn:
            - { k: CLS, t: "HBsAg, anti-HCV, anti-HIV, ASO, cấy máu" }
          kq:
            - { t: "C3 giảm, C4 bình thường sau nhiễm liên cầu: viêm cầu thận hậu nhiễm" }
      - name: "Protein đơn dòng"
        cells:
          xn:
            - { k: CLS, t: "Điện di miễn dịch máu và nước tiểu, chuỗi nhẹ tự do" }
          kq:
            - { t: "Que nhúng âm tính nhưng định lượng protein cao" }
      - name: "Ống thận, mô kẽ"
        cells:
          xn:
            - { k: CLS, t: "Điện giải, khí máu, TPTNT, cấy nước tiểu" }
          kq:
            - { t: "Toan hóa ống thận, glucose niệu khi đường huyết bình thường, bạch cầu niệu" }
      - name: "Tắc nghẽn"
        cells:
          xn:
            - { k: CLS, t: "Siêu âm, KUB, CT khi cần" }
          kq:
            - { t: "Thận ứ nước, sỏi, nước tiểu tồn lưu" }
      - name: "Mạch máu"
        cells:
          xn:
            - { k: CLS, t: "Siêu âm Doppler, chụp mạch thận (cân nhắc thuốc cản quang)" }
          kq:
            - { t: "Hẹp động mạch thận, hai thận không cân xứng" }
      - name: "Di truyền"
        cells:
          xn:
            - { k: CLS, t: "Siêu âm, khảo sát gia đình, xét nghiệm gene" }
          kq:
            - { t: "Thận đa nang; hội chứng Alport kèm giảm thính lực, thị lực" }
      - name: "Chưa rõ nguyên nhân"
        cells:
          xn:
            - { k: CLS, t: "Sinh thiết thận" }
          kq:
            - { t: "Cân nhắc nguy cơ và lợi ích, nhất là khi thận đã teo*" }
```

### Ghi chú

**Nguồn đối chiếu**

- Giáo trình Tiếp cận chẩn đoán: Bài 18; Bài 14 (mục 2.4, 2.10, Bảng 14.6, Hình 14.5); Bài 16 (mục 2, 3, 5.1); Bài 17 (định nghĩa, Bảng 17.1, biến chứng).
- TCVĐ: Bài 11 (siêu âm thận).
- Giáo trình dựa trên KDIGO 2012, trong khi KDIGO 2024 đã cập nhật bản này. Định nghĩa vẫn là bất thường cấu trúc hoặc chức năng thận trên 3 tháng, có ảnh hưởng sức khỏe.

**Điểm cần đối chiếu trong tài liệu**

- Bài 18, mục 1.1 ghi «đái tháo đường do thận» trong nhóm rối loạn ống thận. Tôi hiểu là đái tháo nhạt do thận.
- Ngưỡng albumin niệu: Bài 18 ghi ≥ 30, Bài 14 ghi > 30. Tôi chọn ≥ 30 vì khớp với khoảng A2.
- Bài 18, câu 7: đáp án «không mất chức năng thận nhanh» không khớp dữ kiện. GFR giảm từ 50 xuống 43,9 trong khoảng 4 tháng, nếu ngoại suy thì vượt 5 mL/phút/năm. Cần loại trừ AKI và đo thêm trước khi kết luận.
- Bài 18, mục 4.3.3 có tiêu đề về tiểu cầu nhưng nội dung nói về bạch cầu và nhiễm khuẩn.
- Bài 18, mục 4.3.2 ghi «thời gian máu đông», nhiều khả năng là thời gian máu chảy kéo dài.

**Danh mục cần kiểm chứng**

- Bảng 1 – B: điều trị thay thế thận khi quá tải không đáp ứng; loại trừ nguyên nhân khác của triệu chứng urea huyết.
- Bảng 2 – G – Yếu tố gây nhiễu: chưa xếp G5 khi còn yếu tố cấp.
- Bảng 2 – A – Ngưỡng: protein/creatinine > 500 mg/g.
- Bảng 2 – A – Bệnh nguyên (A1) và Yếu tố gây nhiễu (A2).
- Bảng 2 – C – Yếu tố gây nhiễu: nang đơn thuần.
- Bảng 3.2: AKI không hồi phục.
- Bảng 4 – A: tính mạn từ một trị số; CKD-EPI không hệ số chủng tộc và KFRE; ngưỡng Hb.
- Bảng 4 – B: sinh thiết khi thận teo.

**Thể không lập cột:** G1 gộp với G2, G3a gộp với G3b (ngưỡng vẫn ghi riêng); bệnh thận ghép.

**Bước tiếp theo:** có thể làm tiếp ma trận tổn thương thận cấp (Bài 17) để ôn song song với Bảng 3.1.
