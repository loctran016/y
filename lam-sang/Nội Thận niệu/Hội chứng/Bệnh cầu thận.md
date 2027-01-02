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

### Bảng 5. Cận lâm sàng theo vai trò

```matrix
title: "Bảng 5. Bệnh cầu thận: cận lâm sàng theo vai trò"
filters: [cls]
layout: { head: 92, min: 640 }
sections:
  - title: "1. Giải phẫu bệnh"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Sinh thiết thận"
        cells:
          y:
            - { cls: cd, t: "Sang thương cầu thận là gì? Đọc quang học, miễn dịch huỳnh quang, hiển vi điện tử → xác định chẩn đoán mô học" }
            - { cls: nn, t: "Bệnh nguyên nào? Kiểu lắng đọng (IgA, đường thẳng kháng màng đáy, ít lắng đọng) → định hướng căn nguyên" }
            - { cls: pb, t: "Đái tháo đường hay bệnh cầu thận khác? Nốt Kimmelstiel-Wilson so với sang thương khác → đổi hướng điều trị" }
            - { cls: md, t: "Nặng đến đâu? Nhóm viêm thận lupus, tỉ lệ liềm, xơ hóa → tiên lượng, cường độ điều trị*" }
            - { cls: td, t: "Lupus đổi nhóm? Lâm sàng xấu đi không phù hợp sang thương cũ → xét sinh thiết lại*" }
          thay:
            - "Mẫu không đủ sâu có thể nhầm xơ chai khu trú với sang thương tối thiểu"
            - "Có thể không cần trong một số bệnh cảnh điển hình (Bảng 4B)"
  - title: "2. Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Siêu âm thận, đường niệu"
        cells:
          y:
            - { cls: lt, t: "Loại tắc nghẽn sau thận? Không ứ nước, khi không giảm thể tích, xơ hóa sau phúc mạc hay u bao quanh → loại tắc nghẽn" }
            - { cls: pb, t: "Cấp hay mạn? Thận teo, mất phân biệt vỏ tủy → nghiêng mạn" }
            - { cls: nn, t: "Thận to bất thường? → tìm đái tháo đường, thoái biến dạng bột, HIV" }
            - { cls: md, t: "Tổn thương mạn đến đâu? Chủ mô mỏng, thận nhỏ → khả năng hồi phục thấp*" }
          thay:
            - "Kích thước thường bình thường, không loại trừ bệnh cầu thận"
            - "Có thể sót tắc nghẽn khi giảm thể tích, xơ hóa sau phúc mạc, u bao quanh"
      - name: "Siêu âm Doppler"
        cells:
          y:
            - { cls: md, t: "Biến chứng huyết khối? Huyết khối trong tĩnh mạch thận, chi dưới → điều trị chống đông*" }
          thay:
            - "Lâm sàng bỏ sót nhiều: phát hiện 8%, siêu âm hệ thống 10-50%"
      - name: "X-quang ngực"
        cells:
          y:
            - { cls: md, t: "Phổi bị ảnh hưởng? Phù phổi, tràn dịch, mờ lan tỏa kèm ho ra máu → xử trí khẩn" }
            - { cls: nn, t: "Bệnh nền hoặc nhiễm trùng? Tổn thương nghi lao, u → đánh giá trước ức chế miễn dịch" }
          thay: "chưa nêu"
      - name: "CLVT bụng"
        cells:
          y:
            - { cls: pb, t: "Tiểu máu ngoài cầu thận? Sỏi, u đường niệu → chuyển hướng tiết niệu" }
            - { cls: nn, t: "Có u hoặc chèn ép liên quan tổn thương thận? → tìm bệnh nền" }
          thay:
            - "Tránh cản quang khi tổn thương thận cấp; dùng siêu âm"
      - name: "CLVT mạch máu phổi"
        cells:
          y:
            - { cls: md, t: "Biến chứng thuyên tắc phổi? Khuyết thuốc trong động mạch phổi → chống đông*" }
          thay:
            - "Thuốc cản quang độc thận, tránh khi tổn thương thận cấp"
  - title: "3. Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Hồng cầu, phết máu"
        cells:
          y:
            - { cls: pb, t: "Vi mạch huyết khối? Thiếu máu, mảnh vỡ hồng cầu, kèm giảm tiểu cầu → nghĩ HUS/TTP" }
            - { cls: nn, t: "Bệnh màng do ung thư? Thiếu máu không rõ nguyên nhân → tìm ung thư" }
            - { cls: md, t: "Thiếu máu do bệnh thận mạn? Hb < 12 g/dL (nữ), < 13 g/dL (nam) → đánh giá biến chứng" }
            - { cls: td, t: "Xuất huyết hoặc tán huyết tiến triển? Hb giảm dần so với nền → khám lại, tìm nơi mất máu*" }
          thay:
            - "Phải loại nguyên nhân thiếu máu ngoài thận"
      - name: "Bạch cầu"
        cells:
          y:
            - { cls: pb, t: "Viêm thận kẽ cấp? Bạch cầu ái toan tăng sau dùng thuốc → nghiêng khỏi bệnh cầu thận" }
            - { cls: td, t: "Độc tính hoặc nhiễm khuẩn khi ức chế miễn dịch? Bạch cầu giảm hay tăng so với nền → tìm ổ nhiễm, chỉnh thuốc*" }
          thay: "chưa nêu"
      - name: "Tiểu cầu"
        cells:
          y:
            - { cls: pb, t: "Giảm tiểu cầu đi cùng tổn thương thận? Kèm tán huyết → HUS/TTP; kèm ban da, đau khớp → lupus" }
            - { cls: md, t: "An toàn để sinh thiết, chống đông? Tiểu cầu giảm → cân nhắc lại*" }
          thay:
            - "Urê huyết cao giảm chức năng tiểu cầu, số lượng không phản ánh"
  - title: "4. Đánh giá chức năng gan"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Albumin, protid máu"
        cells:
          y:
            - { cls: cd, t: "Đủ hội chứng thận hư? Albumin < 30 g/L cùng protein niệu ≥ 3,5 g/24 giờ → xác định; protid < 60 g/L hỗ trợ" }
            - { cls: pb, t: "Thận hư hay viêm thận? Albumin thấp rõ → thận hư; bình thường hoặc giảm nhẹ → viêm thận" }
            - { cls: md, t: "Nguy cơ thuyên tắc? Albumin < 20 g/L → đánh giá huyết khối, xét dự phòng*" }
            - { cls: td, t: "Đáp ứng? Albumin tăng dần qua các lần đo → cải thiện" }
          thay:
            - "Bình thường không loại trừ protein niệu ngưỡng thận hư"
      - name: "AST, ALT"
        cells:
          y:
            - { cls: nn, t: "Bệnh gan do virus đi kèm? Men tăng (HBV thường 100-200 IU/L) → làm huyết thanh viêm gan" }
            - { cls: td, t: "Viêm gan bùng phát khi ức chế miễn dịch? Men tăng so với nền → đo HBV DNA, rà thuốc*" }
          thay:
            - "Men gan bình thường không loại trừ bệnh thận do HBV"
  - title: "5. Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Tổng phân tích nước tiểu"
        cells:
          y:
            - { cls: cd, t: "Gợi ý bệnh cầu thận? Protein và máu dương tính → soi cặn lắng, định lượng protein" }
            - { cls: pb, t: "Máu dương tính có phải hồng cầu? Soi không thấy hồng cầu → hemoglobin hoặc myoglobin niệu" }
          thay:
            - "Que nhúng có thể âm tính với chuỗi nhẹ: định lượng bằng phương pháp khác"
            - "Xét nghiệm trong 2 giờ hoặc giữ lạnh"
      - name: "Soi cặn lắng"
        cells:
          y:
            - { cls: cd, t: "Nguồn gốc cầu thận? Trụ hồng cầu, acanthocyte > 5% → xác định, làm tiếp tìm nguyên nhân" }
            - { cls: pb, t: "Cầu thận, ống thận hay đường niệu? Trụ hạt nâu bùn → hoại tử ống thận; hồng cầu đồng dạng, không trụ → đường niệu" }
            - { cls: td, t: "Đáp ứng hay bùng phát? Cặn sạch dần → cải thiện; hoạt động trở lại → đánh giá lại điều trị" }
          thay:
            - "Cặn sạch không loại trừ (đa số bệnh thận do HBV có cặn sạch)"
            - "Hồng cầu, trụ tan trong nước tiểu kiềm loãng hoặc để lâu"
      - name: "Protein, albumin niệu"
        cells:
          y:
            - { cls: cd, t: "Ngưỡng thận hư? ≥ 3,5 g/24 giờ hoặc protein/creatinin ≥ 3.000 mg/g → xét đủ tiêu chuẩn thận hư" }
            - { cls: lt, t: "Loại hội chứng thận hư? Mẫu thu đúng, chưa điều trị, < 3,5 g/24 giờ → chưa đủ tiêu chuẩn" }
            - { cls: pb, t: "Loại tiểu đạm? < 2 g/ngày, protein phân tử nhỏ → ống thận; hết khi nằm → tư thế" }
            - { cls: md, t: "Nguy cơ suy thận? > 5 g/ngày tăng rõ; IgA > 1 g/24 giờ kéo dài tiên lượng xấu → phân tầng" }
            - { cls: td, t: "Đáp ứng? Giảm dần, mục tiêu ở bệnh thận mạn < 0,5 g/24 giờ; tăng lại → nghĩ tái phát" }
          thay:
            - "Mẫu 24 giờ bắt đầu và kết thúc khi bàng quang trống"
            - "Thay thế: tỉ lệ protein/creatinin một mẫu"
            - "Bệnh thận đái tháo đường có thể không có albumin niệu"
      - name: "Creatinin, eGFR"
        cells:
          y:
            - { cls: cd, t: "Tổn thương thận cấp? Tăng ≥ 0,3 mg/dL trong 48 giờ hoặc ≥ 1,5 lần trong 7 ngày → xác định" }
            - { cls: pb, t: "Cấp hay mạn? eGFR < 60 kéo dài > 3 tháng → mạn; tăng mới so với nền → cấp" }
            - { cls: md, t: "Giai đoạn nào? eGFR xếp G1-G5 → tiên lượng, tần suất theo dõi" }
            - { cls: td, t: "Tiến triển nhanh? Tăng dần trong vài ngày đến vài tuần kèm cặn hoạt động → khẩn, hội chẩn sinh thiết" }
          thay:
            - "Cystatin C, NGAL chưa dùng thường quy trong tổn thương thận cấp"
      - name: "Urea, BUN"
        cells:
          y:
            - { cls: pb, t: "Trước thận hay ống thận? BUN/creatinin > 20 → trước thận; 10-15 → hoại tử ống thận" }
            - { cls: md, t: "Urê huyết cao nặng? BUN > 100 mg/dL → hội chẩn thay thế thận" }
          thay:
            - "BUN tăng không tương xứng khi xuất huyết tiêu hóa, tăng dị hóa đạm"
      - name: "FENa, natri niệu, tỉ trọng"
        cells:
          y:
            - { cls: pb, t: "Trước thận hay hoại tử ống thận? FENa < 1%, natri niệu < 20 mmol/L → trước thận; FENa > 2%, natri niệu > 40 mmol/L → hoại tử ống thận" }
          thay:
            - "Lợi tiểu làm FENa > 1% dù trước thận; dùng FE urea < 35%"
            - "FENa < 1% vẫn gặp trong hoại tử ống thận do cản quang, ly giải cơ"
      - name: "Điện giải, calci, phospho"
        cells:
          y:
            - { cls: md, t: "Biến chứng điện giải, khoáng xương? Kali tăng, phospho tăng, calci giảm → xử trí theo mức độ" }
            - { cls: td, t: "An toàn khi dùng lợi tiểu, ức chế men chuyển? Kali, natri lệch dần → chỉnh thuốc" }
          thay: "chưa nêu"
  - title: "6. Xét nghiệm"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "C3, C4, CH50"
        cells:
          y:
            - { cls: pb, t: "Kiểu bổ thể nào? C3, C4 giảm → lupus, cryoglobulin, tăng sinh màng type I; chỉ C3 giảm → hậu nhiễm, HUS, lắng đọng đặc" }
            - { cls: td, t: "Lupus bùng phát? Bổ thể giảm so với trước → đánh giá lại" }
          thay:
            - "Thường bình thường trong bệnh màng nguyên phát, xơ chai khu trú"
            - "Giảm cả trong bệnh gan, suy dinh dưỡng, thuyên tắc do xơ vữa"
      - name: "ANA, anti-dsDNA"
        cells:
          y:
            - { cls: nn, t: "Nguyên nhân lupus? Dương tính kèm protein niệu > 0,5 g/24 giờ hoặc cặn hoạt động → nghĩ viêm thận lupus" }
            - { cls: td, t: "Lupus bùng phát? Anti-dsDNA tăng so với trước → đánh giá lại" }
          thay:
            - "Đối chiếu tiêu chuẩn phân loại lupus, không dựa đơn độc"
      - name: "ANCA"
        cells:
          y:
            - { cls: nn, t: "Viêm mạch mạch nhỏ? ANCA cao, bệnh cảnh phù hợp, cấy máu âm tính → nghĩ viêm mạch" }
          thay:
            - "Có thể dương tính trong Goodpasture, viêm nội tâm mạc"
      - name: "Kháng màng đáy"
        cells:
          y:
            - { cls: cd, t: "Bệnh kháng màng đáy? Hiệu giá cao, ho ra máu, tiến triển nhanh → chẩn đoán, có thể không cần sinh thiết" }
          thay: "chưa nêu"
      - name: "ASO"
        cells:
          y:
            - { cls: nn, t: "Mới nhiễm liên cầu? ASO tăng, C3 giảm, bệnh cảnh điển hình → hậu nhiễm liên cầu" }
          thay: "chưa nêu"
      - name: "IgA huyết thanh"
        cells:
          y:
            - { cls: pb, t: "Bệnh thận IgA hay hậu nhiễm? IgA tăng, C3 bình thường → nghiêng IgA, xét sinh thiết" }
          thay:
            - "Chỉ tăng ở khoảng 30%, không phản ánh hoạt động"
      - name: "Cryoglobulin, yếu tố thấp"
        cells:
          y:
            - { cls: nn, t: "Do cryoglobulin? Dương tính, ban xuất huyết, bổ thể giảm → tìm bệnh nền" }
          thay: "chưa nêu"
      - name: "Điện di miễn dịch, chuỗi nhẹ"
        cells:
          y:
            - { cls: nn, t: "Protein đơn dòng? Chuỗi nhẹ hoặc nặng đơn dòng → thoái biến dạng bột, đa u tủy, lắng đọng chuỗi nhẹ" }
          thay: "chưa nêu"
      - name: "Anti-PLA2R"
        cells:
          y:
            - { cls: cd, t: "Bệnh cầu thận màng? Dương tính, chức năng thận bình thường → có thể không cần sinh thiết" }
            - { cls: td, t: "Đáp ứng miễn dịch? Hiệu giá giảm dần → phù hợp đang lui bệnh*" }
          thay: "chưa nêu"
      - name: "HBsAg, HBV DNA, anti-HCV, anti-HIV"
        cells:
          y:
            - { cls: nn, t: "Do virus? Dương tính kèm sang thương phù hợp → nghĩ bệnh cầu thận liên quan virus" }
            - { cls: td, t: "Virus tái hoạt khi ức chế miễn dịch? HBV DNA tăng → thêm hoặc chỉnh kháng virus*" }
          thay:
            - "HBsAg dương tính chưa chứng minh tổn thương thận do HBV; sinh thiết là tiêu chuẩn vàng"
      - name: "Cấy máu"
        cells:
          y:
            - { cls: nn, t: "Do nhiễm khuẩn? Vi khuẩn trong máu, âm thổi tim → tìm viêm nội tâm mạc, điều trị nhiễm" }
          thay: "chưa nêu"
      - name: "Đường huyết, HbA1c"
        cells:
          y:
            - { cls: nn, t: "Đái tháo đường giải thích được không? Bệnh lâu, tiểu đạm không tiểu máu → nghĩ bệnh thận đái tháo đường" }
            - { cls: td, t: "Tăng đường huyết do corticosteroid? Đường huyết tăng so với nền → điều trị*" }
          thay:
            - "Đái tháo đường không loại trừ bệnh cầu thận khác (10-15%)"
      - name: "Soi đáy mắt"
        cells:
          y:
            - { cls: pb, t: "Đái tháo đường hay bệnh khác? Không có bệnh võng mạc mà thận hư hoặc suy thận → nghĩ bệnh khác, sinh thiết" }
          thay: "chưa nêu"
      - name: "Bilan lipid, trụ mỡ"
        cells:
          y:
            - { cls: cd, t: "Hỗ trợ thận hư? Cholesterol, triglycerid tăng, trụ mỡ → củng cố chẩn đoán" }
            - { cls: md, t: "Nguy cơ tim mạch? LDL cao kéo dài → điều trị hạ lipid" }
          thay: "chưa nêu"
      - name: "LDH"
        cells:
          y:
            - { cls: pb, t: "Tán huyết vi mạch? LDH tăng, mảnh vỡ hồng cầu, giảm tiểu cầu → HUS/TTP" }
          thay: "chưa nêu"
      - name: "Đông máu"
        cells:
          y:
            - { cls: md, t: "An toàn để sinh thiết, chống đông? Rối loạn đông máu → chỉnh trước*" }
          thay:
            - "Nồng độ protein đông máu không tiên lượng huyết khối; dựa vào albumin"
      - name: "Khí máu"
        cells:
          y:
            - { cls: md, t: "Toan chuyển hóa? HCO3 < 16 mEq/L → bù bicarbonat; không đáp ứng → xét lọc máu" }
          thay: "chưa nêu"
      - name: "Điện tâm đồ"
        cells:
          y:
            - { cls: md, t: "Tim bị ảnh hưởng? Biến đổi do tăng kali → ổn định màng cơ tim ngay; phì đại thất trái → tổn thương cơ quan đích" }
          thay: "chưa nêu"
      - name: "Phân tích gen"
        cells:
          y:
            - { cls: nn, t: "Bệnh di truyền? Tiền sử gia đình, giảm thính lực → xác định Alport hoặc bệnh di truyền khác" }
          thay:
            - "Thực hiện khi điều kiện cho phép"
```

