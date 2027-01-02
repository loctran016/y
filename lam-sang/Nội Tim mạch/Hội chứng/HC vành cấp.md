## Tiếp cận HC

```matrix
title: "Bảng 1. Xác định hội chứng mạch vành cấp và mức độ khẩn"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
layout: { head: 112, min: 640 }
sections:
  - title: "A. Xác định hội chứng"
    columns:
      - { id: ls, label: "Lâm sàng" }
      - { id: cls, label: "Cận lâm sàng" }
    rows:
      - name: "Tiêu chuẩn xác định"
        cells:
          ls:
            - { k: LS, t: "Nghĩ đến khi đau kiểu mạch vành: lúc nghỉ > 20 phút, hoặc mới khởi phát (CCS ≥ III), hoặc tăng dần" }
          cls:
            - { k: CLS, t: "Nhồi máu cơ tim (NMCT): troponin tăng và/hoặc giảm, ≥ 1 trị số > bách phân vị 99, kèm ≥ 1 bằng chứng thiếu máu cục bộ" }
            - { k: CLS, t: "Đau thắt ngực không ổn định: lâm sàng phù hợp, không ST chênh lên, troponin không động học" }
      - name: "Bằng chứng thiếu máu cục bộ"
        sub: "cần ít nhất 1"
        cells:
          ls:
            - { k: LS, t: "Triệu chứng thiếu máu cơ tim cục bộ cấp" }
          cls:
            - { k: CLS, t: "Thay đổi điện tâm đồ (ECG) thiếu máu mới, hoặc sóng Q bệnh lý" }
            - { k: CLS, t: "Hình ảnh mất cơ tim sống hoặc rối loạn vận động vùng mới" }
            - { k: CLS, t: "Huyết khối mạch vành trên chụp mạch hoặc tử thiết" }
      - name: "Dấu hiệu có giá trị chẩn đoán cao"
        cells:
          ls:
            - { k: LS, t: "Đau sau xương ức thắt, đè nặng, lan cổ, hàm dưới, vai, tay" }
            - { k: LS, t: "Kèm vã mồ hôi, tái mặt, buồn nôn, nôn" }
          cls:
            - { k: CLS, t: "ST chênh lên mới đạt ngưỡng" }
            - { k: CLS, t: "Troponin độ nhạy cao có động học" }
      - name: "Chẩn đoán phân biệt ban đầu"
        cells:
          ls:
            - { k: LS, t: "Bóc tách động mạch chủ, thuyên tắc phổi, viêm màng ngoài tim" }
            - { k: LS, t: "Tràn khí màng phổi, thủng thực quản, tiêu hóa, cơ xương khớp" }
          cls:
            - { k: CLS, t: "ECG, troponin, X quang ngực, siêu âm tim" }
            - { k: CLS, t: "Chụp cắt lớp mạch máu khi nghi bóc tách hoặc thuyên tắc phổi (TCVĐ)" }
  - title: "B. Tình trạng đe dọa tính mạng"
    columns:
      - { id: nhan, label: "Nhận diện", dot: red }
      - { id: huong, label: "Định hướng tiếp theo" }
    rows:
      - name: "ST chênh lên"
        cells:
          nhan:
            - { k: CLS, t: "ECG đạt tiêu chuẩn ở ≥ 2 chuyển đạo liên tiếp" }
          huong:
            - { k: CLS, t: "Tái tưới máu càng sớm càng tốt" }
            - { k: CLS, t: "Không chờ troponin để quyết định*" }
      - name: "Choáng tim"
        cells:
          nhan:
            - { k: LS, t: "Tụt huyết áp, chi lạnh, vã mồ hôi, nhịp nhanh, gallop T3" }
          huong:
            - { k: CLS, t: "Siêu âm tim; can thiệp ngay < 2 giờ" }
      - name: "Suy tim cấp, phù phổi cấp"
        cells:
          nhan:
            - { k: LS, t: "Khó thở, suy hô hấp, ran phổi" }
          huong:
            - { k: CLS, t: "X quang ngực, siêu âm tim; can thiệp ngay < 2 giờ" }
      - name: "Loạn nhịp, ngưng tim"
        cells:
          nhan:
            - { k: LS, t: "Nhịp rất nhanh, chậm, không đều; ngất" }
          huong:
            - { k: CLS, t: "Theo dõi ECG liên tục" }
      - name: "Biến chứng cơ học"
        cells:
          nhan:
            - { k: LS, t: "Âm thổi tâm thu mới" }
            - { k: LS, t: "Tam chứng Beck: tĩnh mạch cổ nổi, tụt huyết áp, tiếng tim mờ" }
          huong:
            - { k: CLS, t: "Siêu âm tim khẩn" }
      - name: "Đau kháng trị, thiếu máu lan rộng"
        cells:
          nhan:
            - { k: LS, t: "Đau ngực tái phát hoặc trơ với điều trị nội khoa" }
            - { k: CLS, t: "ST chênh xuống > 1 mm ở 6 chuyển đạo, kèm ST chênh lên aVR và/hoặc V1" }
          huong:
            - { k: CLS, t: "Can thiệp ngay < 2 giờ" }
      - name: "Bệnh cảnh đe dọa khác"
        cells:
          nhan:
            - { k: LS, t: "Đau xé đạt đỉnh ngay, mất mạch (TCVĐ)" }
            - { k: LS, t: "Khó thở đột ngột, giảm oxy máu" }
          huong:
            - { k: CLS, t: "Loại bóc tách động mạch chủ, thuyên tắc phổi" }
  - title: "C. Các trục phân loại"
    columns:
      - { id: nhom, label: "Các nhóm" }
      - { id: cancu, label: "Căn cứ phân loại" }
    rows:
      - name: "Thể lâm sàng"
        cells:
          nhom:
            - { t: "NMCT ST chênh lên; NMCT không ST chênh lên; đau thắt ngực không ổn định" }
          cancu:
            - { k: CLS, t: "ECG và động học troponin" }
      - name: "Giai đoạn trên ECG"
        cells:
          nhom:
            - { t: "Tối cấp (giờ đầu), cấp (ngày đầu), diễn tiến muộn" }
          cancu:
            - { k: CLS, t: "Biến đổi ST, T, sóng Q theo thời gian" }
      - name: "Vùng nhồi máu"
        cells:
          nhom:
            - { t: "Trước, bên, dưới, sau, thất phải" }
          cancu:
            - { k: CLS, t: "Chuyển đạo có biến đổi" }
      - name: "Suy bơm"
        cells:
          nhom:
            - { t: "Killip I đến IV" }
          cancu:
            - { k: LS, t: "Phổi, tĩnh mạch cổ, huyết động" }
      - name: "Nguy cơ khi không ST chênh lên"
        cells:
          nhom:
            - { t: "Rất cao, cao, thấp" }
          cancu:
            - { t: "Lâm sàng, ECG, troponin, điểm GRACE (ESC 2020)" }
      - name: "Tình trạng mạch vành"
        cells:
          nhom:
            - { t: "Có tắc nghẽn; không tắc nghẽn (MINOCA)" }
          cancu:
            - { k: CLS, t: "Chụp mạch vành: ngưỡng hẹp 50%" }
      - name: "Bối cảnh NMCT"
        sub: "Định nghĩa lần V"
        cells:
          nhom:
            - { t: "Nguyên phát, thứ phát, liên quan thủ thuật*" }
          cancu:
            - { t: "Cơ chế và hoàn cảnh xảy ra*" }
```

