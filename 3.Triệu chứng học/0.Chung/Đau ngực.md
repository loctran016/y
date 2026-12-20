## Tiếp cận đau ngực

```matrix
title: "Đau ngực: bản đồ cơ quan × cơ chế"
note: "Mục không gắn thẻ: sách Tiếp cận vấn đề, Bài 1. [CĐn]: sách Chẩn đoán, bài n."
cellStyle: fill
legend: [a, n]
courseLabels: { a: "Nguy hiểm, cần loại trừ ngay", n: "Sách chưa xếp mức" }
tabs:
  - label: "Tim"
    sub: "mạch vành, màng tim, cơ, van"
    default: true
    sections:
      - title: "1. Động mạch vành"
        columns:
          - { id: tac, label: "Tắc / hẹp" }
          - { id: khong-tac, label: "Không tắc nghẽn" }
          - { id: boc-tach, label: "Bóc tách / phình" }
          - { id: viem, label: "Viêm" }
        rows:
          - name: "Động mạch vành"
            cells:
              tac:
                - { c: a, t: "HCMVC: NMCT ST chênh lên, NMCT không ST chênh lên, ĐTN không ổn định" }
                - { c: n, t: "HC mạch vành mạn (ĐTN ổn định)" }
              khong-tac:
                - { c: a, t: "MINOCA, 5–10% NMCT cấp [CĐ4]" }
                - { c: n, t: "ĐTN do co thắt mạch vành (Prinzmetal) [CĐ5]" }
                - { c: n, t: "ĐTN do vi mạch [CĐ5]" }
              boc-tach: "chưa nêu"
              viem: "chưa nêu"
      - title: "2. Màng ngoài tim"
        columns:
          - { id: viem, label: "Viêm" }
          - { id: tran, label: "Tràn dịch / khí" }
          - { id: u, label: "U" }
        rows:
          - name: "Màng ngoài tim"
            cells:
              viem:
                - { c: n, t: "Viêm màng ngoài tim cấp" }
                - { c: n, t: "Viêm màng ngoài tim mạn (vôi hóa)" }
              tran:
                - { c: a, t: "Tràn dịch gây chèn ép tim cấp" }
              u: "chưa nêu"
      - title: "3. Cơ tim và van tim"
        columns:
          - { id: viem, label: "Viêm" }
          - { id: u, label: "U" }
          - { id: hep, label: "Hẹp / phì đại" }
          - { id: ho, label: "Hở" }
        rows:
          - name: "Cơ tim"
            cells:
              viem:
                - { c: n, t: "Viêm cơ tim" }
              u: "chưa nêu"
              hep:
                - { c: n, t: "Bệnh cơ tim phì đại (làm nặng thiếu máu cơ tim)" }
              ho: "—"
          - name: "Van tim"
            cells:
              viem: "chưa nêu"
              u: "chưa nêu"
              hep:
                - { c: n, t: "Hẹp van ĐM chủ (nặng: đau ngực khi gắng sức) [CĐ1]" }
              ho:
                - { c: n, t: "Hở van 2 lá: hiếm đau ngực, trừ khi kèm bệnh ĐM vành [CĐ1]" }
  - label: "Mạch máu"
    sub: "ĐM chủ, mạch phổi"
    caption: "Tăng huyết áp cấp cứu có thể gây bóc tách ĐM chủ, HCMVC [CĐ2]."
    columns:
      - { id: tac, label: "Tắc" }
      - { id: boc-tach, label: "Bóc tách / phình" }
      - { id: viem, label: "Viêm" }
      - { id: ap, label: "Tăng áp" }
    rows:
      - name: "Động mạch chủ"
        cells:
          tac: "—"
          boc-tach:
            - { c: a, t: "Phình bóc tách ĐM chủ" }
          viem: "chưa nêu"
          ap: "—"
      - name: "Mạch máu phổi"
        cells:
          tac:
            - { c: a, t: "Thuyên tắc phổi" }
          boc-tach: "chưa nêu"
          viem: "chưa nêu"
          ap:
            - { c: n, t: "Tăng áp động mạch phổi" }
  - label: "Phổi – màng phổi"
    sub: "đường thở, nhu mô, màng"
    sections:
      - title: "1. Khí – phế quản (tạng rỗng)"
        columns:
          - { id: long, label: "Trong lòng" }
          - { id: viem, label: "Viêm" }
          - { id: u, label: "U" }
          - { id: gian, label: "Giãn / túi thừa" }
          - { id: co-that, label: "Co thắt" }
        rows:
          - name: "Khí – phế quản"
            cells:
              long: "chưa nêu"
              viem:
                - { c: n, t: "Viêm khí phế quản" }
              u: "chưa nêu"
              gian:
                - { c: n, t: "Giãn phế quản: 50% đau kiểu màng phổi [CĐ9]" }
              co-that:
                - { c: n, t: "Hen: nặng ngực [CĐ8]" }
      - title: "2. Nhu mô phổi (tạng đặc)"
        columns:
          - { id: viem, label: "Viêm / áp xe" }
          - { id: u, label: "U" }
        rows:
          - name: "Phổi"
            cells:
              viem:
                - { c: n, t: "Viêm phổi" }
                - { c: n, t: "Áp xe phổi" }
              u:
                - { c: n, t: "Ung thư phổi" }
      - title: "3. Màng phổi"
        columns:
          - { id: viem, label: "Viêm" }
          - { id: tran, label: "Tràn dịch / khí" }
          - { id: u, label: "U" }
        rows:
          - name: "Màng phổi"
            cells:
              viem:
                - { c: n, t: "Viêm màng phổi" }
              tran:
                - { c: a, t: "Tràn khí màng phổi" }
                - { c: n, t: "Tràn dịch màng phổi [CĐ7]" }
              u:
                - { c: n, t: "Bệnh màng phổi ác tính, u trung biểu mô: đau mơ hồ, đau nhức [CĐ7]" }
  - label: "Tiêu hóa"
    sub: "thực quản, dạ dày, mật, tụy"
    caption: "Ở thực quản, trừ GERD và thủng / vỡ, các mục [CĐ13] được sách liệt kê là chẩn đoán phân biệt của GERD, không ghi riêng là gây đau ngực."
    sections:
      - title: "1. Tạng rỗng"
        columns:
          - { id: long, label: "Trong lòng" }
          - { id: viem, label: "Viêm / loét" }
          - { id: u, label: "U" }
          - { id: tui, label: "Túi thừa" }
          - { id: thung, label: "Thủng / vỡ" }
          - { id: van-dong, label: "Vận động, chức năng" }
        rows:
          - name: "Thực quản"
            cells:
              long:
                - { c: n, t: "Vòng Schatzki [CĐ13]" }
              viem:
                - { c: n, t: "GERD, viêm thực quản trào ngược" }
                - { c: n, t: "Viêm thực quản do thuốc, BC ái toan, Candida, Herpes [CĐ13]" }
              u:
                - { c: n, t: "Ung thư thực quản [CĐ13]" }
              tui:
                - { c: n, t: "Túi thừa thực quản [CĐ13]" }
              thung:
                - { c: a, t: "Thủng / vỡ thực quản [CĐ4, CĐ7]" }
              van-dong:
                - { c: n, t: "Co thắt thực quản" }
                - { c: n, t: "Co thắt tâm vị, xơ cứng bì, ợ nóng chức năng [CĐ13]" }
          - name: "Dạ dày – tá tràng"
            cells:
              long: "chưa nêu"
              viem:
                - { c: n, t: "Loét dạ dày – tá tràng" }
              u: "chưa nêu"
              tui: "chưa nêu"
              thung:
                - { c: n, t: "Loét thủng bít: đau lan vùng ngực thấp [CĐ13]" }
              van-dong: "chưa nêu"
          - name: "Túi mật"
            cells:
              long: "chưa nêu"
              viem:
                - { c: n, t: "Viêm túi mật, bệnh túi mật" }
              u: "chưa nêu"
              tui: "—"
              thung: "chưa nêu"
              van-dong: "chưa nêu"
      - title: "2. Tạng đặc"
        columns:
          - { id: viem, label: "Viêm" }
          - { id: u, label: "U" }
        rows:
          - name: "Tụy"
            cells:
              viem:
                - { c: n, t: "Viêm tụy" }
              u: "chưa nêu"
  - label: "Thành ngực"
    sub: "khớp, cơ xương, thần kinh, da"
    columns:
      - { id: viem, label: "Viêm" }
      - { id: u, label: "U" }
      - { id: chan-thuong, label: "Chấn thương" }
      - { id: thoai-hoa, label: "Thoái hóa, đĩa đệm" }
      - { id: nhiem, label: "Nhiễm trùng" }
    rows:
      - name: "Khớp sụn sườn, sụn ức"
        cells:
          viem:
            - { c: n, t: "Viêm sụn sườn" }
          u: "chưa nêu"
          chan-thuong: "chưa nêu"
          thoai-hoa: "chưa nêu"
          nhiem: "chưa nêu"
      - name: "Cơ – xương"
        cells:
          viem: "chưa nêu"
          u: "chưa nêu"
          chan-thuong:
            - { c: n, t: "Chấn thương" }
            - { c: n, t: "Căng cơ" }
          thoai-hoa: "chưa nêu"
          nhiem: "chưa nêu"
      - name: "Cột sống cổ"
        cells:
          viem: "chưa nêu"
          u: "chưa nêu"
          chan-thuong: "chưa nêu"
          thoai-hoa:
            - { c: n, t: "Bệnh đĩa đệm cột sống cổ" }
          nhiem: "chưa nêu"
      - name: "Thần kinh liên sườn, da"
        cells:
          viem:
            - { c: n, t: "Viêm da" }
          u: "chưa nêu"
          chan-thuong: "chưa nêu"
          thoai-hoa: "—"
          nhiem:
            - { c: n, t: "Herpes zoster" }
  - label: "Tâm lý"
    sub: "rối loạn chức năng"
    columns:
      - { id: cn, label: "Rối loạn chức năng" }
    rows:
      - name: "Tâm lý"
        cells:
          cn:
            - { c: n, t: "Rối loạn hoảng sợ" }
            - { c: n, t: "Đau ngực do lo âu, căng thẳng" }
```
```matrix
title: "Đau ngực: khẳng định theo nhóm lớn"
cellStyle: fill
columns:
  - { id: tim, label: "Tim" }
  - { id: mach, label: "Mạch máu" }
  - { id: phoi, label: "Phổi – màng phổi" }
  - { id: tieu-hoa, label: "Tiêu hóa" }
  - { id: thanh-nguc, label: "Thành ngực" }
  - { id: tam-ly, label: "Tâm lý" }
rows:
  - name: "Bệnh sử"
    group: "Lâm sàng"
    cells:
      tim: "không có yếu tố chắc chắn. Ngay cả ĐTN điển hình (đủ 3 đặc điểm) ở nam ≥ 70 tuổi cũng chỉ có xác suất tiền nghiệm bệnh ĐMV tắc nghẽn 52% [CĐ5]"
      mach: "không có yếu tố chắc chắn"
      phoi: "không có yếu tố chắc chắn"
      tieu-hoa: "không có yếu tố chắc chắn"
      thanh-nguc: "không có yếu tố chắc chắn"
      tam-ly: "không có yếu tố chắc chắn"
  - name: "Tiền căn"
    group: "Lâm sàng"
    cells:
      tim: "không có yếu tố chắc chắn"
      mach: "không có yếu tố chắc chắn"
      phoi: "không có yếu tố chắc chắn"
      tieu-hoa: "không có yếu tố chắc chắn"
      thanh-nguc: "không có yếu tố chắc chắn"
      tam-ly: "không có yếu tố chắc chắn"
  - name: "Khám"
    group: "Lâm sàng"
    cells:
      tim: "không có yếu tố chắc chắn. Khám thực thể có thể bình thường ở người bị HCMVC"
      mach: "không có yếu tố chắc chắn"
      phoi: "không có yếu tố chắc chắn"
      tieu-hoa: "không có yếu tố chắc chắn"
      thanh-nguc:
        - { t: "Bóng nước theo khoanh da, tăng cảm đau theo rễ thần kinh (Herpes zoster)*" }
      tam-ly: "không có yếu tố chắc chắn"
  - name: "Điện tâm đồ"
    group: "Cận lâm sàng"
    cells:
      tim:
        - { t: "ST chênh lên mới ở 2 chuyển đạo liên tiếp đạt ngưỡng (≥ 0,1 mV; V2–V3: ≥ 0,2 mV nam ≥ 40 tuổi, ≥ 0,25 mV nam < 40 tuổi, ≥ 0,15 mV nữ) + diễn tiến theo thời gian → NMCT ST chênh lên [CĐ4]" }
        - { t: "Có block nhánh trái, tổng điểm ≥ 3 (ST chênh lên ≥ 1 mm cùng chiều QRS: 5; ST chênh xuống ≥ 1 mm ở V1–V3: 3; ST chênh lên ≥ 5 mm trái chiều QRS: 1): đặc hiệu 98% với NMCT cấp [CĐ4]" }
        - { t: "ST thay đổi thoáng qua trong cơn đau lúc nghỉ (ECG, Holter), sau khi loại trừ hẹp cố định: ĐTN do co thắt [CĐ5]" }
      mach: "không có yếu tố chắc chắn"
      phoi: "không có yếu tố chắc chắn"
      tieu-hoa: "không có yếu tố chắc chắn"
      thanh-nguc: "không có yếu tố chắc chắn"
      tam-ly: "không có yếu tố chắc chắn"
  - name: "Xét nghiệm"
    group: "Cận lâm sàng"
    cells:
      tim:
        - { t: "Troponin tăng và/hoặc giảm, ≥ 1 giá trị trên bách phân vị 99, kèm ≥ 1 bằng chứng thiếu máu cục bộ cấp (triệu chứng, ECG mới, sóng Q bệnh lý mới, RLVĐ vùng mới, huyết khối trong ĐMV) → NMCT [CĐ4, Định nghĩa toàn cầu IV]" }
        - { t: "Lưu đồ 0h/1h, 0h/2h: hs-cTn ở ngưỡng 'cao' hoặc có 1hΔ / 2hΔ (ngưỡng tùy hãng, ví dụ hs-cTnT Elecsys: 0h ≥ 52, 1hΔ ≥ 5) → nhận vào CCU [CĐ4]" }
      mach: "không có yếu tố chắc chắn (D-dimer chỉ dùng để loại trừ TTP)"
      phoi:
        - { t: "Tiêu chuẩn Light (≥ 1 trong 3) → dịch màng phổi là dịch tiết, độ nhạy 99,5% [CĐ7]" }
        - { t: "Hô hấp ký: FEV1/FVC < 0,7 chứng tỏ tắc nghẽn; hen: FEV1 tăng > 12% và 200 mL sau thuốc giãn phế quản [CĐ8]" }
        - { t: "Mesothelin: xác định mesothelioma, nhất là khi tế bào học dịch màng phổi nghi ngờ [CĐ7]" }
      tieu-hoa:
        - { t: "Viêm tụy cấp: chưa có tiêu chuẩn trong nguồn, cần bổ sung*" }
      thanh-nguc: "không có yếu tố chắc chắn"
      tam-ly: "không có xét nghiệm khẳng định; chẩn đoán đặt sau khi loại trừ tổn thương thực thể*"
  - name: "Hình ảnh học"
    group: "Cận lâm sàng"
    cells:
      tim:
        - { t: "Siêu âm tim: chẩn đoán xác định bệnh van tim (ví dụ hẹp van ĐMC), nguyên nhân, độ nặng [CĐ1]" }
        - { t: "Siêu âm tim: tràn dịch màng ngoài tim kèm đè sụp thành thất phải thì tâm trương → chèn ép tim [TC Bài 3]" }
        - { t: "Viêm màng ngoài tim, viêm cơ tim: chưa có tiêu chuẩn khẳng định trong nguồn, cần bổ sung*" }
      mach:
        - { t: "MRI: đánh giá chính xác bóc tách ĐM chủ" }
        - { t: "CT mạch máu ngực thấy vạt nội mạc (bóc tách)*" }
        - { t: "CT mạch máu phổi có cản quang (chọn khi nguy cơ TTP trung bình – cao) thấy khuyết thuốc ĐM phổi* [TC Bài 3]" }
        - { t: "Tăng áp ĐM phổi: chưa có trong nguồn, cần bổ sung*" }
      phoi:
        - { t: "X-quang ngực: tràn khí màng phổi khi tràn đủ nhiều [TC Bài 3]" }
        - { t: "Thâm nhiễm mới trên bệnh cảnh lâm sàng phù hợp xác nhận viêm phổi [CĐ9]" }
        - { t: "Siêu âm màng phổi: xác định tràn dịch và định lượng thể tích tốt hơn X-quang ngực [CĐ7]" }
      tieu-hoa:
        - { t: "Liềm hơi dưới hoành trên X-quang ngực thẳng (ưu thế hơn X-quang bụng) → thủng tạng rỗng [CĐ10]" }
        - { t: "HIDA scan: không thấy túi mật sau vài giờ, gan – đường mật – ruột bình thường → viêm túi mật cấp, độ chính xác 95% [CĐ10]" }
      thanh-nguc:
        - { t: "Chấn thương ngực: gãy xương sườn trên X-quang, CT*" }
        - { t: "Viêm sụn sườn, căng cơ, đĩa đệm cột sống cổ: chưa có xét nghiệm khẳng định trong nguồn, cần bổ sung*" }
      tam-ly: "không có yếu tố chắc chắn"
  - name: "Nội soi, thủ thuật"
    group: "Cận lâm sàng"
    cells:
      tim:
        - { t: "Chụp ĐM vành có cản quang: chẩn đoán xác định chắc chắn NMCT cấp [CĐ4]" }
        - { t: "ĐTN co thắt: nghiệm pháp kích thích bằng acetylcholine / ergonovine tiêm vào ĐMV khi chụp [CĐ5]" }
        - { t: "ĐTN vi mạch: đo dự trữ lưu lượng mạch vành, kháng lực vi tuần hoàn [CĐ5]" }
      mach: []
      phoi:
        - { t: "Sinh thiết màng phổi (mù hoặc dưới hướng dẫn siêu âm, CT), nội soi màng phổi: lấy mô học khi nghi ác tính hoặc chưa rõ nguyên nhân [CĐ7]" }
      tieu-hoa:
        - { t: "Nội soi tiêu hóa trên: chẩn đoán xác định loét dạ dày – tá tràng, độ nhạy 90% [CĐ13]" }
        - { t: "Mô bệnh học: thực quản Barrett, ung thư thực quản [CĐ13]" }
        - { t: "GERD: viêm thực quản LA B–D, Barrett có sinh thiết, hẹp do peptic hoặc AET > 6% trên đo pH là bằng chứng chắc (Lyon 2.0)*" }
      thanh-nguc: []
      tam-ly: []
```

