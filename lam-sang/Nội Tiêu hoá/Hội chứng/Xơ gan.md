```matrix
title: "Bảng 1. Xơ gan: xác định hội chứng và mức độ khẩn"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
layout: { head: 100, min: 640 }
note: "Bài 12 không nêu tỉ số khả dĩ. Dấu * là ý chưa có trong sách, cần kiểm chứng."
sections:
  - title: "A. Xác định hội chứng"
    columns:
      - { id: dau-hieu, label: "Dấu hiệu xác định" }
      - { id: gia-tri, label: "Giá trị chẩn đoán" }
      - { id: phan-biet, label: "Phân biệt ban đầu" }
    rows:
      - name: "Suy tế bào gan"
        cells:
          dau-hieu:
            - { k: LS, t: "Vàng da, sao mạch, lòng bàn tay son, vú to ở nam, phù" }
            - { k: CLS, t: "Albumin giảm, tỉ lệ A/G đảo ngược" }
            - { k: CLS, t: "PT kéo dài, INR tăng" }
          gia-tri:
            - { t: "Cần phối hợp nhiều dấu hiệu" }
            - { t: "PT không sửa được bằng vitamin K: ủng hộ suy gan" }
          phan-biet:
            - { t: "Viêm gan cấp, suy gan cấp" }
            - { t: "Thiếu vitamin K, đông máu nội mạch lan tỏa (Bài 10)" }
      - name: "Tăng áp lực tĩnh mạch cửa"
        cells:
          dau-hieu:
            - { k: LS, t: "Lách to, tuần hoàn bàng hệ cửa - chủ, báng bụng" }
            - { k: CLS, t: "Giãn tĩnh mạch thực quản, tâm phình vị trên nội soi" }
            - { k: CLS, t: "Giảm tiểu cầu, bạch cầu do cường lách" }
          gia-tri:
            - { t: "SAAG ≥ 1,1 g/dL: báng do tăng áp cửa, chính xác 97% (TCVĐ)" }
            - { t: "SAAG cao không đồng nghĩa với xơ gan" }
          phan-biet:
            - { t: "Suy tim, viêm màng ngoài tim co thắt, Budd-Chiari" }
            - { t: "Sán máng, sốt rét gây lách to" }
      - name: "Hình ảnh và đàn hồi gan"
        cells:
          dau-hieu:
            - { k: CLS, t: "Siêu âm: gan teo, lách to, giãn tĩnh mạch cửa và lách, bàng hệ, dịch ổ bụng" }
            - { k: CLS, t: "CT, MRI: bề mặt gan dạng nốt không đều" }
          gia-tri:
            - { t: "Đàn hồi thoáng qua, F4: độ nhạy 87%, độ đặc hiệu 91%" }
            - { t: "ARFI, F4: độ nhạy 90%, độ đặc hiệu 87%" }
          phan-biet:
            - { t: "Gan nhiễm mỡ, viêm gan mạn chưa xơ gan" }
            - { t: "Khối choán chỗ, ung thư gan" }
      - name: "Mô bệnh học"
        cells:
          dau-hieu:
            - { k: CLS, t: "Xơ hóa lan tỏa kèm nốt tái tạo, tiểu thùy giả" }
            - { k: CLS, t: "METAVIR F4; Ishak 5-6" }
          gia-tri:
            - { t: "Tiêu chuẩn vàng" }
            - { t: "Không có mô học vẫn chẩn đoán được bằng lâm sàng, cận lâm sàng, hình ảnh" }
          phan-biet:
            - { t: "Khó sinh thiết khi rối loạn đông máu, giảm tiểu cầu, báng bụng" }
  - title: "B. Tình trạng đe dọa tính mạng"
    columns:
      - { id: nhan-dien, label: "Nhận diện" }
      - { id: tiep, label: "Định hướng tiếp theo" }
    rows:
      - name: "Vỡ tĩnh mạch giãn"
        cells:
          nhan-dien:
            - { k: LS, t: "Nôn máu, tiêu phân đen hoặc máu" }
            - { k: LS, t: "Mạch nhanh, huyết áp tụt, rối loạn tri giác" }
          tiep:
            - { t: "Phân độ mất máu (TCVĐ)" }
            - { t: "Nội soi; tìm não gan, nhiễm khuẩn, suy thận kèm theo" }
      - name: "Viêm phúc mạc nhiễm khuẩn nguyên phát, sốc nhiễm khuẩn"
        cells:
          nhan-dien:
            - { k: LS, t: "Sốt hoặc hạ thân nhiệt, đau bụng; có thể không triệu chứng" }
            - { k: LS, t: "Mới xuất hiện não gan, suy thận, xuất huyết, sốc" }
          tiep:
            - { t: "Chọc dịch báng: bạch cầu đa nhân trung tính, cấy trong chai cấy máu" }
      - name: "Bệnh não gan độ III-IV"
        cells:
          nhan-dien:
            - { k: LS, t: "Lơ mơ, lú lẫn nặng, hung hăng, hôn mê" }
          tiep:
            - { t: "Tìm yếu tố thúc đẩy" }
            - { t: "Loại trừ nguyên nhân rối loạn tri giác khác" }
      - name: "Tổn thương thận cấp, hội chứng gan thận"
        cells:
          nhan-dien:
            - { k: CLS, t: "Creatinin tăng ≥ 0,3 mg/dL trong 48 giờ hoặc ≥ 1,5 lần trong 7 ngày (Bài 17)" }
            - { k: LS, t: "Thiểu niệu trên nền báng bụng" }
          tiep:
            - { t: "Tổng phân tích nước tiểu, siêu âm thận" }
            - { t: "Đánh giá đáp ứng sau ngưng lợi tiểu và bù albumin" }
      - name: "Suy hô hấp, đợt suy gan cấp"
        cells:
          nhan-dien:
            - { k: LS, t: "Khó thở: báng căng, tràn dịch màng phổi, hội chứng gan phổi" }
            - { k: LS, t: "Vàng da tăng nhanh, rối loạn đông máu, rối loạn tri giác" }
          tiep:
            - { t: "SpO2, X-quang ngực*" }
            - { t: "Sách chưa nêu tiêu chuẩn đợt suy gan cấp" }
  - title: "C. Các trục phân loại"
    columns:
      - { id: muc, label: "Các mức" }
      - { id: can-cu, label: "Căn cứ" }
      - { id: y-nghia, label: "Ý nghĩa" }
    rows:
      - name: "Diễn tiến"
        cells:
          muc: ["Còn bù; mất bù"]
          can-cu: ["Có hay không biểu hiện mất bù"]
          y-nghia: ["Sống còn trung vị 12 năm so với 2 năm"]
      - name: "Giai đoạn (EASL)"
        cells:
          muc: ["1-2: còn bù; 3-6: mất bù"]
          can-cu: ["Giãn tĩnh mạch, xuất huyết, dấu mất bù thứ nhất, thứ hai, muộn"]
          y-nghia: ["Tử vong 1 năm 1 - 3 - 20 - 57% (bảng in không gán rõ giai đoạn)"]
      - name: "Chức năng gan"
        cells:
          muc: ["Child-Turcotte-Pugh A, B, C"]
          can-cu: ["Não gan, báng, bilirubin, albumin, PT hoặc INR"]
          y-nghia: ["Sống 1 năm: 100%, 81%, 45%"]
      - name: "Biến chứng"
        cells:
          muc: ["Xuất huyết, báng, nhiễm khuẩn, não gan, gan thận, ung thư gan, khác"]
          can-cu: ["Tiêu chuẩn riêng từng biến chứng"]
          y-nghia: ["Quyết định mức độ khẩn"]
      - name: "Bệnh nguyên"
        cells:
          muc: ["Virus, rượu, thoái hóa mỡ, tự miễn, ứ mật, di truyền, mạch máu, thuốc, nhiễm khuẩn, không rõ"]
          can-cu: ["Bệnh sử, huyết thanh, miễn dịch, hình ảnh"]
          y-nghia: ["Tìm nguyên nhân còn loại bỏ được"]
      - name: "Hình thái"
        cells:
          muc: ["Nốt nhỏ (< 3 mm), nốt to, hỗn hợp"]
          can-cu: ["Đại thể, mô bệnh học"]
          y-nghia: ["Gợi ý bệnh nguyên"]
```

