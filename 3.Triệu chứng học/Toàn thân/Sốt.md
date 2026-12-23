## Lí thuyết

```matrix
title: "Sốt: bản đồ nguyên nhân (nhiễm trùng và không nhiễm trùng)"
note: "Mục có * : nguồn chỉ nêu tên bệnh, phần xếp tác nhân hoặc phân loại là suy từ kiến thức ngoài nguồn, cần đối chiếu. Nhiễm trùng cấp nói chung được nguồn xếp vào sốt dưới 1 tuần, chưa gắn chấm cho từng bệnh."
cellStyle: fill
legend: [a, c, n]
courseLabels: { a: "Nguồn xếp sốt dưới 1 tuần", c: "Nguồn xếp sốt trên 1 tuần", n: "Nguồn chưa nói rõ" }
tabs:
  - label: "Nhiễm trùng"
    sub: "cơ quan × tác nhân"
    default: true
    columns:
      - { id: vt, label: "Vi trùng" }
      - { id: sv, label: "Siêu vi" }
      - { id: ksc, label: "Ký sinh trùng" }
      - { id: nam, label: "Nấm" }
      - { id: ve, label: "Ve mò, Rickettsia, xoắn khuẩn" }
    rows:
      - name: "Hô hấp"
        cells:
          vt:
            - { c: n, t: "Viêm phổi thùy (sốt liên tục)*" }
            - { c: n, t: "Viêm phổi sau thủ thuật, nhiễm trùng bệnh viện*" }
            - { c: c, t: "Lao (hội chứng nhiễm lao chung: sốt về chiều, chán ăn, sụt cân, đổ mồ hôi trộm)" }
          sv:
            - { c: n, t: "Cúm (hội chứng nhiễm trùng hô hấp, vùng dịch cúm, gia cầm chết hàng loạt)*" }
          ksc: "chưa nêu"
          nam: "chưa nêu"
          ve: "chưa nêu"
      - name: "Thần kinh trung ương"
        cells:
          vt:
            - { c: n, t: "Viêm màng não (sốt liên tục; đau đầu, nôn ói, cổ gượng)*" }
          sv: "chưa nêu"
          ksc: "chưa nêu"
          nam: "chưa nêu"
          ve: "chưa nêu"
      - name: "Tim"
        cells:
          vt:
            - { c: c, t: "Viêm nội tâm mạc nhiễm khuẩn bán cấp (sốt dao động; suy tim, âm thổi, dấu ngoại biên)" }
          sv: "chưa nêu"
          ksc: "chưa nêu"
          nam: "chưa nêu"
          ve: "chưa nêu"
      - name: "Tiết niệu"
        cells:
          vt:
            - { c: n, t: "Viêm đài bể thận (sốt liên tục)*" }
            - { c: n, t: "Nhiễm trùng tiểu (sau đặt thông tiểu)*" }
          sv: "chưa nêu"
          ksc: "chưa nêu"
          nam: "chưa nêu"
          ve: "chưa nêu"
      - name: "Gan mật, tiêu hóa"
        cells:
          vt:
            - { c: n, t: "Nhiễm trùng đường mật (tam chứng Charcot)*" }
            - { c: n, t: "Thương hàn (rối loạn tiêu hóa, vùng dịch tễ; sốt liên tục; mạch-nhiệt phân ly)*" }
            - { c: n, t: "Tiêu chảy do C. difficile (sau dùng kháng sinh)" }
          sv:
            - { c: n, t: "Viêm gan virus (sau du lịch, ủ bệnh trên 21 ngày)" }
          ksc:
            - { c: n, t: "Áp-xe gan do amip (đau hạ sườn phải, sốt, gan to: tam chứng Fontan)" }
            - { c: n, t: "Nhiễm amip (sốt dao động)" }
            - { c: n, t: "Hội chứng ấu trùng di chuyển, Larva migrans nội tạng (sốt dao động)*" }
          nam: "chưa nêu"
          ve: "chưa nêu"
      - name: "Khớp, da, mô mềm, vết mổ"
        cells:
          vt:
            - { c: n, t: "Viêm khớp do lậu cầu (sốt cách 12 giờ)" }
            - { c: n, t: "Nhiễm trùng vết thương, áp-xe (sau thủ thuật)*" }
          sv: "chưa nêu"
          ksc: "chưa nêu"
          nam: "chưa nêu"
          ve: "chưa nêu"
      - name: "Toàn thân, máu, hệ võng nội mô"
        cells:
          vt:
            - { c: n, t: "Nhiễm trùng huyết (sau thủ thuật)*" }
            - { c: n, t: "Sốt Malta, Brucellosis (sốt liên tục)*" }
            - { c: n, t: "Nhiễm leptospira (sau du lịch, ủ bệnh dưới 21 ngày)*" }
          sv:
            - { c: n, t: "Nhiễm HIV (sốt dao động); HIV cấp tính (ủ bệnh trên 21 ngày)" }
            - { c: n, t: "Tăng đơn nhân nhiễm trùng (sốt dao động)*" }
            - { c: n, t: "Sốt xuất huyết, Dengue, sốt vàng (mùa mưa, vùng dịch tễ)*" }
          ksc:
            - { c: a, t: "Sốt rét ác tính" }
            - { c: c, t: "Sốt rét (sốt cơn; vùng dịch tễ duyên hải, rừng núi)" }
            - { c: n, t: "Kala-azar, Leishmania nội tạng (sốt cách 12 giờ)" }
            - { c: n, t: "Bệnh ngủ châu Phi (sau du lịch)*" }
          nam: "chưa nêu"
          ve:
            - { c: n, t: "Sốt mò (đi rừng rẫy, hạch to, loét da)" }
            - { c: n, t: "Sốt triền sông Nhật Bản (do Rickettsia)" }
            - { c: n, t: "Sốt phát ban (sốt liên tục)*" }
            - { c: n, t: "Sốt tái phát do Borrelia (qua chí, rận, ve, mò)" }
  - label: "Không nhiễm trùng"
    sub: "nhóm nguyên nhân"
    columns:
      - { id: benh, label: "Bệnh được nguồn nêu" }
      - { id: goiy, label: "Bối cảnh gợi ý (theo nguồn)" }
    rows:
      - name: "Ác tính"
        cells:
          benh:
            - { c: c, t: "Ung thư (nói chung)" }
            - { c: n, t: "Lymphoma (sốt Pel-Ebstein), bệnh bạch cầu ác tính" }
            - { c: n, t: "Ung thư di căn gan, ung thư tế bào thận, ung thư tụy" }
          goiy:
            - { c: n, t: "Sụt cân, đau nhức xương" }
      - name: "Viêm, tự miễn"
        cells:
          benh:
            - { c: c, t: "Bệnh tự miễn (nói chung)" }
            - { c: n, t: "Lupus ban đỏ hệ thống, viêm đa khớp dạng thấp" }
            - { c: n, t: "Thấp khớp cấp, sốt do thấp" }
            - { c: n, t: "Viêm động mạch tế bào khổng lồ, u hạt Wegener, viêm đa động mạch dạng nốt" }
          goiy:
            - { c: n, t: "Phát ban hoặc viêm khớp; tiền căn gia đình có bệnh lý viêm" }
      - name: "Tai biến mạch máu, thuyên tắc"
        cells:
          benh:
            - { c: n, t: "Nhồi máu cơ tim, nhồi máu não" }
            - { c: n, t: "Thuyên tắc phổi" }
          goiy: "chưa nêu"
      - name: "Chuyển hóa, nội tiết"
        cells:
          benh:
            - { c: a, t: "Gout" }
            - { c: n, t: "Cường giáp, suy thượng thận" }
          goiy: "chưa nêu"
      - name: "Tổn thương trung tâm điều nhiệt"
        cells:
          benh:
            - { c: n, t: "Xuất huyết não, u não" }
          goiy: "chưa nêu"
      - name: "Chấn thương cơ học"
        cells:
          benh:
            - { c: n, t: "Gãy xương, dập cơ" }
          goiy: "chưa nêu"
      - name: "Thuốc"
        cells:
          benh:
            - { c: a, t: "Sốt do thuốc (carbamazepine, kháng sinh)" }
          goiy:
            - { c: n, t: "Dùng loại thuốc mới" }
      - name: "Khác"
        cells:
          benh:
            - { c: n, t: "Sốt tự tạo, sốt giả tạo (không có triệu chứng ngoài da, không tăng nhịp tim)" }
            - { c: n, t: "Sarcoidosis, viêm tụy" }
          goiy: "chưa nêu"
  - label: "Kiểu hình sốt"
    sub: "cách sách phân loại"
    columns:
      - { id: dn, label: "Định nghĩa (nguồn)" }
      - { id: nn, label: "Nguyên nhân (nguồn)" }
    rows:
      - name: "Sốt liên tục"
        cells:
          dn:
            - { t: "Thân nhiệt luôn trên mức bình thường trong ngày, dao động không quá 1°C" }
          nn:
            - { t: "Viêm phổi thùy, thương hàn, viêm màng não, viêm đài bể thận" }
            - { t: "Sốt Malta, sốt phát ban, sốt mò, sốt triền sông Nhật Bản" }
      - name: "Sốt dao động"
        cells:
          dn:
            - { t: "Thân nhiệt luôn trên mức bình thường, dao động hơn 1°C" }
          nn:
            - { t: "Viêm nội tâm mạc nhiễm khuẩn, tăng đơn nhân nhiễm trùng, hội chứng ấu trùng di chuyển, nhiễm amip, nhiễm HIV" }
            - { t: "Thấp khớp cấp (không NT)" }
      - name: "Sốt cơn"
        cells:
          dn:
            - { t: "Tăng trên mức bình thường một khoảng rồi về bình thường, lặp lại chu kỳ" }
          nn:
            - { t: "Cách 12 giờ: Kala-azar, viêm khớp do lậu cầu" }
            - { t: "Cách 12 giờ (không NT): viêm khớp vị thành niên*, sốt do thuốc (carbamazepine)" }
            - { t: "Cách 24 giờ: sốt rét P. falciparum, P. knowlesi" }
            - { t: "Cách 48 giờ: P. vivax, P. ovale. Cách 72 giờ: P. malariae" }
      - name: "Sốt tái phát"
        cells:
          dn:
            - { t: "Sốt vài ngày (thường 3 - 5 ngày), hết vài ngày rồi sốt lại, lặp chu kỳ" }
          nn:
            - { t: "Borrelia recurrentis, crocidurae, hermsii (qua chí, rận, ve, mò)" }
            - { t: "Sốt Pel-Ebstein: lymphoma (không NT), sốt 1 tuần, giảm tuần kế, sốt lại" }
```

