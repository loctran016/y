## Tiếp cận hội chứng

### Xác định hội chứng và mức độ khẩn

```matrix
title: "Bảng 1. Xác định hội chứng và mức độ khẩn"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
note: "«Odds» là cách ghi của Bài 8, tài liệu không nói rõ là LR hay OR. Dấu * là ý chưa có trong tài liệu."
sections:
  - title: "A. Xác định hội chứng"
    columns:
      - { id: ls, label: "Lâm sàng" }
      - { id: cls, label: "Cận lâm sàng" }
    rows:
      - name: "Tiêu chuẩn xác định"
        cells:
          ls:
            - { t: "Khó thở (thường thì thở ra), khò khè hoặc thở rít" }
            - { t: "Ứ khí ở phổi, ran rít, ran ngáy" }
          cls:
            - { t: "Hô hấp ký: FEV1/FVC < 0,7 hoặc dưới LLN" }
            - { t: "Đường cong lưu lượng thể tích: định vị tắc nghẽn" }
      - name: "Dấu hiệu có giá trị chẩn đoán cao"
        cells:
          ls:
            - { t: "Có 3–4 triệu chứng tắc nghẽn: odds tăng 60–200 lần" }
            - { t: "Ran nổ đầu thì hít vào (odds 14–20), mất diện đục tim (16), gõ vang hai bên (9,5)" }
            - { t: "Dấu Hoover: nhạy 58%, đặc hiệu 86% (odds 5); thở chúm môi (5)" }
            - { t: "Thở ra gắng sức > 6 giây (nhạy) hoặc > 9 giây (đặc hiệu)" }
          cls:
            - { t: "Xương đòn di chuyển > 5 mm ứng với FEV1 < 600 mL (dấu khám, đối chiếu hô hấp ký)" }
      - name: "Phân biệt ban đầu"
        cells:
          ls:
            - { t: "Suy tim, phù phổi (hen tim)" }
            - { t: "Khò khè thanh quản do cảm xúc (giả hen)" }
          cls:
            - { t: "X quang gần bình thường: ít nghĩ viêm phổi, lao, u; nghĩ tắc nghẽn hoặc thuyên tắc phổi" }
            - { t: "FEV1/FVC bình thường kèm thể tích giảm: nghĩ rối loạn hạn chế*" }
  - title: "B. Tình trạng đe dọa tính mạng"
    columns:
      - { id: nhan, label: "Nhận diện" }
      - { id: huong, label: "Định hướng tiếp theo" }
    rows:
      - name: "Dấu hiệu chung"
        sub: "TCVĐ Bài 3"
        dot: red
        cells:
          nhan:
            - { k: LS, t: "Nhịp thở > 30, mạch > 120, SpO2 < 90%, co kéo cơ phụ, không nói được thành câu" }
            - { k: LS, t: "Nguy cơ ngưng thở: rối loạn tri giác, xanh tím, không hít thở nổi" }
          huong:
            - { t: "Bảo đảm đường thở và oxy trước, hỏi bệnh và khám chi tiết sau" }
            - { k: CLS, t: "Khí máu động mạch; PaCO2 «bình thường» khi đang thở nhanh là dấu sắp suy hô hấp" }
      - name: "Tắc đường thở trung tâm"
        dot: red
        cells:
          nhan:
            - { k: LS, t: "Thở rít, thở nhanh, không đáp ứng giãn phế quản hít" }
          huong:
            - { t: "Đặt nội khí quản hoặc mở khí quản" }
      - name: "Sốc phản vệ"
        dot: red
        cells:
          nhan:
            - { k: LS, t: "Sau thức ăn, thuốc, côn trùng đốt: mề đay, phù, thở rít, tụt huyết áp" }
          huong:
            - { t: "Adrenalin ngay, không chờ cận lâm sàng" }
      - name: "Dị vật đường thở"
        dot: red
        cells:
          nhan:
            - { k: LS, t: "Hội chứng xâm nhập; ngạt nếu tắc hoàn toàn" }
          huong:
            - { t: "Lấy dị vật; nội soi phế quản khi nghi ngờ (TCVĐ)" }
      - name: "Cơn hen nặng"
        sub: "TCVĐ Bài 3"
        dot: red
        cells:
          nhan:
            - { k: LS, t: "Nói ngắt quãng, co kéo, vã mồ hôi, kích thích, kém đáp ứng điều trị" }
            - { k: LS, t: "Báo động ngưng thở: mệt lả, xanh tím, lơ mơ, lồng ngực im lặng*" }
          huong:
            - { t: "Cấp cứu giãn phế quản, sẵn sàng hỗ trợ thông khí" }
      - name: "Đợt cấp COPD đe dọa"
        dot: red
        cells:
          nhan:
            - { k: LS, t: "Nhịp thở > 30, dùng cơ phụ, thay đổi tri giác cấp" }
            - { k: CLS, t: "pH ≤ 7,25, PaCO2 > 60 mmHg, hoặc cần FiO2 > 40%" }
          huong:
            - { t: "Hỗ trợ thông khí, chuyển hồi sức*" }
  - title: "C. Các trục phân loại"
    columns:
      - { id: the, label: "Các thể" }
      - { id: cancu, label: "Căn cứ phân loại" }
    rows:
      - name: "Vị trí"
        cells:
          the:
            - { t: "Ngoài lồng ngực; đường lớn trong lồng ngực; đường dẫn khí nhỏ" }
          cancu:
            - { t: "Thì khó thở, loại tiếng thở, nơi nghe rõ nhất" }
      - name: "Phân bố"
        cells:
          the:
            - { t: "Khu trú hoặc lan tỏa; đối xứng hoặc không" }
          cancu:
            - { t: "Nghe phổi, hình ảnh học" }
      - name: "Tính chất tắc"
        cells:
          the:
            - { t: "Cố định hoặc thay đổi theo thì hô hấp" }
            - { t: "Hồi phục hoặc không hồi phục" }
          cancu:
            - { t: "Đường cong lưu lượng thể tích" }
            - { t: "Test giãn phế quản" }
      - name: "Diễn tiến"
        cells:
          the:
            - { t: "Cấp, mạn, hoặc đợt cấp trên nền mạn" }
          cancu:
            - { t: "Cấp: vài giờ đến vài ngày; mạn: trên 4–8 tuần (TCVĐ)" }
      - name: "Mức độ"
        cells:
          the:
            - { t: "Không suy hô hấp; suy hô hấp; đe dọa tính mạng" }
          cancu:
            - { t: "Lâm sàng và khí máu động mạch" }
```

### Phân thể và tiêu chuẩn chẩn đoán