### Ghi chú

- `lt` chỉ gán hai chỗ: siêu âm loại tắc nghẽn và protein niệu loại hội chứng thận hư, đều kèm điều kiện. Kết quả âm tính khác chỉ làm bệnh ít khả năng hơn nên không gán.
- Tôi cũng bỏ hai ý ngoài tài liệu từng đặt ở cột «Giới hạn và thay thế» (calci và soi đáy mắt). Skill yêu cầu cột này chỉ lấy từ tài liệu.
- Phần nhận bệnh trước đó chưa khớp bản skill mới: cột thứ ba phải là «Nghĩ đến», và nhóm cận lâm sàng phải theo Bảng 5 này. Bạn muốn thì tôi sửa luôn.

## Nhận bệnh và theo dõi tiếp

Nếu là ca thật, hãy xóa họ tên, số hồ sơ và địa chỉ trước khi gửi.

### A. Rà soát chẩn đoán chuyển đến

1. Có đúng nguồn gốc cầu thận không? → Bảng 1A.
2. Có đe dọa tính mạng không? → Bảng 1B.
3. Đang là thể lâm sàng nào lúc này? → Bảng 2.
4. Diễn tiến, giai đoạn thận, biến chứng? → Bảng 4A, bước 2 và 4.
5. Bệnh nguyên đã đủ căn cứ, đã loại trừ thứ phát chưa? → Bảng 4B và Bảng 5.
6. Còn chẩn đoán nào có thể nhầm? → Bảng 3.
7. Bệnh đồng mắc, yếu tố thúc đẩy? → Bảng 4A, bước 6 và 7.

