## Tiếp cận Lâm sàng

```matrix
type: map
title: "Khó thở: cơ quan × cơ chế"
courseLabels: {a: "cấp", c: "mạn", n: "chưa rõ"}
sections:
  - name: "I. Đường dẫn khí (tạng rỗng)"
    columns: ["Trong lòng", "Viêm, dị ứng", "U, khối", "Chèn ép ngoài", "Chức năng, cấu trúc"]
    rows:
      - organ: "Hầu, thanh quản (ngoài lồng ngực)"
        cells:
          "Trong lòng": ["Dị vật [a]", "HC nhỏ mũi sau [n]"]
          "Viêm, dị ứng": ["Phản vệ [a]", "Phù mạch [n]",
              "Phù thanh quản [n]", "Viêm thanh thiệt [n]",
              "Viêm thanh quản [n]", "Bạch hầu [n]", "Ho gà [n]",
              "Áp xe sau hầu [n]", "Klebsiella rhoscleroma [n]",
              "Viêm khớp cricoarytenoid [n]",
              "Viêm đa khớp tái phát [n]", "U hạt Wegener [n]"]
          "U, khối": ["U thanh quản [c]", "U lành, u ác [n]",
              "Polyp, u mạch máu [n]", "U hạt sau nội soi [n]",
              "Amiđan phì đại [n]", "Phình thanh quản [n]",
              "Tụ máu dây thanh [n]"]
          "Chèn ép ngoài": ["Bướu giáp [c]", "U vùng cổ [c]"]
          "Chức năng, cấu trúc": ["Liệt dây thanh [c]",
              "RL chức năng dây thanh [c]",
              "Dây thanh vận động nghịch thường [n]",
              "Sụn phễu chuyển động bất thường [n]",
              "Vận động mô mềm trên thanh môn [n]",
              "Màng thanh quản [n]", "Béo phì [n]"]
      - organ: "Khí quản, phế quản lớn (> 2 mm)"
        cells:
          "Trong lòng": ["Dị vật [a]"]
          "Viêm, dị ứng": ["Viêm phế quản [a]", "Viêm khí quản vi trùng [n]",
              "Viêm khí quản Herpes [n]", "Lao phế quản [n]"]
          "U, khối": ["U lành, u ác [n]", "U phổi gây tắc [c]"]
          "Chèn ép ngoài": ["U phổi [c]", "Bướu cổ xâm lấn [n]",
              "Vòng ĐM chủ bên phải [n]", "Mạch máu lớn, dị dạng [n]",
              "Hạch, nang, u [n]", "Thực quản giãn [n]"]
          "Chức năng, cấu trúc": ["Hẹp khí quản [n]", "Nhuyễn khí quản [n]",
              "Vòng niêm mạc gây hẹp [n]"]
      - organ: "Đường dẫn khí nhỏ (< 2 mm)"
        cells:
          "Trong lòng": ["Hít sặc [n]"]
          "Viêm, dị ứng": ["Hen [a,c]", "COPD, đợt cấp [a,c]",
              "Giãn phế quản, đợt cấp [a,c]", "Viêm tiểu phế quản [n]"]
          "U, khối": ["Ung thư [n]", "Ung thư biểu mô bạch mạch [n]"]
          "Chèn ép ngoài": "chưa nêu"
          "Chức năng, cấu trúc": ["Bẫy khí, khí phế thủng [c]", "Xơ nang [n]"]

  - name: "II-a. Nhu mô, phế nang (tạng đặc)"
    columns: ["Nhiễm trùng", "Viêm không nhiễm, mô kẽ", "Dịch, máu", "U, khối"]
    rows:
      - organ: "Phổi"
        cells:
          "Nhiễm trùng": ["Viêm phổi [a]", "Cúm, COVID-19, SARS [a]",
              "Viêm phổi hít [n]", "Viêm phổi Pneumocystis [n]",
              "Lao phổi [n]", "Áp xe phổi [n]"]
          "Viêm không nhiễm, mô kẽ": ["Bệnh phổi mô kẽ, xơ phổi [c]",
              "ARDS [a]", "Tổn thương phổi cấp do thuốc phiện [a]",
              "Viêm phổi quá mẫn [n]", "Lymphangioleiomyomatosis [n]"]
          "Dịch, máu": ["Phù phổi cấp [a]", "Ho ra máu nặng [a]", "Dập phổi [n]"]
          "U, khối": ["U phổi [c]"]
  - name: "II-b. Mạch máu phổi"
    columns: ["Tắc", "Tăng áp, shunt", "Viêm"]
    rows:
      - organ: "Tuần hoàn phổi"
        cells:
          "Tắc": ["Thuyên tắc phổi [a,c]", "Thuyên tắc mỡ [a]", "Thuyên tắc ối [a]"]
          "Tăng áp, shunt": ["Tăng áp phổi [c]", "Shunt phải-trái [c]"]
          "Viêm": "chưa nêu"

  - name: "III-a. Bơm hô hấp: màng phổi"
    columns: ["Tràn khí", "Tràn dịch", "Viêm", "U"]
    rows:
      - organ: "Màng phổi"
        cells:
          "Tràn khí": ["TKMP: tự phát, chấn thương, thủ thuật, áp lực [a,c]"]
          "Tràn dịch": ["TDMP [c]", "Mủ màng phổi [n]", "Tràn máu [n]"]
          "Viêm": ["Viêm màng phổi (lupus, viêm phổi) [n]"]
          "U": ["Mesothelioma [n]", "K di căn [n]"]
  - name: "III-b. Nguyên nhân gây TDMP (tất cả [n])"
    columns: ["Dịch thấm", "Dịch tiết"]
    rows:
      - organ: "TDMP"
        cells:
          "Dịch thấm": ["Suy tim", "Xơ gan", "HC thận hư", "Thẩm phân phúc mạc",
              "Tràn nước tiểu màng phổi", "Phù niêm", "Xẹp phổi cấp",
              "VMNT co thắt", "Tắc TM chủ trên", "Thuyên tắc phổi",
              "Phổi nhốt (nguồn ghi 'nhớt')"]
          "Dịch tiết": ["Cận viêm phổi", "Mủ màng phổi", "Lao", "Ung thư",
              "Thuyên tắc phổi", "Virus, nấm, rickettsia, KST",
              "Bệnh mô liên kết", "Asbestos", "HC Meigs", "Bệnh lý tụy",
              "Vỡ thực quản", "Tăng urê máu", "Xẹp phổi mạn", "Phổi nhốt",
              "Dưỡng trấp", "Sarcoidosis", "Thuốc", "HC sau NMCT"]
  - name: "III-c. Bơm hô hấp: thành ngực, bụng"
    columns: ["Khung xương", "Đè đẩy, hạn chế", "Chấn thương"]
    rows:
      - organ: "Thành ngực, bụng"
        cells:
          "Khung xương": ["Gù vẹo cột sống [c]"]
          "Đè đẩy, hạn chế": ["Béo phì nhiều [c]", "Thai lớn [c]", "Báng bụng [c]",
              "Thoát vị thành bụng [c]", "Tăng áp lực ổ bụng [c]"]
          "Chấn thương": ["Chấn thương cổ, ngực, bụng [n]"]
  - name: "III-d. Bơm hô hấp: thần kinh, cơ"
    columns: ["Thần kinh", "Thần kinh-cơ", "Cơ"]
    rows:
      - organ: "Thần kinh, cơ"
        cells:
          "Thần kinh": ["Xơ cột bên teo cơ [c]", "RL, liệt TK hoành [c]",
              "Guillain-Barré [n]"]
          "Thần kinh-cơ": ["Nhược cơ [n]"]
          "Cơ": ["Liệt cơ hoành [c]", "Viêm đa cơ [c]", "Viêm da cơ [c]",
              "McArdle [c]", "Bệnh ti thể [c]"]

  - name: "IV-a. Tim"
    columns: ["Thiếu máu cục bộ", "Cơ tim", "Van, vách", "Nhịp", "Thể lực"]
    rows:
      - organ: "Tim"
        cells:
          "Thiếu máu cục bộ": ["HC vành cấp [a]", "Bệnh mạch vành [c]"]
          "Cơ tim": ["Suy tim, gồm hen tim [a,c]", "Bệnh cơ tim hạn chế [c]"]
          "Van, vách": ["Bệnh van tim [c]", "Shunt trong tim [c]"]
          "Nhịp": ["Rối loạn nhịp [c]"]
          "Thể lực": ["Suy mòn thể lực [c]"]
  - name: "IV-b. Màng ngoài tim"
    columns: ["Viêm, co thắt", "Tràn dịch"]
    rows:
      - organ: "Màng ngoài tim"
        cells:
          "Viêm, co thắt": ["VMNT co thắt [c]"]
          "Tràn dịch": ["TDMNT [c]",
              "Chèn ép tim cấp: chấn thương, ác tính, urê huyết cao, nhiễm trùng [a]"]

  - name: "V. Ngoài tim phổi"
    columns: ["Máu", "Độc chất", "Trung tâm hô hấp", "Tâm lý"]
    rows:
      - organ: "Toàn thân"
        cells:
          "Máu": ["Thiếu máu cấp nặng [a]", "Thiếu máu mạn [c]"]
          "Độc chất": ["CO [n]", "Salicylate [n]", "Phospho hữu cơ [n]"]
          "Trung tâm hô hấp": "chưa nêu bệnh cụ thể"
          "Tâm lý": ["Khó thở do tâm lý [n]", "Giả hen, thở rít tâm lý [n]"]
caption:
  - "Người lớn tuổi: HC vành cấp có thể chỉ biểu hiện khó thở (N1)"
  - "ECG, men tim bình thường không loại trừ bệnh tim (N1)"
  - "Không có ran không loại trừ suy tim mất bù, viêm phổi (N1)"
  - "BN ứ CO2 có thể yên lặng, dễ bỏ sót (N1)"
```