```matrix
title: "Bảng 2. Hội chứng tắc nghẽn hô hấp dưới: phân thể và tiêu chuẩn chẩn đoán"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
tabs:
  - label: "Vị trí tắc nghẽn"
    sub: "Định hướng cấp cứu và bệnh nguyên"
    default: true
    caption: "Chung: khò khè hoặc thở rít, ran rít, ran ngáy, ứ khí ở phổi. X quang ngực thẳng cho mọi bệnh nhân. Đánh giá suy hô hấp bằng lâm sàng và/hoặc khí máu; có suy hô hấp thì xử trí trước."
    columns:
      - { id: ngoai, label: "Ngoài lồng ngực", sub: "Thanh quản, khí quản đoạn ngoài", dot: red }
      - { id: lon, label: "Đường lớn trong lồng ngực", sub: "Khí phế quản > 2 mm", dot: amber }
      - { id: nho, label: "Đường dẫn khí nhỏ", sub: "Phế quản < 2 mm", dot: amber }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          ngoai:
            - { k: LS, t: "Thở rít (stridor) đơn âm thì hít vào" }
            - { k: LS, t: "Nghe rõ nhất ở cổ và khí quản" }
          lon:
            - { k: LS, t: "Khò khè liên tục cả hai thì" }
            - { k: LS, t: "Nghe rõ ở cổ, trước ngực, khoảng liên bả cột sống" }
          nho:
            - { k: LS, t: "Ran rít, ran ngáy thì thở ra, lan tỏa hai phế trường" }
            - { k: LS, t: "Ứ khí: gõ vang, giảm rung thanh và âm phế bào" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          ngoai:
            - { k: LS, t: "Thở rít, thở nhanh, không đáp ứng thuốc giãn phế quản hít" }
            - { k: LS, t: "Bối cảnh sốc phản vệ" }
          lon:
            - { k: LS, t: "Suy hô hấp không đáp ứng thuốc giãn phế quản: nghi tắc đường thở trung tâm" }
          nho:
            - { k: LS, t: "Suy hô hấp trong đợt cấp hen hoặc COPD" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          ngoai:
            - { k: LS, t: "Khó thở thì hít vào, hít vào dài hơn thở ra" }
            - { k: LS, t: "Thường ngồi ngửa đầu ra sau" }
          lon:
            - { k: LS, t: "Tiếng khò khè có thể đơn âm, ít đổi giữa hai thì" }
            - { k: LS, t: "Khu trú cố định một vùng: dị vật, u một nhánh phế quản" }
          nho:
            - { k: LS, t: "Khó thở thì thở ra, khò khè đa âm ngoại vi, đối xứng" }
            - { k: LS, t: "Ngồi cúi ra trước (tư thế ba chân), thở chúm môi" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          ngoai:
            - { k: CLS, t: "Đường cong lưu lượng thể tích" }
            - { k: CLS, t: "Nội soi đường thở" }
          lon:
            - { k: CLS, t: "CT lát mỏng, tái tạo khí đạo" }
            - { k: CLS, t: "Nội soi phế quản: vị trí, độ dài đoạn hẹp, sinh thiết" }
          nho:
            - { k: CLS, t: "Hô hấp ký kèm test giãn phế quản" }
            - { k: CLS, t: "CT: thành phế quản dày, khí phế thũng, hình khảm (viêm tiểu phế quản)" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          ngoai:
            - { k: CLS, t: "Kiểu tắc nghẽn thay đổi ngoài lồng ngực, hoặc cố định" }
            - { k: CLS, t: "Tắc thay đổi ngoài lồng ngực: dẹt nhánh hít vào*" }
            - { k: CLS, t: "P(A-a)O2 thường bình thường" }
          lon:
            - { k: CLS, t: "Kiểu tắc nghẽn thay đổi trong lồng ngực, hoặc cố định" }
            - { k: CLS, t: "Thay đổi trong ngực: dẹt nhánh thở ra; cố định: dẹt cả hai*" }
            - { k: CLS, t: "P(A-a)O2 thường bình thường" }
          nho:
            - { k: CLS, t: "FEV1/FVC < 0,7 hoặc dưới giới hạn dưới bình thường (LLN)" }
            - { k: CLS, t: "P(A-a)O2 tăng hoặc DLCO giảm: hướng đến đường nhỏ hoặc nhu mô" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          ngoai:
            - { t: "Sốc phản vệ, phù thanh quản, viêm trên nắp thanh môn" }
            - { t: "Liệt hoặc loạn vận động dây thanh, u, áp xe sau hầu [bổ sung từ Bệnh học]" }
          lon:
            - { t: "Dị vật, hẹp hoặc nhuyễn khí quản" }
            - { t: "U đường thở, bướu cổ xâm lấn [bổ sung từ Bệnh học]" }
          nho:
            - { t: "Hen, COPD" }
            - { t: "Giãn phế quản, viêm tiểu phế quản [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          ngoai:
            - { t: "Stridor đơn âm dễ nhầm khò khè: phân biệt bằng cường độ, thì, vị trí" }
            - { t: "Khò khè thanh quản do cảm xúc (giả hen)" }
          lon:
            - { t: "Khò khè kèm ho ra máu hoặc hít dị vật: tìm nguyên nhân ngoài hen, COPD" }
          nho:
            - { t: "Phù phổi, thuyên tắc phổi, hít sặc cũng gây khò khè" }
            - { t: "Khám kém nhạy, thường chỉ bất thường khi FEV1 < 50%" }
  - label: "Hen và COPD"
    sub: "Tắc nghẽn dao động hay dai dẳng"
    caption: "Bằng chứng dao động khác của hen: sau 4 tuần điều trị kháng viêm FEV1 tăng > 12% và > 200 mL (hoặc PEF > 20%); gắng sức làm FEV1 giảm > 10% và 200 mL; giữa các lần khám FEV1 thay đổi > 12% và > 200 mL. DLCO: hen bình thường hoặc tăng, viêm phế quản mạn bình thường, khí phế thũng giảm."
    columns:
      - { id: hen, label: "Hen", sub: "Dao động, thường hồi phục", dot: amber }
      - { id: copd, label: "COPD", sub: "Dai dẳng", dot: amber }
    rows:
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          hen:
            - { k: LS, t: "Đợt cấp: triệu chứng nặng dần, PEF hoặc FEV1 giảm so với thường ngày" }
            - { k: LS, t: "Nguy cơ cao: từng đặt nội khí quản hoặc nằm ICU, ≥ 1 đợt nặng trong 12 tháng" }
          copd:
            - { k: LS, t: "Đợt cấp: khó thở tăng, đàm tăng lượng và hóa mủ" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          hen:
            - { k: LS, t: "Hơn một triệu chứng (khò khè, khó thở, ho, nặng ngực), nặng về đêm hoặc sáng sớm" }
            - { k: LS, t: "Thay đổi theo thời gian; khởi phát do virus, vận động, dị nguyên, thời tiết" }
          copd:
            - { k: LS, t: "Thường > 40 tuổi, khó thở dai dẳng, tiến triển, tăng khi gắng sức" }
            - { k: LS, t: "Ho, khạc đàm mạn; nhiễm khuẩn hô hấp dưới tái đi tái lại" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          hen:
            - { k: LS, t: "Cần cả hai: triệu chứng điển hình và ít nhất một bằng chứng luồng khí thở ra dao động" }
            - { k: CLS, t: "Sau giãn phế quản FEV1 tăng > 12% và > 200 mL (người lớn); hoặc PEF dao động ngày > 10% trong 2 tuần" }
            - { k: CLS, t: "Thách thức phế quản: FEV1 giảm > 20% (methacholin, histamin) hoặc > 15% (mannitol, tăng thông khí, dung dịch ưu trương)" }
          copd:
            - { k: CLS, t: "Bắt buộc: FEV1/FVC < 0,7 sau test giãn phế quản" }
            - { k: LS, t: "Trên bệnh nhân có triệu chứng phù hợp và phơi nhiễm yếu tố nguy cơ" }
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          hen:
            - { t: "Kiểm soát triệu chứng 4 tuần (4 tiêu chí): 0 là tốt, 1–2 một phần, 3–4 không kiểm soát" }
            - { t: "Độ nặng cơn hen cấp: tài liệu chưa nêu tiêu chuẩn" }
          copd:
            - { t: "GOLD 1–4 theo FEV1 % dự đoán: ≥ 80; 50–79; 30–49; < 30" }
            - { t: "Nhóm A–D (GOLD 2020): tiền sử đợt cấp và mMRC ≥ 2 hoặc CAT ≥ 10" }
      - name: "Bệnh nguyên và yếu tố nguy cơ"
        group: "Bệnh nguyên và phân biệt"
        cells:
          hen:
            - { t: "Nguy cơ đợt cấp: lạm dụng SABA, không dùng đủ ICS, phơi nhiễm thuốc lá, dị nguyên" }
            - { t: "Béo phì, viêm mũi xoang mạn, trào ngược [bổ sung từ Bệnh học]" }
          copd:
            - { t: "Hút thuốc lá, khói chất đốt, bụi và hóa chất nghề nghiệp" }
            - { t: "Gen, nhẹ cân, nhiễm khuẩn hô hấp lúc nhỏ [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          hen:
            - { t: "Hô hấp ký bình thường ngoài cơn không loại trừ hen" }
          copd:
            - { t: "Thường không đáp ứng giãn phế quản, nhưng có đáp ứng chưa đủ để loại trừ*" }
  - label: "Suy hô hấp"
    sub: "Đợt cấp COPD nhập viện"
    caption: "Chỉ áp dụng cho đợt cấp COPD nhập viện. Tài liệu không nói cần đủ tất cả hay chỉ một số tiêu chí. Cách chia theo điều trị: nhẹ (giãn phế quản ngắn), trung bình (thêm kháng sinh và/hoặc corticoid uống), nặng (nhập viện hoặc vào cấp cứu)."
    columns:
      - { id: khong, label: "Không suy hô hấp", dot: blue }
      - { id: shh, label: "Suy hô hấp, chưa đe dọa", dot: amber }
      - { id: nguy, label: "Suy hô hấp đe dọa tính mạng", dot: red, highlight: true }
    rows:
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          khong:
            - { k: LS, t: "Nhịp thở 20–30 lần/phút, không dùng cơ hô hấp phụ" }
            - { k: LS, t: "Tri giác không đổi" }
          shh:
            - { k: LS, t: "Nhịp thở > 30 lần/phút, dùng cơ hô hấp phụ" }
            - { k: LS, t: "Tri giác không đổi" }
          nguy:
            - { k: LS, t: "Nhịp thở > 30 lần/phút, dùng cơ hô hấp phụ" }
            - { k: LS, t: "Thay đổi tri giác cấp" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          khong:
            - { k: CLS, t: "Giảm oxy cải thiện với mặt nạ venturi 28–35%" }
            - { k: CLS, t: "Không tăng PaCO2" }
          shh:
            - { k: CLS, t: "Giảm oxy cải thiện với venturi 28–35%" }
            - { k: CLS, t: "PaCO2 tăng so với nền hoặc 50–60 mmHg" }
          nguy:
            - { k: CLS, t: "Không cải thiện với venturi hoặc cần FiO2 > 40%" }
            - { k: CLS, t: "PaCO2 tăng so với nền hoặc > 60 mmHg, hoặc pH ≤ 7,25" }
```

