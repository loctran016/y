## Các nguyên nhân Đau ngực

```matrix
title: "Rà soát các nguyên nhân Đau ngực: bản đồ cơ quan × cơ chế"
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

### Phân biệt các nguyên nhân đau ngực 

```matrix
title: "Đau ngực: phân biệt theo hệ cơ quan"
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

## Tiếp cận theo kiểu đau ngực

```matrix
title: Các kiểu đau ngực giúp định hướng bệnh lý
filters: [display]
columnStyle: box
layout: { head: 78, min: 600 }
note: "Chấm đầu cột: đỏ = cấp (gồm cấp cứu); xanh dương = mạn; vàng cam = có cả cấp và mạn tùy thể; xám = sách chưa nói rõ. TC: sách Tiếp cận vấn đề (Bài 1 nếu không ghi bài); CĐ: sách Chẩn đoán (kèm số bài). Dấu * là chưa có trong hai sách (tiêu chuẩn Lyon 2.0 đã tra, hoặc suy từ cơ chế), cần kiểm chứng."
tabs:
  - label: "Siết chặt, đè ép; nặng ngực"
    sub: "vành, màng tim, phổi, van"
    default: true
    layout: { min: 1000 }
    caption: "Giao thoa: nóng rát cũng gặp ở thiếu máu cục bộ cơ tim, và nitroglycerin cũng giảm đau ở co thắt thực quản (xem tab Nóng rát). Thiếu máu cơ tim có thể chỉ biểu hiện khó thở hoặc lo lắng mơ hồ."
    columns:
      - { id: vanh, label: "Vành mạn", sub: "ĐTN ổn định, co thắt, vi mạch", dot: blue }
      - { id: hcmvc, label: "HCMVC", sub: "NMCT, ĐTN không ổn định", dot: red }
      - { id: vmnt, label: "Viêm màng ngoài tim cấp", dot: red }
      - { id: ttp, label: "Thuyên tắc phổi lớn", dot: red }
      - { id: tang-ap, label: "Tăng áp ĐM phổi", dot: blue }
      - { id: hep, label: "Hẹp van ĐMC nặng", dot: blue }
    rows:
      - name: "Bệnh sử"
        group: "Lâm sàng"
        cells:
          vanh:
            - { t: "Sau xương ức, siết chặt, nghiền nát; lan cổ, hàm, vai, tay trái; khi gắng sức, lạnh, stress; giảm khi nghỉ hoặc ngậm nitroglycerin" }
            - { t: "Thời gian: TC 20 giây – 20 phút; CĐ5 dưới 20 phút, dưới 1 phút nên tìm nguyên nhân khác" }
            - { t: "Co thắt (CĐ5): đau lúc nghỉ, nhiều về đêm và sáng sớm, người trẻ; vi mạch (CĐ5): đau khi gắng sức, ĐMV không hẹp hoặc hẹp nhẹ – vừa" }
          hcmvc:
            - { t: "Đau lúc nghỉ, > 20 phút, dữ dội và lan rộng hơn, không giảm với nitroglycerin; hoặc ĐTN mới (CCS III), hoặc ĐTN ổn định nặng dần (tăng ≥ 1 độ)" }
            - { t: "Vã mồ hôi, mệt, khó thở, buồn nôn, nôn (hay gặp NMCT thành dưới); có thể chỉ khó thở hoặc lo lắng mơ hồ" }
          vmnt:
            - { t: "Sau nhiễm siêu vi; sau xương ức hoặc ngực trái, lan vai trái; đè ép, nhói hoặc kiểu màng phổi; tăng khi nằm ngửa, giảm khi ngồi cúi ra trước" }
          ttp:
            - { t: "Đột ngột, một bên, có thể sau xương ức; khó thở, ho ra máu, vã mồ hôi; ngất hoặc tiền ngất" }
          tang-ap:
            - { t: "Dưới xương ức, đè ép, khởi phát khi gắng sức, kèm khó thở" }
          hep:
            - { t: "Đau ngực, khó thở, ngất khi gắng sức (CĐ1)" }
      - name: "Tiền căn"
        group: "Lâm sàng"
        cells:
          vanh:
            - { t: "Yếu tố nguy cơ mạch vành: hút thuốc, THA, ĐTĐ, rối loạn lipid; người trẻ: hỏi cocaine" }
          hcmvc:
            - { t: "Như cột Vành mạn; thường trên nền ĐTN ổn định đã biết (CĐ4)" }
          vmnt:
            - { t: "Nhiễm siêu vi gần đây" }
          ttp:
            - { t: "Ung thư, bất động, nằm lâu, hậu phẫu" }
          tang-ap: "chưa nêu"
          hep:
            - { t: "Nguyên nhân chính: bẩm sinh, thấp tim, thoái hóa (CĐ1)" }
      - name: "Thăm khám"
        group: "Lâm sàng"
        cells:
          vanh:
            - { t: "Có thể bình thường giữa các cơn; tìm thiếu máu, THA, bệnh van, BCT phì đại, u vàng quanh mắt" }
          hcmvc:
            - { t: "Lo lắng, xanh tím, vã mồ hôi; có thể hoàn toàn bình thường" }
            - { t: "Nặng: T3, T4, âm thổi hở van 2 lá, ran phổi, tụt HA" }
          vmnt:
            - { t: "Tiếng cọ màng ngoài tim khi chưa tràn dịch; tràn dịch: tim mờ; chèn ép: mạch nghịch" }
          ttp:
            - { t: "Thở nhanh nông, tim nhanh, tím, tụt HA; sưng một chân" }
          tang-ap:
            - { t: "Dấu hiệu suy tim phải" }
          hep:
            - { t: "Âm thổi tống máu giữa tâm thu, rõ nhất liên sườn 2 phải, lan lên cổ (CĐ1)" }
      - name: "Điện tâm đồ, xét nghiệm"
        group: "Cận lâm sàng"
        cells:
          vanh:
            - { t: "ECG nghỉ độ nhạy chỉ ~ 20%; ST chênh xuống hoặc T âm sâu đối xứng; co thắt: ST đổi thoáng qua trong cơn (ECG, Holter)" }
            - { t: "Troponin để loại trừ HCMVC khi nghi ngờ (CĐ5)" }
          hcmvc:
            - { t: "ST chênh lên đạt ngưỡng: NMCT ST chênh lên; không ST chênh lên + troponin có động học: NMCT không ST chênh lên; troponin không tăng: ĐTN không ổn định" }
            - { t: "ECG đầu bình thường ở 20% NMCT: lặp ECG mỗi 30–60 phút, men tim lúc nhập viện và mỗi 3–6 giờ, hoặc lưu đồ hs-cTn 0h/1h" }
          vmnt:
            - { t: "ST chênh lên lan tỏa không theo giải phẫu mạch vành, PR chênh lõm xuống; men tim có thể tăng" }
          ttp:
            - { t: "Nhịp nhanh xoang, S ở DI, Q và T ở DIII, trục lệch phải; D-dimer, troponin, BNP có thể tăng" }
          tang-ap:
            - { t: "BNP tăng (nguyên nhân dãn thất phải: tâm phế mạn, tăng áp phổi) (TC Bài 3)" }
          hep:
            - { t: "ECG dày thất trái; block nhĩ thất hay gặp trong bệnh van ĐMC (CĐ1)" }
      - name: "Hình ảnh, thủ thuật"
        group: "Cận lâm sàng"
        cells:
          vanh:
            - { t: "ECG gắng sức: nhạy 45–50%, đặc hiệu 85–90%; CT ĐMV: nhạy 95–99%, đặc hiệu 64–83% (CĐ5)" }
            - { t: "Chụp ĐMV; nghiệm pháp kích thích co thắt bằng acetylcholine hoặc ergonovine" }
          hcmvc:
            - { t: "Siêu âm tim: rối loạn vận động vùng; chụp ĐMV cản quang: xác định chắc chắn NMCT cấp" }
            - { t: "X-quang ngực thường bình thường, có thể thấy phù phổi cấp" }
          vmnt:
            - { t: "Siêu âm tim: tràn dịch; chèn ép: đè sụp thành thất phải thì tâm trương; X-quang: bóng tim to; vôi hóa màng tim (mạn)" }
          ttp:
            - { t: "CT mạch máu phổi cản quang khi nguy cơ trung bình – cao (Wells cải tiến > 4); siêu âm mạch chi dưới tìm huyết khối TM sâu" }
            - { t: "X-quang: dấu Hampton, Westermark" }
          tang-ap:
            - { t: "ECG, siêu âm tim: chức năng thất trái và áp lực ĐM phổi (TC Bài 3)" }
          hep:
            - { t: "Siêu âm tim: xác định, nguyên nhân, độ nặng, biến chứng (CĐ1)" }
  - label: "Xé, như dao đâm"
    sub: "đỉnh ngay từ đầu"
    layout: { min: 600 }
    caption: "Đạt đỉnh ngay từ đầu gợi ý bóc tách ĐMC, TTP, TKMP tự phát; đau thiếu máu cơ tim thì nặng dần trong vài phút. Giao thoa: bệnh nhân cũng tả đau kiểu màng phổi là «dao đâm» (CĐ7), xem tab Kiểu màng phổi."
    columns:
      - { id: boc-tach, label: "Bóc tách ĐM chủ", dot: red }
      - { id: ttp, label: "Thuyên tắc phổi", dot: red }
      - { id: tkmp, label: "Tràn khí màng phổi tự phát", dot: red }
    rows:
      - name: "Bệnh sử"
        group: "Lâm sàng"
        cells:
          boc-tach:
            - { t: "Đột ngột, dữ dội ngay từ đầu, kéo dài không giảm; xé, dao đâm, lan sau lưng" }
            - { t: "Đoạn lên: trước ngực; đoạn xuống: giữa hai xương bả vai" }
          ttp:
            - { t: "Đạt đỉnh ngay từ đầu; kiểu màng phổi đột ngột, một bên; suy hô hấp đột ngột; ho ra máu; ngất" }
          tkmp:
            - { t: "Đột ngột, một bên, kiểu màng phổi, khó thở; người trẻ khoảng 20 tuổi" }
      - name: "Tiền căn"
        group: "Lâm sàng"
        cells:
          boc-tach:
            - { t: "THA, bệnh mô liên kết như hội chứng Marfan" }
          ttp:
            - { t: "Ung thư, bất động, hậu phẫu; gãy xương dài (thuyên tắc mỡ); chuyển dạ (thuyên tắc ối) (TC Bài 3)" }
          tkmp:
            - { t: "Hút thuốc, tiền căn gia đình, Marfan; COPD, xơ nang, lao, AIDS; chấn thương, đặt catheter TM trung tâm (TC Bài 3)" }
      - name: "Thăm khám"
        group: "Lâm sàng"
        cells:
          boc-tach:
            - { t: "Thường THA nặng; có thể tụt HA nếu tổn thương ĐMV hoặc bóc tách vào màng ngoài tim" }
            - { t: "Âm thổi hở van ĐMC; mất mạch, tím chi (nhất là chi trên)" }
          ttp:
            - { t: "Thở nhanh nông, tim nhanh, tím, tụt HA; sưng một chân" }
          tkmp:
            - { t: "Rì rào phế nang giảm bên tràn khí; người cao gầy (Marfan); tràn khí áp lực: tim nhanh, tụt HA" }
      - name: "Điện tâm đồ, xét nghiệm"
        group: "Cận lâm sàng"
        cells:
          boc-tach: "chưa nêu"
          ttp:
            - { t: "Nhịp nhanh xoang, S ở DI, Q và T ở DIII; D-dimer tăng gợi ý, chỉ loại trừ khi nguy cơ thấp" }
          tkmp:
            - { t: "SpO2 giảm, nhịp tim nhanh gợi ý nguyên nhân phổi (TC Bài 3)" }
      - name: "Hình ảnh, thủ thuật"
        group: "Cận lâm sàng"
        cells:
          boc-tach:
            - { t: "X-quang: trung thất rộng; MRI đánh giá chính xác; CT ngực giúp loại trừ; siêu âm tim qua thành ngực độ nhạy thấp" }
            - { t: "CT mạch máu ngực thấy vạt nội mạc*" }
          ttp:
            - { t: "CT mạch máu phổi cản quang; xạ hình thông khí – tưới máu nếu CT bình thường mà vẫn nghi" }
          tkmp:
            - { t: "X-quang ngực: thấy khi tràn đủ nhiều; siêu âm tại giường hữu ích (TC Bài 3)" }
  - label: "Kiểu màng phổi"
    sub: "tăng khi ho, hít sâu"
    layout: { min: 900 }
    caption: "Giao thoa: VMNT và TTP lớn có thể đè ép (tab Siết chặt); TTP, TKMP đạt đỉnh ngay (tab Xé, dao đâm); đau thành ngực cũng tăng khi ho, hít thở, cử động (tab Nhói khu trú)."
    columns:
      - { id: viem-phoi, label: "Viêm phổi", dot: red }
      - { id: mang-phoi, label: "Viêm màng phổi, tràn dịch màng phổi", dot: amber }
      - { id: ttp, label: "Thuyên tắc phổi", dot: red }
      - { id: tkmp, label: "Tràn khí màng phổi", dot: red }
      - { id: vmnt, label: "Viêm màng ngoài tim", dot: red }
    rows:
      - name: "Bệnh sử"
        group: "Lâm sàng"
        cells:
          viem-phoi:
            - { t: "Đau một bên kèm sốt, ho (90%), khạc đàm (66%), khó thở (66%); đau kiểu màng phổi gặp 50%, ho ra máu 15% (CĐ9)" }
            - { t: "Người cao tuổi có thể chỉ rối loạn tri giác" }
          mang-phoi:
            - { t: "Nhói như dao đâm, một bên; tăng khi hít sâu, ho, hắt hơi; ấn thành ngực giảm đau; tràn dịch: khó thở, ho khan" }
          ttp:
            - { t: "Đột ngột, một bên, khó thở, ho ra máu (chi tiết ở tab Xé, dao đâm)" }
          tkmp:
            - { t: "Đột ngột, một bên, khó thở (chi tiết ở tab Xé, dao đâm)" }
          vmnt:
            - { t: "Sau nhiễm siêu vi; nhói hoặc kiểu màng phổi; tăng khi nằm ngửa, giảm khi ngồi cúi ra trước" }
      - name: "Tiền căn"
        group: "Lâm sàng"
        cells:
          viem-phoi:
            - { t: "Suy giảm miễn dịch (LR+ 2,2) (CĐ9)" }
          mang-phoi:
            - { t: "Ung thư, suy tim, xơ gan, lao, bệnh mô liên kết; công nhân đóng tàu > 20 năm; một số thuốc (methotrexat, nitrofurantoin...) (CĐ7)" }
          ttp: "xem tab Xé, dao đâm"
          tkmp: "xem tab Xé, dao đâm"
          vmnt:
            - { t: "Nhiễm siêu vi gần đây" }
      - name: "Thăm khám"
        group: "Lâm sàng"
        cells:
          viem-phoi:
            - { t: "Thở nhanh, gõ đục, âm phế quản, ran nổ cuối thì hít vào, tiếng cọ màng phổi" }
          mang-phoi:
            - { t: "≥ 500 mL: gõ đục, giảm rung thanh, giảm rì rào phế nang" }
            - { t: "Tiếng cọ màng phổi: đặc hiệu 99% nhưng độ nhạy chỉ 5% (CĐ7)" }
          ttp: "xem tab Xé, dao đâm"
          tkmp: "xem tab Xé, dao đâm"
          vmnt:
            - { t: "Tiếng cọ màng ngoài tim khi chưa tràn dịch" }
      - name: "Điện tâm đồ, xét nghiệm"
        group: "Cận lâm sàng"
        cells:
          viem-phoi:
            - { t: "Bạch cầu, neutrophil tăng; CRP, procalcitonin tăng (CĐ9)" }
          mang-phoi:
            - { t: "Light: protein > 0,5, LDH > 0,6, LDH dịch > 2/3 giới hạn trên của huyết thanh → dịch tiết" }
            - { t: "Neutrophil ưu thế: quá trình cấp; lympho ưu thế: lao, ung thư; ADA > 40 U/L + dịch tiết + lympho: khả năng cao lao" }
          ttp: "xem tab Xé, dao đâm"
          tkmp: "xem tab Xé, dao đâm"
          vmnt:
            - { t: "ST chênh lên lan tỏa không theo giải phẫu mạch vành, PR chênh lõm xuống" }
      - name: "Hình ảnh, thủ thuật"
        group: "Cận lâm sàng"
        cells:
          viem-phoi:
            - { t: "X-quang: thâm nhiễm mới xác nhận (độ nhạy 75%, có thể bình thường giai đoạn sớm); CT khi X-quang không rõ (CĐ9)" }
          mang-phoi:
            - { t: "X-quang: mờ góc sườn hoành cần 200–300 mL (phim nghiêng 50 mL)" }
            - { t: "Siêu âm: xác định và định lượng tốt hơn X-quang, hướng dẫn chọc; sinh thiết màng phổi khi chưa rõ nguyên nhân" }
          ttp: "xem tab Xé, dao đâm"
          tkmp: "xem tab Xé, dao đâm"
          vmnt:
            - { t: "Siêu âm tim: tràn dịch màng ngoài tim" }
  - label: "Nóng rát, quặn thượng vị"
    sub: "tiêu hóa và giao thoa tim"
    layout: { min: 1000 }
    caption: "Giao thoa: nóng rát gợi ý GERD nhưng cũng gặp ở thiếu máu cục bộ cơ tim; nitroglycerin giảm đau cả ở co thắt thực quản; ở người ĐMV nặng, ĐTN có thể khởi phát sau ăn. Thủng, vỡ thực quản: sách không nêu kiểu đau, xếp theo vị trí thượng vị – ngực thấp (CĐ7)."
    columns:
      - { id: gerd, label: "GERD, viêm thực quản", dot: gray }
      - { id: loet, label: "Loét dạ dày – tá tràng", dot: gray }
      - { id: co-that, label: "Co thắt thực quản", dot: gray }
      - { id: mat-tuy, label: "Túi mật, tụy", dot: gray }
      - { id: thung, label: "Thủng, vỡ thực quản", dot: red }
      - { id: tmcb, label: "Thiếu máu cục bộ cơ tim", sub: "giao thoa", dot: amber }
    rows:
      - name: "Bệnh sử"
        group: "Lâm sàng"
        cells:
          gerd:
            - { t: "Nóng rát sau xương ức hoặc thượng vị, sau ăn và khi nằm ngửa; ợ hơi, ợ chua; thường sáng sớm; giảm với antacid; không liên quan gắng sức; khởi phát do rượu, một số thức ăn" }
          loet:
            - { t: "Nóng rát thượng vị hoặc sau xương ức, liên quan bữa ăn, giảm khi ăn hoặc antacid" }
            - { t: "Loét tá tràng: đau 2–5 giờ sau ăn và về đêm (23–2 giờ) (CĐ13)" }
          co-that:
            - { t: "Đau sau xương ức; giảm trong vài phút với nitroglycerin" }
          mat-tuy:
            - { t: "Đau quặn thượng vị hoặc hạ sườn phải sau ăn" }
          thung:
            - { t: "Nôn nặng, nong thực quản hoặc chấn thương ngực nặng; đau thượng vị hoặc ngực thấp (CĐ7)" }
          tmcb:
            - { t: "Nóng rát cũng có thể gặp; đau sau ăn ở người ĐMV nặng; giảm với nitroglycerin" }
      - name: "Tiền căn"
        group: "Lâm sàng"
        cells:
          gerd:
            - { t: "Thừa cân, béo bụng, nam, hút thuốc, rượu; thuốc: ức chế kênh canxi, kháng cholinergic, NSAID; thai kỳ (CĐ13)" }
          loet:
            - { t: "NSAID, H. pylori, hút thuốc, stress (CĐ13)" }
          co-that:
            - { t: "Xơ cứng bì (rối loạn vận động thực quản) (CĐ13)" }
          mat-tuy: "chưa nêu"
          thung:
            - { t: "Nong thực quản gần đây, nôn ói nặng, chấn thương ngực nặng (CĐ7)" }
          tmcb:
            - { t: "Yếu tố nguy cơ mạch vành" }
      - name: "Thăm khám"
        group: "Lâm sàng"
        cells:
          gerd:
            - { t: "Thường không có dấu thực thể; tìm triệu chứng báo động: nuốt khó, nuốt đau, xuất huyết tiêu hóa, sụt cân, thiếu máu, hạch to, u thượng vị (CĐ13)" }
          loet:
            - { t: "Thường bình thường hoặc ấn đau thượng vị; biến chứng: hẹp môn vị (óc ách), thủng (phúc mạc viêm) (CĐ13)" }
          co-that: "chưa nêu"
          mat-tuy:
            - { t: "Khám bụng xác định điểm đau để hướng đến nguyên nhân tiêu hóa" }
          thung: "chưa nêu"
          tmcb:
            - { t: "Có thể hoàn toàn bình thường" }
      - name: "Điện tâm đồ, xét nghiệm"
        group: "Cận lâm sàng"
        cells:
          gerd: "chưa nêu"
          loet:
            - { t: "H. pylori: urease nhanh, hơi thở C13, kháng nguyên phân (CĐ13)" }
          co-that: "chưa nêu"
          mat-tuy:
            - { t: "Viêm tụy cấp: chưa có tiêu chuẩn trong sách, cần bổ sung*" }
          thung:
            - { t: "Dịch màng phổi: amylase tăng, glucose thấp (< 60 mg/dL), pH thấp (CĐ7)" }
          tmcb:
            - { t: "ECG, troponin (xem tab Siết chặt)" }
      - name: "Hình ảnh, thủ thuật"
        group: "Cận lâm sàng"
        cells:
          gerd:
            - { t: "Nội soi: viêm thực quản LA A–D, chỉ khoảng 1/3 GERD có tổn thương" }
            - { t: "GERD chắc chắn: LA B–D, Barrett, hẹp peptic hoặc AET > 6% trên đo pH (Lyon 2.0)*" }
          loet:
            - { t: "Nội soi: xác định ổ loét (độ nhạy 90%); bờ đều, đáy phẳng: lành tính; bờ dày nhô cao, nếp niêm mạc cắt cụt: ác tính, cần sinh thiết" }
          co-that:
            - { t: "X-quang thực quản cản quang: phân biệt rối loạn vận động; đo kháng trở thực quản (CĐ13)" }
          mat-tuy:
            - { t: "HIDA scan: không thấy túi mật sau vài giờ → viêm túi mật cấp, chính xác 95% (CĐ10)" }
          thung:
            - { t: "X-quang ngực thẳng: liềm hơi dưới hoành (thủng tạng rỗng); nghi thủng: cản quang iod tan trong nước, không dùng baryt (CĐ10)" }
          tmcb:
            - { t: "xem tab Siết chặt" }
  - label: "Nhói khu trú, tăng khi ấn"
    sub: "thành ngực"
    layout: { min: 760 }
    caption: "Giao thoa: ấn đau thành ngực không loại trừ thiếu máu cục bộ cơ tim. Bảng 3 (TC): đau thành ngực liên quan tư thế, thường nhiều hơn khi nghỉ, liên tục, khu trú, có điểm đau."
    columns:
      - { id: sun-suon, label: "Viêm sụn sườn", dot: gray }
      - { id: cang-co, label: "Căng cơ, chấn thương", dot: gray }
      - { id: dia-dem, label: "Đĩa đệm cột sống cổ", dot: gray }
      - { id: herpes, label: "Herpes zoster", dot: gray }
    rows:
      - name: "Bệnh sử"
        group: "Lâm sàng"
        cells:
          sun-suon:
            - { t: "Nhói, khu trú vùng nhỏ, tăng khi ấn, ho, hít thở, cử động" }
          cang-co:
            - { t: "Đau đổi theo tư thế, cử động chi trên và cổ" }
          dia-dem:
            - { t: "Đau đổi theo tư thế, cử động cổ" }
          herpes:
            - { t: "Tăng cảm, đau theo khoanh da, lan theo rễ thần kinh" }
      - name: "Tiền căn"
        group: "Lâm sàng"
        cells:
          sun-suon: "chưa nêu"
          cang-co:
            - { t: "Chấn thương ngực, gắng sức" }
          dia-dem: "chưa nêu"
          herpes: "chưa nêu"
      - name: "Thăm khám"
        group: "Lâm sàng"
        cells:
          sun-suon:
            - { t: "Sưng, đỏ, đau khu trú tại khớp sụn sườn, sụn ức" }
          cang-co:
            - { t: "Ấn đau thành ngực" }
          dia-dem:
            - { t: "Giảm cảm giác chi trên" }
          herpes:
            - { t: "Bóng nước tại chỗ viêm; khám da toàn thân, nhất là vùng ngực" }
      - name: "Điện tâm đồ, xét nghiệm"
        group: "Cận lâm sàng"
        cells:
          sun-suon:
            - { t: "Không có cận lâm sàng đặc hiệu trong sách; ECG, men tim để loại trừ nguyên nhân tim trước*" }
          cang-co: "chưa nêu"
          dia-dem: "chưa nêu"
          herpes: "chưa nêu"
      - name: "Hình ảnh, thủ thuật"
        group: "Cận lâm sàng"
        cells:
          sun-suon: "chưa nêu"
          cang-co:
            - { t: "Gãy xương sườn trên X-quang, CT*" }
          dia-dem: "chưa nêu"
          herpes: "chưa nêu"
  - label: "Ê ẩm, âm ỉ, mơ hồ"
    sub: "tâm lý, màng phổi ác tính"
    layout: { min: 520 }
    caption: "Giao thoa: đau chỉ vài giây hoặc hằng định nhiều giờ – nhiều ngày hiếm khi do thiếu máu cục bộ. Thỏa tiêu chuẩn DSM rối loạn hoảng loạn vẫn có thể có bệnh tim thực thể: 67% nhịp nhanh kịch phát trên thất thỏa DSM, 55% bị bỏ sót trung bình 3,3 năm (TC Bài 2)."
    columns:
      - { id: tam-ly, label: "Đau ngực do tâm lý", dot: gray }
      - { id: ac-tinh, label: "Bệnh màng phổi ác tính", dot: blue }
    rows:
      - name: "Bệnh sử"
        group: "Lâm sàng"
        cells:
          tam-ly:
            - { t: "Ê ẩm vùng mỏm tim hoặc sau xương ức hàng giờ, có lúc nhói 1–2 giây" }
            - { t: "Kèm mệt, hồi hộp, khó thở, thở nhanh, chóng mặt, tê đầu chi" }
          ac-tinh:
            - { t: "Đau mơ hồ, đau nhức hơn là kiểu màng phổi (CĐ7); có thể đổ mồ hôi đêm" }
      - name: "Tiền căn"
        group: "Lâm sàng"
        cells:
          tam-ly:
            - { t: "Nữ dưới 40 tuổi, lo âu căng thẳng, tiền căn trầm cảm hoặc cơn hoảng loạn" }
          ac-tinh:
            - { t: "Công nhân đóng tàu > 20 năm (asbestos) (CĐ7)" }
      - name: "Thăm khám"
        group: "Lâm sàng"
        cells:
          tam-ly:
            - { t: "Có thể ấn đau vùng trước tim" }
          ac-tinh:
            - { t: "Hội chứng 3 giảm; ngón tay dùi trống, hạch to gợi ý ung thư phổi (CĐ7)" }
      - name: "Điện tâm đồ, xét nghiệm"
        group: "Cận lâm sàng"
        cells:
          tam-ly:
            - { t: "Tăng thông khí có thể gây bất thường ST–T không đặc hiệu" }
          ac-tinh:
            - { t: "Dịch màng phổi: lympho ưu thế, tế bào học, mesothelin; 1–10% ác tính vẫn là dịch thấm theo Light (CĐ7)" }
      - name: "Hình ảnh, thủ thuật"
        group: "Cận lâm sàng"
        cells:
          tam-ly:
            - { t: "Không có cận lâm sàng khẳng định; chẩn đoán sau khi loại trừ nguyên nhân thực thể*" }
          ac-tinh:
            - { t: "Sinh thiết màng phổi, nội soi màng phổi khi nghi ác tính (CĐ7)" }
```

