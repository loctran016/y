## Khung tiếp cận bệnh nhân đã mổ tiêu hóa

1. **Ghi nhận chính xác cuộc mổ trước:** mổ gì, bệnh gì, mổ mở hay nội soi, cắt và nối gì, có mảnh ghép hay dẫn lưu không, đã mổ bao lâu.
2. **Khoanh vùng theo mốc sau mổ:** sớm (hậu phẫu) hay muộn (tháng, năm).
3. **Loại trừ cờ đỏ trước:** chảy máu, huyết động không ổn, viêm phúc mạc, nhiễm khuẩn nặng. Với tắc ruột, tìm dấu thắt nghẹt (đau liên tục dữ dội, ấn đau hoặc phản ứng thành bụng, sốt cao, tụt huyết áp). Đã cắt lách thì nghĩ đến OPSI.
4. **An toàn cận lâm sàng:**
   - Nghi thủng thì không dùng barýt.
   - CLVT cản quang cần cân nhắc khi suy thận, dị ứng thuốc, có thai.
   - ERCP và PTC chống chỉ định khi rối loạn đông máu.
   - MRCP cần kiểm tra kim loại trong người.

**Trục 1, cách cuộc mổ bao lâu,** giúp định hướng nguyên nhân (lỗi đường khâu và tụ dịch thường sớm; dính, hẹp, tái phát thường muộn). **Trục 2, cấp hay mạn,** giúp đánh giá độ khẩn. Bẫy cần nhớ là đợt cấp trên nền mạn: triệu chứng kéo dài hoặc tái diễn không loại trừ một biến cố đang cần xử trí khẩn.

Nguồn không đưa ra mốc chung phân biệt sớm và muộn. Việc xếp bệnh cảnh vào 4 ô dưới đây là cách tổ chức để tư duy, còn số liệu và mốc thời gian lấy từ giáo trình.

## Bản 1: Tổng quan 2 trục

```matrix
title: "Mốc sau mổ × diễn tiến"
cellStyle: fill
note: "Khung thời gian là mốc của từng bệnh cảnh trong nguồn, không phải ngưỡng chung"
layout: { head: 110, min: 760 }
columns:
  - { id: tg, label: "Khung thời gian theo nguồn" }
  - { id: bc, label: "Bệnh cảnh đại diện" }
  - { id: mt, label: "Mục tiêu tiếp cận, xử trí" }
rows:
  - name: "① Sớm + Cấp"
    group: "Sớm (hậu phẫu)"
    dot: red
    cells:
      tg:
        - "< 24 giờ: chảy máu sau cắt khối tá tụy"
        - "24–72 giờ: viêm tinh hoàn thiếu máu sau mổ thoát vị"
        - "Từ ngày 3: rò tụy, rò mật, rò dưỡng trấp"
        - "Tuần 1–2: chảy máu muộn sau cắt khối tá tụy"
      bc:
        - "Chảy máu trong ổ bụng, chảy máu miệng nối"
        - "Xì mỏm ruột thừa sớm, rò đường khâu hoặc miệng nối, viêm phúc mạc"
        - "Rò tụy độ C"
        - "Hội chứng khoang bụng sau mổ gan"
      mt:
        - "Đánh giá huyết động và nguồn chảy máu"
        - "Nội soi khi chảy máu miệng nối dạ dày"
        - "Xì mỏm ruột thừa gây viêm phúc mạc: mổ lại"
        - "Chảy máu sau cắt ruột thừa: đa số phải mổ lại"
  - name: "② Sớm + Bán cấp, kéo dài"
    group: "Sớm (hậu phẫu)"
    dot: amber
    cells:
      tg:
        - "Liệt ruột: 1–3 ngày, người già 4–5 ngày"
        - "Chậm tống xuất: còn lưu thông mũi dạ dày > 10 ngày"
        - "Ứ đọng dạ dày: thường hồi phục sau 3–6 tuần"
        - "Tụ thanh dịch: thường hấp thu trong 8 tuần"
      bc:
        - "Liệt ruột, tắc ruột sớm"
        - "Áp xe tồn lưu, nhiễm khuẩn vết mổ"
        - "Chậm tống xuất, ứ đọng dạ dày"
        - "Rò tụy độ A, B"
      mt:
        - "Phân biệt liệt ruột với tắc ruột sớm do dính"
        - "Tìm áp xe tồn lưu khi tắc ruột sớm"
        - "Loại trừ tắc cơ học trước khi kết luận ứ đọng"
        - "Điều trị nội, dinh dưỡng, dẫn lưu; thất bại mới can thiệp"
  - name: "③ Muộn + Cấp, cấp trên nền mạn"
    group: "Muộn"
    dot: red
    cells:
      tg:
        - "Tắc ruột do dính: nhiều tháng, nhiều năm"
        - "OPSI: suốt đời, nguy cơ cao nhất 2 năm đầu"
      bc:
        - "Tắc ruột do dính, dây thắt, thoát vị nội"
        - "Nhiễm khuẩn nặng sau cắt lách"
        - "Viêm đường mật trên nền sỏi sót, sỏi tái phát, hẹp đường mật"
      mt:
        - "Loại trừ thắt nghẹt; nghi ngờ thì hồi sức và mổ khẩn"
        - "Tắc do dính đơn thuần: theo dõi nội khoa 48–72 giờ"
        - "Viêm đường mật: kháng sinh, hồi sức, dẫn lưu theo độ nặng"
  - name: "④ Muộn + Mạn, tái diễn"
    group: "Muộn"
    dot: blue
    cells:
      tg:
        - "Teo tinh hoàn: vài tháng đến khoảng 12 tháng"
        - "Ung thư tái phát: theo dõi nhiều năm"
        - "Ung thư dạ dày: nguy cơ tăng khi mổ dạ dày > 10 năm"
      bc:
        - "Sỏi mật tái phát, hẹp đường mật"
        - "Thoát vị tái phát, đau tê mạn, rò hậu môn tái phát"
        - "Ung thư tái phát, ung thư mỏm dạ dày"
        - "Đái tháo đường sau cắt tụy"
      mt:
        - "Xác định tái phát hay còn sót từ lần mổ trước"
        - "Theo dõi định kỳ sau mổ ung thư"
        - "Mổ lại thoát vị: đi ngả khác lần trước"
```