```matrix
title: "Bảng 2. Phân thể và tiêu chuẩn chẩn đoán"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
tabs:
  - label: "Diễn tiến"
    sub: "còn bù, mất bù"
    default: true
    caption: "Bệnh nguyên giống nhau ở hai cột (xem hai thẻ bệnh nguyên). Sống còn 5 năm: còn bù 80%, mất bù 14%. Ung thư gan: xác định bằng mô bệnh học và/hoặc hình ảnh động; tầm soát siêu âm và AFP mỗi 6 tháng."
    layout: { min: 520 }
    columns:
      - { id: con-bu, label: "Còn bù", dot: blue }
      - { id: mat-bu, label: "Mất bù", dot: red, highlight: true }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          con-bu:
            - { k: LS, t: "Không triệu chứng, hoặc mệt mỏi, ăn kém" }
            - { k: LS, t: "Sao mạch, lòng bàn tay son, lách to có thể kín đáo" }
          mat-bu:
            - { k: LS, t: "Báng bụng, vàng da" }
            - { k: LS, t: "Xuất huyết tiêu hóa, rối loạn tri giác" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          con-bu:
            - { k: CLS, t: "Xuất hiện giãn tĩnh mạch thực quản" }
            - { k: LS, t: "Xuất hiện dấu mất bù đầu tiên" }
          mat-bu:
            - { k: LS, t: "Nôn máu, tiêu phân đen, tụt huyết áp" }
            - { k: LS, t: "Sốt, đau bụng, lơ mơ, thiểu niệu" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          con-bu:
            - { k: LS, t: "Chưa từng có báng, xuất huyết do tăng áp cửa, não gan, gan thận, vàng da" }
          mat-bu:
            - { k: LS, t: "Có ít nhất một trong các biểu hiện đó" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          con-bu:
            - { k: CLS, t: "Công thức máu, albumin, bilirubin, PT/INR, AST, ALT" }
            - { k: CLS, t: "Siêu âm bụng, đàn hồi gan, nội soi tìm giãn tĩnh mạch" }
          mat-bu:
            - { k: CLS, t: "Các xét nghiệm gan, creatinin, ion đồ" }
            - { k: CLS, t: "Dịch báng, nội soi, siêu âm theo biểu hiện" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          con-bu:
            - { t: "Mô bệnh học, hoặc phối hợp suy tế bào gan, tăng áp cửa và hình ảnh" }
            - { t: "Không có biểu hiện mất bù (EASL 1-2)" }
          mat-bu:
            - { t: "Mô bệnh học, hoặc phối hợp suy tế bào gan, tăng áp cửa và hình ảnh" }
            - { t: "Có biểu hiện hoặc biến chứng mất bù (EASL 3-6)" }
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          con-bu:
            - { t: "Child-Turcotte-Pugh" }
            - { t: "Giai đoạn 1: không giãn tĩnh mạch; 2: có giãn" }
          mat-bu:
            - { t: "Child-Turcotte-Pugh, độ báng, độ não gan" }
            - { t: "3: xuất huyết; 4: mất bù khác; 5: mất bù lần hai; 6: muộn" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          con-bu:
            - { t: "Có giai đoạn chưa biểu hiện lâm sàng; men gan có thể không tăng" }
            - { t: "Hình thái, lâm sàng, xét nghiệm có thể không đồng bộ" }
          mat-bu:
            - { t: "Viêm gan cấp hoặc viêm gan do rượu chồng lấp" }
            - { t: "Báng, rối loạn tri giác do nguyên nhân khác" }
  - label: "Biến chứng"
    sub: "tiêu chuẩn từng biến chứng"
    layout: { min: 820 }
    columns:
      - { id: bang, label: "Báng bụng", dot: amber }
      - { id: vpm, label: "Viêm phúc mạc nguyên phát", dot: red, highlight: true }
      - { id: hrs, label: "Hội chứng gan thận", dot: red }
      - { id: nao, label: "Bệnh não gan", dot: red }
      - { id: xh, label: "Xuất huyết do tăng áp cửa", dot: red }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          bang:
            - { k: LS, t: "Bụng to, tăng cân" }
            - { k: LS, t: "Gõ đục vùng thấp di chuyển" }
          vpm:
            - { k: LS, t: "Sốt hoặc hạ thân nhiệt, đau bụng" }
            - { k: LS, t: "Nôn, tiêu chảy, liệt ruột" }
          hrs:
            - { k: LS, t: "Thiểu niệu trên nền báng bụng" }
            - { k: CLS, t: "Creatinin tăng" }
          nao:
            - { k: LS, t: "Đổi hành vi, giấc ngủ, tri giác" }
            - { k: LS, t: "Run vẫy, hơi thở mùi gan" }
          xh:
            - { k: LS, t: "Nôn máu" }
            - { k: LS, t: "Tiêu phân đen hoặc máu" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          bang:
            - { k: LS, t: "Báng căng, khó thở" }
            - { k: LS, t: "Tái phát sớm sau chọc tháo" }
          vpm:
            - { k: LS, t: "Sốc" }
            - { k: LS, t: "Não gan, suy thận, xuất huyết mới" }
          hrs:
            - { k: CLS, t: "Không đáp ứng sau ngưng lợi tiểu và bù albumin" }
          nao:
            - { k: LS, t: "Độ III-IV" }
          xh:
            - { k: LS, t: "Tụt huyết áp, mạch nhanh" }
            - { k: LS, t: "Xuất huyết tái diễn" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          bang:
            - { t: "Do tăng áp cửa: SAAG cao, protein dịch thấp (TCVĐ)" }
          vpm:
            - { t: "Không có ổ nhiễm trong bụng cần ngoại khoa" }
          hrs:
            - { t: "Suy thận không có tổn thương cấu trúc" }
          nao:
            - { t: "Từ kín đáo đến hôn mê; phải loại trừ nguyên nhân khác" }
          xh:
            - { t: "Nguồn từ tĩnh mạch giãn: thực quản, tâm phình vị, trực tràng" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          bang:
            - { k: CLS, t: "Siêu âm (phát hiện khoảng 100 mL)" }
            - { k: CLS, t: "Chọc dịch: albumin, protein, tế bào" }
          vpm:
            - { k: CLS, t: "Đếm tế bào dịch báng" }
            - { k: CLS, t: "Cấy dịch báng" }
          hrs:
            - { k: CLS, t: "Creatinin, tổng phân tích nước tiểu" }
            - { k: CLS, t: "Siêu âm thận" }
          nao:
            - { k: LS, t: "Khám tri giác, run vẫy" }
            - { k: CLS, t: "Điện não: sóng ba pha" }
          xh:
            - { k: CLS, t: "Nội soi thực quản - dạ dày - tá tràng" }
            - { k: CLS, t: "Công thức máu" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          bang:
            - { t: "Báng: dịch trong khoang màng bụng, khẳng định bằng siêu âm" }
            - { t: "Kháng trị: không kiểm soát được, hoặc tái phát độ 2-3 trong 4 tuần sau tháo lượng lớn" }
            - { t: "Thất bại nội khoa: spironolactone 400 mg và furosemide 160 mg/ngày ≥ 1 tuần, muối < 90 mmol/ngày" }
          vpm:
            - { t: "Cấy (+): bạch cầu đa nhân > 250/mm³ và cấy dương" }
            - { t: "Cấy (-): > 250/mm³ và cấy âm" }
            - { t: "Du khuẩn báng: < 250/mm³ và cấy dương" }
          hrs:
            - { t: "Đủ tất cả: xơ gan báng bụng, tổn thương thận cấp, không đáp ứng sau 2 ngày ngưng lợi tiểu và albumin 1 g/kg" }
            - { t: "Đủ tất cả: không sốc, không dùng thuốc độc thận" }
            - { t: "Không protein niệu > 500 mg/ngày, không hồng cầu > 50/quang trường, siêu âm thận bình thường" }
          nao:
            - { t: "Rối loạn chức năng não do suy gan và/hoặc thông nối cửa - chủ, đã loại trừ nguyên nhân khác" }
            - { t: "NH3 máu không nhạy, không đặc hiệu" }
          xh:
            - { t: "Chảy máu ống tiêu hóa do vỡ tĩnh mạch giãn vì tăng áp cửa" }
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          bang:
            - { t: "Độ 1: chỉ thấy trên siêu âm; 2: vừa; 3: căng to" }
            - { t: "Kháng trị: kháng lợi tiểu, hoặc khó chữa do tác dụng phụ" }
          vpm:
            - { t: "Cấy (+), cấy (-), du khuẩn báng" }
          hrs:
            - { t: "Type 1: HRS-AKI" }
            - { t: "Type 2: không phải tổn thương thận cấp (NAKI)" }
          nao:
            - { t: "Độ I: đổi giấc ngủ, hơi lú lẫn; II: ngủ lịm, mất định hướng" }
            - { t: "Độ III: lơ mơ, lú lẫn nặng; IV: hôn mê" }
          xh:
            - { t: "Mất máu độ I-IV (TCVĐ)" }
      - name: "Bệnh nguyên thường gặp"
        sub: "cơ chế, yếu tố thúc đẩy"
        group: "Bệnh nguyên và phân biệt"
        cells:
          bang:
            - { t: "Tăng áp cửa, giãn mạch tạng, giữ muối" }
            - { t: "[bổ sung từ Bệnh học]" }
          vpm:
            - { t: "Chuyển chỗ vi khuẩn, rối loạn miễn dịch" }
            - { t: "[bổ sung từ Bệnh học]" }
          hrs:
            - { t: "Giãn mạch tạng, giảm tưới máu thận" }
            - { t: "[bổ sung từ Bệnh học]" }
          nao:
            - { t: "Nhiễm khuẩn, xuất huyết, táo bón, ăn nhiều đạm, thuốc an thần" }
            - { t: "Lợi tiểu quá liều, tiêu chảy, rối loạn kiềm toan, suy gan tiến triển" }
          xh:
            - { t: "Áp lực cửa và tình trạng đông cầm máu quyết định độ nặng" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          bang:
            - { t: "Béo phì, trướng hơi, nang buồng trứng, cầu bàng quang (TCVĐ)" }
            - { t: "Có thể nhiều nguyên nhân: xơ gan kèm suy tim, lao (TCVĐ)" }
          vpm:
            - { t: "Có thể không có triệu chứng" }
            - { t: "Cấy âm không loại trừ" }
          hrs:
            - { t: "Tổn thương thận trước thận do mất dịch, xuất huyết" }
            - { t: "Hoại tử ống thận cấp do sốc, thuốc" }
          nao:
            - { t: "Thuốc an thần, rối loạn điện giải cũng tự gây rối loạn tri giác" }
            - { t: "NH3 tĩnh mạch kém chính xác hơn động mạch (Bài 10)" }
          xh:
            - { t: "Nguồn khác: loét, bệnh dạ dày tăng áp cửa" }
            - { t: "Phân đen do thuốc, thức ăn (TCVĐ)" }
  - label: "Bệnh nguyên thường gặp"
    sub: "virus, rượu, mỡ"
    layout: { min: 640 }
    columns:
      - { id: virus, label: "Virus B, C, D", dot: amber }
      - { id: ruou, label: "Rượu", dot: amber }
      - { id: mo, label: "Thoái hóa mỡ không do rượu", dot: blue }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          virus:
            - { k: LS, t: "Đã biết nhiễm HBV, HCV" }
            - { k: LS, t: "Phơi nhiễm máu, tình dục, mẹ truyền con" }
          ruou:
            - { k: LS, t: "Uống rượu nhiều, kéo dài" }
          mo:
            - { k: LS, t: "Béo phì, đái tháo đường týp 2, tăng triglycerid" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          virus:
            - { k: CLS, t: "Chỉ dấu huyết thanh virus dương tính" }
          ruou:
            - { k: LS, t: "Tuyến mang tai to, co cứng Dupuytren" }
            - { k: CLS, t: "AST/ALT ≥ 2 gợi ý, > 3 gợi ý mạnh (Bài 10)" }
          mo:
            - { k: LS, t: "Không uống rượu, không viêm gan virus" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          virus:
            - { k: CLS, t: "HBsAg, anti-HBc" }
            - { k: CLS, t: "Anti-HCV" }
          ruou:
            - { k: CLS, t: "AST, ALT, GGT" }
            - { k: CLS, t: "Điện di: cầu β-γ, tăng IgA" }
          mo:
            - { k: CLS, t: "Đường huyết, lipid máu" }
            - { k: CLS, t: "Siêu âm, đàn hồi gan" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          virus:
            - { t: "HBV mạn: HBsAg (+) > 6 tháng" }
            - { t: "HCV đang nhiễm: HCV RNA (+)" }
            - { t: "HDV: chỉ tìm khi HBsAg (+)" }
          ruou:
            - { t: "Ngưỡng rượu riêng cho xơ gan: sách chưa nêu" }
            - { t: "Viêm gan do rượu: > 40 g/ngày (nữ), > 60 g/ngày (nam), ≥ 6 tháng (Bài 11)" }
          mo:
            - { t: "Viêm gan thoái hóa mỡ: sinh thiết là tiêu chuẩn vàng (Bài 11)" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          virus:
            - { t: "HBV, HBV kèm HDV, HCV" }
            - { t: "[bổ sung từ Bệnh học]" }
          ruou:
            - { t: "Bệnh gan do rượu" }
            - { t: "[bổ sung từ Bệnh học]" }
          mo:
            - { t: "NASH" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          virus:
            - { t: "HBsAg (-) chưa loại trừ thể ẩn: cần HBV DNA khi nghi" }
            - { t: "Anti-HCV còn dương sau khi khỏi" }
          ruou:
            - { t: "Khai không đủ lượng rượu" }
            - { t: "Đồng nhiễm virus" }
          mo:
            - { t: "Men gan có thể tăng nhẹ hoặc không rõ triệu chứng" }
            - { t: "Cần loại trừ rượu và virus" }
  - label: "Bệnh nguyên ít gặp"
    sub: "tự miễn, di truyền, mạch máu, khác"
    layout: { min: 760 }
    columns:
      - { id: mien, label: "Tự miễn, đường mật", dot: amber }
      - { id: chuyen, label: "Chuyển hóa di truyền", dot: amber }
      - { id: mach, label: "Mạch máu, tim", dot: amber }
      - { id: khac, label: "Thuốc, nhiễm khuẩn, u hạt", dot: blue }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          mien:
            - { k: LS, t: "Nữ, có bệnh tự miễn đi kèm" }
            - { k: LS, t: "Vàng da ứ mật, ngứa" }
          chuyen:
            - { k: LS, t: "Trẻ tuổi, gia đình mắc bệnh" }
            - { k: LS, t: "Tổn thương nhiều cơ quan" }
          mach:
            - { k: LS, t: "Báng bụng nổi bật" }
            - { k: LS, t: "Bệnh tim, tĩnh mạch cảnh nổi" }
          khac:
            - { k: LS, t: "Tiền sử dùng thuốc" }
            - { k: LS, t: "Vùng dịch tễ, bệnh hệ thống" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          mien:
            - { k: CLS, t: "Viêm gan tự miễn: IgG tăng" }
            - { k: CLS, t: "Xơ gan ứ mật nguyên phát: IgM tăng" }
          chuyen:
            - { k: LS, t: "Wilson: vòng Kayser-Fleischer, Parkinson" }
            - { k: LS, t: "Ứ sắt: sạm da; thiếu α1-antitrypsin: khí phế thũng" }
          mach:
            - { k: CLS, t: "SAAG cao, protein dịch cao: suy tim, co thắt, Budd-Chiari sớm (TCVĐ)" }
          khac:
            - { k: LS, t: "Methotrexate, amiodarone" }
            - { k: LS, t: "Sán máng: tăng áp cửa do xơ khoảng cửa" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          mien:
            - { k: CLS, t: "ANA, ASMA, anti-LKM1, IgG" }
            - { k: CLS, t: "AMA-M2, ALP, bilirubin" }
          chuyen:
            - { k: CLS, t: "Ceruloplasmin, đồng niệu 24 giờ" }
            - { k: CLS, t: "Ferritin, độ bão hòa transferrin, α1-antitrypsin" }
          mach:
            - { k: CLS, t: "Siêu âm Doppler mạch gan" }
            - { k: CLS, t: "Siêu âm tim" }
          khac:
            - { k: LS, t: "Rà soát thuốc, độc chất" }
            - { k: CLS, t: "Xét nghiệm ký sinh trùng, lao theo gợi ý" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          mien:
            - { t: "Tự miễn: kháng thể > 1/80 (người lớn), > 1/20 (trẻ em), IgG tăng, loại trừ virus (Bài 11)" }
            - { t: "Ứ mật nguyên phát: AMA dương trong > 80% (Bài 10)" }
          chuyen:
            - { t: "Wilson: ceruloplasmin < 20 mg/dL, đồng niệu > 100 µg/24 giờ" }
            - { t: "Ứ sắt: sắt, ferritin, độ bão hòa tăng; gen HFE" }
            - { t: "α1-antitrypsin giảm (hai bài nêu khoảng bình thường khác nhau)" }
          mach: "chưa nêu"
          khac: "chưa nêu"
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          mien:
            - { t: "Viêm gan tự miễn, ứ mật nguyên phát và thứ phát, viêm đường mật xơ hóa" }
            - { t: "[bổ sung từ Bệnh học]" }
          chuyen:
            - { t: "Sắt, đồng, α1-antitrypsin, glycogen IV, galactose, tyrosin" }
            - { t: "[bổ sung từ Bệnh học]" }
          mach:
            - { t: "Budd-Chiari, tắc tĩnh mạch gan, suy tim, viêm màng ngoài tim co thắt" }
            - { t: "[bổ sung từ Bệnh học]" }
          khac:
            - { t: "Thuốc, giang mai bẩm sinh, sán máng, sốt rét, brucella, lao, sarcoidosis" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          mien:
            - { t: "Kháng thể dương đơn thuần chưa đủ chẩn đoán" }
          chuyen:
            - { t: "Ferritin tăng cả trong viêm, ung thư, viêm gan C" }
            - { t: "Ceruloplasmin giảm cả trong thận hư, bệnh gan giai đoạn cuối" }
          mach:
            - { t: "Dễ quy cho xơ gan nguyên phát nếu chỉ dựa vào SAAG" }
          khac:
            - { t: "Vẫn có thể không tìm được nguyên nhân" }
```

