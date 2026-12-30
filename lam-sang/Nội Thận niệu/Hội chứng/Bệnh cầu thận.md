Đủ 4 bảng cho bệnh cầu thận. Phạm vi là người lớn, dừng ở mức hội chứng và hướng bệnh nguyên.

### Bảng 1. Xác định hội chứng và mức độ khẩn

```matrix
title: "Bảng 1. Bệnh cầu thận: xác định và mức độ khẩn"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
sections:
  - title: "A. Xác định nguồn gốc cầu thận"
    columns:
      - { id: xac-dinh, label: "Căn cứ hướng về cầu thận" }
      - { id: gia-tri, label: "Giá trị chẩn đoán cao", highlight: true }
      - { id: phan-biet, label: "Phân biệt ban đầu" }
    rows:
      - name: "Tiểu máu"
        cells:
          xac-dinh:
            - { k: CLS, t: "Hồng cầu ≥ 3/quang trường 40 (nước tiểu quay ly tâm)" }
          gia-tri:
            - { k: CLS, t: "Trụ hồng cầu" }
            - { k: CLS, t: "Hồng cầu biến dạng, acanthocyte > 5%" }
          phan-biet:
            - { t: "Đường niệu: sỏi, u, nhiễm khuẩn" }
            - { t: "Giả tiểu máu: hemoglobin, myoglobin, thuốc, thức ăn" }
      - name: "Tiểu đạm"
        cells:
          xac-dinh:
            - { k: CLS, t: "Protein niệu > 150 mg/24 giờ, chủ yếu albumin" }
          gia-tri:
            - { k: CLS, t: "≥ 3,5 g/24 giờ hoặc protein/creatinin niệu ≥ 3.000 mg/g" }
          phan-biet:
            - { t: "Tiểu đạm ống thận (thường < 2 g/ngày)" }
            - { t: "Quá tải protein (chuỗi nhẹ), tiểu đạm chức năng hoặc tư thế" }
      - name: "Phù"
        cells:
          xac-dinh:
            - { k: LS, t: "Phù mềm, trắng, đối xứng, rõ ở mi mắt buổi sáng" }
          gia-tri:
            - { t: "Phù kèm tiểu đạm lượng nhiều và giảm albumin máu" }
          phan-biet:
            - { t: "Suy tim, xơ gan, suy dinh dưỡng" }
            - { t: "Suy giáp, thuốc (chẹn kênh calci, NSAIDs, corticosteroid)" }
      - name: "Tăng huyết áp, giảm chức năng thận"
        cells:
          xac-dinh:
            - { t: "Xuất hiện cùng cặn lắng hoạt động hoặc tiểu đạm" }
          gia-tri:
            - { t: "eGFR giảm kèm trụ hồng cầu" }
          phan-biet:
            - { t: "Tổn thương thận cấp trước thận, hoại tử ống thận cấp, sau thận" }
            - { t: "Bệnh mạch máu thận, ống thận mô kẽ" }
  - title: "B. Tình trạng đe dọa tính mạng"
    columns:
      - { id: nhan-dien, label: "Nhận diện", dot: red }
      - { id: tiep-theo, label: "Định hướng tiếp theo" }
    rows:
      - name: "Suy thận tiến triển nhanh"
        cells:
          nhan-dien:
            - { t: "Creatinin tăng trong vài ngày đến vài tuần, kèm cặn lắng hoạt động" }
          tiep-theo:
            - { t: "Huyết thanh học ngay, hội chẩn chuyên khoa thận, sinh thiết sớm*" }
      - name: "Hội chứng phổi - thận"
        cells:
          nhan-dien:
            - { t: "Ho ra máu, khó thở, tiểu máu, creatinin tăng" }
          tiep-theo:
            - { t: "Kháng thể kháng màng đáy, ANCA, ANA, hình ảnh học phổi" }
      - name: "Quá tải thể tích"
        cells:
          nhan-dien:
            - { t: "Phù phổi cấp, tĩnh mạch cổ nổi, thiểu niệu (< 400 mL/ngày)" }
          tiep-theo:
            - { t: "X quang ngực, SpO2; đánh giá chỉ định lọc máu cấp*" }
      - name: "Tăng huyết áp cấp cứu"
        cells:
          nhan-dien:
            - { t: "Huyết áp ≥ 180/120 mmHg kèm tổn thương cơ quan đích cấp" }
          tiep-theo:
            - { t: "Soi đáy mắt, khám thần kinh, điện tâm đồ; tìm bệnh vi mạch huyết khối*" }
      - name: "Tăng kali máu, toan chuyển hóa"
        cells:
          nhan-dien:
            - { t: "Yếu cơ, rối loạn nhịp; thường đi cùng thiểu niệu" }
          tiep-theo:
            - { t: "Điện giải đồ, khí máu, điện tâm đồ" }
      - name: "Thuyên tắc huyết khối"
        cells:
          nhan-dien:
            - { t: "Hội chứng thận hư, nhất là albumin máu < 20 g/L" }
            - { t: "Đau hông lưng và tiểu máu, phù một chân, khó thở đột ngột" }
          tiep-theo:
            - { t: "Siêu âm Doppler, chụp mạch phổi khi nghi ngờ*" }
      - name: "Nhiễm khuẩn"
        cells:
          nhan-dien:
            - { t: "Viêm phúc mạc nguyên phát, viêm mô tế bào trên nền phù" }
          tiep-theo:
            - { t: "Cấy máu, chọc dò dịch báng" }
  - title: "C. Các trục phân loại"
    columns:
      - { id: nhom, label: "Các nhóm" }
      - { id: y-nghia, label: "Ý nghĩa" }
    rows:
      - name: "Diễn tiến"
        cells:
          nhom:
            - { t: "Cấp: vài ngày đến vài tuần" }
            - { t: "Tiến triển nhanh (bán cấp): vài tuần đến vài tháng" }
            - { t: "Mạn: nhiều tháng đến nhiều năm" }
          y-nghia:
            - { t: "Quyết định mức độ khẩn" }
      - name: "Nguồn bệnh"
        cells:
          nhom:
            - { t: "Nguyên phát (tổn thương chủ yếu tại cầu thận)" }
            - { t: "Thứ phát (một phần của bệnh đa cơ quan)" }
          y-nghia:
            - { t: "Ranh giới tương đối; chỉ ghi nguyên phát sau khi đã loại trừ thứ phát" }
      - name: "Thể lâm sàng"
        cells:
          nhom:
            - { t: "Thận hư, viêm thận, tiến triển nhanh" }
            - { t: "Bất thường nước tiểu không triệu chứng, tiểu máu đại thể, viêm cầu thận mạn" }
          y-nghia:
            - { t: "Thu hẹp bệnh nguyên; một bệnh có thể biểu hiện nhiều thể" }
      - name: "Chức năng thận"
        cells:
          nhom:
            - { t: "Tổn thương thận cấp, bệnh thận cấp, bệnh thận mạn G1-G5, A1-A3" }
          y-nghia:
            - { t: "Tiên lượng và phân giai đoạn" }
```