```matrix
title: "Bảng 2. Phân thể và tiêu chuẩn chẩn đoán"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
cellStyle: fill
tabs:
  - label: "Thể lâm sàng"
    sub: "ECG và troponin"
    default: true
    caption: "Chung cho 3 thể: đau thắt ngực kiểu mạch vành (sau xương ức, thắt, đè, lan cổ, hàm, vai, tay); ECG 12 chuyển đạo trong 10 phút (TCVĐ); dấu hiệu đe dọa tính mạng xem Bảng 1B; 5–10% NMCT cấp không tắc nghẽn mạch vành."
    layout: { head: 112, min: 760 }
    columns:
      - { id: stemi, label: "NMCT ST chênh lên", dot: red, highlight: true }
      - { id: nstemi, label: "NMCT không ST chênh lên", dot: amber }
      - { id: uap, label: "Đau thắt ngực không ổn định", dot: amber }
    rows:
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          stemi:
            - { k: LS, t: "Đau thường lúc nghỉ, đáp ứng kém với nitroglycerin" }
            - { k: LS, t: "Không tách được với NMCT không ST chênh lên bằng lâm sàng*" }
          nstemi:
            - { k: LS, t: "Đau thường lúc nghỉ, đáp ứng kém với nitroglycerin" }
          uap:
            - { k: LS, t: "Đau lúc nghỉ > 20 phút, hoặc mới khởi phát CCS ≥ III" }
            - { k: LS, t: "Hoặc tăng dần: dày hơn, lâu hơn, ngưỡng gắng sức thấp hơn" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          stemi:
            - { k: CLS, t: "ST chênh lên mới tại điểm J, ≥ 2 chuyển đạo liên tiếp, ≥ 1 mm ở mọi chuyển đạo trừ V2–V3 (ACC/AHA 2013)" }
            - { k: CLS, t: "V2–V3: nam ≥ 40 tuổi ≥ 2 mm; nam < 40 tuổi ≥ 2,5 mm; nữ ≥ 1,5 mm" }
            - { k: CLS, t: "Có block nhánh trái: điểm Sgarbossa ≥ 3" }
          nstemi:
            - { k: CLS, t: "Troponin động học, ≥ 1 trị số > bách phân vị 99, kèm ≥ 1 bằng chứng thiếu máu (Định nghĩa IV, 2018)" }
            - { k: CLS, t: "Có thể có ST chênh xuống ≥ 0,5 mm hoặc T đảo ≥ 1 mm, ≥ 2 chuyển đạo liên tiếp" }
            - { k: CLS, t: "hs-cTnT Elecsys, xác nhận: lúc 0 giờ ≥ 52 ng/L hoặc Δ 1 giờ ≥ 5 ng/L" }
          uap:
            - { k: CLS, t: "Không ST chênh lên; troponin không động học" }
            - { k: CLS, t: "Có thể có ST chênh xuống ≥ 0,5 mm hoặc T đảo ≥ 1 mm, ≥ 2 chuyển đạo liên tiếp" }
            - { k: CLS, t: "hs-cTnT Elecsys, loại trừ NMCT: 0 giờ < 5 ng/L, hoặc < 12 ng/L và Δ 1 giờ < 3 ng/L" }
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          stemi:
            - { t: "Killip, vùng nhồi máu" }
            - { t: "Giờ thứ mấy từ khi khởi phát" }
          nstemi:
            - { t: "Xác định chẩn đoán là đã thuộc nhóm nguy cơ cao trở lên" }
            - { t: "GRACE, TIMI" }
          uap:
            - { t: "Nguy cơ tùy tiêu chuẩn đi kèm" }
            - { t: "GRACE, TIMI" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          stemi:
            - { t: "Huyết khối trên mảng xơ vữa nứt vỡ" }
            - { t: "Thường tắc hoàn toàn* [bổ sung từ Bệnh học]" }
          nstemi:
            - { t: "Huyết khối trên mảng xơ vữa nứt vỡ" }
            - { t: "Thường hẹp gần hoàn toàn [bổ sung từ Bệnh học]" }
          uap:
            - { t: "Mảng xơ vữa mất ổn định" }
            - { t: "Co thắt mạch vành [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          stemi:
            - { k: CLS, t: "Viêm màng ngoài tim cũng gây ST chênh lên (TCVĐ)" }
            - { k: CLS, t: "Block nhánh trái, nhịp máy tạo nhịp che dấu hiệu*" }
          nstemi:
            - { k: CLS, t: "Troponin còn tăng ở viêm cơ tim, thuyên tắc phổi, nhiễm trùng huyết, suy thận" }
            - { k: CLS, t: "Bỏ sót nhồi máu thành sau khi không đo V7–V9*" }
          uap:
            - { k: CLS, t: "Lấy mẫu quá sớm, ECG đầu tiên bình thường" }
            - { k: LS, t: "Thể không điển hình: khó thở, khó tiêu, chóng mặt" }
  - label: "Nguy cơ"
    sub: "không ST chênh lên"
    caption: "Chỉ cần 1 tiêu chuẩn để xếp vào nhóm; xét từ nhóm rất cao trước (ESC 2020, Bảng 4.11)."
    layout: { head: 112, min: 640 }
    columns:
      - { id: ratcao, label: "Rất cao", dot: red, highlight: true }
      - { id: cao, label: "Cao", dot: amber }
      - { id: thap, label: "Thấp", dot: blue }
    rows:
      - name: "Tiêu chuẩn lâm sàng"
        cells:
          ratcao:
            - { k: LS, t: "Huyết động không ổn định, choáng tim, suy tim cấp do NMCT" }
            - { k: LS, t: "Đau ngực tái phát hoặc trơ với điều trị nội khoa" }
            - { k: LS, t: "Loạn nhịp đe dọa tính mạng, biến chứng cơ học" }
          cao:
            - { k: LS, t: "Ngưng tim được cứu sống, không ST chênh lên, không choáng tim" }
          thap:
            - { k: LS, t: "Không thỏa tiêu chuẩn của hai nhóm trên" }
      - name: "Tiêu chuẩn cận lâm sàng"
        cells:
          ratcao:
            - { k: CLS, t: "ST chênh xuống > 1 mm ở 6 chuyển đạo, kèm ST chênh lên aVR và/hoặc V1" }
          cao:
            - { k: CLS, t: "Xác định NMCT không ST chênh lên" }
            - { k: CLS, t: "Thay đổi động học ST-T mới" }
            - { k: CLS, t: "GRACE > 140" }
          thap: []
      - name: "Thời điểm can thiệp"
        cells:
          ratcao:
            - { t: "Ngay, < 2 giờ" }
          cao:
            - { t: "Sớm, < 24 giờ" }
          thap:
            - { t: "Chọn lọc" }
  - label: "Killip"
    sub: "mức suy bơm"
    caption: "Bài 4 dùng cho NMCT ST chênh lên."
    layout: { head: 112, min: 600 }
    columns:
      - { id: k1, label: "I", dot: blue }
      - { id: k2, label: "II", dot: amber }
      - { id: k3, label: "III", dot: red }
      - { id: k4, label: "IV", dot: red, highlight: true }
    rows:
      - name: "Tiêu chuẩn lâm sàng"
        cells:
          k1:
            - { k: LS, t: "Lâm sàng bình thường" }
          k2:
            - { k: LS, t: "Ran ẩm < 1/2 phổi, tĩnh mạch cổ nổi" }
            - { k: LS, t: "Có thể có gallop T3" }
          k3:
            - { k: LS, t: "Phù phổi cấp" }
          k4:
            - { k: LS, t: "Choáng tim" }
      - name: "Tử vong 30 ngày"
        cells:
          k1:
            - { t: "5,1%" }
          k2:
            - { t: "13,6%" }
          k3:
            - { t: "32,2%" }
          k4:
            - { t: "57,8%" }
  - label: "Vùng nhồi máu"
    sub: "theo chuyển đạo"
    caption: "V1–V6: vùng trước rộng."
    layout: { head: 92, min: 760 }
    columns:
      - { id: truocvach, label: "Trước vách, mỏm", dot: red }
      - { id: ben, label: "Mỏm, bên", dot: amber }
      - { id: duoi, label: "Dưới", dot: amber }
      - { id: sau, label: "Sau", dot: amber }
      - { id: thatphai, label: "Thất phải", dot: red }
    rows:
      - name: "Chuyển đạo"
        cells:
          truocvach:
            - { k: CLS, t: "V1–V3" }
          ben:
            - { k: CLS, t: "V4–V6" }
            - { k: CLS, t: "DI, aVL (trước bên)" }
          duoi:
            - { k: CLS, t: "DII, DIII, aVF" }
          sau:
            - { k: CLS, t: "V7, V8, V9" }
          thatphai:
            - { k: CLS, t: "V3R, V4R; ST chênh lên > 1 mm ở V4R" }
      - name: "Lưu ý"
        cells:
          truocvach: "chưa nêu"
          ben: "chưa nêu"
          duoi:
            - { k: CLS, t: "Đo thêm V3R, V4R" }
            - { k: LS, t: "Hay gây buồn nôn, nôn (TCVĐ)" }
          sau:
            - { k: CLS, t: "Có thể chỉ thấy ST chênh xuống ở V1–V3*" }
          thatphai:
            - { k: LS, t: "Tụt huyết áp, tĩnh mạch cổ nổi, phổi trong*" }
```

