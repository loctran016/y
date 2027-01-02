## Bảng 1. Xác định hội chứng và mức độ khẩn

```matrix
title: "Bảng 1. Xác định hội chứng và mức độ khẩn"
note: "Bài 13 không nêu tỉ số khả dĩ. Dấu * là ý ngoài tài liệu, cần kiểm chứng."
sections:
  - title: "A. Xác định hội chứng"
    columns:
      - { id: xd, label: "Tiêu chuẩn xác định" }
      - { id: gt, label: "Dấu hiệu có giá trị chẩn đoán cao" }
      - { id: pb, label: "Chẩn đoán phân biệt ban đầu" }
    rows:
      - name: "Hội chứng trào ngược"
        cells:
          xd:
            - "Ợ nóng và/hoặc ợ trớ ≥ 2 lần/tuần gợi ý bệnh trào ngược"
            - "Không có tiêu chuẩn vàng"
          gt:
            - "Ợ nóng: nóng rát từ thượng vị lan dọc sau xương ức, khi nằm hoặc cúi"
            - "Ợ trớ: vị chua ở miệng hoặc dịch di chuyển sau xương ức"
          pb:
            - "Đau thắt ngực do thiếu máu cơ tim"
            - "Ợ nóng chức năng, rối loạn vận động thực quản"
      - name: "Khó tiêu"
        cells:
          xd:
            - "Một hoặc nhiều: đau hoặc nóng rát thượng vị, nhanh no, đầy bụng sau ăn"
          gt:
            - "Lâm sàng thường không phân biệt được khó tiêu thực thể với chức năng"
          pb:
            - "Loét dạ dày – tá tràng, ung thư đường tiêu hóa"
            - "Bệnh mật – tụy, thiếu máu ruột mạn, do thuốc"
      - name: "Loét dạ dày – tá tràng"
        cells:
          xd:
            - "Nội soi thấy tổn thương mất chất vượt qua lớp cơ niêm (trợt thì nông hơn)"
          gt:
            - "Loét tá tràng: đau sau ăn 2–5 giờ, đau đêm 23 giờ – 2 giờ"
            - "Tiền căn nhiễm H. pylori, dùng NSAID, loét cũ"
          pb:
            - "Bệnh trào ngược, khó tiêu chức năng"
            - "Ung thư dạ dày, bệnh gan – mật – tụy"
  - title: "B. Tình trạng đe dọa tính mạng"
    columns:
      - { id: nd, label: "Nhận diện", dot: red }
      - { id: dh, label: "Định hướng tiếp theo" }
    rows:
      - name: "Xuất huyết tiêu hóa trên"
        cells:
          nd:
            - "Nôn máu, tiêu phân đen; lượng nhiều có thể tiêu máu đỏ kèm hạ huyết áp tư thế"
            - "43–87% loét chảy máu không có triệu chứng báo trước"
          dh:
            - "Đánh giá huyết động và mức độ mất máu (TCVĐ, Bài 7)"
            - "Nội soi xác định vị trí, nguyên nhân (TCVĐ, Bài 7)"
      - name: "Thủng tự do"
        cells:
          nd:
            - "Đau bụng đột ngột, dữ dội, lan tỏa"
            - "Dấu viêm phúc mạc"
          dh:
            - "X-quang ngực thẳng tìm liềm hơi dưới hoành (Bài 10), CT bụng"
            - "Không chụp cản quang bằng baryt (Bài 10)"
            - "Không nội soi khi còn nghi thủng*"
      - name: "Thủng bít, rò"
        cells:
          nd:
            - "Đau nhiều, kéo dài, lan lưng hoặc ngực thấp, không giảm khi ăn hay dùng antacid"
            - "Rò: hơi thở hôi, nôn dịch đặc mùi hôi, tiêu chảy sau ăn, sụt cân"
          dh:
            - "CT bụng"
      - name: "Hẹp môn vị"
        cells:
          nd:
            - "Mau no, chướng bụng, nôn, đau ngay sau ăn, sụt cân"
            - "Dấu óc ách"
          dh:
            - "Đánh giá mất nước và điện giải*"
            - "Nội soi xác định bản chất chỗ hẹp, loại trừ ung thư*"
      - name: "Đau ngực chưa loại trừ hội chứng mạch vành cấp"
        cells:
          nd:
            - "Đau sau xương ức kiểu thắt, đè ép, kèm vã mồ hôi, khó thở (Bài 4)"
          dh:
            - "Điện tâm đồ trong 10 phút sau nhập viện (TCVĐ, Bài 1)"
            - "Troponin tim trước khi quy cho trào ngược (Bài 4)"
      - name: "Nguy cơ loét do stress"
        cells:
          nd:
            - "Suy hô hấp, rối loạn đông máu, nhiễm khuẩn huyết, tụt huyết áp"
            - "Chấn thương đầu, bỏng > 35% diện tích da, phẫu thuật > 4 giờ"
          dh:
            - "Theo dõi dấu xuất huyết tiêu hóa*"
  - title: "C. Các trục phân loại"
    columns:
      - { id: the, label: "Các thể" }
      - { id: cc, label: "Căn cứ phân" }
    rows:
      - name: "Nhóm bệnh"
        cells:
          the:
            - "Trào ngược; loét dạ dày – tá tràng; khó tiêu chức năng"
          cc:
            - "Triệu chứng, nội soi, loại trừ"
      - name: "Trào ngược theo tổn thương"
        cells:
          the:
            - "Không tổn thương; viêm thực quản; hẹp, Barrett, ung thư tuyến"
          cc:
            - "Nội soi, mô bệnh học"
      - name: "Trào ngược theo Montreal"
        cells:
          the:
            - "Hội chứng tại thực quản; hội chứng ngoài thực quản"
          cc:
            - "Cơ quan biểu hiện"
      - name: "Loét theo nguyên nhân"
        cells:
          the:
            - "H. pylori; NSAID; stress; hội chứng Zollinger–Ellison"
          cc:
            - "Xét nghiệm H. pylori, tiền căn, gastrin"
      - name: "Khó tiêu"
        cells:
          the:
            - "Thực thể; chức năng (khó chịu sau ăn, đau thượng vị)"
          cc:
            - "Nguyên nhân giải thích được, triệu chứng chính"
```

## Bảng 2. Phân thể và tiêu chuẩn chẩn đoán