## Bản 2: Tra cứu theo nhóm phẫu thuật

```matrix
title: "Biến chứng và bệnh lý theo tiền căn mổ"
courseLabels: { a: "Cấp", c: "Mạn / tái diễn", n: "Nguồn chưa nêu cấp/mạn" }
note: "«chưa nêu» nghĩa là giáo trình không đề cập, không có nghĩa là không có"
layout: { head: 130, min: 1150 }
tabs:
  - label: "Ổ bụng & thành bụng"
    sub: "Biến chứng chung, lỗ trocar, thoát vị"
    default: true
    columns:
      - { id: pt, label: "Phẫu thuật trước đó" }
      - { id: moc, label: "Mốc | Diễn tiến" }
      - { id: sb, label: "Chẩn đoán sơ bộ" }
      - { id: pb, label: "Phân biệt" }
      - { id: cls, label: "CLS & đặc điểm chính" }
    rows:
      - name: "Liệt ruột sau mổ"
        course: n
        cells:
          pt:
            - "Mổ bụng nói chung"
            - "Yếu tố: tuổi, vị trí và cách mổ, tình trạng bụng, vận động sau mổ"
          moc:
            - "Sớm: 1–3 ngày, người già 4–5 ngày"
          sb:
            - "Liệt ruột sau mổ"
          pb:
            - "Tắc ruột sớm do dính"
          cls:
            - { k: LS, t: "Trướng lan tỏa, không trung tiện, đau và nôn ít rõ, âm ruột yếu hoặc mất" }
            - { k: CLS, t: "XQ: hơi lan cả dạ dày, ruột non, đại tràng" }
            - { k: CLS, t: "XQ không phân định được thì chụp CLVT" }
      - name: "Tắc ruột sớm sau mổ"
        course: n
        cells:
          pt:
            - "Cắt ruột thừa, mổ bụng có ổ nhiễm"
            - "Yếu tố: không làm sạch xoang phúc mạc"
          moc:
            - "Sớm, trong kỳ hậu phẫu"
          sb:
            - "Tắc ruột sớm, thường là biểu hiện của áp xe tồn lưu"
          pb:
            - "Liệt ruột sau mổ"
          cls:
            - { k: CLS, t: "CLVT khi XQ không giúp chẩn đoán" }
            - "Nội khoa không hiệu quả thì mổ"
      - name: "Tắc ruột do dính, dây thắt"
        course: n
        cells:
          pt:
            - "Mọi cuộc mổ bụng"
            - "Nguy cơ nhập viện vì dính 4%, mổ lại 2%"
          moc:
            - "Sớm hoặc muộn nhiều tháng, nhiều năm"
          sb:
            - "Tắc ruột cơ học do dính; dây thắt gây thắt nghẹt"
          pb:
            - "Liệt ruột, giả tắc đại tràng"
            - "Thủng dạ dày, viêm tụy cấp"
            - "Nhồi máu mạc treo, viêm phúc mạc"
          cls:
            - { k: LS, t: "Đau quặn, nôn, trướng, bí trung đại tiện, sẹo mổ cũ" }
            - { k: CLS, t: "XQ đứng: quai dãn, mức nước hơi; chẩn đoán nguyên nhân < 10%" }
            - { k: CLS, t: "CLVT: vùng chuyển tiếp, dấu thắt nghẹt" }
            - { k: CLS, t: "Cản quang tan trong nước tới đại tràng trong 24 giờ: > 90% tự hết" }
      - name: "Thoát vị nội sau mổ"
        course: n
        cells:
          pt:
            - "Mổ tạo lỗ, khe: khe sau miệng nối vị tràng, khuyết mạc treo, mạc nối"
          moc: "chưa nêu"
          sb:
            - "Tắc ruột thắt nghẹt do thoát vị nội"
          pb:
            - "Tắc ruột do dính*"
          cls:
            - { k: CLS, t: "CLVT: quai ruột hình tia, mạch mạc treo hội tụ một điểm" }
            - "Nghi thắt nghẹt: hồi sức và mổ khẩn"
      - name: "Áp xe tồn lưu"
        course: n
        cells:
          pt:
            - "Cắt ruột thừa: nội soi 4,6%, mở 1%"
            - "Khâu thủng dạ dày tá tràng"
            - "Yếu tố: rửa bụng không sạch, cắt sót ruột thừa"
          moc:
            - "Hậu phẫu"
          sb:
            - "Áp xe tồn lưu trong ổ bụng"
          pb: "chưa nêu"
          cls:
            - "Có thể biểu hiện bằng tắc ruột sớm"
      - name: "Nhiễm khuẩn vết mổ"
        course: n
        cells:
          pt:
            - "Hay gặp nhất sau cắt ruột thừa mổ mở (0,59%; nội soi 0,34%)"
            - "Mổ thoát vị, cắt khối tá tụy, khâu thủng"
          moc:
            - "Hậu phẫu; nhiễm mảnh ghép có thể sau vài tháng, vài năm"
          sb:
            - "Nhiễm khuẩn vết mổ"
          pb:
            - "Nhiễm khuẩn sâu, áp xe trong ổ bụng"
          cls:
            - { k: LS, t: "Sưng nóng đỏ đau, chảy mủ, đáp ứng viêm toàn thân" }
            - { k: CLS, t: "Cấy dịch, kháng sinh đồ" }
      - name: "Biến chứng lỗ trocar"
        course: n
        cells:
          pt:
            - "Mổ nội soi ổ bụng"
            - "Trocar hố chậu phải xuyên bó mạch thượng vị dưới"
          moc: "chưa nêu"
          sb:
            - "Thoát vị, chảy máu lỗ trocar, tụ máu thành bụng"
          pb:
            - "Thoát vị kiểu Richter có thể kẹt ruột"
          cls: "chưa nêu"
      - name: "Hơi tự do ổ bụng sau mổ"
        course: n
        dot: amber
        cells:
          pt:
            - "Mổ bụng, mổ nội soi"
          moc:
            - "Sớm; nguồn ghi CO2 thường hấp thu hết sau 1–2 ngày"
          sb:
            - "Bẫy hình ảnh: có thể chỉ là hơi tồn dư"
          pb:
            - "Thủng tạng rỗng"
          cls:
            - "Phải rất cẩn thận khi muốn loại trừ viêm phúc mạc do thủng"
            - "Đối chiếu lâm sàng, khám nhiều lần"
      - name: "Tụ thanh dịch, tràn dịch tinh mạc"
        course: n
        cells:
          pt:
            - "Mổ thoát vị bẹn, có hoặc không mảnh ghép"
          moc:
            - "Hậu phẫu; tụ dịch hấp thu trong 8 tuần"
          sb:
            - "Tụ thanh dịch (0–17%), tràn dịch tinh mạc (0,7%)"
          pb:
            - "Thoát vị tái phát*"
          cls: "chưa nêu"
      - name: "Viêm, teo tinh hoàn"
        course: n
        cells:
          pt:
            - "Mổ thoát vị bẹn, mổ mở nhiều hơn nội soi"
            - "Yếu tố: phẫu tích thừng tinh gây huyết khối tĩnh mạch"
          moc:
            - "Viêm: 24–72 giờ; teo: sau vài tháng"
          sb:
            - "Viêm tinh hoàn do thiếu máu, teo tinh hoàn"
          pb: "chưa nêu"
          cls:
            - { k: LS, t: "Sưng gấp 2–3 lần, đau, cứng, sốt nhẹ" }
      - name: "Thương tổn tạng, thần kinh"
        course: n
        cells:
          pt:
            - "Mổ thoát vị bẹn mở hoặc nội soi"
          moc:
            - "Đau, tê có thể kéo dài lâu"
          sb:
            - "Tổn thương ống dẫn tinh, bàng quang, ruột, thần kinh chậu bẹn, chậu hạ vị, sinh dục đùi"
          pb: "chưa nêu"
          cls:
            - { k: LS, t: "Bí tiểu, tiểu máu khi tổn thương bàng quang" }
            - "Đau tê kéo dài: khám kỹ, lấy stapler hoặc chỉ gây tổn thương"
      - name: "Thoát vị bẹn đùi tái phát"
        course: c
        cells:
          pt:
            - "Mổ thoát vị cùng bên; đặt mảnh ghép tái phát 0–3%"
            - "Yếu tố: phẫu tích không đủ, mảnh ghép nhỏ hoặc sai chỗ, nhiễm khuẩn, tụ dịch"
          moc:
            - "Thường trong năm đầu"
          sb:
            - "Thoát vị tái phát, kể cả khác loại cùng bên"
          pb:
            - "Tụ dịch, u vùng bẹn, hạch*"
          cls:
            - { k: LS, t: "Khối phồng vùng bẹn khi rặn, đứng" }
            - { k: CLS, t: "Siêu âm bẹn; nghi ngờ thì CLVT, CHT" }
  - label: "Thực quản – Dạ dày – Tá tràng"
    sub: "Cắt thực quản, dạ dày, khâu thủng, Heller"
    columns:
      - { id: pt, label: "Phẫu thuật trước đó" }
      - { id: moc, label: "Mốc | Diễn tiến" }
      - { id: sb, label: "Chẩn đoán sơ bộ" }
      - { id: pb, label: "Phân biệt" }
      - { id: cls, label: "CLS & đặc điểm chính" }
    rows:
      - name: "Biến chứng sau cắt thực quản"
        course: n
        cells:
          pt:
            - "Cắt thực quản, tạo hình ống dạ dày, nạo hạch"
            - "Mở, nội soi hoặc robot"
          moc:
            - "Chu phẫu; biến chứng tới 40%, tử vong 1–7%"
          sb:
            - "Viêm phổi, rò miệng nối, tổn thương thần kinh quặt ngược"
          pb: "chưa nêu"
          cls: "chưa nêu"
      - name: "Xì rò đường khâu lỗ thủng"
        course: n
        cells:
          pt:
            - "Khâu thủng dạ dày tá tràng"
            - "Nguy cơ cao: lớn tuổi, nhiều bệnh kèm, sốc, chảy máu hoặc hẹp môn vị"
          moc:
            - "Hậu phẫu"
          sb:
            - "Rò đường khâu, áp xe tồn lưu"
          pb: "chưa nêu"
          cls:
            - "Ở nhóm nguy cơ cao, mổ mở có kết quả tốt hơn nội soi"
      - name: "Loét, thủng tái phát"
        course: c
        cells:
          pt:
            - "Khâu thủng; cắt thần kinh X, cắt hang vị"
            - "Phẫu thuật giảm acid: tái phát 5–15%"
            - "Khâu + diệt H. pylori + PPI: < 5%"
          moc:
            - "Muộn, tái diễn"
          sb:
            - "Loét tái phát sau mổ"
          pb:
            - "Ung thư dạ dày"
          cls:
            - { k: CLS, t: "Nội soi sinh thiết, tầm soát H. pylori" }
      - name: "Thủng loét do stress hậu phẫu"
        course: n
        cells:
          pt:
            - "Phẫu thuật lớn, phức tạp (không riêng tiêu hóa)"
          moc:
            - "Giai đoạn hậu phẫu"
          sb:
            - "Thủng loét dạ dày tá tràng"
          pb:
            - "Viêm tụy cấp, hoại tử ruột, xoắn ruột"
          cls:
            - { k: CLS, t: "CLVT phát hiện hơi tự do 95–98%" }
            - "Cản quang uống phải tan trong nước, không dùng barýt"
      - name: "Ứ đọng dạ dày sau mổ"
        course: n
        cells:
          pt:
            - "Cắt thần kinh X (khoảng 5%), cắt dạ dày, Roux-en-Y"
            - "Cuộn đáy vị, mổ béo phì, cắt thực quản, Whipple bảo tồn môn vị, Puestow, cắt túi mật"
          moc:
            - "Sớm, kéo dài; thường hồi phục sau 3–6 tuần"
          sb:
            - "Hội chứng ứ đọng dạ dày sau phẫu thuật"
          pb:
            - "Hẹp môn vị, hẹp miệng nối*"
            - "Liệt ruột sau mổ, hội chứng quai đi, tắc ruột cao do dính"
          cls:
            - { k: LS, t: "Đầy bụng, buồn nôn, nôn thức ăn cũ, no sớm" }
            - { k: CLS, t: "Nội soi: còn thức ăn, miệng nối thông" }
            - { k: CLS, t: "Xạ hình 4 giờ: nhạy 100%, đặc hiệu 70%" }
      - name: "Hội chứng rơi nhanh (dumping)"
        course: n
        cells:
          pt:
            - "Cắt dạ dày, mở rộng môn vị, nối vị tràng"
          moc:
            - "Sau mổ, mốc chưa nêu"
          sb:
            - "Tống xuất dạ dày nhanh"
          pb:
            - "Ứ đọng dạ dày*"
          cls:
            - { k: CLS, t: "Xạ hình 2 giờ: nhạy và đặc hiệu 90%, dùng thức ăn lỏng" }
      - name: "Tắc ruột do bã thức ăn"
        course: n
        cells:
          pt:
            - "Cắt dạ dày, cắt thần kinh X"
            - "Thêm: mất răng, nhai không kỹ, ăn nhiều xơ"
          moc: "chưa nêu"
          sb:
            - "Tắc ruột đơn thuần do bã"
          pb:
            - "Dính sau mổ, xoắn ruột"
          cls:
            - "Bã nhỏ gần manh tràng: đẩy qua; lớn: mở ruột lấy"
      - name: "Ung thư trên dạ dày đã mổ"
        course: n
        cells:
          pt:
            - "Phẫu thuật dạ dày trước đó"
          moc:
            - "Muộn: > 10 năm"
          sb:
            - "Ung thư dạ dày (phần còn lại)"
          pb:
            - "Loét tái phát*"
          cls:
            - { k: CLS, t: "Nội soi sinh thiết 6–8 mẫu" }
            - { k: CLS, t: "CLVT đánh giá giai đoạn" }
      - name: "Ung thư dạ dày tái phát"
        course: c
        cells:
          pt:
            - "Cắt dạ dày nạo hạch; còn tế bào ở mặt cắt (R1, R2)"
          moc:
            - "Muộn"
          sb:
            - "Ung thư dạ dày tái phát"
          pb: "chưa nêu"
          cls:
            - { k: CLS, t: "PET/CT hữu ích trong đánh giá tái phát" }
      - name: "Trào ngược, tái phát sau mổ co thắt tâm vị"
        course: n
        cells:
          pt:
            - "Heller, thường kèm van Dor hoặc Nissen"
          moc: "chưa nêu"
          sb:
            - "Trào ngược sau cắt cơ; thất bại hoặc tái phát co thắt"
          pb:
            - "Ung thư thực quản, hẹp thực quản*"
          cls:
            - "Thất bại điều trị đầu: xem xét Heller, nong bóng hoặc POEM"
  - label: "Gan – Mật – Tụy – Lách"
    sub: "Gồm ERCP, PTBD"
    columns:
      - { id: pt, label: "Phẫu thuật, can thiệp trước đó" }
      - { id: moc, label: "Mốc | Diễn tiến" }
      - { id: sb, label: "Chẩn đoán sơ bộ" }
      - { id: pb, label: "Phân biệt" }
      - { id: cls, label: "CLS & đặc điểm chính" }
    rows:
      - name: "Rò tụy"
        course: n
        cells:
          pt:
            - "Cắt khối tá tụy (khoảng 12%)"
            - "Nguy cơ: > 70 tuổi, BMI > 25, albumin < 4 g/dl, tụy mềm, ống tụy nhỏ, mất máu nhiều"
          moc:
            - "Từ ngày hậu phẫu 3"
          sb:
            - "Rò tụy độ A, B, C"
          pb:
            - "Áp xe trong ổ bụng đi kèm"
          cls:
            - { k: CLS, t: "Amylase dịch dẫn lưu gấp 3 lần giá trị huyết thanh bình thường" }
            - "Độ C: nhiễm khuẩn huyết, suy đa tạng, thường mổ lại"
      - name: "Chảy máu sau cắt khối tá tụy"
        course: n
        dot: red
        cells:
          pt:
            - "Cắt khối tá tụy"
          moc:
            - "Trong 24 giờ, hoặc tuần 1–2"
          sb:
            - "Chảy máu miệng nối hoặc mạch sau phúc mạc"
          pb:
            - "Chảy máu muộn do rò miệng nối tụy"
          cls:
            - { k: LS, t: "Máu qua thông mũi dạ dày, tiêu phân đen" }
            - "Sớm: nội soi dạ dày; muộn: thường mổ lại"
      - name: "Chậm tống xuất dạ dày"
        course: n
        cells:
          pt:
            - "Cắt khối tá tụy (khoảng 18%)"
          moc:
            - "Kéo dài trên 10 ngày"
          sb:
            - "Chậm tống xuất dạ dày"
          pb: "chưa nêu"
          cls:
            - { k: LS, t: "Nôn sau rút thông, phải đặt lại, chưa tăng được khẩu phần ngày 14" }
      - name: "Áp xe, rò mật, rò dưỡng trấp sau Whipple"
        course: n
        cells:
          pt:
            - "Cắt khối tá tụy"
          moc:
            - "Hậu phẫu; rò tính từ ngày 3"
          sb:
            - "Áp xe dưới gan phải hoặc dưới hoành trái; rò mật; rò dưỡng trấp"
          pb:
            - "Rò tụy"
          cls:
            - { k: CLS, t: "Bilirubin dịch gấp 3 lần huyết thanh: rò mật" }
            - { k: CLS, t: "Dịch đục, triglycerid ≥ 110 mg/dl: rò dưỡng trấp" }
            - "Áp xe: dẫn lưu dưới siêu âm"
      - name: "Đái tháo đường sau cắt tụy"
        course: c
        cells:
          pt:
            - "Cắt khối tá tụy, cắt nhu mô tụy (20–50%)"
            - "Nặng hơn khi có viêm tụy mạn"
          moc:
            - "Muộn; tiến triển trong 2 năm (ung thư tuyến tụy)"
          sb:
            - "Đái tháo đường típ 3c"
          pb:
            - "Đái tháo đường típ 1, 2"
          cls:
            - { k: CLS, t: "Theo dõi đường huyết" }
      - name: "Biến chứng sau cắt gan"
        course: n
        cells:
          pt:
            - "Cắt gan do ung thư tế bào gan hoặc sỏi trong gan"
          moc:
            - "Hậu phẫu"
          sb:
            - "Chảy máu, rò mật, suy gan"
          pb: "chưa nêu"
          cls:
            - { k: CLS, t: "Chức năng gan, đông máu*" }
      - name: "Ung thư gan tái phát"
        course: c
        cells:
          pt:
            - "Cắt gan: tái phát 50–75% trong 5 năm"
            - "Ghép gan: khoảng 15%, dùng ức chế miễn dịch suốt đời"
          moc:
            - "Muộn"
          sb:
            - "Ung thư tế bào gan tái phát"
          pb: "chưa nêu"
          cls:
            - { k: CLS, t: "AFP tăng dần cảnh báo tái phát" }
      - name: "Biến chứng sau mổ chấn thương gan"
        course: n
        cells:
          pt:
            - "Chèn gạc, khâu gan, thắt mạch, cắt gan"
          moc:
            - "Hậu phẫu; gạc rút ngày 2–3"
          sb:
            - "Chảy máu trong ổ bụng (2–7%), hội chứng khoang bụng"
            - "Rò mật (4–6%), chảy máu đường mật, hoại tử gan"
          pb: "chưa nêu"
          cls:
            - "Lưu gạc lâu tăng nhiễm khuẩn; rút sớm dễ chảy máu lại"
      - name: "Tổn thương đường mật"
        course: n
        cells:
          pt:
            - "Cắt túi mật; nguy cơ cao hơn khi viêm túi mật cấp"
          moc: "chưa nêu"
          sb:
            - "Tổn thương đường mật do mổ"
          pb: "chưa nêu"
          cls:
            - { k: CLS, t: "Chụp đường mật trong mổ khi nghi ngờ" }
      - name: "Biến chứng sau mở ống mật chủ"
        course: n
        cells:
          pt:
            - "Mở ống mật chủ lấy sỏi, dẫn lưu Kehr"
          moc:
            - "Hậu phẫu"
          sb:
            - "Chảy máu, tụ dịch, rò mật, tuột Kehr, rò chân Kehr"
          pb: "chưa nêu"
          cls:
            - { k: CLS, t: "X quang đường mật qua Kehr: kiểm tra sỏi và đường hầm" }
      - name: "Sỏi sót, sỏi tái phát"
        course: c
        cells:
          pt:
            - "Đã lấy sỏi đường mật: mổ, ERCP, qua da"
          moc:
            - "< 3 tháng: nhiều khả năng sót; tái phát sớm nhất sau 3 tháng"
          sb:
            - "Sỏi đường mật sót hoặc tái phát"
          pb:
            - "Hẹp đường mật, ung thư đường mật"
          cls:
            - { k: CLS, t: "Siêu âm đầu tiên; MRCP cho sỏi trong gan tái phát" }
            - "Không rõ sót hay tái phát: xử trí như tái phát"
            - "Sỏi sót có thể không triệu chứng rất lâu"
      - name: "Hẹp đường mật sau mổ"
        course: c
        cells:
          pt:
            - "Cắt túi mật, cắt gan"
          moc:
            - "Muộn"
          sb:
            - "Hẹp đường mật, sỏi hình thành trên chỗ hẹp"
          pb:
            - "Sỏi đường mật, ung thư đường mật"
          cls:
            - { k: CLS, t: "MRCP giá trị nhất: vị trí hẹp, đường mật trên chỗ hẹp" }
            - "Siêu âm, CLVT thấy dãn nhưng khó định vị chỗ hẹp"
      - name: "Sỏi ống mật chủ sau cắt túi mật"
        course: n
        cells:
          pt:
            - "Cắt túi mật thời trẻ, kèm dãn ống mật chủ"
          moc:
            - "Muộn"
          sb:
            - "Sỏi ống mật chủ nguyên phát"
          pb:
            - "Sỏi sót*"
          cls:
            - { k: CLS, t: "Siêu âm; MRCP hoặc ERCP" }
      - name: "Sỏi túi mật sau cắt thần kinh X"
        course: n
        cells:
          pt:
            - "Cắt thần kinh X (túi mật giảm tống xuất)"
          moc: "chưa nêu"
          sb:
            - "Sỏi túi mật"
          pb: "chưa nêu"
          cls:
            - { k: CLS, t: "Siêu âm" }
      - name: "Biến chứng sau ERCP"
        course: a
        cells:
          pt:
            - "ERCP, cắt cơ vòng"
          moc:
            - "Sau thủ thuật"
          sb:
            - "Viêm tụy cấp (1–7%), chảy máu (0,8–2%)"
            - "Thủng tá tràng, viêm đường mật, viêm túi mật"
          pb: "chưa nêu"
          cls:
            - { k: CLS, t: "Amylase, lipase*" }
      - name: "Biến chứng sau dẫn lưu mật qua da"
        course: n
        cells:
          pt:
            - "PTBD, lấy sỏi qua da"
          moc: "chưa nêu"
          sb:
            - "Chảy máu, rò mật, viêm phúc mạc mật"
          pb: "chưa nêu"
          cls: "chưa nêu"
      - name: "Nhiễm khuẩn nặng sau cắt lách (OPSI)"
        course: n
        dot: red
        cells:
          pt:
            - "Cắt lách (3,2–3,5% mắc)"
            - "Nguy cơ cao nhất: thalassemia nặng, hồng cầu hình liềm"
          moc:
            - "Suốt đời; cao nhất 2 năm đầu, 1/3 xảy ra sau 5 năm"
          sb:
            - "Viêm màng não, viêm phổi, nhiễm khuẩn huyết"
          pb: "chưa nêu"
          cls:
            - "Phế cầu, não mô cầu, H. influenzae"
            - "Tử vong 40–50%"
  - label: "Ruột non – Đại trực tràng – Hậu môn"
    sub: "Gồm cắt ruột thừa"
    columns:
      - { id: pt, label: "Phẫu thuật trước đó" }
      - { id: moc, label: "Mốc | Diễn tiến" }
      - { id: sb, label: "Chẩn đoán sơ bộ" }
      - { id: pb, label: "Phân biệt" }
      - { id: cls, label: "CLS & đặc điểm chính" }
    rows:
      - name: "Chảy máu sau cắt ruột thừa"
        course: n
        dot: red
        cells:
          pt:
            - "Cắt ruột thừa"
            - "Tụt chỉ hoặc clip động mạch ruột thừa"
          moc:
            - "Hậu phẫu"
          sb:
            - "Chảy máu trong ổ bụng"
          pb:
            - "Chảy máu chỗ bóc tách (hiếm)"
          cls:
            - "Đa số phải mổ lại"
      - name: "Xì mỏm ruột thừa"
        course: n
        cells:
          pt:
            - "Cắt ruột thừa; tụt nơ chỉ, bung clip"
          moc:
            - "Sớm hoặc muộn"
          sb:
            - "Sớm: viêm phúc mạc hậu phẫu"
            - "Muộn: áp xe tồn lưu, rò manh tràng"
          pb:
            - "Viêm mỏm ruột thừa còn lại"
          cls:
            - "Sớm: phải mổ lại"
      - name: "Túi thừa manh tràng mắc phải"
        course: n
        cells:
          pt:
            - "Cắt ruột thừa khâu vùi gốc; dính sau mổ (quan điểm y văn, chưa chứng minh bằng thực nghiệm)"
          moc: "chưa nêu"
          sb:
            - "Viêm túi thừa manh tràng"
          pb:
            - "Ung thư manh tràng*"
          cls:
            - { k: CLS, t: "Siêu âm; CLVT" }
      - name: "Rò đại tràng ra da"
        course: n
        cells:
          pt:
            - "Cắt đoạn đại tràng do túi thừa (rò miệng nối)"
            - "Dẫn lưu áp xe túi thừa qua da"
          moc:
            - "Sau mổ hoặc sau dẫn lưu"
          sb:
            - "Rò đại tràng ra da"
          pb: "chưa nêu"
          cls: "chưa nêu"
      - name: "Rối loạn đại tiện, tiểu tiện, sinh dục"
        course: n
        cells:
          pt:
            - "Mổ trực tràng: tổn thương thần kinh tự chủ chậu"
            - "Phẫu thuật Miles: hậu môn nhân tạo vĩnh viễn"
          moc: "chưa nêu"
          sb:
            - "Biến chứng thần kinh sau mổ"
          pb:
            - "Ung thư tái phát*"
          cls:
            - "Miles còn gặp chảy máu, nhiễm khuẩn tầng sinh môn"
      - name: "Ung thư đại trực tràng tái phát"
        course: c
        cells:
          pt:
            - "Cắt đại tràng, trực tràng do ung thư"
          moc:
            - "Muộn; theo dõi 5 năm trở lên"
          sb:
            - "Tái phát tại chỗ hoặc di căn"
          pb: "chưa nêu"
          cls:
            - { k: CLS, t: "CEA tăng liên tiếp gợi ý còn bệnh hoặc tái phát" }
            - { k: CLS, t: "Siêu âm, CLVT, nội soi đại tràng; trực tràng: CHT" }
            - { k: CLS, t: "PET khi CLVT, CEA, nội soi gợi ý tái phát" }
      - name: "Nguy cơ ung thư đại tràng sau cắt túi mật"
        course: n
        cells:
          pt:
            - "Cắt túi mật (tăng acid mật thứ phát)"
          moc:
            - "Muộn"
          sb:
            - "Yếu tố nguy cơ, nhất là đại tràng đoạn gần"
          pb: "chưa nêu"
          cls:
            - { k: CLS, t: "Nội soi đại tràng và sinh thiết khi có triệu chứng" }
      - name: "U sợi, ung thư tá tràng ở bệnh nhân FAP"
        course: n
        cells:
          pt:
            - "Cắt đại tràng phòng ngừa (liên quan bệnh nền FAP)"
          moc:
            - "Muộn"
          sb:
            - "U sợi (mạc treo ruột non, thành bụng), u tá tràng"
          pb: "chưa nêu"
          cls:
            - "Nguyên nhân tử vong hàng đầu sau cắt đại tràng"
            - { k: CLS, t: "Nội soi tiêu hóa trên theo phân độ Spigelman" }
      - name: "Rò sau rạch áp xe hậu môn"
        course: c
        cells:
          pt:
            - "Rạch dẫn lưu áp xe (40–50% thành rò)"
            - "Nhét gạc chặt kéo dài nhiễm khuẩn, gây mất tự chủ"
          moc:
            - "Sau giai đoạn cấp"
          sb:
            - "Rò hậu môn, áp xe tái phát"
          pb:
            - "Nứt hậu môn, trĩ tắc mạch, viêm tuyến mồ hôi, bệnh tổ lông"
          cls:
            - { k: LS, t: "Rỉ mủ mạn, lỗ rò ngoài" }
            - { k: CLS, t: "Siêu âm lòng hậu môn, CHT" }
      - name: "Rò hậu môn tái phát, mất tự chủ"
        course: c
        cells:
          pt:
            - "Mổ rò: tái phát 3–4% (gian cơ thắt), 7–10% (xuyên), 33–64% (trên cơ thắt)"
            - "Mất tự chủ: 0–34% (gian), 65–73% (ngoài cơ thắt)"
          moc:
            - "Vết mổ lành 4–6 tuần; sau đó tái diễn"
          sb:
            - "Rò tái phát; đại tiện mất tự chủ"
          pb:
            - "Crohn, lao, ung thư"
          cls:
            - { k: CLS, t: "CHT khi rò tái phát hoặc không thấy lỗ trong" }
      - name: "Rò hậu môn do phẫu thuật vùng chậu, hậu môn"
        course: n
        cells:
          pt:
            - "Mổ trĩ, cắt tầng sinh môn, mổ tiền liệt tuyến; mổ đại trực tràng (rò miệng nối)"
          moc: "chưa nêu"
          sb:
            - "Rò do nguyên nhân đặc hiệu"
          pb:
            - "Rò do khe tuyến, Crohn, lao, ung thư"
          cls:
            - { k: CLS, t: "CHT đường rò" }
      - name: "Biến chứng sau cắt trĩ"
        course: n
        cells:
          pt:
            - "Cắt trĩ từng búi; Whitehead"
          moc: "chưa nêu"
          sb:
            - "Chảy máu, bí tiểu, nhiễm khuẩn, hẹp hậu môn, mất tự chủ"
            - "Whitehead: biến dạng hậu môn, tiết nhầy ra da"
          pb: "chưa nêu"
          cls:
            - "Cắt từng búi gây đau nhiều sau mổ"
      - name: "Biến chứng sau chích xơ trĩ"
        course: n
        cells:
          pt:
            - "Chích xơ (thủ thuật), tiêm sai độ sâu"
          moc: "chưa nêu"
          sb:
            - "Hoại tử niêm mạc, hẹp, viêm tấy tầng sinh môn, viêm tiền liệt tuyến, rò âm đạo trực tràng"
          pb: "chưa nêu"
          cls: "chưa nêu"
```

Dấu * trong bảng là gợi ý của mình, không có trong giáo trình, chủ yếu ở cột chẩn đoán phân biệt. Mình không đưa vào bảng các can thiệp không phải mổ như TACE, RFA, thuyên tắc mạch lách hay điều trị bảo tồn gan.

## Gợi ý thêm, ngoài nguồn

Đây là các mục thường gặp trên lâm sàng mà mình thấy giáo trình không nêu hoặc chỉ nhắc thoáng qua. Bạn nên kiểm chứng trước khi dùng.

- Thoát vị vết mổ thành bụng.
- Biến chứng hậu môn nhân tạo, mở thông hồi tràng: tụt, sa, hẹp, mất nước.
- Sau cắt dạ dày: thiếu B12 và sắt, trào ngược dịch mật, hội chứng quai tới.
- Sau cắt ruột dài: hội chứng ruột ngắn.
- Tiêu chảy sau cắt túi mật.
- Huyết khối tĩnh mạch sâu, thuyên tắc phổi, viêm đại tràng do *C. difficile* trong hậu phẫu.