```matrix
title: "Bảng 3.1. NMCT cấp và bóc tách động mạch chủ ngực"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
columns:
  - { id: nmct, label: "NMCT cấp", dot: amber }
  - { id: bt, label: "Bóc tách động mạch chủ", dot: red }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      nmct:
        - { k: CLS, t: "Troponin động học kèm bằng chứng thiếu máu cục bộ" }
      bt:
        - { k: CLS, t: "Thấy bóc tách trên chụp cắt lớp mạch máu hoặc cộng hưởng từ (TCVĐ)" }
  - name: "Đặc điểm gợi ý"
    cells:
      nmct:
        - { k: LS, t: "Đau thắt, đè, tăng dần trong vài phút (TCVĐ)" }
        - { k: CLS, t: "Biến đổi ECG theo vùng tưới máu*" }
      bt:
        - { k: LS, t: "Đau xé, đạt đỉnh ngay, lan sau lưng (TCVĐ)" }
        - { k: LS, t: "Mất mạch, âm thổi hở van động mạch chủ (TCVĐ)" }
        - { k: CLS, t: "Trung thất dãn rộng trên X quang (TCVĐ)" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      nmct:
        - { k: CLS, t: "Troponin theo lưu đồ loại trừ, đúng loại xét nghiệm" }
      bt:
        - { k: CLS, t: "Chụp cắt lớp mạch máu không thấy bóc tách (TCVĐ)" }
        - { k: CLS, t: "Siêu âm tim qua thành ngực âm tính không đủ loại trừ (TCVĐ)" }
note: "ST chênh lên hoặc troponin tăng không loại được bóc tách, vì bóc tách có thể lan vào mạch vành. Dấu * cần kiểm chứng."
```

```matrix
title: "Bảng 3.2. NMCT ST chênh lên và viêm màng ngoài tim cấp"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
columns:
  - { id: stemi, label: "NMCT ST chênh lên", dot: red }
  - { id: vmnt, label: "Viêm màng ngoài tim cấp", dot: amber }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      stemi:
        - { k: CLS, t: "ST chênh lên đạt ngưỡng và troponin động học" }
      vmnt:
        - { t: "Ít nhất 2 trong 4: đau điển hình, tiếng cọ, ECG điển hình, tràn dịch màng tim mới*" }
  - name: "Đặc điểm gợi ý"
    cells:
      stemi:
        - { k: LS, t: "Đau đè ép, không đổi theo tư thế và hô hấp (TCVĐ)" }
        - { k: CLS, t: "ST chênh lên theo vùng giải phẫu mạch vành" }
      vmnt:
        - { k: LS, t: "Đau tăng khi nằm ngửa, hít sâu; giảm khi cúi ra trước (TCVĐ)" }
        - { k: LS, t: "Tiếng cọ màng ngoài tim (TCVĐ)" }
        - { k: CLS, t: "ST chênh lên lan tỏa, PR chênh xuống (TCVĐ)" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      stemi:
        - { k: CLS, t: "Chụp mạch vành không tắc chưa loại được NMCT (MINOCA)" }
      vmnt:
        - { t: "Thiếu tiếng cọ hoặc tràn dịch chưa loại được*" }
note: "Troponin tăng có ở cả hai nên không dùng đơn độc để phân biệt. Dấu * cần kiểm chứng."
```

```matrix
title: "Bảng 3.3. NMCT không ST chênh lên và thuyên tắc phổi cấp"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
columns:
  - { id: nstemi, label: "NMCT không ST chênh lên", dot: amber }
  - { id: ttp, label: "Thuyên tắc phổi", dot: red }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      nstemi:
        - { k: CLS, t: "Troponin động học kèm bằng chứng thiếu máu cục bộ" }
      ttp:
        - { k: CLS, t: "Huyết khối trên chụp cắt lớp mạch máu phổi" }
  - name: "Đặc điểm gợi ý"
    cells:
      nstemi:
        - { k: LS, t: "Đau kiểu thiếu máu cục bộ, lan cổ, hàm, tay" }
        - { k: CLS, t: "ST chênh xuống, T đảo" }
      ttp:
        - { k: LS, t: "Khó thở đột ngột, đau kiểu màng phổi, ho ra máu (TCVĐ)" }
        - { k: LS, t: "Yếu tố nguy cơ huyết khối, sưng một chân (TCVĐ)" }
        - { k: CLS, t: "Nhịp nhanh xoang, S1Q3T3 (TCVĐ)" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      nstemi:
        - { k: CLS, t: "Troponin theo lưu đồ loại trừ, đúng loại xét nghiệm" }
      ttp:
        - { t: "Xác suất lâm sàng thấp và D-dimer âm tính (TCVĐ, Bài 3)" }
note: "Troponin tăng và T đảo gặp được ở cả hai, không đủ để phân biệt."
```

```matrix
title: "Bảng 3.4. NMCT thứ phát và tổn thương cơ tim cấp không do thiếu máu"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
columns:
  - { id: thuphat, label: "NMCT thứ phát", dot: red }
  - { id: tonthuong, label: "Tổn thương cơ tim cấp", dot: amber }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      thuphat:
        - { k: CLS, t: "Tổn thương cơ tim cấp do mất cân bằng cung cầu oxy bởi một bệnh cấp khác*" }
        - { k: CLS, t: "Kèm bệnh vành tắc nghẽn không có biến cố cấp, và/hoặc rối loạn vận động vùng mới hay mất cơ tim sống*" }
      tonthuong:
        - { k: CLS, t: "Troponin tăng và/hoặc giảm, ≥ 1 trị số > bách phân vị 99 theo giới*" }
        - { t: "Không đủ tiêu chuẩn thiếu máu cục bộ của NMCT*" }
  - name: "Đặc điểm gợi ý"
    cells:
      thuphat:
        - { k: LS, t: "Thiếu máu nặng, loạn nhịp nhanh, tụt huyết áp, giảm oxy máu*" }
      tonthuong:
        - { k: LS, t: "Viêm cơ tim, suy thận, nhiễm trùng huyết, thuyên tắc phổi" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      thuphat:
        - { k: CLS, t: "Có bệnh lý mạch vành cấp thì xếp NMCT nguyên phát*" }
      tonthuong:
        - { k: CLS, t: "Có bằng chứng thiếu máu cục bộ thì đánh giá lại theo NMCT" }
note: "Một trị số troponin đơn độc không phân biệt được hai tình trạng. Dấu * cần kiểm chứng."
```

