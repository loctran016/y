## Phân thể và tiêu chuẩn chẩn đoán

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

### Ghi chú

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