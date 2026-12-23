## Hướng dẫn tiếp cận các triệu chứng trên BN có nền THA

Theo tôi, nên **bắt đầu từ triệu chứng, chưa bắt đầu từ huyết áp**. Cứ lập chẩn đoán phân biệt cho đau ngực hay khó thở như bình thường, rồi với mỗi nguyên nhân mới hỏi nó liên quan thế nào với tăng huyết áp. Làm ngược lại rất dễ quy mọi thứ cho "tại huyết áp".

```matrix
title: "Triệu chứng trên nền tăng huyết áp"
cellStyle: fill
legend: [a, c, n]
courseLabels: { a: "Cấp", c: "Mạn", n: "Sách chưa nêu cấp hay mạn" }
note: "Dấu * = bệnh hoặc ý không có trong hai giáo trình. THA = tăng huyết áp. Việc xếp vào từng cột quan hệ là suy luận để tiếp cận."
layout: { head: 92, min: 1200 }
tabs:
  - label: "Đau ngực"
    default: true
    columns:
      - { id: q1, label: "1. Làm HA tăng" }
      - { id: q2, label: "2. Biến chứng THA" }
      - { id: q3, label: "3. Vòng xoắn" }
      - { id: q4, label: "4. Cùng nền nguy cơ" }
      - { id: q5, label: "5. Liên quan thuốc" }
      - { id: q6, label: "6. Không liên quan" }
    rows:
      - name: "Nguyên nhân"
        cells:
          q1: [ { c: n, t: "Rối loạn hoảng sợ" }, { c: n, t: "Đau do mọi nguyên nhân*" } ]
          q2: [ { c: a, t: "Bóc tách động mạch chủ" }, { c: n, t: "Thiếu máu cơ tim do phì đại thất trái*" } ]
          q3: [ { c: a, t: "Hội chứng mạch vành cấp" }, { c: a, t: "Phù phổi cấp" } ]
          q4: [ { c: c, t: "Hội chứng mạch vành mạn" }, { c: a, t: "Hội chứng mạch vành cấp" } ]
          q5: [ { c: n, t: "Đau thắt ngực do thuốc giãn mạch tác dụng ngắn*" }, { c: a, t: "Thiếu máu cơ tim do cocain hoặc ngưng chẹn beta*" }, { c: n, t: "Loét dạ dày do NSAID*" } ]
          q6: [ { c: a, t: "Viêm màng ngoài tim cấp" }, { c: a, t: "Thuyên tắc phổi" }, { c: a, t: "Tràn khí màng phổi" }, { c: a, t: "Viêm phổi, màng phổi" }, { c: n, t: "Trào ngược dạ dày thực quản" }, { c: n, t: "Viêm sụn sườn, Herpes zoster" } ]
      - name: "Gợi ý lâm sàng"
        cells:
          q1: [ "HA trước đó ổn, giảm khi hết đau hoặc lo*" ]
          q2: [ "Đau xé, đỉnh ngay, lan sau lưng; mất mạch", "Đau khi gắng sức, THA lâu năm*" ]
          q3: [ "Đau, khó thở, HA cùng tăng dần*" ]
          q4: [ "Đè ép sau xương ức, lan hàm, tay", "Hút thuốc, đái tháo đường, rối loạn lipid" ]
          q5: [ "Liên hệ thời điểm dùng hoặc ngưng thuốc*" ]
          q6: [ "Theo tư thế, hô hấp, bữa ăn, ấn đau, bóng nước" ]
      - name: "Cận lâm sàng"
        cells:
          q1: [ "Tìm nguyên nhân đau; loại trừ tổn thương cơ quan đích*" ]
          q2: [ "CT động mạch chủ", "ECG, siêu âm tim" ]
          q3: [ "ECG, troponin lặp lại; X quang ngực, siêu âm tim" ]
          q4: [ "ECG, troponin; chụp CT hoặc chụp mạch vành" ]
          q5: [ "ECG, troponin; nội soi nếu nghi tiêu hóa*" ]
          q6: [ "X quang ngực, D-dimer hoặc CT, nội soi theo nghi ngờ" ]
  - label: "Khó thở"
    columns:
      - { id: q1, label: "1. Làm HA tăng" }
      - { id: q2, label: "2. Biến chứng THA" }
      - { id: q3, label: "3. Vòng xoắn" }
      - { id: q4, label: "4. Cùng nền nguy cơ" }
      - { id: q5, label: "5. Liên quan thuốc" }
      - { id: q6, label: "6. Không liên quan" }
    rows:
      - name: "Nguyên nhân"
        cells:
          q1: [ { c: a, t: "Đợt kịch phát hen" }, { c: a, t: "Đợt cấp COPD" }, { c: n, t: "Khó thở do tâm lý" } ]
          q2: [ { c: c, t: "Suy tim mạn do THA" }, { c: a, t: "Đợt mất bù cấp suy tim" } ]
          q3: [ { c: a, t: "Phù phổi cấp do THA" } ]
          q4: [ { c: a, t: "Hội chứng mạch vành cấp" }, { c: n, t: "Rung nhĩ" }, { c: n, t: "Suy mòn thể lực" } ]
          q5: [ { c: n, t: "Co thắt phế quản do chẹn beta*" }, { c: a, t: "Phù mạch do ức chế men chuyển*" }, { c: a, t: "Suy tim nặng lên do NSAID hoặc bỏ thuốc*" } ]
          q6: [ { c: a, t: "Viêm phổi" }, { c: a, t: "Thuyên tắc phổi" }, { c: a, t: "Tràn khí màng phổi" }, { c: a, t: "Phản vệ, dị vật đường thở" }, { c: n, t: "Thiếu máu" }, { c: c, t: "Bệnh phổi mô kẽ" } ]
      - name: "Gợi ý lâm sàng"
        cells:
          q1: [ "Khò khè, tiền căn hen hoặc COPD; HA giảm khi đỡ khó thở*" ]
          q2: [ "Khó thở khi nằm, kịch phát về đêm, T3, phù" ]
          q3: [ "Khó thở dữ dội, ho bọt hồng, ran hai phổi, HA cao" ]
          q4: [ "Khó thở có thể thay cho đau ngực ở người lớn tuổi" ]
          q5: [ "Xuất hiện sau đổi thuốc; hỏi sự tuân trị" ]
          q6: [ "Sốt, đau kiểu màng phổi, đột ngột, da niêm nhạt" ]
      - name: "Cận lâm sàng"
        cells:
          q1: [ "SpO2, khí máu, hô hấp ký khi ổn" ]
          q2: [ "BNP hoặc NT-proBNP, siêu âm tim" ]
          q3: [ "X quang ngực, ECG, troponin, khí máu" ]
          q4: [ "ECG, troponin lặp lại" ]
          q5: [ "Đối chiếu toa thuốc*; NT-proBNP, creatinin" ]
          q6: [ "X quang ngực, công thức máu, D-dimer hoặc CT" ]
  - label: "Đau đầu, chóng mặt"
    columns:
      - { id: q1, label: "1. Làm HA tăng" }
      - { id: q2, label: "2. Biến chứng THA" }
      - { id: q3, label: "3. Vòng xoắn" }
      - { id: q4, label: "4. Cùng nền nguy cơ" }
      - { id: q5, label: "5. Liên quan thuốc" }
      - { id: q6, label: "6. Không liên quan" }
    rows:
      - name: "Nguyên nhân"
        cells:
          q1: [ { c: a, t: "Cơn u tủy thượng thận" }, { c: n, t: "Đau, lo âu*" } ]
          q2: [ { c: a, t: "Bệnh não do THA" }, { c: n, t: "Đau đầu do THA nặng" } ]
          q3: [ { c: a, t: "Xuất huyết não" } ]
          q4: [ { c: a, t: "Nhồi máu não, cơn thoáng thiếu máu não" }, { c: n, t: "Ngưng thở khi ngủ" } ]
          q5: [ { c: n, t: "Hạ HA tư thế do thuốc" }, { c: n, t: "Đau đầu do thuốc giãn mạch*" } ]
          q6: [ { c: a, t: "Viêm màng não" }, { c: n, t: "Đau đầu căng cơ, migraine*" }, { c: n, t: "Chóng mặt tiền đình*" }, { c: n, t: "Thiếu máu" } ]
      - name: "Gợi ý lâm sàng"
        cells:
          q1: [ "Cơn kịch phát, hồi hộp, vã mồ hôi, da tái" ]
          q2: [ "HA rất cao, đau đầu vùng chẩm, lơ mơ, co giật" ]
          q3: [ "Khởi phát đột ngột, dấu thần kinh định vị" ]
          q4: [ "Yếu liệt, nói khó; ngáy, ngủ gật ban ngày" ]
          q5: [ "Chóng mặt khi đứng dậy, sau uống thuốc" ]
          q6: [ "Sốt, cổ gượng; liên quan xoay đầu*" ]
      - name: "Cận lâm sàng"
        cells:
          q1: [ "Metanephrine máu hoặc nước tiểu" ]
          q2: [ "Soi đáy mắt, MRI não; loại trừ đột quỵ*" ]
          q3: [ "CT hoặc MRI não khẩn" ]
          q4: [ "CT, MRI não; siêu âm động mạch cảnh; đa ký giấc ngủ" ]
          q5: [ "Đo HA nằm và đứng; điện giải" ]
          q6: [ "Dịch não tủy, công thức máu theo nghi ngờ" ]
  - label: "Yếu liệt, rối loạn tri giác"
    columns:
      - { id: q1, label: "1. Làm HA tăng" }
      - { id: q2, label: "2. Biến chứng THA" }
      - { id: q3, label: "3. Vòng xoắn" }
      - { id: q4, label: "4. Cùng nền nguy cơ" }
      - { id: q5, label: "5. Liên quan thuốc" }
      - { id: q6, label: "6. Không liên quan" }
    rows:
      - name: "Nguyên nhân"
        cells:
          q1: [ { c: a, t: "Thiếu oxy, ứ CO2*" }, { c: a, t: "Kích thích do bí tiểu hoặc đau*" } ]
          q2: [ { c: a, t: "Bệnh não do THA" }, { c: n, t: "Sa sút trí tuệ" } ]
          q3: [ { c: a, t: "Xuất huyết não" }, { c: a, t: "Nhồi máu não" } ]
          q4: [ { c: a, t: "Cơn thoáng thiếu máu não" }, { c: a, t: "Nhồi máu não do xơ vữa" } ]
          q5: [ { c: n, t: "Hạ natri do lợi tiểu*" }, { c: a, t: "Xuất huyết não khi dùng kháng đông*" } ]
          q6: [ { c: a, t: "Hạ đường huyết" }, { c: a, t: "Nhiễm khuẩn huyết, viêm não màng não" }, { c: a, t: "Ngộ độc" }, { c: n, t: "U não" } ]
      - name: "Gợi ý lâm sàng"
        cells:
          q1: [ "Khó thở, xanh tím, cầu bàng quang" ]
          q2: [ "Lơ mơ, co giật; hiếm có dấu định vị" ]
          q3: [ "Dấu thần kinh định vị đột ngột" ]
          q4: [ "Triệu chứng thoáng qua, nhiều yếu tố nguy cơ" ]
          q5: [ "Người lớn tuổi, mới đổi thuốc*" ]
          q6: [ "Sốt, dùng thuốc hạ đường huyết, tiếp xúc độc chất" ]
      - name: "Cận lâm sàng"
        cells:
          q1: [ "Khí máu, siêu âm bàng quang*" ]
          q2: [ "MRI não, soi đáy mắt" ]
          q3: [ "CT hoặc MRI não khẩn" ]
          q4: [ "MRI não, siêu âm động mạch cảnh" ]
          q5: [ "Điện giải, đông máu, CT não*" ]
          q6: [ "Đường huyết mao mạch trước tiên*, cấy máu, dịch não tủy" ]
  - label: "Nhìn mờ"
    columns:
      - { id: q1, label: "1. Làm HA tăng" }
      - { id: q2, label: "2. Biến chứng THA" }
      - { id: q3, label: "3. Vòng xoắn" }
      - { id: q4, label: "4. Cùng nền nguy cơ" }
      - { id: q5, label: "5. Liên quan thuốc" }
      - { id: q6, label: "6. Không liên quan" }
    rows:
      - name: "Nguyên nhân"
        cells:
          q1: [ { c: a, t: "Glôcôm cấp*" } ]
          q2: [ { c: a, t: "Xuất huyết võng mạc, phù gai thị" }, { c: c, t: "Bệnh võng mạc do THA mạn" } ]
          q3: [ { c: a, t: "THA ác tính" } ]
          q4: [ { c: c, t: "Bệnh võng mạc đái tháo đường" }, { c: a, t: "Đột quỵ, cơn thoáng mù" }, { c: a, t: "Tắc mạch võng mạc*" } ]
          q5: "chưa nêu"
          q6: [ { c: n, t: "Đục thủy tinh thể, tật khúc xạ*" }, { c: a, t: "Bong võng mạc*" } ]
      - name: "Gợi ý lâm sàng"
        cells:
          q1: [ "Đau mắt, đỏ mắt, buồn nôn*" ]
          q2: [ "HA rất cao, giảm thị lực" ]
          q3: [ "Nhìn mờ kèm bệnh não, suy tim, suy thận cấp" ]
          q4: [ "Mù thoáng qua, một bên; đái tháo đường lâu năm*" ]
          q5: [ "Rà soát thuốc đang dùng*" ]
          q6: [ "Tiến triển chậm hoặc chớp sáng, màn che*" ]
      - name: "Cận lâm sàng"
        cells:
          q1: [ "Đo nhãn áp*" ]
          q2: [ "Soi hoặc chụp đáy mắt" ]
          q3: [ "Đáy mắt, creatinin, công thức máu, đông máu" ]
          q4: [ "Đáy mắt, MRI não, siêu âm động mạch cảnh" ]
          q5: [ "Chưa có trong nguồn, cần bổ sung*" ]
          q6: [ "Khám chuyên khoa mắt*" ]
  - label: "Hồi hộp"
    columns:
      - { id: q1, label: "1. Làm HA tăng" }
      - { id: q2, label: "2. Biến chứng THA" }
      - { id: q3, label: "3. Vòng xoắn" }
      - { id: q4, label: "4. Cùng nền nguy cơ" }
      - { id: q5, label: "5. Liên quan thuốc" }
      - { id: q6, label: "6. Không liên quan" }
    rows:
      - name: "Nguyên nhân"
        cells:
          q1: [ { c: c, t: "Cường giáp" }, { c: a, t: "U tủy thượng thận" }, { c: a, t: "Cơn hoảng loạn" } ]
          q2: [ { c: n, t: "Rung nhĩ" }, { c: n, t: "Ngoại tâm thu thất, nhịp nhanh thất" } ]
          q3: [ { c: a, t: "Rung nhĩ đáp ứng thất nhanh kèm suy tim cấp*" } ]
          q4: [ { c: n, t: "Loạn nhịp do bệnh mạch vành" } ]
          q5: [ { c: n, t: "Loạn nhịp do hạ kali vì lợi tiểu" }, { c: a, t: "Nhịp nhanh dội khi ngưng chẹn beta*" }, { c: n, t: "Cà phê, rượu, theophylin, cocain" } ]
          q6: [ { c: n, t: "Thiếu máu" }, { c: a, t: "Sốt, giảm thể tích" }, { c: n, t: "Nhịp nhanh kịch phát trên thất" }, { c: n, t: "Hạ đường huyết" } ]
      - name: "Gợi ý lâm sàng"
        cells:
          q1: [ "Sụt cân, run tay; cơn vã mồ hôi, đau đầu" ]
          q2: [ "Mạch không đều, THA lâu năm" ]
          q3: [ "Hồi hộp, khó thở, HA dao động*" ]
          q4: [ "Đau ngực, tiền căn mạch vành" ]
          q5: [ "Chuột rút, yếu cơ; mới ngưng thuốc" ]
          q6: [ "Khởi phát, kết thúc đột ngột; chảy máu, sốt" ]
      - name: "Cận lâm sàng"
        cells:
          q1: [ "TSH, FT4; metanephrine" ]
          q2: [ "ECG, Holter, siêu âm tim" ]
          q3: [ "ECG, NT-proBNP, siêu âm tim" ]
          q4: [ "ECG, troponin" ]
          q5: [ "Điện giải, ECG" ]
          q6: [ "Công thức máu, đường huyết, ECG" ]
  - label: "Phù"
    columns:
      - { id: q1, label: "1. Làm HA tăng" }
      - { id: q2, label: "2. Biến chứng THA" }
      - { id: q3, label: "3. Vòng xoắn" }
      - { id: q4, label: "4. Cùng nền nguy cơ" }
      - { id: q5, label: "5. Liên quan thuốc" }
      - { id: q6, label: "6. Không liên quan" }
    rows:
      - name: "Nguyên nhân"
        cells:
          q1: [ { c: a, t: "Viêm cầu thận cấp" }, { c: n, t: "Hội chứng thận hư không thuần túy" } ]
          q2: [ { c: c, t: "Suy tim do THA" }, { c: c, t: "Bệnh thận mạn do THA" } ]
          q3: [ { c: c, t: "Bệnh thận mạn ứ muối nước" } ]
          q4: [ { c: c, t: "Bệnh thận đái tháo đường" }, { c: n, t: "Ngưng thở khi ngủ, béo phì*" } ]
          q5: [ { c: n, t: "Chẹn kênh canxi" }, { c: n, t: "Thuốc giãn mạch, methyldopa, clonidin" }, { c: n, t: "NSAID, corticoid, estrogen" } ]
          q6: [ { c: c, t: "Xơ gan" }, { c: n, t: "Suy giáp" }, { c: n, t: "Suy dinh dưỡng" }, { c: c, t: "Suy van tĩnh mạch" }, { c: a, t: "Huyết khối tĩnh mạch sâu" }, { c: a, t: "Viêm mô tế bào" } ]
      - name: "Gợi ý lâm sàng"
        cells:
          q1: [ "Phù mặt buổi sáng, tiểu máu hoặc tiểu bọt" ]
          q2: [ "Phù chân buổi chiều, khó thở; hoặc tiểu đêm, chán ăn" ]
          q3: [ "Phù và HA cùng khó kiểm soát*" ]
          q4: [ "Đái tháo đường lâu năm; ngáy to" ]
          q5: [ "Phù hai chân sau vài ngày đến vài tuần dùng thuốc" ]
          q6: [ "Báng bụng, phù một chân, sưng nóng đỏ đau" ]
      - name: "Cận lâm sàng"
        cells:
          q1: [ "Nước tiểu, cặn lắng, albumin máu, bổ thể" ]
          q2: [ "NT-proBNP, siêu âm tim; creatinin, albumin niệu" ]
          q3: [ "eGFR, điện giải, NT-proBNP" ]
          q4: [ "HbA1c, albumin niệu; đa ký giấc ngủ" ]
          q5: [ "Albumin, creatinin, nước tiểu để loại nguyên nhân khác*" ]
          q6: [ "Albumin, chức năng gan, TSH, siêu âm tĩnh mạch" ]
  - label: "Tiểu ít, tiểu máu, tiểu bọt"
    columns:
      - { id: q1, label: "1. Làm HA tăng" }
      - { id: q2, label: "2. Biến chứng THA" }
      - { id: q3, label: "3. Vòng xoắn" }
      - { id: q4, label: "4. Cùng nền nguy cơ" }
      - { id: q5, label: "5. Liên quan thuốc" }
      - { id: q6, label: "6. Không liên quan" }
    rows:
      - name: "Nguyên nhân"
        cells:
          q1: [ { c: a, t: "Viêm cầu thận cấp" }, { c: a, t: "Bí tiểu cấp" } ]
          q2: [ { c: a, t: "Tổn thương thận cấp do THA" }, { c: c, t: "Bệnh thận mạn do THA" } ]
          q3: [ { c: a, t: "THA ác tính" } ]
          q4: [ { c: c, t: "Bệnh thận đái tháo đường" }, { c: n, t: "Hẹp động mạch thận do xơ vữa" } ]
          q5: [ { c: a, t: "Tổn thương thận cấp do NSAID, ức chế men chuyển, ức chế thụ thể" }, { c: a, t: "Giảm thể tích do lợi tiểu" }, { c: n, t: "Tiểu máu do aspirin, kháng đông" } ]
          q6: [ { c: n, t: "Sỏi niệu" }, { c: a, t: "Nhiễm khuẩn tiết niệu" }, { c: n, t: "U đường tiết niệu" }, { c: n, t: "Phì đại tuyến tiền liệt" }, { c: a, t: "Mất nước do tiêu chảy, nôn" } ]
      - name: "Gợi ý lâm sàng"
        cells:
          q1: [ "Phù, nước tiểu sậm; cầu bàng quang" ]
          q2: [ "THA lâu năm, tiểu đêm" ]
          q3: [ "HA rất cao, đáy mắt nặng, tiểu ít" ]
          q4: [ "Đái tháo đường; âm thổi ở bụng" ]
          q5: [ "Mới dùng thuốc; nôn, tiêu chảy kèm lợi tiểu*" ]
          q6: [ "Đau quặn thận, tiểu gắt, sốt, máu cục" ]
      - name: "Cận lâm sàng"
        cells:
          q1: [ "Cặn lắng, trụ hồng cầu; siêu âm bàng quang*" ]
          q2: [ "Creatinin, eGFR, albumin niệu, siêu âm thận" ]
          q3: [ "Creatinin, nước tiểu, đáy mắt, công thức máu" ]
          q4: [ "HbA1c, albumin niệu; siêu âm Doppler động mạch thận" ]
          q5: [ "Creatinin, kali, FENa; đông máu" ]
          q6: [ "Cấy nước tiểu, siêu âm, CT hệ niệu" ]
  - label: "Đau chân, đau cách hồi"
    columns:
      - { id: q1, label: "1. Làm HA tăng" }
      - { id: q2, label: "2. Biến chứng THA" }
      - { id: q3, label: "3. Vòng xoắn" }
      - { id: q4, label: "4. Cùng nền nguy cơ" }
      - { id: q5, label: "5. Liên quan thuốc" }
      - { id: q6, label: "6. Không liên quan" }
    rows:
      - name: "Nguyên nhân"
        cells:
          q1: [ { c: n, t: "Đau do mọi nguyên nhân*" } ]
          q2: [ { c: a, t: "Thiếu máu chi cấp do THA" }, { c: a, t: "Bóc tách động mạch chủ gây thiếu máu chi" } ]
          q3: "chưa nêu"
          q4: [ { c: c, t: "Bệnh động mạch ngoại biên" } ]
          q5: [ { c: a, t: "Chuột rút do rối loạn điện giải vì lợi tiểu*" }, { c: a, t: "Gout do lợi tiểu*" } ]
          q6: [ { c: a, t: "Huyết khối tĩnh mạch sâu" }, { c: c, t: "Suy van tĩnh mạch" }, { c: n, t: "Bệnh khớp, thần kinh*" } ]
      - name: "Gợi ý lâm sàng"
        cells:
          q1: [ "HA giảm khi hết đau*" ]
          q2: [ "Đau đột ngột, chi lạnh, mất mạch" ]
          q3: [ "Chưa có yếu tố chắc chắn*" ]
          q4: [ "Đau khi đi, đỡ khi nghỉ; hút thuốc" ]
          q5: [ "Xuất hiện sau dùng lợi tiểu*" ]
          q6: [ "Sưng một chân, nặng chân, đau khớp" ]
      - name: "Cận lâm sàng"
        cells:
          q1: [ "Tìm nguyên nhân đau*" ]
          q2: [ "Siêu âm Doppler, CT mạch máu" ]
          q3: [ "Chưa có trong nguồn, cần bổ sung*" ]
          q4: [ "ABI, siêu âm Doppler động mạch" ]
          q5: [ "Kali, magnesi, acid uric*" ]
          q6: [ "Siêu âm tĩnh mạch, hình ảnh khớp*" ]
```