Mốc thời gian tính từ lúc khởi phát và lúc bắt đầu điều trị, không tính từ lúc nhận.

### B. Rà soát bất thường khi nhận bệnh

```matrix
title: "Nhận bệnh, Bảng 1: đáp ứng, thuyên giảm, biến chứng"
layout: { head: 92, min: 640 }
sections:
  - title: "Lâm sàng"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Sinh hiệu, nước tiểu"
        cells:
          do:
            - { t: "Huyết áp về mục tiêu, nước tiểu tăng, cân giảm dần" }
          bat:
            - { t: "Vô niệu, thiểu niệu, huyết áp rất cao hoặc tụt" }
            - { t: "Sốt, mạch nhanh" }
          bc:
            - { t: "Bệnh: tổn thương thận cấp, nhiễm khuẩn" }
            - { t: "Điều trị: giảm thể tích do lợi tiểu" }
      - name: "Triệu chứng chính"
        cells:
          do:
            - { t: "Giảm phù, hết tiểu máu đại thể, bớt mệt" }
          bat:
            - { t: "Khó thở, ho ra máu, đau ngực" }
            - { t: "Đau hông lưng, tiểu máu mới, đau bụng" }
          bc:
            - { t: "Bệnh: thuyên tắc, hội chứng phổi thận, viêm phúc mạc" }
            - { t: "Điều trị: xuất huyết do chống đông*" }
      - name: "Dấu khám"
        cells:
          do:
            - { t: "Hết phù, hết dịch các màng" }
          bat:
            - { t: "Một chân sưng đau" }
            - { t: "Da đỏ nóng đau, cổ chướng ấn đau" }
            - { t: "Tiếng cọ màng ngoài tim, lơ mơ" }
          bc:
            - { t: "Bệnh: huyết khối, viêm mô tế bào, urê huyết cao" }
            - { t: "Điều trị: Cushing, loét, yếu cơ do corticosteroid*" }
      - name: "Ống thông, dẫn lưu"
        cells:
          do:
            - { t: "Đã rút được khi hết chỉ định" }
          bat:
            - { t: "Sốt, chân ống đỏ, nước tiểu đục, tắc ống" }
          bc:
            - { t: "Điều trị: nhiễm khuẩn, chảy máu do ống thông lọc máu hoặc thông tiểu" }
      - name: "Hô hấp, cơ quan khác"
        cells:
          do:
            - { t: "Giảm nhu cầu oxy; ban, đau khớp lui" }
          bat:
            - { t: "SpO2 giảm, ran phổi, co giật, ban mới" }
          bc:
            - { t: "Bệnh: phù phổi, xuất huyết phế nang, lupus hoặc viêm mạch hoạt động" }
            - { t: "Điều trị: nhiễm khuẩn cơ hội*" }
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Ba dòng máu"
        cells:
          do:
            - { t: "Ổn định hoặc hồi phục so với nền" }
          bat:
            - { t: "Hb tụt nhanh, giảm bạch cầu, giảm tiểu cầu" }
          bc:
            - { t: "Bệnh: xuất huyết phế nang, vi mạch huyết khối, lupus hoạt động" }
            - { t: "Điều trị: suy tủy do ức chế miễn dịch*" }
  - title: "Đánh giá chức năng gan"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Albumin, men gan"
        cells:
          do:
            - { t: "Albumin tăng dần, men gan ổn định" }
          bat:
            - { t: "Men gan tăng nhanh" }
            - { t: "Albumin < 20 g/L" }
          bc:
            - { t: "Bệnh: nguy cơ huyết khối, HBV hoạt động" }
            - { t: "Điều trị: viêm gan bùng phát do ức chế miễn dịch, độc tính thuốc*" }
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Creatinin, điện giải"
        cells:
          do:
            - { t: "Creatinin giảm hoặc ổn định" }
          bat:
            - { t: "Kali tăng, toan nặng" }
            - { t: "Creatinin tăng so với nền" }
          bc:
            - { t: "Bệnh: chuyển dạng liềm, thuyên tắc tĩnh mạch thận hai bên" }
            - { t: "Điều trị: lợi tiểu, ức chế men chuyển, NSAIDs, viêm thận kẽ do thuốc" }
      - name: "Nước tiểu"
        cells:
          do:
            - { t: "Protein niệu giảm, cặn lắng sạch dần" }
            - { t: "Thuyên giảm hoàn toàn: protein niệu < 0,3 g/ngày*" }
            - { t: "Thuyên giảm một phần: giảm ≥ 50% và < 3,5 g/ngày*" }
          bat:
            - { t: "Protein niệu tăng lại, trụ hồng cầu tái xuất hiện" }
          bc:
            - { t: "Bệnh: tái phát, bùng phát" }
            - { t: "Điều trị: giảm thuốc quá sớm*" }
  - title: "Hình ảnh học"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Phim, siêu âm đã có"
        cells:
          do:
            - { t: "Giảm dịch màng phổi, màng bụng" }
          bat:
            - { t: "Tổn thương phổi mới, huyết khối" }
            - { t: "Tụ máu quanh thận sau sinh thiết*" }
          bc:
            - { t: "Bệnh: thuyên tắc, xuất huyết phế nang" }
            - { t: "Điều trị: chảy máu sau thủ thuật, viêm phổi do ức chế miễn dịch*" }
  - title: "Xét nghiệm"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Miễn dịch, đường huyết, lipid"
        cells:
          do:
            - { t: "C3, C4 về dần; anti-dsDNA giảm" }
          bat:
            - { t: "Đường huyết rất cao" }
            - { t: "C3 giảm kéo dài, anti-dsDNA tăng" }
          bc:
            - { t: "Bệnh: còn hoạt động, tăng lipid máu" }
            - { t: "Điều trị: tăng đường huyết do corticosteroid*" }
```