### Bảng 2. Phân thể và tiêu chuẩn chẩn đoán

```matrix
title: "Bảng 2. Các thể lâm sàng của bệnh cầu thận"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
tabs:
  - label: "Thể rầm rộ"
    sub: "Tiến triển nhanh, viêm thận, thận hư"
    default: true
    caption: "Chung cho ba thể: tổng phân tích nước tiểu, soi cặn lắng, định lượng protein niệu, creatinin và eGFR, siêu âm thận."
    columns:
      - { id: rpgn, label: "Viêm cầu thận tiến triển nhanh", dot: red, highlight: true }
      - { id: viem, label: "Hội chứng viêm cầu thận cấp", dot: amber }
      - { id: hu, label: "Hội chứng thận hư", dot: amber }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          rpgn:
            - { k: LS, t: "Thiểu niệu, mệt, triệu chứng urê huyết tăng nhanh" }
            - { k: CLS, t: "Creatinin tăng dần qua các lần đo, cặn lắng hoạt động" }
          viem:
            - { k: LS, t: "Đột ngột tiểu máu nâu đỏ, tiểu ít" }
            - { k: LS, t: "Phù, tăng huyết áp" }
          hu:
            - { k: LS, t: "Phù toàn thân, tràn dịch đa màng" }
            - { k: LS, t: "Tiểu nhiều bọt" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          rpgn:
            - { t: "Ho ra máu" }
            - { t: "Ban xuất huyết, đau khớp, sốt (viêm mạch hệ thống)" }
          viem:
            - { t: "Phù phổi cấp" }
            - { t: "Thiểu niệu, tăng huyết áp nặng" }
          hu:
            - { t: "Dấu hiệu thuyên tắc tĩnh mạch hoặc động mạch" }
            - { t: "Sốt, đau bụng, da đỏ nóng (nhiễm khuẩn)" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          rpgn:
            - { t: "Tốc độ mất chức năng thận là yếu tố quyết định" }
            - { t: "Huyết áp bình thường không loại trừ" }
          viem:
            - { t: "Phù mức vừa, huyết áp tăng, tĩnh mạch cổ nổi" }
            - { t: "Khởi phát đột ngột" }
          hu:
            - { t: "Phù nhiều, huyết áp và tĩnh mạch cổ thường không tăng" }
            - { t: "Khởi phát âm thầm" }
      - name: "Cận lâm sàng định hướng"
        group: "Chẩn đoán xác định"
        cells:
          rpgn:
            - { k: CLS, t: "Kháng thể kháng màng đáy, ANCA, ANA, anti-dsDNA, C3, C4, cấy máu" }
            - { k: CLS, t: "Sinh thiết thận" }
          viem:
            - { k: CLS, t: "ASO, C3, C4" }
            - { k: CLS, t: "ANA, IgA, cấy máu theo bối cảnh" }
          hu:
            - { k: CLS, t: "Albumin, protid, bilan lipid máu" }
            - { k: CLS, t: "Đường huyết, HbA1c, ANA, HBsAg, anti-HCV, anti-HIV, anti-PLA2R" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          rpgn:
            - { t: "Suy giảm chức năng thận đáng kể trong vài ngày đến vài tuần" }
            - { t: "Kèm hội chứng viêm thận; tiểu đạm thường < 3 g/ngày" }
            - { t: "Mô học thường gặp: liềm (bài không nêu ngưỡng tỉ lệ cầu thận)" }
          viem:
            - { t: "Tiểu máu cầu thận có trụ hồng cầu (thành phần cốt lõi)" }
            - { t: "Tiểu ít, tăng huyết áp, eGFR giảm, phù" }
            - { t: "Tiểu đạm thường < 3 g/ngày" }
          hu:
            - { t: "Cần cả hai: protein niệu ≥ 3,5 g/24 giờ (hoặc/1,73 m² da) và albumin máu < 30 g/L" }
            - { t: "Hỗ trợ: phù, protid máu < 60 g/L, tăng lipid máu, lipid niệu" }
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          rpgn:
            - { t: "Ba nhóm miễn dịch: kháng màng đáy, phức hợp miễn dịch, ít lắng đọng miễn dịch" }
            - { t: "Mức hoạt động (liềm tế bào) và mạn tính (xơ hóa) trên sinh thiết*" }
          viem:
            - { t: "Chưa có thang điểm chung" }
            - { t: "Theo dõi eGFR, huyết áp, thể tích nước tiểu" }
          hu:
            - { t: "Thuần túy hoặc không thuần túy (tiểu máu, tăng huyết áp, suy thận)" }
            - { t: "Nguy cơ: albumin < 20 g/L (thuyên tắc), protein niệu > 5 g/ngày (suy thận)" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          rpgn:
            - { t: "Kháng thể kháng màng đáy, viêm mạch ANCA" }
            - { t: "Lupus, bệnh thận IgA, hậu nhiễm [bổ sung từ Bệnh học]" }
          viem:
            - { t: "Hậu nhiễm liên cầu trùng, bệnh thận IgA, tăng sinh màng" }
            - { t: "Lupus, viêm nội tâm mạc nhiễm khuẩn [bổ sung từ Bệnh học]" }
          hu:
            - { t: "Nguyên phát: sang thương tối thiểu, màng, xơ chai khu trú từng vùng" }
            - { t: "Thứ phát: đái tháo đường, lupus, thoái biến dạng bột, thuốc, nhiễm trùng, ung thư [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          rpgn:
            - { t: "Tổn thương thận cấp do nguyên nhân khác trên nền bệnh cầu thận" }
            - { t: "Viêm nội tâm mạc có thể có ANCA dương tính" }
          viem:
            - { t: "Hậu nhiễm liên cầu có thể chỉ biểu hiện dưới lâm sàng" }
            - { t: "Tăng sinh màng có thể vừa thận hư vừa viêm thận" }
          hu:
            - { t: "Protein niệu ngưỡng thận hư có thể chưa kèm phù, albumin còn bình thường" }
            - { t: "Que nhúng bỏ sót chuỗi nhẹ" }
  - label: "Thể âm thầm"
    sub: "Không triệu chứng, đại thể từng đợt, mạn"
    caption: "Chung cho ba thể: soi cặn lắng, định lượng protein niệu, creatinin, eGFR, đo huyết áp; so sánh với kết quả cũ."
    columns:
      - { id: bt, label: "Bất thường nước tiểu không triệu chứng", dot: blue }
      - { id: dt, label: "Tiểu máu đại thể từng đợt", dot: amber }
      - { id: man, label: "Viêm cầu thận mạn", dot: amber, highlight: true }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          bt:
            - { t: "Phát hiện tình cờ qua xét nghiệm nước tiểu" }
          dt:
            - { t: "Nước tiểu đỏ sậm hoặc nâu đỏ, không đau, không máu cục" }
          man:
            - { t: "Tình cờ thấy tăng huyết áp, giảm chức năng thận, thận teo" }
            - { t: "Tiểu đạm và/hoặc tiểu máu kéo dài" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          bt:
            - { t: "Xuất hiện tăng huyết áp, trụ hồng cầu" }
            - { t: "Protein niệu tăng, eGFR giảm" }
          dt:
            - { t: "Creatinin tăng trong đợt, thiểu niệu" }
            - { t: "Tiểu đạm kéo dài giữa các đợt" }
          man:
            - { t: "Hội chứng urê huyết cao, viêm màng ngoài tim" }
            - { t: "Tăng kali máu, quá tải thể tích" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          bt:
            - { t: "Không phù, không triệu chứng" }
          dt:
            - { t: "Trẻ em, người trẻ; hiếm sau 40 tuổi" }
            - { t: "Đợt tiểu máu liên quan nhiễm khuẩn hô hấp trên" }
          man:
            - { t: "Diễn tiến âm thầm nhiều năm" }
            - { t: "Có thể có đợt bùng phát sau viêm họng, viêm da" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          bt:
            - { t: "Protein niệu từ 150 mg đến dưới 3,5 g/ngày, và/hoặc" }
            - { t: "Hồng cầu ≥ 3/quang trường 40 (nước tiểu quay ly tâm)" }
            - { t: "Không phù, huyết áp và chức năng thận bình thường*" }
          dt:
            - { t: "Tiểu máu nhìn thấy được, có hồng cầu trên soi cặn lắng" }
            - { t: "Nguồn cầu thận: hồng cầu biến dạng hoặc trụ hồng cầu" }
            - { t: "Giữa các đợt còn tiểu máu vi thể" }
          man:
            - { t: "Bất thường thận kéo dài > 3 tháng" }
            - { t: "Tiểu đạm và/hoặc tiểu máu, suy thận tiến triển chậm" }
            - { t: "Là chẩn đoán loại trừ các hội chứng khác" }
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          bt:
            - { t: "Protein niệu < 0,5 g/ngày, chức năng thận bảo tồn: theo dõi" }
            - { t: "Vừa tiểu đạm vừa tiểu máu: nguy cơ cao hơn, xem xét sinh thiết" }
          dt:
            - { t: "Protein niệu, creatinin, huyết áp giữa các đợt" }
          man:
            - { t: "Phân giai đoạn G và A theo KDIGO 2012" }
            - { t: "Mất chức năng nhanh: eGFR giảm > 5 mL/phút/1,73 m²/năm" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          bt:
            - { t: "Tiểu máu: bệnh thận IgA, màng đáy mỏng" }
            - { t: "Tiểu đạm: tối thiểu, xơ chai khu trú, màng, tăng sinh gian mạch [bổ sung từ Bệnh học]" }
          dt:
            - { t: "Đa số là bệnh thận IgA" }
            - { t: "Hậu nhiễm liên cầu, hội chứng Alport* [bổ sung từ Bệnh học]" }
          man:
            - { t: "Hầu hết sang thương, trừ sang thương tối thiểu và liềm" }
            - { t: "Đích đến chung của nhiều bệnh cầu thận [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          bt:
            - { t: "Gắng sức, sốt, tư thế, kinh nguyệt" }
            - { t: "Que nhúng dương tính với hemoglobin, myoglobin" }
          dt:
            - { t: "Hemoglobin, myoglobin, porphyrin, củ cải đường, rifampicin" }
            - { t: "Viêm bàng quang khi đợt tiểu máu kèm tiểu đau buốt" }
          man:
            - { t: "Thận không teo vẫn có thể mạn (đái tháo đường, thoái biến dạng bột, HIV)" }
            - { t: "Tăng huyết áp mạn gây tổn thương thận tương tự" }
```