### Phân biệt các HC hay bệnh liên quan

```matrix
title: "Cặp 1. Hen và COPD"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
note: "Không phân biệt được: khò khè, ho, khó thở, FEV1/FVC giảm trước test giãn phế quản. Hai bệnh có thể cùng tồn tại (*: cần kiểm chứng)."
columns:
  - { id: hen, label: "Hen" }
  - { id: copd, label: "COPD" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      hen:
        - { k: LS, t: "Triệu chứng điển hình và ít nhất một bằng chứng luồng khí dao động" }
        - { k: CLS, t: "Sau giãn phế quản FEV1 tăng > 12% và > 200 mL; hoặc PEF dao động ngày > 10% trong 2 tuần; hoặc thách thức phế quản dương tính" }
      copd:
        - { k: CLS, t: "FEV1/FVC < 0,7 sau giãn phế quản" }
        - { k: LS, t: "Kèm triệu chứng phù hợp và phơi nhiễm yếu tố nguy cơ" }
  - name: "Đặc điểm gợi ý"
    cells:
      hen:
        - { k: LS, t: "Triệu chứng thay đổi theo thời gian, nặng về đêm hoặc sáng sớm" }
        - { k: LS, t: "Khởi phát do dị nguyên, vận động, virus, thời tiết" }
        - { k: CLS, t: "DLCO bình thường hoặc tăng" }
      copd:
        - { k: LS, t: "> 40 tuổi, hút thuốc lá, khói chất đốt, bụi nghề nghiệp" }
        - { k: LS, t: "Khó thở dai dẳng, tiến triển dần; ho khạc đàm mạn" }
        - { k: CLS, t: "DLCO giảm (kiểu hình khí phế thũng)" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      hen:
        - { k: CLS, t: "Thách thức phế quản âm tính khi chưa dùng ICS: hen ít khả năng*" }
      copd:
        - { k: CLS, t: "FEV1/FVC ≥ 0,7 sau giãn phế quản" }
```

```matrix
title: "Cặp 2. Tắc đường thở lớn và hen"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
note: "X quang ngực bình thường không loại trừ tắc đường thở lớn. Khó thở và tiếng thở bất thường gặp ở cả hai."
columns:
  - { id: lon, label: "Tắc đường thở lớn", sub: "Dị vật, u, hẹp, phù thanh quản" }
  - { id: hen, label: "Hen" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      lon:
        - { k: CLS, t: "Nội soi hoặc CT thấy tổn thương gây hẹp" }
        - { k: CLS, t: "Đường cong lưu lượng thể tích kiểu tắc cố định hoặc thay đổi" }
      hen:
        - { k: LS, t: "Triệu chứng điển hình kèm bằng chứng luồng khí dao động" }
  - name: "Đặc điểm gợi ý"
    cells:
      lon:
        - { k: LS, t: "Thở rít, hoặc khò khè đơn âm khu trú cố định một vùng" }
        - { k: LS, t: "Hít dị vật, khàn tiếng, ho ra máu, không đáp ứng giãn phế quản" }
        - { k: CLS, t: "P(A-a)O2 bình thường" }
      hen:
        - { k: LS, t: "Khò khè đa âm, lan tỏa hai bên, rõ thì thở ra" }
        - { k: LS, t: "Từng cơn, giảm khi dùng thuốc giãn phế quản" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      lon:
        - { k: CLS, t: "Nội soi đường thở không thấy chỗ hẹp (loại nguyên nhân thực thể)*" }
      hen: "chưa nêu"
```