### Các kiểu quan hệ

Ba nhóm bạn nêu là đúng, nhưng tôi sẽ thêm ba nhóm. Ví dụ dưới đây là tôi gợi ý:

| Quan hệ | Ví dụ |
|:--|:--|
| Triệu chứng hoặc bệnh gây nó **làm huyết áp tăng** | Đau, lo âu, thiếu oxy, bí tiểu |
| **Biến chứng** do tăng huyết áp | Phù phổi cấp, bóc tách động mạch chủ, suy tim |
| **Vòng xoắn hai chiều** | Phù phổi cấp làm huyết áp tăng thêm, huyết áp tăng làm phù phổi nặng thêm |
| **Cùng nền nguy cơ** | Bệnh mạch vành: tăng huyết áp là một trong nhiều yếu tố góp phần |
| **Liên quan thuốc** | Amlodipin gây phù, ức chế men chuyển gây ho; NSAID hoặc bỏ thuốc làm huyết áp tăng |
| **Không liên quan** | Viêm phổi, đau thành ngực, trào ngược |

Nhóm thuốc rất hay bị sót.

### Trình tự tiếp cận

1. **Có nguy hiểm không?** Đánh giá sinh hiệu và tìm tổn thương cơ quan đích cấp ở não, mắt, tim, phổi, động mạch chủ, thận. Cấp cứu tăng huyết áp được xác định bằng tổn thương cơ quan cấp, không chỉ bằng con số huyết áp.
2. **Con số huyết áp có đáng tin không, và so với nền ra sao?** Đo lại đúng cách, đo hai tay. Người thường ngày 170 mà nay 110 là dấu hiệu đáng lo, dù con số "đẹp".
3. **Phân biệt nguyên nhân của triệu chứng** theo cơ quan và cơ chế.
4. **Xếp quan hệ** của từng nguyên nhân theo bảng trên.
5. **Kiểm chứng lại.** Xử trí nguyên nhân rồi theo dõi huyết áp. Huyết áp giảm khi hết đau gợi ý tăng phản ứng, nhưng không đủ để loại trừ tổn thương cơ quan.