```matrix
title: "Bảng 4. Trình tự chẩn đoán và kết luận"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
layout: { head: 112, min: 760 }
sections:
  - title: "A. Trình tự từng bước"
    columns:
      - { id: pt, label: "Phương tiện" }
      - { id: cc, label: "Căn cứ quyết định" }
      - { id: ghi, label: "Ghi vào chẩn đoán" }
    rows:
      - name: "1. Xác định hội chứng"
        cells:
          pt:
            - { k: LS, t: "Bệnh sử, tiền căn, khám" }
            - { k: CLS, t: "ECG, troponin" }
          cc:
            - { t: "Đau kiểu mạch vành cấp kèm ECG hoặc troponin phù hợp" }
          ghi:
            - { t: "Hội chứng mạch vành cấp" }
      - name: "2. Diễn tiến"
        cells:
          pt:
            - { k: LS, t: "Hỏi lúc khởi phát hoặc lúc đau đổi tính chất" }
            - { k: CLS, t: "Động học ECG, troponin" }
          cc:
            - { t: "Mốc khởi phát triệu chứng" }
          ghi:
            - { t: "Giờ thứ mấy, hoặc ngày thứ mấy" }
      - name: "3. Phân thể"
        cells:
          pt:
            - { k: CLS, t: "ECG, hs-cTn theo lưu đồ" }
          cc:
            - { t: "ST chênh lên; nếu không, xét động học troponin" }
          ghi:
            - { t: "Một trong ba thể" }
      - name: "4. Mức độ"
        cells:
          pt:
            - { k: LS, t: "Khám phổi, huyết động" }
            - { k: CLS, t: "Chuyển đạo ECG, GRACE" }
          cc:
            - { t: "ST chênh lên: vùng và Killip" }
            - { t: "Không ST chênh lên: nhóm nguy cơ" }
          ghi:
            - { t: "Vùng, Killip hoặc nhóm nguy cơ" }
      - name: "5. Biến chứng"
        cells:
          pt:
            - { k: LS, t: "Khám tim phổi lặp lại" }
            - { k: CLS, t: "Theo dõi ECG, siêu âm tim" }
          cc:
            - { t: "Suy bơm, loạn nhịp, cơ học, viêm màng ngoài tim" }
          ghi:
            - { t: "Tên từng biến chứng" }
      - name: "6. Bệnh nguyên"
        cells:
          pt:
            - { k: CLS, t: "Chụp mạch vành" }
          cc:
            - { t: "Tổn thương thủ phạm, hoặc không hẹp ≥ 50%" }
          ghi:
            - { t: "Do xơ vữa, co thắt, bóc tách, hoặc MINOCA chưa rõ nguyên nhân" }
      - name: "7. Yếu tố thúc đẩy"
        cells:
          pt:
            - { k: LS, t: "Gắng sức, stress, dùng cocaine (TCVĐ)" }
            - { k: CLS, t: "Công thức máu, SpO2" }
          cc:
            - { t: "Có tăng nhu cầu hoặc giảm cung cấp oxy*" }
          ghi:
            - { t: "Thiếu máu, loạn nhịp nhanh, nhiễm trùng*" }
      - name: "8. Bệnh đồng mắc"
        cells:
          pt:
            - { k: LS, t: "Tiền căn, toa thuốc" }
            - { k: CLS, t: "Đường huyết, HbA1c, lipid máu, creatinin" }
          cc:
            - { t: "Bệnh ảnh hưởng điều trị và tiên lượng" }
          ghi:
            - { t: "Tăng huyết áp, đái tháo đường, bệnh thận mạn, COPD" }
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: khi, label: "Khi nghĩ đến" }
      - { id: xn, label: "Cận lâm sàng" }
      - { id: kq, label: "Kết quả định hướng" }
    rows:
      - name: "Xơ vữa huyết khối"
        cells:
          khi:
            - { k: LS, t: "Có yếu tố nguy cơ tim mạch" }
          xn:
            - { k: CLS, t: "Chụp mạch vành" }
            - { k: CLS, t: "Lipid máu, HbA1c" }
          kq:
            - { k: CLS, t: "Tắc hoặc hẹp, có huyết khối" }
      - name: "MINOCA"
        cells:
          khi:
            - { k: CLS, t: "NMCT nhưng không tổn thương hẹp ≥ 50%" }
          xn:
            - { k: CLS, t: "Cộng hưởng từ tim (TCVĐ)" }
            - { k: CLS, t: "Hình ảnh trong lòng mạch vành (IVUS, OCT)*" }
          kq:
            - { k: CLS, t: "Phân biệt NMCT thật với tổn thương cơ tim khác*" }
      - name: "Co thắt mạch vành"
        cells:
          khi:
            - { k: LS, t: "Đau lúc nghỉ, về đêm hoặc sáng sớm, người trẻ, hút thuốc (Bài 5)" }
          xn:
            - { k: CLS, t: "ECG trong cơn, Holter (Bài 5)" }
            - { k: CLS, t: "Nghiệm pháp acetylcholine hoặc ergonovine (Bài 5)" }
          kq:
            - { k: CLS, t: "ST chênh thoáng qua, co thắt khi kích thích" }
      - name: "Bóc tách mạch vành tự phát"
        cells:
          khi:
            - { k: LS, t: "Phụ nữ trẻ, ít yếu tố nguy cơ*" }
          xn:
            - { k: CLS, t: "Chụp mạch vành, IVUS hoặc OCT*" }
          kq:
            - { k: CLS, t: "Máu tụ trong thành hoặc lớp nội mạc bóc tách*" }
      - name: "Thuyên tắc mạch vành"
        cells:
          khi:
            - { k: LS, t: "Rung nhĩ, bệnh van tim, viêm nội tâm mạc*" }
          xn:
            - { k: CLS, t: "Siêu âm tim, ECG*" }
          kq:
            - { k: CLS, t: "Nguồn thuyên tắc trong buồng tim hoặc van*" }
      - name: "Mất cân bằng cung cầu"
        cells:
          khi:
            - { k: LS, t: "Có bệnh cảnh cấp khác đi kèm*" }
          xn:
            - { k: CLS, t: "Công thức máu, khí máu, chức năng tuyến giáp*" }
          kq:
            - { k: CLS, t: "Xác định tác nhân thúc đẩy*" }
note: "Mẫu câu: «NMCT cấp ST chênh lên vùng dưới, thất phải, giờ thứ 3, Killip II, biến chứng [..], nghĩ do [..], yếu tố thúc đẩy [..]; bệnh đồng mắc [..]». Không ST chênh lên: thay vùng và Killip bằng nhóm nguy cơ, điểm GRACE. Dấu * cần kiểm chứng."
```

### Ghi chú

**Nguồn đối chiếu**

- Bài 4 (Bảng 4.2–4.11, Killip, lưu đồ 0h/1h, Sơ đồ 4.4), Bài 5, và Bài 1, Bài 3 của TCVĐ.
- Định nghĩa toàn cầu lần V chia NMCT thành nguyên phát, thứ phát và liên quan thủ thuật, dùng bách phân vị 99 troponin theo giới. Theo yêu cầu trước của bạn, mình không tìm thêm.

**Điểm cần đối chiếu trong tài liệu**

- Bảng 4.3 ghi ST chênh xuống ≥ 0,5 mV; mình dùng 0,5 mm (0,05 mV) vì đơn vị có vẻ in sai*.
- Bảng 4.3 cho ST chênh lên trái chiều ≥ 5 mm là 1 điểm, còn Sgarbossa gốc là 2 điểm*.
- Bảng 4.8 (GRACE) giống tỉ số chênh hơn là điểm số, và nguy cơ tăng khi huyết áp tâm thu **giảm**, không phải tăng*.
- Bảng 4.10 (ESC 2015) có nhóm nguy cơ trung bình, Bảng 4.11 (ESC 2020) không có; mình dùng 4.11. Lời giải thích ở lượt trước của mình chỗ này chưa rõ.
- Lưu đồ 0h/1h không ghi đơn vị; mình ghi ng/L*.
- D-dimer: Bài 1 (TCVĐ) nói bình thường là giúp loại trừ, Bài 3 yêu cầu xác suất thấp; mình theo Bài 3.