```matrix
title: "Cặp 3. Cơn hen cấp và suy tim cấp (hen tim)"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
note: "Không phân biệt được: khò khè đơn thuần, khó thở và ho về đêm. NT-proBNP còn tăng trong COPD, thuyên tắc phổi, suy thận, tuổi cao."
columns:
  - { id: hen, label: "Cơn hen cấp" }
  - { id: tim, label: "Suy tim cấp" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      hen:
        - { k: LS, t: "Bệnh nhân hen có triệu chứng nặng lên, cần đổi điều trị" }
        - { k: CLS, t: "PEF hoặc FEV1 giảm so với trước đó hoặc giá trị dự đoán" }
      tim:
        - { k: LS, t: "Triệu chứng suy tim kèm bất thường cấu trúc hoặc chức năng tim" }
        - { k: CLS, t: "Kèm ít nhất một: peptid lợi niệu tăng, hoặc bằng chứng sung huyết" }
        - { k: CLS, t: "Khó thở cấp, NT-proBNP > 450 (< 50 tuổi), > 900 (50–75), > 1800 pg/mL (> 75)" }
  - name: "Đặc điểm gợi ý"
    cells:
      hen:
        - { k: LS, t: "Tiền sử hen, khởi phát do dị nguyên, virus, thời tiết" }
      tim:
        - { k: LS, t: "T3 (LR+ 11), phản hồi bụng cảnh dương (LR+ 6,4)" }
        - { k: LS, t: "Tiền sử suy tim (LR+ 5,8), tĩnh mạch cổ nổi (LR+ 5,1)" }
        - { k: CLS, t: "X quang: bóng tim to, tái phân bố tuần hoàn phổi, đường Kerley B" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      hen: "chưa nêu"
      tim:
        - { k: CLS, t: "BNP < 100 pg/mL trong khó thở cấp (TCVĐ)" }
        - { k: CLS, t: "NT-proBNP < 300 pg/mL trong khó thở cấp*" }
```

```matrix
title: "Cặp 4. Đợt cấp COPD và thuyên tắc phổi"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
note: "Không phân biệt được: khó thở tăng, nhịp tim nhanh, giảm oxy máu. Thuyên tắc phổi có thể đi kèm đợt cấp."
columns:
  - { id: copd, label: "Đợt cấp COPD" }
  - { id: ttp, label: "Thuyên tắc phổi" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      copd:
        - { k: LS, t: "Triệu chứng hô hấp xấu đi cấp, vượt dao động hằng ngày, cần thêm điều trị" }
      ttp:
        - { k: CLS, t: "CT mạch máu phổi thấy huyết khối" }
  - name: "Đặc điểm gợi ý"
    cells:
      copd:
        - { k: LS, t: "Đàm tăng lượng, hóa mủ" }
        - { k: LS, t: "Sau nhiễm virus hoặc vi khuẩn hô hấp" }
      ttp:
        - { k: LS, t: "Không đáp ứng điều trị chuẩn của đợt cấp (TCVĐ)" }
        - { k: LS, t: "Đau ngực kiểu màng phổi đột ngột, ho ra máu, sưng một chân" }
        - { k: LS, t: "Bất động, mới phẫu thuật, ung thư, tiền sử huyết khối (thang Wells)" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      copd: "chưa nêu"
      ttp:
        - { k: CLS, t: "D-dimer âm tính khi xác suất lâm sàng thấp hoặc trung bình (Bài 6)" }
```

### Trình tự chẩn đoán và kết luận

```matrix
title: "Bảng 4. Trình tự chẩn đoán và kết luận"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
note: "Mẫu câu: [Suy hô hấp: cấp hay cấp trên mạn, thể khí máu, mức độ] – [Đợt cấp hoặc cơn cấp, mức độ] của [bệnh nguyên, nhóm hoặc mức kiểm soát] – yếu tố thúc đẩy [...] – biến chứng [...] – bệnh đồng mắc [...]."
sections:
  - title: "A. Trình tự (có suy hô hấp thì xử trí trước)"
    columns:
      - { id: pt, label: "Phương tiện" }
      - { id: cc, label: "Căn cứ quyết định" }
      - { id: ghi, label: "Ghi vào chẩn đoán" }
    rows:
      - name: "1. Xác định hội chứng"
        cells:
          pt:
            - { k: LS, t: "Hỏi bệnh, nghe phổi" }
          cc:
            - { t: "Khò khè hoặc rít, ứ khí, ran rít, ran ngáy" }
          ghi:
            - { t: "Hội chứng tắc nghẽn hô hấp dưới" }
      - name: "2. Diễn tiến"
        cells:
          pt:
            - { k: LS, t: "Bệnh sử, tiền căn" }
          cc:
            - { t: "Thời gian khởi phát, các đợt tương tự trước đó" }
          ghi:
            - { t: "Cấp, mạn, đợt cấp" }
      - name: "3. Phân thể"
        cells:
          pt:
            - { k: LS, t: "Thì khó thở, loại ran" }
            - { k: CLS, t: "Hô hấp ký, đường cong lưu lượng thể tích" }
          cc:
            - { t: "Vị trí, khu trú hay lan tỏa, khả năng hồi phục" }
          ghi:
            - { t: "Vị trí tắc nghẽn" }
      - name: "4. Mức độ"
        cells:
          pt:
            - { k: LS, t: "Sinh hiệu, SpO2, tri giác" }
            - { k: CLS, t: "Khí máu động mạch" }
          cc:
            - { t: "COPD: ba mức suy hô hấp (Bảng 2)" }
            - { t: "Hen: dấu hiệu cơn nặng (mục B, Bảng 1)" }
          ghi:
            - { t: "Suy hô hấp, mức độ; độ nặng đợt cấp" }
      - name: "5. Bệnh nguyên"
        cells:
          pt:
            - { k: CLS, t: "X quang ngực, sau đó theo mục B" }
          cc:
            - { t: "Tiêu chuẩn Bảng 2 và Bảng 3" }
          ghi:
            - { t: "Tên bệnh, GOLD và nhóm, hoặc mức kiểm soát hen" }
      - name: "6. Yếu tố thúc đẩy"
        cells:
          pt:
            - { k: LS, t: "Hỏi phơi nhiễm, tuân thủ thuốc, sốt, đàm" }
            - { k: CLS, t: "Công thức máu, CRP, procalcitonin, cấy đàm" }
          cc:
            - { t: "Nhiễm khuẩn, khói thuốc, dị nguyên, thời tiết, bỏ thuốc" }
            - { t: "COPD: Anthonisen (khó thở, lượng đàm, đàm mủ) (Bài 9)" }
          ghi:
            - { t: "Yếu tố thúc đẩy nghĩ nhiều" }
      - name: "7. Bệnh đồng mắc, biến chứng"
        cells:
          pt:
            - { k: LS, t: "Tiền căn" }
            - { k: CLS, t: "ECG, đường huyết, chức năng thận, điện giải" }
          cc:
            - { t: "Tim mạch, trào ngược, béo phì, viêm mũi xoang" }
            - { t: "Tâm phế mạn, tràn khí màng phổi*" }
          ghi:
            - { t: "Biến chứng và bệnh kèm" }
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: cd, label: "Chỉ định" }
      - { id: kq, label: "Kết quả định hướng" }
    rows:
      - name: "Hen"
        cells:
          cd:
            - { k: CLS, t: "Hô hấp ký và test giãn phế quản; PEF tại nhà; thách thức phế quản" }
          kq:
            - { t: "Luồng khí thở ra dao động (ngưỡng ở Bảng 2)" }
      - name: "COPD"
        cells:
          cd:
            - { k: CLS, t: "Hô hấp ký sau giãn phế quản; CT khi cần" }
          kq:
            - { t: "FEV1/FVC < 0,7; khí phế thũng" }
      - name: "Giãn phế quản"
        cells:
          cd:
            - { k: CLS, t: "X quang, CT ngực, cấy đàm" }
          kq:
            - { t: "Hình đường ray, chùm nho, hình nhẫn; tìm Pseudomonas (Bài 9)" }
      - name: "U, lao phế quản, dị vật"
        cells:
          cd:
            - { k: CLS, t: "CT, nội soi phế quản; AFB, PCR lao" }
          kq:
            - { t: "Sang thương nội phế quản, mô học, vi trùng học" }
      - name: "Viêm tiểu phế quản"
        cells:
          cd:
            - { k: CLS, t: "CT ngực" }
          kq:
            - { t: "Hình khảm; nghĩ đến viêm phổi quá mẫn" }
      - name: "Suy tim"
        cells:
          cd:
            - { k: CLS, t: "NT-proBNP, ECG, siêu âm tim" }
          kq:
            - { t: "Peptid lợi niệu tăng, bất thường cấu trúc hoặc chức năng tim" }
      - name: "Thuyên tắc phổi"
        cells:
          cd:
            - { k: CLS, t: "D-dimer hoặc CT mạch máu phổi theo xác suất lâm sàng" }
          kq:
            - { t: "Huyết khối trong động mạch phổi" }
```