### Câu hỏi giúp phân biệt chiều nhân quả

- **Cái nào có trước?** Huyết áp đã khó kiểm soát từ trước khi có triệu chứng, hay chỉ tăng cùng lúc?
- **Có lý do nào khiến huyết áp tăng không?** Bỏ thuốc, ăn mặn, thuốc mới dùng, đau.
- **Có bằng chứng tổn thương mới không?** ECG, troponin, creatinin, nước tiểu, đáy mắt, so với kết quả cũ. Dày thất trái cũ cho thấy ảnh hưởng mạn tính, chưa chứng minh được đợt này là do huyết áp.

Trong giáo trình của bạn, bài tăng huyết áp đã có bảng biến chứng cấp và mạn theo cơ quan, dùng làm xương sống cho nhóm "biến chứng" được. Bài suy tim thì xếp tăng huyết áp vào các yếu tố thúc đẩy đợt cấp. Lưu ý thêm, giáo trình dùng thuật ngữ "tăng huyết áp khẩn trương", còn tuyên bố của AHA đề nghị gọi là tăng huyết áp nặng không triệu chứng khi không có tổn thương cơ quan mới. Với người đang đau ngực hay khó thở, chữ "không triệu chứng" không áp dụng gọn được, phải đánh giá triệu chứng đó trước.