**Danh mục cần kiểm chứng**

- Bảng 1 – B và C: không chờ troponin; phân loại theo Định nghĩa lần V.
- Bảng 2 – thể lâm sàng, vùng nhồi máu: mọi mục có `*`. Ngưỡng loại trừ chỉ bằng trị số < 5 ng/L còn cần đau đã > 3 giờ*.
- Bảng 3.2 và 3.4: tiêu chuẩn viêm màng ngoài tim, NMCT thứ phát, tổn thương cơ tim.
- Bảng 4: yếu tố thúc đẩy, bóc tách và thuyên tắc mạch vành.

**Thể không lập cột:** NMCT liên quan thủ thuật, NMCT biểu hiện bằng đột tử, NMCT trên nền máy tạo nhịp. Bài 4 cũng không nêu tỉ số khả dĩ.

**Bước tiếp theo:** đối chiếu toàn văn Định nghĩa lần V trước khi học thuộc Bảng 3.4.


## Ý nghĩa CLS

Mình đọc lại hai skill trong project để làm đúng theo mẫu.

Dưới đây là Bảng 5 (hoàn tất phần 1) và toàn bộ phần 2 «Nhận bệnh và theo dõi».

⚠️ Giáo trình điều trị ghi enoxaparin **«1 mg/kg/giờ mỗi 12 giờ»**. Đây là lỗi đơn vị, đúng phải là **1 mg/kg mỗi 12 giờ**.

## Cận lâm sàng theo vai trò