### Cận lâm sàng theo vai trò

```matrix
title: "Bảng 5. Cận lâm sàng theo vai trò"
filters: [cls]
sections:
  - title: "1. Nội soi và thăm dò chức năng"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Hô hấp ký, test giãn phế quản"
        cells:
          y:
            - { cls: cd, t: "Có tắc nghẽn? FEV1/FVC < 0,7 hoặc dưới LLN → xác nhận hội chứng" }
            - { cls: pb, t: "Hen hay COPD? FEV1 tăng > 12% và > 200 mL → ủng hộ hen; FEV1/FVC < 0,7 sau giãn → COPD" }
            - { cls: md, t: "Nặng mức nào? COPD: GOLD theo FEV1; hen: FEV1 < 60% → tăng nguy cơ đợt cấp" }
            - { cls: td, t: "Đáp ứng điều trị? FEV1 tăng so lần trước → củng cố phác đồ" }
          thay:
            - "Ngưng SABA ≥ 4 giờ, LABA ≥ 15 giờ"
            - "Thường không đo được khi đang suy hô hấp cấp"
      - name: "PEF"
        cells:
          y:
            - { cls: cd, t: "Luồng khí dao động? Dao động ngày > 10% trong 2 tuần → ủng hộ hen" }
            - { cls: md, t: "Cơn nặng? PEF ≤ 50% dự đoán hoặc tốt nhất → xử trí cơn nặng" }
          thay: "chưa nêu"
      - name: "Thách thức phế quản"
        cells:
          y:
            - { cls: cd, t: "Tăng đáp ứng đường thở? FEV1 giảm > 20% (methacholin, histamin) → ủng hộ hen" }
          thay:
            - "Dành cho người nghi hen mà hô hấp ký không tắc nghẽn"
      - name: "Đường cong lưu lượng thể tích"
        cells:
          y:
            - { cls: pb, t: "Tắc trong hay ngoài lồng ngực, cố định hay thay đổi? Kiểu đường cong → định vị để soi, chụp" }
          thay: "chưa nêu"
      - name: "DLCO"
        cells:
          y:
            - { cls: pb, t: "Khí phế thũng hay hen? Giảm → khí phế thũng; bình thường, tăng → hợp với hen" }
          thay:
            - "Dùng khi SpO2 thấp, khó thở không tương xứng, nhu mô bất thường"
      - name: "FeNO"
        cells:
          y:
            - { cls: md, t: "Nguy cơ đợt cấp hen? FeNO tăng → viêm type 2, theo sát hơn" }
          thay:
            - "Tài liệu nêu cho người lớn hen dị ứng đang dùng ICS"
      - name: "Nội soi phế quản"
        cells:
          y:
            - { cls: nn, t: "Vì sao hẹp? Dị vật, u, lao phế quản, hẹp dạng vòng → điều trị nguyên nhân" }
            - { cls: pb, t: "Tắc đường lớn hay hen? Thấy chỗ hẹp thực thể → đổi hướng xử trí" }
          thay: "chưa nêu"
  - title: "2. Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "X quang ngực thẳng"
        cells:
          y:
            - { cls: nn, t: "Có yếu tố thúc đẩy? Đông đặc nhu mô → viêm phổi, thêm hướng kháng sinh" }
            - { cls: pb, t: "Bệnh khác? U, dị vật, giãn phế quản, sung huyết phổi → đổi hướng; ứ khí → hợp tắc nghẽn" }
            - { cls: md, t: "Có biến chứng? Tràn khí màng phổi → dẫn lưu trước khi thở không xâm lấn" }
          thay:
            - "Độ nhạy 75% với nhiễm khuẩn hô hấp dưới; giảm khi khí phế thũng, béo phì, giai đoạn sớm"
            - "Đáp ứng trên phim chậm hơn lâm sàng"
      - name: "CT ngực"
        cells:
          y:
            - { cls: md, t: "Hẹp đến đâu? Vị trí, độ dài, mức hẹp khí đạo → chọn can thiệp" }
            - { cls: nn, t: "Bệnh nền gì? Khí phế thũng, giãn phế quản, hình khảm → định bệnh nguyên" }
          thay:
            - "Liều chiếu xạ cao"
      - name: "CT mạch máu phổi"
        cells:
          y:
            - { cls: pb, t: "Đợt cấp hay thuyên tắc phổi? Huyết khối động mạch phổi → chuyển hướng điều trị" }
          thay: "chưa nêu"
      - name: "Siêu âm phổi"
        cells:
          y:
            - { cls: md, t: "Có biến chứng kèm? Tràn dịch, tràn khí màng phổi → xử trí đi kèm" }
          thay:
            - "Cần người làm chuyên; dùng khi khó di chuyển bệnh nhân"
      - name: "Siêu âm tim"
        cells:
          y:
            - { cls: pb, t: "Khò khè do tim? Bất thường cấu trúc, chức năng → ủng hộ suy tim" }
          thay: "chưa nêu"
  - title: "3. Giải phẫu bệnh"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Sinh thiết qua nội soi"
        cells:
          y:
            - { cls: nn, t: "Bản chất sang thương? Mô học u, lao → quyết định điều trị đặc hiệu" }
          thay: "chưa nêu"
  - title: "4. Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Hồng cầu"
        cells:
          y:
            - { cls: md, t: "Giảm oxy mạn? Đa hồng cầu kèm PaO2 55–60 mmHg → chỉ định oxy dài hạn" }
          thay: "chưa nêu"
      - name: "Bạch cầu, eosinophil"
        cells:
          y:
            - { cls: nn, t: "Nhiễm khuẩn thúc đẩy? Bạch cầu, neutrophil tăng → tìm ổ nhiễm" }
            - { cls: md, t: "Nguy cơ đợt cấp hen? Eosinophil tăng → theo sát, tối ưu kiểm soát" }
            - { t: "COPD có cần ICS? Eosinophil ≥ 300, hoặc ≥ 100 kèm đợt cấp nhiều → cân nhắc ICS" }
          thay:
            - "Người già, suy giảm miễn dịch có thể không tăng bạch cầu"
  - title: "6. Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Ion đồ, Mg, phospho"
        cells:
          y:
            - { cls: nn, t: "Yếu tố làm nặng? K, Mg, phospho bất thường → bù, điều chỉnh" }
            - { cls: td, t: "Tác dụng phụ β2? K giảm dần → bù kali" }
          thay: "chưa nêu"
      - name: "Urea, creatinin"
        cells:
          y:
            - { cls: md, t: "Có biến chứng cơ quan? Chức năng thận xấu đi → hồi sức, chỉnh thuốc*" }
          thay: "chưa nêu"
  - title: "7. Xét nghiệm"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Khí máu động mạch"
        cells:
          y:
            - { cls: cd, t: "Có suy hô hấp? PaO2 < 60 và/hoặc PaCO2 > 45 mmHg → xác nhận, phân loại" }
            - { cls: md, t: "Cần hỗ trợ thở? pH ≤ 7,35 và PaCO2 ≥ 45 ở COPD → thở không xâm lấn" }
            - { cls: pb, t: "Tắc ở đâu? P(A-a)O2 bình thường → nghĩ đường thở trung tâm" }
            - { cls: td, t: "Đáp ứng oxy? Đo sau 1 giờ; pH giảm, PaCO2 tăng → nâng hỗ trợ" }
          thay:
            - "Nguy cơ tăng CO2 chưa toan: lặp sau 30–60 phút"
      - name: "SpO2"
        cells:
          y:
            - { cls: md, t: "Giảm oxy? SpO2 < 90% → thở oxy, lấy khí máu" }
            - { cls: td, t: "Đạt đích? 88–92% nếu nguy cơ tăng CO2, còn lại 94–98% → chỉnh oxy" }
          thay:
            - "Kém chính xác khi tụt huyết áp, hạ thân nhiệt, giảm tưới máu"
            - "Không cho biết PaCO2"
      - name: "CRP, procalcitonin"
        cells:
          y:
            - { cls: nn, t: "Đợt cấp do vi khuẩn? Tăng, hợp lâm sàng → ủng hộ dùng kháng sinh" }
          thay:
            - "ATS 2019 không khuyến cáo dựa vào procalcitonin để quyết định kháng sinh"
      - name: "Đàm: Gram, cấy, AFB, PCR lao"
        cells:
          y:
            - { cls: nn, t: "Tác nhân gì? Vi khuẩn hoặc lao → chọn thuốc theo tác nhân" }
          thay: "chưa nêu"
      - name: "BNP, NT-proBNP"
        cells:
          y:
            - { cls: lt, t: "Khó thở do suy tim? BNP < 100 pg/mL → ít nghĩ suy tim sung huyết" }
            - { cls: pb, t: "Hen tim hay hen? Tăng cao → ủng hộ suy tim" }
          thay:
            - "Tăng cả trong COPD, thuyên tắc phổi, suy thận, tuổi cao"
      - name: "Troponin I"
        cells:
          y:
            - { cls: lt, t: "Nhồi máu cơ tim cấp kèm suy hô hấp? Giúp loại trừ, đọc cùng lâm sàng" }
          thay: "chưa nêu"
      - name: "D-dimer"
        cells:
          y:
            - { cls: pb, t: "Thuyên tắc phổi? Xét khi nguy cơ trung bình–thấp; tăng → khảo sát tiếp*" }
          thay:
            - "Không đặc hiệu, tăng trong viêm"
      - name: "ECG"
        cells:
          y:
            - { cls: nn, t: "Nguyên nhân tim? Loạn nhịp, thiếu máu cơ tim → xử trí tim" }
            - { cls: td, t: "Độc tính thuốc? Loạn nhịp do β2, QT dài do azithromycin → đổi thuốc" }
          thay: "chưa nêu"
      - name: "Đường huyết"
        cells:
          y:
            - { cls: td, t: "Tác dụng phụ corticoid, β2? Đường huyết tăng → kiểm soát đường" }
          thay: "chưa nêu"
```