Khi chuyển sang lập ma trận, bạn muốn đi **từng triệu chứng một** (bắt đầu với đau ngực), hay làm **một bảng khung chung** cho mọi triệu chứng trên nền tăng huyết áp trước?

## Đau ngực

Chạy thử với bệnh nhân **có tăng huyết áp, vào vì đau ngực**. Dấu * là ý tôi bổ sung ngoài hai giáo trình.

**Ưu tiên đầu tiên:** đo ECG trong 10 phút, đo huyết áp hai tay, bắt mạch tứ chi, SpO₂. Cần loại trừ ngay hội chứng vành cấp, bóc tách động mạch chủ, thuyên tắc phổi, tràn khí màng phổi áp lực.

| Quan hệ | Nguyên nhân đau ngực | Gợi ý lâm sàng | Cận lâm sàng |
|:--|:--|:--|:--|
| **1. Làm huyết áp tăng** | Bản thân cơn đau do bất kỳ nguyên nhân nào; cơn hoảng loạn | Huyết áp trước đó ổn, giảm khi hết đau hoặc hết lo | Tìm nguyên nhân đau; tâm lý chỉ kết luận sau khi loại trừ thực thể |
| **2. Biến chứng của THA** | Bóc tách động mạch chủ | Đau xé, đột ngột, đạt đỉnh ngay, lan sau lưng; mất mạch, thổi hở van động mạch chủ; có thể tụt huyết áp | CT động mạch chủ có cản quang*; X quang trung thất rộng chỉ để gợi ý |
| | Thiếu máu cơ tim do phì đại thất trái (cung không đủ cầu)* | Đau khi gắng sức, THA lâu năm | ECG, siêu âm tim; vẫn phải đánh giá mạch vành |
| **3. Vòng xoắn** | Hội chứng vành cấp hoặc phù phổi cấp kèm huyết áp tăng vọt | Đau, khó thở, huyết áp tăng dần cùng nhau | ECG và troponin lặp lại, siêu âm tim |
| **4. Cùng nền nguy cơ** | Bệnh mạch vành mạn, hội chứng vành cấp | Đè ép sau xương ức, lan hàm hoặc tay; hút thuốc, đái tháo đường, rối loạn lipid | ECG, troponin; thăm dò mạch vành |
| **5a. Thuốc hạ áp** | Hydralazin hoặc nifedipin tác dụng ngắn gây nhịp nhanh, đau thắt ngực* | Đau sau khi uống, có hồi hộp | ECG, troponin |
| **5b. Thuốc khác, bỏ thuốc** | Ngưng chẹn beta đột ngột*; cocain; NSAID gây loét dạ dày và làm tăng huyết áp* | Hỏi kỹ thuốc mới dùng, thuốc đã ngưng | ECG, troponin; nội soi nếu nghi tiêu hóa |
| **6. Không liên quan** | Viêm màng ngoài tim, viêm phổi, tràn khí màng phổi, thuyên tắc phổi, trào ngược, viêm sụn sườn, Herpes zoster | Theo tính chất riêng: tư thế, hô hấp, bữa ăn, ấn đau, bóng nước | X quang ngực, D-dimer hoặc CT tùy xác suất, nội soi |