```matrix
title: "Bảng 2. Phân thể và tiêu chuẩn chẩn đoán"
tabs:
  - label: "Nhóm bệnh"
    sub: "Trục quyết định mức độ khẩn"
    default: true
    caption: "Ba bệnh có thể chồng lấp và cùng tồn tại. Dấu hiệu cảnh báo dùng chung còn có: nôn kéo dài, u thượng vị, hạch to, gia đình có ung thư thực quản hoặc dạ dày."
    columns:
      - { id: gerd, label: "Trào ngược dạ dày – thực quản", dot: blue }
      - { id: pud, label: "Loét dạ dày – tá tràng", dot: red, highlight: true }
      - { id: fd, label: "Khó tiêu chức năng", dot: amber }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          gerd:
            - "Ợ nóng, ợ trớ"
            - "Tăng tiết nước bọt"
          pud:
            - "Đau hoặc khó chịu vùng trên rốn"
            - "Loét tá tràng: đau lúc đói và về đêm"
          fd:
            - "Đầy bụng sau ăn, nhanh no"
            - "Đau hoặc nóng rát thượng vị"
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          gerd:
            - "Nuốt khó, nuốt đau, xuất huyết, thiếu máu thiếu sắt, sụt cân"
            - "Triệu chứng không điển hình khởi phát ở tuổi ≥ 40"
          pud:
            - "Nôn máu, tiêu phân đen"
            - "Đau đột ngột dữ dội, hoặc nôn sau ăn kéo dài"
          fd:
            - "Có bất kỳ dấu cảnh báo nào: phải tìm nguyên nhân thực thể trước"
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          gerd:
            - "Nóng rát lan lên sau xương ức, khi nằm hoặc cúi"
          pud:
            - "Từng đợt vài tuần, xen giai đoạn yên vài tuần đến vài tháng"
            - "Tiền căn H. pylori, NSAID"
          fd:
            - "Mạn tính, khám thường bình thường"
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          gerd:
            - "Không bắt buộc để thiết lập chẩn đoán"
            - "Thường chỉ định nội soi khi triệu chứng mới khởi phát, mọi tuổi"
          pud:
            - "Nội soi tiêu hóa trên"
            - "Xét nghiệm H. pylori cho mọi người bệnh loét"
          fd:
            - "Nội soi và xét nghiệm theo bệnh nghi ngờ để loại trừ"
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          gerd:
            - "Gợi ý: ợ nóng và/hoặc ợ trớ ≥ 2 lần/tuần"
            - "Thai phụ: chẩn đoán dựa trên triệu chứng thường đủ tin cậy"
          pud:
            - "Nội soi thấy ổ loét (độ nhạy khoảng 90%)"
            - "X-quang cản quang chỉ khi không thể nội soi an toàn"
          fd:
            - "Cần tất cả: triệu chứng khó tiêu mạn ≥ 3 tháng (Đồng thuận châu Á)"
            - "Và không có bệnh thực thể, hệ thống, chuyển hóa giải thích được"
            - "Rome IV: khởi phát ≥ 6 tháng trước khi chẩn đoán*"
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          gerd:
            - "Los Angeles A–D khi có viêm thực quản"
          pud:
            - "Loét chảy máu: phân loại Forrest (bài chỉ nhắc Forrest III, không mô tả)"
          fd:
            - "Hai thể: khó chịu sau ăn; đau thượng vị"
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          gerd:
            - "Suy giảm hàng rào chống trào ngược"
            - "Giảm thải acid ở thực quản, chậm trống dạ dày, tăng áp lực ổ bụng [bổ sung từ Bệnh học]"
          pud:
            - "H. pylori và NSAID: gần 90%"
            - "Stress, Zollinger–Ellison [bổ sung từ Bệnh học]"
          fd:
            - "Di truyền, tâm lý, rối loạn vận động và cảm giác"
            - "Sau viêm dạ dày – ruột [bổ sung từ Bệnh học]"
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          gerd:
            - "Nội soi bình thường không loại trừ: chỉ khoảng 1/3 có tổn thương"
            - "Người Việt thường than đau thượng vị, đầy bụng hơn là ợ nóng"
          pud:
            - "Loét câm, nhất là người cao tuổi, dùng NSAID"
            - "Ung thư dạ dày dạng loét có triệu chứng rất giống"
          fd:
            - "Chồng lấp với trào ngược và loét"
            - "Khó tiêu do thuốc dễ bị gán nhầm là chức năng"
  - label: "Thể trào ngược"
    sub: "Tổn thương và vị trí biểu hiện"
    caption: "Cả bốn cột cùng bệnh nguyên là trào ngược dịch vị [bổ sung từ Bệnh học]. H. pylori liên quan nghịch với bệnh trào ngược. Thuốc có thể làm nặng: chẹn kênh calci, kháng cholinergic, NSAID, tetracyclin, bisphosphonat, kali; thai kỳ cũng làm nặng."
    columns:
      - { id: nerd, label: "Không tổn thương niêm mạc (NERD)", dot: blue }
      - { id: ee, label: "Viêm thực quản trào ngược", dot: amber }
      - { id: bc, label: "Hẹp, Barrett, ung thư tuyến", dot: red }
      - { id: ngoai, label: "Ngoài thực quản", dot: amber }
    rows:
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          nerd:
            - "Triệu chứng điển hình hoặc đau ngực do trào ngược"
          ee:
            - "Nguy cơ: lớn tuổi, nam, hút thuốc, rượu bia, thừa cân, béo bụng"
          bc:
            - "Nuốt khó, nuốt đau, thiếu máu, sụt cân"
          ngoai:
            - "Liên quan đã rõ: ho, viêm thanh quản, hen, mòn men răng"
            - "Liên quan còn ở mức đề xuất: viêm xoang, xơ phổi, viêm hầu họng, viêm tai giữa*"
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          nerd:
            - "Nội soi không thấy tổn thương"
            - "Đo trở kháng, pH thực quản khi chẩn đoán khó"
          ee:
            - "Nội soi tiêu hóa trên"
          bc:
            - "Nội soi kèm sinh thiết"
          ngoai:
            - "Tìm nguyên nhân khác trước"
            - "Đo pH 24 giờ khi còn triệu chứng dù đã dùng thuốc ức chế bơm proton (PPI)"
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          nerd:
            - "Triệu chứng trào ngược gây khó chịu và nội soi không tổn thương"
          ee:
            - "Vết trợt niêm mạc thực quản trên nội soi"
          bc:
            - "Hẹp: nội soi"
            - "Barrett, ung thư: mô bệnh học"
          ngoai: "chưa nêu"
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          nerd:
            - "Khoảng 10% tiến triển thành viêm thực quản"
          ee:
            - "Los Angeles A: vết trợt < 5 mm; B: > 5 mm (đều rời rạc)"
            - "C: liên tục < 75% chu vi; D: > 75% chu vi"
          bc:
            - "Viêm thực quản trào ngược: nguy cơ Barrett tăng 5 lần sau 5 năm"
            - "Barrett là yếu tố nguy cơ của ung thư biểu mô tuyến"
          ngoai: "chưa nêu"
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          nerd:
            - "Ợ nóng chức năng, rối loạn vận động thực quản"
          ee:
            - "Viêm thực quản do thuốc, bạch cầu ái toan, Candida, Herpes"
          bc:
            - "Co thắt tâm vị có biểu hiện giống trào ngược"
          ngoai:
            - "Bệnh tim, phổi, tai mũi họng"
  - label: "Nguyên nhân loét"
    sub: "H. pylori, NSAID, stress, Zollinger–Ellison"
    caption: "Loét chậm lành, dễ tái phát khi: lớn tuổi, hút thuốc, stress tâm lý, NSAID, loét cả dạ dày và tá tràng, ổ loét lớn. Ngưng PPI ở người nghi Zollinger–Ellison có thể gây biến chứng loét, cần theo dõi chuyên khoa*."
    columns:
      - { id: hp, label: "H. pylori", dot: amber }
      - { id: nsaid, label: "NSAID, aspirin", dot: amber }
      - { id: stress, label: "Stress", dot: red }
      - { id: zes, label: "Zollinger–Ellison", dot: amber }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          hp:
            - "Viêm ưu thế hang vị: hướng loét tá tràng"
            - "Viêm teo đa ổ: hướng loét dạ dày, ung thư"
          nsaid:
            - "Đang hoặc mới dùng NSAID, aspirin"
            - "Có thể nhiều ổ loét, nhiều hình dạng và kích thước"
          stress:
            - "Người bệnh nặng, trong 24 giờ đầu nhập khoa hồi sức"
          zes:
            - "Đau bụng kèm tiêu chảy, phân mỡ"
            - "Loét D2, hỗng tràng, kháng trị, kèm tăng calci máu, hoặc không do H. pylori, NSAID"
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          hp:
            - "Có nội soi: urease nhanh, mô bệnh học, nuôi cấy"
            - "Không xâm lấn: xét nghiệm hơi thở, kháng nguyên phân"
          nsaid:
            - "Hỏi kỹ tiền căn thuốc, nội soi"
            - "Vẫn xét nghiệm H. pylori"
          stress:
            - "Nội soi tiêu hóa trên"
          zes:
            - "Gastrin máu lúc đói, pH dạ dày"
            - "Định vị u: xạ hình thụ thể somatostatin, siêu âm nội soi, CT, MRI"
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          hp:
            - "Xét nghiệm hiện nhiễm dương tính (huyết thanh không đủ)"
            - "Trước xét nghiệm: ngưng kháng sinh, bismuth ≥ 4 tuần; PPI ≥ 2 tuần"
            - "Riêng kháng nguyên phân: ngưng kháng sinh ≥ 8 tuần"
          nsaid: "chưa nêu"
          stress:
            - "Tổn thương niêm mạc cấp trên nội soi ở người bệnh nặng"
          zes:
            - "Gastrin đói > 1.000 pg/mL kèm pH dạ dày < 2,0*"
            - "Ngưng PPI ≥ 1 tuần trước khi định lượng gastrin"
            - "Thử nghiệm kích thích secretin (chưa có ở Việt Nam)"
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          hp:
            - "PPI, kháng sinh, bismuth gây âm tính giả"
            - "Loét chảy máu: một xét nghiệm âm tính chưa đủ loại trừ"
          nsaid:
            - "Triệu chứng không phản ánh tổn thương niêm mạc"
            - "Có thể đồng thời nhiễm H. pylori*"
          stress:
            - "Bệnh nền che lấp triệu chứng, có thể chỉ lộ khi chảy máu*"
          zes:
            - "Tăng gastrin còn do viêm teo, suy thận, tắc dạ dày, ruột ngắn, tăng sản tế bào G"
            - "Khoảng 40% người bệnh có gastrin < 500 pg/mL"
```