### Đau ngực kiểu đè ép, siết chặt; nặng ngực

```matrix
title: "Đau ngực kiểu đè ép, siết chặt; nặng ngực"
filters: [display]
columnStyle: box
layout: { head: 78, min: 600 }
note: "Chấm đầu cột: đỏ = cấp (gồm cấp cứu); xanh dương = mạn; xám = sách chưa nói rõ. TC: sách Tiếp cận vấn đề (Bài 1 nếu không ghi bài); CĐ: sách Chẩn đoán (kèm số bài). Dấu * là chưa có trong hai sách (suy từ cơ chế hoặc từ độ nhạy), cần kiểm chứng."
tabs:
  - label: "Vành mạn"
    sub: "ĐTN ổn định, co thắt, vi mạch"
    default: true
    layout: { min: 760 }
    caption: "Giao thoa: nóng rát cũng gặp ở thiếu máu cục bộ cơ tim; thiếu máu cơ tim có thể chỉ biểu hiện khó thở hoặc không triệu chứng (thiếu máu thầm lặng)."
    columns:
      - { id: on-dinh, label: "ĐTN ổn định", sub: "hẹp ĐMV tắc nghẽn", dot: blue }
      - { id: co-that, label: "ĐTN co thắt", sub: "Prinzmetal", dot: blue }
      - { id: vi-mach, label: "ĐTN vi mạch", dot: blue }
    rows:
      - name: "Khẳng định"
        dot: green
        cells:
          on-dinh:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ: ĐTN điển hình cũng chỉ có xác suất tiền nghiệm 44% (nam 60–69 tuổi), 52% (nam ≥ 70), 27% (nữ ≥ 70)" }
            - { k: CLS, t: "Chụp ĐMV xâm lấn: hẹp ≥ 50% đường kính có thể gây triệu chứng, thường khi ≥ 70%; hẹp 50–90% cần thêm FFR" }
            - { k: CLS, t: "CT ĐMV: hẹp rất nặng > 90% thì đủ; hẹp 50–90% chưa chắc gây thiếu máu, cần thăm dò chức năng thêm" }
            - { k: CLS, t: "Thăm dò chức năng không xâm lấn (siêu âm tim, MRI, SPECT, PET gắng sức): đặc hiệu 61–95% tùy kỹ thuật, không kỹ thuật nào tuyệt đối" }
          co-that:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "ST chênh lên hoặc chênh xuống điển hình, thoáng qua trong cơn đau lúc nghỉ (ECG, Holter), kèm CT hoặc chụp ĐMV loại trừ hẹp cố định" }
            - { k: CLS, t: "Nghiệm pháp kích thích co thắt: tiêm acetylcholine hoặc ergonovine vào ĐMV khi chụp xâm lấn" }
          vi-mach:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "ĐTN khi gắng sức + thiếu máu cơ tim trên thăm dò không xâm lấn + ĐMV không hẹp hoặc hẹp nhẹ – vừa khi chụp ĐMV hoặc CT ĐMV" }
            - { k: CLS, t: "Đánh giá chức năng vi mạch: dự trữ lưu lượng mạch vành, kháng lực vi tuần hoàn tối thiểu, chức năng nội mô vi tuần hoàn" }
      - name: "Đặc điểm"
        dot: gray
        cells:
          on-dinh:
            - { k: LS, t: "Sau xương ức, một vùng chứ không phải một điểm; siết chặt, nghiền nát; nhẹ đến trung bình" }
            - { k: LS, t: "Lan cổ, hàm dưới, vai, mặt trong tay trái, ngón 4–5; không lan hàm trên, không quá rốn" }
            - { k: LS, t: "Khởi phát: gắng sức, lạnh, stress, sau ăn; giảm khi nghỉ hoặc nitroglycerin" }
            - { k: LS, t: "Thời gian cơn: TC 20 giây – 20 phút; CĐ5 dưới 20 phút, dưới 1 phút nên tìm nguyên nhân khác" }
            - { k: LS, t: "Điển hình khi đủ 3 đặc điểm (đau sau xương ức đúng tính chất và thời gian; thúc đẩy bởi gắng sức hoặc cảm xúc; giảm khi nghỉ hoặc nitrat trong vài phút); 2 đặc điểm: không điển hình; ≤ 1: không phải ĐTN" }
            - { k: LS, t: "Phân độ CCS: I gắng sức nhiều; II gắng sức trung bình; III gắng sức nhẹ; IV khi nghỉ; có thể 'hâm nóng': đau lần đầu, giảm khi lặp lại cùng cường độ" }
            - { k: LS, t: "Tiền căn: hút thuốc, THA, ĐTĐ, rối loạn lipid; khám: tìm thiếu máu, THA, bệnh van, BCT phì đại, mạch ngoại biên, ABI, u vàng quanh mắt; có thể bình thường" }
            - { k: CLS, t: "ECG nghỉ: ST chênh xuống, T dẹt hoặc âm sâu đối xứng; có thể sóng Q cũ, block nhánh trái, rung nhĩ" }
            - { k: CLS, t: "ECG gắng sức dương tính: ST chênh xuống > 1 mm (đi ngang hoặc dốc xuống) ở J80; nhạy 45–50%, đặc hiệu 85–90%" }
            - { k: CLS, t: "CT ĐMV: nhạy 95–99%, đặc hiệu 64–83%; không khuyến cáo khi vôi hóa lan tỏa, nhịp không đều, béo phì nặng, không nín thở được" }
            - { k: CLS, t: "Xét nghiệm cơ bản: Hb, creatinin, bilan lipid, HbA1c hoặc đường huyết đói; TSH nếu nghi bệnh tuyến giáp; siêu âm tim nghỉ" }
            - { k: CLS, t: "Xác suất tiền nghiệm: > 15% chọn thăm dò không xâm lấn; 5–15% cân nhắc; < 5% chỉ làm khi có lý do khác" }
          co-that:
            - { k: LS, t: "Đau lúc nghỉ, khả năng gắng sức bình thường; theo chu kỳ, nhiều cơn về đêm và sáng sớm" }
            - { k: LS, t: "Người trẻ, ít yếu tố nguy cơ hơn ĐTN ổn định, trừ hút thuốc; nghi ở người đã đặt stent mà đau dai dẳng" }
            - { k: CLS, t: "ST đổi thoáng qua trong cơn (thường lúc nghỉ); Holter nên xem xét, không dùng thường quy" }
          vi-mach:
            - { k: LS, t: "Đau thắt ngực khi gắng sức" }
            - { k: CLS, t: "Thiếu máu cơ tim trên thăm dò không xâm lấn; ĐMV không hẹp hoặc hẹp nhẹ – vừa" }
      - name: "Loại trừ"
        dot: red
        cells:
          on-dinh:
            - { k: LS, t: "Không có yếu tố chắc chắn: khám thực thể bình thường vẫn gặp; ấn đau thành ngực không loại trừ" }
            - { k: LS, t: "Ít nghĩ: đau chỉ vài giây hoặc hằng định nhiều giờ – ngày; đau đổi theo tư thế, cử động chi trên, cổ" }
            - { k: CLS, t: "ECG nghỉ bình thường không loại trừ (nhạy ~ 20%); ECG gắng sức âm tính không loại trừ (nhạy 45–50%)" }
            - { k: CLS, t: "Không phải ĐTN vẫn còn xác suất tiền nghiệm: nam ≥ 70 tuổi 24%, nam 60–69 tuổi 22%, nữ ≥ 70 tuổi 10%" }
            - { k: CLS, t: "Xác suất tiền nghiệm < 5% (ví dụ nam hoặc nữ 30–39 tuổi, không phải ĐTN: 1%): khả năng thấp" }
            - { k: CLS, t: "CT ĐMV bình thường (nhạy 95–99%): ít nghĩ hẹp ĐMV tắc nghẽn*" }
          co-that:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "CT ĐMV hoặc chụp ĐMV bình thường chỉ loại trừ hẹp cố định, không loại trừ co thắt*" }
          vi-mach:
            - { k: LS, t: "chưa nêu" }
            - { k: CLS, t: "chưa nêu" }
  - label: "HCMVC"
    sub: "NMCT, ĐTN không ổn định, MINOCA"
    layout: { min: 1000 }
    caption: "Nghĩ HCMVC khi đau lúc nghỉ > 20 phút; hoặc ĐTN mới (ít nhất CCS III); hoặc nặng dần (tăng ≥ 1 độ CCS hoặc ≥ CCS III). ECG trong 10 phút đầu sau nhập viện. Giao thoa: người lớn tuổi có thể chỉ khó thở."
    columns:
      - { id: stemi, label: "NMCT ST chênh lên", dot: red }
      - { id: nstemi, label: "NMCT không ST chênh lên", dot: red }
      - { id: ua, label: "ĐTN không ổn định", dot: red }
      - { id: minoca, label: "MINOCA", sub: "NMCT không tắc nghẽn ĐMV", dot: red }
    rows:
      - name: "Khẳng định"
        dot: green
        cells:
          stemi:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "ST chênh lên mới ở 2 chuyển đạo liên tiếp đạt ngưỡng (≥ 0,1 mV; V2–V3: ≥ 0,2 mV nam ≥ 40 tuổi, ≥ 0,25 mV nam < 40, ≥ 0,15 mV nữ) + diễn tiến ECG theo thời gian + troponin có động học" }
            - { k: CLS, t: "Có block nhánh trái, tổng điểm ≥ 3 (ST chênh lên ≥ 1 mm cùng chiều QRS: 5; chênh xuống ≥ 1 mm ở V1–V3: 3; chênh lên ≥ 5 mm trái chiều QRS: 1): đặc hiệu 98%" }
            - { k: CLS, t: "Chụp ĐMV cản quang: xác định chắc chắn NMCT cấp" }
          nstemi:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Troponin tăng và/hoặc giảm, ≥ 1 giá trị trên bách phân vị 99 + ≥ 1 bằng chứng thiếu máu cục bộ cấp (triệu chứng, ECG mới, Q bệnh lý mới, RLVĐ vùng mới, huyết khối ĐMV); không ST chênh lên" }
            - { k: CLS, t: "Lưu đồ 0h/1h: hs-cTn 'cao' hoặc có 1hΔ (hs-cTnT Elecsys: 0h ≥ 52, 1hΔ ≥ 5) → nhận vào CCU" }
            - { k: CLS, t: "Lưu đồ 3 giờ: hs-cTn trên ULN và thay đổi sau 3 giờ, hoặc hs-cTnT ≥ 5 lần ULN kèm triệu chứng → điều trị xâm lấn" }
          ua:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Đau ngực kiểu HCMVC + ECG không ST chênh lên + troponin không có thay đổi động học" }
          minoca:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Đủ 3 điều kiện: (1) tiêu chí NMCT cấp theo Định nghĩa toàn cầu IV; (2) chụp ĐMV không hẹp ≥ 50% ở nhánh chính thượng tâm mạc; (3) không có nguyên nhân thay thế rõ ràng" }
      - name: "Đặc điểm"
        dot: gray
        cells:
          stemi:
            - { k: LS, t: "Đau lúc nghỉ, > 20 phút, dữ dội, không giảm với nitroglycerin; mệt, khó thở, vã mồ hôi, buồn nôn, nôn (NMCT thành dưới hay nôn: phản xạ phế vị, Bezold–Jarisch)" }
            - { k: LS, t: "Khám: lo lắng, xanh tím, vã mồ hôi; T4; T3 là nhồi máu rộng; âm thổi hở van 2 lá hoặc thông liên thất, ran phổi nếu có biến chứng cơ học; có thể bình thường" }
            - { k: LS, t: "Killip: I bình thường (tử vong 30 ngày 5,1%); II ran ẩm < 1/2 phổi, TM cảnh nổi, T3 (13,6%); III phù phổi cấp (32,2%); IV choáng tim (57,8%)" }
            - { k: CLS, t: "Diễn tiến ECG: vài giờ ST chênh lên vòm, T cao nhọn; vài ngày Q bệnh lý, T đảo; vài tuần ST về bình thường, T âm sâu đối xứng; vài tháng T bình thường, Q còn" }
            - { k: CLS, t: "Vùng nhồi máu: V1–V3 trước vách; V4–V6 mỏm, bên; DI, aVL trước bên; V1–V6 trước rộng; V7–V9 thành sau; DII, DIII, aVF thành dưới; V3R, V4R thất phải (ST chênh lên > 1 mm ở V4R)" }
            - { k: CLS, t: "Troponin tăng 3–12 giờ, đỉnh 24–48 giờ, về bình thường 5–14 ngày; CK-MB tăng 3–12 giờ, về bình thường 24–36 giờ" }
            - { k: CLS, t: "Siêu âm tim: RLVĐ vùng, hở van 2 lá, thủng vách liên thất; X-quang ngực thường bình thường, có thể phù phổi cấp" }
          nstemi:
            - { k: LS, t: "Cùng bệnh cảnh đau như NMCT ST chênh lên; vã mồ hôi, tái mặt, buồn nôn, nôn, hoặc chỉ khó thở, hoa mắt" }
            - { k: CLS, t: "Troponin lấy lúc nhập viện và 6–9 giờ sau (hoặc mỗi 3–6 giờ); lặp ECG mỗi 30–60 phút" }
            - { k: CLS, t: "TIMI (7 yếu tố: tuổi ≥ 65, ≥ 3 yếu tố nguy cơ, hẹp ĐMV ≥ 50%, aspirin 7 ngày trước, ≥ 2 cơn đau/24 giờ, ST đổi ≥ 0,5 mm, troponin tăng): 0–2 thấp, 3–4 trung bình, > 4 cao; GRACE > 140 nguy cơ cao" }
            - { k: CLS, t: "ESC 2020: nguy cơ rất cao (can thiệp < 2 giờ): huyết động không ổn định, đau ngực tái phát trơ điều trị, loạn nhịp đe dọa tính mạng, biến chứng cơ học, suy tim cấp, ST chênh xuống > 1 mm/6 chuyển đạo kèm chênh lên ở aVR hoặc V1; nguy cơ cao (< 24 giờ): NMCT xác định, thay đổi ST/T mới, GRACE > 140" }
          ua:
            - { k: LS, t: "Bệnh cảnh đau như HCMVC; diễn tiến: tử vong 5–10% hoặc thành NMCT 10–20% trong vài ngày – vài tuần" }
            - { k: CLS, t: "ECG không ST chênh lên; troponin không tăng" }
          minoca:
            - { k: LS, t: "Gặp ở 5–10% NMCT cấp; hơn 90% NMCT còn lại có tắc nghẽn ĐMV" }
            - { k: CLS, t: "Nguyên nhân cụ thể: chưa có trong sách, cần bổ sung*" }
      - name: "Loại trừ"
        dot: red
        cells:
          stemi:
            - { k: LS, t: "Không có yếu tố chắc chắn: khám bình thường vẫn gặp HCMVC" }
            - { k: CLS, t: "ECG đầu bình thường ở 20% NMCT, chỉ 33% ECG đầu đủ chẩn đoán: lặp ECG mỗi 30–60 phút" }
            - { k: CLS, t: "Chưa thấy ST chênh lên đạt ngưỡng: chưa loại trừ, còn NMCT không ST chênh lên" }
          nstemi:
            - { k: LS, t: "Không có yếu tố chắc chắn; ít nghĩ nếu đau vài giây, hoặc hằng định nhiều giờ – ngày, hoặc đổi theo tư thế, cử động" }
            - { k: CLS, t: "Troponin lần đầu thường bình thường: phải đo lặp (lúc khởi đầu và 6–9 giờ sau, hoặc 0h/1h, 0h/2h) mới giúp loại trừ" }
            - { k: CLS, t: "Lưu đồ 0h/1h: hs-cTn 'rất thấp' hoặc 'thấp' và không 1hΔ → xuất viện (hs-cTnT Elecsys: 0h < 5 rất thấp, < 12 thấp; 1hΔ < 3)" }
            - { k: CLS, t: "Lưu đồ 3 giờ: hs-cTn < ULN, đau > 6 giờ, hết đau, GRACE < 140, loại trừ chẩn đoán phân biệt → ra viện hoặc nghiệm pháp gắng sức; đau < 6 giờ: lặp hs-cTn sau 3 giờ" }
            - { k: CLS, t: "ECG và men tim bình thường ở cấp cứu vẫn không loại trừ bệnh tim (TC Bài 3)" }
          ua:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Troponin có thay đổi động học: không phải ĐTN không ổn định, là NMCT" }
          minoca:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Chụp ĐMV có hẹp ≥ 50% ở nhánh chính, hoặc có nguyên nhân thay thế rõ ràng: không phải MINOCA" }
  - label: "Màng ngoài tim"
    sub: "viêm cấp, chèn ép"
    layout: { min: 640 }
    caption: "Giao thoa: VMNT đau đè ép rất khó phân biệt với ĐTN do thiếu máu cục bộ; cọ màng ngoài tim và đau kiểu màng phổi gặp cả trong NMCT biến chứng (viêm màng ngoài tim sau NMCT)."
    columns:
      - { id: vmnt, label: "Viêm màng ngoài tim cấp", sub: "VMNT mạn: vôi hóa màng tim", dot: red }
      - { id: chen, label: "Chèn ép tim cấp", dot: red }
    rows:
      - name: "Khẳng định"
        dot: green
        cells:
          vmnt:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ: tiếng cọ màng ngoài tim chỉ 'gặp trong' VMNT giai đoạn đầu" }
            - { k: CLS, t: "Chưa có tiêu chuẩn chẩn đoán trong sách, cần bổ sung*" }
          chen:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ: tam chứng Beck (TM cổ nổi, tụt HA, tiếng tim mờ) điển hình nhưng đôi khi không có" }
            - { k: CLS, t: "Siêu âm tim: dịch màng ngoài tim kèm đè sụp thành thất phải thì tâm trương" }
      - name: "Đặc điểm"
        dot: gray
        cells:
          vmnt:
            - { k: LS, t: "Sau nhiễm siêu vi; sau xương ức hoặc ngực trái, lan vai trái; nhói, đè ép hoặc kiểu màng phổi" }
            - { k: LS, t: "Tăng khi nằm ngửa và khi hít thở; giảm khi ngồi cúi ra trước; không liên quan gắng sức, không giảm khi nghỉ, không đáp ứng nitrat" }
            - { k: LS, t: "Khám: tiếng cọ màng ngoài tim khi chưa tràn dịch; có tràn dịch: tim mờ; chèn ép: mạch nghịch; sốt nhẹ không đặc hiệu" }
            - { k: CLS, t: "ECG: ST chênh lên lan tỏa không theo giải phẫu mạch vành + PR chênh lõm xuống (giúp phân biệt với NMCT)" }
            - { k: CLS, t: "Men tim có thể tăng; siêu âm tim: tràn dịch; X-quang: vôi hóa màng ngoài tim trong VMNT mạn" }
          chen:
            - { k: LS, t: "Nguyên nhân: chấn thương, bệnh ác tính, urê huyết cao, nhiễm trùng, VMNT cấp có tràn dịch; vỡ thành tự do sau NMCT" }
            - { k: LS, t: "Khó thở, tụt HA, TM cảnh nổi, tiếng tim mờ, mạch nghịch" }
            - { k: CLS, t: "ECG: nhịp nhanh xoang, điện thế thấp, thường gặp so le điện thế; X-quang: bóng tim to" }
      - name: "Loại trừ"
        dot: red
        cells:
          vmnt:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "chưa nêu" }
          chen:
            - { k: LS, t: "Không có yếu tố chắc chắn: các dấu hiệu điển hình đôi khi không có" }
            - { k: CLS, t: "chưa nêu" }
  - label: "TTP, tăng áp phổi, van, cơ tim"
    sub: "mạch phổi, van ĐMC, cơ tim"
    layout: { min: 1000 }
    caption: "Giao thoa: đau ngực của TTP lớn có thể đè ép như ĐTN (kiểu màng phổi ở tab khác); hẹp van ĐMC nặng đau khi gắng sức, dễ lầm với ĐTN. Viêm cơ tim, BCT phì đại, hở van 2 lá: sách chỉ nhắc ngắn."
    columns:
      - { id: ttp, label: "Thuyên tắc phổi lớn", dot: red }
      - { id: tang-ap, label: "Tăng áp ĐM phổi", dot: blue }
      - { id: hep, label: "Hẹp van ĐMC nặng", dot: blue }
      - { id: khac, label: "Viêm cơ tim, BCT phì đại, hở van 2 lá", dot: gray }
    rows:
      - name: "Khẳng định"
        dot: green
        cells:
          ttp:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "CT mạch máu phổi cản quang độ phân giải cao khi nguy cơ trung bình – cao (thấy khuyết thuốc ĐM phổi*)" }
          tang-ap:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Chưa có tiêu chuẩn chẩn đoán trong sách, cần bổ sung*" }
          hep:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ: âm thổi chỉ gợi ý, chẩn đoán cuối cùng chính xác nhất dựa vào siêu âm tim" }
            - { k: CLS, t: "Siêu âm tim: xác định, nguyên nhân, độ nặng, biến chứng" }
          khac:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Hở van 2 lá: siêu âm tim xác định bệnh van; viêm cơ tim do virus: MRI tim, sinh thiết cơ tim; BCT phì đại: MRI tim, xét nghiệm gen (CĐ3)" }
      - name: "Đặc điểm"
        dot: gray
        cells:
          ttp:
            - { k: LS, t: "Đau kiểu màng phổi đột ngột, một bên; có thể sau xương ức, đè ép trong TTP diện rộng; kèm khó thở (thường khi nghỉ), ho ra máu, vã mồ hôi; đạt đỉnh ngay từ đầu" }
            - { k: LS, t: "Thở nhanh nông, tim nhanh (nhịp nhanh xoang là biểu hiện quan trọng), tím, tụt HA; ngất hoặc tiền ngất" }
            - { k: LS, t: "Yếu tố nguy cơ: ung thư, bất động > 3 ngày, phẫu thuật trong 4 tuần, tiền căn HKTMS hoặc TTP; sưng một chân; gãy xương dài (thuyên tắc mỡ); chuyển dạ (thuyên tắc ối); có thể không ghi nhận yếu tố nguy cơ" }
            - { k: LS, t: "Wells: HKTMS 3; chẩn đoán khác ít nghĩ hơn TTP 3; tim > 100: 1,5; bất động hoặc phẫu thuật: 1,5; tiền căn: 1,5; ho ra máu: 1; ác tính: 1 (cổ điển: > 6 cao, 2–6 trung bình, < 2 thấp; cải tiến: > 4 có khả năng)" }
            - { k: CLS, t: "ECG: nhịp nhanh xoang, trục lệch phải, S ở DI, Q và T ở DIII; D-dimer tăng; troponin, BNP tăng (tiên lượng)" }
            - { k: CLS, t: "X-quang: dấu Hampton, Westermark; siêu âm tim: RLVĐ; siêu âm mạch chi dưới tìm HKTMS; xạ hình thông khí – tưới máu nếu CT bình thường mà vẫn nghi" }
          tang-ap:
            - { k: LS, t: "Đau dưới xương ức, đè ép, khởi phát khi gắng sức, kèm khó thở; suy tim phải: phù, gan to, TM cảnh nổi, Harzer (+)" }
            - { k: LS, t: "T2 mạnh và tách đôi rộng, click phun máu tâm thu, âm thổi tâm thu ở liên sườn 2 bờ trái xương ức (CĐ1)" }
            - { k: CLS, t: "ECG, siêu âm tim: chức năng thất trái và áp lực ĐM phổi; X-quang: ĐM phổi lớn, tăng tuần hoàn phổi; BNP tăng" }
          hep:
            - { k: LS, t: "Đau ngực, khó thở, ngất khi gắng sức; nguyên nhân: bẩm sinh, thấp tim, thoái hóa" }
            - { k: LS, t: "Âm thổi tống máu giữa tâm thu hình trám, thô, rõ nhất liên sườn 2 phải, lan dọc ĐM cảnh; rung miêu tâm thu liên sườn 2 phải; càng nặng càng dài, mạnh, cực đại muộn (cuối tâm thu)" }
            - { k: CLS, t: "ECG: dày thất trái, block nhĩ thất hay gặp; X-quang: bóng tim to; hẹp nặng có triệu chứng là chống chỉ định tuyệt đối của ECG gắng sức" }
          khac:
            - { k: LS, t: "Hở van 2 lá: hiếm đau ngực, trừ khi kèm bệnh ĐMV; âm thổi toàn tâm thu ở mỏm, lan nách" }
            - { k: LS, t: "BCT phì đại: làm nặng thiếu máu cơ tim; âm thổi toàn tâm thu dọc bờ trái xương ức, tăng khi Valsalva (TC Bài 2)" }
            - { k: CLS, t: "Viêm cơ tim: ST-T bất thường trên ECG, men tim tăng" }
      - name: "Loại trừ"
        dot: red
        cells:
          ttp:
            - { k: LS, t: "Không có yếu tố chắc chắn: cần nghĩ ở mọi BN khó thở, có thể không có yếu tố nguy cơ" }
            - { k: CLS, t: "D-dimer bình thường loại trừ TTP (TC Bài 1); TC Bài 3: chỉ khi nguy cơ thấp (Wells, PERC), không dùng khi trung bình – cao; CĐ6: xem xét khi nguy cơ trung bình – thấp" }
            - { k: CLS, t: "CT ngực giúp loại trừ TTP" }
          tang-ap:
            - { k: LS, t: "chưa nêu" }
            - { k: CLS, t: "chưa nêu" }
          hep:
            - { k: LS, t: "Âm thổi tâm thu ≤ 2/6, không lan, không biểu hiện lâm sàng: nghĩ âm thổi cơ năng" }
            - { k: CLS, t: "Âm thổi độ I–II giữa tâm thu, không triệu chứng, ECG và X-quang ngực bình thường: không cần làm gì thêm" }
          khac:
            - { k: LS, t: "chưa nêu" }
            - { k: CLS, t: "chưa nêu" }
```