## Phần 2. Nhận bệnh và theo dõi

### A. Rà soát chẩn đoán chuyển đến

1. Đúng là tắc nghẽn hô hấp dưới không? → Bảng 1A
2. Có đe dọa tính mạng không (xử trí trước)? → Bảng 1B
3. Tắc ở vị trí nào? → Bảng 2, tab Vị trí
4. Nặng mức nào? → Bảng 2, tab Suy hô hấp; cơn hen xem mục D
5. Bệnh nguyên đủ tiêu chuẩn chưa? → Bảng 2 tab Hen và COPD, Bảng 5
6. Đã phân biệt suy tim, thuyên tắc phổi, tắc đường lớn chưa? → Bảng 3
7. Yếu tố thúc đẩy, bệnh đồng mắc? → Bảng 4

```matrix
title: "Bảng 1. Rà soát bất thường khi nhận bệnh"
layout: { head: 92, min: 640 }
sections:
  - title: "Lâm sàng"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Sinh hiệu, nước tiểu"
        cells:
          do: ["Nhịp thở, mạch giảm; SpO2 giữ đích với oxy giảm dần*"]
          bat: ["Thở > 35 kèm mệt cơ, rối loạn huyết động: gọi hồi sức, đặt nội khí quản", "Thở > 30, SpO2 giảm, cần tăng oxy: khí máu ngay"]
          nghi: ["Bệnh: suy hô hấp tiến triển", "Điều trị: tim nhanh do β2; bí tiểu do ipratropium"]
      - name: "Triệu chứng chính"
        cells:
          do: ["Bớt khó thở, bớt khò khè, nói được cả câu"]
          bat: ["Nói từng từ, ngồi chống tay: xử trí cơn nặng ngay", "Đàm mủ, sốt"]
          nghi: ["Bệnh: bội nhiễm, viêm phổi", "Điều trị: khàn tiếng, nấm miệng do ICS"]
      - name: "Dấu khám"
        cells:
          do: ["Giảm ran rít, phế âm rõ hơn, bớt co kéo"]
          bat: ["Lồng ngực im lặng: đe dọa tính mạng, hồi sức ngay", "Giảm phế âm một bên: chụp hoặc siêu âm khẩn*"]
          nghi: ["Bệnh: tràn khí màng phổi, xẹp phổi*", "Điều trị: xẹp phổi do oxy nồng độ cao"]
      - name: "Ống thông, đường thở"
        cells:
          do: ["Dung nạp mặt nạ, khạc được đàm*"]
          bat: ["Không bảo vệ được đường thở, đàm nhiều: ngưng thở không xâm lấn, đặt nội khí quản"]
          nghi: ["Bệnh: ứ đàm, giảm tri giác", "Điều trị: viêm phổi, tràn khí khi thở máy xâm lấn"]
      - name: "Tri giác, cơ quan khác"
        cells:
          do: ["Tỉnh, tiếp xúc tốt hơn*"]
          bat: ["Lơ mơ, ngủ gà, đau đầu, run vẩy, nóng mặt: khí máu, hội chẩn"]
          nghi: ["Bệnh: tăng CO2, giảm oxy", "Điều trị: tăng CO2 do oxy quá mức; kích thích do corticoid"]
      - name: "Nếu do phản vệ"
        cells:
          do: ["Huyết áp tối đa ≥ 90, hết thở rít, hết nôn"]
          bat: ["Thở rít, tụt huyết áp trở lại: adrenalin tiêm bắp hoặc truyền ngay"]
          nghi: ["Bệnh: phản vệ nặng lên", "Điều trị: tim nhanh do adrenalin*"]
  - title: "Nội soi và thăm dò chức năng"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "PEF, FEV1"
        cells:
          do: ["Tăng so với lúc khởi đầu*"]
          bat: ["PEF ≤ 50% hoặc giảm thêm: xử trí cơn nặng"]
          nghi: ["Bệnh: còn tắc nghẽn nặng"]
  - title: "Hình ảnh học"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "X quang ngực"
        cells:
          do: ["Không có tổn thương mới"]
          bat: ["Tràn khí: dẫn lưu, không thở không xâm lấn khi chưa dẫn lưu", "Đông đặc mới"]
          nghi: ["Bệnh: viêm phổi, tràn khí", "Điều trị: viêm phổi liên quan ICS hoặc thở máy"]
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Bạch cầu"
        cells:
          do: ["Giảm dần cùng lâm sàng*"]
          bat: ["Tăng kèm sốt, đàm mủ"]
          nghi: ["Bệnh: nhiễm khuẩn", "Điều trị: tăng bạch cầu do corticoid*"]
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "K, Mg, phospho"
        cells:
          do: ["Về giới hạn bình thường"]
          bat: ["Hạ kali kèm loạn nhịp: bù, theo dõi ECG*"]
          nghi: ["Điều trị: hạ kali do β2", "Bệnh: rối loạn điện giải làm nặng suy hô hấp"]
  - title: "Xét nghiệm"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Khí máu"
        cells:
          do: ["pH ≥ 7,35, PaCO2 về nền, PaO2 ≥ 60"]
          bat: ["pH < 7,35 và PaCO2 > 45: hội chẩn ngay, xét hỗ trợ thở"]
          nghi: ["Bệnh: suy hô hấp tăng CO2", "Điều trị: oxy quá mức"]
      - name: "Đường huyết, ECG"
        cells:
          do: ["Đường huyết ổn, không loạn nhịp*"]
          bat: ["Loạn nhịp, QT dài: xem lại thuốc ngay", "Tăng đường huyết"]
          nghi: ["Điều trị: β2, azithromycin, corticoid"]
```