```matrix
title: "Bảng 5. Cận lâm sàng theo vai trò"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [cls]
layout: { head: 92, min: 640 }
sections:
  - title: "Xét nghiệm"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Điện tâm đồ 12 chuyển đạo"
        cells:
          y:
            - { cls: cd, t: "Có ST chênh lên đạt ngưỡng? Ở ≥ 2 chuyển đạo liên tiếp → NMCT ST chênh lên, tái tưới máu khẩn" }
            - { cls: md, t: "Vùng nào, có thất phải? NMCT vùng dưới đo V3R, V4R; ST chênh > 1 mm ở V4R → gợi ý NMCT thất phải" }
            - { cls: md, t: "Nguy cơ rất cao? ST chênh xuống > 1 mm ở 6 chuyển đạo kèm ST chênh lên aVR, V1 → can thiệp < 2 giờ" }
            - { cls: pb, t: "NMCT hay viêm màng ngoài tim? ST chênh lan tỏa, PR chênh xuống → nghĩ viêm màng ngoài tim" }
            - { cls: td, t: "Tiêu sợi huyết có thành công? ST giảm chênh > 50% sau 60–90 phút; không đạt → chụp mạch ngay" }
          thay:
            - { t: "Biến đổi theo thời gian, cần đo lặp lại khi đau hoặc loạn nhịp" }
            - { t: "Block nhánh trái làm khó đọc: dùng tiêu chuẩn Sgarbossa" }
      - name: "Troponin tim độ nhạy cao"
        cells:
          y:
            - { cls: cd, t: "Có tổn thương cơ tim cấp? Tăng và/hoặc giảm, > bách phân vị 99 → cùng bằng chứng thiếu máu xác định NMCT" }
            - { cls: pb, t: "NMCT không ST chênh lên hay đau thắt ngực không ổn định? Có động học → NMCT; không → đau thắt ngực không ổn định" }
            - { cls: lt, t: "Loại được NMCT cấp? cTnT Elecsys 0 giờ < 5 ng/L, hoặc < 12 và Δ 1 giờ < 3 → loại theo lưu đồ 0h/1h; không loại đau thắt ngực không ổn định" }
            - { cls: md, t: "Tiên lượng ra sao? Troponin tăng càng cao → nguy cơ tử vong do tim càng cao" }
          thay:
            - { t: "Chưa phát hiện được trong 1–2 giờ đầu; lưu đồ 3 giờ yêu cầu lặp lại nếu đau < 6 giờ" }
            - { t: "Ngưỡng riêng từng bộ xét nghiệm; cTnT có thể tăng do tổn thương cơ xương" }
      - name: "CK-MB"
        cells:
          y:
            - { cls: td, t: "Có tái nhồi máu? Đã giảm rồi tăng trở lại → đối chiếu ECG, đánh giá lại mạch vành" }
          thay:
            - { t: "Độ nhạy và độ đặc hiệu kém hơn troponin" }
      - name: "SpO2, khí máu động mạch"
        cells:
          y:
            - { cls: md, t: "Có giảm oxy máu? SpO2 < 90% hoặc PaO2 < 60 mmHg → thở oxy" }
          thay: "chưa nêu"
      - name: "Đông máu (aPTT, INR)"
        cells:
          y:
            - { cls: td, t: "Heparin không phân đoạn đủ liều? Sau tiêu sợi huyết, aPTT 1,5–2 lần chứng → chỉnh tốc độ truyền" }
            - { t: "Đang dùng kháng vitamin K? INR cao → tăng thận trọng về chảy máu khi làm thủ thuật*" }
          thay: "chưa nêu"
      - name: "Lipid máu"
        cells:
          y:
            - { cls: nn, t: "Có rối loạn lipid góp phần xơ vữa? LDL-C tăng → ghi bệnh đồng mắc, điều trị" }
            - { cls: td, t: "Đạt đích chưa? LDL-C ≥ 70 mg/dL dù statin cường độ cao → xét thêm ezetimibe" }
          thay:
            - { t: "Lấy lúc đói, tốt nhất trong 24 giờ đầu" }
      - name: "Đường huyết, HbA1c"
        cells:
          y:
            - { cls: nn, t: "Có đái tháo đường đi kèm? Đường huyết, HbA1c tăng → ghi bệnh đồng mắc*" }
            - { cls: td, t: "Đường huyết có cần kiểm soát? > 180 mg/dL → cân nhắc điều trị, tránh < 70 mg/dL" }
          thay:
            - { t: "Không kiểm soát quá chặt ở người lớn tuổi, nhiều bệnh kèm" }
      - name: "TSH, FT4"
        cells:
          y:
            - { cls: nn, t: "Cường giáp có thúc đẩy thiếu máu cục bộ? TSH thấp, FT4 cao → xử trí yếu tố thúc đẩy*" }
          thay: "chưa nêu"
      - name: "D-dimer"
        cells:
          y:
            - { cls: pb, t: "Có cần tìm thuyên tắc phổi? Xét khi nguy cơ trung bình–thấp, hoặc X quang bình thường mà giảm oxy máu" }
            - { cls: lt, t: "Loại được thuyên tắc phổi? Âm tính khi xác suất lâm sàng thấp → ít cần tìm thêm*" }
          thay:
            - { t: "Cũng tăng trong tình trạng viêm, không đặc hiệu" }
  - title: "Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Chụp mạch vành"
        cells:
          y:
            - { cls: cd, t: "Có tổn thương thủ phạm? Tắc, hẹp, huyết khối → xác nhận NMCT, can thiệp" }
            - { cls: md, t: "Tổn thương lan rộng đến đâu? Thân chung, nhiều nhánh, điểm SYNTAX → chọn can thiệp hoặc bắc cầu" }
            - { cls: nn, t: "Cơ chế nào? Huyết khối trên mảng xơ vữa, bóc tách, co thắt → hướng điều trị nguyên nhân" }
            - { cls: pb, t: "Có tắc nghẽn không? Không hẹp ≥ 50% → hướng MINOCA, khảo sát thêm" }
          thay:
            - { t: "Mạch vành không tắc nghẽn không loại NMCT" }
            - { t: "Đang dùng metformin hoặc ức chế SGLT2: kiểm chức năng thận ít nhất sau 3 ngày chụp" }
      - name: "Siêu âm tim"
        cells:
          y:
            - { cls: cd, t: "Có thiếu máu cục bộ khi ECG không điển hình? Rối loạn vận động vùng mới → ủng hộ chẩn đoán" }
            - { cls: md, t: "Suy bơm hay biến chứng cơ học? EF < 40%, hở hai lá cấp, thủng vách, tràn dịch → xử trí theo tổn thương" }
            - { cls: pb, t: "Nguyên nhân đau ngực khác? Bóc tách động mạch chủ, tràn dịch màng tim, thuyên tắc phổi nặng → đổi hướng" }
            - { cls: td, t: "Chức năng thất trái hồi phục chưa? Đánh giá lại EF sau 8–12 tuần nếu trước đó giảm → chỉnh điều trị" }
          thay:
            - { t: "Không kết luận được: cân nhắc cộng hưởng từ tim (tài liệu nêu ở mạch vành mạn)" }
      - name: "X quang ngực"
        cells:
          y:
            - { cls: md, t: "Có sung huyết phổi? Tái phân bố mạch máu, phù mô kẽ hoặc phế nang → suy tim cấp*" }
            - { cls: pb, t: "Đau ngực do phổi hay động mạch chủ? Tràn khí, đông đặc, trung thất dãn rộng → đổi hướng*" }
          thay: "chưa nêu"
      - name: "Hình ảnh trong lòng mạch (IVUS, OCT)"
        cells:
          y:
            - { cls: nn, t: "Nứt vỡ mảng xơ vữa, bóc tách hay máu tụ trong thành? Hình thái thành mạch → xác định cơ chế*" }
          thay: "chưa nêu"
      - name: "Cộng hưởng từ tim"
        cells:
          y:
            - { cls: pb, t: "NMCT hay viêm cơ tim, Takotsubo? Kiểu ngấm thuốc muộn → phân biệt*" }
            - { cls: nn, t: "Nguyên nhân của MINOCA là gì? Phân bố tổn thương cơ tim → định hướng cơ chế*" }
          thay: "chưa nêu"
      - name: "Cắt lớp mạch máu ngực"
        cells:
          y:
            - { cls: pb, t: "Bóc tách động mạch chủ hay thuyên tắc phổi? Nội mạc bóc tách hoặc huyết khối → đổi hướng xử trí*" }
          thay: "chưa nêu"
  - title: "Nội soi và thăm dò chức năng"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "ECG gắng sức"
        cells:
          y:
            - { cls: pb, t: "Đau ngực nguy cơ thấp có do mạch vành? Hết đau, troponin âm tính, GRACE < 140: ST thay đổi khi gắng sức → khảo sát mạch vành" }
          thay:
            - { t: "Chống chỉ định: NMCT cấp trong 2 ngày, đau thắt ngực không ổn định nguy cơ trung bình–cao chưa điều trị, suy tim hoặc loạn nhịp có triệu chứng" }
            - { t: "Chống chỉ định: hẹp chủ nặng, thuyên tắc phổi, viêm cơ tim, viêm màng ngoài tim, bóc tách động mạch chủ cấp" }
            - { t: "Block nhánh trái, máy tạo nhịp, WPW, digitalis: dùng thăm dò hình ảnh gắng sức*" }
      - name: "Holter ECG"
        cells:
          y:
            - { cls: nn, t: "Đau lúc nghỉ có do co thắt? ST chênh thoáng qua trong cơn → gợi ý co thắt mạch vành" }
          thay:
            - { t: "Không thay thế nghiệm pháp gắng sức" }
      - name: "Nghiệm pháp gây co thắt (acetylcholine, ergonovine)"
        cells:
          y:
            - { cls: nn, t: "Xác định co thắt mạch vành? Gây được co thắt khi chụp mạch → xác nhận cơ chế" }
          thay:
            - { t: "Thực hiện trong chụp mạch xâm lấn; cần loại hẹp cố định" }
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Hồng cầu"
        cells:
          y:
            - { cls: nn, t: "Thiếu máu có thúc đẩy thiếu máu cơ tim? Hb giảm → tìm nguyên nhân, xét NMCT thứ phát*" }
            - { cls: td, t: "Có chảy máu do thuốc chống huyết khối? Hb giảm dần → tìm nguồn chảy máu, rà thuốc*" }
          thay: "chưa nêu"
      - name: "Bạch cầu"
        cells:
          y:
            - { cls: nn, t: "Có nhiễm trùng thúc đẩy? Bạch cầu tăng kèm sốt, ổ nhiễm → xử trí ổ nhiễm*" }
          thay: "chưa nêu"
      - name: "Tiểu cầu"
        cells:
          y:
            - { cls: td, t: "Giảm tiểu cầu do heparin hoặc ức chế GP IIb/IIIa? Giảm so với trước điều trị → đánh giá lại thuốc*" }
          thay: "chưa nêu"
  - title: "Đánh giá chức năng gan"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "AST, ALT"
        cells:
          y:
            - { cls: td, t: "Gan có dung nạp statin cường độ cao? Tăng rõ so với nền → xét lại statin*" }
          thay: "chưa nêu"
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Creatinin, eGFR"
        cells:
          y:
            - { cls: md, t: "Chức năng thận làm tăng nguy cơ không? Creatinin là biến số của GRACE → phân tầng nguy cơ" }
            - { t: "Cần đổi thuốc chống đông? eGFR < 30 mL/phút/1,73 m² → giảm liều enoxaparin, không dùng fondaparinux" }
            - { cls: td, t: "Có tổn thương thận sau chụp mạch? Creatinin tăng so với nền → rà thuốc và thể tích*" }
          thay: "chưa nêu"
      - name: "Kali, magie"
        cells:
          y:
            - { cls: nn, t: "Điện giải có thúc đẩy loạn nhịp thất? Kali ngoài 4,5–5 mmol/L hoặc magie thấp → điều chỉnh" }
          thay: "chưa nêu"
note: "Dấu * cần kiểm chứng. Mục không có chấm là mục không thuộc sáu vai trò."
```

### Ghi chú

- **Đính chính:** trong `/mnt/project` không có giáo trình TCVĐ, nên các chỗ mình ghi «(TCVĐ)» ở những bảng trước chưa được đối chiếu. Bạn hãy coi chúng như mục `*`. Riêng bảng này mình đã thay bằng `*` hoặc nguồn có trong project.
- **Nguồn:** Chẩn đoán Nội khoa (chủ yếu Bài 4, thêm bài mạch vành mạn) và Điều trị Nội khoa.
- **Phần 2:** skill `nhan-benh-theo-doi` cũng đã đổi, ví dụ cột thứ ba nay là «Nghĩ đến». Nếu bạn muốn, mình làm lại phần 2 cho khớp.

## Phần 2: Nhận bệnh và theo dõi

**A. Rà soát chẩn đoán chuyển đến**

1. Đúng là hội chứng mạch vành cấp không? → Bảng 1A.
2. Có đang đe dọa tính mạng không? → Bảng 1B.
3. Thể nào? → Bảng 2, tab «Thể lâm sàng».
4. Mức độ, vùng, nguy cơ? → Bảng 2, tab «Nguy cơ», «Killip», «Vùng nhồi máu».
5. Giờ thứ mấy, đã tái tưới máu lúc nào? → Bảng 4A.
6. Nguyên nhân và yếu tố thúc đẩy? → Bảng 4B, Bảng 5.
7. Đã loại chẩn đoán nguy hiểm khác chưa? → Bảng 3.1–3.4.
8. Bệnh đồng mắc nào đổi điều trị? → Bảng 4A.