### C. Không đỡ và rà phác đồ

```matrix
title: "Nhận bệnh, Bảng 2: không đỡ và rà phác đồ"
layout: { head: 92, min: 600 }
sections:
  - title: "1. Vì sao không đỡ"
    columns:
      - { id: goi-y, label: "Gợi ý" }
      - { id: lam, label: "Việc cần làm" }
    rows:
      - name: "Sai hoặc thiếu chẩn đoán"
        cells:
          goi-y:
            - { t: "«Sang thương tối thiểu» không đáp ứng corticosteroid" }
            - { t: "Diễn tiến không khớp bệnh nguyên đã ghi" }
          lam:
            - { t: "Đọc lại mẫu sinh thiết, xem đủ độ sâu chưa" }
            - { t: "Quay lại Bảng 3, xét sinh thiết lại*" }
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          goi-y:
            - { t: "Nhiễm trùng, HBV, HCV, thuốc, ung thư, lupus còn hoạt động" }
          lam:
            - { t: "Xử trí nguyên nhân; ngưng thuốc nghi ngờ" }
            - { t: "Theo dõi theo Bảng 5, các mục theo dõi" }
      - name: "Biến chứng mới"
        cells:
          goi-y:
            - { t: "Creatinin tăng: trước thận, hoại tử ống thận, liềm, huyết khối, thuốc, viêm thận kẽ" }
          lam:
            - { t: "Phân loại trước thận, tại thận, sau thận rồi xử trí" }
            - { t: "Phù trong thận: có thể đáp ứng lợi tiểu kèm albumin" }
      - name: "Điều trị chưa đủ"
        cells:
          goi-y:
            - { t: "Chưa đủ liều, đủ thời gian, bỏ thuốc, ăn mặn" }
          lam:
            - { t: "Đối chiếu toa, ngày bắt đầu, tuân thủ" }
            - { t: "Hội chẩn chuyên khoa thận trước khi đổi ức chế miễn dịch*" }
  - title: "2. Rà phác đồ"
    columns:
      - { id: kiem, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          kiem:
            - { t: "Đã điều trị bệnh nền, nhiễm trùng, virus chưa" }
          sua:
            - { t: "HBsAg dương tính đang dùng corticosteroid không kháng virus → thêm kháng virus, xem lại chỉ định*" }
      - name: "Thuốc chính"
        cells:
          kiem:
            - { t: "Ức chế miễn dịch: chỉ định, ngày bắt đầu, đáp ứng" }
            - { t: "Ức chế men chuyển hoặc ức chế thụ thể" }
          sua:
            - { t: "Nhiễm khuẩn nặng → điều trị nhiễm, hội chẩn chỉnh ức chế miễn dịch*" }
            - { t: "Huyết áp, protein niệu chưa đạt, dung nạp được → tăng dần mỗi 2-4 tuần" }
            - { t: "Kali tăng hoặc creatinin tăng đáng kể → giảm hoặc ngưng, xử trí kali" }
      - name: "Dịch, hỗ trợ cơ quan"
        cells:
          kiem:
            - { t: "Cân, dịch vào ra, muối, lợi tiểu, dinh dưỡng" }
          sua:
            - { t: "Còn quá tải → hạn chế natri, chỉnh lợi tiểu quai" }
            - { t: "Tụt huyết áp tư thế, creatinin tăng → giảm lợi tiểu, đánh giá thể tích" }
            - { t: "Quá tải, kali, toan không đáp ứng → lọc máu" }
      - name: "Thuốc nền, tương tác"
        cells:
          kiem:
            - { t: "Thuốc độc thận, liều theo eGFR, hạ lipid, chống đông" }
          sua:
            - { t: "Đang dùng NSAIDs → ngưng" }
            - { t: "Đang dùng clofibrate khi thận hư → ngưng do nguy cơ bệnh cơ" }
            - { t: "Albumin < 20 g/L chưa xét chống đông → cân nhắc theo nguy cơ chảy máu*" }
            - { t: "Đái tháo đường type 2 chưa dùng ức chế SGLT2 → xem xét thêm" }
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          kiem:
            - { t: "Sinh thiết, kết quả miễn dịch huỳnh quang và hiển vi điện tử, đường lọc máu" }
          sua:
            - { t: "Đủ chỉ định mà chưa sinh thiết → lên lịch" }
            - { t: "Kết quả mới khác chẩn đoán → đổi chẩn đoán và phác đồ" }
      - name: "Mốc, người quyết định"
        cells:
          kiem:
            - { t: "Mốc đánh giá đáp ứng, bác sĩ thận chịu trách nhiệm, tiêm ngừa, tái khám" }
          sua:
            - { t: "Không có mốc hoặc người quyết định → ghi rõ trước khi bàn giao" }
```