```matrix
title: "Bảng 3.1. Báng do xơ gan và báng do suy tim"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: xg, label: "Xơ gan" }
  - { id: tim, label: "Suy tim" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      xg:
        - { k: CLS, t: "Suy tế bào gan, tăng áp cửa và hình ảnh xơ gan; hoặc mô bệnh học" }
      tim:
        - { k: CLS, t: "Hội chứng suy tim kèm bất thường cấu trúc, chức năng trên siêu âm tim (Bài 3)" }
  - name: "Đặc điểm gợi ý"
    cells:
      xg:
        - { k: LS, t: "Sao mạch, tuần hoàn bàng hệ; tĩnh mạch cảnh không nổi" }
        - { k: CLS, t: "SAAG ≥ 1,1 g/dL, protein dịch thấp" }
      tim:
        - { k: LS, t: "Tĩnh mạch cảnh nổi, khó thở khi nằm" }
        - { k: CLS, t: "SAAG ≥ 1,1 g/dL, protein dịch cao" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      xg:
        - { k: CLS, t: "SAAG < 1,1 g/dL không phù hợp báng do xơ gan đơn thuần" }
      tim:
        - { k: CLS, t: "NT-proBNP < 125 pg/mL (ngưỡng không cấp): ít khả năng suy tim" }
        - { k: CLS, t: "NT-proBNP tăng không đủ khẳng định vì xơ gan báng bụng cũng tăng" }
```