## Bảng 3. Chẩn đoán phân biệt

```matrix
title: "3a. Đau ngực: trào ngược và thiếu máu cơ tim"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: gerd, label: "Trào ngược", dot: blue }
  - { id: tim, label: "Thiếu máu cơ tim", dot: red }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      gerd:
        - { k: LS, t: "Ợ nóng, ợ trớ ≥ 2 lần/tuần chỉ có tính gợi ý; không có tiêu chuẩn vàng" }
        - { k: CLS, t: "Đo pH thực quản 24 giờ khi chẩn đoán khó" }
      tim:
        - { k: CLS, t: "Nhồi máu cơ tim: troponin tim tăng và/hoặc giảm, ≥ 1 giá trị > bách phân vị 99, kèm ≥ 1 bằng chứng thiếu máu cơ tim cấp (Bài 4)" }
        - { k: LS, t: "Đau thắt ngực điển hình đủ cả 3: sau xương ức đúng tính chất và thời gian; do gắng sức hoặc xúc cảm; giảm khi nghỉ hoặc nitrat (Bài 5)" }
  - name: "Đặc điểm gợi ý"
    cells:
      gerd:
        - { k: LS, t: "Nóng rát, khi nằm hoặc cúi, thường sau ăn" }
        - { k: LS, t: "Kèm ợ chua; giảm khi dùng antacid" }
      tim:
        - { k: LS, t: "Thắt, đè ép khi gắng sức; kèm vã mồ hôi, khó thở (Bài 4)" }
        - { k: LS, t: "Không phân biệt được: lan cằm, cổ, cánh tay; giảm với nitrat vì co thắt thực quản cũng giảm (TCVĐ, Bài 1)" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      gerd:
        - { k: CLS, t: "Không có: nội soi bình thường không loại trừ" }
      tim:
        - { k: CLS, t: "Loại trừ nhồi máu: troponin độ nhạy cao theo phác đồ 0/1 giờ hoặc 0/2 giờ, ngưỡng riêng theo loại xét nghiệm (Bài 4)" }
        - { k: CLS, t: "Loại trừ nhồi máu chưa loại trừ đau thắt ngực; đánh giá tiếp theo Bài 5" }
```

```matrix
title: "3b. Loét dạ dày lành tính và ung thư dạ dày dạng loét"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: lanh, label: "Loét lành tính", dot: blue }
  - { id: ac, label: "Ung thư dạng loét", dot: red }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      lanh:
        - { k: CLS, t: "Nội soi phù hợp lành tính, sinh thiết không thấy tế bào ác tính*" }
      ac:
        - { k: CLS, t: "Mô bệnh học mẫu sinh thiết ổ loét có tế bào ung thư" }
  - name: "Đặc điểm gợi ý"
    cells:
      lanh:
        - { k: CLS, t: "Ổ loét ở tá tràng" }
        - { k: CLS, t: "Loét dạ dày bờ đều, đáy phẳng" }
      ac:
        - { k: CLS, t: "Bờ dày, nhô cao, không đều" }
        - { k: CLS, t: "Nếp niêm mạc hội tụ bị cắt cụt" }
        - { k: LS, t: "Triệu chứng rất giống loét lành, không phân biệt được" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      lanh:
        - { k: CLS, t: "Bị loại khi mô bệnh học ác tính" }
      ac:
        - { k: LS, t: "Vắng dấu cảnh báo không loại trừ (độ nhạy chỉ 60–70%)" }
        - { k: CLS, t: "Một lần sinh thiết âm tính chưa loại trừ nếu hình ảnh còn nghi ngờ*" }
        - { k: CLS, t: "Loét dạ dày thấy trên X-quang phải được nội soi" }
```