### Đau ngực xé, như dao đâm

```matrix
title: Đau xé, như dao đâm
filters: [display]
columnStyle: box
layout: { head: 78, min: 700 }
note: "Đạt đỉnh ngay từ đầu gợi ý bóc tách ĐMC, TTP, TKMP tự phát; đau thiếu máu cơ tim thì nặng dần trong vài phút. Giao thoa: bóc tách có tổn thương ĐMV hoặc vào màng ngoài tim thì có thể tụt HA (TC mục 4.2); đau kiểu màng phổi cũng được tả là dao đâm (CĐ7). Chấm đầu cột: đỏ = cấp (gồm cấp cứu). TC: sách Tiếp cận vấn đề (Bài 1 nếu không ghi bài); CĐ: sách Chẩn đoán (kèm số bài). Dấu * là chưa có trong hai sách (suy từ cơ chế), cần kiểm chứng."
columns:
  - { id: boc-tach, label: "Bóc tách ĐM chủ", sub: "đoạn lên, đoạn xuống", dot: red }
  - { id: ttp, label: "Thuyên tắc phổi", sub: "chi tiết ở bảng Siết chặt", dot: red }
  - { id: tkmp, label: "Tràn khí màng phổi", sub: "tự phát, áp lực", dot: red }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      boc-tach:
        - { k: LS, t: "Không có dấu hiệu đơn lẻ: đau xé lan sau lưng, âm thổi hở van ĐMC, mất mạch chỉ gợi ý" }
        - { k: CLS, t: "MRI: đánh giá chính xác bóc tách ĐM chủ" }
        - { k: CLS, t: "CT mạch máu ngực thấy vạt nội mạc*" }
      ttp:
        - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
        - { k: CLS, t: "CT mạch máu phổi cản quang khi nguy cơ trung bình – cao: thấy khuyết thuốc ĐM phổi*" }
      tkmp:
        - { k: LS, t: "Không có dấu hiệu đơn lẻ: rì rào phế nang giảm một bên chỉ gợi ý" }
        - { k: CLS, t: "X-quang ngực: thấy được khi tràn khí đủ nhiều" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      boc-tach:
        - { k: LS, t: "Đau đột ngột, dữ dội ngay từ đầu, kéo dài không giảm; như xé, dao đâm, lan sau lưng" }
        - { k: LS, t: "Đoạn lên: đau trước ngực; đoạn xuống: đau giữa hai xương bả vai" }
        - { k: LS, t: "So với NMCT (Bảng 3): NMCT đau giữa ngực, khởi phát bán cấp vài phút, nhiều; bóc tách lan sau lưng, cấp tính, dữ dội như xé" }
        - { k: LS, t: "Tiền căn THA, bệnh mô liên kết như hội chứng Marfan; THA cấp cứu có thể gây bóc tách (CĐ2)" }
        - { k: LS, t: "Khám: thường THA nặng; có thể tụt HA nếu tổn thương ĐMV hoặc bóc tách vào màng ngoài tim; âm thổi hở van ĐMC (đoạn lên); mất mạch, tím chi nhất là chi trên" }
        - { k: LS, t: "Ngất hoặc tiền ngất cần nghĩ đến bóc tách, TTP, rối loạn nhịp do thiếu máu cơ tim" }
        - { k: CLS, t: "X-quang ngực: trung thất dãn rộng" }
        - { k: CLS, t: "Siêu âm tim qua thành ngực có thể thấy dấu hiệu bóc tách nhưng độ nhạy thấp" }
        - { k: CLS, t: "ECG, xét nghiệm máu: chưa nêu cho bóc tách" }
      ttp:
        - { k: LS, t: "Đạt đỉnh ngay từ đầu; kiểu màng phổi đột ngột, một bên, có thể sau xương ức; suy hô hấp khởi phát đột ngột; ho ra máu; ngất hoặc tiền ngất" }
        - { k: LS, t: "Yếu tố nguy cơ: ung thư, bất động, hậu phẫu; sưng một chân; gãy xương dài (thuyên tắc mỡ); chuyển dạ (thuyên tắc ối)" }
        - { k: CLS, t: "ECG nhịp nhanh xoang, S ở DI, Q và T ở DIII; D-dimer, troponin, BNP; điểm Wells: xem bảng Siết chặt" }
      tkmp:
        - { k: LS, t: "Đột ngột, một bên, kiểu màng phổi, khó thở; tự phát thường ở người trẻ khoảng 20 tuổi; Marfan: nam, trẻ, cao gầy" }
        - { k: LS, t: "Yếu tố nguy cơ: hút thuốc, tiền căn gia đình, Marfan; COPD, xơ nang, lao, AIDS (viêm phổi Pneumocystis); chấn thương, đặt catheter TM trung tâm" }
        - { k: LS, t: "Khám: rì rào phế nang giảm bên tràn khí; tràn khí áp lực: tim nhanh, tụt HA" }
        - { k: LS, t: "Bất kỳ TKMP đơn giản nào cũng có thể tiến triển thành tràn khí áp lực, nguy hiểm tính mạng" }
        - { k: CLS, t: "X-quang ngực thẳng cần làm khi nhập cấp cứu; siêu âm hữu ích để đánh giá nhanh nguyên nhân nguy hiểm gây khó thở, gồm TKMP (TC Bài 3)" }
  - name: "Loại trừ"
    dot: red
    cells:
      boc-tach:
        - { k: LS, t: "Không có yếu tố chắc chắn: bóc tách thường kèm THA nặng nhưng vẫn có thể tụt HA" }
        - { k: LS, t: "Ít nghĩ hơn: đau nặng dần trong vài phút (nghiêng về thiếu máu cơ tim)" }
        - { k: CLS, t: "CT ngực giúp loại trừ bóc tách ĐMC, TTP, tràn dịch màng ngoài tim" }
        - { k: CLS, t: "Siêu âm tim qua thành ngực bình thường không loại trừ (độ nhạy thấp)" }
        - { k: CLS, t: "X-quang ngực bình thường: sách chưa nêu độ nhạy, cần bổ sung*" }
      ttp:
        - { k: LS, t: "Không có yếu tố chắc chắn: cần nghĩ ở mọi người bệnh khó thở, có thể không có yếu tố nguy cơ" }
        - { k: CLS, t: "D-dimer: TC Bài 1 ghi bình thường loại trừ; TC Bài 3 chỉ khi nguy cơ thấp (Wells, PERC), không dùng khi trung bình – cao; CĐ6 xem xét khi trung bình – thấp" }
      tkmp:
        - { k: LS, t: "Không có yếu tố chắc chắn" }
        - { k: CLS, t: "X-quang ngực bình thường chưa loại trừ tràn khí lượng ít (sách: chỉ thấy khi tràn đủ nhiều; chưa nêu độ nhạy)" }
```

