## Tăng huyết áp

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

### Đau ngực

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

## Lao - biến chứng của lao

```matrix
title: "Chẩn đoán phân biệt các bệnh do lao theo hệ cơ quan"
cellStyle: fill
legend: [a, c, n]
courseLabels: { a: "Cấp", c: "Mạn", n: "Tài liệu chưa nêu" }
note: "Dấu * = ý không có trực tiếp trong 2 giáo trình đính kèm (bổ sung từ WHO, QĐ 162/QĐ-BYT 2024, giáo trình Nội khoa chuẩn; cần đối chiếu lại). Chấm tiêu đề cột: đỏ = nguy kịch hoặc cần xử trí/cách ly gấp; vàng = dễ bỏ sót hoặc biến chứng nặng; xanh = ít tối cấp hơn. CĐPB = chẩn đoán phân biệt; CLS = cận lâm sàng; DNT = dịch não tủy; HMMD = hóa mô miễn dịch; DST = kháng sinh đồ lao."
layout: { head: 96, min: 1000 }
tabs:
  - label: "Hô hấp – Màng phổi – Trung thất"
    sub: "phổi, phế quản, màng phổi, hạch"
    default: true
    caption: "Bẫy lớn nhất: dùng fluoroquinolone điều trị 'viêm phổi' làm lao đỡ tạm thời và âm tính giả; AFB đàm âm không loại trừ lao."
    layout: { min: 1250 }
    columns:
      - { id: hh-lao-phoi, label: "Lao phổi (thâm nhiễm / hang)", sub: "Mạn (cấp nếu phế viêm bã đậu)*", dot: red }
      - { id: hh-lao-ke, label: "Lao kê", sub: "Cấp & Mạn*", dot: red }
      - { id: hh-lao-mp, label: "Lao màng phổi", sub: "Bán cấp / Mạn (có thể khởi phát cấp)*", dot: blue }
      - { id: hh-lao-npq, label: "Lao nội phế quản", sub: "Bán cấp / Mạn*", dot: red }
      - { id: hh-lao-htt, label: "Lao hạch trung thất", sub: "Bán cấp / Mạn*", dot: amber }
    rows:
      - name: "CĐPB với"
        cells:
          hh-lao-phoi:
            - { c: c, t: "Ung thư phổi (dạng hang, dạng khối)" }
            - { c: a, t: "Viêm phổi cộng đồng do vi khuẩn" }
            - { c: n, t: "Áp xe phổi" }
            - { c: c, t: "U nấm Aspergillus / nấm phổi mạn" }
            - { c: c, t: "Giãn phế quản" }
            - { c: c, t: "Sán lá phổi (Paragonimus)" }
            - { c: c, t: "Bệnh phổi do NTM*" }
            - { c: n, t: "Melioidosis (Whitmore)*" }
            - { c: n, t: "U hạt viêm đa mạch (GPA)*" }
          hh-lao-ke:
            - { c: c, t: "Di căn phổi dạng kê (giáp, thận, vú, melanoma)*" }
            - { c: n, t: "Nấm lan tỏa (Histoplasma, Cryptococcus, Talaromyces)*" }
            - { c: a, t: "Viêm phổi virus / Pneumocystis*" }
            - { c: c, t: "Sarcoidosis*" }
            - { c: n, t: "Viêm phổi quá mẫn / bụi phổi silic*" }
          hh-lao-mp:
            - { c: c, t: "Di căn màng phổi / mesothelioma" }
            - { c: a, t: "Tràn dịch cận viêm / mủ màng phổi" }
            - { c: c, t: "Lymphoma" }
            - { c: n, t: "Viêm màng phổi do lupus / viêm khớp dạng thấp" }
            - { c: a, t: "Thuyên tắc phổi" }
            - { c: c, t: "Suy tim / xơ gan (dịch thấm)" }
          hh-lao-npq:
            - { c: c, t: "Hen (dễ bị cho corticoid)" }
            - { c: c, t: "COPD" }
            - { c: c, t: "U phế quản (ung thư, carcinoid)" }
            - { c: a, t: "Dị vật đường thở" }
            - { c: c, t: "Giãn phế quản" }
            - { c: n, t: "GPA / sarcoidosis nội phế quản*" }
            - { c: n, t: "Nấm Aspergillus phế quản / ABPA*" }
          hh-lao-htt:
            - { c: n, t: "Lymphoma*" }
            - { c: c, t: "Sarcoidosis*" }
            - { c: c, t: "Ung thư phổi / di căn hạch*" }
            - { c: n, t: "Histoplasmosis*" }
            - { c: c, t: "Bệnh Castleman*" }
            - { c: c, t: "U tuyến ức / u tế bào mầm*" }
      - name: "CLS xác định"
        cells:
          hh-lao-phoi:
            - "Xpert MTB/RIF Ultra đàm: xét nghiệm đầu tay, kèm kháng rifampicin*"
            - "Soi AFB đàm (không phân biệt được lao với NTM)"
            - "Nuôi cấy lao; PCR lao"
            - "DST, LPA hoặc Xpert XDR tìm kháng thuốc*"
            - "Không khạc được: đàm kích thích hoặc rửa phế quản*"
          hh-lao-ke:
            - "CT lớp mỏng: nốt 1–3 mm phân bố ngẫu nhiên (chỉ gợi ý)*"
            - "Xpert Ultra + cấy nhiều bệnh phẩm: đàm, máu, nước tiểu, DNT*"
            - "LF-LAM nước tiểu ở người nhiễm HIV*"
            - "Sinh thiết xuyên phế quản / tủy xương / gan: u hạt + Xpert, cấy*"
          hh-lao-mp:
            - "Dịch tiết lympho ưu thế + ADA > 40 U/L (khả năng cao)"
            - "Sinh thiết màng phổi (siêu âm/CT dẫn đường hoặc nội soi lồng ngực)"
            - "Mô màng phổi: u hạt hoại tử bã đậu + Xpert, cấy*"
            - "Soi AFB, cấy lao dịch (độ nhạy thấp, âm không loại trừ)"
            - "Xpert Ultra dịch; làm thêm đàm kích thích dù phim ít tổn thương*"
          hh-lao-npq:
            - "Nội soi phế quản sinh thiết"
            - "Hình ảnh soi: giả mạc bã đậu, loét, hẹp do xơ (gợi ý)*"
            - "Xpert, cấy dịch rửa và mô; AFB/Xpert đàm có thể âm*"
          hh-lao-htt:
            - "CT cản quang: hạch hoại tử trung tâm, viền ngấm thuốc (gợi ý)*"
            - "EBUS-TBNA hoặc nội soi trung thất: mô bệnh + Xpert, cấy*"
      - name: "CLS loại trừ"
        cells:
          hh-lao-phoi:
            - "Nội soi phế quản / sinh thiết xuyên thành ngực → loại ung thư phổi (có thể đồng mắc lao)*"
            - "Cấy đàm, cấy máu thường → loại viêm phổi, áp xe, melioidosis (tránh fluoroquinolone khi chưa loại lao)*"
            - "Định danh loài, ≥ 2 mẫu cấy đàm cùng loài → phân biệt NTM*"
            - "Aspergillus IgG, soi cấy nấm → loại nấm phổi*"
            - "ANCA → loại GPA; soi đàm tìm trứng sán → loại Paragonimus*"
          hh-lao-ke:
            - "Sinh thiết + HMMD → loại di căn*"
            - "CrAg, kháng nguyên Histoplasma, cấy máu nấm → loại nấm lan tỏa*"
            - "PCR virus, PCR Pneumocystis → loại viêm phổi virus/PCP*"
            - "Khai thác nghề nghiệp, CT đối chiếu → loại silic, quá mẫn (silic có thể đồng mắc lao)*"
          hh-lao-mp:
            - "Tế bào học / cell block, mesothelin, nội soi sinh thiết → loại ác tính"
            - "Neutrophil, Gram, cấy, pH, glucose → loại mủ màng phổi (ADA cũng tăng trong mủ)"
            - "ANA, RF → loại lupus, viêm khớp dạng thấp (ADA có thể tăng giả)*"
            - "CTA động mạch phổi → loại thuyên tắc phổi*"
            - "NT-proBNP → nhận ra dịch do suy tim"
          hh-lao-npq:
            - "Hô hấp ký + test giãn phế quản → đánh giá hen, COPD (hẹp do lao cho tắc nghẽn cố định)*"
            - "Sinh thiết → loại ung thư, carcinoid, GPA*"
            - "CT ngực + nội soi → loại dị vật, giãn phế quản*"
            - "IgE, IgG đặc hiệu Aspergillus → loại ABPA*"
          hh-lao-htt:
            - "Sinh thiết đủ mô + HMMD → loại lymphoma (chọc hút nhỏ có thể không đủ)*"
            - "U hạt không hoại tử + cấy lao âm → mới nghĩ sarcoidosis (ACE không đặc hiệu)*"
            - "AFP, β-hCG → loại u tế bào mầm*"
            - "Bẫy: PET-CT không phân biệt được lao với ác tính*"
  - label: "Tiêu hóa – Gan mật – Phúc mạc"
    sub: "màng bụng, ống tiêu hóa, hạch, gan mật"
    caption: "Hai bẫy lớn: lao màng bụng tăng CA-125 dễ nhầm ung thư buồng trứng; lao hồi manh tràng nhầm Crohn rồi dùng corticoid hoặc kháng TNF làm bùng lao."
    layout: { min: 1250 }
    columns:
      - { id: th-lao-mb, label: "Lao màng bụng", sub: "Mạn (có thể bán cấp)*", dot: amber }
      - { id: th-lao-hmt, label: "Lao hồi manh tràng", sub: "Mạn (đôi khi cấp do tắc, thủng)*", dot: amber }
      - { id: th-lao-hob, label: "Lao hạch mạc treo / ổ bụng", sub: "Bán cấp / Mạn*", dot: amber }
      - { id: th-lao-tren, label: "Lao thực quản – dạ dày – tá tràng", sub: "Mạn*", dot: amber }
      - { id: th-lao-gan, label: "Lao gan – đường mật", sub: "Bán cấp / Mạn*", dot: amber }
    rows:
      - name: "CĐPB với"
        cells:
          th-lao-mb:
            - { c: c, t: "Ung thư màng bụng (nguyên phát, di căn)" }
            - { c: c, t: "Xơ gan báng bụng (có thể đồng mắc lao)" }
            - { c: a, t: "Viêm phúc mạc nhiễm khuẩn nguyên phát (SBP)" }
            - { c: n, t: "Báng bụng do tụy" }
            - { c: n, t: "Viêm thanh mạc do bệnh mô liên kết" }
            - { c: c, t: "Ung thư buồng trứng*" }
          th-lao-hmt:
            - { c: c, t: "Bệnh Crohn (dễ nhầm nhất)*" }
            - { c: c, t: "Ung thư manh tràng / đại tràng phải*" }
            - { c: n, t: "Lymphoma ruột*" }
            - { c: a, t: "Áp xe / đám quánh ruột thừa*" }
            - { c: a, t: "Viêm hồi tràng do Yersinia*" }
            - { c: n, t: "U amip (ameboma)*" }
          th-lao-hob:
            - { c: n, t: "Lymphoma*" }
            - { c: c, t: "Di căn hạch (dạ dày, tụy, tinh hoàn)*" }
            - { c: c, t: "MAC / NTM lan tỏa ở người HIV*" }
            - { c: c, t: "Sarcoidosis*" }
            - { c: a, t: "Viêm hạch mạc treo do virus, Yersinia*" }
          th-lao-tren:
            - { c: c, t: "Ung thư thực quản / dạ dày*" }
            - { c: c, t: "Loét do H. pylori / NSAID, hẹp môn vị*" }
            - { c: c, t: "Crohn đường tiêu hóa trên*" }
            - { c: a, t: "Viêm thực quản nấm, CMV, HSV*" }
          th-lao-gan:
            - { c: c, t: "Ung thư gan" }
            - { c: n, t: "Amyloidosis" }
            - { c: c, t: "Sarcoidosis" }
            - { c: n, t: "Brucellosis" }
            - { c: a, t: "Áp xe gan vi khuẩn / amip*" }
            - { c: c, t: "Ung thư đường mật, di căn gan*" }
            - { c: c, t: "Viêm đường mật xơ hóa / bệnh IgG4*" }
      - name: "CLS xác định"
        cells:
          th-lao-mb:
            - "Dịch tiết lympho ưu thế, SAAG < 1,1 g/dL (có thể ≥ 1,1 nếu kèm xơ gan)"
            - "Soi, cấy lao dịch báng, ADA (độ nhạy soi và cấy thấp)"
            - "Xpert Ultra dịch báng (âm không loại trừ)*"
            - "Nội soi ổ bụng sinh thiết phúc mạc: mô bệnh, soi, cấy"
          th-lao-hmt:
            - "CT/MR ruột: dày thành hồi manh tràng, hạch hoại tử trung tâm (gợi ý)*"
            - "Nội soi đại – hồi tràng sinh thiết sâu nhiều mảnh: u hạt bã đậu*"
            - "Xpert, cấy mô sinh thiết (độ nhạy thấp)*"
          th-lao-hob:
            - "CT: hạch hoại tử trung tâm, viền ngấm thuốc, dính chùm (gợi ý)*"
            - "Sinh thiết qua EUS, CT dẫn đường hoặc nội soi ổ bụng: mô bệnh + Xpert, cấy*"
          th-lao-tren:
            - "Nội soi sinh thiết sâu, lặp lại nhiều mảnh*"
            - "Mô bệnh + AFB, Xpert, cấy mô*"
            - "CT/EUS: hạch kế cận xâm lấn hoặc dò vào thành ống tiêu hóa*"
          th-lao-gan:
            - "Sinh thiết gan: u hạt hoại tử bã đậu + Xpert, cấy*"
            - "Xpert, cấy dịch mật qua ERCP khi tổn thương đường mật*"
            - "Siêu âm/CT: nốt kê, u lao, hạch rốn gan; ALP tăng (gợi ý)*"
      - name: "CLS loại trừ"
        cells:
          th-lao-mb:
            - "Tế bào học dịch, nội soi sinh thiết → loại ung thư (CA-125 tăng cả trong lao)*"
            - "Bạch cầu đa nhân ≥ 250/mm³ + cấy trong chai cấy máu → nhận ra SBP"
            - "Amylase dịch báng và huyết thanh → loại báng do tụy"
            - "SAAG, protein dịch, siêu âm bụng và tim → loại xơ gan, suy tim, thận hư"
          th-lao-hmt:
            - "Đặc điểm soi (loét dọc, đá cuội) + u hạt nhỏ không hoại tử → nghiêng về Crohn*"
            - "Sinh thiết + HMMD → loại ung thư, lymphoma*"
            - "Cấy phân, soi phân, huyết thanh amip → loại Yersinia, amip*"
            - "Điều trị thử lao, soi lại sau 2–3 tháng: niêm mạc không lành → xét lại Crohn*"
          th-lao-hob:
            - "Sinh thiết lõi + HMMD → loại lymphoma, di căn*"
            - "Cấy định danh loài → phân biệt MAC/NTM*"
            - "Bẫy: LDH tăng, PET dương tính không phân biệt lao với lymphoma*"
          th-lao-tren:
            - "Sinh thiết bờ loét nhiều mảnh → loại ung thư*"
            - "Test urease, mô bệnh tìm H. pylori (dương tính vẫn không loại trừ lao)*"
            - "HMMD, PCR, soi nấm → loại CMV, HSV, Candida*"
          th-lao-gan:
            - "AFP, CT/MRI nhiều thì, sinh thiết → loại ung thư gan (AFP bình thường không loại trừ)*"
            - "Cấy máu, huyết thanh amip → loại áp xe gan*"
            - "MRCP, IgG4; CA 19-9 tăng cả khi tắc mật lành → đánh giá đường mật*"
            - "Huyết thanh Brucella; rà thuốc → u hạt gan không đặc hiệu cho lao*"
  - label: "Tim mạch"
    sub: "màng ngoài tim"
    caption: "Tràn dịch màng ngoài tim do lao thường âm ỉ, ít khi đau ngực dữ dội; phải theo dõi chèn ép tim và tiến triển co thắt."
    layout: { min: 600 }
    columns:
      - { id: tm-lao-td, label: "Lao màng ngoài tim tràn dịch", sub: "Bán cấp / Mạn (cấp nếu chèn ép tim)*", dot: red }
      - { id: tm-lao-ct, label: "Viêm màng ngoài tim co thắt do lao", sub: "Mạn*", dot: amber }
    rows:
      - name: "CĐPB với"
        cells:
          tm-lao-td:
            - { c: a, t: "Viêm màng ngoài tim virus / vô căn*" }
            - { c: n, t: "Tràn dịch ác tính (phổi, vú, lymphoma)*" }
            - { c: a, t: "Viêm màng ngoài tim mủ*" }
            - { c: n, t: "Lupus và bệnh tự miễn*" }
            - { c: c, t: "Suy giáp*" }
            - { c: n, t: "Hội chứng urê huyết cao" }
          tm-lao-ct:
            - { c: c, t: "Bệnh cơ tim hạn chế (amyloidosis)*" }
            - { c: c, t: "Xơ gan báng bụng" }
            - { c: n, t: "Hội chứng Budd-Chiari" }
            - { c: c, t: "Suy tim phải do nguyên nhân khác" }
            - { c: c, t: "Co thắt do xạ trị, sau mổ tim*" }
      - name: "CLS xác định"
        cells:
          tm-lao-td:
            - "Chọc dịch màng tim: Xpert Ultra, cấy lao*"
            - "ADA dịch ≥ 40 U/L, dịch tiết lympho (ủng hộ mạnh)*"
            - "Sinh thiết màng ngoài tim: u hạt + Xpert, cấy*"
            - "Tìm lao cơ quan khác: đàm, hạch, màng phổi*"
          tm-lao-ct:
            - "Siêu âm tim: vách liên thất nảy, đảo ngược vận tốc vòng van (xác định co thắt)*"
            - "CT/MRI: màng tim dày, vôi hóa (không dày vẫn không loại trừ)*"
            - "Thông tim: cân bằng áp lực tâm trương, tương tác hai thất*"
            - "Căn nguyên lao: mô màng tim sau bóc (thường âm) + tiền sử lao*"
      - name: "CLS loại trừ"
        cells:
          tm-lao-td:
            - "Tế bào học dịch, CT ngực – bụng → loại ác tính*"
            - "Gram, cấy dịch và máu → loại mủ màng tim*"
            - "ANA, anti-dsDNA → loại lupus*"
            - "TSH, urê, creatinine → loại suy giáp, urê huyết cao*"
            - "Bẫy: virus là chẩn đoán loại trừ, không cho corticoid khi chưa loại lao*"
          tm-lao-ct:
            - "MRI tim, BNP, sinh thiết cơ tim → phân biệt bệnh cơ tim hạn chế*"
            - "Siêu âm Doppler gan – tĩnh mạch → loại Budd-Chiari, xơ gan*"
            - "SAAG cao, protein dịch cao → hướng về tim, không phải xơ gan thường"
  - label: "Thần kinh trung ương"
    sub: "màng não, nhu mô não"
    caption: "Nghi lao màng não thì điều trị ngay, không chờ cấy; Xpert Ultra âm vẫn không loại trừ."
    layout: { min: 600 }
    columns:
      - { id: tk-lao-mn, label: "Lao màng não", sub: "Bán cấp / Mạn*", dot: red }
      - { id: tk-u-lao, label: "U lao nội sọ (tuberculoma)", sub: "Mạn*", dot: amber }
    rows:
      - name: "CĐPB với"
        cells:
          tk-lao-mn:
            - { c: a, t: "Viêm màng não mủ (kể cả đã dùng kháng sinh dở dang)*" }
            - { c: c, t: "Viêm màng não Cryptococcus*" }
            - { c: a, t: "Viêm não – màng não virus*" }
            - { c: c, t: "Ung thư di căn màng não*" }
            - { c: c, t: "Neurosarcoidosis*" }
            - { c: a, t: "Viêm màng não do Angiostrongylus*" }
            - { c: c, t: "Giang mai thần kinh*" }
          tk-u-lao:
            - { c: n, t: "U não nguyên phát*" }
            - { c: n, t: "Di căn não*" }
            - { c: a, t: "Áp xe não*" }
            - { c: n, t: "Toxoplasma não (HIV)*" }
            - { c: n, t: "Lymphoma thần kinh trung ương*" }
            - { c: c, t: "Ấu trùng sán lợn ở não*" }
      - name: "CLS xác định"
        cells:
          tk-lao-mn:
            - "Xpert Ultra DNT (đầu tay) + cấy lao, lấy đủ thể tích và ly tâm*"
            - "DNT: lympho ưu thế, protein cao, glucose thấp (gợi ý)*"
            - "MRI: ngấm thuốc màng não nền, não úng thủy, nhồi máu (gợi ý)*"
          tk-u-lao:
            - "MRI: tổn thương ngấm thuốc vòng, lõi giảm tín hiệu T2 (gợi ý)*"
            - "Tìm ổ lao ngoài sọ: CT ngực, đàm, hạch*"
            - "Sinh thiết định vị: mô bệnh + Xpert, cấy*"
      - name: "CLS loại trừ"
        cells:
          tk-lao-mn:
            - "Mực Tàu / CrAg DNT → loại Cryptococcus*"
            - "Gram, cấy, PCR đa tác nhân → loại viêm màng não mủ*"
            - "PCR HSV → loại viêm não herpes*"
            - "Tế bào học, flow cytometry DNT → loại ác tính*"
            - "Bạch cầu ái toan DNT, huyết thanh giun; RPR/TPHA → loại Angiostrongylus, giang mai*"
          tk-u-lao:
            - "MRI khuếch tán (lõi hạn chế khuếch tán) → nghiêng về áp xe mủ*"
            - "Toxoplasma IgG + đáp ứng điều trị thử → đánh giá toxoplasma*"
            - "Huyết thanh sán, nang có đầu sán → loại ấu trùng sán lợn*"
            - "Sinh thiết → loại u, lymphoma (corticoid trước sinh thiết làm sai kết quả lymphoma)*"
            - "Bẫy: không chọc dò tủy sống khi tổn thương gây hiệu ứng khối*"
  - label: "Thận – Niệu – Sinh dục"
    sub: "đường niệu, sinh dục nam và nữ"
    caption: "Tiểu mủ vô khuẩn kéo dài là đầu mối chính; fluoroquinolone điều trị nhiễm trùng tiểu có thể làm cấy lao âm giả."
    layout: { min: 750 }
    columns:
      - { id: tn-lao-than, label: "Lao thận – tiết niệu", sub: "Mạn*", dot: amber }
      - { id: tn-lao-sdnam, label: "Lao sinh dục nam", sub: "Mạn (đôi khi giống viêm cấp)*", dot: blue }
      - { id: tn-lao-sdnu, label: "Lao sinh dục nữ", sub: "Mạn*", dot: amber }
    rows:
      - name: "CĐPB với"
        cells:
          tn-lao-than:
            - { c: n, t: "Nhiễm khuẩn tiết niệu tái phát" }
            - { c: n, t: "Viêm ống thận mô kẽ" }
            - { c: c, t: "Ung thư thận, ung thư đường niệu*" }
            - { c: n, t: "Sỏi niệu, hẹp niệu quản*" }
            - { c: c, t: "Viêm thận bể thận hạt vàng*" }
            - { c: c, t: "Viêm bàng quang kẽ*" }
          tn-lao-sdnam:
            - { c: a, t: "Viêm mào tinh – tinh hoàn do vi khuẩn, lậu, Chlamydia*" }
            - { c: c, t: "U tinh hoàn*" }
            - { c: a, t: "Xoắn tinh hoàn*" }
            - { c: c, t: "Ung thư tuyến tiền liệt*" }
          tn-lao-sdnu:
            - { c: c, t: "Ung thư buồng trứng*" }
            - { c: a, t: "Viêm vùng chậu / áp xe phần phụ*" }
            - { c: c, t: "Lạc nội mạc tử cung*" }
            - { c: a, t: "Thai ngoài tử cung*" }
            - { c: c, t: "Tắc vòi trứng do Chlamydia*" }
      - name: "CLS xác định"
        cells:
          tn-lao-than:
            - "Cấy lao nhiều mẫu nước tiểu (môi trường Löwenstein)"
            - "PCR lao nước tiểu; soi nhuộm Ziehl-Neelsen"
            - "Xpert Ultra nước tiểu*"
            - "Siêu âm/CT: thận bờ không đều, vôi hóa, ứ nước từng vùng, hẹp niệu quản (gợi ý)"
          tn-lao-sdnam:
            - "Xpert, cấy lao: nước tiểu, tinh dịch, mủ đường rò*"
            - "Chọc hút/sinh thiết mào tinh: u hạt + Xpert, cấy*"
            - "Siêu âm bìu: mào tinh to không đồng nhất, đường rò (gợi ý)*"
          tn-lao-sdnu:
            - "Sinh thiết nội mạc tử cung hoặc máu kinh: mô bệnh + Xpert, cấy*"
            - "Nội soi ổ bụng sinh thiết vòi trứng, phúc mạc*"
            - "HSG: vòi trứng chuỗi hạt, xơ cứng (gợi ý, không làm khi đang viêm)*"
      - name: "CLS loại trừ"
        cells:
          tn-lao-than:
            - "Cấy nước tiểu thường → đánh giá nhiễm khuẩn (bội nhiễm không loại trừ lao)*"
            - "CT hệ niệu, tế bào học, soi bàng quang → loại ung thư*"
            - "CT không cản quang → loại sỏi*"
            - "Bẫy: AFB nước tiểu dương giả do M. smegmatis, cần cấy hoặc PCR*"
          tn-lao-sdnam:
            - "Cấy nước tiểu, NAAT lậu – Chlamydia → loại viêm mào tinh thường*"
            - "AFP, β-hCG, LDH → tầm soát u tế bào mầm (bình thường không loại trừ)*"
            - "Siêu âm Doppler → loại xoắn tinh hoàn*"
            - "PSA, sinh thiết → loại ung thư tuyến tiền liệt*"
          tn-lao-sdnu:
            - "β-hCG + siêu âm đầu dò → loại thai ngoài tử cung*"
            - "NAAT lậu – Chlamydia, cấy → loại viêm vùng chậu thường*"
            - "Nội soi + mô bệnh → loại ung thư, lạc nội mạc*"
            - "Bẫy: CA-125 tăng cả trong lao, lạc nội mạc và ung thư*"
  - label: "Hạch – Huyết học"
    sub: "hạch ngoại biên, tủy xương, lách"
    caption: "Không dùng corticoid khi chưa có mô chẩn đoán: vừa che lymphoma vừa làm bùng lao."
    layout: { min: 600 }
    columns:
      - { id: hk-lao-hach, label: "Lao hạch ngoại biên", sub: "Mạn*", dot: blue }
      - { id: hk-lao-lantoa, label: "Lao lan tỏa (tủy xương, lách)", sub: "Bán cấp / Mạn (có thể cấp)*", dot: red }
    rows:
      - name: "CĐPB với"
        cells:
          hk-lao-hach:
            - { c: n, t: "Lymphoma" }
            - { c: c, t: "Di căn hạch (vòm, giáp, phổi)" }
            - { c: a, t: "Viêm hạch do vi khuẩn*" }
            - { c: c, t: "Viêm hạch do NTM*" }
            - { c: n, t: "Bệnh Kikuchi–Fujimoto*" }
            - { c: n, t: "Bệnh mèo cào, toxoplasma*" }
          hk-lao-lantoa:
            - { c: n, t: "Lymphoma, bệnh máu ác tính*" }
            - { c: n, t: "Nấm lan tỏa (Talaromyces, Histoplasma)*" }
            - { c: a, t: "Thương hàn*" }
            - { c: n, t: "Brucellosis, Leishmania*" }
            - { c: a, t: "Hội chứng thực bào máu (lao cũng có thể gây ra)*" }
            - { c: n, t: "Lupus, bệnh Still người lớn*" }
      - name: "CLS xác định"
        cells:
          hk-lao-hach:
            - "Chọc hút hạch: Xpert Ultra, soi, cấy, tế bào học*"
            - "Sinh thiết trọn hạch khi chọc hút không kết luận: u hạt bã đậu + Xpert, cấy*"
          hk-lao-lantoa:
            - "Cấy máu tìm mycobacteria*"
            - "Xpert Ultra, cấy: tủy xương, nước tiểu, đàm*"
            - "LF-LAM nước tiểu ở người HIV*"
            - "Sinh thiết tủy, gan hoặc lách: u hạt + Xpert, cấy*"
      - name: "CLS loại trừ"
        cells:
          hk-lao-hach:
            - "Sinh thiết trọn hạch + HMMD → loại lymphoma, Kikuchi*"
            - "Nội soi tai mũi họng, EBV DNA, siêu âm giáp → tìm ổ nguyên phát*"
            - "Huyết thanh Bartonella, toxoplasma*"
            - "Bẫy: u hạt trên tế bào học không đủ khẳng định lao*"
          hk-lao-lantoa:
            - "Tủy đồ, sinh thiết tủy, flow cytometry → loại bệnh máu ác tính*"
            - "Cấy máu thường và nấm → loại thương hàn, nấm*"
            - "Ferritin, triglyceride, H-score → đánh giá thực bào máu (vẫn phải tìm căn nguyên)*"
            - "ANA, bổ thể → loại lupus*"
            - "Bẫy: TST/IGRA âm không loại trừ lao lan tỏa*"
  - label: "Cơ xương khớp"
    sub: "cột sống, khớp ngoại biên"
    caption: "Đau lưng âm ỉ kéo dài kèm tổn thương hai thân sống kề nhau: nghĩ Pott và khám thần kinh tìm chèn ép tủy."
    layout: { min: 600 }
    columns:
      - { id: cx-lao-cs, label: "Lao cột sống (Pott)", sub: "Mạn*", dot: red }
      - { id: cx-lao-khop, label: "Lao khớp ngoại biên", sub: "Mạn (thường một khớp)*", dot: amber }
    rows:
      - name: "CĐPB với"
        cells:
          cx-lao-cs:
            - { c: a, t: "Viêm thân sống – đĩa đệm sinh mủ*" }
            - { c: n, t: "Viêm cột sống do Brucella*" }
            - { c: c, t: "Di căn cột sống*" }
            - { c: c, t: "Đa u tủy*" }
            - { c: a, t: "Xẹp đốt sống do loãng xương*" }
            - { c: n, t: "Nhiễm nấm cột sống*" }
          cx-lao-khop:
            - { c: c, t: "Viêm khớp dạng thấp*" }
            - { c: a, t: "Viêm khớp sinh mủ*" }
            - { c: a, t: "Gout / giả gout*" }
            - { c: c, t: "Thoái hóa khớp*" }
            - { c: n, t: "Viêm khớp do Brucella, nấm*" }
            - { c: c, t: "Viêm màng hoạt dịch sắc tố lông nốt*" }
      - name: "CLS xác định"
        cells:
          cx-lao-cs:
            - "MRI: tổn thương thân sống kề nhau, áp xe cạnh sống, lan dưới dây chằng (gợi ý)*"
            - "Sinh thiết/chọc hút dưới CT: Xpert, cấy, mô bệnh*"
          cx-lao-khop:
            - "Sinh thiết màng hoạt dịch: u hạt + Xpert, cấy*"
            - "Xpert, cấy dịch khớp (kém nhạy hơn mô)*"
            - "X-quang: loãng xương cạnh khớp, khuyết bờ, hẹp khe chậm (gợi ý)*"
      - name: "CLS loại trừ"
        cells:
          cx-lao-cs:
            - "Cấy máu, cấy mô → loại viêm đốt sống sinh mủ*"
            - "Huyết thanh Brucella*"
            - "Điện di protein, chuỗi nhẹ tự do → loại đa u tủy*"
            - "Mô bệnh, CT toàn thân → loại di căn*"
            - "Bẫy: X-quang bình thường giai đoạn sớm không loại trừ*"
          cx-lao-khop:
            - "Gram, cấy dịch và máu → loại viêm khớp mủ*"
            - "Soi tinh thể → nhận ra gout (có thể đồng mắc nhiễm trùng)*"
            - "Anti-CCP, RF → đánh giá viêm khớp dạng thấp (RF dương giả khi nhiễm mạn)*"
            - "MRI, sinh thiết → loại viêm màng hoạt dịch sắc tố*"
  - label: "Nội tiết – TMH – Da"
    sub: "thượng thận, thanh quản, da"
    caption: "Rifampicin tăng chuyển hóa corticoid, có thể gây suy thượng thận cấp; lao thanh quản lây rất mạnh."
    layout: { min: 750 }
    columns:
      - { id: nt-lao-thuongthan, label: "Lao tuyến thượng thận", sub: "Mạn (cơn suy thượng thận cấp)*", dot: red }
      - { id: nt-lao-thanhquan, label: "Lao thanh quản", sub: "Bán cấp / Mạn*", dot: red }
      - { id: nt-lao-da, label: "Lao da", sub: "Mạn*", dot: blue }
    rows:
      - name: "CĐPB với"
        cells:
          nt-lao-thuongthan:
            - { c: c, t: "Suy thượng thận tự miễn (Addison)*" }
            - { c: c, t: "Di căn thượng thận hai bên*" }
            - { c: n, t: "Lymphoma thượng thận*" }
            - { c: n, t: "Histoplasmosis thượng thận*" }
            - { c: a, t: "Xuất huyết thượng thận*" }
            - { c: n, t: "Suy thượng thận thứ phát do ngừng corticoid*" }
          nt-lao-thanhquan:
            - { c: c, t: "Ung thư thanh quản*" }
            - { c: c, t: "Viêm thanh quản do trào ngược, thuốc lá*" }
            - { c: n, t: "Nấm thanh quản*" }
            - { c: c, t: "U nhú thanh quản*" }
            - { c: n, t: "GPA, sarcoidosis*" }
          nt-lao-da:
            - { c: c, t: "Bệnh phong*" }
            - { c: c, t: "Nấm sâu (Sporothrix, nấm màu)*" }
            - { c: c, t: "NTM da (M. marinum)*" }
            - { c: c, t: "Leishmania da*" }
            - { c: c, t: "Sarcoidosis da, lupus dạng đĩa*" }
            - { c: c, t: "Ung thư da tế bào gai*" }
      - name: "CLS xác định"
        cells:
          nt-lao-thuongthan:
            - "CT: thượng thận to hai bên hoại tử (hoạt động) hoặc teo, vôi hóa (cũ)*"
            - "Tìm lao cơ quan khác; sinh thiết dưới CT khi cần: Xpert, cấy, mô bệnh*"
            - "Cortisol sáng, ACTH, test Synacthen (xác định suy tuyến, không xác định lao)*"
          nt-lao-thanhquan:
            - "Xpert, soi, cấy đàm (thường kèm lao phổi)*"
            - "Nội soi sinh thiết thanh quản: u hạt + Xpert, cấy*"
          nt-lao-da:
            - "Sinh thiết da: u hạt + cấy mô*"
            - "Xpert mô (thể ít vi khuẩn thường âm)*"
            - "Tìm ổ lao ở phổi, hạch, xương*"
      - name: "CLS loại trừ"
        cells:
          nt-lao-thuongthan:
            - "Kháng thể kháng 21-hydroxylase → nhận ra Addison tự miễn*"
            - "ACTH thấp → hướng về suy thượng thận thứ phát*"
            - "Sinh thiết → loại di căn, lymphoma, nấm (loại u tủy thượng thận trước khi chọc)*"
          nt-lao-thanhquan:
            - "Sinh thiết → loại ung thư, u nhú (ung thư có thể đồng mắc)*"
            - "Soi, cấy nấm → loại nấm thanh quản*"
            - "ANCA → loại GPA*"
          nt-lao-da:
            - "Rạch da tìm M. leprae, sinh thiết thần kinh → loại phong*"
            - "Soi, cấy nấm → loại nấm sâu*"
            - "Cấy ở 30–32 °C → tìm M. marinum*"
            - "Mô bệnh, miễn dịch huỳnh quang → loại lupus, ung thư da*"
```