### Bảng 3. Chẩn đoán phân biệt

```matrix
title: "3.1. Tiểu máu cầu thận và ngoài cầu thận"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
columns:
  - { id: cau, label: "Từ cầu thận" }
  - { id: ngoai, label: "Ngoài cầu thận" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      cau:
        - { k: CLS, t: "Trụ hồng cầu" }
        - { k: CLS, t: "Hồng cầu biến dạng, acanthocyte > 5%" }
      ngoai:
        - { k: CLS, t: "Hồng cầu đồng dạng và tìm được tổn thương trên hình ảnh học hoặc soi bàng quang" }
  - name: "Đặc điểm gợi ý"
    cells:
      cau:
        - { k: LS, t: "Toàn dòng, nâu sậm hoặc màu coca" }
        - { k: LS, t: "Phù, tăng huyết áp" }
        - { k: CLS, t: "Protein niệu > 1-2 g/L (TCVĐ)" }
      ngoai:
        - { k: LS, t: "Đỏ tươi, đầu dòng hoặc cuối dòng, máu cục" }
        - { k: LS, t: "Đau quặn thận, hội chứng niệu đạo cấp" }
        - { t: "Toàn dòng gặp ở cả hai nếu chảy máu nhiều hoặc từ thận" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      cau:
        - { k: LS, t: "Máu cục làm ít khả năng, nhưng không loại trừ (bệnh thận IgA có thể có)" }
        - { k: CLS, t: "Không thấy trụ hồng cầu không loại trừ" }
      ngoai:
        - { t: "Có dấu hiệu cầu thận vẫn chưa loại trừ tổn thương đường niệu đồng thời, nhất là khi có nguy cơ ung thư" }
```