### Ghi chú

**Nguồn**

- Chẩn đoán: Bài 14, 16, 17.
- Điều trị: Bài 21 (bệnh thận mạn), Bài 22 (tổn thương thận cấp), Bài 25 (lấy mẫu nước tiểu).
- Hai giáo trình tôi vừa tra không thấy bài riêng về điều trị bệnh cầu thận. Vì vậy phần ức chế miễn dịch, thuyên giảm và chống đông phần lớn mang dấu `*`.

**Điểm cần đối chiếu**

- FENa của hoại tử ống thận cấp: Bảng 17.3 ghi > 1%, Bảng 17.4 và 22.4 ghi > 2%. Tôi chọn > 2%.
- Tỉ trọng nước tiểu: Bảng 17.4 dùng > 1,018 và < 1,010, còn Bảng 22.4 dùng mốc 1,020. Tôi chọn Bảng 17.4.
- Mục tiêu huyết áp ở Bài 21 (≤ 125/75 hoặc ≤ 140/90) đã cũ. KDIGO 2021 đề nghị huyết áp tâm thu < 120 mmHg khi dung nạp được*.

**Cần kiểm chứng:** mọi mục có `*`, nhất là tiêu chuẩn thuyên giảm và ngưỡng chống đông.

**Bước tiếp theo:** gửi giấy chuyển viện hoặc y lệnh (đã ẩn danh) để tôi áp khung này vào ca cụ thể.
