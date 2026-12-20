## Các nguyên nhân Đau ngực

```matrix
title: "Các nguyên nhân Đau ngực: bản đồ cơ quan × cơ chế"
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

## Tiếp cận theo kiểu đau ngực

```matrix
title: "Đau ngực: gemini đặc điểm phân biệt theo kiểu đau"
note: "Chấm ở tiêu đề cột: đỏ = nguy hiểm, cần loại trừ ngay; vàng = cần theo dõi hoặc loại trừ biến chứng; xanh/xám = ít tối cấp hơn. Dấu * = ý chưa có trực tiếp trong trích đoạn sổ tay, cần đối chiếu toàn văn."
cellStyle: fill
layout: { head: 112, min: 760 }
tabs:
  - label: "Siết chặt, đè ép"
    sub: "thiếu máu cơ tim; giao thoa"
    default: true
    caption: "Một số bệnh nhân thiếu máu cục bộ cơ tim không đau điển hình mà chỉ than khó thở hoặc lo lắng mơ hồ. Viêm màng ngoài tim và thuyên tắc phổi lớn đôi khi cũng đau kiểu đè ép."
    layout: { min: 820 }
    columns:
      - { id: hcmvc, label: "HCMVC", sub: "NMCT, ĐTN không ổn định", dot: red, highlight: true }
      - { id: dtn-od, label: "ĐTN ổn định", sub: "HC mạch vành mạn", dot: amber }
      - { id: prinzmetal, label: "Co thắt Prinzmetal", sub: "không tắc nghẽn", dot: amber }
      - { id: ttp-lon, label: "Thuyên tắc phổi lớn", sub: "giao thoa kiểu đè ép", dot: red }
      - { id: vmnt, label: "Viêm màng ngoài tim", sub: "giao thoa kiểu đè ép", dot: amber }
    rows:
      - name: "Bệnh sử: khởi phát, thời gian"
        group: "Lâm sàng"
        cells:
          hcmvc:
            - { k: LS, t: "Khởi phát khi nghỉ" }
            - { k: LS, t: "NMCT: bán cấp (vài phút), đau nhiều, liên tục" }
          dtn-od:
            - { k: LS, t: "Khởi phát khi gắng sức" }
            - { k: LS, t: "Đau từng cơn, cường độ vừa phải" }
          prinzmetal:
            - { k: LS, t: "Cơn đau xảy ra lúc nghỉ" }
          ttp-lon:
            - { k: LS, t: "Khởi phát đột ngột*" }
          vmnt: "chưa nêu"
      - name: "Bệnh sử: vị trí, hướng lan"
        group: "Lâm sàng"
        cells:
          hcmvc:
            - { k: LS, t: "Sau xương ức hoặc giữa ngực" }
            - { k: LS, t: "Lan cổ, hàm, vai hoặc cánh tay" }
          dtn-od:
            - { k: LS, t: "Sau xương ức" }
            - { k: LS, t: "Đau lan (cổ, hàm, vai, cánh tay)" }
          prinzmetal: "chưa nêu"
          ttp-lon: "chưa nêu"
          vmnt:
            - { k: LS, t: "Vùng trước tim hoặc sau xương ức*" }
      - name: "Bệnh sử: tăng / giảm đau"
        group: "Lâm sàng"
        cells:
          hcmvc:
            - { k: LS, t: "Không giảm với nitrate" }
          dtn-od:
            - { k: LS, t: "Giảm đau với nitrate" }
            - { k: LS, t: "Giảm khi nghỉ ngơi" }
          prinzmetal:
            - { k: LS, t: "Giảm nhanh với nitrate*" }
          ttp-lon: "chưa nêu"
          vmnt:
            - { k: LS, t: "Giảm khi ngồi cúi ra trước*" }
            - { k: LS, t: "Tăng khi nằm ngửa, hít sâu, ho*" }
      - name: "Bệnh sử: triệu chứng kèm"
        group: "Lâm sàng"
        cells:
          hcmvc:
            - { k: LS, t: "Vã mồ hôi, lo lắng nhiều" }
            - { k: LS, t: "Buồn nôn, nôn" }
            - { k: LS, t: "Có thể kèm khó thở" }
          dtn-od:
            - { k: LS, t: "Không vã mồ hôi, ít hoặc không lo lắng" }
            - { k: LS, t: "Không triệu chứng kèm; có thể khó thở gắng sức" }
          prinzmetal: "chưa nêu"
          ttp-lon:
            - { k: LS, t: "Khó thở khi nghỉ ngơi" }
            - { k: LS, t: "Ho ra máu, ngất nếu nặng*" }
          vmnt:
            - { k: LS, t: "Có thể sốt, mệt*" }
            - { k: LS, t: "Khó thở nếu tràn dịch nhiều*" }
      - name: "Tiền căn, yếu tố nguy cơ"
        group: "Lâm sàng"
        cells:
          hcmvc:
            - { k: LS, t: "Tăng huyết áp, đái tháo đường" }
            - { k: LS, t: "Hút thuốc lá, rối loạn lipid máu*" }
          dtn-od:
            - { k: LS, t: "Tăng huyết áp, đái tháo đường, rối loạn lipid máu*" }
          prinzmetal: "chưa nêu"
          ttp-lon:
            - { k: LS, t: "Gãy xương dài (mỡ), chuyển dạ (ối)" }
            - { k: LS, t: "Có thể không ghi nhận yếu tố nguy cơ" }
            - { k: LS, t: "Bất động, phẫu thuật, ung thư, huyết khối tĩnh mạch sâu*" }
          vmnt:
            - { k: LS, t: "Chấn thương, ác tính, urê huyết cao, nhiễm trùng" }
      - name: "Khám thực thể"
        group: "Lâm sàng"
        cells:
          hcmvc:
            - { k: LS, t: "Không điểm đau thành ngực" }
            - { k: LS, t: "Có thể tụt huyết áp, loạn nhịp, ran ẩm nếu biến chứng*" }
          dtn-od:
            - { k: LS, t: "Không điểm đau thành ngực" }
            - { k: LS, t: "Thường không dấu hiệu đặc hiệu lúc nghỉ*" }
          prinzmetal: "không có yếu tố chắc chắn"
          ttp-lon:
            - { k: LS, t: "Nhịp tim nhanh" }
            - { k: LS, t: "SpO2 giảm, thở nhanh, sưng một bên chân*" }
          vmnt:
            - { k: LS, t: "Chèn ép tim cấp: tụt huyết áp, tĩnh mạch cảnh nổi, tiếng tim mờ" }
            - { k: LS, t: "Tiếng cọ màng ngoài tim*" }
      - name: "ECG"
        group: "Cận lâm sàng"
        cells:
          hcmvc:
            - { k: CLS, t: "Đo trong 10 phút đầu; lặp lại mỗi 30–60 phút" }
            - { k: CLS, t: "ST chênh xuống hoặc T âm sâu, đối xứng (độ nhạy lúc nghỉ ~20%)" }
            - { k: CLS, t: "ST chênh lên vòm, T cao nhọn (tối cấp); sóng Q > 40 mili giây (muộn)" }
            - { k: CLS, t: "NMCT vùng dưới: đo thêm V3R, V4R (chênh lên > 1 mm ở V4R gợi ý thất phải)" }
          dtn-od:
            - { k: CLS, t: "Độ nhạy lúc nghỉ ~20%; thay đổi ST động học trong cơn đau" }
            - { k: CLS, t: "Holter ECG không thay thế gắng sức, không làm thường quy" }
          prinzmetal:
            - { k: CLS, t: "ST chênh lên hoặc chênh xuống thoáng qua khi đau lúc nghỉ" }
            - { k: CLS, t: "Xem xét Holter ECG tìm co thắt mạch vành" }
          ttp-lon:
            - { k: CLS, t: "Nhịp nhanh xoang; trục lệch phải, S ở DI, Q và T ở DIII" }
            - { k: CLS, t: "Có thể có bất thường ST, T" }
          vmnt:
            - { k: CLS, t: "ST chênh lên lan tỏa không theo mạch vành, PR chênh lõm xuống" }
            - { k: CLS, t: "Chèn ép tim cấp: nhịp nhanh xoang, điện thế thấp, so le điện thế" }
      - name: "Xét nghiệm"
        group: "Cận lâm sàng"
        cells:
          hcmvc:
            - { k: CLS, t: "Troponin I/T tăng động học*" }
          dtn-od:
            - { k: CLS, t: "Troponin không tăng động học; bilan lipid, glucose*" }
          prinzmetal:
            - { k: CLS, t: "Troponin để loại trừ NMCT cấp*" }
          ttp-lon:
            - { k: CLS, t: "D-dimer (loại trừ khi nguy cơ thấp–trung bình)*" }
          vmnt:
            - { k: CLS, t: "CRP, bạch cầu, Troponin (tầm soát viêm cơ tim)*" }
      - name: "Hình ảnh học"
        group: "Cận lâm sàng"
        cells:
          hcmvc:
            - { k: CLS, t: "Siêu âm tim: rối loạn vận động vùng*" }
            - { k: CLS, t: "Chụp động mạch vành qua da*" }
          dtn-od:
            - { k: CLS, t: "Nguy cơ thấp: chụp CT động mạch vành" }
            - { k: CLS, t: "Nguy cơ cao: đánh giá chức năng hoặc chụp ĐMV qua da" }
            - { k: CLS, t: "Siêu âm tim đánh giá EF, vận động vùng, van tim" }
          prinzmetal:
            - { k: CLS, t: "Chụp ĐMV hoặc CT ĐMV loại trừ hẹp tắc cố định*" }
          ttp-lon:
            - { k: CLS, t: "CT động mạch phổi (CTPA)*" }
            - { k: CLS, t: "Siêu âm tim đánh giá giãn thất phải*" }
          vmnt:
            - { k: CLS, t: "X-quang ngực: bóng tim to nếu tràn dịch nhiều" }
            - { k: CLS, t: "Siêu âm tim: dịch màng ngoài tim, đè sụp thất phải thì tâm trương" }
  - label: "Kiểu màng phổi"
    sub: "nhói, tăng khi ho, hít sâu"
    caption: "Đau kiểu màng phổi thường một bên, như 'dao đâm' hoặc 'bị bắn', tăng khi thở sâu, ho, hắt hơi; đè cố định thành ngực giảm đau nhưng không phân biệt được với gãy xương sườn."
    layout: { min: 700 }
    columns:
      - { id: ttp, label: "Thuyên tắc phổi", sub: "cần loại trừ ngay", dot: red, highlight: true }
      - { id: tkmp, label: "Tràn khí màng phổi", sub: "cần loại trừ ngay", dot: red, highlight: true }
      - { id: vp-tdmp, label: "Viêm phổi / màng phổi", sub: "có thể kèm TDMP", dot: amber }
      - { id: vmnt-mp, label: "Viêm màng ngoài tim", sub: "lưu ý chèn ép tim cấp", dot: amber }
    rows:
      - name: "Bệnh sử: khởi phát, thời gian"
        group: "Lâm sàng"
        cells:
          ttp:
            - { k: LS, t: "Khởi phát đột ngột*" }
          tkmp:
            - { k: LS, t: "Khởi phát đột ngột*" }
          vp-tdmp:
            - { k: LS, t: "Tiến triển vài ngày, kèm sốt và ho" }
          vmnt-mp: "chưa nêu"
      - name: "Bệnh sử: vị trí, hướng lan"
        group: "Lâm sàng"
        cells:
          ttp:
            - { k: LS, t: "Một bên ngực (vùng nhồi máu phổi)*" }
          tkmp:
            - { k: LS, t: "Một bên ngực*" }
          vp-tdmp:
            - { k: LS, t: "Một bên ngực (vùng viêm hoặc tràn dịch)" }
          vmnt-mp:
            - { k: LS, t: "Vùng trước tim hoặc sau xương ức*" }
      - name: "Bệnh sử: tăng / giảm đau"
        group: "Lâm sàng"
        cells:
          ttp:
            - { k: LS, t: "Tăng khi ho, khi hít thở sâu" }
          tkmp:
            - { k: LS, t: "Tăng khi hít sâu, ho*" }
          vp-tdmp:
            - { k: LS, t: "Tăng khi hít sâu, ho, hắt hơi" }
            - { k: LS, t: "Giảm khi cố định thành ngực; sờ không tăng đau" }
          vmnt-mp:
            - { k: LS, t: "Tăng khi ho, khi hít thở sâu" }
            - { k: LS, t: "Giảm khi ngồi cúi ra trước*" }
      - name: "Bệnh sử: triệu chứng kèm"
        group: "Lâm sàng"
        cells:
          ttp:
            - { k: LS, t: "Khó thở khi nghỉ ngơi" }
            - { k: LS, t: "Ho ra máu*" }
          tkmp:
            - { k: LS, t: "Khó thở đột ngột*" }
          vp-tdmp:
            - { k: LS, t: "Sốt (38,5–39,5°C), ho đàm vàng đục, mệt, khó thở" }
            - { k: LS, t: "Sốt nhẹ về chiều, ho ra máu (lưu ý lao phổi)" }
          vmnt-mp:
            - { k: LS, t: "Có thể sốt, mệt, khó thở*" }
      - name: "Tiền căn, yếu tố nguy cơ"
        group: "Lâm sàng"
        cells:
          ttp:
            - { k: LS, t: "Có thể không ghi nhận yếu tố nguy cơ" }
            - { k: LS, t: "Gãy xương dài, chuyển dạ; bất động, ung thư*" }
          tkmp:
            - { k: LS, t: "Chấn thương ngực, COPD, kén khí phổi, nam trẻ cao gầy*" }
          vp-tdmp:
            - { k: LS, t: "Lao phổi cũ, hút thuốc lá, bệnh phổi mạn" }
          vmnt-mp:
            - { k: LS, t: "Chấn thương, ác tính, urê huyết cao, nhiễm trùng" }
      - name: "Khám thực thể"
        group: "Lâm sàng"
        cells:
          ttp:
            - { k: LS, t: "Nhịp tim nhanh" }
            - { k: LS, t: "SpO2 giảm, sưng đau một bên chân*" }
          tkmp:
            - { k: LS, t: "Gõ vang, rung thanh giảm, rì rào phế nang giảm*" }
            - { k: LS, t: "Tụt huyết áp, lệch khí quản nếu áp lực*" }
          vp-tdmp:
            - { k: LS, t: "Môi khô, lưỡi dơ, ran nổ" }
            - { k: LS, t: "Nếu TDMP: gõ đục, rung thanh giảm, giảm âm phế bào" }
            - { k: LS, t: "Đẩy lệch trung thất nếu dịch nhiều" }
          vmnt-mp:
            - { k: LS, t: "Chèn ép tim: tụt huyết áp, tĩnh mạch cảnh nổi, tiếng tim mờ" }
            - { k: LS, t: "Tiếng cọ màng ngoài tim*" }
      - name: "ECG"
        group: "Cận lâm sàng"
        cells:
          ttp:
            - { k: CLS, t: "Nhịp nhanh xoang; trục lệch phải, S ở DI, Q và T ở DIII" }
          tkmp:
            - { k: CLS, t: "Thường chỉ nhịp nhanh xoang, ít đặc hiệu*" }
          vp-tdmp:
            - { k: CLS, t: "Loại trừ nguyên nhân tim mạch (thường nhịp nhanh xoang)*" }
          vmnt-mp:
            - { k: CLS, t: "ST chênh lên lan tỏa, PR chênh lõm xuống" }
            - { k: CLS, t: "Điện thế thấp, so le điện thế nếu chèn ép tim cấp" }
      - name: "Xét nghiệm"
        group: "Cận lâm sàng"
        cells:
          ttp:
            - { k: CLS, t: "D-dimer (khi nguy cơ thấp–trung bình)*" }
          tkmp:
            - { k: CLS, t: "Khí máu động mạch nếu suy hô hấp*" }
          vp-tdmp:
            - { k: CLS, t: "Phân tích dịch màng phổi nếu có TDMP" }
            - { k: CLS, t: "Công thức máu, CRP/PCT*; đàm tìm lao nếu nghi ngờ" }
          vmnt-mp:
            - { k: CLS, t: "CRP, bạch cầu, Troponin*" }
      - name: "Hình ảnh học"
        group: "Cận lâm sàng"
        cells:
          ttp:
            - { k: CLS, t: "CT động mạch phổi (CTPA)*" }
            - { k: CLS, t: "X-quang ngực: loại trừ nguyên nhân khác*" }
          tkmp:
            - { k: CLS, t: "X-quang ngực thẳng: khoảng sáng vô mạch, mất vân phổi*" }
            - { k: CLS, t: "CT ngực hoặc siêu âm phổi nếu lượng ít*" }
          vp-tdmp:
            - { k: CLS, t: "X-quang ngực thẳng: đông đặc hoặc TDMP" }
            - { k: CLS, t: "CT ngực khi cần tìm tổn thương ẩn" }
          vmnt-mp:
            - { k: CLS, t: "X-quang ngực: bóng tim to nếu tràn dịch nhiều" }
            - { k: CLS, t: "Siêu âm tim: dịch màng ngoài tim, đè sụp thất phải thì tâm trương" }
  - label: "Như xé, dao đâm"
    sub: "khởi phát đột ngột, dữ dội"
    caption: "Cần phân biệt tối cấp giữa bóc tách động mạch chủ cấp và NMCT cấp; ngoài ra viêm màng phổi cũng có thể được mô tả đau như 'dao đâm' nhưng tăng khi hít sâu."
    layout: { min: 580 }
    columns:
      - { id: boc-tach, label: "Bóc tách ĐM chủ cấp", sub: "cần loại trừ ngay", dot: red, highlight: true }
      - { id: nmct-pb, label: "NMCT cấp", sub: "cần phân biệt ngay", dot: red }
      - { id: vmp-pb, label: "Viêm màng phổi", sub: "nhói 'dao đâm' một bên", dot: amber }
    rows:
      - name: "Bệnh sử: khởi phát, thời gian"
        group: "Lâm sàng"
        cells:
          boc-tach:
            - { k: LS, t: "Khởi phát cấp tính, dữ dội ngay từ đầu" }
          nmct-pb:
            - { k: LS, t: "Khởi phát bán cấp (vài phút), đau nhiều" }
          vmp-pb:
            - { k: LS, t: "Thường kèm bệnh cảnh sốt, ho trước đó" }
      - name: "Bệnh sử: vị trí, hướng lan"
        group: "Lâm sàng"
        cells:
          boc-tach:
            - { k: LS, t: "Ngực, đau lan sau lưng" }
          nmct-pb:
            - { k: LS, t: "Giữa ngực / sau xương ức, lan cổ, hàm, vai, cánh tay" }
          vmp-pb:
            - { k: LS, t: "Một bên ngực" }
      - name: "Bệnh sử: tăng / giảm đau"
        group: "Lâm sàng"
        cells:
          boc-tach: "chưa nêu"
          nmct-pb:
            - { k: LS, t: "Không giảm với nitrate" }
          vmp-pb:
            - { k: LS, t: "Tăng khi hít sâu, ho, hắt hơi; giảm khi cố định thành ngực" }
      - name: "Bệnh sử: triệu chứng kèm"
        group: "Lâm sàng"
        cells:
          boc-tach:
            - { k: LS, t: "Tụt huyết áp, ngất, dấu thiếu máu tạng*" }
          nmct-pb:
            - { k: LS, t: "Vã mồ hôi, lo lắng nhiều, buồn nôn, nôn" }
          vmp-pb:
            - { k: LS, t: "Sốt, ho, khó thở" }
      - name: "Tiền căn, yếu tố nguy cơ"
        group: "Lâm sàng"
        cells:
          boc-tach:
            - { k: LS, t: "Tăng huyết áp*" }
            - { k: LS, t: "Hội chứng Marfan, van ĐM chủ hai mảnh*" }
          nmct-pb:
            - { k: LS, t: "Tăng huyết áp, đái tháo đường" }
          vmp-pb:
            - { k: LS, t: "Lao phổi cũ, bệnh phổi mạn" }
      - name: "Khám thực thể"
        group: "Lâm sàng"
        cells:
          boc-tach:
            - { k: LS, t: "Chênh lệch huyết áp hai tay, mất hoặc lệch mạch*" }
            - { k: LS, t: "Âm thổi tâm trương hở van ĐM chủ*" }
          nmct-pb:
            - { k: LS, t: "Không điểm đau thành ngực; mạch/HA hai bên thường đều*" }
          vmp-pb:
            - { k: LS, t: "Ran nổ hoặc hội chứng 3 giảm nếu kèm TDMP" }
      - name: "ECG"
        group: "Cận lâm sàng"
        cells:
          boc-tach:
            - { k: CLS, t: "Loại trừ NMCT kèm theo (có thể ST chênh nếu lan lỗ vành)*" }
          nmct-pb:
            - { k: CLS, t: "ST chênh lên vòm / chênh xuống hoặc T âm sâu đối xứng" }
          vmp-pb:
            - { k: CLS, t: "Loại trừ thiếu máu cơ tim*" }
      - name: "Xét nghiệm"
        group: "Cận lâm sàng"
        cells:
          boc-tach:
            - { k: CLS, t: "D-dimer, Troponin, creatinin (trước cản quang)*" }
          nmct-pb:
            - { k: CLS, t: "Troponin động học tăng*" }
          vmp-pb:
            - { k: CLS, t: "Phân tích dịch màng phổi nếu kèm TDMP" }
            - { k: CLS, t: "Công thức máu, CRP/PCT*" }
      - name: "Hình ảnh học"
        group: "Cận lâm sàng"
        cells:
          boc-tach:
            - { k: CLS, t: "CTA ngực*" }
            - { k: CLS, t: "Siêu âm tim qua thực quản khi huyết động không ổn*" }
          nmct-pb:
            - { k: CLS, t: "Siêu âm tim (rối loạn vận động vùng); chụp ĐMV qua da*" }
          vmp-pb:
            - { k: CLS, t: "X-quang ngực thẳng: phát hiện viêm phổi / TDMP" }
  - label: "Nóng rát"
    sub: "sau xương ức"
    caption: "Không loại trừ thiếu máu cục bộ cơ tim chỉ vì đau kiểu nóng rát; luôn đo ECG trong 10 phút đầu trước khi quy kết cho trào ngược dạ dày – thực quản (GERD)."
    layout: { min: 580 }
    columns:
      - { id: tmct-nr, label: "Thiếu máu cơ tim", sub: "bắt buộc loại trừ", dot: red, highlight: true }
      - { id: gerd, label: "GERD", sub: "trào ngược dạ dày – thực quản", dot: blue }
      - { id: th-khac, label: "Loét dạ dày / TQ khác", sub: "cân nhắc sau loại trừ tim", dot: gray }
    rows:
      - name: "Bệnh sử: khởi phát, thời gian"
        group: "Lâm sàng"
        cells:
          tmct-nr:
            - { k: LS, t: "Khi gắng sức (ĐTN) hoặc lúc nghỉ (HCMVC)" }
          gerd:
            - { k: LS, t: "Liên quan bữa ăn, nằm ngay sau ăn*" }
          th-khac:
            - { k: LS, t: "Liên quan bữa ăn hoặc thuốc kích ứng niêm mạc*" }
      - name: "Bệnh sử: vị trí, hướng lan"
        group: "Lâm sàng"
        cells:
          tmct-nr:
            - { k: LS, t: "Sau xương ức hoặc giữa ngực; lan cổ, hàm, vai, cánh tay" }
          gerd:
            - { k: LS, t: "Sau xương ức, có thể lan lên cổ*" }
          th-khac:
            - { k: LS, t: "Thượng vị hoặc sau xương ức*" }
      - name: "Bệnh sử: tăng / giảm đau"
        group: "Lâm sàng"
        cells:
          tmct-nr:
            - { k: LS, t: "ĐTN ổn định giảm với nitrate; HCMVC không giảm" }
          gerd:
            - { k: LS, t: "Giảm với antacid*" }
          th-khac:
            - { k: LS, t: "Có thể giảm với antacid / ức chế tiết acid*" }
      - name: "Bệnh sử: triệu chứng kèm"
        group: "Lâm sàng"
        cells:
          tmct-nr:
            - { k: LS, t: "Vã mồ hôi, buồn nôn, lo lắng nhiều, khó thở (HCMVC)" }
          gerd:
            - { k: LS, t: "Ợ chua, ợ trớ thức ăn*" }
          th-khac:
            - { k: LS, t: "Ợ nóng, khó nuốt hoặc nuốt đau, buồn nôn*" }
      - name: "Tiền căn, yếu tố nguy cơ"
        group: "Lâm sàng"
        cells:
          tmct-nr:
            - { k: LS, t: "Tăng huyết áp, đái tháo đường" }
          gerd: "chưa nêu"
          th-khac:
            - { k: LS, t: "Tiền căn loét dạ dày – tá tràng, dùng NSAID*" }
      - name: "Khám thực thể"
        group: "Lâm sàng"
        cells:
          tmct-nr:
            - { k: LS, t: "Không điểm đau thành ngực" }
          gerd: "không có yếu tố chắc chắn"
          th-khac:
            - { k: LS, t: "Có thể ấn đau vùng thượng vị*" }
      - name: "ECG"
        group: "Cận lâm sàng"
        cells:
          tmct-nr:
            - { k: CLS, t: "Đo trong 10 phút đầu; ST chênh xuống/lên hoặc T âm sâu đối xứng" }
          gerd:
            - { k: CLS, t: "Bắt buộc đo ECG để loại trừ thiếu máu cơ tim*" }
          th-khac:
            - { k: CLS, t: "Bắt buộc đo ECG để loại trừ thiếu máu cơ tim*" }
      - name: "Xét nghiệm"
        group: "Cận lâm sàng"
        cells:
          tmct-nr:
            - { k: CLS, t: "Troponin động học*" }
          gerd:
            - { k: CLS, t: "Troponin nếu còn nghi ngờ HCMVC*" }
          th-khac:
            - { k: CLS, t: "Công thức máu nếu nghi xuất huyết; Troponin loại trừ tim*" }
      - name: "Hình ảnh học"
        group: "Cận lâm sàng"
        cells:
          tmct-nr:
            - { k: CLS, t: "Siêu âm tim, CT ĐMV hoặc chụp ĐMV tùy nguy cơ" }
          gerd:
            - { k: CLS, t: "Nội soi thực quản – dạ dày – tá tràng khi có dấu báo động*" }
          th-khac:
            - { k: CLS, t: "Nội soi tiêu hóa trên*" }
  - label: "Khu trú, theo tư thế"
    sub: "thành ngực, cơ xương khớp"
    caption: "Có điểm đau thành ngực gợi ý nguyên nhân cơ xương khớp nhưng không loại trừ hoàn toàn thiếu máu cơ tim nếu người bệnh có yếu tố nguy cơ."
    layout: { min: 580 }
    columns:
      - { id: thanh-nguc, label: "Đau thành ngực", sub: "cơ, xương, sụn sườn", dot: green }
      - { id: vmp-tn, label: "Viêm màng phổi / gãy sườn", sub: "đều giảm khi cố định ngực", dot: amber }
      - { id: tmct-tn, label: "Thiếu máu cơ tim", sub: "đối chiếu để không bỏ sót", dot: red }
    rows:
      - name: "Bệnh sử: khởi phát, thời gian"
        group: "Lâm sàng"
        cells:
          thanh-nguc:
            - { k: LS, t: "Thường đau nhiều hơn khi nghỉ; kéo dài liên tục" }
          vmp-tn:
            - { k: LS, t: "Viêm màng phổi: kèm sốt, ho" }
            - { k: LS, t: "Gãy xương sườn: sau chấn thương*" }
          tmct-tn:
            - { k: LS, t: "Xảy ra khi gắng sức (ĐTN) hoặc lúc nghỉ (HCMVC); từng cơn" }
      - name: "Bệnh sử: vị trí, hướng lan"
        group: "Lâm sàng"
        cells:
          thanh-nguc:
            - { k: LS, t: "Đau khu trú" }
          vmp-tn:
            - { k: LS, t: "Một bên ngực" }
          tmct-tn:
            - { k: LS, t: "Đau lan (cổ, hàm, vai, cánh tay)" }
      - name: "Bệnh sử: tăng / giảm đau"
        group: "Lâm sàng"
        cells:
          thanh-nguc:
            - { k: LS, t: "Liên quan đến tư thế, khi xoay trở" }
          vmp-tn:
            - { k: LS, t: "Tăng khi hít sâu, ho; giảm khi đè cố định thành ngực" }
          tmct-tn:
            - { k: LS, t: "Liên quan đến gắng sức" }
      - name: "Bệnh sử: triệu chứng kèm"
        group: "Lâm sàng"
        cells:
          thanh-nguc:
            - { k: LS, t: "Không triệu chứng toàn thân; bóng nước nếu Herpes zoster*" }
          vmp-tn:
            - { k: LS, t: "Sốt, ho đàm hoặc khó thở (nếu viêm màng phổi/TDMP)" }
          tmct-tn:
            - { k: LS, t: "Vã mồ hôi, buồn nôn, khó thở (nếu HCMVC)" }
      - name: "Tiền căn, yếu tố nguy cơ"
        group: "Lâm sàng"
        cells:
          thanh-nguc:
            - { k: LS, t: "Chấn thương, vận động hoặc ho gắng sức*" }
          vmp-tn:
            - { k: LS, t: "Bệnh phổi trước đó hoặc chấn thương ngực*" }
          tmct-tn:
            - { k: LS, t: "Tăng huyết áp, đái tháo đường" }
      - name: "Khám thực thể"
        group: "Lâm sàng"
        cells:
          thanh-nguc:
            - { k: LS, t: "Có điểm đau thành ngực" }
          vmp-tn:
            - { k: LS, t: "Cố định thành ngực không phân biệt được hai nguyên nhân" }
            - { k: LS, t: "Gõ đục, rung thanh giảm, giảm âm phế bào nếu TDMP" }
          tmct-tn:
            - { k: LS, t: "Không điểm đau thành ngực" }
      - name: "ECG"
        group: "Cận lâm sàng"
        cells:
          thanh-nguc:
            - { k: CLS, t: "Thường bình thường; đo loại trừ tim nếu có nguy cơ*" }
          vmp-tn:
            - { k: CLS, t: "Loại trừ tim mạch nếu đau không điển hình*" }
          tmct-tn:
            - { k: CLS, t: "Đo trong 10 phút đầu (độ nhạy lúc nghỉ ~20%)" }
      - name: "Xét nghiệm"
        group: "Cận lâm sàng"
        cells:
          thanh-nguc:
            - { k: CLS, t: "Không cần xét nghiệm đặc hiệu khi rõ cơ xương khớp*" }
          vmp-tn:
            - { k: CLS, t: "Phân tích dịch màng phổi nếu có TDMP" }
            - { k: CLS, t: "Công thức máu, CRP*" }
          tmct-tn:
            - { k: CLS, t: "Troponin động học nếu nghi ngờ HCMVC*" }
      - name: "Hình ảnh học"
        group: "Cận lâm sàng"
        cells:
          thanh-nguc:
            - { k: CLS, t: "X-quang ngực hoặc sườn nếu nghi chấn thương, gãy xương*" }
          vmp-tn:
            - { k: CLS, t: "X-quang ngực thẳng: tìm viêm phổi, TDMP hoặc gãy sườn*" }
          tmct-tn:
            - { k: CLS, t: "Siêu âm tim, CT ĐMV hoặc chụp ĐMV tùy phân tầng nguy cơ" }