### Phân biệt sốt do nhiễm trùng và không do nhiễm trùng

```matrix
title: Phân biệt sốt nhiễm trùng và không nhiễm trùng
filters: [display]
columnStyle: box
layout: { head: 78, min: 460 }
columns:
  - { id: nt, label: "Nhiễm trùng", sub: "Nguyên nhân thường gặp nhất" }
  - { id: knt, label: "Không nhiễm trùng", sub: "Ác tính, viêm, thuốc, khác" }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      nt:
        - { k: LS, t: "Không có yếu tố chắc chắn" }
        - { k: CLS, t: "Cấy máu dương tính đã loại trừ ngoại nhiễm; 2 bộ cùng một tác nhân thì rất khó là ngoại nhiễm*" }
        - { k: CLS, t: "Cấy dịch vô khuẩn dương tính (dịch não tủy*, dịch màng phổi, dịch báng)" }
        - { k: CLS, t: "Sốt rét: phết máu thấy ký sinh trùng" }
        - { k: CLS, t: "Lao: AFB, PCR lao hoặc cấy lao dương tính (đọc theo vị trí lấy bệnh phẩm)" }
        - { k: CLS, t: "Nhiễm khuẩn đường tiểu: cấy nước tiểu đạt ngưỡng và có lâm sàng phù hợp (nam có triệu chứng ≥ 1.000; nữ viêm đài bể thận ≥ 10.000 khúm/mL)" }
        - { k: CLS, t: "Viêm gan siêu vi: anti-HAV IgM; HBsAg kèm anti-HBc IgM; HCV RNA" }
        - { k: CLS, t: "Viêm phổi: thâm nhiễm mới trên X-quang/CT, đi cùng lâm sàng phù hợp; hình ảnh đơn độc không xác định được tác nhân" }
      knt:
        - { k: LS, t: "Sốt do thuốc: hết sốt sau khi ngưng thuốc nghi ngờ, khi không có can thiệp nào khác*" }
        - { k: CLS, t: "Cường giáp: TSH giảm, FT4 và/hoặc FT3 tăng" }
        - { k: CLS, t: "NMCT: troponin tăng và/hoặc giảm, kèm bằng chứng thiếu máu cơ tim cấp" }
        - { k: CLS, t: "Ung thư, lymphoma, viêm mạch: mô bệnh học*" }
        - { k: CLS, t: "Gout: tinh thể urat trong dịch khớp*" }
        - { k: CLS, t: "Lupus: không có xét nghiệm đơn lẻ, phải phối hợp đủ tiêu chuẩn" }
        - { k: CLS, t: "Thuyên tắc phổi: huyết khối trên CT mạch máu phổi" }
        - { k: CLS, t: "Xuất huyết não, u não, nhồi máu não: CT/MRI sọ não" }
        - { k: CLS, t: "Gãy xương: X-quang*" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      nt:
        - { k: LS, t: "Sốt, thường sốt cao, kèm lạnh run" }
        - { k: LS, t: "Triệu chứng ổ nhiễm: ho đàm, đau ngực; tiểu gắt buốt; đau hạ sườn phải; đau đầu, nôn" }
        - { k: LS, t: "Dưới 1 tuần: nhiễm trùng cấp, sốt rét ác tính" }
        - { k: LS, t: "Trên 1 tuần: lao, viêm nội tâm mạc bán cấp, sốt rét" }
        - { k: LS, t: "Dịch tễ: vùng sốt rét, đi rừng rẫy, mùa mưa (sốt xuất huyết), vùng thương hàn, vùng dịch cúm" }
        - { k: LS, t: "Thủ thuật, đặt thông tiểu, nằm viện gần đây; mới dùng kháng sinh (C. difficile)" }
        - { k: LS, t: "Tiếp xúc người bệnh, du lịch, vừa hóa trị" }
        - { k: LS, t: "Môi khô, lưỡi dơ, vẻ mặt nhiễm khuẩn" }
        - { k: LS, t: "Dấu ổ nhiễm: ran nổ, cổ gượng, tam chứng Charcot, tam chứng Fontan" }
        - { k: LS, t: "Âm thổi tim và dấu ngoại biên (viêm nội tâm mạc)" }
        - { k: LS, t: "Hạch to, loét da (sốt mò); mạch-nhiệt phân ly (thương hàn)" }
        - { k: CLS, t: "Vi khuẩn: bạch cầu thường tăng, neutrophil ưu thế" }
        - { k: CLS, t: "Siêu vi: bạch cầu có thể bình thường; cúm, SARS-CoV-2 giảm lympho" }
        - { k: CLS, t: "CRP, procalcitonin tăng, nhất là do vi khuẩn; PCT thường được coi là đặc hiệu hơn" }
        - { k: CLS, t: "Người già, suy giảm miễn dịch có thể không tăng bạch cầu" }
        - { k: CLS, t: "Tìm ổ nhiễm: X-quang ngực, siêu âm, CT; sùi trên siêu âm tim (viêm nội tâm mạc)*" }
      knt:
        - { k: LS, t: "Sụt cân, đau nhức xương (ác tính)" }
        - { k: LS, t: "Phát ban, viêm khớp (bệnh viêm)" }
        - { k: LS, t: "Sốt 1 tuần, giảm 1 tuần rồi sốt lại (Pel-Ebstein, lymphoma)" }
        - { k: LS, t: "Trên 1 tuần: ung thư, bệnh tự miễn. Dưới 1 tuần: thuốc, gout" }
        - { k: LS, t: "Mới dùng thuốc (carbamazepine, kháng sinh)" }
        - { k: LS, t: "Tiền căn gia đình có bệnh lý viêm" }
        - { k: LS, t: "Hạch to (lymphoma)*" }
        - { k: LS, t: "Hồng ban cánh bướm, viêm khớp (lupus)" }
        - { k: LS, t: "Mắt lồi, run tay, nhịp nhanh (cường giáp)" }
        - { k: LS, t: "Sốt tự tạo: không có triệu chứng ngoài da, không tăng nhịp tim" }
        - { k: CLS, t: "VS, CRP có thể tăng nên không đặc hiệu cho nhiễm trùng*" }
        - { k: CLS, t: "Lupus: ANA, anti-dsDNA dương tính, C3 và C4 giảm" }
        - { k: CLS, t: "Khối u, hạch trên siêu âm hoặc CT*" }
        - { k: CLS, t: "Huyết khối, tổn thương não, gãy xương trên hình ảnh" }
  - name: "Loại trừ"
    dot: red
    cells:
      nt:
        - { k: LS, t: "Không có yếu tố chắc chắn" }
        - { k: LS, t: "Bẫy: không lạnh run, không sốt cao vẫn có thể nhiễm trùng*" }
        - { k: LS, t: "Bẫy: không triệu chứng đơn độc nào loại trừ được viêm phổi" }
        - { k: CLS, t: "Không xét nghiệm hay hình ảnh đơn lẻ nào loại trừ cả nhóm" }
        - { k: CLS, t: "Đang nhiễm viêm gan C: HCV RNA dưới ngưỡng phát hiện thì ít khả năng" }
        - { k: CLS, t: "Viêm phúc mạc nguyên phát: dịch báng neutrophil ≤ 250/mm³ thì không đạt tiêu chuẩn" }
        - { k: CLS, t: "Viêm màng não mủ: dịch não tủy bình thường thì rất ít khả năng*" }
        - { k: CLS, t: "Bẫy: bạch cầu bình thường (siêu vi, người già, suy giảm miễn dịch)" }
        - { k: CLS, t: "Bẫy: cấy máu âm tính, nhất là khi ít mẫu* hoặc đã dùng kháng sinh*" }
        - { k: CLS, t: "Bẫy: nitrite và leukocyte âm tính ở thai phụ không loại trừ nhiễm khuẩn tiểu" }
        - { k: CLS, t: "Bẫy: một lần phết máu âm chưa loại trừ sốt rét*" }
        - { k: CLS, t: "Bẫy: X-quang ngực bình thường không loại trừ viêm phổi (giai đoạn sớm, mất nước, giảm bạch cầu hạt)" }
      knt:
        - { k: LS, t: "Không có yếu tố chắc chắn" }
        - { k: LS, t: "Bẫy: tìm được ổ nhiễm không loại trừ bệnh không nhiễm trùng đi kèm*" }
        - { k: CLS, t: "Thuyên tắc phổi: D-dimer âm tính khi nguy cơ lâm sàng thấp" }
        - { k: CLS, t: "NMCT: hs-troponin đạt tiêu chuẩn loại trừ theo lưu đồ 0h/1h hoặc 0h/2h" }
        - { k: CLS, t: "Cường giáp nguyên phát: TSH bình thường*" }
        - { k: CLS, t: "Lupus: ANA âm tính thì rất ít khả năng*" }
        - { k: CLS, t: "Bẫy: acid uric bình thường không loại trừ gout*" }
        - { k: CLS, t: "Bẫy: CT sọ não bình thường không loại trừ nhồi máu não sớm*" }
note: "Dấu * là ngoài hai sách, cần kiểm chứng."
```