```matrix
title: "3c. Khó tiêu chức năng và khó tiêu thực thể"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: cn, label: "Chức năng", dot: blue }
  - { id: tt, label: "Thực thể", dot: red }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      cn:
        - { k: LS, t: "Cần tất cả: khó tiêu mạn ≥ 3 tháng và không có bệnh thực thể, hệ thống, chuyển hóa giải thích được" }
      tt:
        - { k: CLS, t: "Tìm được tổn thương hoặc bệnh giải thích được triệu chứng" }
  - name: "Đặc điểm gợi ý"
    cells:
      cn:
        - { k: LS, t: "Thể khó chịu sau ăn hoặc thể đau thượng vị" }
        - { k: LS, t: "Khám bình thường không phân biệt được: phần lớn khó tiêu đều vậy" }
      tt:
        - { k: LS, t: "Dấu cảnh báo (độ nhạy 0–80%, độ đặc hiệu 40–98%)" }
        - { k: LS, t: "Dùng NSAID; đau kiểu tụy hoặc hạ sườn phải" }
        - { k: LS, t: "Đau sau ăn kèm sụt cân ở người xơ vữa: nghĩ thiếu máu ruột mạn" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      cn:
        - { k: CLS, t: "Bị loại khi có nguyên nhân thực thể giải thích được" }
      tt:
        - { k: CLS, t: "Loại theo từng nghi ngờ: nội soi (loét, ung thư, viêm thực quản), hình ảnh học (mật – tụy)" }
        - { k: LS, t: "Không loại trừ được chỉ bằng triệu chứng" }
```

## Bảng 4. Trình tự chẩn đoán và kết luận

```matrix
title: "Bảng 4. Trình tự chẩn đoán và kết luận"
note: "Mẫu câu: Bệnh – diễn tiến – thể, vị trí – mức độ – biến chứng – bệnh nguyên – yếu tố thúc đẩy – bệnh đồng mắc. Ví dụ dựng từ tình huống 1: Loét hang vị 3 ổ và loét hành tá tràng, Forrest III, nghĩ do NSAID (meloxicam), CLO-test âm tính; thoái hóa khớp gối. Tình huống 2: Bệnh trào ngược dạ dày – thực quản không tổn thương thực quản trên nội soi, thoát vị hoành trượt, thừa cân (BMI 26); viêm sung huyết hang vị."
sections:
  - title: "A. Trình tự từng bước"
    columns:
      - { id: pt, label: "Phương tiện" }
      - { id: cc, label: "Căn cứ quyết định" }
      - { id: gh, label: "Ghi vào chẩn đoán" }
    rows:
      - name: "1. Xác định hội chứng"
        cells:
          pt:
            - { k: LS, t: "Bệnh sử, tiền căn, khám" }
          cc:
            - "Sàng lọc biến chứng cấp và dấu cảnh báo trước"
            - "Sau đó: trào ngược hay khó tiêu"
          gh:
            - "Hội chứng trào ngược hoặc khó tiêu"
      - name: "2. Diễn tiến"
        cells:
          pt:
            - { k: LS, t: "Hỏi thời gian, chu kỳ, đợt trước" }
          cc:
            - "Mới khởi phát, mạn, từng đợt, tái phát"
          gh:
            - "Tính chất diễn tiến"
      - name: "3. Phân thể"
        cells:
          pt:
            - { k: CLS, t: "Nội soi, sinh thiết khi cần" }
          cc:
            - "Ổ loét; viêm thực quản; không tổn thương"
          gh:
            - "Tên bệnh và vị trí tổn thương"
      - name: "4. Mức độ"
        cells:
          pt:
            - { k: LS, t: "Huyết động" }
            - { k: CLS, t: "Nội soi, công thức máu" }
          cc:
            - "Los Angeles, Forrest, biến chứng"
          gh:
            - "Phân độ; xuất huyết, thủng, hẹp"
      - name: "5. Bệnh nguyên"
        cells:
          pt:
            - { k: CLS, t: "Xét nghiệm H. pylori, gastrin" }
            - { k: LS, t: "Tiền căn thuốc" }
          cc:
            - "H. pylori, NSAID, stress, Zollinger–Ellison"
          gh:
            - "Nguyên nhân đã xác định hoặc nghi ngờ"
      - name: "6. Yếu tố thúc đẩy"
        cells:
          pt:
            - { k: LS, t: "Hỏi lối sống, thuốc" }
          cc:
            - "Ăn nhiều mỡ, nước có gas, hút thuốc, rượu bia"
            - "Thừa cân, thai kỳ, thuốc"
          gh:
            - "Yếu tố đang hiện diện"
      - name: "7. Bệnh đồng mắc"
        cells:
          pt:
            - { k: LS, t: "Tiền căn, khám" }
          cc:
            - "Tim mạch, hô hấp, khớp (dùng NSAID), đái tháo đường"
          gh:
            - "Bệnh kèm và thuốc liên quan"
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: cd, label: "Gợi ý chỉ định" }
      - { id: xn, label: "Xét nghiệm" }
      - { id: ld, label: "Lưu ý diễn giải" }
    rows:
      - name: "H. pylori, xâm lấn"
        sub: "độ nhạy; độ đặc hiệu"
        cells:
          cd:
            - "Có nội soi"
            - "Loét không xuất huyết, không rối loạn đông máu: chọn urease"
          xn:
            - { k: CLS, t: "Urease nhanh: 80–95%; 95–100%" }
            - { k: CLS, t: "Mô bệnh học: 80–90%; > 95%" }
            - { k: CLS, t: "Nuôi cấy: 83%; 100%" }
          ld:
            - "Thất bại tiệt trừ 2 lần: cấy làm kháng sinh đồ"
      - name: "H. pylori, không xâm lấn"
        sub: "độ nhạy; độ đặc hiệu"
        cells:
          cd:
            - "Không nội soi, hoặc kiểm tra sau tiệt trừ"
          xn:
            - { k: CLS, t: "Hơi thở: > 90%; > 90%" }
            - { k: CLS, t: "Kháng nguyên phân: > 90%; > 90%" }
            - { k: CLS, t: "Huyết thanh IgG: > 80%; > 90%. Kháng thể nước tiểu: 85%; 90%" }
          ld:
            - "Không dùng huyết thanh để theo dõi sau điều trị"
            - "Trẻ em, thai phụ: ưu tiên C13 hơn C14*"
      - name: "Zollinger–Ellison"
        cells:
          cd:
            - "Loét vị trí bất thường, kháng trị, tiêu chảy, tăng calci máu"
          xn:
            - { k: CLS, t: "Gastrin đói, pH dạ dày" }
            - { k: CLS, t: "Xạ hình somatostatin phối hợp siêu âm nội soi: độ nhạy 93%" }
          ld:
            - "PPI cũng làm tăng gastrin"
      - name: "Ác tính"
        cells:
          cd:
            - "Dấu cảnh báo, loét bờ không đều"
          xn:
            - { k: CLS, t: "Nội soi sinh thiết" }
          ld:
            - "Không dựa vào triệu chứng để loại trừ"
      - name: "Trào ngược khó chẩn đoán"
        cells:
          cd:
            - "Còn triệu chứng dù dùng PPI; nuốt nghẹn"
          xn:
            - { k: CLS, t: "Đo pH 24 giờ, đo trở kháng" }
            - { k: CLS, t: "X-quang thực quản cản quang" }
            - { k: CLS, t: "Đo áp lực thực quản độ phân giải cao khi nghi co thắt tâm vị*" }
          ld:
            - "Sinh thiết để phân biệt viêm thực quản bạch cầu ái toan"
      - name: "Mật – tụy"
        cells:
          cd:
            - "Đau hạ sườn phải, đau kiểu tụy, phân mỡ"
          xn:
            - { k: CLS, t: "Siêu âm, CT bụng" }
          ld:
            - "Siêu âm ít giá trị với ống tiêu hóa"
      - name: "Thiếu máu ruột mạn"
        cells:
          cd:
            - "Đau sau ăn, sụt cân, hút thuốc nhiều, xơ vữa"
          xn:
            - { k: CLS, t: "Chụp mạch máu" }
          ld: "chưa nêu"
      - name: "Bệnh toàn thân"
        cells:
          cd:
            - "Khó tiêu chưa rõ nguyên nhân"
          xn:
            - { k: CLS, t: "Đường huyết, chức năng tuyến giáp, calci, cortisol*" }
          ld:
            - "Đái tháo đường, tuyến giáp, cường cận giáp, suy thượng thận, mô liên kết"
```