```matrix
title: "Khẳng định: nhóm lớn"
cellStyle: fill
layout: { head: 110, min: 900 }
columns:
  - { id: dk, label: "Đường dẫn khí" }
  - { id: pho, label: "Phổi", sub: "nhu mô, mạch máu" }
  - { id: bom, label: "Bơm hô hấp", sub: "màng phổi, thành ngực, thần kinh-cơ" }
  - { id: tim, label: "Tim", sub: "gồm màng ngoài tim" }
  - { id: ngoai, label: "Ngoài tim phổi", sub: "máu, độc chất, tâm lý" }
rows:
  - name: "Bệnh sử, tiền căn"
    sub: "thúc đẩy, thời gian, mức độ, đi kèm, thuốc"
    group: "Lâm sàng"
    cells:
      dk: "không có yếu tố chắc chắn"
      pho: "không có yếu tố chắc chắn"
      bom: "không có yếu tố chắc chắn"
      tim: "không có yếu tố chắc chắn"
      ngoai: "không có yếu tố chắc chắn"
  - name: "Khám"
    group: "Lâm sàng"
    cells:
      dk:
        - { t: "Khò khè, rít thanh quản, ran rít, ran ngáy, ứ khí: đủ kết luận CÓ tắc nghẽn và chỗ hẹp nhiều nhất trong ca nặng cần cấp cứu; chưa nói được nguyên nhân (N2 Bài 8 mục 5)" }
      pho: "không có yếu tố chắc chắn: không triệu chứng đơn độc nào xác định hay loại trừ viêm phổi (N2 Bảng 9.2)"
      bom: "không có yếu tố chắc chắn: hội chứng 3 giảm không đặc hiệu cho TDMP (N2 Bài 7 mục 3)"
      tim: "không có yếu tố chắc chắn: độ nhạy, độ đặc hiệu của khám tim phổi rất giới hạn trong suy tim mất bù cấp (N1 mục 6.3.2)"
      ngoai: "không có yếu tố chắc chắn"
  - name: "Xét nghiệm, thăm dò chức năng"
    group: "Cận lâm sàng"
    cells:
      dk:
        - { t: "Hô hấp ký: FEV1/FVC < 0,7 hoặc < LLN xác định tắc nghẽn thở ra (N2 Bài 8 mục 4.1)" }
        - { t: "COPD: FEV1/FVC < 0,7 sau test giãn phế quản + triệu chứng phù hợp + phơi nhiễm có ý nghĩa (N2 Bài 8 mục 6.1.1)" }
        - { t: "Hen: triệu chứng hô hấp phù hợp + giới hạn luồng khí dao động: test giãn phế quản (+) (FEV1 tăng > 12% và 200 mL), PEF dao động > 10%, test thách thức (+) (FEV1 giảm > 20%) (N2 Bảng 8.3)" }
      pho:
        - { t: "Chưa có xét nghiệm máu xác định nhóm trong nguồn. Xét nghiệm tác nhân (cấy, AFB, PCR) chỉ xác định căn nguyên, không xác định có viêm phổi hay không (N2 Bài 9 mục 8.1)" }
      bom:
        - { t: "Chọc dịch màng phổi: tiêu chuẩn Light phân dịch tiết / thấm (nhạy 99,5% với dịch tiết, đúng 93–96% số ca); triglycerid > 110 mg/dL = dưỡng trấp; cholesterol > 200 mg/dL (TG thấp) = giả dưỡng trấp; Hct dịch / Hct máu > 0,5 = tràn máu màng phổi (N2 Bài 7 mục 4.3)" }
        - { t: "Thần kinh-cơ: chưa có trong nguồn, cần bổ sung*" }
      tim:
        - { t: "Men tim tăng-giảm có động học + ECG đổi động học, đo lặp lại đến khi xác định hoặc loại trừ: xác định hội chứng vành cấp (N1 mục 3.1.1). Men tim tăng đơn độc chưa đủ vì cũng tăng ở thuyên tắc phổi, nhiễm trùng huyết, viêm cơ tim, suy thận (N1 mục 6.4.4)" }
        - { t: "Suy tim EF ≥ 40%: BNP > 35 hoặc NT-proBNP > 125 pg/mL là một thành phần của tiêu chuẩn, phải kèm tổn thương cấu trúc hoặc rối loạn chức năng tâm trương (N1 Bảng 6)" }
      ngoai:
        - { t: "Hb, Hct: đánh giá mức độ và diễn tiến thiếu máu cấp; chưa chứng minh thiếu máu là nguyên nhân khó thở (N1 mục 3.1.11)" }
        - { t: "CO, salicylate: chưa có trong nguồn, cần bổ sung*" }
        - { t: "Tâm lý: không có xét nghiệm khẳng định; là chẩn đoán sau cùng sau khi loại trừ tổn thương thực thể (N1 mục 6.2)" }
  - name: "Hình ảnh học, nội soi"
    group: "Cận lâm sàng"
    cells:
      dk:
        - { t: "CT ngực lát mỏng, tái tạo khí đạo: xác định tắc nghẽn, vị trí, mức độ, độ dài đoạn hẹp (N2 Bài 8 mục 4.2.2)" }
        - { t: "Nội soi phế quản: thấy trực tiếp dị vật, lao phế quản, ung thư phế quản, hẹp do vòng niêm mạc; sinh thiết; lấy dị vật (N1 mục 3.1.9; N2 Bài 8 mục 4.2.3)" }
      pho:
        - { t: "Viêm phổi: lâm sàng phù hợp + thâm nhiễm mới trên X quang ngực thì xác nhận; độ nhạy X quang 75%, có thể bình thường ở giai đoạn sớm (N2 Bài 9 mục 4.2.1, 5.1; N1 mục 6.4.1)" }
        - { t: "Thuyên tắc phổi: CTPA dương tính ở người có xác suất lâm sàng trung bình hoặc cao thì chấp nhận chẩn đoán; độ đặc hiệu CTPA 96% (ESC/ERS 2019*)" }
      bom:
        - { t: "Tràn khí màng phổi: khí trong khoang màng phổi thấy được trên X quang khi đủ nhiều (N1 mục 3.1.7, 6.4.1)" }
        - { t: "Tràn dịch màng phổi: mờ góc sườn hoành (cần 200–300 mL ở phim thẳng, 50 mL ở phim nghiêng); siêu âm thấy khoảng echo trống giữa hai lá màng phổi, tốt hơn X quang (N2 Bài 7 mục 4.1, 4.2)" }
        - { t: "Báng bụng: siêu âm bụng là tiêu chuẩn vàng, thấy được khoảng 100 mL (N1 Bài 9)" }
        - { t: "Thần kinh-cơ, thành ngực: chưa có trong nguồn, cần bổ sung*" }
      tim:
        - { t: "Siêu âm tim: bằng chứng khách quan tổn thương cấu trúc hoặc rối loạn chức năng tim lúc nghỉ + triệu chứng thì xác định suy tim; phân loại theo LVEF (< 40%, 40–49%, ≥ 50%) (N1 Bảng 5, 6)" }
        - { t: "Chèn ép tim: siêu âm thấy lớp dịch màng ngoài tim và đè sụp thành thất phải thì tâm trương (N1 mục 3.1.3)" }
        - { t: "Bệnh van tim, rối loạn vận động vùng: siêu âm tim 2D + Doppler (N1 mục 4.2)" }
      ngoai: "không áp dụng: nhóm này không xác định bằng hình ảnh học*"
```