### ĐỊNH NGHĨA & CÁC THUẬT NGỮ CỐT LÕI

- **Thân nhiệt bình thường:**
  - Ở người trưởng thành khỏe mạnh, thân nhiệt dao động trung bình từ **36,8°C ± 0,4°C**.
  - Có nhịp điệu sinh học theo ngày: thấp nhất khoảng 6 giờ sáng (dao động quanh 36°C) và cao nhất khoảng 16–18 giờ chiều (có thể lên tới 37,2°C).

- **Sốt (Fever):**
  - Tình trạng thân nhiệt tăng cao hơn ngưỡng dao động bình thường do **thay đổi điểm điều nhiệt (setpoint)** tại trung tâm điều nhiệt vùng hạ đồi.
  - **Tiêu chuẩn xác định sốt:**
    - Thân nhiệt buổi sáng: **> 37,2°C** (đo ở miệng hoặc kẹp nách).
    - Thân nhiệt buổi chiều/đêm: **> 37,7°C** (đo ở miệng hoặc kẹp nách).
  - **Quy đổi vị trí đo:**
    Thân nhiệt Trực tràng = Thân nhiệt Miệng + 0,5oC = Thân nhiệt Nách + 1,0oC

- **Tăng thân nhiệt (Hyperthermia):**
  - Tình trạng thân nhiệt tăng cao mất kiểm soát do môi trường nóng hoặc tăng sản nhiệt quá mức, **vượt quá khả năng thải nhiệt của cơ thể trong khi điểm điều nhiệt tại vùng hạ đồi vẫn không thay đổi**.
  - _Điểm khác biệt quan trọng với sốt:_ Tăng thân nhiệt **không đáp ứng** với các thuốc hạ sốt thông thường (như Paracetamol, NSAIDs).