## Bệnh sử đau ngực

```matrix
title: "Đau ngực: bản đồ cơ quan × cơ chế"
note: "Mục không gắn thẻ: Tiếp cận vấn đề, Bài 1. [CĐn]: Chẩn đoán, bài n. [CC]: cấp cứu, cần xử trí ngay. [Cấp]: cấp tính. Dấu *: phân loại cấp cứu/cấp/mạn chưa nêu trực tiếp trong tài liệu."
cellStyle: fill
legend: [a, c, n]
courseLabels: { a: "Cấp cứu / Cấp", c: "Mạn", n: "Diễn tiến thay đổi / chưa rõ" }
tabs:
  - label: "Tim"
    sub: "mạch vành, màng tim, cơ, van"
    default: true
    caption: "Tách riêng từng thể bệnh trong HCMVC (NMCT ST chênh lên, NMCT không ST chênh lên, ĐTN không ổn định) và HC mạch vành mạn để không trộn lẫn hội chứng với bệnh."
    sections:
      - title: "1. Động mạch vành"
        columns:
          - { id: tac, label: "Tắc / hẹp" }
          - { id: khong-tac, label: "Không tắc nghẽn" }
          - { id: boc-tach, label: "Bóc tách / phình" }
          - { id: viem, label: "Viêm" }
          - { id: u, label: "U" }
        rows:
          - name: "Động mạch vành"
            cells:
              tac:
                - { c: a, t: "[CC] NMCT ST chênh lên (HCMVC)" }
                - { c: a, t: "[CC] NMCT không ST chênh lên (HCMVC)" }
                - { c: a, t: "[CC] ĐTN không ổn định (HCMVC)" }
                - { c: c, t: "ĐTN ổn định (HC mạch vành mạn)" }
              khong-tac:
                - { c: a, t: "[CC] MINOCA, 5–10% NMCT cấp [CĐ4]" }
                - { c: c, t: "ĐTN do co thắt mạch vành (Prinzmetal) [CĐ5]" }
                - { c: c, t: "ĐTN do vi mạch [CĐ5]" }
              boc-tach: "chưa nêu"
              viem: "chưa nêu"
              u: "chưa nêu"
      - title: "2. Màng ngoài tim"
        columns:
          - { id: viem, label: "Viêm" }
          - { id: tran, label: "Tràn dịch / khí" }
          - { id: u, label: "U" }
        rows:
          - name: "Màng ngoài tim"
            cells:
              viem:
                - { c: a, t: "[Cấp] Viêm màng ngoài tim cấp*" }
                - { c: c, t: "Viêm màng ngoài tim mạn (vôi hóa)*" }
              tran:
                - { c: a, t: "[CC] Tràn dịch gây chèn ép tim cấp" }
              u: "chưa nêu"
      - title: "3. Cơ tim và van tim"
        columns:
          - { id: viem, label: "Viêm" }
          - { id: u, label: "U" }
          - { id: hep, label: "Hẹp / phì đại" }
          - { id: ho, label: "Hở" }
        rows:
          - name: "Cơ tim"
            cells:
              viem:
                - { c: a, t: "[Cấp] Viêm cơ tim*" }
              u: "chưa nêu"
              hep:
                - { c: c, t: "Bệnh cơ tim phì đại (làm nặng thiếu máu cơ tim)*" }
              ho: "—"
          - name: "Van tim"
            cells:
              viem: "chưa nêu"
              u: "chưa nêu"
              hep:
                - { c: c, t: "Hẹp van ĐM chủ (nặng: đau ngực khi gắng sức) [CĐ1]*" }
              ho:
                - { c: c, t: "Hở van 2 lá: hiếm đau ngực, trừ khi kèm bệnh ĐM vành [CĐ1]*" }
  - label: "Mạch máu"
    sub: "ĐM chủ, mạch phổi"
    caption: "Tăng huyết áp cấp cứu có thể gây bóc tách ĐM chủ, HCMVC [CĐ2]."
    columns:
      - { id: tac, label: "Tắc" }
      - { id: boc-tach, label: "Bóc tách / phình" }
      - { id: viem, label: "Viêm" }
      - { id: u, label: "U" }
      - { id: ap, label: "Tăng áp" }
    rows:
      - name: "Động mạch chủ"
        cells:
          tac: "—"
          boc-tach:
            - { c: a, t: "[CC] Phình bóc tách ĐM chủ" }
          viem: "chưa nêu"
          u: "chưa nêu"
          ap: "—"
      - name: "Mạch máu phổi"
        cells:
          tac:
            - { c: a, t: "[CC] Thuyên tắc phổi" }
          boc-tach: "chưa nêu"
          viem: "chưa nêu"
          u: "chưa nêu"
          ap:
            - { c: c, t: "Tăng áp động mạch phổi*" }
  - label: "Phổi – màng phổi"
    sub: "đường thở, nhu mô, màng"
    sections:
      - title: "1. Khí – phế quản (tạng rỗng)"
        columns:
          - { id: long, label: "Trong lòng" }
          - { id: viem, label: "Viêm" }
          - { id: u, label: "U" }
          - { id: gian, label: "Giãn / túi thừa" }
          - { id: co-that, label: "Co thắt" }
        rows:
          - name: "Khí – phế quản"
            cells:
              long: "chưa nêu"
              viem:
                - { c: a, t: "[Cấp] Viêm khí phế quản*" }
              u: "chưa nêu"
              gian:
                - { c: c, t: "Giãn phế quản: 50% đau kiểu màng phổi [CĐ9]*" }
              co-that:
                - { c: c, t: "Hen: nặng ngực [CĐ8]*" }
      - title: "2. Nhu mô phổi (tạng đặc)"
        columns:
          - { id: viem, label: "Viêm / áp xe" }
          - { id: u, label: "U" }
          - { id: tui, label: "Túi thừa" }
        rows:
          - name: "Phổi"
            cells:
              viem:
                - { c: a, t: "[Cấp] Viêm phổi*" }
                - { c: a, t: "[Cấp] Áp xe phổi*" }
              u:
                - { c: c, t: "Ung thư phổi*" }
              tui: "tạng đặc: không có"
      - title: "3. Màng phổi"
        columns:
          - { id: viem, label: "Viêm" }
          - { id: tran, label: "Tràn dịch / khí" }
          - { id: u, label: "U" }
        rows:
          - name: "Màng phổi"
            cells:
              viem:
                - { c: a, t: "[Cấp] Viêm màng phổi*" }
              tran:
                - { c: a, t: "[CC] Tràn khí màng phổi" }
                - { c: n, t: "Tràn dịch màng phổi (hội chứng, tùy nguyên nhân) [CĐ7]" }
              u:
                - { c: c, t: "Bệnh màng phổi ác tính: đau mơ hồ, đau nhức [CĐ7]*" }
                - { c: c, t: "U trung biểu mô: đau mơ hồ, đau nhức [CĐ7]*" }
  - label: "Tiêu hóa"
    sub: "thực quản, dạ dày, mật, tụy"
    caption: "Ở thực quản, trừ GERD và thủng / vỡ, các mục [CĐ13] được sách liệt kê là chẩn đoán phân biệt của GERD, không ghi riêng là gây đau ngực."
    sections:
      - title: "1. Tạng rỗng"
        columns:
          - { id: long, label: "Trong lòng" }
          - { id: viem, label: "Viêm / loét" }
          - { id: u, label: "U" }
          - { id: tui, label: "Túi thừa" }
          - { id: thung, label: "Thủng / vỡ" }
          - { id: van-dong, label: "Vận động, chức năng" }
        rows:
          - name: "Thực quản"
            cells:
              long:
                - { c: c, t: "Vòng Schatzki [CĐ13]*" }
              viem:
                - { c: c, t: "GERD, viêm thực quản trào ngược*" }
                - { c: a, t: "[Cấp] Viêm thực quản do thuốc [CĐ13]*" }
                - { c: c, t: "Viêm thực quản BC ái toan [CĐ13]*" }
                - { c: a, t: "[Cấp] Viêm thực quản Candida [CĐ13]*" }
                - { c: a, t: "[Cấp] Viêm thực quản Herpes [CĐ13]*" }
              u:
                - { c: c, t: "Ung thư thực quản [CĐ13]*" }
              tui:
                - { c: c, t: "Túi thừa thực quản [CĐ13]*" }
              thung:
                - { c: a, t: "[CC] Thủng / vỡ thực quản [CĐ4, CĐ7]" }
              van-dong:
                - { c: n, t: "Co thắt thực quản" }
                - { c: c, t: "Co thắt tâm vị [CĐ13]*" }
                - { c: c, t: "Xơ cứng bì [CĐ13]*" }
                - { c: c, t: "Ợ nóng chức năng [CĐ13]*" }
          - name: "Dạ dày – tá tràng"
            cells:
              long: "chưa nêu"
              viem:
                - { c: c, t: "Loét dạ dày – tá tràng*" }
              u: "chưa nêu"
              tui: "chưa nêu"
              thung:
                - { c: a, t: "[CC] Loét thủng bít: đau lan vùng ngực thấp [CĐ13]*" }
              van-dong: "chưa nêu"
          - name: "Túi mật"
            cells:
              long: "chưa nêu"
              viem:
                - { c: a, t: "[Cấp] Viêm túi mật cấp*" }
                - { c: n, t: "Bệnh túi mật" }
              u: "chưa nêu"
              tui: "—"
              thung: "chưa nêu"
              van-dong: "chưa nêu"
      - title: "2. Tạng đặc"
        columns:
          - { id: viem, label: "Viêm" }
          - { id: u, label: "U" }
          - { id: tui, label: "Túi thừa" }
        rows:
          - name: "Tụy"
            cells:
              viem:
                - { c: a, t: "[Cấp] Viêm tụy cấp*" }
                - { c: c, t: "Viêm tụy mạn" }
              u: "chưa nêu"
              tui: "tạng đặc: không có"
  - label: "Thành ngực"
    sub: "khớp, cơ xương, thần kinh, da"
    columns:
      - { id: viem, label: "Viêm" }
      - { id: u, label: "U" }
      - { id: chan-thuong, label: "Chấn thương" }
      - { id: thoai-hoa, label: "Thoái hóa, đĩa đệm" }
      - { id: nhiem, label: "Nhiễm trùng" }
    rows:
      - name: "Khớp sụn sườn, sụn ức"
        cells:
          viem:
            - { c: n, t: "Viêm sụn sườn" }
          u: "chưa nêu"
          chan-thuong: "chưa nêu"
          thoai-hoa: "chưa nêu"
          nhiem: "chưa nêu"
      - name: "Cơ – xương"
        cells:
          viem: "chưa nêu"
          u: "chưa nêu"
          chan-thuong:
            - { c: a, t: "[Cấp] Chấn thương*" }
            - { c: a, t: "[Cấp] Căng cơ*" }
          thoai-hoa: "chưa nêu"
          nhiem: "chưa nêu"
      - name: "Cột sống cổ"
        cells:
          viem: "chưa nêu"
          u: "chưa nêu"
          chan-thuong: "chưa nêu"
          thoai-hoa:
            - { c: c, t: "Bệnh đĩa đệm cột sống cổ*" }
          nhiem: "chưa nêu"
      - name: "Thần kinh liên sườn, da"
        cells:
          viem:
            - { c: n, t: "Viêm da" }
          u: "chưa nêu"
          chan-thuong: "chưa nêu"
          thoai-hoa: "—"
          nhiem:
            - { c: a, t: "[Cấp] Herpes zoster*" }
  - label: "Tâm lý"
    sub: "rối loạn chức năng"
    columns:
      - { id: cn, label: "Rối loạn chức năng" }
    rows:
      - name: "Tâm lý"
        cells:
          cn:
            - { c: c, t: "Rối loạn hoảng sợ*" }
            - { c: c, t: "Đau ngực do lo âu, căng thẳng*" }
```