:::details{summary="Đại cương & Cơ chế Sinh lý bệnh"}

Khó thở là cảm giác chủ quan của bệnh nhân, có thể diễn tiến cấp tính (từ vài giờ đến vài ngày), bán cấp (vài ngày đến vài tuần) hoặc mạn tính (kéo dài trên (4 - 8) tuần).

Khó thở xảy ra khi có sự mất cân bằng giữa nhu cầu thông khí của trung tâm hô hấp và khả năng đáp ứng của hệ thống hô hấp - tuần hoàn:

- **Hệ hô hấp:** Rối loạn vận chuyển khí (khí phế quản), bơm hô hấp (cơ hô hấp, lồng ngực) hoặc bộ phận trao đổi khí (mô kẽ, phế nang).
- **Hệ tim mạch:** Suy giảm chức năng co bóp tâm thu/tâm trương, bệnh van tim, bệnh màng ngoài tim, hoặc thiếu máu cục bộ cơ tim cấp tính gây sung huyết phổi và giảm tưới máu mô.
- **Cơ chế khác:** Thiếu máu mạn tính, rối loạn chuyển hóa (toan chuyển hóa), nguyên nhân tâm lý.

:::

### Tính chất của khó thở

Hoàn cảnh & Thời gian khởi phát:

- **Khởi phát đột ngột / Cấp tính (vài phút đến vài giờ):** Gợi ý các nguyên nhân cấp cứu như Cơn hen phế quản cấp, Đợt cấp COPD, Phù phổi cấp, Thuyên tắc phổi, Tràn khí màng phổi tự phát, Hội chứng vành cấp, Chèn ép tim cấp, Dị vật đường thở hoặc Phản ứng phản vệ.
- **Khởi phát từ từ / Mạn tính (vài tuần đến vài tháng):** Bệnh phổi tắc nghẽn mạn tính (COPD), Bệnh phổi kẽ, Suy tim mạn, Thiếu máu mạn, Tràn dịch màng phổi.