```

```matrix
title: Sơ đồ tiếp cận đau ngực theo kiểu đau
filters: [display]
columnStyle: box
layout: { head: 78, min: 600 }
note: "TC: sách Tiếp cận vấn đề (Bài 1 nếu không ghi bài); CĐ: sách Chẩn đoán (kèm số bài). Dấu * là chưa có trong hai sách (tiêu chuẩn Lyon 2.0 đã tra, hoặc suy từ cơ chế), cần kiểm chứng."
tabs:
  - label: "Siết chặt, đè ép"
    sub: "vành, màng tim, phổi, van"
    default: true
    layout: { min: 1000 }
    caption: "Giao thoa: nóng rát cũng gặp ở thiếu máu cục bộ cơ tim, và nitroglycerin cũng giảm đau ở co thắt thực quản (xem tab Nóng rát). Thiếu máu cơ tim có thể chỉ biểu hiện khó thở hoặc lo lắng mơ hồ."
    columns:
      - { id: vanh, label: "Vành mạn", sub: "ĐTN ổn định, co thắt, vi mạch" }
      - { id: hcmvc, label: "HCMVC", sub: "NMCT, ĐTN không ổn định" }
      - { id: vmnt, label: "Viêm màng ngoài tim cấp" }
      - { id: ttp, label: "Thuyên tắc phổi lớn" }
      - { id: tang-ap, label: "Tăng áp ĐM phổi" }
      - { id: hep, label: "Hẹp van ĐMC nặng" }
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
      - { id: boc-tach, label: "Bóc tách ĐM chủ" }
      - { id: ttp, label: "Thuyên tắc phổi" }
      - { id: tkmp, label: "Tràn khí màng phổi tự phát" }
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
      - { id: viem-phoi, label: "Viêm phổi" }
      - { id: mang-phoi, label: "Viêm màng phổi, tràn dịch màng phổi" }
      - { id: ttp, label: "Thuyên tắc phổi" }
      - { id: tkmp, label: "Tràn khí màng phổi" }
      - { id: vmnt, label: "Viêm màng ngoài tim" }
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
      - { id: gerd, label: "GERD, viêm thực quản" }
      - { id: loet, label: "Loét dạ dày – tá tràng" }
      - { id: co-that, label: "Co thắt thực quản" }
      - { id: mat-tuy, label: "Túi mật, tụy" }
      - { id: thung, label: "Thủng, vỡ thực quản" }
      - { id: tmcb, label: "Thiếu máu cục bộ cơ tim", sub: "giao thoa" }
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
      - { id: sun-suon, label: "Viêm sụn sườn" }
      - { id: cang-co, label: "Căng cơ, chấn thương" }
      - { id: dia-dem, label: "Đĩa đệm cột sống cổ" }
      - { id: herpes, label: "Herpes zoster" }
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
      - { id: tam-ly, label: "Đau ngực do tâm lý" }
      - { id: ac-tinh, label: "Bệnh màng phổi ác tính" }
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

## Bệnh sử đau ngực

```matrix
title: "Đau ngực: gemini bản đồ cơ quan × cơ chế"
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