```matrix
title: "Bảng 3.2. Báng do xơ gan và do lao hoặc ung thư màng bụng"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: xg, label: "Xơ gan" }
  - { id: mb, label: "Lao, ung thư màng bụng" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      xg:
        - { k: CLS, t: "Chẩn đoán xơ gan và dịch báng phù hợp tăng áp cửa" }
      mb:
        - { k: CLS, t: "Lao: vi khuẩn lao hoặc sinh thiết màng bụng" }
        - { k: CLS, t: "Ung thư: tế bào học hoặc sinh thiết màng bụng" }
  - name: "Đặc điểm gợi ý"
    cells:
      xg:
        - { k: CLS, t: "SAAG ≥ 1,1 g/dL, protein < 25 g/L" }
        - { k: CLS, t: "Bạch cầu thường < 250/µL" }
      mb:
        - { k: CLS, t: "SAAG < 1,1 g/dL, protein > 25 g/L" }
        - { k: CLS, t: "Bạch cầu tăng, thường > 1.000/µL; lao ưu thế lympho" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      xg:
        - { k: CLS, t: "Đặc điểm dịch kiểu màng bụng không loại trừ xơ gan đi kèm" }
      mb:
        - { k: CLS, t: "Tế bào học âm tính chưa loại trừ ung thư (độ nhạy 58-75%)" }
```

```matrix
title: "Bảng 3.3. Xơ gan mất bù và viêm gan cấp nặng"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: xg, label: "Xơ gan mất bù" }
  - { id: vg, label: "Viêm gan cấp nặng" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      xg:
        - { k: CLS, t: "Hai hội chứng kèm hình ảnh xơ gan, hoặc mô bệnh học" }
      vg:
        - { k: CLS, t: "Men gan tăng cao, diễn tiến tự giới hạn dưới 6 tháng" }
        - { k: CLS, t: "Chỉ dấu cấp theo nguyên nhân: IgM anti-HAV, IgM anti-HBc, IgM anti-HEV" }
  - name: "Đặc điểm gợi ý"
    cells:
      xg:
        - { k: LS, t: "Bệnh gan mạn, lách to, tuần hoàn bàng hệ" }
        - { k: CLS, t: "Albumin, tiểu cầu giảm; AST > ALT, tăng ít" }
      vg:
        - { k: LS, t: "Tiền triệu giống cúm rồi vàng da" }
        - { k: CLS, t: "Virus: ALT > AST, có thể > 1.000 U/L" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      xg:
        - { k: CLS, t: "Không loại trừ bằng men gan bình thường" }
      vg:
        - { k: CLS, t: "Viêm gan kéo dài trên 6 tháng thì không còn là cấp" }
        - { k: CLS, t: "Có marker cấp vẫn chưa loại trừ xơ gan nền" }
```

```matrix
title: "Bảng 3.4. Hội chứng gan thận và hoại tử ống thận cấp"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: hrs, label: "Hội chứng gan thận" }
  - { id: atn, label: "Hoại tử ống thận cấp" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      hrs:
        - { k: CLS, t: "Đủ tất cả tiêu chuẩn ở Bảng 2, thẻ Biến chứng" }
      atn:
        - { k: CLS, t: "Tổn thương thận cấp do thiếu máu kéo dài hoặc độc chất, kết hợp xét nghiệm nước tiểu" }
  - name: "Đặc điểm gợi ý"
    cells:
      hrs:
        - { k: CLS, t: "Kiểu trước thận: FENa < 1%, natri niệu < 20 mmol/L, cặn lắng sạch (Bài 17)" }
      atn:
        - { k: CLS, t: "FENa > 2%, natri niệu > 40 mmol/L, tỉ trọng < 1,010 (Bài 17)" }
        - { k: CLS, t: "Trụ hạt nâu bùn" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      hrs:
        - { k: LS, t: "Loại khi có sốc, thuốc độc thận, tổn thương cấu trúc, hoặc đáp ứng với bù albumin" }
      atn:
        - { k: CLS, t: "FENa < 1% chưa loại trừ (thuốc cản quang, ly giải cơ)" }
```

```matrix
title: "Bảng 4. Trình tự chẩn đoán và kết luận"
layout: { head: 100, min: 640 }
sections:
  - title: "A. Trình tự từng bước"
    columns:
      - { id: pt, label: "Phương tiện" }
      - { id: cc, label: "Căn cứ quyết định" }
      - { id: ghi, label: "Ghi vào chẩn đoán" }
    rows:
      - name: "1. Xác định hội chứng"
        cells:
          pt: ["Khám, xét nghiệm gan, đông máu, siêu âm, đàn hồi gan, sinh thiết khi cần"]
          cc: ["Suy tế bào gan, tăng áp cửa và hình ảnh; hoặc mô bệnh học"]
          ghi: ["Xơ gan"]
      - name: "2. Diễn tiến"
        cells:
          pt: ["Bệnh sử, khám, nội soi"]
          cc: ["Đã hoặc đang có biểu hiện mất bù"]
          ghi: ["Còn bù hoặc mất bù"]
      - name: "3. Biến chứng"
        cells:
          pt: ["Dịch báng, nội soi, creatinin, khám thần kinh, siêu âm và AFP"]
          cc: ["Tiêu chuẩn từng biến chứng"]
          ghi: ["Tên từng biến chứng"]
      - name: "4. Mức độ"
        cells:
          pt: ["Năm thông số Child-Turcotte-Pugh"]
          cc: ["A: 5-6; B: 7-9; C: 10-15 điểm"]
          ghi: ["Hạng và điểm; độ báng, độ não gan, độ mất máu"]
      - name: "5. Bệnh nguyên"
        cells:
          pt: ["Tiền sử, huyết thanh, miễn dịch, chuyển hóa, Doppler"]
          cc: ["Đủ tiêu chuẩn bệnh nguyên; tìm cả nguyên nhân phối hợp"]
          ghi: ["Do ..., hoặc chưa rõ sau tầm soát"]
      - name: "6. Yếu tố thúc đẩy"
        cells:
          pt: ["Công thức máu, dịch báng, ion đồ, rà soát thuốc và chế độ ăn"]
          cc: ["Nhiễm khuẩn, xuất huyết, táo bón, thuốc, rượu, lợi tiểu quá liều"]
          ghi: ["Yếu tố thúc đẩy đợt mất bù"]
      - name: "7. Bệnh đồng mắc"
        cells:
          pt: ["Tiền sử, khám các cơ quan"]
          cc: ["Tiêu chuẩn của từng bệnh"]
          ghi: ["Suy tim, bệnh thận, đái tháo đường, lao..."]
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: xn, label: "Xét nghiệm" }
      - { id: dg, label: "Diễn giải" }
    rows:
      - name: "Viêm gan B, D"
        cells:
          xn: ["HBsAg, anti-HBc, HBeAg, HBV DNA; anti-HDV, HDV RNA"]
          dg: ["Anti-HBc IgG đơn độc chỉ cho biết đã phơi nhiễm"]
      - name: "Viêm gan C"
        cells:
          xn: ["Anti-HCV, HCV RNA, genotype"]
          dg: ["HCV RNA xác định đang nhiễm"]
      - name: "Rượu"
        cells:
          xn: ["AST, ALT, GGT, điện di protein"]
          dg: ["Phải đối chiếu lượng rượu đã uống"]
      - name: "Thoái hóa mỡ"
        cells:
          xn: ["Đường huyết, lipid, siêu âm, đàn hồi gan"]
          dg: ["Loại trừ rượu và virus"]
      - name: "Tự miễn, ứ mật"
        cells:
          xn: ["ANA, ASMA, anti-LKM1, AMA-M2, IgG, IgM; hình ảnh đường mật"]
          dg: ["Kết hợp hiệu giá kháng thể và globulin miễn dịch"]
      - name: "Di truyền"
        cells:
          xn: ["Ceruloplasmin, đồng niệu, ferritin, transferrin, α1-antitrypsin"]
          dg: ["Sinh thiết định lượng đồng, sắt khi còn nghi ngờ"]
      - name: "Mạch máu, tim"
        cells:
          xn: ["Siêu âm Doppler, siêu âm tim, dịch báng"]
          dg: ["SAAG và protein đều cao thì tìm nguyên nhân sau xoang*"]
  - title: "C. Tính điểm Child-Turcotte-Pugh"
    columns:
      - { id: d1, label: "1 điểm" }
      - { id: d2, label: "2 điểm" }
      - { id: d3, label: "3 điểm" }
    rows:
      - name: "Bệnh não gan"
        cells:
          d1: ["Không"]
          d2: ["Độ 1-2"]
          d3: ["Độ 3-4"]
      - name: "Báng bụng"
        cells:
          d1: ["Không"]
          d2: ["Nhẹ"]
          d3: ["Trung bình, nhiều"]
      - name: "Bilirubin (mg/dL)"
        cells:
          d1: ["< 2"]
          d2: ["2-3"]
          d3: ["> 3"]
      - name: "Bilirubin, xơ gan ứ mật"
        cells:
          d1: ["< 4"]
          d2: ["4-10"]
          d3: ["> 10"]
      - name: "Albumin (g/dL)"
        cells:
          d1: ["> 3,5"]
          d2: ["2,8-3,5"]
          d3: ["< 2,8"]
      - name: "PT kéo dài (giây)"
        cells:
          d1: ["< 4"]
          d2: ["4-6"]
          d3: ["> 6"]
      - name: "hoặc INR"
        cells:
          d1: ["< 1,7"]
          d2: ["1,7-2,2"]
          d3: ["> 2,2"]
```