7 tính chất đau ngực:

1. **Hoàn cảnh và yếu tố khởi phát:** Đột ngột hay từ từ? Khởi phát khi gắng sức, kích động tâm lý, sau ăn no, hay khi nằm/xoay trở?
2. **Vị trí đau:** Sau xương ức, ngực trái, mỏm tim hay khu trú một bên lồng ngực?
3. **Kiểu đau / Tính chất đau:** Đè ép, siết chặt, nặng trĩu, đau như xé/dao đâm, đau nóng rát, hay đau nhói kiểu màng phổi (tăng khi hít sâu/ho)?
4. **Hướng lan:** Lan lên cổ, hàm, vai, mặt trong cánh tay trái, hay lan thẳng ra sau lưng giữa 2 xương bả vai?
5. **Cường độ đau:** Đau nhẹ, trung bình hay dữ dội (thang điểm VAS)?
6. **Thời gian kéo dài:** Kéo dài vài giây, vài phút (5–15 phút), > 20 phút hay ê ẩm dai dẳng nhiều ngày?
7. **Yếu tố tăng / giảm:** Giảm khi nghỉ ngơi, khi ngồi cúi người ra trước, ngậm Nitroglycerin; hay tăng khi hít thở sâu, ho, ấn vào thành ngực?

Triệu chứng đi kèm:

Vã mồ hôi hột, khó thở, hồi hộp, sốt, ho, ho ra máu, nôn/buồn nôn, ợ chua.

Tiền căn & Yếu tố nguy cơ

Tăng huyết áp, Đái tháo đường, Hút thuốc lá, Rối loạn lipid máu, tiền căn nằm bất động/phẫu thuật, bệnh lý tim/phổi sẵn có.

### Đau ngực kiểu màng phổi

**Đau ngực kiểu màng phổi (Pleuritic Chest Pain)** phản ảnh tình trạng kích thích hoặc viêm nhiễm tại lá thành của màng phổi hoặc màng ngoài tim.

Đau nhói, sắc, như **”dao đâm”**, thường khu trú một bên ngực.

- Đau tăng rõ rệt khi hít thở sâu, ho, hắt hơi hoặc cử động lồng ngực.
- Đau giảm khi nín thở, nằm nghiêng ép sang bên ngực bị tổn thương hoặc dùng tay đè nén cố định thành ngực.

Khám thực thể:

- **Nghiệm pháp Hít sâu - Nín thở (Tư thế):** Yêu cầu bệnh nhân **hít sâu vào** (cảm giác đau tăng vọt), sau đó **nín thở** hoặc **nằm nghiêng ép người sang bên bị đau** (cảm giác đau giảm rõ rệt do cố định lồng ngực).
- tiếng **cọ màng phổi** ở thì hít vào và đầu thì thở ra; hoặc khám tìm **Hội chứng 3 giảm** (giảm dãn nở, giảm/mất rung thanh, gõ đục, giảm/mất rì rào phế nang) nếu có tràn dịch màng phổi đi kèm.
- Gõ vang trống + mất rì rào phế nang 1 bên nếu có tràn khí màng phổi.