Tư thế & Thời điểm xuất hiện khó thở:

- **Khó thở khi nằm (Orthopnea):** Bệnh nhân xuất hiện hoặc tăng khó thở khi nằm phẳng, giảm khi ngồi dậy hoặc kê cao đầu. Là dấu hiệu đặc trưng của [Suy tim](../Tim%20mạch/Suy%20tim.md) sung huyết (do tái phân bố dịch từ ngoại biên về tuần hoàn trung tâm), nhưng cũng có thể gặp ở bệnh nhân béo phì, báng bụng lượng nhiều, hoặc bệnh phổi nặng.
- **Khó thở kịch phát về đêm (Paroxysmal Nocturnal Dyspnea - PND):** Bệnh nhân đang ngủ ((1 - 3) giờ sau khi ngủ) phải đột ngột bật dậy để hít thở. Đây là dấu hiệu rất đặc hiệu cho [Suy tim](../Tim%20mạch/Suy%20tim.md).
- **Khó thở khi gắng sức:** Xuất hiện ở giai đoạn sớm của suy tim hoặc bệnh phổi mạn tính, tiến triển tăng dần.

Cảm giác khó thở:

- _"Căng ngực" / "Co thắt":_ Co thắt phế quản (Hen, COPD), phù mô kẽ.
- _"Tăng công thở" / "Gắng sức hít thở":_ COPD, bệnh thần kinh - cơ, giới hạn lồng ngực.
- _"Đói không khí" / "Phải hít thở sâu":_ Tăng xung động hô hấp (Suy tim sung huyết, Thuyên tắc phổi, Hen).
- _"Thở nặng nề" / "Mệt lả":_ Bệnh nhân suy mòn, ít vận động, bệnh tim/phổi đi kèm.

### Mức độ khó thở

Thang điểm khó thở mMRC (modified Medical Research Council)