### 1. Nguồn đã sử dụng

- **Hai giáo trình ĐHYD TP.HCM đính kèm** (các ý không có `*`): báng bụng và SAAG, tràn dịch màng phổi và ADA, ho và ho ra máu, tắc nghẽn hô hấp, tiểu máu và tiểu mủ, vàng da, hạch to. Sách không có chương riêng về lao.
- **QĐ 162/QĐ-BYT ngày 19/01/2024**: văn bản này thay thế QĐ 1314/QĐ-BYT năm 2020. Lần tra cứu vừa rồi mình không thấy bản nào thay thế nó.
- **WHO (hướng dẫn chẩn đoán lao) và giáo trình Nội khoa chuẩn như Harrison**: dùng theo kiến thức sẵn có của mình.

Mình **chưa đối chiếu từng ý** với toàn văn QĐ 162, WHO hay Harrison. Vì vậy `*` nghĩa là "ngoài sách, cần kiểm lại", không phải "đã kiểm chứng ở nguồn ngoài".

### 2. Ý `*` cần kiểm lại và phần đã điều chỉnh

| Nhóm ý `*` | Nguồn nên đối chiếu |
|---|---|
| Xpert Ultra, LF-LAM, TST/IGRA | WHO, QĐ 162 |
| DST, LPA, Xpert XDR | QĐ 162 |
| CĐPB, diễn tiến cấp/mạn, hình ảnh, mô bệnh | Harrison, giáo trình chuyên khoa |
| Ngưỡng ADA dịch màng tim, điều trị thử lao khi phân biệt Crohn | Guideline chuyên khoa (có thể nằm ngoài ba nguồn bạn nêu) |