Hai bẫy cần nhớ: ECG lúc nghỉ bình thường **không** loại trừ thiếu máu cơ tim, và ấn đau thành ngực cũng không loại trừ.

### Chạy thử cho thấy khung cần sửa

- **Hàng 2 và 4 chồng nhau.** Bảng biến chứng trong bài tăng huyết áp xếp hội chứng vành cấp là biến chứng, còn tôi xếp vào "cùng nền nguy cơ". Nên gộp thành "THA góp phần gây ra", chia hai ý: trực tiếp (bóc tách, phì đại thất trái) và qua xơ vữa (mạch vành).
- **Hàng 3 không phải một nhóm nguyên nhân riêng.** Nên đổi thành ghi chú "có vòng xoắn" gắn vào bệnh ở hàng 2.
- **Hàng 1 không tạo thêm chẩn đoán.** Nó là câu hỏi phải đặt cho mọi nguyên nhân: cơn đau này có đang đẩy huyết áp lên không?
- **Thiếu cột mức nguy hiểm.** Đau ngực cần biết cái nào phải loại trừ ngay.

Theo đó, khung gọn lại còn **ba nhóm**: THA góp phần gây ra, liên quan thuốc, không liên quan. Kèm theo mỗi nguyên nhân là hai câu hỏi: có nguy hiểm ngay không, và có đang làm huyết áp tăng không.

Bạn có đồng ý rút về ba nhóm như vậy trước khi thử tiếp với khó thở không?