```matrix
title: "Bảng 1. Rà soát bất thường khi nhận bệnh"
layout: { head: 92, min: 640 }
sections:
  - title: "Lâm sàng"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Sinh hiệu, nước tiểu"
        cells:
          do:
            - { t: "Huyết áp, mạch ổn; nước tiểu đủ*" }
          bat:
            - { t: "Huyết áp tâm thu < 90 mmHg, chi lạnh, thiểu niệu: xử trí ngay" }
            - { t: "Nhịp rất nhanh, chậm hoặc không đều" }
          bc:
            - { t: "Bệnh: choáng tim, loạn nhịp, NMCT thất phải" }
            - { t: "Điều trị: nitrate, chẹn beta, morphin, chảy máu" }
      - name: "Triệu chứng chính"
        cells:
          do:
            - { t: "Hết đau ngực, hết khó thở" }
          bat:
            - { t: "Đau tái phát hoặc không giảm: đo ECG ngay" }
            - { t: "Đau đổi tính chất, tăng khi nằm, hít sâu" }
          bc:
            - { t: "Bệnh: tái nhồi máu, viêm màng ngoài tim, biến chứng cơ học" }
            - { t: "Điều trị: huyết khối trong stent*" }
      - name: "Dấu khám"
        cells:
          do:
            - { t: "Phổi trong dần, không âm thổi mới" }
          bat:
            - { t: "Âm thổi mới, tĩnh mạch cổ nổi, tiếng tim mờ: siêu âm khẩn" }
            - { t: "Ran ẩm tăng, gallop T3" }
          bc:
            - { t: "Bệnh: hở hai lá, thủng vách, vỡ thành tự do, suy bơm" }
            - { t: "Điều trị: quá tải dịch*" }
      - name: "Ống thông, dẫn lưu, chỗ chọc mạch"
        cells:
          do:
            - { t: "Chỗ chọc khô, mạch ngọn chi rõ*" }
          bat:
            - { t: "Máu tụ lan, mất mạch ngọn chi, đau lưng kèm tụt huyết áp: xử trí ngay*" }
          bc:
            - { t: "Điều trị: chảy máu, giả phình, tắc mạch, xuất huyết sau phúc mạc*" }
      - name: "Hô hấp, cơ quan khác"
        cells:
          do:
            - { t: "SpO2 ≥ 90% khí trời" }
          bat:
            - { t: "Yếu liệt, đổi tri giác, đau đầu dữ dội: nghĩ xuất huyết não, xử trí ngay*" }
            - { t: "Tiêu phân đen, nôn máu" }
            - { t: "Khó thở mới sau dùng ticagrelor" }
          bc:
            - { t: "Bệnh: phù phổi, đột quỵ do huyết khối buồng tim*" }
            - { t: "Điều trị: chảy máu, khó thở do ticagrelor" }
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Hồng cầu, tiểu cầu"
        cells:
          do:
            - { t: "Hb, tiểu cầu ổn định so với nền*" }
          bat:
            - { t: "Hb giảm dần, tiểu cầu giảm nhiều*" }
          bc:
            - { t: "Điều trị: chảy máu, giảm tiểu cầu do heparin hoặc GP IIb/IIIa*" }
      - name: "Bạch cầu"
        cells:
          do:
            - { t: "Giảm dần về bình thường*" }
          bat:
            - { t: "Tăng lại kèm sốt*" }
          bc:
            - { t: "Bệnh: viêm màng ngoài tim*" }
            - { t: "Điều trị: nhiễm trùng đường truyền, viêm phổi mắc phải*" }
  - title: "Đánh giá chức năng gan"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "AST, ALT"
        cells:
          do:
            - { t: "Giảm dần hoặc ổn định*" }
          bat:
            - { t: "Tăng cao mới*" }
          bc:
            - { t: "Bệnh: gan sung huyết hoặc thiếu máu do choáng*" }
            - { t: "Điều trị: statin*" }
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Creatinin, eGFR"
        cells:
          do:
            - { t: "Ổn định so với nền*" }
          bat:
            - { t: "Creatinin tăng, eGFR < 30: rà liều thuốc ngay" }
          bc:
            - { t: "Bệnh: giảm tưới máu thận*" }
            - { t: "Điều trị: thuốc cản quang, lợi tiểu, ức chế men chuyển*" }
      - name: "Kali, magie"
        cells:
          do:
            - { t: "Kali 4,5–5 mmol/L" }
          bat:
            - { t: "Kali hoặc magie thấp kèm ngoại tâm thu thất: bù ngay" }
            - { t: "Kali tăng" }
          bc:
            - { t: "Điều trị: lợi tiểu, kháng aldosterone, ức chế men chuyển*" }
  - title: "Hình ảnh học"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Siêu âm tim"
        cells:
          do:
            - { t: "Vận động vùng và EF cải thiện*" }
          bat:
            - { t: "Dịch màng tim gây chèn ép, thủng vách, đứt cơ nhú: hội chẩn phẫu thuật ngay" }
            - { t: "EF < 40%" }
          bc:
            - { t: "Bệnh: biến chứng cơ học, rối loạn chức năng thất trái" }
            - { t: "Điều trị: tràn máu màng tim do thủng mạch vành*" }
      - name: "X quang ngực"
        cells:
          do:
            - { t: "Sung huyết phổi giảm*" }
          bat:
            - { t: "Phù phổi tăng, bóng tim to nhanh*" }
          bc:
            - { t: "Bệnh: suy tim cấp, tràn dịch màng tim*" }
            - { t: "Điều trị: quá tải dịch*" }
  - title: "Xét nghiệm"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bat, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Điện tâm đồ"
        cells:
          do:
            - { t: "ST giảm chênh > 50% sau tái tưới máu, rồi về đẳng điện" }
          bat:
            - { t: "Nhanh thất, rung thất, block nhĩ thất độ II Mobitz II hoặc độ III: xử trí ngay" }
            - { t: "ST chênh lại: chụp mạch ngay" }
            - { t: "Rung nhĩ mới" }
          bc:
            - { t: "Bệnh: tái nhồi máu, loạn nhịp, viêm màng ngoài tim" }
            - { t: "Điều trị: nhịp chậm do chẹn beta*" }
      - name: "Troponin, CK-MB"
        cells:
          do:
            - { t: "Qua đỉnh rồi giảm dần" }
          bat:
            - { t: "Tăng trở lại sau khi đã giảm: đối chiếu đau và ECG ngay" }
          bc:
            - { t: "Bệnh: tái nhồi máu" }
            - { t: "Điều trị: nhồi máu quanh thủ thuật*" }
      - name: "Đông máu"
        cells:
          do:
            - { t: "aPTT trong đích khi truyền heparin" }
          bat:
            - { t: "aPTT vượt đích kèm chảy máu: ngưng truyền, đánh giá ngay*" }
          bc:
            - { t: "Điều trị: quá liều chống đông*" }
note: "Theo dõi bằng phương tiện nào: xem các mục «Theo dõi» ở Bảng 5. Dấu * cần kiểm chứng."
```