```matrix
title: "Bảng 2. Không đỡ và rà phác đồ"
sections:
  - title: "Vì sao không đỡ"
    columns:
      - { id: goiy, label: "Gợi ý" }
      - { id: lam, label: "Việc cần làm" }
    rows:
      - name: "Sai chẩn đoán"
        cells:
          goiy: ["Không đáp ứng giãn phế quản, thở rít, khò khè một chỗ, dấu suy tim"]
          lam: ["Quay lại Bảng 3"]
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          goiy: ["Còn nhiễm trùng, dị nguyên, thuốc khởi kích, dị vật"]
          lam: ["Tìm lại yếu tố thúc đẩy, loại bỏ phơi nhiễm"]
      - name: "Biến chứng mới"
        cells:
          goiy: ["Xấu đi đột ngột, giảm phế âm một bên, sốt mới"]
          lam: ["Khám lại ngay, xử trí theo Bảng 1"]
      - name: "Điều trị chưa đủ"
        cells:
          goiy: ["Còn triệu chứng sau khí dung, khí máu không cải thiện"]
          lam: ["Rà bảng dưới; theo dõi theo các mục td của Bảng 5"]
  - title: "Rà phác đồ"
    columns:
      - { id: kiem, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          kiem: ["Nhiễm trùng, dị nguyên, thuốc đang dùng"]
          sua:
            - "Có dấu nhiễm trùng, chưa có kháng sinh: bắt đầu kháng sinh"
            - "Hen đang dùng chẹn beta hoặc NSAID: ngưng, thay thuốc*"
      - name: "Thuốc chính: đợt cấp"
        cells:
          kiem:
            - "Khí dung 3 lần cách 20 phút: nặng dùng β2 + ipratropium; nhẹ–vừa có thể chỉ β2, hoặc xịt 4–10 nhát qua buồng đệm"
            - "Prednison: COPD 40 mg × 5 ngày; hen 1 mg/kg (tối đa 50 mg) × 5–7 ngày"
          sua:
            - "Còn triệu chứng với β2 đơn: thêm ipratropium*, tìm bệnh kèm và yếu tố thúc đẩy"
            - "Đã ổn: giãn ra 4–6 lần hoặc khi cần"
      - name: "Thuốc chính: phản vệ"
        cells:
          kiem: ["Adrenalin 1 mg/mL tiêm bắp 0,5–1 mL ở người lớn, lặp mỗi 3–5 phút"]
          sua:
            - "Phản vệ độ II trở lên chưa tiêm adrenalin: tiêm bắp ngay"
            - "Xấu đi sau 2–3 lần tiêm bắp: chuyển đường tĩnh mạch"
      - name: "Dịch và hỗ trợ cơ quan: oxy"
        cells:
          kiem: ["Nguy cơ tăng CO2: cannula 1–2 L/phút hoặc venturi 24–28%; đích 88–92%", "Phản vệ: oxy 6–10 L/phút, NaCl 0,9% 1.000–2.000 mL khi truyền adrenalin"]
          sua:
            - "Nguy cơ tăng CO2 mà SpO2 > 92%: giảm FiO2"
            - "Bệnh nặng, không nhạy oxy: mặt nạ túi dự trữ 15 L/phút, hội chẩn ngay"
      - name: "Dịch và hỗ trợ cơ quan: thở máy"
        cells:
          kiem:
            - "Chống chỉ định không xâm lấn: ngưng tim ngưng thở, huyết động rối loạn, tràn khí chưa xử trí, không bảo vệ được đường thở, đàm nhiều, tổn thương mặt, giảm oxy đe dọa tính mạng"
          sua:
            - "pH ≤ 7,35 và PaCO2 ≥ 45, không chống chỉ định: thở không xâm lấn"
            - "GCS ≤ 8, thở > 35 kèm mệt cơ, PaO2 < 60 với FiO2 100%: đặt nội khí quản"
      - name: "Thuốc nền và tương tác: COPD"
        cells:
          kiem: ["Nhóm ABCD, kỹ thuật hít, tuân thủ, eosinophil"]
          sua:
            - "Còn khó thở hoặc đợt cấp với một thuốc dài: chuyển LABA + LAMA"
            - "Còn đợt cấp, eosinophil ≥ 100: thêm ICS thành ba thuốc"
            - "Còn đợt cấp, eosinophil < 100: roflumilast (FEV1 < 50%, viêm phế quản mạn) hoặc azithromycin (từng hút thuốc)"
            - "Viêm phổi do ICS: chuyển LABA + LAMA"
      - name: "Thuốc nền và tương tác: hen"
        cells:
          kiem: ["Kiểm soát triệu chứng, kỹ thuật hít, tuân thủ, số lọ SABA (≥ 3 lọ/năm là nguy cơ)"]
          sua:
            - "Chỉ dùng SABA: thêm ICS"
            - "Chưa kiểm soát dù dùng đúng: tăng bậc, đánh giá sau 2–3 tháng, không đáp ứng thì lùi bậc"
            - "Kiểm soát tốt 3 tháng, chức năng phổi ổn: giảm bậc"
            - "Đang dùng itraconazol cùng ICS: đánh giá ức chế thượng thận*"
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          kiem: ["Đường thở, nội soi, hô hấp ký"]
          sua:
            - "Tắc đường thở trên đang suy hô hấp: đặt nội khí quản hoặc mở khí quản"
            - "Chưa có hô hấp ký: hẹn đo khi ổn định*"
      - name: "Mốc và người quyết định"
        cells:
          kiem: ["Giờ khởi phát, giờ từng thuốc, người quyết định nâng bậc"]
          sua:
            - "Tăng oxy mà chưa có khí máu trong 1 giờ: lấy ngay"
            - "Phản vệ chưa đủ 24 giờ theo dõi: giữ lại"
            - "Oxy dài hạn (PaO2 < 55, SpO2 < 88%): thử lại khí máu sau 30–90 ngày"
```