**Nguyên nhân:**

- Viêm phổi hoặc Tràn dịch màng phổi cận viêm, Tràn khí màng phổi tự phát
- Thuyên tắc phổi
- Lao màng phổi
- Ung thư di căn màng phổi.
- Viêm màng ngoài tim cấp: **đau giảm rõ khi ngồi cúi người ra trước**; sau nhồi máu cơ tim (Hội chứng Dressler)

**Hướng lan gợi ý vị trí tổn thương:**

- _Viêm màng phổi sườn:_ Đau khu trú chính xác tại vị trí màng phổi bị tổn thương, kèm tăng cảm giác đau nông ngoài da.
- _Viêm màng phổi hoành vùng trung tâm:_ Đau lan lên **vùng vai cùng bên** (do thần kinh hoành màng phổi dẫn truyền chung rễ thần kinh cổ `C₄`).
- _Viêm màng phổi hoành vùng ngoại biên:_ Đau lan xuống hạ sườn, mạn sườn hoặc lan khắp bụng.

:::details{summary="Sinh lý bệnh cảm giác đau"}

**Lá thành màng phổi** chứa các thụ cảm thể cảm giác đau (chi phối bởi thần kinh gian sườn và thần kinh hoành), trong khi lá tạng màng phổi không có thụ cảm thể đau.