**Mẫu câu chẩn đoán:** Xơ gan [còn bù/mất bù], Child-Turcotte-Pugh [A/B/C] ([số] điểm), do [bệnh nguyên], biến chứng [tên, độ], yếu tố thúc đẩy [...]; bệnh đồng mắc [...].

### Ghi chú

**1. Nguồn:** Bài 12 (Bảng 12.1-12.6), Bài 3, 10, 11, 17; TCVĐ bài xuất huyết tiêu hóa (7), bụng to (9), phù (13).

**2. Điểm cần đối chiếu trong tài liệu**

- Câu 3 Bài 12: đáp án in C (CRP), hợp lý là D (xét nghiệm dịch báng).
- Câu 7: đáp án in C (virus C) dù anti-HCV âm. Hợp lý hơn là B, nhưng cần HBsAg hoặc HBV DNA để xác nhận.
- Câu 5: đáp án 8 điểm. Nếu PT chứng 12 giây thì tính được 7 điểm, chứng 11 giây mới ra 8. Albumin ghi g/L, đúng ra là g/dL.
- Ngưỡng bạch cầu đa nhân: Bài 12 ghi > 250, TCVĐ ghi ≥ 250/mm³. Bảng giữ theo Bài 12.
- Báng bụng: mục 7.2 xếp là mất bù, mục 8 chỉ gọi là biến chứng khi nhiễm khuẩn, kháng trị hoặc gan thận. Bảng coi mọi báng bụng là mất bù.
- Ceruloplasmin: Bài 11 ghi mg/mL, đúng đơn vị là mg/dL (Bài 10).
- α1-antitrypsin bình thường: Bài 10 ghi 85-213, Bài 11 ghi 150-350 mg/dL.
- Ngoài sách: ADQI và ICA đã xây dựng tiêu chuẩn chẩn đoán HRS-AKI mới (công bố 2024). Theo mình biết, bản này không còn bắt buộc bù albumin đủ 2 ngày. Bảng vẫn giữ tiêu chuẩn của sách để bạn ôn.

**3. Danh mục cần kiểm chứng**

- Bảng 1, mục B, suy hô hấp: SpO2, X-quang ngực.
- Bảng 4, mục B, mạch máu và tim: «nguyên nhân sau xoang».

**4. Thể không lập cột:** hình thái nốt nhỏ, nốt to; ung thư gan; hạ natri máu; suy thượng thận; bệnh cơ tim; tăng áp phổi; tràn dịch màng phổi; hội chứng gan phổi; đợt suy gan cấp. Phần lớn biến chứng này Bài 12 chỉ liệt kê, chưa nêu tiêu chuẩn.

**5. Bước tiếp theo:** có thể làm riêng ma trận báng bụng hoặc vàng da trên nền xơ gan nếu bạn cần đi sâu.

## Bảng 5