```matrix
title: "3.2. Viêm cầu thận tiến triển nhanh và hoại tử ống thận cấp"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
columns:
  - { id: rpgn, label: "Viêm cầu thận tiến triển nhanh" }
  - { id: atn, label: "Hoại tử ống thận cấp" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      rpgn:
        - { k: CLS, t: "Sinh thiết thận: tổn thương viêm, liềm" }
        - { k: CLS, t: "Huyết thanh học phù hợp (kháng màng đáy, ANCA)" }
      atn:
        - { k: LS, t: "Bối cảnh thiếu máu cục bộ hoặc độc chất" }
        - { k: CLS, t: "Trụ hạt nâu bùn; FENa > 2%, natri niệu > 40 mmol/L" }
  - name: "Đặc điểm gợi ý"
    cells:
      rpgn:
        - { k: CLS, t: "Trụ hồng cầu, hồng cầu biến dạng, tiểu đạm" }
        - { k: LS, t: "Triệu chứng hệ thống: phổi, da, khớp" }
      atn:
        - { k: LS, t: "Tụt huyết áp, nhiễm khuẩn huyết, thuốc độc thận, ly giải cơ" }
        - { k: CLS, t: "Tỉ trọng nước tiểu < 1,010" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      rpgn:
        - { k: CLS, t: "Cặn lắng sạch, lặp lại nhiều lần: ít khả năng*" }
      atn:
        - { k: CLS, t: "Trụ hồng cầu không phù hợp với hoại tử ống thận đơn thuần*" }
        - { k: CLS, t: "FENa < 1% chưa loại trừ (thuốc cản quang, ly giải cơ)" }
```