- **Tăng thân nhiệt ác tính (Hyperpyrexia):**
  - Thân nhiệt tăng cực cao **> 41,5°C**, thường gặp trong nhiễm trùng cực kỳ nặng, tổn thương trung tâm điều nhiệt (như xuất huyết xuất huyết não) hoặc ngộ độc/phản ứng thuốc ác tính.

- **Sốt chưa rõ nguyên nhân (FUO - Fever of Unknown Origin):**
  - Thân nhiệt **> 38,3°C** qua **ít nhất 2 lần đo**, kéo dài **≥ 3 tuần** trên cơ địa không suy giảm miễn dịch, đã được thăm khám lâm sàng và làm các xét nghiệm cơ bản mà chưa tìm ra nguyên nhân.

---

### Cơ chế sinh lý bệnh

Diễn tiến sinh lý bệnh của một cơn sốt trải qua các bước nối tiếp nhau:

[Tác nhân gây sốt ngoại sinh longrightarrow Tác nhân gây sốt nội sinh longrightarrow Prostaglandin E2 (PGE2) longrightarrow Nâng điểm điều nhiệt hạ đồi longrightarrow Sốt]

1. **Tác nhân ngoại sinh (Exogenous pyrogens):**
   - Vi khuẩn (vách vi khuẩn Gram âm/Gram dương), vi-rút, nấm, ký sinh trùng, độc tố (LPS), phức hợp miễn dịch hoặc dị nguyên.