### Ghi chú

**Nguồn đối chiếu**

- Bài 13: Hình 13.1, 13.4; Bảng 13.1–13.3; câu lượng giá và tình huống.
- Bài 4, 5, 10; TCVĐ Bài 1, 7.

**Điểm cần đối chiếu trong tài liệu**

- Bài ghi khoảng 80% người bệnh loét có đau thượng vị, nhưng cũng ghi khoảng 70% loét không triệu chứng. Mình không đưa con số 70% vào bảng.
- Đau ngực vừa được xếp điển hình vừa không điển hình. Mình lấy ợ nóng, ợ trớ làm triệu chứng điển hình.
- Nuốt khó, nuốt đau, khàn tiếng, ho kéo dài nằm ở cả nhóm không điển hình và nhóm cảnh báo. Nên ưu tiên xử lý như dấu cảnh báo.
- Sơ đồ Montreal in hai nhãn «Hội chứng gây triệu chứng». Bản gốc tách hội chứng triệu chứng với hội chứng có tổn thương thực quản*.
- Ngưỡng gastrin «1.000 pg/mL» thiếu dấu bất đẳng thức. Độ nhạy 5–9% của tiêu chuẩn này cần xem lại.
- Bài nói đo trở kháng giúp chẩn đoán rối loạn vận động; phương tiện chuẩn là đo áp lực thực quản*.
- Kháng nguyên phân yêu cầu ngưng kháng sinh 8 tuần, trong khi quy định chung là 4 tuần. Bảng giữ theo bài.
- Loét dạ dày phát hiện trên X-quang: bài khuyên nội soi nhưng có thể trì hoãn sau 12 tuần điều trị. Nên nội soi sinh thiết sớm*.
- Mốc Los Angeles trong bài bỏ sót đúng 5 mm và 75%. Bản gốc là A ≤ 5 mm, D ≥ 75%*.
- Câu lượng giá 1 bị lỗi đề. Đáp án huyết thanh không khẳng định được tình trạng đang nhiễm.

**Danh mục cần kiểm chứng**

- Bảng 1 B: không nội soi khi nghi thủng; xử lý chẩn đoán ở hẹp môn vị; theo dõi loét do stress.
- Bảng 2, nhóm bệnh: mốc Rome IV.
- Bảng 2, thể trào ngược: nhóm liên quan «đề xuất».
- Bảng 2, nguyên nhân loét: ngưỡng gastrin, đồng nhiễm H. pylori, nhiễu do stress, an toàn khi ngưng PPI.
- Bảng 3b: tiêu chuẩn khẳng định loét lành; sinh thiết âm tính.
- Bảng 4 B: C13 ở trẻ em và thai phụ; đo áp lực thực quản; cortisol.

**Thể không lập cột:** viêm dạ dày, ợ nóng chức năng, loét do bệnh Crohn. Biến chứng loét đã đặt ở Bảng 1 B.

**Bước tiếp theo:** có thể tách riêng ma trận «biến chứng loét dạ dày – tá tràng» nếu bạn muốn ôn sâu phần cấp cứu.

File `nhan-benh` trong project khác bản bạn gửi lúc nãy (bản gửi có thêm quy tắc xu hướng và «Phải sửa khi»), nên phần 2 mình theo bản bạn gửi.

## Bảng 5. Cận lâm sàng theo vai trò