```matrix
title: "Bảng 5. Xơ gan: cận lâm sàng theo vai trò"
filters: [cls]
layout: { head: 100, min: 640 }
sections:
  - title: "Giải phẫu bệnh"
    columns: &cot
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Sinh thiết gan"
        cells:
          y:
            - { cls: cd, t: "Có xơ gan? Xơ hóa lan tỏa, nốt tái tạo, METAVIR F4 → khẳng định" }
            - { cls: nn, t: "Do gì? Hình ảnh tự miễn, ứ mỡ, ứ sắt, ứ đồng → định bệnh nguyên" }
            - { cls: md, t: "Mức viêm hoại tử và xơ hóa? → tiên lượng" }
          thay:
            - "Xâm lấn; khó làm khi rối loạn đông máu, giảm tiểu cầu, báng bụng"
            - "Biến chứng: chảy máu, viêm phúc mạc mật, tràn khí màng phổi"
            - "Thay thế: đàn hồi gan, lâm sàng kèm hình ảnh"
  - title: "Nội soi và thăm dò chức năng"
    columns: *cot
    rows:
      - name: "Nội soi thực quản - dạ dày - tá tràng"
        cells:
          y:
            - { cls: cd, t: "Có tăng áp cửa? Giãn tĩnh mạch thực quản, phình vị, bệnh dạ dày tăng áp cửa → ủng hộ xơ gan có tăng áp cửa" }
            - { cls: md, t: "Nguy cơ vỡ? Kích thước búi giãn, dấu son → quyết định phòng ngừa" }
            - { cls: pb, t: "Chảy máu từ đâu? Vỡ tĩnh mạch giãn hay loét → chọn cách xử trí" }
            - { cls: td, t: "Búi giãn đã triệt tiêu? → lịch thắt và soi lại" }
          thay:
            - "Không thấy giãn tĩnh mạch không loại trừ xơ gan"
            - "Khi xuất huyết: ổn định huyết động, soi trong 12 giờ"
      - name: "Điện não đồ"
        cells:
          y:
            - { cls: pb, t: "Rối loạn tri giác do gan? Sóng ba pha, chậm, biên độ cao → ủng hộ não gan" }
          thay:
            - "Không thay được chẩn đoán loại trừ"
  - title: "Hình ảnh học"
    columns: *cot
    rows:
      - name: "Siêu âm bụng, Doppler"
        cells:
          y:
            - { cls: cd, t: "Có hình ảnh phù hợp? Gan bờ không đều hoặc teo, lách to, giãn tĩnh mạch cửa, bàng hệ → ủng hộ xơ gan" }
            - { cls: md, t: "Có báng, huyết khối tĩnh mạch cửa, khối khu trú? → đánh giá biến chứng" }
            - { cls: nn, t: "Tắc mật, tắc tĩnh mạch gan? → hướng bệnh nguyên" }
            - { cls: lt, t: "Khi tổn thương thận cấp: siêu âm thận có bất thường cấu trúc → loại hội chứng gan thận theo tiêu chuẩn chẩn đoán" }
            - { cls: td, t: "Xuất hiện nốt mới? → tầm soát ung thư gan mỗi 6 tháng" }
          thay:
            - "Phụ thuộc người làm; hơi ruột gây khó khảo sát"
      - name: "Đàn hồi gan"
        cells:
          y:
            - { cls: cd, t: "Có xơ gan? Độ cứng ở mức F4 → ủng hộ, giảm nhu cầu sinh thiết" }
            - { cls: td, t: "Độ xơ hóa thay đổi? → đối chiếu các lần đo" }
          thay:
            - "F4: Fibroscan nhạy 87%, chuyên 91%; ARFI nhạy 90%, chuyên 87%"
            - "Ngưỡng kPa: chưa nêu"
      - name: "CT, MRI bụng"
        cells:
          y:
            - { cls: pb, t: "Nốt tái tạo hay ung thư gan? Tăng quang thì động mạch, thải thuốc thì tĩnh mạch → nghĩ ung thư gan" }
            - { cls: cd, t: "Hình thái gan? Bề mặt dạng nốt → ủng hộ xơ gan" }
            - { cls: md, t: "Khối lan rộng, mạch máu, dịch? → phân giai đoạn" }
          thay:
            - "CT: tia X; MRI: giá cao, không dùng khi có máy tạo nhịp hoặc kim loại"
      - name: "Siêu âm tim"
        cells:
          y:
            - { cls: nn, t: "Gan sung huyết do tim? Suy tim phải, co thắt màng tim → định bệnh nguyên" }
            - { cls: pb, t: "Báng do tim hay do gan? → đối chiếu SAAG và protein dịch" }
          thay:
            - "Thay thế hỗ trợ: NT-proBNP"
  - title: "Tổng phân tích tế bào máu"
    columns: *cot
    rows:
      - name: "Hồng cầu, hemoglobin"
        cells:
          y:
            - { cls: md, t: "Thiếu máu mức nào? → quyết định truyền máu" }
            - { cls: td, t: "Còn chảy máu? Hemoglobin giảm dần → tìm xuất huyết" }
          thay:
            - "Trị số sớm chưa phản ánh đúng lượng máu mất"
      - name: "Bạch cầu"
        cells:
          y:
            - { cls: nn, t: "Nhiễm khuẩn thúc đẩy? Tăng bạch cầu, neutrophil → tìm ổ nhiễm" }
          thay:
            - "Cường lách làm giảm bạch cầu, có thể che lấp"
      - name: "Tiểu cầu"
        cells:
          y:
            - { cls: md, t: "Có cường lách, tăng áp cửa? Tiểu cầu giảm → ủng hộ, cân nhắc nguy cơ thủ thuật" }
          thay:
            - "Không đặc hiệu cho xơ gan"
  - title: "Đánh giá chức năng gan"
    columns: *cot
    rows:
      - name: "PT, INR"
        cells:
          y:
            - { cls: md, t: "Suy tổng hợp mức nào? PT kéo dài → tính Child-Turcotte-Pugh" }
            - { cls: pb, t: "Suy gan hay thiếu vitamin K? Không sửa sau tiêm vitamin K, yếu tố V giảm → suy gan" }
            - { cls: td, t: "Diễn tiến? INR tăng dần → gan xấu đi" }
          thay:
            - "Không đánh giá đúng nguy cơ chảy máu"
      - name: "Albumin"
        cells:
          y:
            - { cls: md, t: "Suy tổng hợp? Albumin giảm → tính Child-Turcotte-Pugh" }
          thay:
            - "Giảm cả trong suy dinh dưỡng, thận hư, nhiễm khuẩn"
            - "Truyền albumin làm sai lệch theo dõi*"
      - name: "Bilirubin"
        cells:
          y:
            - { cls: md, t: "Mức suy bài tiết? → tính Child-Turcotte-Pugh" }
            - { cls: td, t: "Tăng nhanh? → tìm đợt suy gan cấp, tắc mật, nhiễm khuẩn" }
          thay:
            - "Tăng còn do tán huyết, tắc mật"
      - name: "AST, ALT"
        cells:
          y:
            - { cls: nn, t: "Kiểu tổn thương? AST/ALT ≥ 2 → hướng rượu" }
            - { cls: td, t: "Có đợt viêm chồng lên? Tăng vọt → tìm virus, thuốc, thiếu máu gan" }
          thay:
            - "Có thể bình thường trong xơ gan; không tiên lượng được"
      - name: "ALP, GGT"
        cells:
          y:
            - { cls: nn, t: "Ứ mật hay rượu? ALP cùng GGT tăng → hướng đường mật; GGT tăng → xem rượu, thuốc" }
          thay:
            - "GGT không đặc hiệu"
      - name: "Globulin, điện di protein"
        cells:
          y:
            - { cls: cd, t: "Bệnh gan mạn? A/G < 1, gamma tăng → ủng hộ" }
            - { cls: nn, t: "Kiểu tăng? IgG: tự miễn; IgM: ứ mật nguyên phát; IgA: rượu" }
          thay:
            - "Không đặc hiệu"
      - name: "NH3 máu"
        cells:
          y:
            - { cls: pb, t: "Tri giác thay đổi do gan? NH3 cao → chỉ hỗ trợ" }
          thay:
            - "Không dùng để xác định hay loại trừ não gan"
            - "Máu động mạch chính xác hơn tĩnh mạch"
  - title: "Chức năng thận và điện giải"
    columns: *cot
    rows:
      - name: "Creatinin, ure"
        cells:
          y:
            - { cls: md, t: "Có tổn thương thận cấp? Tăng ≥ 0,3 mg/dL/48 giờ hoặc ≥ 1,5 lần/7 ngày → tìm nguyên nhân" }
            - { cls: lt, t: "Creatinin đáp ứng sau 2 ngày ngưng lợi tiểu và truyền albumin 1 g/kg → loại hội chứng gan thận ở đợt này" }
            - { cls: td, t: "Đáp ứng? Creatinin giảm → tiếp tục; không giảm → xét hội chứng gan thận" }
          thay:
            - "Teo cơ làm creatinin thấp giả*"
      - name: "Natri, kali"
        cells:
          y:
            - { cls: md, t: "Rối loạn điện giải? Na < 125, K < 3 hoặc > 6 mmol/L → ngưng lợi tiểu" }
            - { cls: nn, t: "Yếu tố thúc đẩy não gan? Rối loạn điện giải → điều chỉnh" }
            - { cls: td, t: "Đang dùng lợi tiểu, terlipressin → theo dõi chiều thay đổi" }
          thay: []
      - name: "Tổng phân tích nước tiểu"
        cells:
          y:
            - { cls: lt, t: "Khi tổn thương thận cấp: protein niệu > 500 mg/ngày hoặc > 50 hồng cầu/quang trường → loại hội chứng gan thận theo tiêu chuẩn chẩn đoán" }
            - { cls: pb, t: "Tổn thương cấu trúc thận? Trụ niệu → nghĩ bệnh thận thực thể hơn gan thận*" }
            - { cls: nn, t: "Nhiễm khuẩn tiểu? Bạch cầu, nitrit → yếu tố thúc đẩy" }
          thay:
            - "Cặn lắng sạch không phân biệt được gan thận với trước thận"
            - "Protein niệu theo mg/ngày cần định lượng nước tiểu 24 giờ*"
      - name: "Natri niệu, FENa"
        cells:
          y:
            - { cls: pb, t: "Chức năng hay hoại tử ống thận? FENa < 1% → kiểu trước thận; > 2% → nghĩ hoại tử ống thận" }
          thay:
            - "Lợi tiểu làm sai lệch"
  - title: "Xét nghiệm"
    columns: *cot
    rows:
      - name: "Dịch báng"
        cells:
          y:
            - { cls: pb, t: "Báng do tăng áp cửa? SAAG ≥ 1,1 g/dL → có; < 1,1 → tìm lao, ung thư, tụy, thận hư" }
            - { cls: cd, t: "Viêm phúc mạc nguyên phát? Neutrophil > 250/mm³ → xác lập, cấy dương hay âm" }
            - { cls: lt, t: "Neutrophil < 250/mm³ và cấy âm → loại viêm phúc mạc nguyên phát tại thời điểm chọc" }
            - { cls: td, t: "Sau 48 giờ neutrophil giảm < 25% → nghi không đáp ứng" }
          thay:
            - "Đông máu nội mạch lan tỏa là chống chỉ định chọc (TCVĐ)"
      - name: "Cấy máu"
        cells:
          y:
            - { cls: nn, t: "Nhiễm khuẩn huyết thúc đẩy? → chỉnh kháng sinh theo kháng sinh đồ" }
          thay:
            - "Lấy trước kháng sinh"
      - name: "AFP"
        cells:
          y:
            - { cls: td, t: "Nghi ung thư gan? AFP tăng dần → chụp hình ảnh động" }
          thay:
            - "Tăng cả trong viêm gan, xơ gan; bình thường không loại trừ"
      - name: "Chỉ dấu virus viêm gan"
        cells:
          y:
            - { cls: nn, t: "Do HBV, HCV, HDV? HBsAg, HCV RNA dương → điều trị nguyên nhân" }
            - { cls: lt, t: "HCV RNA âm → loại đang nhiễm HCV tại thời điểm thử" }
            - { cls: td, t: "Tải lượng virus khi điều trị → đáp ứng" }
          thay:
            - "HBsAg âm chưa loại trừ thể ẩn"
      - name: "Tự kháng thể"
        cells:
          y:
            - { cls: nn, t: "Tự miễn hay ứ mật nguyên phát? ANA, ASMA, LKM1, AMA-M2 → định hướng" }
          thay:
            - "Phải kết hợp hiệu giá, IgG, loại trừ virus"
      - name: "Sắt, ferritin, độ bão hòa transferrin"
        cells:
          y:
            - { cls: nn, t: "Ứ sắt? Cùng tăng → xét gen HFE, sinh thiết" }
          thay:
            - "Ferritin tăng trong viêm, ung thư"
      - name: "Ceruloplasmin, đồng niệu"
        cells:
          y:
            - { cls: nn, t: "Bệnh Wilson? Ceruloplasmin < 20 mg/dL, đồng niệu > 100 µg/24 giờ → nghĩ nhiều" }
          thay:
            - "Ceruloplasmin giảm cả trong thận hư, suy gan"
      - name: "α1-antitrypsin"
        cells:
          y:
            - { cls: nn, t: "Thiếu α1-antitrypsin? Nồng độ giảm → xét khi có khí phế thũng, bệnh gan sớm" }
          thay:
            - "Khoảng tham chiếu trong sách không thống nhất"
      - name: "Đường huyết, lipid máu"
        cells:
          y:
            - { cls: nn, t: "Thoái hóa mỡ do chuyển hóa? Đái tháo đường, tăng triglycerid → ủng hộ" }
          thay:
            - "Không xác định bệnh gan"
      - name: "NT-proBNP"
        cells:
          y:
            - { cls: pb, t: "Có suy tim? < 125 pg/mL (không cấp) → ít khả năng" }
          thay:
            - "Tăng cả trong xơ gan báng bụng, suy thận"
```