### Đau ngực kiểu màng phổi

```matrix
filters: [display]
columnStyle: box
layout: { head: 78, min: 1000 }
note: "Đau kiểu màng phổi: tăng khi hít sâu, ho, hắt hơi. Giao thoa: TTP, TKMP cũng đau kiểu này (bảng Xé, dao đâm); VMNT và TTP lớn có thể đè ép (bảng Siết chặt, đè ép); đau thành ngực cũng tăng khi ho, hít thở, cử động. Chấm đầu cột: đỏ = cấp; vàng cam = có cả cấp và mạn tùy thể; xám = sách chưa nói rõ. TC: sách Tiếp cận vấn đề; CĐ: sách Chẩn đoán (kèm số bài). Dấu * là chưa có trong hai sách (suy từ cơ chế), cần kiểm chứng."
columns:
  - { id: viem-phoi, label: "Viêm phổi", dot: red }
  - { id: viem-mp, label: "Viêm màng phổi", dot: gray }
  - { id: tdmp, label: "Tràn dịch màng phổi", dot: amber }
  - { id: gpq, label: "Giãn phế quản", sub: "đợt cấp", dot: amber }
  - { id: vmnt, label: "Viêm màng ngoài tim", sub: "phần phân biệt", dot: red }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      viem-phoi:
        - { k: LS, t: "Không có triệu chứng đơn độc nào xác định được (CĐ9)" }
        - { k: CLS, t: "Thâm nhiễm mới trên X-quang hoặc CT, trong bệnh cảnh lâm sàng phù hợp" }
      viem-mp:
        - { k: LS, t: "Không có dấu hiệu đơn lẻ: đau kiểu màng phổi và tiếng cọ chỉ gợi ý" }
        - { k: CLS, t: "Chưa có tiêu chuẩn chẩn đoán trong sách, cần bổ sung*" }
      tdmp:
        - { k: LS, t: "Không có dấu hiệu đơn lẻ: hội chứng 3 giảm không đặc hiệu" }
        - { k: CLS, t: "Siêu âm: khoảng echo trống giữa lá thành và lá tạng, đổi hình dạng khi hô hấp" }
        - { k: CLS, t: "Chọc phân tích dịch: ở một số bệnh đủ để xác định nguyên nhân (CĐ7)" }
      gpq:
        - { k: LS, t: "Không có dấu hiệu đơn lẻ: ran nổ hai thì khá đặc trưng nhưng chưa đủ" }
        - { k: CLS, t: "CT ngực: chẩn đoán xác định (CĐ9)" }
      vmnt:
        - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
        - { k: CLS, t: "Chưa có tiêu chuẩn chẩn đoán trong sách, cần bổ sung*" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      viem-phoi:
        - { k: LS, t: "Bệnh cấp tính: ho 90%, khạc đàm 66%, khó thở 66%, đau kiểu màng phổi 50% (khi viêm lan đến màng phổi), ho ra máu 15%" }
        - { k: LS, t: "Sốt cao, đàm mủ xanh vàng, đau kiểu màng phổi gợi ý vi khuẩn điển hình; 20% có buồn nôn, nôn, tiêu chảy" }
        - { k: LS, t: "Khám: thở nhanh, gõ đục, ran nổ cuối thì hít vào, tiếng thổi ống, tiếng dê kêu; LR+: âm phế quản 3,5, giảm phế âm 2,3, gõ đục 2,2" }
        - { k: LS, t: "Người già: triệu chứng không rõ, rối loạn tri giác (LR+ 3,4)" }
        - { k: CLS, t: "Bạch cầu, neutrophil tăng; CRP, procalcitonin tăng" }
        - { k: CLS, t: "X-quang: đông đặc có khí ảnh phế quản hoặc kính mờ; siêu âm phổi: nhạy 60–90%, đặc hiệu 90%" }
      viem-mp:
        - { k: LS, t: "Nhói như dao đâm, một bên; đè cố định thành ngực thì giảm đau (không phân biệt được với đau thành ngực như gãy sườn)" }
        - { k: LS, t: "Màng phổi sườn: đau khu trú, ấn đau, tăng cảm da, không đau bụng" }
        - { k: LS, t: "Màng phổi hoành phần bên: đau lan ngực thấp, lưng, bụng; phần trung tâm: đau quy chiếu lên vai (thần kinh hoành, C4)" }
        - { k: LS, t: "Tiếng cọ màng phổi cuối thì hít vào, đầu thì thở ra; giảm khi nín thở" }
        - { k: LS, t: "Nguyên nhân sách nhắc: virus, lupus, viêm phổi" }
        - { k: CLS, t: "chưa nêu riêng, xem cột tràn dịch" }
      tdmp:
        - { k: LS, t: "Khó thở, đau kiểu màng phổi, ho khan; lượng ít có thể không triệu chứng; đau nhức mơ hồ gợi ý ác tính" }
        - { k: LS, t: "≥ 500 mL: gõ đục, giảm rung thanh, giảm rì rào phế nang; > 1.000 mL: khoang liên sườn phồng, lồng ngực kém giãn" }
        - { k: LS, t: "Tiên đoán tràn dịch (LR+ / LR−): giảm giãn nở một bên 8,14 / 0,29; giảm rung thanh 5,67 / 0,21; gõ đục 4,82 / 0,13; giảm phế âm 5,24 / 0,15; tiếng cọ: nhạy 5%, đặc hiệu 99%" }
        - { k: LS, t: "Gợi ý nguyên nhân: phù, khó thở tư thế (suy tim); gãy chân bó bột (TTP); đàm mủ (viêm phổi, mủ màng phổi); mồ hôi đêm (lymphoma, lao, mesothelioma)" }
        - { k: CLS, t: "X-quang: mờ góc sườn hoành cần 200–300 mL (phim nghiêng 50 mL); phim nằm cần ≥ 200 mL mới thấy một bên trắng hơn" }
        - { k: CLS, t: "Light (≥ 1): protein dịch/huyết thanh > 0,5; LDH dịch/huyết thanh > 0,6; LDH dịch > 2/3 giới hạn trên → dịch tiết, nhạy 99,5%" }
        - { k: CLS, t: "Neutrophil ưu thế: cấp; lympho ưu thế: mạn (ung thư, lao); ADA > 40 U/L + dịch tiết + lympho: khả năng cao lao" }
        - { k: CLS, t: "Glucose dịch thấp (< 60 mg/dL): cận viêm, mủ, lao, thấp khớp, ung thư, vỡ thực quản" }
      gpq:
        - { k: LS, t: "Ho mạn, đàm nhầy mủ nhiều (> 100 mL/24 giờ) phân 3 lớp; ho ra máu; khó thở, khò khè > 75%" }
        - { k: LS, t: "Đau kiểu màng phổi ở 50%, thường trong đợt nhiễm khuẩn cấp" }
        - { k: LS, t: "Khám: ran nổ 70%, ran rít hoặc ngáy 44%, khò khè 34%, ngón tay dùi trống 3%" }
        - { k: CLS, t: "X-quang: hình đường ray, chùm nho, hình nhẫn (CĐ8)" }
      vmnt:
        - { k: LS, t: "Tăng khi nằm ngửa và hít thở, giảm khi ngồi cúi ra trước; tiếng cọ màng ngoài tim" }
        - { k: LS, t: "Cọ màng ngoài tim vẫn còn khi nín thở, khác cọ màng phổi*" }
        - { k: CLS, t: "ECG: ST chênh lên lan tỏa, PR chênh lõm xuống; siêu âm tim: tràn dịch" }
  - name: "Loại trừ"
    dot: red
    cells:
      viem-phoi:
        - { k: LS, t: "Không có yếu tố chắc chắn: LR− của sốt 0,71, ran nổ 0,87, gõ đục 0,93, thiếu các dấu này không loại trừ" }
        - { k: CLS, t: "X-quang bình thường không loại trừ (nhạy 75%), nhất là giai đoạn sớm, mất nước nặng, giảm bạch cầu hạt, khí phế thũng, béo phì: làm CT khi lâm sàng gợi ý" }
        - { k: CLS, t: "Bạch cầu không tăng không loại trừ (virus, người già, suy giảm miễn dịch)" }
      viem-mp:
        - { k: LS, t: "Không có yếu tố chắc chắn" }
        - { k: CLS, t: "chưa nêu" }
      tdmp:
        - { k: LS, t: "Không có yếu tố chắc chắn: 250–300 mL khám khó phát hiện; không có tiếng cọ không loại trừ" }
        - { k: CLS, t: "Góc sườn hoành rõ trên phim thẳng chưa loại trừ dịch lượng ít*" }
        - { k: CLS, t: "Dịch thấm theo Light không loại trừ ác tính (1–10%); 15–20% suy tim, xơ gan có thể bị xếp nhầm là dịch tiết" }
      gpq:
        - { k: LS, t: "Không có yếu tố chắc chắn" }
        - { k: CLS, t: "X-quang ngực bình thường không loại trừ: giãn phế quản có thể bị bỏ lỡ (CĐ6)" }
      vmnt:
        - { k: LS, t: "Không có yếu tố chắc chắn" }
        - { k: CLS, t: "chưa nêu" }
```