- mMRC 0: Chỉ khó thở khi hoạt động thể lực mạnh.
- mMRC 1: Khó thở khi đi vội trên đường bằng hoặc đi lên dốc nhẹ.
- **mMRC 2:** Đi chậm hơn người cùng tuổi vì khó thở, hoặc phải dừng lại để thở khi đi bộ trên đường bằng.
- mMRC 3: Phải dừng lại để thở sau khi đi bộ khoảng 100 mét (hoặc sau vài phút) trên đường bằng.
- mMRC 4: Quá khó thở không thể rời khỏi nhà, hoặc khó thở ngay cả khi mặc/thay quần áo.

### Triệu chứng kèm theo

- **Đau ngực:** Gợi ý Hội chứng vành cấp, Thuyên tắc phổi, Tràn khí màng phổi, Viêm phổi/màng phổi.
- **Vã mồ hôi, hồi hộp:** Phản ứng giao cảm rầm rộ (Hội chứng vành cấp, Phù phổi cấp, Rối loạn nhịp).
- **Ho & Khạc đờm:** Đờm mủ (Viêm phổi, đợt cấp COPD/Hen), đờm bọt hồng (Phù phổi cấp).
- **Khò khè, nặng ngực** (hen)
- **Sốt, lạnh run:** Nhiễm trùng hô hấp (Viêm phổi, viêm phế quản).
- **Ho ra máu:** Thuyên tắc phổi, Lao phổi, Ung thư phổi, Hẹp van hai lá.
- Chảy mũi, nghẹt mũi (nhiễm siêu vi thúc đẩy đợt cấp hen và COPD)

### Tiền căn

**Bản thân:** Tiền căn Hen, COPD, Bệnh mạch vành, Tăng huyết áp, Đái tháo đường, Suy thận, Thuyên tắc huyết khối tĩnh mạch sâu (DVT). Tiền căn nghiện thuốc lá (tính theo gói-năm).

**Dùng thuốc:** Thói quen tuân thủ điều trị suy tim, thuốc làm kích phát cơn hen (Aspirin, NSAIDs, Chẹn Beta).

---

## Thăm khám Thực thể

### Suy Hô hấp Cấp

- Nhịp thở (> 30 lần/phút) hoặc (< 10 lần/phút).
- Mạch (> 120 lần/phút) hoặc nhịp chậm bất thường.
- Chỉ số (SpO_2 < 90%) (khí trời).
- Co kéo cơ hô hấp phụ (cơ ức đòn chũm, cơ liên sườn), thở rên, thở rút lõm lồng ngực.
- Vã mồ hôi, xanh tím niêm mạc, đầu chi.
- Rối loạn tri giác (bứt rứt, lơ mơ, hôn mê - dấu hiệu ứ (CO_2) nặng hoặc thiếu (O_2) máu).
- Khó nói chuyện (không nói được trọn câu).

### Khám Cơ quan

**Khám Phổi:**

- Tắc nghẽn đường HH dưới:
  - _Thở rít (Stridor):_ - Tắc nghẽn đường dẫn khí lớn ngoài/trong lồng ngực (dị vật, phù thanh quản).
  - _Khò khè, ran rít, ran ngáy:_ Co thắt phế quản (Hen, COPD, "Hen tim").
- Ran nổ, ran ẩm khu trú:_ Viêm phổi thùy, áp xe phổi.
- _Ran nổ/ran ẩm rải rác 2 đáy phổi (dâng lên cao):_ Suy tim sung huyết, Phù phổi cấp, Bệnh phổi kẽ.
- _Rì rào phế nang giảm đều hoặc mất 1 bên:_ Tràn dịch màng phổi, Tràn khí màng phổi, Xẹp phổi

**Khám Tim mạch:** - Mỏm tim lệch ngoài (Tim to). - Tiếng tim bất thường: Tiếng Ngựa phi **Gallop T3** (chỉ điểm suy tim cấp/mất bù), âm thổi van tim. - Tĩnh mạch cảnh nổi ((45^circ)), Phản hồi gan - tĩnh mạch cảnh (+). - Mạch nghịch (Pulsus paradoxus): Hen nặng, Chèn ép tim cấp

**Khám Toàn thân & Ngoại biên:** - Phù mềm đối xứng 2 cẳng chân (Suy tim, Hội chứng thận hư, Xơ gan). - Sưng đau chi dưới 1 bên (Gợi ý Huyết khối tĩnh mạch sâu (rightarrow) Thuyên tắc phổi). - Ngón tay dùi trống (Bệnh phổi mạn tính, Bệnh tim bẩm sinh tím, Ung thư phổi).

---

## Các nguyên nhân Khó thở

### Nguyên nhân Khó thở Cấp tính (Cần loại trừ cấp cứu)

| Nhóm cơ quan | Nguyên nhân bệnh lý thường gặp                                                                                                                                                                                                                                                                                                                                                                                  |
| :----------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Tim mạch** | • **Hội chứng mạch vành cấp:** Nhồi máu cơ tim cấp (ở người lớn tuổi, ĐTĐ có thể biểu hiện duy nhất là khó thở).<br/>• **Suy tim cấp / Phù phổi cấp:** Quá tải thể tích tuần hoàn cấp tính.<br/>• **Chèn ép tim cấp:** Tụ dịch màng ngoài tim gây cản trở đổ đầy.<br/>• **Rối loạn nhịp tim cấp.**                                                                           |
| **Hô hấp**   | • **Co thắt phế quản:** Đợt kịch phát Hen phế quản, Đợt cấp COPD.<br/>• **Thuyên tắc phổi:** Tắc mạch máu phổi cấp tính.<br/>• **Tràn khí màng phổi tự phát / áp lực:** Giảm âm phế bào, gõ vang 1 bên.<br/>• **Nhiễm trùng hô hấp:** Viêm phổi nặng, Viêm phế quản - phế viêm.<br/>• **Tắc nghẽn đường hô hấp trên:** Dị vật đường thở, Phù thanh quản phản vệ. |