```matrix
title: "Bảng 2. Không đỡ và rà phác đồ"
layout: { head: 92, min: 640 }
sections:
  - title: "1. Vì sao không đỡ"
    columns:
      - { id: goiy, label: "Gợi ý" }
      - { id: lam, label: "Việc cần làm" }
    rows:
      - name: "Sai chẩn đoán"
        cells:
          goiy:
            - { t: "Đau xé, mất mạch, hoặc khó thở đột ngột" }
            - { t: "Troponin không động học, ECG không theo vùng" }
          lam:
            - { t: "Ngưng thêm thuốc chống huyết khối khi nghi bóc tách, chụp cắt lớp khẩn*" }
            - { t: "Rà lại Bảng 3.1–3.4" }
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          goiy:
            - { t: "Đau dai dẳng, ST không giảm" }
            - { t: "Chưa tái tưới máu hoặc tái tưới máu không hoàn toàn" }
          lam:
            - { t: "Đo ECG, hội chẩn can thiệp và chụp mạch ngay" }
      - name: "Biến chứng mới"
        cells:
          goiy:
            - { t: "Tụt huyết áp, phù phổi, đau lại, âm thổi mới" }
            - { t: "Loạn nhịp, chảy máu" }
          lam:
            - { t: "Siêu âm tim khẩn, theo dõi ECG liên tục" }
            - { t: "Choáng tim: noradrenalin, dobutamin giữ huyết áp tâm thu > 90 mmHg, can thiệp sớm" }
      - name: "Điều trị chưa đủ"
        cells:
          goiy:
            - { t: "Thiếu thuốc nền, sai liều, trễ giờ dùng" }
          lam:
            - { t: "Đối chiếu y lệnh với phần rà phác đồ, bổ sung nếu không chống chỉ định" }
  - title: "2. Rà phác đồ"
    columns:
      - { id: kiem, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          kiem:
            - { t: "STEMI: giờ khởi phát, đã can thiệp hay tiêu sợi huyết" }
            - { t: "Không ST chênh lên: nhóm nguy cơ, hạn can thiệp < 2 giờ hoặc < 24 giờ" }
          sua:
            - { t: "STEMI ≤ 12 giờ chưa tái tưới máu → can thiệp thì đầu; không làm được thì tiêu sợi huyết nếu không chống chỉ định" }
            - { t: "Tiêu sợi huyết thất bại → chụp mạch ngay, không lặp lại thuốc" }
            - { t: "Tiêu sợi huyết thành công → chụp mạch trong 2–24 giờ" }
            - { t: "Không ST chênh lên mà có y lệnh tiêu sợi huyết → hủy" }
      - name: "Thuốc chính: kháng tiểu cầu"
        cells:
          kiem:
            - { t: "Aspirin: nạp 150–300 mg, duy trì 75–100 mg/ngày" }
            - { t: "Ticagrelor: nạp 180 mg, rồi 90 mg × 2/ngày" }
            - { t: "Clopidogrel khi can thiệp: nạp 600 mg, rồi 75 mg/ngày" }
            - { t: "Prasugrel (can thiệp): nạp 60 mg, rồi 10 mg/ngày; ≤ 60 kg dùng 5 mg" }
          sua:
            - { t: "Thiếu một trong hai thuốc, không chống chỉ định → bổ sung" }
            - { t: "Tiền căn đột quỵ mà dùng prasugrel → đổi thuốc" }
            - { t: "Đã tiêu sợi huyết mà dùng ticagrelor hoặc prasugrel trước 48 giờ → dùng clopidogrel" }
      - name: "Thuốc chính: chống đông"
        cells:
          kiem:
            - { t: "Enoxaparin không ST chênh lên: 1 mg/kg tiêm dưới da mỗi 12 giờ" }
            - { t: "Fondaparinux: 2,5 mg/ngày" }
            - { t: "Heparin không ST chênh lên: 60 IU/kg (tối đa 4.000), rồi 12 IU/kg/giờ (tối đa 1.000/giờ)" }
            - { t: "Giờ liều cuối, loại đang dùng" }
          sua:
            - { t: "eGFR < 30 → giảm enoxaparin còn 1 mg/kg/24 giờ, không dùng fondaparinux" }
            - { t: "≥ 75 tuổi có tiêu sợi huyết → enoxaparin không bolus, 0,75 mg/kg mỗi 12 giờ" }
            - { t: "Đang fondaparinux mà đi can thiệp → thêm heparin không phân đoạn 85 đơn vị/kg" }
      - name: "Dịch và hỗ trợ cơ quan"
        cells:
          kiem:
            - { t: "SpO2, huyết áp, tổng dịch vào ra" }
            - { t: "Nitrate đang truyền, NMCT thất phải" }
          sua:
            - { t: "Huyết áp tâm thu < 90, NMCT thất phải, hoặc ức chế PDE5 trong 24 giờ → ngưng nitrate" }
            - { t: "Thở oxy mà SpO2 ≥ 90%, không suy hô hấp → ngưng oxy thường quy" }
            - { t: "NMCT thất phải tụt huyết áp → bù dịch thận trọng, tránh lợi tiểu*" }
      - name: "Thuốc nền và tương tác"
        cells:
          kiem:
            - { t: "Statin: atorvastatin 40–80 mg hoặc rosuvastatin 20–40 mg" }
            - { t: "Chẹn beta, ức chế men chuyển hoặc ức chế thụ thể, kháng aldosterone" }
            - { t: "Ức chế bơm proton, thuốc chống đông uống, NSAID" }
          sua:
            - { t: "Suy tim cấp, nguy cơ choáng, PR > 0,24 giây, block độ II–III, hen đang hoạt động → hoãn chẹn beta" }
            - { t: "Đang dùng NSAID hoặc nifedipin tác dụng nhanh → ngưng" }
            - { t: "EF ≤ 40% thiếu thuốc nền → bổ sung khi ổn định" }
            - { t: "Suy thận hoặc tăng kali → không dùng kháng aldosterone" }
            - { t: "Nguy cơ xuất huyết tiêu hóa cao chưa bảo vệ → thêm ức chế bơm proton" }
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          kiem:
            - { t: "Kết quả chụp mạch, vị trí stent, đường vào" }
            - { t: "Tổn thương còn lại, kế hoạch can thiệp tiếp hoặc bắc cầu" }
          sua:
            - { t: "Thiếu tường trình thủ thuật → yêu cầu nơi chuyển gửi bổ sung*" }
            - { t: "Thân chung hoặc nhiều nhánh chưa có kế hoạch → hội chẩn tim mạch can thiệp, phẫu thuật" }
      - name: "Mốc và người quyết định"
        cells:
          kiem:
            - { t: "Giờ khởi phát, giờ liều nạp, giờ tái tưới máu" }
            - { t: "Ai quyết định can thiệp, hạn đánh giá lại" }
          sua:
            - { t: "Không rõ đã cho liều nạp chưa → xác nhận với nơi chuyển trước khi cho thêm*" }
            - { t: "Quá hạn can thiệp → báo ngay người quyết định*" }
note: "Theo dõi đáp ứng: xem Bảng 5. Dấu * cần kiểm chứng."
```

### Ghi chú

**Nguồn:** Chẩn đoán Nội khoa, Bài 4; Điều trị Nội khoa, Bài 3; TCVĐ ở các mục có ghi.

**Điểm cần đối chiếu trong tài liệu**

- Magie ghi «> 2 mmol/L», nhiều khả năng là **2 mg/dL**\*; trong bảng mình không ghi ngưỡng.
- CK-MB ghi về bình thường sau 24–36 giờ, các tài liệu khác thường là 48–72 giờ\*.
- Atorvastatin: Bảng 3.3 ghi 40 mg, phần khác ghi 40–80 mg; mình chọn 40–80 mg.
- Clopidogrel: liều nạp 600 mg khi can thiệp, 300 mg khi không tái tưới máu. Với tiêu sợi huyết sách không nêu liều\*.
- Eptifibatid truyền ghi theo µg/phút, đúng ra là µg/kg/phút\*.
- Lưu đồ 0h/1h không ghi đơn vị; mình dùng ng/L\*.

**Cần kiểm chứng:** mọi mục có `*`, nhất là Bảng 5 phần tổng phân tích máu và hình ảnh trong lòng mạch, cùng Bảng 1 phần 2 về biến chứng do điều trị.

Khi có ca thật, bạn gửi giấy chuyển viện và y lệnh (đã xóa họ tên, số hồ sơ, địa chỉ), mình sẽ rà trực tiếp theo hai bảng này.