```matrix
title: "3.3. Viêm cầu thận hậu nhiễm liên cầu và bệnh thận IgA"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
columns:
  - { id: hn, label: "Hậu nhiễm liên cầu trùng" }
  - { id: iga, label: "Bệnh thận IgA" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      hn:
        - { k: LS, t: "Bệnh cảnh điển hình sau nhiễm liên cầu (có thể không cần sinh thiết)" }
        - { k: CLS, t: "ASO tăng, C3 giảm" }
      iga:
        - { k: CLS, t: "Sinh thiết: lắng đọng IgA ưu thế ở gian mạch" }
  - name: "Đặc điểm gợi ý"
    cells:
      hn:
        - { k: LS, t: "Khởi phát sau viêm họng hoặc viêm da 1-2 tuần" }
        - { k: LS, t: "Thường ở trẻ em" }
      iga:
        - { k: LS, t: "Tiểu máu ngay sau nhiễm khuẩn hô hấp trên hoặc tiêu hóa" }
        - { k: LS, t: "Tái phát nhiều đợt, thường 20-30 tuổi" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      hn:
        - { k: CLS, t: "C3 bình thường trong giai đoạn cấp: ít khả năng*" }
        - { k: CLS, t: "C3 giảm kéo dài trên 8-12 tuần: cần tìm bệnh khác và sinh thiết*" }
      iga:
        - { k: CLS, t: "IgA huyết thanh bình thường không loại trừ" }
        - { k: CLS, t: "Sinh thiết không có lắng đọng IgA ưu thế" }
```