- **Tách cột:** lao kê tách khỏi lao phổi, lao sinh dục tách nam và nữ. Lao lách gộp vào lao lan tỏa.
- **Đổi tên:** "tràn dịch cấp" màng ngoài tim thành "tràn dịch", vì lao thường diễn tiến bán cấp.
- **Chưa đưa vào:** lao tủy và màng nhện tủy, lao mắt, lao tai – xương chũm, lao vú, lao trẻ em, hội chứng viêm phục hồi miễn dịch (IRIS).

### 3. Bẫy cận lâm sàng cần nhớ

**Âm tính không loại trừ lao**
- AFB, Xpert, cấy ở dịch màng phổi, màng bụng, DNT và mô ít vi khuẩn.
- TST/IGRA ở người suy giảm miễn dịch hoặc lao lan tỏa.
- Mọi xét nghiệm vi sinh sau khi đã dùng fluoroquinolone hoặc aminoglycoside.

**Dương tính chưa chắc là lao đang hoạt động**
- Xpert có thể còn dương do DNA vi khuẩn chết ở người từng điều trị lao.
- AFB dương có thể là NTM.
- TST/IGRA không phân biệt được lao tiềm ẩn với lao hoạt động.

**Chỉ dấu dễ đánh lừa**
- ADA tăng cả trong mủ màng phổi, lymphoma, viêm khớp dạng thấp.
- CA-125 tăng trong lao màng bụng và lao sinh dục nữ.
- PET-CT không phân biệt được lao với ác tính.
- U hạt đơn thuần còn gặp trong sarcoidosis, nấm, Brucella, Crohn.