Khi màng phổi bị viêm, bề mặt màng phổi trở nên thô ráp. Thì hít vào làm lồng ngực dãn nở, hai lá màng phổi trượt cọ xát lên nhau gây kích thích thần kinh cảm giác.

Trong đợt tràn dịch màng phổi, khi **lượng dịch tích tụ ngày càng nhiều** đẩy tách hai lá màng phổi ra xa, triệu chứng đau ngực kiểu màng phổi sẽ **có xu hướng giảm bớt**, nhường chỗ cho triệu chứng **khó thở** nổi trội.

:::

| Nhóm nguyên nhân | Bệnh cảnh lâm sàng đặc trưng |
| :--- | :--- |
| **1. Bệnh lý Nhu mô & Màng phổi** | • **Viêm phổi / Tràn dịch màng phổi cận viêm:** Đau ngực kiểu màng phổi kèm sốt cao, ho khạc đờm mủ, nghe phổi có ran nổ.<br>• **Tràn khí màng phổi tự phát:** Đau ngực kiểu màng phổi đột ngột một bên kèm khó thở cấp, nghe rì rào phế nang giảm/mất.<br>• **Lao màng phổi / Ung thư di căn màng phổi:** Đau ngực âm ỉ kéo dài, sốt về chiều, ho khan, sụt cân, khám có **Hội chứng 3 giảm**. |
| **2. Bệnh lý Mạch máu phổi** | • **Thuyên tắc phổi (PE):** Đau ngực kiểu màng phổi **khởi phát đột ngột** kèm khó thở, thở nhanh, nhịp tim nhanh, ho ra máu, có yếu tố nguy cơ huyết khối (nằm lâu, hậu phẫu, DVT). |
| **3. Bệnh lý Tim mạch** | • **Viêm màng ngoài tim cấp:** Đau nhói sau xương ức/ngực trái giống kiểu màng phổi, đặc điểm chìa khóa: **đau giảm rõ khi ngồi cúi người ra trước**. |
| **4. Các nguyên nhân khác** | • **Bệnh tự miễn:** Lupus ban đỏ hệ thống (SLE), Viêm khớp dạng thấp gây tràn dịch/viêm đa màng.<br>• **Chấn thương lồng ngực / Viêm sụn sườn / Herpes Zoster:** Đau thành ngực, ấn có điểm đau khu trú nông trên xương sườn. |

### Cơn đau thắt ngực ổn định / không ổn định

Đau kiểu **đè ép, siết chặt, bóp nghẹt, nặng ngực** sau xương ức hoặc ngực trái, lan lên cổ, hàm, vai và chạy dọc mặt trong cánh tay trái.

Khám lâm sàng tìm kiếm:

- **Nghiệm pháp ấn thành ngực:** Dùng ngón tay ấn vào vùng ngực đau `→` **Không gây đau thêm (không có điểm đau khu trú)**.
- tiếng **T3, T4 (tiếng ngựa phi/gallop)** hoặc âm thổi tâm thu mới xuất hiện do hở van hai lá cấp (biến chứng đứt/dãn cơ nhú).
- **ran ẩm / ran nổ ở đáy phổi** để phát hiện biến chứng suy tim cấp hoặc sung huyết phổi.
- **Phản ứng giao cảm:** Bệnh nhân lo âu, bứt rứt, da tái nhợt, vã mồ hôi hột, nhịp tim nhanh.

Nguyên nhân:

- **Hội chứng mạch vành cấp:** Nhồi máu cơ tim cấp (có/không ST chênh lên), Cơn đau thắt ngực không ổn định.
- **Hội chứng mạch vành mạn:** Cơn đau thắt ngực ổn định.
- **Khác:** Co thắt mạch vành (Prinzmetal), Bệnh vi mạch vành.

Chẩn đoán:

- Cơn đau thắt ngực ổn định, CCS (I/II/III), YTNC tim mạch.
- Hội chứng vành cấp giờ thứ, biến chứng (rối loạn nhịp, suy tim cấp, thủng van), ytnc tim mạch

## Đau ngực cấp cứu

### Bóc tách động mạch chủ (Đau xé rách)

Đau khởi phát **đột ngột, dữ dội đạt đỉnh ngay từ giây đầu tiên**; kiểu đau _”như xé”, “như đâm”_, lan từ trước ngực xuyên ra sau lưng giữa 2 xương bả vai hoặc lan xuống bụng.

Khám có thể thấy:

- **Bất đồng huyết áp và mạch giữa 2 tay** (chênh lệch HA tâm thu `> 20 mmHg` giữa tay trái và tay phải) hoặc mất mạch ngoại biên (Bắt song song mạch cảnh, mạch quay, mạch đùi 2 bên).
- **Âm thổi tâm trương mới tại đáy tim** (do hở van động mạch chủ cấp).
- Có thể kèm dấu hiệu thần kinh khu trú (yếu/liệt chi do thiếu máu tủy/não).

**Tiền căn:** **Tăng huyết áp nặng không kiểm soát**, Hội chứng Marfan, van động mạch chủ 2 lá van.

### Hội chứng Mạch vành cấp / Thiếu máu cục bộ Cơ tim (ACS / Ischemic Heart Disease)

_Bao gồm: Nhồi máu cơ tim cấp, Cơn đau thắt ngực không ổn định / ổn định_

Đau sau xương ức hoặc vùng trước tim, **lan lên cổ, hàm dưới, vai hoặc dọc mặt trong cánh tay trái** (đến ngón 4–5). Đau kiểu **đè ép, siết chặt, nặng trĩu** (“như có tảng đá đè lên ngực”).

**Hoàn cảnh & Kéo dài:** Khởi phát khi gắng sức, xúc động mạnh hoặc đột ngột lúc nghỉ; kéo dài **> 20 phút** (đối với Hội chứng vành cấp) hoặc **< 15 phút** và giảm khi nghỉ ngơi / ngậm Nitroglycerin (đối với Cơn đau thắt ngực mạn).

Triệu chứng kèm theo: **Vã mồ hôi hột, khó thở, mệt lả, hồi hộp, buồn nôn/nôn** (do kích thích giao cảm/phế vị).

Tiền căn nguy cơ cao: Nam `> 45` tuổi, Nữ `> 55` tuổi, **hút thuốc lá nhiều (gói-năm), Tăng huyết áp, Đái tháo đường, Rối loạn lipid máu, béo phì**.

**Khám thực thể:**

- Bệnh nhân bứt rứt, lo âu, mặt tái nhợt, vã mồ hôi, chi lạnh.
- Nghe tim: Có thể nghe tiếng **T3, T4 Gallop**, **Âm thổi tâm thu mới xuất hiện tại mỏm** (do hở van 2 lá cấp do đứt/suy cơ nhú) hoặc tiếng cọ màng ngoài tim thứ phát.
- Khám phổi: Có thể nghe **ran ẩm rải rác 2 đáy phổi** nếu có biến chứng suy tim cấp / sung huyết phổi.

### Thuyên tắc phổi cấp (Pulmonary Embolism - PE)

Khởi phát **đột ngột** đau ngực **kiểu màng phổi** hoặc đau đè ép sau xương ức (nếu thuyên tắc nhánh lớn diện rộng).

- Đi kèm **Khó thở đột ngột không giải thích được**, ho ra máu tươi, hồi hộp, ngất/tiền ngất.

 **Tiền căn / Yếu tố nguy cơ (Thang điểm Well):** Nằm bất động `> 3` ngày, mới phẫu thuật/chấn thương trong 4 tuần qua, ung thư tiến triển, dùng thuốc tránh thai/hormone, hoặc có tiền căn **Huyết khối tĩnh mạch sâu chi dưới (DVT)**.
    -   **Khám thực thể:**
        -   **Thở nhanh (`> 20` lần/phút), Nhịp tim nhanh (`> 100` lần/phút)**, tím tái, tụt huyết áp (thuyên tắc diện rộng).
        -   Khám chi dưới: Phát hiện **Dấu hiệu Huyết khối tĩnh mạch sâu** (sưng, đau, nóng, đỏ bất cân đối ở 1 bên cẳng chân/đùi).

### Chèn ép tim cấp

Tụt huyết áp, tĩnh mạch cảnh nổi, tiếng tim mờ (tam chứng Beck)

## Đau ngực do tim

### Thiếu máu cơ tim (Đau thắt ngực ổn định / không ổn định)

### Không thiếu máu cơ tim - (Đau ngực kiểu MP)

#### Viêm màng ngoài tim cấp (Acute Pericarditis)

Đau sau xương ức / ngực trái, đau nhói hoặc đau ngực kiểu màng phổi , lan lên _vai trái (bờ cơ thang)_. Đau tăng lên khi nằm ngửa, khi hít sâu hoặc khi ho, **GIẢM RÕ RỆT khi ngồi dậy và cúi người ra phía trước**.

**Tiền căn:** biến chứng sau NMCT hay có biểu hiện sốt, nhiễm siêu vi hô hấp/tiêu hóa vài tuần trước, hoặc có bệnh lý tự miễn (Lupus).

Khám thực thể: giai đoạn đầu có **Tiếng cọ màng ngoài tim (Pericardial friction rub)** ở bờ trái xương ức (tiếng thô ráp xuất hiện ở cả thì tâm thu và tâm trương, nghe rõ nhất khi bệnh nhân ngồi cúi ra trước và nín thở), giai đoạn sau có tam chứng Beck chèn ép tim cấp.

Khám thực thể:

- **Nghiệm pháp tư thế (Thay đổi tư thế nằm - ngồi):** Yêu cầu bệnh nhân **ngồi dậy và cúi gập người ra phía trước** `→` Quan sát và hỏi bệnh nhân: **cảm giác đau ngực sẽ giảm đi rõ rệt**.
- tiếng **cọ màng ngoài tim** (tiếng thô ráp 2 hoặc 3 thì) rõ nhất ở bờ trái xương ức khi bệnh nhân ngồi cúi ra trước.

**Nguyên nhân:** Viêm màng ngoài tim cấp do nhiễm siêu vi/vi khuẩn, bệnh tự miễn (Lupus, RA), tăng ure máu, hoặc sau nhồi máu cơ tim (Hội chứng Dressler).

## Đau ngực không do tim

### Mạch máu

Bóc tách ĐM chủ (Đau ngực cấp cứu)

Thuyên tắc phổi:

- Đau ngực cấp cứu
- Tiền căn Wells

### Phổi - (Đau ngực kiểu MP)

**Nguyên nhân:**

- Viêm phổi hoặc Tràn dịch màng phổi cận viêm, Tràn khí màng phổi tự phát
- Thuyên tắc phổi
- Lao màng phổi
- Ung thư di căn màng phổi.
- Viêm màng ngoài tim cấp: **đau giảm rõ khi ngồi cúi người ra trước**; sau nhồi máu cơ tim (Hội chứng Dressler)

**Hướng lan gợi ý vị trí tổn thương:**