### Khác

```matrix
title: Các kiểu đau ngực khác
filters: [display]
columnStyle: box
layout: { head: 78, min: 800 }
note: "Chấm đầu cột: đỏ = cấp; xanh dương = mạn; vàng cam = có cả cấp và mạn; xám = sách chưa nói rõ. TC: sách Tiếp cận vấn đề; CĐ: sách Chẩn đoán (kèm số bài)."
columns:
  - { id: vpq, label: "Viêm khí phế quản cấp", dot: red }
  - { id: ap-xe, label: "Áp xe phổi", dot: gray }
  - { id: ung-thu, label: "Ung thư phổi", dot: blue }
  - { id: hen, label: "Hen", sub: "nặng ngực", dot: amber }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      vpq:
        - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
        - { k: CLS, t: "Chưa có xét nghiệm khẳng định trong sách, cần bổ sung*" }
      ap-xe:
        - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
        - { k: CLS, t: "Chưa có tiêu chuẩn trong sách, cần bổ sung*" }
      ung-thu:
        - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
        - { k: CLS, t: "Nội soi phế quản sinh thiết tổn thương (CĐ8)" }
      hen:
        - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
        - { k: CLS, t: "Triệu chứng phù hợp + giới hạn luồng khí dao động: FEV1 tăng > 12% và 200 mL sau giãn phế quản, hoặc test thách thức làm FEV1 giảm > 20% với methacholin (CĐ8)" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      vpq:
        - { k: LS, t: "Triệu chứng viêm hô hấp trên, ho nhiều, kéo dài 1–3 tuần; sốt nhẹ hoặc không sốt (CĐ9)" }
        - { k: CLS, t: "X-quang không tổn thương nhu mô (CĐ9)" }
      ap-xe:
        - { k: LS, t: "Đàm mùi hôi (TC Bài 5); triệu chứng kéo dài trên 2 tuần sau viêm phổi, đàm tăng đột ngột gợi ý ộc mủ (CĐ9)" }
        - { k: CLS, t: "X-quang ngực phát hiện áp xe (TC Bài 1)" }
      ung-thu:
        - { k: LS, t: "Hút thuốc, tiếp xúc amiăng, ho ra máu, sụt cân (TC Bài 5); ngón tay dùi trống, hội chứng Horner (CĐ7)" }
        - { k: CLS, t: "X-quang, CT ngực phát hiện u" }
      hen:
        - { k: LS, t: "Khò khè, khó thở, ho, nặng ngực; nặng về đêm hoặc sáng sớm, thay đổi theo thời gian" }
        - { k: LS, t: "Khởi phát do virus, vận động, dị nguyên, thời tiết, khói, mùi nặng" }
        - { k: CLS, t: "Hô hấp ký: tắc nghẽn có đáp ứng thuốc giãn phế quản" }
  - name: "Loại trừ"
    dot: red
    cells:
      vpq:
        - { k: LS, t: "Ít nghĩ khi sốt cao, lạnh run, đàm xanh, đau kiểu màng phổi, thở nhanh, ran nổ: nghĩ viêm phổi (CĐ9)" }
        - { k: CLS, t: "Có thâm nhiễm mới: không phải viêm phế quản đơn thuần" }
      ap-xe:
        - { k: LS, t: "Không có yếu tố chắc chắn" }
        - { k: CLS, t: "chưa nêu" }
      ung-thu:
        - { k: LS, t: "Không có yếu tố chắc chắn" }
        - { k: CLS, t: "X-quang bình thường không loại trừ: khoảng 1/4 ho ra máu do bệnh ác tính có X-quang bình thường (CĐ6)" }
      hen:
        - { k: LS, t: "Không có yếu tố chắc chắn" }
        - { k: CLS, t: "Hô hấp ký không tắc nghẽn không loại trừ: làm test thách thức phế quản (CĐ8)" }
```