2. **Kích thích hệ miễn dịch:**
   - Các tế bào đơn nhân, đại thực bào và tế bào nội mạc mạch máu sản xuất các **Cytokine gây sốt nội sinh (Endogenous pyrogens)**, bao gồm: **Interleukin-1 (IL-1), IL-6, Tumor Necrosis Factor (TNF) và Interferon (IFN)**.
3. **Tổng hợp PGE2:**
   - Các Cytokine theo dòng máu đến kích thích enzyme Cyclooxygenase-2 (COX-2) ở tế bào nội mạc vùng hạ đồi, phóng thích **Prostaglandin E2 (PGE2)**.
4. **Nâng điểm điều nhiệt (Setpoint):**
   - PGE2 gắn vào thụ thể EP3 trên tế bào thần kinh vùng hạ đồi, làm tăng **cAMP**, dẫn đến **nâng điểm điều nhiệt lên mức cao hơn** (ví dụ từ 37°C lên 39°C).
5. **Phản ứng cơ thể khi điểm điều nhiệt tăng:**
   - Khi setpoint bị nâng lên 39°C, cơ thể cảm thấy "đang lạnh" so với điểm điều nhiệt mới (rightarrow) Kích hoạt thần kinh giao cảm gây **co mạch ngoại biên** (để giảm thải nhiệt, làm da tái lạnh) và **co cơ/lạnh run** (để tăng sản nhiệt) (rightarrow) Thân nhiệt tăng vọt đến khi đạt 39°C.

---

### PHÂN LOẠI CÁC KIỂU HÌNH SỐT (Fever Patterns)

| Dạng sốt                        | Đặc điểm biên độ nhiệt                                                                             | Bệnh lý nguyên nhân thường gặp                                                                   |
| :------------------------------ | :------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------- |
| **Sốt liên tục** _(Continuous)_ | Thân nhiệt luôn trên mức bình thường, **dao động trong ngày ≤ 1°C**.                               | Viêm phổi thùy, Thương hàn, Viêm màng não, Viêm đài bể thận, Sốt mò.                             |
| **Sốt dao động** _(Remittent)_  | Thân nhiệt luôn trên mức bình thường, **dao động trong ngày > 1°C**.                               | Viêm nội tâm mạc nhiễm khuẩn, Thấp khớp cấp, Áp-xe sâu, Nhiễm amip.                              |
| **Sốt cơn** _(Intermittent)_    | Thân nhiệt tăng trong một khoảng thời gian, sau đó **trở về bình thường** rồi lặp lại theo chu kỳ. | **Sốt rét** (chu kỳ 24h, 48h, 72h tùy loài _Plasmodium_), Viêm khớp do lậu cầu, Sốt do thuốc.    |
| **Sốt tái phát** _(Relapsing)_  | Sốt kéo dài vài ngày (3–5 ngày), sau đó hết sốt hoàn toàn vài ngày rồi sốt trở lại.                | Sốt do xoắn khuẩn _Borrelia_, **Sốt Pel-Ebstein** trong bệnh U lympho (sốt 1 tuần, nghỉ 1 tuần). |