- _Viêm màng phổi sườn:_ Đau khu trú chính xác tại vị trí màng phổi bị tổn thương, kèm tăng cảm giác đau nông ngoài da.
- _Viêm màng phổi hoành vùng trung tâm:_ Đau lan lên **vùng vai cùng bên** (do thần kinh hoành màng phổi dẫn truyền chung rễ thần kinh cổ `C₄`).
- _Viêm màng phổi hoành vùng ngoại biên:_ Đau lan xuống hạ sườn, mạn sườn hoặc lan khắp bụng.

| Nhóm nguyên nhân | Bệnh cảnh lâm sàng đặc trưng |
| :--- | :--- |
| **1. Bệnh lý Nhu mô & Màng phổi** | • **Viêm phổi / Tràn dịch màng phổi cận viêm:** Đau ngực kiểu màng phổi kèm sốt cao, ho khạc đờm mủ, nghe phổi có ran nổ.<br>• **Tràn khí màng phổi tự phát:** Đau ngực kiểu màng phổi đột ngột một bên kèm khó thở cấp, nghe rì rào phế nang giảm/mất.<br>• **Lao màng phổi / Ung thư di căn màng phổi:** Đau ngực âm ỉ kéo dài, sốt về chiều, ho khan, sụt cân, khám có **Hội chứng 3 giảm**. |
| **2. Bệnh lý Mạch máu phổi** | • **Thuyên tắc phổi (PE):** Đau ngực kiểu màng phổi **khởi phát đột ngột** kèm khó thở, thở nhanh, nhịp tim nhanh, ho ra máu, có yếu tố nguy cơ huyết khối (nằm lâu, hậu phẫu, DVT). |
| **3. Bệnh lý Tim mạch** | • **Viêm màng ngoài tim cấp:** Đau nhói sau xương ức/ngực trái giống kiểu màng phổi, đặc điểm chìa khóa: **đau giảm rõ khi ngồi cúi người ra trước**. |
| **4. Các nguyên nhân khác** | • **Bệnh tự miễn:** Lupus ban đỏ hệ thống (SLE), Viêm khớp dạng thấp gây tràn dịch/viêm đa màng.<br>• **Chấn thương lồng ngực / Viêm sụn sườn / Herpes Zoster:** Đau thành ngực, ấn có điểm đau khu trú nông trên xương sườn. |

#### Ung thư phổi / Màng phổi di căn (Lung Cancer / Mesothelioma)

Đau ngực **âm ỉ, dai dẳng kéo dài nhiều tuần đến nhiều tháng**, cường độ tăng dần. Ho kéo dài, ho ra máu rỉ rả, chán ăn, **sụt cân không rõ nguyên nhân**, sốt nhẹ về chiều.

**Tiền căn:** Hút thuốc lá nặng (nhiều gói-năm), tiếp xúc bụi chất độc hại.

**Khám thực thể:** Thể trạng suy kiệt, ngón tay dùi trống, **sờ thấy hạch thượng đòn** (hạch Virchow), hoặc có **Hội chứng 3 giảm** (Gõ đục, Rung thanh giảm, RRPA giảm) do Tràn dịch màng phổi cận ung.

#### Tràn khí màng phổi tự phát (Spontaneous Pneumothorax)

Đau ngực **đột ngột một bên ngực**, tính chất đau nhói sắc nét, **tăng lên rõ rệt khi hít sâu hoặc ho**, đi kèm **Khó thở đột ngột**.

**Cơ địa:** Thường gặp ở nam giới trẻ, thể trạng cao gầy (nguyên phát); hoặc bệnh nhân COPD, Lao phổi cũ, xơ phổi (thứ phát).

**Khám thực thể (Tam chứng Galliard một bên phổi):**
    1. Lồng ngực bên tổn thương di động kém, khoang liên sườn giãn rộng.
    2. **Gõ vang trống** bên tổn thương.
    3. **Rì rào phế nang giảm hoặc mất hẳn** bên tổn thương.
    4. **Rung thanh giảm** bên tổn thương. _(Nếu TKMP áp lực: Khí quản và mỏm tim bị đẩy lệch sang bên đối diện, tụt huyết áp)_.

### Đau ngực do nguyên nhân Tiêu hóa (Trào ngược / Co thắt thực quản / Loét dạ dày)

Đau kiểu **nóng rát (heartburn)**, đè nặng sau xương ức hoặc vùng thượng vị; liên quan rõ đến bữa ăn (sau khi ăn no), nằm ngửa, uống rượu/bia; kèm ợ hơi, ợ chua.

Khám lâm sàng có thể thấy:

- **Ấn chẩn thượng vị:** Ấn sâu vùng thượng vị có điểm đau tức nhẹ; ấn thành ngực không đau.
- **Đánh giá phản ứng với thuốc/thức ăn:** Đau giảm nhanh sau khi uống thuốc trung hòa acid (Antacid) hoặc sau khi ăn nhẹ; đau giảm sau ngậm Nitroglycerin nếu có kèm co thắt thực quản.

**Nguyên nhân gợi ý:** Bệnh trào ngược dạ dày - thực quản (GERD), Co thắt thực quản, Loét dạ dày - tá tràng, Viêm túi mật / Sỏi mật, Viêm tụy cấp.

### Đau Thành ngực (Cơ - Xương - Thần kinh thành ngực)

Đau nhói, khu trú nông tại một điểm trên thành ngực; **tăng khi cử động lồng ngực, xoay trở tư thế, ho hoặc hít thở**.

Khám lâm sàng có thể thấy:

- điểm đau khu trú (Nghiệm pháp ấn thành ngực / Khớp ức sườn): Dùng ngón tay **ấn trực tiếp vào vị trí sụn sườn, khớp ức sườn hay cơ liên sườn** `→` **Tái lập chính xác cơn đau ngực của bệnh nhân** (dấu hiệu điểm đau chói (+)).
- Các nốt mụn nước, bóng nước mọc thành chùm dọc theo khoang thần kinh gian sườn (trong bệnh **Herpes Zoster / Giời bò**).

Nguyên nhân: Viêm sụn sườn (Hội chứng Tietze), Chấn thương / Đau cơ liên sườn, Viêm thần kinh gian sườn do Herpes Zoster.

### Đau ngực do Nguyên nhân Tâm lý (Rối loạn lo âu / Cơn hoảng sợ)

**Đặc điểm kiểu đau:** Đau ê ẩm vùng mỏm tim hoặc sau xương ức kéo dài nhiều giờ, hoặc thỉnh thoảng nhói lên 1-2 giây; thường gặp ở người trẻ khi căng thẳng, stress.

Gợi ý đau do tâm lý, tuy nhiên không đặc hiệu, thông thường cần loại bỏ tất cả nguyên nhân đau ngực khác:

- Nữ < 40 tuổi.
- Có tình trạng lo lắng, căng thẳng.
- Tiền căn trầm cảm hoặc cơn hoảng loạn.