### Nguyên nhân Khó thở Mạn tính

| Nhóm cơ quan                    | Nguyên nhân bệnh lý thường gặp                                                                                        |
| :------------------------------ | :-------------------------------------------------------------------------------------------------------------------- |
| **Tim mạch**                    | Suy tim mạn tính, Bệnh van tim (Hẹp/Hở van 2 lá, van ĐMC), Bệnh cơ tim, Viêm màng ngoài tim co thắt. |
| **Hô hấp**                      | COPD, Hen phế quản mạn, Giãn phế quản, Bệnh phổi kẽ (Xơ phổi), Lao phổi cũ/xơ hóa, Ung thư phổi.   |
| **Thành ngực & Thần kinh - Cơ** | Gù quẹo cột sống, Béo phì nặng, Báng bụng lượng nhiều, Bệnh lý nhược cơ, Liệt cơ hoành.                    |
| **Bệnh toàn thân & Chuyển hóa** | Thiếu máu mạn tính nặng, Cường giáp, Toan chuyển hóa (Kussmaul), Rối loạn dạng cơ thể / Lo âu.         |

---

## Chỉ định Cận lâm sàng & Quy trình Chẩn đoán

### Các Cận lâm sàng Bắt buộc Ban đầu

- **X-quang ngực thẳng (PA):** Bắt buộc thực hiện ở hầu hết bệnh nhân khó thở Giúp đánh giá kích thước bóng tim, dấu hiệu ứ huyết phổi, thâm nhiễm phế nang (viêm phổi), tràn dịch/tràn khí màng phổi, ứ khí phế thũng.
- **Điện tâm đồ (ECG 12 chuyển đạo):** Bắt buộc Tầm soát thiếu máu cục bộ cơ tim (ST-T biến đổi), phì đại các buồng tim, rối loạn nhịp (Rung nhĩ), dấu hiệu căng giãn thất phải ((S_I Q_{III T_{III) trong thuyên tắc phổi).
- **Khí máu động mạch (ABG) / (SpO_2):** Đánh giá mức độ suy hô hấp, giảm (PaO_2), tăng (PaCO_2) (ứ trệ thông khí) và trạng thái toan-kiềm.

### Các Cận lâm sàng Chuyên sâu theo Định hướng Lâm sàng

- **Chỉ dấu sinh học Tim mạch:**
  - **(BNP) / (NT-proBNP):** Tiêu chuẩn vàng phân biệt khó thở do tim vs. khó thở không do tim. ((BNP < 100 pg/mL) có giá trị tiên đoán âm (> 90%) để loại trừ suy tim cấp).
  - **hs-Troponin (T hoặc I):** Tầm soát Hội chứng vành cấp hoặc tổn thương cơ tim.
  - **D-Dimer:** Tầm soát thuyên tắc phổi ở bệnh nhân có nguy cơ lâm sàng thấp/trung bình (thang điểm Well).
- **Siêu âm tim Doppler:** Đánh giá phân suất tống máu thất trái ((EF)), chức năng thất phải, bệnh van tim, áp lực động mạch phổi ((PAPs)), tràn dịch màng ngoài tim.
- **Hô hấp ký & Test giãn phế quản:** Đánh giá hội chứng tắc nghẽn ((FEV_1/FVC < 0{,7)), đo độ phục hồi phế quản trong Hen và COPD (thực hiện khi bệnh nhân đã qua đợt cấp ổn định).
- **CT-scan ngực (hoặc CT cắt lớp vi tính động mạch phổi - CTA):** Xác định thuyên tắc phổi, bệnh phổi kẽ, giãn phế quản hoặc khối u hô hấp.

---

## Sơ đồ Thuật toán Tiếp cận Bệnh nhân Khó thở (YDS / Harrison)

```
                         [ BỆNH NHÂN KHÓ THỞ ]
                                    |
            +-----------------------+-----------------------+
            |                                               |
  [ CÓ DẤU HIỆU NGUY HIỂM / SUY HÔ HẤP ]       [ KHÔNG DẤU HIỆU NGUY HIỂM ]
  • Nhịp thở > 30 l/p, SpO2 < 90%               |
  • Co kéo cơ hô hấp phụ, bứt rứt/lơ mơ          v
  • Khó nói trọn câu, vã mồ hôi, tím tái   [ KHAI THÁC BỆNH SỬ & TIỀN CĂN ] [cite: 98]
            |                                  • Thời gian, tư thế, tính chất [cite: 98]
            v                                  • Triệu chứng kèm theo (Đau ngực, ho, sốt) [cite: 99]
  [ XỬ TRÍ CẤP CỨU KHẨN ]                      • Tiền căn: Hen, COPD, Mạch vành, ĐTĐ
  • Thở O2 / Thông khí nhân tạo [cite: 2, 100]               |
  • Bốc tách & Thiết lập đường truyền                       v
            |                                  [ KHÁM THỰC THỂ CƠ QUAN ] [cite: 98]
            +-----------------------+----------• Phổi: Ran nổ, ran ẩm, khò khè, rì rào PB
                                    |          • Tim: T3 Gallop, âm thổi, TMC nổi
                                    v          • Chi: Phù 2 chân / Sưng đau 1 bên
                  [ CẬN LÂM SÀNG DIỆN RỘNG HÀNG ĐẦU ]            |
                  • X-quang ngực thẳng                  v
                  • ECG 12 chuyển đạo       [ NGUYÊN NHÂN ĐỊNH HƯỚNG ]
                  • Khí máu động mạch / SpO2 [cite: 102]          |
                                    |                             |
          +-------------------------+-----------------------------+
          |                         |                             |
          v                         v                             v
[ HƯỚNG TIM MẠCH ]        [ HƯỚNG HÔ HẤP ]            [ NGUYÊN NHÂN KHÁC ]
• BNP / NT-proBNP [cite: 102]    • Hô hấp ký (khi ổn) [cite: 32]   • CTM, Ion đồ, Chức năng thận
• hs-Troponin [cite: 102]        • CT-scan ngực / CTA [cite: 28]   • Chức năng tuyến giáp [cite: 98]
• Siêu âm tim Doppler   • D-Dimer (Thuyên tắc) [cite: 102] • Khí máu động mạch [cite: 102]
```

## Khó thở do Tim

### HC suy tim - Khó thở mạn

Khó thở khi gắng sức (Dyspnea on Exertion) thường xuất hiện ở _giai đoạn sớm nhất của HC suy tim_, Diễn tiến thành khó thở khi nằm đầu thấp (Orthopnea) khó thở kịch phát về đêm (Paroxysmal Nocturnal Dyspnea - PND)

Cơn Phù phổi cấp do tim:

- Khởi phát cấp tính dữ dội, tiến triển cực kỳ nhanh (thường về đêm hoặc sau khi gắng sức/xúc động).
- Thở nhanh đói khí, ngạt thở ("chết đuối trên cạn"), vật vã, vã mồ hôi hột, **ho khạc đờm bọt hồng**, nghe phổi có ran ẩm dâng nhanh từ 2 đáy lên đỉnh phổi.
- Chỉ điểm tình trạng **suy thất trái cấp / quá tải thể tích lòng phế nang mức độ nghiêm trọng**.

:::details{summary="Xác định khó thở khi nằm thông qua thăm khám"}
Khi HBS, phần lớn bệnh nhân đều cảm thấy khó thở giảm khi ngồi và tăng khi nằm, vì vậy để xác định **Khó thở khi nằm** gợi ý suy tim, cần quan sát:

- Khám thực thể ghi nhận bệnh nhân thở gắng sức, co kéo cơ hô hấp phụ khi nằm
- Bệnh nhân xuất hiện hoặc tăng triệu chứng khó thở nhanh chóng (với cảm giác ngộp thở, ho, tức ngực) trong vòng vài phút khi chuyển sang tư thế nằm phẳng, và giảm rõ rệt khi ngồi dậy hoặc nâng cao đầu/ngực.
- Bệnh nhân hoàn toàn không thể nằm phẳng trên giường, bắt buộc phải chọn tư thế ngồi buông thõng hai chân hoặc kê 2–3 gối cao (ngủ ngồi) mới có thể thở được/mới ngủ được.

:::

### Chèn ép tim cấp / Viêm màng ngoài tim / Viêm cơ tim - Khó thở cấp / mạn

Khó thở cấp tính diễn tiến nhanh, giảm hơn khi ngồi cúi người ra phía trước.

- **Triệu chứng kèm theo:** Tam chứng Beck (tụt huyết áp, tĩnh mạch cổ nổi, tiếng tim mờ), mạch nghịch, đau ngực sau xương ức tăng lên khi nằm ngửa và khi hít sâu, tiếng cọ màng ngoài tim.

### HCVC - khó thở cấp

3~~
Khó thở cấp tính xuất hiện đột ngột (ở người già hoặc bệnh nhân đái tháo đường, khó thở có thể là triệu chứng duy nhất tương đương với đau ngực).

**Triệu chứng kèm theo:** Đau ngực kiểu đè ép, siết chặt, nặng trĩu sau xương ức lan lên hàm hoặc tay trái, vã mồ hôi hột, hồi hộp, buồn nôn, nôn, nhịp tim nhanh hoặc tụt huyết áp.

## Khó thở do hô hấp

Rà soát cấu trúc từ ngoài -> trong: màng phổi, nhu mô phổi, đường dẫn khí và mạch máu phổi

### Màng phổi

**Tràn dịch MP**:

**Tràn khí màng phổi:** Khó thở khởi phát đột ngột, dữ dội, kèm theo

- Đau ngực kiểu màng phổi đột ngột một bên kèm khó thở.
- Tiền căn _chấn thương và đặt catheter_ tĩnh mạch trung tâm
- Nghe phổi có rì rào phế nang giảm hoặc mất hẳn bên tổn thương, gõ vang trống, rung thanh giảm (Tam chứng Galliard).

### Nhu mô phổi

**Bệnh phổi kẽ / Xơ phổi:**

- Khó thở mạn tính tiến triển từ từ, tăng lên khi gắng sức.
- **Triệu chứng kèm theo:** Ho khan dai dẳng, ngón tay dùi trống, nghe phổi có **ran nổ khô rải rác hai đáy phổi** ở cuối thì hít vào (tiếng bóc băng dính - velcro rales).

**Viêm phổi mắc phải cộng đồng (CAP):**

- Khó thở cấp tính diễn tiến trong vài giờ đến vài ngày.
- **Triệu chứng kèm theo:** Sốt cao, lạnh run, vã mồ hôi, ho khạc đàm mủ (vàng, xanh) hoặc đàm gỉ sắt, đau ngực kiểu màng phổi (đau nhói tăng khi hít sâu hoặc ho), nghe phổi có ran nổ khu trú hoặc hội chứng đông đặc.

### Đường dẫn khí

Thường gặp: [Tắc nghẽn đường HH dưới](../Hô%20hấp/Tắc%20nghẽn%20đường%20HH%20dưới.md), diễn tiến thành HC ứ khí phế nang

**Hen phế quản (Đợt cấp hen phế quản):** Khó thở kịch phát từng cơn, chủ yếu **thì thở ra**, thở khò khè, hay xuất hiện hoặc nặng lên về đêm muộn và sáng sớm hoặc sau khi tiếp xúc dị nguyên, không khí lạnh, gắng sức. Giảm dần và hết sau khi sử dụng thuốc dãn phế quản

**Phổi tắc nghẽn mãn tính (COPD - Đợt cấp COPD):**

- Khó thở mạn tính, dai dẳng, <u>tiến triển nặng dần</u>; Ho khạc đàm mạn tính.
- VPQ mạn: ho khạc đàm buổi sáng sau thức, đàm nhầy trong dính.
- KPT: lồng ngực hình thùng, KLS dãn rộng, kém di động theo nhịp thở, thì thở ra kéo dài.
Khám thấy ran rít ngáy, RT giảm, RRPN giảm, gõ vang.
- Khò khè tái đi tái lại, thở chúm môi, lồng ngực hình thùng, dấu Hoover (thành ngực di động nghịch thường).
- Trong đợt cấp: khó thở tăng vọt cấp tính kèm kéo dài thì thở ra; đàm chuyển thành đàm mủ vàng/xanh.

**Giãn phế quản:**

- Khó thở mạn tính hoặc gia tăng trong đợt bội nhiễm.
- **Triệu chứng kèm theo:** Ho khạc đàm mủ mạn tính kéo dài (đàm lượng nhiều nhầy mủ), ho ra máu tái đi tái lại, nhiễm trùng hô hấp tái phát, ngón tay dùi trống, nghe phổi có ran ẩm, ran nổ cố định tại vùng tổn thương.

**Dị vật đường thở**

- Thường gặp ở trẻ em và người già trên 75 tuổi.
- Hội chứng xâm nhập

### Mạch máu phổi

**Thuyên tắc phổi cấp:**

- Các yếu tố nguy cơ: rối loạn đông máu, thuốc kháng đông, nằm bất động, hậu phẫu, gãy xương.
- Khó thở đột ngột không giải thích được, xuất hiện ngay cả khi ngồi nghỉ.
- **Triệu chứng kèm theo:** Đau ngực kiểu màng phổi đột ngột (hoặc đau đè ép sau xương ức đối với thuyên tắc lớn), ho khan hoặc ho ra máu tươi, hồi hộp, thở nhanh, nhịp tim nhanh, vã mồ hôi, ngất/tiền ngất, sưng đau một bên cẳng chân (dấu hiệu huyết khối tĩnh mạch sâu chi dưới).

## SƠ ĐỒ LƯU ĐỒ TƯ DUY XỬ TRÍ LÂM SÀNG TẠI GIƯỜNG

```
                             BỆNH NHÂN KHÓ THỞ CẤP
                                       │
                                       ▼
                   [ĐÁNH GIÁ DẤU HIỆU NGUY HIỂM & KHÁM PHỔI/TIM]
                                       │
       ┌───────────────────────────────┴───────────────────────────────┐
       ▼                                                               ▼
HƯỚNG BỆNH LÝ TIM MẠCH                                       HƯỚNG BỆNH LÝ HÔ HẤP
(Khó thở nằm, phù chân, TM cổ nổi, T3)                       (Ho đàm, sốt, khò khè, đau ngực MP)
       │                                                               │
       ├─ BNP/NT-proBNP tăng rất cao ➔ SUY TIM CẤP                     ├─ Ran rít/ngáy, đáp ứng dãn PQ ➔ HEN PHẾ QUẢN
       ├─ ECG ST-T đổi, Troponin (+) ➔ HỘI CHỨNG VÀNH CẤP              ├─ Khó thở mạn, thuốc lá, FEV1/FVC < 0,7 ➔ COPD
       ├─ Tam chứng Beck, SÂT đè sụp buồng tim ➔ CHÈN ÉP TIM           ├─ Sốt cao, X-quang thâm nhiễm ➔ VIÊM PHỔI
       └─ Âm thổi thực thể tại tim ➔ BỆNH VAN TIM                      ├─ Tam chứng Galliard, X-quang trống ➔ TRÀN KHÍ MP
                                                                       └─ Khó thở đột ngột, D-dimer/CTA (+) ➔ THUYÊN TẮC PHỔI
```