---

### NGUYÊN NHÂN NỘI KHOA GÂY SỐT

Sốt được chia thành 2 nhóm nguyên nhân chính:

#### Nhóm nguyên nhân do Nhiễm trùng (Thường gặp nhất)

- **Vi khuẩn:** Viêm phổi, nhiễm trùng đường mật, nhiễm trùng tiểu, viêm màng não, viêm nội tâm mạc, nhiễm khuẩn huyết.
- **Vi-rút:** Cúm, Dengue xuất huyết, Epstein-Barr (EBV), CMV, COVID-19.
- **Lao:** Lao phổi, lao màng phổi, lao màng nội, lao màng não, lao ổ bụng.
- **Ký sinh trùng & Nấm:** Sốt rét, áp-xe gan amip, nhiễm nấm hệ thống.

#### Nhóm nguyên nhân Không do Nhiễm trùng

- **Bệnh lý Ác tính:** U lympho (Lymphoma Hodgkin & Non-Hodgkin), Bệnh bạch cầu cấp (Leukemia), Ung thư tế bào thận, Ung thư gan.
- **Bệnh lý Tự miễn & Mô liên kết:** Lupus ban đỏ hệ thống (SLE), Viêm đa khớp dạng thấp, Bệnh Still ở người lớn, Viêm mạch máu (Wegener, PAN).
- **Bệnh lý Nội tiết & Chuyển hóa:** Cơn bão giáp (Thyroid storm), Cơn gút cấp (Gout).
- **Tổn thương mô & Chấn thương:** Nhồi máu cơ tim cấp, Nhồi máu brain diện rộng, Hoại tử mô, Dập cơ, Sau phẫu thuật lớn.
- **Sốt do Thuốc (Drug fever):** Kháng sinh (Beta-lactam, Vancomycin), Carbamazepine, Methyldopa, Phenytoin.
- **Tổn thương trung tâm điều nhiệt:** Xuất huyết não/U brain vùng hạ đồi, Chấn thương sọ não.

---

### Khai thac benh su

Khi tiếp cận bệnh nhân sốt trên lâm sàng, cần khai thác theo 3 bước:

#### Step 1: Xác định tính xác thực của sốt

- Bệnh nhân có thực sự sốt không? Có đo bằng nhiệt kế không?
- Đo ở vị trí nào (nách, miệng, trực tràng)?
- Thân nhiệt cao nhất ghi nhận được là bao nhiêu?

#### Step 2: Khai thác 7 tính chất của cơn sốt

1. **Hoàn cảnh khởi phát:** Xuất hiện từ khi nào? Khởi phát đột ngột hay từ từ?
2. **Nhiệt độ & Biên độ:** Sốt cao hay sốt nhẹ?
3. **Diễn tiến & Kiểu sốt:** Sốt liên tục cả ngày, sốt dao động hay sốt thành từng cơn? (Thời gian mỗi cơn kéo dài bao lâu, khoảng cách giữa các cơn).
4. **Triệu chứng đi kèm cơn sốt:**
   - Có **lạnh run** (gợi ý vi khuẩn vào máu, nhiễm trùng đường mật, viêm đài bể thận, sốt rét)?
   - Có vã mồ hôi, co giật, lơ mơ không?
5. **Hiện tượng Mạch – Nhiệt phân ly (Dấu hiệu Faget):**
   - Bình thường: Khi thân nhiệt tăng 1°C, nhịp tim tăng khoảng 10–15 nhịp/phút.
   - Mạch - nhiệt phân ly: Thân nhiệt sốt rất cao nhưng nhịp tim lại chậm tương đối (< 90 lần/phút) (rightarrow) Gợi ý **Thương hàn**, Sốt mò (_Rickettsia_), _Legionella_.
6. **Thời điểm xuất hiện:** Sốt nhiều vào buổi nào? (Sốt nhẹ về chiều/đêm gợi ý bệnh Lao).
7. **Đáp ứng với thuốc hạ sốt:** Có dùng thuốc hạ sốt không (Paracetamol/Ibuprofen)? Hạ sốt được bao lâu thì sốt lại?

#### Step 3: Tầm soát triệu chứng định hướng ổ nhiễm trùng & Tiền căn

- **Hệ Hô hấp:** Ho, khạc đàm (đàm mủ/gỉ sắt), đau ngực kiểu màng phổi, khó thở, sổ mũi.
- **Hệ Tiêu hóa - Gan Mật:** Đau bụng, vàng da, tiêu chảy, phân mủ/máu.
  - _Tam chứng Charcot (Đau HS P + Sốt + Vàng da):_ Nhiễm trùng đường mật.
  - _Tam chứng Fontan (Sốt + Đau HS P + Gan to):_ Áp-xe gan Amip.