```matrix
title: "Bảng 5. Cận lâm sàng theo vai trò"
filters: [cls]
layout: { head: 92, min: 640 }
sections:
  - title: "1. Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Hồng cầu (Hb, Hct, MCV)"
        cells:
          y:
            - { cls: md, t: "Mất máu nặng đến mức nào? Hb, Hct giảm nhiều → biến chứng xuất huyết nặng, ưu tiên hồi sức*" }
            - { cls: td, t: "Còn chảy máu tiếp diễn không? Hb, Hct giảm qua các lần đo → đánh giá lại xuất huyết ngay" }
            - { cls: md, t: "Có mất máu mạn không? Thiếu máu thiếu sắt → dấu cảnh báo, tìm loét chảy rỉ rả hoặc ung thư" }
          thay:
            - "Giờ đầu chưa phản ánh đúng lượng máu mất; dựa vào mạch, huyết áp (TCVĐ, Bài 7)"
      - name: "Bạch cầu"
        cells:
          y:
            - { cls: md, t: "Có biến chứng kèm nhiễm khuẩn không? Bạch cầu tăng cùng đau bụng, sốt → tìm thủng, viêm phổi hít*" }
          thay: "chưa nêu"
      - name: "Tiểu cầu"
        cells:
          y:
            - { cls: pb, t: "Có bệnh gan nền không? Tiểu cầu giảm → nghĩ xơ gan, chảy máu do tăng áp cửa (Bài 12)" }
          thay: "chưa nêu"
  - title: "2. Đánh giá chức năng gan"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "AST, ALT, bilirubin"
        cells:
          y:
            - { cls: pb, t: "Đau thượng vị có do gan mật không? Men gan, bilirubin tăng → chuyển hướng bệnh gan mật (Bài 10, 11)" }
          thay:
            - "Mức tăng men gan tương quan kém với mức tổn thương (Bài 10)"
      - name: "Albumin"
        cells:
          y:
            - { cls: pb, t: "Có bệnh gan mạn làm đổi nguồn chảy máu không? Albumin giảm → nghĩ xơ gan, giãn tĩnh mạch (Bài 12)" }
          thay:
            - "Giảm còn do suy dinh dưỡng, mất qua thận hoặc ruột (Bài 10)"
  - title: "3. Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "BUN, creatinin"
        cells:
          y:
            - { cls: md, t: "Đã có tổn thương thận cấp chưa? Creatinin tăng ≥ 0,3 mg/dL trong 48 giờ hoặc ≥ 1,5 lần nền trong 7 ngày → rà dịch và thuốc (Bài 17)" }
            - { cls: pb, t: "BUN tăng không tương xứng creatinin? → giảm tưới máu hoặc máu trong ống tiêu hóa*" }
          thay:
            - "BUN/creatinin > 20 cũng gặp ở tổn thương thận cấp trước thận (Bài 17)"
      - name: "Natri, kali, clo, magnesi"
        cells:
          y:
            - { cls: md, t: "Nôn, tiêu chảy có gây rối loạn điện giải không? Hạ kali → bù, theo dõi nhịp tim*" }
            - { cls: td, t: "Dùng PPI kéo dài có gây tác dụng phụ không? Hạ magnesi → bù, xem lại chỉ định PPI*" }
          thay: "chưa nêu"
      - name: "Calci máu"
        cells:
          y:
            - { cls: nn, t: "Loét có do Zollinger–Ellison hoặc nguyên nhân chuyển hóa không? Loét hay khó tiêu kèm tăng calci → định lượng gastrin, xét cường cận giáp" }
          thay: "chưa nêu"
  - title: "4. Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Nội soi tiêu hóa trên"
        cells:
          y:
            - { cls: cd, t: "Có loét hoặc viêm thực quản trào ngược không? Mất chất qua lớp cơ niêm, vết trợt thực quản → xác lập chẩn đoán" }
            - { cls: pb, t: "Loét lành hay ung thư? Bờ dày, nhô cao, nếp niêm mạc cụt → sinh thiết" }
            - { cls: md, t: "Tổn thương nặng đến đâu? Viêm thực quản độ A–D theo Los Angeles; Forrest, máu đang chảy → phân tầng, chỉ định can thiệp" }
            - { cls: nn, t: "Vị trí, số ổ loét gợi ý nguyên nhân gì? Loét D2, hỗng tràng → tìm Zollinger–Ellison; đa ổ, nhiều hình dạng → nghĩ NSAID (Bài 13)" }
            - { cls: td, t: "Loét đã lành chưa? Ổ loét nhỏ dần khoảng 3 mm mỗi tuần → tiếp tục hoặc đổi hướng điều trị" }
          thay:
            - "Độ nhạy với loét khoảng 90%, tùy vị trí và người soi"
            - "Chỉ khoảng 1/3 bệnh trào ngược có tổn thương: bình thường không loại trừ"
            - "Không soi an toàn được: X-quang dạ dày cản quang"
      - name: "X-quang dạ dày cản quang"
        cells:
          y:
            - { cls: cd, t: "Có loét không khi không soi được? Ổ đọng thuốc → nghĩ loét; loét dạ dày cần nội soi loại trừ ung thư*" }
          thay:
            - "Đối quang kép phát hiện khoảng 80% loét tá tràng"
            - "Dương tính giả do baryt đọng giữa nếp niêm mạc"
            - "Không dùng baryt khi nghi thủng (Bài 10)"
      - name: "X-quang thực quản cản quang"
        cells:
          y:
            - { cls: pb, t: "Trào ngược hay rối loạn vận động? Hình ảnh co thắt tâm vị, co thắt lan tỏa → chuyển hướng" }
          thay: "chưa nêu"
      - name: "X-quang ngực, bụng không chuẩn bị"
        cells:
          y:
            - { cls: md, t: "Loét đã thủng chưa? Liềm hơi dưới hoành → hội chẩn ngoại khẩn*" }
          thay:
            - "Phim ngực thẳng thấy liềm hơi tốt hơn phim bụng (Bài 10)"
      - name: "CT bụng"
        cells:
          y:
            - { cls: md, t: "Có biến chứng thủng không? Khí, dịch ngoài lòng ống → xử trí ngoại khoa khẩn*" }
            - { cls: pb, t: "Đau có do bệnh khác không? Tổn thương mật tụy → đổi hướng" }
            - { cls: nn, t: "U gastrin ở đâu? Khối trong tam giác u gastrin → định vị" }
          thay:
            - "Xạ hình somatostatin nhạy hơn CT khi tìm u gastrin"
      - name: "MRI"
        cells:
          y:
            - { cls: nn, t: "U gastrin ở đâu? Khối ở tụy → định vị u*" }
            - { cls: md, t: "U gastrin đã lan rộng chưa? Tổn thương ở gan → đánh giá phạm vi bệnh*" }
          thay:
            - "Kém nhạy hơn xạ hình somatostatin"
      - name: "Siêu âm bụng"
        cells:
          y:
            - { cls: pb, t: "Có bệnh gan mật tụy giải thích đau không? Sỏi mật, tổn thương gan, tụy → đổi hướng" }
          thay:
            - "Ít vai trò với bệnh ống tiêu hóa"
            - "Bụng nhiều hơi làm khó khảo sát (Bài 10)"
      - name: "Siêu âm nội soi"
        cells:
          y:
            - { cls: nn, t: "U gastrin ở đâu? Khối ở đầu, thân tụy, thành tá tràng → định vị" }
            - { cls: md, t: "U đang ở giai đoạn nào? Kích thước, mức xâm lấn → phân giai đoạn trước mổ*" }
          thay:
            - "Phối hợp xạ hình somatostatin: độ nhạy 93%"
      - name: "Xạ hình thụ thể somatostatin"
        cells:
          y:
            - { cls: nn, t: "U gastrin ở đâu? Ổ tăng bắt xạ → định vị u" }
          thay:
            - "Chưa có ở Việt Nam"
      - name: "Chụp mạch máu"
        cells:
          y:
            - { cls: md, t: "Chảy máu không kiểm soát được từ đâu? Thuốc thoát mạch → định vị, thuyên tắc (Bài 10)" }
            - { cls: pb, t: "Đau sau ăn có do thiếu máu ruột mạn không? Hẹp động mạch mạc treo → đổi hướng" }
          thay:
            - "Chỉ thấy thoát mạch khi tốc độ chảy ≥ 0,5–1 mL/phút (Bài 10)"
  - title: "5. Xét nghiệm"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Urease nhanh"
        cells:
          y:
            - { cls: nn, t: "Loét có do H. pylori không? Dương tính trên mẫu sinh thiết → ghi nguyên nhân loét" }
          thay:
            - "Độ nhạy 80–95%, độ đặc hiệu 95–100%"
            - "PPI, kháng sinh, bismuth gây âm tính giả"
            - "Loét chảy máu mà âm tính: thêm xét nghiệm khác"
      - name: "Mô bệnh học"
        cells:
          y:
            - { cls: pb, t: "Có ung thư không? Tế bào ác tính → chuyển hướng ung thư" }
            - { cls: md, t: "Trào ngược đã biến chứng Barrett chưa? Biến đổi biểu mô thực quản → xác nhận biến chứng" }
            - { cls: nn, t: "Có H. pylori không? Thấy vi khuẩn → ghi nguyên nhân" }
            - { cls: pb, t: "Có viêm thực quản bạch cầu ái toan không? Thâm nhiễm ái toan → đổi hướng" }
          thay:
            - "Với H. pylori: độ nhạy 80–90%, độ đặc hiệu > 95%, tùy người đọc và cách nhuộm"
            - "Không giúp xác lập bệnh trào ngược"
      - name: "Nuôi cấy H. pylori"
        cells:
          y:
            - { cls: td, t: "Còn nhạy kháng sinh nào? Sau 2 lần tiệt trừ thất bại, làm kháng sinh đồ → chọn kháng sinh" }
          thay:
            - "Độ nhạy 83%, độ đặc hiệu 100%"
            - "Tốn thời gian, đắt, tùy kinh nghiệm"
      - name: "Hơi thở C13 hoặc C14"
        cells:
          y:
            - { cls: nn, t: "Đang nhiễm H. pylori không? Dương tính → ghi nguyên nhân" }
            - { cls: td, t: "Đã tiệt trừ được chưa? Âm tính sau khi ngưng thuốc đủ lâu → đạt" }
          thay:
            - "Độ nhạy, độ đặc hiệu đều > 90%"
            - "Ngưng kháng sinh, bismuth ≥ 4 tuần; PPI ≥ 2 tuần"
            - "C14 mang liều phóng xạ thấp"
      - name: "Kháng nguyên trong phân"
        cells:
          y:
            - { cls: nn, t: "Đang nhiễm H. pylori không? Dương tính → ghi nguyên nhân" }
            - { cls: td, t: "Đã tiệt trừ được chưa? Âm tính đúng điều kiện → đạt" }
          thay:
            - "Độ nhạy, độ đặc hiệu đều > 90%"
            - "Kiểm tra sau tiệt trừ kém chính xác hơn hơi thở"
            - "Ngưng kháng sinh ≥ 8 tuần"
      - name: "Huyết thanh H. pylori"
        cells:
          y:
            - { cls: nn, t: "Đã từng phơi nhiễm chưa? Kháng thể dương tính → chỉ để tầm soát, cần xét nghiệm khác khẳng định hiện nhiễm" }
          thay:
            - "Độ nhạy > 80%, độ đặc hiệu > 90%"
            - "Không dùng sau điều trị tiệt trừ"
      - name: "Đo pH thực quản 24 giờ"
        cells:
          y:
            - { cls: cd, t: "Triệu chứng còn dù dùng PPI có do trào ngược acid không? Phơi nhiễm acid bất thường → xác nhận*" }
          thay:
            - "Không chỉ định thường quy, chỉ một số cơ sở trong nước thực hiện"
      - name: "Đo trở kháng thực quản"
        cells:
          y:
            - { cls: pb, t: "Nội soi bình thường, nuốt nghẹn: có phải trào ngược không? Các đợt trào ngược gắn với triệu chứng → ủng hộ*" }
          thay:
            - "Không chỉ định thường quy"
      - name: "Đo áp lực thực quản"
        cells:
          y:
            - { cls: pb, t: "Có rối loạn vận động giống trào ngược không? Kiểu co thắt tâm vị → chuyển hướng*" }
          thay: "chưa nêu"
      - name: "Gastrin đói và pH dạ dày"
        cells:
          y:
            - { cls: cd, t: "Có Zollinger–Ellison không? Gastrin > 1.000 pg/mL kèm pH < 2,0 → ủng hộ chẩn đoán, định vị u*" }
            - { cls: nn, t: "Loét kháng trị, không H. pylori, không NSAID có do tăng tiết gastrin không? Gastrin đói tăng kèm tăng tiết acid → tìm u gastrin (Bài 13)" }
          thay:
            - "Độ nhạy của tiêu chuẩn thấp (bài ghi 5–9%)"
            - "Khoảng 40% người bệnh có gastrin < 500 pg/mL, mức này kém đặc hiệu"
            - "Ngưng PPI ≥ 1 tuần; tăng còn do viêm teo, suy thận, tắc dạ dày"
      - name: "Kích thích secretin"
        cells:
          y:
            - { cls: cd, t: "Gastrin chưa kết luận được? Đáp ứng dương tính với secretin → thiết lập Zollinger–Ellison" }
          thay:
            - "Độ nhạy cao, ít tác dụng phụ"
            - "Chưa có ở Việt Nam"
      - name: "Điện tâm đồ"
        cells:
          y:
            - { cls: pb, t: "Đau ngực, thượng vị có do tim không? ST chênh, sóng T đảo mới → xử trí theo hội chứng mạch vành cấp (Bài 4)" }
          thay:
            - "Cần đo lặp lại khi còn đau (Bài 4)"
      - name: "Troponin tim"
        cells:
          y:
            - { cls: pb, t: "Đau thượng vị có phải nhồi máu cơ tim không? Tăng và/hoặc giảm, ≥ 1 giá trị > bách phân vị 99, kèm bằng chứng thiếu máu → nhồi máu cơ tim (Bài 4)" }
            - { cls: lt, t: "Loại nhồi máu cơ tim được chưa? Đạt tiêu chuẩn loại trừ của phác đồ 0/1 hoặc 0/2 giờ → loại nhồi máu, chưa loại đau thắt ngực (Bài 4)" }
          thay:
            - "Ngưỡng tùy loại xét nghiệm"
            - "Lấy quá sớm có thể chưa tăng (Bài 4)"
      - name: "Đông máu (prothrombin, INR)"
        cells:
          y:
            - { cls: nn, t: "Có rối loạn đông máu góp phần chảy máu không? INR tăng → tìm bệnh gan, thuốc kháng đông" }
          thay:
            - "Không đánh giá chính xác nguy cơ chảy máu ở xơ gan (Bài 10)"
      - name: "Amylase, lipase"
        cells:
          y:
            - { cls: pb, t: "Đau thượng vị có do tụy không? Men tụy tăng phù hợp lâm sàng → đổi hướng*" }
          thay: "chưa nêu"
      - name: "Đường huyết, TSH"
        cells:
          y:
            - { cls: nn, t: "Khó tiêu có do bệnh toàn thân không? Đái tháo đường, bệnh tuyến giáp → điều chỉnh hướng tìm nguyên nhân" }
          thay: "chưa nêu"
```