## Phần 2. Nhận bệnh và theo dõi

### A. Rà soát chẩn đoán chuyển đến

Mốc thời gian tính từ lúc khởi phát và lúc bắt đầu điều trị, không tính từ lúc nhận.

1. Có đúng xơ gan không? → Bảng 1A, Bảng 5.
2. Có đang đe dọa tính mạng không? → Bảng 1B.
3. Còn bù hay mất bù, biến chứng nào? → Bảng 2, thẻ Diễn tiến và Biến chứng.
4. Child-Turcotte-Pugh lúc nhận là bao nhiêu? → Bảng 4C.
5. Bệnh nguyên đã đủ căn cứ chưa? → Bảng 2, hai thẻ bệnh nguyên.
6. Đã loại chẩn đoán dễ nhầm chưa? → Bảng 3.1 đến 3.4.
7. Yếu tố thúc đẩy và bệnh đồng mắc là gì? → Bảng 4A, bước 6 và 7.

```matrix
title: "Bảng 1. Rà soát bất thường khi nhận bệnh"
layout: { head: 92, min: 640 }
sections:
  - title: "Lâm sàng"
    columns: &ra
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Sinh hiệu, nước tiểu"
        cells:
          do: ["Mạch, huyết áp ổn hơn; hết sốt", "Nước tiểu tăng lại"]
          bat: ["Tụt huyết áp, mạch nhanh: hồi sức, tìm xuất huyết và nhiễm khuẩn, hội chẩn khẩn", "Sốt hoặc hạ thân nhiệt: cấy máu, chọc dịch ngay", "Thiểu niệu"]
          nghi: ["Bệnh: vỡ tĩnh mạch giãn, nhiễm khuẩn, gan thận", "Điều trị: lợi tiểu quá mức, tháo báng không bù albumin"]
      - name: "Xuất huyết"
        cells:
          do: ["Không nôn máu mới, phân vàng dần"]
          bat: ["Nôn máu, tiêu máu mới: hội chẩn nội soi khẩn", "Bầm máu, chảy máu nướu"]
          nghi: ["Bệnh: tái xuất huyết, rối loạn đông máu", "Điều trị: loét sau thắt tĩnh mạch"]
      - name: "Tri giác"
        cells:
          do: ["Tỉnh hơn, độ não gan giảm, hết run vẫy"]
          bat: ["Lơ mơ, hôn mê: bảo vệ đường thở, hội chẩn khẩn", "Run vẫy, đảo giấc ngủ, kích động"]
          nghi: ["Bệnh: não gan do nhiễm khuẩn, xuất huyết, táo bón", "Bệnh: hội chứng cai rượu*", "Điều trị: thuốc an thần, rối loạn điện giải do lợi tiểu"]
      - name: "Bụng, cân nặng"
        cells:
          do: ["Cân và vòng bụng giảm đúng mức, hết đau"]
          bat: ["Đau bụng, phản ứng thành bụng: chọc dịch, hội chẩn ngoại khẩn", "Báng tăng nhanh"]
          nghi: ["Bệnh: viêm phúc mạc, ung thư gan, huyết khối tĩnh mạch cửa*", "Điều trị: ăn mặn, bỏ lợi tiểu, tai biến chọc dò"]
      - name: "Vàng da, phù"
        cells:
          do: ["Vàng da, phù giảm"]
          bat: ["Vàng da tăng nhanh kèm rối loạn đông máu: hội chẩn khẩn", "Phù tăng"]
          nghi: ["Bệnh: đợt suy gan cấp, viêm gan rượu, virus bùng phát", "Điều trị: thuốc độc gan"]
      - name: "Ống thông, dẫn lưu"
        cells:
          do: ["Chỗ chọc khô, dịch dạ dày không máu"]
          bat: ["Máu qua ống thông dạ dày: hội chẩn khẩn", "Chỗ chọc rỉ dịch, chảy máu", "Nước tiểu qua thông đục"]
          nghi: ["Bệnh: tái xuất huyết", "Điều trị: rò dịch, nhiễm khuẩn do ống thông, loét do bóng chèn"]
      - name: "Hô hấp, cơ quan khác"
        cells:
          do: ["Thở êm, SpO2 ổn"]
          bat: ["Khó thở, SpO2 giảm: ngưng dịch và albumin đang truyền, đánh giá quá tải, hít sặc, hội chẩn khẩn*", "Đau ngực: đo điện tâm đồ ngay*"]
          nghi: ["Bệnh: tràn dịch màng phổi, gan phổi, viêm phổi", "Điều trị: quá tải do albumin, terlipressin; hít sặc"]
  - title: "Tổng phân tích tế bào máu"
    columns: *ra
    rows:
      - name: "Hemoglobin"
        cells:
          do: ["Giữ ổn định qua các lần đo"]
          bat: ["Giảm dần: tìm chảy máu ngay"]
          nghi: ["Bệnh: xuất huyết tiêu hóa", "Điều trị: chảy máu sau thủ thuật, pha loãng"]
      - name: "Bạch cầu, tiểu cầu"
        cells:
          do: ["Bạch cầu giảm về mức nền"]
          bat: ["Bạch cầu tăng lại: tìm ổ nhiễm", "Tiểu cầu giảm thêm"]
          nghi: ["Bệnh: nhiễm khuẩn, cường lách, đông máu nội mạch", "Điều trị: giảm tế bào máu do thuốc*"]
  - title: "Đánh giá chức năng gan"
    columns: *ra
    rows:
      - name: "Bilirubin, INR, albumin"
        cells:
          do: ["Bilirubin, INR giảm; albumin tăng ngoài đợt truyền"]
          bat: ["Xấu dần qua các lần đo: tìm đợt suy gan cấp, hội chẩn"]
          nghi: ["Bệnh: nhiễm khuẩn, viêm gan chồng lấp", "Điều trị: thuốc độc gan"]
      - name: "AST, ALT"
        cells:
          do: ["Giảm dần"]
          bat: ["Tăng vọt"]
          nghi: ["Bệnh: virus bùng phát, thiếu máu gan sau tụt huyết áp", "Điều trị: tổn thương gan do thuốc"]
  - title: "Chức năng thận và điện giải"
    columns: *ra
    rows:
      - name: "Creatinin"
        cells:
          do: ["Giảm về mức nền"]
          bat: ["Tăng ≥ 0,3 mg/dL trong 48 giờ: ngưng lợi tiểu, thuốc độc thận; hội chẩn"]
          nghi: ["Bệnh: gan thận, nhiễm khuẩn, xuất huyết", "Điều trị: lợi tiểu, NSAID, cản quang, kháng sinh độc thận"]
      - name: "Natri, kali"
        cells:
          do: ["Trở về giới hạn an toàn"]
          bat: ["K > 6 mmol/L: đo điện tâm đồ, xử trí ngay*", "Na < 125 hoặc K < 3 mmol/L: ngưng lợi tiểu"]
          nghi: ["Bệnh: hạ natri do pha loãng", "Điều trị: lợi tiểu, lactulose quá liều, terlipressin"]
  - title: "Hình ảnh học và nội soi"
    columns: *ra
    rows:
      - name: "Siêu âm bụng"
        cells:
          do: ["Dịch báng giảm"]
          bat: ["Huyết khối tĩnh mạch cửa, khối mới", "Dịch tăng nhanh"]
          nghi: ["Bệnh: ung thư gan, huyết khối", "Điều trị: chảy máu sau chọc dò"]
      - name: "Nội soi"
        cells:
          do: ["Búi giãn xẹp dần, không còn chảy"]
          bat: ["Đang chảy hoặc có dấu mới chảy: cầm máu, hội chẩn TIPS"]
          nghi: ["Bệnh: tăng áp cửa chưa kiểm soát", "Điều trị: loét sau thắt, sau chích keo"]
  - title: "Xét nghiệm khác"
    columns: *ra
    rows:
      - name: "Dịch báng, cấy"
        cells:
          do: ["Neutrophil giảm ≥ 25% sau 48 giờ kèm lâm sàng cải thiện"]
          bat: ["Giảm < 25% sau 48 giờ: đổi hướng kháng sinh, hội chẩn", "Cấy ra vi khuẩn kháng thuốc, nhiều loại vi khuẩn"]
          nghi: ["Bệnh: viêm phúc mạc thứ phát*", "Điều trị: kháng sinh chưa phù hợp"]
```