- **Hệ Thần kinh:** Đau đầu dữ dội, nôn ói vọt, cổ gượng, sợ ánh sáng.
- **Hệ Tiết niệu - Sinh dục:** Đau hông lưng, Rung thận (+), tiểu gắt, tiểu buốt, tiểu đục.
- **Cơ xương khớp & Da:** Đau nhức khớp, phát ban da, mụn nhọt, ổ áp-xe dưới da.
- **Tiền căn & Yếu tố dịch tễ:**
  - Lịch sử đi du lịch, đi rừng, sống ở vùng lưu hành dịch (Sốt rét, Sốt xuất huyết, Sốt mò).
  - Tiếp xúc người mắc bệnh Lao, COVID-19.
  - Lịch sử phẫu thuật, nằm viện, đặt catheter, thủ thuật xâm lấn gần đây.
  - Các loại thuốc mới sử dụng gần đây.

---

## Gợi ý tiếp cận

Gợi ý hướng suy nghĩ tiếp cận:

1. HC nhiễm trùng toàn thân: sốt cao, lạnh run, vã mồ hôi kèm môi khô lưỡi dơ (vẻ mặt nhiễm trùng) -> sàng lọc ổ nhiễm trùng
   - CLS: Procalcitonin tăng rất cao (> 2 - 10 ng/mL) và Soi, cấy bệnh phẩm dương tính + làm KS đồ
2. HC đáp ứng viêm toàn thân (SIRS) không do nhiễm trùng
   - Hoại tử mô & chấn thương diện rộng: Viêm tuỵ cấp (giai đoạn sớm), Chấn thương nặng, Bỏng năng, Nhồi máu mô diện rộng (cơ tim, mạc treo và não)
   - Bệnh tự miễn: Bệnh Still (Sốt dao động thành cơn), LUPUS, viêm mạch máu hệ thống và viêm khớp dạng thấp
   - Bệnh lý ác tính: Lymphoma (Sốt Pel-Ebstein), Bạch cầu cấp, Khối u đặc hoại tử trung tâm, Hội chứng Cận ung
   - Nội tiết - chuyển hoá: Cơn bão giáp, cơn gút cấp
   - Thuốc: Hội chứng An thần ác tính (Neuroleptic Malignant Syndrome - NMS) do thuốc chống loạn thần; Tăng thân nhiệt ác tính; Quá mẫn (Drug Fever & DRESS syndrome)
   - Thuyên tắc phổi cấp diện rộng
3. Sốt đơn độc:
   - HC nhiễm lao chung: sốt nhẹ về chiều, chán ăn, sụt cân
   - HC cận ung: chán ăn, sốt, sụt cân
   - Thể nhẹ của các nguyên nhân gây sốt + SIRs: Lupus ban đỏ hệ thống (SLE), Viêm khớp dạng thấp, Viêm đa cơ ở giai đoạn hoạt động nhẹ hay viêm khớp đơn khớp

|              | Nhiễm trùng (+)                                                                       | Nhiễm trùng (-)                                                      |
| :----------- | :------------------------------------------------------------------------------------ | :------------------------------------------------------------------- |
| **SIRS (+)** | **Nhiễm khuẩn toàn thân / Sepsis** _(Viêm phổi nặng, Viêm đường mật...)_              | **SIRS không nhiễm trùng** _(Viêm tụy cấp, Bão giáp, Bệnh Still...)_ |
| **SIRS (-)** | **Nhiễm trùng khu trú nhẹ / Bệnh đặc thù** _(Faget, Người già suy giảm miễn dịch...)_ | **SỐT KHÔNG SIRS & KHÔNG NHIỄM TRÙNG** _(Trường hợp bạn đang hỏi)_   |

---

## Sốt đơn độc

Bệnh nhân có **Sốt** (Thân nhiệt Buổi sáng (> 37,2C) hoặc Buổi chiều (> 37,7C)), nhưng:

1. **KHÔNG có tác nhân vi sinh vật** (vi khuẩn, vi-rút, nấm, ký sinh trùng) xâm nhập gây nhiễm trùng.
2. **KHÔNG thỏa tiêu chuẩn SIRS** (chỉ thỏa 1 tiêu chuẩn sốt, trong khi 3 chỉ số còn lại hoàn toàn bình thường: Mạch (< 90) lần/phút, Nhịp thở (< 20) lần/phút, Bạch cầu máu (4.000 - 12.000/textmm^3)).

Các dấu hiệu TCTT & CLS gợi ý sốt đơn độc:

1. **Sinh hiệu ổn định:** Ngoài nhiệt độ tăng, các chỉ số Mạch ((< 90) l/p), Nhịp thở ((< 20) l/p) và Huyết áp hoàn toàn bình thường.
2. **Dấu ấn viêm / Vi sinh âm tính:**
   - Bạch cầu máu trong giới hạn bình thường ((4.000 - 12.000/textmm^3)).
   - **Procalcitonin (PCT) (< 0,1text ng/mL)** (loại trừ nhiễm khuẩn vi khuẩn toàn thân).
   - Cấy máu, cấy nước tiểu, X-quang ngực không phát hiện ổ nhiễm trùng.
3. **Không đáp ứng với kháng sinh:** Sốt vẫn dai dẳng dù đã dùng <u>kháng sinh phổ rộng</u>, nhưng hạ sốt khi ngưng thuốc nghi ngờ (Sốt do thuốc), khi dùng Corticoid (Bệnh tự miễn) hoặc khi điều trị bệnh nền (Ung thư, Cường giáp).

---

### Trường hợp cụ thể