```matrix
title: "3.4. Người đái tháo đường: bệnh thận đái tháo đường và bệnh cầu thận khác"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
columns:
  - { id: dtd, label: "Bệnh thận đái tháo đường" }
  - { id: khac, label: "Bệnh cầu thận khác" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      dtd:
        - { t: "Diễn tiến lâm sàng phù hợp và đã loại trừ nguyên nhân khác" }
        - { k: CLS, t: "Khi sinh thiết: dày màng đáy, giãn gian mạch, nốt Kimmelstiel-Wilson" }
      khac:
        - { k: CLS, t: "Sinh thiết thận" }
  - name: "Đặc điểm gợi ý"
    cells:
      dtd:
        - { k: LS, t: "Đái tháo đường lâu năm, có bệnh võng mạc hoặc bệnh thần kinh" }
        - { k: CLS, t: "Tiểu đạm không kèm tiểu máu, thận bình thường hoặc to" }
      khac:
        - { k: CLS, t: "Tiểu máu, trụ hồng cầu" }
        - { k: LS, t: "Triệu chứng bệnh hệ thống" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      dtd:
        - { t: "Ít khả năng, cần sinh thiết: protein niệu ngưỡng thận hư hoặc suy thận mà không có bệnh võng mạc, hoặc đái tháo đường < 5 năm" }
        - { t: "Cần sinh thiết: chức năng thận giảm nhanh, tiểu máu không giải thích được" }
      khac:
        - { t: "Có bệnh võng mạc không loại trừ bệnh cầu thận phối hợp" }
```

### Bảng 4. Trình tự chẩn đoán và kết luận