### D. Ngoài bảng

**Nguồn:** Bài 16 và Bài 17 (Tiếp cận điều trị), Bài 8 và 9 (Tiếp cận chẩn đoán). Bản điều trị trong dự án có cùng số dòng với bản mình đọc lần trước, và lần này mình đã đọc lại toàn bộ Bài 16.

**Sửa ở Bảng 2 phần 1** (phân độ cơn hen cấp, Bài 16):
- Nhẹ–trung bình: nói cụm từ, mạch 100–120, SaO2 90–95%, PEF > 50%.
- Nặng: nói từng từ, thở > 30, mạch > 120, SaO2 < 90%, PEF ≤ 50%.
- Đe dọa tính mạng: lơ mơ, lú lẫn hoặc lồng ngực im lặng.

**Chỗ tài liệu mâu thuẫn hoặc chồng lấn**
- Adrenalin: mục 1.4 Bài 16 và Bài 8 ghi dưới da, mục 2.4 (Thông tư 51) ghi tiêm bắp. Bảng theo tiêm bắp.
- COPD suy hô hấp chưa đe dọa: Bài 8 ghi *có* đáp ứng venturi 28–35%, Bài 16 ghi *không* đáp ứng venturi 25–30%.
- pH < 7,35 với PaCO2 > 50 được nêu là chỉ định thở xâm lấn, nhưng cũng thỏa chỉ định không xâm lấn. Bảng tạm chọn không xâm lấn khi không có chống chỉ định.

**Chưa nêu:** tiêu chuẩn thất bại của thở không xâm lấn.

**Cần kiểm chứng:** các mục có dấu `*`. Liều thuốc cần đối chiếu phác đồ bệnh viện.

## Ghi chú

### Bảng 1 và 4

**Nguồn:** Bài 8, Bài 9, và TCVĐ Bài 3.

**Đính chính Bảng 2:** tôi đã ghi «độ nặng cơn hen cấp: tài liệu chưa nêu tiêu chuẩn». TCVĐ Bài 3 có nêu các dấu hiệu cơn hen nặng và dấu báo động ngưng thở (đã đưa vào Bảng 1, mục B). Tuy vậy, đó chưa phải bảng phân độ với ngưỡng cụ thể.

**Cần kiểm chứng:** các mục có dấu `*` ở Bảng 1 (mục A, B) và Bảng 4 (bước 7).

### Bảng 2

**Nguồn:** Bài 8, mục 2–6, Bảng 8.1–8.3, Sơ đồ 8.1, Hình 8.1–8.2 (bài trích GINA 2020, GOLD 2020).

**Điểm cần đối chiếu trong tài liệu**

- Mục 5.1.3 gắn khò khè đa âm với đường lớn, đơn âm với đường nhỏ. Mục 3.3.5 và Bảng 8.2 (loại 2) cho hướng ngược lại ở các trường hợp điển hình, nên bảng theo hai mục này.
- Đáp án câu 6 chọn CT là cận lâm sàng đầu tiên, còn mục 4.2.1 chỉ định X quang ngực cho tất cả. Bảng theo mục 4.2.1.
- Đáp án câu 8 chọn đo PEF 2 tuần, mục 4.1 nêu test thách thức phế quản. Cả hai đều là bằng chứng hợp lệ theo Bảng 8.3.
- Câu 4 kết luận có đáp ứng giãn phế quản dựa trên FVC (+22%, +0,23 L) dù FEV1 chỉ +6%, trong khi Bảng 8.3 chỉ nêu FEV1.
- Bảng 8.1 xếp phù phổi, thuyên tắc phổi vào đường dẫn khí nhỏ. Bảng này đặt chúng ở hàng yếu tố gây nhiễu.
- Phân mức suy hô hấp: «PaCO2 tăng so với nền» có ở cả hai mức nên không phân biệt được, và khoảng FiO2 35–40% không được xếp mức.

**Danh mục cần kiểm chứng**

- Vị trí tắc nghẽn, hàng tiêu chuẩn: hình dạng đường cong lưu lượng thể tích (Hình 8.1 trong bản text chỉ có nhãn).
- Hen và COPD, hàng gây nhiễu: ý về đáp ứng giãn phế quản ở COPD.
- Hen và COPD, hàng phân độ: từ GOLD 2023, nhóm C và D đã gộp thành nhóm E*.

**Không lập cột riêng:** giãn phế quản, viêm tiểu phế quản, u hoặc lao phế quản, dị vật (nằm ở hàng bệnh nguyên).

**Bước tiếp theo:** Bảng 3 với các cặp hen và COPD, tắc đường thở lớn và hen, khò khè do suy tim và hen.

### Ghi chú - Bảng 3

**Nguồn:** Bài 8, Bài 3 (suy tim), Bài 6 (ho ra máu), và TCVĐ Bài 3 (khó thở).

**Điểm cần đối chiếu**

- D-dimer: TCVĐ chỉ dùng khi nguy cơ thấp, Bài 6 nêu thấp và trung bình. Bảng theo Bài 6; khi áp dụng cần loại D-dimer độ nhạy cao*.
- Ba ngưỡng NT-proBNP theo tuổi dùng để hướng đến suy tim, không dùng để loại trừ.
- Khò khè làm giảm khả năng suy tim (LR+ 0,22, Bài 3) nhưng không loại trừ được hen tim.

**Cần kiểm chứng:** các mục có dấu `*` ở cặp 1, 2, 3 và ý về D-dimer độ nhạy cao.