## Phần 2. Nhận bệnh và theo dõi tiếp

Danh sách A và Bảng 1 ở bản trên giữ nguyên, chỉ mở thêm Bảng 5 ở bước 5 và 6. Bảng 2 xuất lại để dẫn sang mục theo dõi của Bảng 5.

```matrix
title: "Bảng 2. Không đỡ và rà phác đồ"
layout: { head: 92, min: 640 }
sections:
  - title: "1. Vì sao không đỡ"
    columns:
      - { id: gy, label: "Gợi ý" }
      - { id: vl, label: "Việc cần làm" }
    rows:
      - name: "Sai chẩn đoán"
        cells:
          gy:
            - "Ợ nóng không giảm dù dùng PPI, thực quản bình thường"
            - "Đau liên quan gắng sức, hoặc có dấu cảnh báo"
          vl:
            - "Đau ngực chưa loại trừ mạch vành: xử trí ngay theo Bài 4"
            - "Mở lại Bảng 3 và Bảng 5 phần 1 để xét lại chẩn đoán"
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          gy:
            - "Còn H. pylori; còn dùng NSAID, aspirin"
            - "Còn hút thuốc, rượu bia, thừa cân"
            - "Loét kháng trị, vị trí lạ, kèm tiêu chảy"
          vl:
            - "Rà tiền căn thuốc và kết quả kiểm tra tiệt trừ"
            - "Loét kháng trị: xét Zollinger–Ellison theo Bảng 2 phần 1"
            - "Loét do stress: kiểm soát bệnh nền"
      - name: "Biến chứng mới"
        cells:
          gy:
            - "Nôn máu, phân đen trở lại; đau đột ngột"
            - "Nôn sau ăn, nuốt khó"
          vl:
            - "Xử trí ngay theo Bảng 1 B phần 1, không chờ đủ mốc"
            - "Hội chẩn khẩn nội soi hoặc ngoại khoa theo biến chứng*"
      - name: "Điều trị chưa đủ"
        cells:
          gy:
            - "Uống không đều, ngưng sớm"
            - "Triệu chứng trở lại sau khi ngưng PPI"
          vl:
            - "Đối chiếu thuốc thực dùng và số ngày đã dùng"
            - "Liều và thời gian chuẩn: chưa nêu"
  - title: "2. Rà phác đồ"
    columns:
      - { id: ck, label: "Cần kiểm" }
      - { id: ps, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          ck:
            - "H. pylori đã được xét nghiệm đúng điều kiện chưa"
            - "NSAID, aspirin còn dùng không"
            - "Theo dõi: Bảng 5 phần 1, hàng hơi thở và kháng nguyên phân"
          ps:
            - "Loét có H. pylori dương tính chưa điều trị: bắt đầu tiệt trừ*"
            - "Còn dùng NSAID khi đang loét: ngưng NSAID*"
            - "Tiệt trừ thất bại 2 lần: cấy, chọn kháng sinh theo kháng sinh đồ"
            - "Loét do stress: điều trị bệnh nền"
      - name: "Thuốc chính"
        cells:
          ck:
            - "Tên thuốc, ngày bắt đầu, số ngày đã dùng, tuân trị"
            - "Theo dõi: triệu chứng ở Bảng 1; Bảng 5 phần 1, hàng nội soi"
          ps:
            - "Còn triệu chứng dù dùng PPI: xét lại chẩn đoán; đổi liều hay đổi thuốc chưa nêu"
            - "Chuẩn bị kiểm tra H. pylori: ngưng PPI ≥ 2 tuần; kháng sinh, bismuth ≥ 4 tuần (kháng nguyên phân: kháng sinh ≥ 8 tuần)"
            - "Loét vừa chảy máu hoặc nghi Zollinger–Ellison: không ngưng PPI chỉ để xét nghiệm, hội chẩn chuyên khoa*"
      - name: "Dịch và hỗ trợ cơ quan"
        cells:
          ck:
            - "Dịch và máu đã truyền"
            - "Theo dõi: Bảng 5 phần 1, hàng hồng cầu, thận, điện giải"
          ps:
            - "Còn dấu mất máu, tụt huyết áp: bù thể tích ngay, hội chẩn khẩn nội soi*"
            - "Ngưỡng truyền máu: chưa nêu"
      - name: "Thuốc nền và tương tác"
        cells:
          ck:
            - "NSAID, aspirin, kháng đông, corticoid (TCVĐ, Bài 7)"
            - "Chẹn kênh calci, kháng cholinergic, bisphosphonat, tetracyclin, kali"
            - "Clopidogrel nếu đang dùng PPI (tương tác)*"
          ps:
            - "Đang chảy máu mà dùng aspirin, kháng đông: hội chẩn tim mạch khẩn về ngưng và dùng lại*"
            - "Trào ngược nặng lên do thuốc: thay thuốc cùng bác sĩ kê đơn*"
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          ck:
            - "Kết quả nội soi: vị trí, kích thước, Forrest, đã cầm máu chưa"
            - "Kết quả sinh thiết, CLO-test còn chờ"
          ps:
            - "Chảy máu lại sau cầm máu: hội chẩn khẩn nội soi lại, can thiệp mạch hoặc ngoại khoa*"
            - "Loét dạ dày chưa có mô bệnh học: không ghi là lành tính, hoàn tất theo Bảng 3b phần 1"
      - name: "Mốc và người quyết định"
        cells:
          ck:
            - "Ngày khởi phát, ngày bắt đầu PPI và tiệt trừ"
            - "Lịch kiểm tra tiệt trừ, nội soi lại"
            - "Ai quyết định bước tiếp theo"
          ps:
            - "Loét dạ dày chỉ thấy trên X-quang: đặt lịch nội soi, không để quá lâu*"
            - "Người quyết định: chưa nêu"
```

### Ghi chú

- **Bảng 5 thay mục B của Bảng 4** (cận lâm sàng theo hướng bệnh nguyên). Bạn xoá mục B để khỏi trùng.
- **Sửa một chỗ sai của mình:** bản trước ghi «muộn nhất sau 12 tuần». Bài 13 viết là có thể *hoãn* nội soi đến sau 12 tuần điều trị nếu không có dấu cảnh báo. Mình khuyên không hoãn lâu*.
- **Cần kiểm chứng:** các mục `*`, nhất là ngưỡng gastrin, đo pH, đo trở kháng, đo áp lực thực quản và các xử trí cấp ở phần 2.
- **Nguồn:** Bài 13 là chính; thêm Bài 4, 10, 11, 12, 17 và TCVĐ Bài 7.