```matrix
title: "Bảng 4. Trình tự làm bệnh án bệnh cầu thận"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
sections:
  - title: "A. Trình tự từng bước"
    columns:
      - { id: pt, label: "Phương tiện" }
      - { id: cc, label: "Căn cứ quyết định" }
      - { id: ghi, label: "Ghi vào chẩn đoán" }
    rows:
      - name: "1. Xác định bệnh cầu thận"
        cells:
          pt:
            - { k: CLS, t: "Tổng phân tích nước tiểu, soi cặn lắng, protein niệu" }
          cc:
            - { t: "Trụ hồng cầu, hồng cầu biến dạng hoặc tiểu đạm chủ yếu albumin" }
          ghi:
            - { t: "Bệnh cầu thận" }
      - name: "2. Diễn tiến"
        cells:
          pt:
            - { k: CLS, t: "Creatinin cũ và hiện tại, siêu âm thận" }
          cc:
            - { t: "Tổn thương thận cấp: creatinin tăng ≥ 0,3 mg/dL trong 48 giờ, hoặc ≥ 1,5 lần trong 7 ngày, hoặc nước tiểu < 0,5 mL/kg/giờ trên 6 giờ" }
            - { t: "Mạn: bất thường > 3 tháng" }
          ghi:
            - { t: "Cấp, tiến triển nhanh hoặc mạn" }
      - name: "3. Phân thể"
        cells:
          pt:
            - { k: LS, t: "Phù, huyết áp, lượng nước tiểu" }
            - { k: CLS, t: "Protein niệu, albumin máu" }
          cc:
            - { t: "Tiêu chuẩn ở Bảng 2" }
          ghi:
            - { t: "Tên thể lâm sàng; thuần túy hay không (thận hư)" }
      - name: "4. Mức độ và biến chứng"
        cells:
          pt:
            - { k: CLS, t: "eGFR, điện giải, khí máu, lipid, X quang ngực, Doppler khi nghi ngờ" }
          cc:
            - { t: "Danh sách ở Bảng 1B" }
          ghi:
            - { t: "Giai đoạn G, A; giai đoạn tổn thương thận cấp; biến chứng" }
      - name: "5. Bệnh nguyên"
        cells:
          pt:
            - { k: LS, t: "Bệnh hệ thống, nhiễm trùng, thuốc, ung thư, gia đình" }
            - { k: CLS, t: "Huyết thanh học (mục B), sinh thiết thận" }
          cc:
            - { t: "Loại trừ thứ phát trước khi ghi nguyên phát" }
          ghi:
            - { t: "Nguyên phát hoặc thứ phát; sang thương mô học nếu đã sinh thiết" }
      - name: "6. Yếu tố thúc đẩy"
        cells:
          pt:
            - { k: LS, t: "Nhiễm khuẩn, mất dịch, thuốc độc thận, bỏ điều trị" }
          cc:
            - { t: "Creatinin tăng hoặc protein niệu bùng phát so với nền" }
          ghi:
            - { t: "Đợt cấp hoặc đợt bùng phát do yếu tố nào" }
      - name: "7. Bệnh đồng mắc"
        cells:
          pt:
            - { k: LS, t: "Tiền căn, toa thuốc đang dùng" }
          cc:
            - { t: "Ảnh hưởng đến tổn thương thận, chỉ định sinh thiết và tiên lượng" }
          ghi:
            - { t: "Đái tháo đường, tăng huyết áp, bệnh tim mạch, bệnh gan" }
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: xn, label: "Xét nghiệm" }
      - { id: khi, label: "Làm khi" }
      - { id: dg, label: "Diễn giải" }
    rows:
      - name: "Bổ thể"
        cells:
          xn:
            - { k: CLS, t: "C3, C4, CH50" }
          khi:
            - { t: "Viêm thận, tiến triển nhanh, nghi bệnh phức hợp miễn dịch" }
          dg:
            - { t: "C3 và C4 giảm: lupus, cryoglobulin, tăng sinh màng type I" }
            - { t: "C3 giảm, C4 bình thường: hậu nhiễm, hội chứng tán huyết urê huyết cao, bệnh lắng đọng đặc" }
            - { t: "Bình thường: bệnh thận IgA; thường cả ANCA, kháng màng đáy*" }
      - name: "Lupus"
        cells:
          xn:
            - { k: CLS, t: "ANA, anti-dsDNA" }
          khi:
            - { t: "Nữ trẻ, ban da, đau khớp, tổn thương huyết học" }
          dg:
            - { t: "Tổn thương thận: protein niệu > 0,5 g/24 giờ hoặc cặn lắng hoạt động" }
      - name: "Viêm mạch, kháng màng đáy"
        cells:
          xn:
            - { k: CLS, t: "ANCA, kháng thể kháng màng đáy" }
          khi:
            - { t: "Tiến triển nhanh, hội chứng phổi - thận" }
          dg:
            - { t: "Kháng màng đáy có thể kèm ANCA dương tính" }
      - name: "Nhiễm trùng"
        cells:
          xn:
            - { k: CLS, t: "ASO, HBsAg, anti-HCV, anti-HIV, cấy máu" }
          khi:
            - { t: "Sốt, âm thổi tim, sau viêm họng hoặc viêm da, yếu tố dịch tễ" }
          dg:
            - { t: "Cần loại trừ trước khi dùng ức chế miễn dịch" }
      - name: "Bệnh lý protein đơn dòng"
        cells:
          xn:
            - { k: CLS, t: "Điện di miễn dịch máu và nước tiểu, chuỗi nhẹ tự do" }
          khi:
            - { t: "Lớn tuổi, thiếu máu, đau xương, que nhúng lệch với định lượng" }
          dg:
            - { t: "Hướng thoái biến dạng bột, bệnh lắng đọng chuỗi nhẹ, đa u tủy" }
      - name: "Đái tháo đường"
        cells:
          xn:
            - { k: CLS, t: "Đường huyết, HbA1c, soi đáy mắt" }
          khi:
            - { t: "Mọi trường hợp tiểu đạm" }
          dg:
            - { t: "Xem cặp 3.4" }
      - name: "Bệnh cầu thận màng"
        cells:
          xn:
            - { k: CLS, t: "Anti-PLA2R; tầm soát ung thư theo tuổi" }
          khi:
            - { t: "Người lớn có hội chứng thận hư" }
          dg:
            - { t: "Anti-PLA2R dương tính, chức năng thận bình thường: có thể không cần sinh thiết" }
      - name: "Di truyền"
        cells:
          xn:
            - { k: CLS, t: "Khám thính lực, thị lực; phân tích gen" }
          khi:
            - { t: "Gia đình có bệnh thận, giảm thính lực" }
          dg:
            - { t: "Hướng Alport, màng đáy mỏng, bệnh qua bổ thể" }
      - name: "Sinh thiết thận"
        cells:
          xn:
            - { k: CLS, t: "Quang học, miễn dịch huỳnh quang, hiển vi điện tử" }
          khi:
            - { t: "Đa số trường hợp cần chẩn đoán nguyên nhân" }
          dg:
            - { t: "Ngoại lệ: thận hư thuần túy lần đầu ở trẻ em, hậu nhiễm điển hình, bệnh thận đái tháo đường điển hình" }
note: "Mẫu: [Thể lâm sàng], diễn tiến [cấp / tiến triển nhanh / mạn], nghĩ do [bệnh nguyên] ([sang thương]), [giai đoạn thận], yếu tố thúc đẩy [...], biến chứng [...], bệnh đồng mắc [...]. Dấu * là ý chưa có trong tài liệu."
```