## Bệnh sử đau ngực

7 tính chất đau ngực:

1. **Hoàn cảnh và yếu tố khởi phát:** Đột ngột hay từ từ? Khởi phát khi gắng sức, kích động tâm lý, sau ăn no, hay khi nằm/xoay trở?
2. **Vị trí đau:** Sau xương ức, ngực trái, mỏm tim hay khu trú một bên lồng ngực?
3. **Kiểu đau / Tính chất đau:** Đè ép, siết chặt, nặng trĩu, đau như xé/dao đâm, đau nóng rát, hay đau nhói kiểu màng phổi (tăng khi hít sâu/ho)?
4. **Hướng lan:** Lan lên cổ, hàm, vai, mặt trong cánh tay trái, hay lan thẳng ra sau lưng giữa 2 xương bả vai?
5. **Cường độ đau:** Đau nhẹ, trung bình hay dữ dội (thang điểm VAS)?
6. **Thời gian kéo dài:** Kéo dài vài giây, vài phút (5–15 phút), > 20 phút hay ê ẩm dai dẳng nhiều ngày?
7. **Yếu tố tăng / giảm:** Giảm khi nghỉ ngơi, khi ngồi cúi người ra trước, ngậm Nitroglycerin; hay tăng khi hít thở sâu, ho, ấn vào thành ngực?

Triệu chứng đi kèm: Vã mồ hôi hột, khó thở, hồi hộp, sốt, ho, ho ra máu, nôn/buồn nôn, ợ chua.

Tiền căn & Yếu tố nguy cơ: Tăng huyết áp, Đái tháo đường, Hút thuốc lá, Rối loạn lipid máu, tiền căn nằm bất động/phẫu thuật, bệnh lý tim/phổi sẵn có.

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