```matrix
title: "Bảng 2. Không đỡ và rà phác đồ"
layout: { head: 100, min: 640 }
sections:
  - title: "Vì sao không đỡ"
    columns:
      - { id: goi, label: "Gợi ý" }
      - { id: viec, label: "Việc cần làm" }
    rows:
      - name: "Sai hoặc thiếu chẩn đoán"
        cells:
          goi: ["SAAG không phù hợp", "Báng hoặc thận không đáp ứng như dự kiến"]
          viec: ["Mở lại Bảng 3", "Tìm nguyên nhân phối hợp: lao, ung thư, tim, thận"]
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          goi: ["Còn uống rượu", "Virus còn nhân lên"]
          viec: ["Hỏi lại, đo tải lượng virus"]
      - name: "Biến chứng mới"
        cells:
          goi: ["Não gan, thận xấu đi, sốt, xuất huyết"]
          viec: ["Chọc dịch, cấy, công thức máu, ion đồ, siêu âm"]
      - name: "Điều trị chưa đủ"
        cells:
          goi: ["Không đạt mục tiêu dù đúng chẩn đoán"]
          viec: ["Kiểm liều, đường dùng, tuân thủ, muối ăn vào"]
  - title: "Rà phác đồ"
    columns:
      - { id: kiem, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          kiem: ["Ngưng rượu", "Thuốc kháng HBV, HCV; ức chế miễn dịch"]
          sua: ["Còn uống rượu: tư vấn ngưng, chuyển chuyên khoa cai*", "Virus đang hoạt động mà chưa điều trị: hội chẩn để bắt đầu thuốc"]
      - name: "Lợi tiểu"
        group: "Thuốc chính"
        cells:
          kiem: ["Dùng khi báng độ ≥ 2", "Spironolactone 50-100 mg, tối đa 400 mg/ngày; furosemide 40 mg, tối đa 160 mg/ngày"]
          sua: ["Na < 125, K < 3 hoặc > 6, thận cấp, não gan nặng lên, vọp bẻ: ngưng", "Giảm cân < 2 kg/tuần và điện giải, thận cho phép: tăng liều (spironolactone không trước 72 giờ), phối hợp furosemide", "Giảm > 0,5 kg/ngày (không phù) hoặc > 1 kg/ngày (có phù): giảm liều"]
      - name: "Kháng sinh viêm phúc mạc"
        group: "Thuốc chính"
        cells:
          kiem: ["Cộng đồng: cephalosporin thế hệ 3; bệnh viện: carbapenem, thêm phủ Gram dương nếu nghi", "Ceftriaxone 2 g một lần mỗi ngày, 5-7 ngày", "Albumin 1,5 g/kg lúc chẩn đoán, 1 g/kg ngày 3"]
          sua: ["Sau 48 giờ không đáp ứng: đổi theo kháng sinh đồ hoặc nới phổ*", "Chưa bù albumin: truyền, nhất là khi bilirubin > 4 hoặc creatinin > 1 mg/dL", "Du khuẩn báng có đáp ứng viêm toàn thân: bắt đầu kháng sinh"]
      - name: "Lactulose, rifaximin"
        group: "Thuốc chính"
        cells:
          kiem: ["Lactulose 25 mL mỗi 1-2 giờ, chỉnh đạt 2-3 lần phân lỏng/ngày", "Rifaximin 550 mg × 2/ngày"]
          sua: ["Dưới 2 lần/ngày: tăng lactulose", "Tiêu chảy nhiều, mất nước: giảm lactulose*", "Đáp ứng kém hoặc tái phát: phối hợp rifaximin", "Độ III-IV: không cho uống khi chưa bảo vệ đường thở, dùng ống thông hoặc thụt*"]
      - name: "Terlipressin, albumin cho gan thận"
        group: "Thuốc chính"
        cells:
          kiem: ["Albumin 1 g/kg (tối đa 100 g) × 2 ngày, sau đó 20-40 g/ngày", "Terlipressin 0,5-1 mg mỗi 4-6 giờ hoặc truyền 2 mg/ngày", "SpO2, dấu quá tải, điện tâm đồ trước và trong khi dùng"]
          sua: ["SpO2 < 90%: chưa khởi trị, đang dùng thì ngưng*", "Quá tải, thiếu máu cơ tim: ngưng, hội chẩn khẩn*", "Sau 2 ngày không đáp ứng, không có tai biến: tăng dần, tối đa 12 mg/ngày", "Creatinin < 1,5 mg/dL: đáp ứng hoàn toàn, kết thúc", "Đủ 14 ngày chưa đáp ứng hoàn toàn: ngưng, xét thay thế thận, ghép gan", "Không có terlipressin: noradrenalin, hoặc midodrine kèm octreotide"]
      - name: "Thuốc co mạch tạng, kháng sinh khi xuất huyết"
        group: "Thuốc chính"
        cells:
          kiem: ["Terlipressin 2 mg mỗi 4 giờ (48 giờ đầu), hoặc octreotide 50 µg bolus rồi 50 µg/giờ", "Ceftriaxone 1 g/ngày (Child B, C), tối đa 7 ngày"]
          sua: ["Đã cầm máu: giảm terlipressin còn 1 mg mỗi 4 giờ", "Thiếu máu cơ tim, ruột hoặc da: ngưng terlipressin, chuyển octreotide*", "Chưa có kháng sinh: bắt đầu ngay", "Tái xuất huyết: hồi sức, nội soi lại, hội chẩn TIPS"]
      - name: "Chẹn beta"
        group: "Thuốc chính"
        cells:
          kiem: ["Propranolol 10-20 mg × 2/ngày, tối đa 320 mg (160 mg nếu báng)", "Đích: nhịp 55-60 lần/phút, huyết áp tâm thu ≥ 90 mmHg"]
          sua: ["Gan thận: ngưng", "Huyết áp tâm thu < 90 hoặc đang xuất huyết: tạm ngưng*", "Chưa đạt nhịp đích, huyết áp cho phép: tăng mỗi 2-3 ngày", "Carvedilol đang dùng phòng ngừa thứ phát: đổi propranolol hoặc nadolol"]
      - name: "Dịch và hỗ trợ cơ quan"
        cells:
          kiem: ["Muối 80-120 mmol/ngày", "Đạm 1,2-1,5 g/kg/ngày, 35-40 kcal/kg/ngày", "Albumin khi tháo báng; mục tiêu truyền máu"]
          sua: ["Tháo > 5 L: bù albumin 8 g mỗi lít dịch tháo", "Muối bị cắt < 40 mmol/ngày: nới lại", "Đang cắt đạm: bỏ hạn chế, trả về mức khuyến cáo*", "Xuất huyết, nguy cơ thấp, Hb < 7 g/dL: truyền hồng cầu lắng; không nâng quá 10 g/dL"]
      - name: "Thuốc nền, tương tác"
        cells:
          kiem: ["NSAID, thuốc độc thận, cản quang, thảo dược", "Paracetamol, an thần, PPI"]
          sua: ["NSAID, thuốc độc thận, thảo dược không rõ: ngưng", "Paracetamol > 2 g/ngày: giảm còn tối đa 2 g", "An thần khi có não gan: ngưng, trừ chỉ định bắt buộc như cai rượu*", "PPI không còn chỉ định: ngưng"]
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          kiem: ["Thể tích tháo báng, albumin đã bù", "Số lần thắt, lịch soi", "Chỉ định TIPS"]
          sua: ["Búi giãn chưa triệt tiêu: hẹn thắt lại (sau xuất huyết mỗi 1-4 tuần)", "Bilirubin > 3, tiểu cầu < 75 G/L, não gan ≥ độ 2, nhiễm khuẩn, suy thận tiến triển, suy tim, tăng áp phổi: không làm TIPS chương trình"]
      - name: "Phòng ngừa, mốc, người quyết định"
        cells:
          kiem: ["48 giờ: chọc lại dịch khi viêm phúc mạc", "6 tháng: siêu âm và AFP", "Người quyết định: chưa nêu"]
          sua: ["Vừa khỏi viêm phúc mạc: norfloxacin 400 mg/ngày", "Sau đợt não gan: duy trì lactulose ± rifaximin", "Báng trơ, gan thận, sau viêm phúc mạc: hội chẩn ghép gan"]
```

### Ghi chú

**Nguồn:** Bài 10, 12 sách Chẩn đoán; bài Điều trị xơ gan và Điều trị xuất huyết tiêu hóa.

**Cần đối chiếu**

- Lưu đồ 12.3 ghi «ức chế beta chọn lọc», đúng ra là **không chọn lọc**.
- Ceftriaxone ghi «2 g, một lần duy nhất»: nên hiểu là một lần mỗi ngày.
- Kháng sinh dự phòng khi xuất huyết: hai bài nêu khác nhau. Bảng theo bài xuất huyết, bài này dùng ciprofloxacin cho Child A.

**Cần kiểm chứng:** mọi mục có dấu *. Đáng chú ý nhất là ngưỡng SpO2 khi dùng terlipressin (theo mình biết là từ cảnh báo của FDA về suy hô hấp).

**Chưa thấy sách nêu:** chỉ định ghép gan theo MELD và xử trí hạ natri máu.

Bảng 4 mục B trùng với Bảng 5 nên bạn có thể bỏ. File skill hội chứng trong Project vẫn ghi 4 vai trò; mình dùng bản 6 vai trò, bạn nên cập nhật file đó.