### Ghi chú

**1. Nguồn**

- Chính: giáo trình Tiếp cận chẩn đoán bệnh Nội khoa, Bài 16. Bổ sung từ Bài 2, 14, 17, 18.
- Phụ: TCVĐ, Bài 11 và 13.
- Ngoài tài liệu: KDIGO 2021 cho rằng người có hội chứng thận hư và anti-PLA2R dương tính không cần sinh thiết để xác nhận bệnh thận màng.
- KDIGO 2025 khuyên cân nhắc sinh thiết ở mọi người lớn có protein niệu từ 0,5 g/ngày mà có thể là bệnh thận IgA, nếu không chống chỉ định. Khuyến cáo này cũng đọc sinh thiết theo thang MEST-C, còn Bài 16 dùng MEST 4 thông số.

**2. Điểm cần đối chiếu trong tài liệu**

- Hội chứng thận hư: Bài 14 thêm mốc «≥ 3 g/24 giờ», lưu đồ phù ở TCVĐ dùng albumin < 25 g/L. Tôi chọn ≥ 3,5 g và < 30 g/L, vì đây là mốc chung của Bài 14 và 16.
- Tiểu máu: Bảng 16.2 ghi > 2 hồng cầu/quang trường 40, Bài 14 ghi > 3, TCVĐ ghi ≥ 3. Tôi chọn ≥ 3.
- Trần protein niệu của thể không triệu chứng: 3 g (Bảng 16.2) hoặc 3,5 g (mục 3.1.2). Tôi chọn 3,5 g để không hở khoảng.
- Viêm cầu thận tiến triển nhanh: Bảng 16.2 ghi huyết áp thường bình thường, mục 4.7 ghi tăng huyết áp. Thời gian diễn tiến cũng không thống nhất giữa các mục.
- FENa và natri niệu: Bảng 17.3 dùng > 1% và > 20 mmol/L, Bảng 17.4 dùng > 2% và > 40 mmol/L. Tôi chọn Bảng 17.4 vì chặt hơn.
- Bảng 14.1 ghi nguyên phát 90%, trong khi mục 4.2 của Bài 16 nói bệnh thận màng thường là thứ phát. Không nên dùng tỉ lệ 90/10 để loại trừ thứ phát.
- Viêm thận lupus: bài ghi phân loại 2018 nhưng Bảng 16.7 đề 2004. Các dòng của nhóm IV bị in thành «III».

**3. Danh mục cần kiểm chứng**

- Bảng 1B: sinh thiết sớm, lọc máu cấp, bệnh vi mạch huyết khối, chụp mạch phổi.
- Bảng 2, thể rầm rộ, hàng phân tầng: mức hoạt động và mạn tính của tiến triển nhanh.
- Bảng 2, thể âm thầm: huyết áp và chức năng thận bình thường trong tiêu chuẩn; Alport gây tiểu máu đại thể.
- Bảng 3.2: hai tiêu chuẩn loại trừ về cặn lắng.
- Bảng 3.3: hai tiêu chuẩn loại trừ về C3.
- Bảng 4B: bổ thể bình thường trong bệnh ANCA và kháng màng đáy.

**4. Thể không lập cột:** các sang thương mô học (tối thiểu, màng, xơ chai, tăng sinh màng, liềm), viêm thận lupus, bệnh thận do HBV. Phần này để dành cho mức Bệnh học.

**5. Bước tiếp theo:** làm riêng ma trận hội chứng thận hư, gồm biến chứng và nhóm bệnh nguyên thứ phát.