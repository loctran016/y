Đủ 4 bảng, bám theo sách nha. Lưu ý trước: đáp án câu 3 và câu 7 của Bài 12 có vẻ in sai (xem Ghi chú).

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