#### Sốt do Thuốc (Drug Fever) - Thể nhẹ / Đơn thuần

- **Cơ chế:** Phản ứng quá mẫn mức độ nhẹ hoặc rối loạn điều nhiệt do thuốc (như kháng sinh dòng Beta-lactam, Vancomycin, Carbamazepine, Anticonvulsants, Allopurinol, Methyldopa).
- **Đặc điểm lâm sàng:** Bệnh nhân xuất hiện sốt đơn thuần sau khi dùng thuốc vài ngày. Ngoài nhiệt độ tăng, sinh hiệu (mạch, nhịp thở) hoàn toàn ổn định, công thức máu không tăng bạch cầu, không có bất kỳ ổ nhiễm trùng nào. Sốt biến mất hoàn toàn khi ngưng thuốc.

#### Sốt do Khối u / Hội chứng Cận ung (Paraneoplastic Fever / Tumor Fever)

- **Cơ chế:** Khối u tiết ra các cytokine gây sốt (IL-1, IL-6, TNF) tác động trực tiếp lên vùng hạ đồi để nâng điểm điều nhiệt.
- **Ví dụ:** Ung thư tế bào thận (RCC), Ung thư gan (HCC), Bệnh Lymphoma giai đoạn sớm (sốt kiểu Pel-Ebstein).
- **Đặc điểm lâm sàng:** Bệnh nhân sốt kéo dài dai dẳng, chán ăn, sụt cân. Xét nghiệm vi sinh (cấy máu, cấy dịch) hoàn toàn âm tính, không có ổ nhiễm trùng và phản ứng viêm chưa bùng phát toàn thân nên mạch, nhịp thở và bạch cầu máu vẫn nằm trong giới hạn bình thường.

#### Bệnh Lao mạn tính (Hội chứng nhiễm lao chung) - Thể khu trú / Nhẹ

- **Cơ chế:** Phản ứng miễn dịch trung gian tế bào đối với vi khuẩn Lao kéo dài nhưng không bùng phát thành phản ứng viêm cấp tính hệ thống.
- **Đặc điểm lâm sàng:** Bệnh nhân chỉ có **Sốt nhẹ về chiều / đêm** ((37,8C - 38,2C)), vã mồ hôi trộm, mệt mỏi, chán ăn, sụt cân. Bệnh nhân không có biểu hiện nhiễm trùng cấp tính (không sốt cao lạnh run, không môi khô lưỡi dơ), mạch (< 90) lần/phút, nhịp thở và bạch cầu máu bình thường.

#### Bệnh lý Tự miễn & Mô liên kết (Autoimmune Diseases) - Đợt sốt nhẹ dai dẳng

- **Ví dụ:** Lupus ban đỏ hệ thống (SLE), Viêm khớp dạng thấp, Viêm đa cơ ở giai đoạn hoạt động nhẹ.
- **Đặc điểm lâm sàng:** Phức hợp miễn dịch lắng đọng gây kích thích sốt nhẹ, đau khớp, rụng tóc, hồng ban... nhưng chưa tạo ra đợt bùng phát viêm rầm rộ toàn thân. Công thức máu có thể thấy bạch cầu bình thường (hoặc giảm nhẹ trong SLE), mạch và nhịp thở hoàn toàn ổn định.

#### Cơn Gút cấp (Acute Gout) khu trú đơn khớp

- **Cơ chế:** Tinh thể Urat lắng đọng tại khớp (thường là khớp ngón chân cái) kích thích đại thực bào tiết IL-1beta gây sốt nhẹ và viêm tại chỗ.
- **Đặc điểm lâm sàng:** Sưng, nóng, đỏ, đau dữ dội tại 1 khớp, kèm sốt nhẹ. Mạch, nhịp thở và tổng lượng bạch cầu toàn thân chưa biến động đủ để thỏa tiêu chuẩn SIRS.

#### Sốt do Nội tiết & Chuyển hóa nhẹ

- **Cường giáp nhẹ / Nhiễm độc giáp chưa bùng phát Bão giáp:** Tăng chuyển hóa cơ bản làm cơ thể sản sinh nhiều nhiệt gây sốt nhẹ / cảm giác nóng hầm hập. Nhịp tim có thể được kiểm soát ổn định nếu bệnh nhân đang dùng thuốc chẹn Beta.
- **Sốt do Mất nước đơn thuần (Dehydration Fever):** Thường gặp ở người già hoặc trẻ em do giảm lượng nước trong cơ thể làm giảm khả năng thải nhiệt qua mồ hôi, không có phản ứng viêm hay nhiễm trùng.

#### Sốt do Tâm lý / Rối loạn Thần kinh thực vật (Psychogenic Fever)

- **Cơ chế:** Căng thẳng, lo âu mạn tính kích thích hệ thần kinh giao cảm và vùng hạ đồi làm tăng thân nhiệt (thường dao động (37,5C - 38,0C)).
- **Đặc điểm lâm sàng:** Thường gặp ở người trẻ, sốt tăng lên khi gặp áp lực/stress. Nhiệt độ cơ thể không đáp ứng với thuốc hạ sốt Paracetamol. Bilan nhiễm trùng (CRP, Procalcitonin, Bạch cầu) hoàn toàn bình thường.
