## Nguyên nhân buồn nôn

- **Triệu chứng:** buồn nôn. Nguồn gộp bảng nguyên nhân cho «nôn ói», nên mình tạm dùng bảng đó cho buồn nôn.
- **Nguồn:** bài «Nôn ói» (Lý Hữu Tuấn, `ngoai-co-so.md`) là chính. Bổ sung từ phần ứ đọng dạ dày, hẹp môn vị (Bệnh học Ngoại khoa Tiêu hóa) và bài «Nuốt khó».
- **Nhóm lớn:** theo hệ cơ quan và cơ chế toàn thân, bám bảng 2 của bài «Nôn ói».
- **Nhóm nhỏ:** tạng rỗng, tạng đặc, chèn ép ngoài, phúc mạc và mạch máu, cùng các cơ quan ngoài tiêu hóa.
- **Trục rà soát:** cấp (≤ 1 tuần) hay mạn.
- **Khung hỏi:** tính chất nôn (số lần và lượng, trước nôn, sau nôn, liên quan bữa ăn, chất nôn) và triệu chứng đi kèm.

```matrix
title: "Buồn nôn, nôn: bản đồ cơ quan × cơ chế"
cellStyle: fill
legend: [a, c, n, x]
courseLabels: { a: "Cấp (≤ 1 tuần)", c: "Mạn", n: "Nguồn chưa nói rõ", x: "Không gây nôn" }
tabs:
  - label: "Tiêu hóa"
    sub: "trong và quanh ống tiêu hóa"
    default: true
    caption: "Tạng đặc: không có túi thừa. Đau bụng đi kèm gợi ý nguyên nhân tiêu hóa."
    layout: { min: 720 }
    sections:
      - title: "1. Tạng rỗng (từ trên xuống)"
        columns:
          - { id: tac, label: "Tắc" }
          - { id: liet, label: "Liệt, rối loạn vận động" }
          - { id: viem, label: "Viêm" }
          - { id: u, label: "U" }
          - { id: tuithua, label: "Túi thừa" }
        rows:
          - name: "Thực quản, hầu"
            cells:
              tac:
                - { c: x, t: "Tắc thực quản (vd ung thư): trớ, không phải nôn" }
              liet:
                - { c: n, t: "Co thắt tâm vị (bài Nuốt khó ghi nôn ói)" }
              viem:
                - { c: n, t: "GERD" }
              u:
                - { c: x, t: "U gây tắc: trớ" }
              tuithua:
                - { c: n, t: "Túi thừa hầu: nôn thức ăn chưa tiêu (bài Nuốt khó)" }
          - name: "Dạ dày"
            cells:
              tac:
                - { c: n, t: "Hẹp môn vị" }
                - { c: n, t: "Xoắn dạ dày (nôn khan)" }
                - { c: n, t: "Polyp hang vị" }
                - { c: n, t: "Sỏi mật gây tắc (Bouveret)" }
              liet:
                - { c: n, t: "Ứ đọng dạ dày: vô căn 36%" }
                - { c: n, t: "Do đái tháo đường 29%" }
                - { c: n, t: "Sau phẫu thuật 13%" }
              viem:
                - { c: n, t: "Viêm loét dạ dày" }
                - { c: n, t: "Lao dạ dày" }
                - { c: n, t: "Xơ hẹp do uống acid, kiềm" }
              u:
                - { c: n, t: "Ung thư hang vị" }
                - { c: n, t: "Ung thư tâm vị" }
                - { c: n, t: "Lymphoma, carcinoid" }
              tuithua: "chưa nêu"
          - name: "Tá tràng"
            cells:
              tac:
                - { c: n, t: "Tắc tá tràng" }
              liet: "chưa nêu"
              viem:
                - { c: n, t: "Loét tá tràng" }
              u:
                - { c: n, t: "U tá tràng" }
                - { c: n, t: "Ung thư nhú Vater" }
              tuithua: "chưa nêu"
          - name: "Ruột non"
            cells:
              tac:
                - { c: a, t: "Tắc ruột do dây dính, lồng ruột, xoắn ruột, u" }
              liet:
                - { c: n, t: "Liệt ruột: viêm phúc mạc, thuốc, phẫu thuật, hạ K+" }
                - { c: n, t: "Hội chứng ruột kích thích" }
              viem:
                - { c: n, t: "Bệnh Crohn" }
              u:
                - { c: n, t: "U gây tắc ruột" }
              tuithua: "chưa nêu"
          - name: "Đại tràng"
            cells:
              tac:
                - { c: a, t: "Tắc ruột do u đại tràng" }
              liet:
                - { c: n, t: "Hội chứng giả tắc đại tràng" }
              viem: "chưa nêu"
              u:
                - { c: n, t: "U đại tràng (gây tắc)" }
              tuithua: "chưa nêu"
          - name: "Ruột thừa"
            cells:
              tac: "chưa nêu"
              liet: []
              viem:
                - { c: a, t: "Viêm ruột thừa giai đoạn đầu" }
              u: "chưa nêu"
              tuithua: []
          - name: "Đường mật, túi mật"
            cells:
              tac:
                - { c: a, t: "Cơn đau quặn mật" }
              liet: "chưa nêu"
              viem:
                - { c: n, t: "Viêm túi mật" }
              u: "chưa nêu"
              tuithua: "chưa nêu"
      - title: "2. Tạng đặc"
        columns:
          - { id: viem, label: "Viêm" }
          - { id: u, label: "U" }
          - { id: khac, label: "Khác" }
        rows:
          - name: "Gan"
            cells:
              viem:
                - { c: a, t: "Viêm gan cấp" }
              u: "chưa nêu"
              khac:
                - { c: n, t: "Hôn mê gan" }
                - { c: n, t: "Xơ gan tăng áp cửa" }
          - name: "Tụy"
            cells:
              viem:
                - { c: a, t: "Viêm tụy cấp" }
                - { c: c, t: "Viêm tụy mạn" }
              u:
                - { c: n, t: "U đầu tụy" }
              khac:
                - { c: c, t: "Suy tụy mạn" }
      - title: "3. Chèn ép dạ dày, tá tràng từ ngoài"
        columns:
          - { id: chen, label: "Nguyên nhân" }
        rows:
          - name: "Tụy"
            cells:
              chen:
                - { c: n, t: "Nang giả tụy" }
                - { c: n, t: "Tụy hình nhẫn" }
                - { c: n, t: "Ung thư đầu tụy xâm lấn" }
          - name: "Đường mật"
            cells:
              chen:
                - { c: n, t: "Ung thư túi mật, đường mật xâm lấn" }
          - name: "Mạch máu, hạch"
            cells:
              chen:
                - { c: n, t: "Hội chứng ĐM mạc treo tràng trên (Wilkie)" }
                - { c: n, t: "Hạch lao phì đại" }
      - title: "4. Phúc mạc, mạch máu, toàn ổ bụng"
        columns:
          - { id: benh, label: "Nguyên nhân" }
        rows:
          - name: "Phúc mạc, ổ bụng"
            cells:
              benh:
                - { c: a, t: "Viêm phúc mạc" }
                - { c: a, t: "Chấn thương bụng" }
                - { c: n, t: "Ung thư di căn ổ bụng" }
          - name: "Mạch mạc treo"
            cells:
              benh:
                - { c: n, t: "Thiếu máu nuôi ruột" }
  - label: "Thần kinh"
    sub: "trung ương, giác quan, tâm lý"
    caption: "Bẫy: nôn vọt không có buồn nôn báo trước. Rối loạn tri giác, dấu thần kinh định vị, co giật phải nghĩ đến thần kinh trung ương."
    layout: { min: 560 }
    columns:
      - { id: viem, label: "Viêm" }
      - { id: u, label: "U" }
      - { id: chanthuong, label: "Chấn thương" }
      - { id: khac, label: "Khác" }
    rows:
      - name: "Não, màng não"
        sub: "tăng áp lực nội sọ"
        cells:
          viem:
            - { c: a, t: "Viêm não, viêm màng não" }
          u:
            - { c: a, t: "U não" }
          chanthuong:
            - { c: a, t: "Chấn thương sọ não" }
          khac:
            - { c: n, t: "Xuất huyết não" }
      - name: "Tiền đình, tai"
        cells:
          viem:
            - { c: n, t: "Viêm tai giữa" }
          u: "chưa nêu"
          chanthuong: "chưa nêu"
          khac:
            - { c: n, t: "Rối loạn tiền đình" }
            - { c: n, t: "Say tàu xe" }
      - name: "Mắt"
        cells:
          viem: "chưa nêu"
          u: "chưa nêu"
          chanthuong:
            - { c: n, t: "Chấn thương mắt" }
          khac:
            - { c: n, t: "Tăng nhãn áp" }
            - { c: n, t: "Rối loạn vận nhãn" }
      - name: "Mạch máu"
        cells:
          viem: []
          u: []
          chanthuong: []
          khac:
            - { c: n, t: "Migraine" }
      - name: "Tâm lý, tâm thần"
        cells:
          viem: []
          u: []
          chanthuong: []
          khac:
            - { c: n, t: "Nôn do tâm lý, Hysteria" }
            - { c: n, t: "Hội chứng cai thuốc" }
            - { c: n, t: "Trầm cảm, chán ăn, cuồng ăn, nhai lại" }
      - name: "Bệnh thần kinh"
        sub: "qua ứ đọng dạ dày"
        cells:
          viem: []
          u: []
          chanthuong: []
          khac:
            - { c: n, t: "Parkinson, đa xơ cứng" }
            - { c: n, t: "Đột quỵ thân não" }
            - { c: n, t: "Amyloid, rối loạn thần kinh tự chủ" }
  - label: "Nội tiết, chuyển hóa"
    columns:
      - { id: benh, label: "Nguyên nhân" }
    rows:
      - name: "Đường, toan kiềm"
        cells:
          benh:
            - { c: n, t: "Đái tháo đường nhiễm ceton" }
            - { c: n, t: "Toan chuyển hóa" }
      - name: "Điện giải"
        cells:
          benh:
            - { c: n, t: "Tăng calci máu" }
            - { c: n, t: "Tăng hoặc hạ Na+" }
            - { c: n, t: "Tăng hoặc hạ K+" }
      - name: "Thận"
        cells:
          benh:
            - { c: n, t: "Hội chứng urê huyết cao" }
            - { c: c, t: "Suy thận mạn" }
      - name: "Tuyến nội tiết"
        cells:
          benh:
            - { c: n, t: "Cường giáp, suy giáp" }
            - { c: n, t: "Cường cận giáp, nhược cận giáp" }
            - { c: n, t: "Suy thượng thận" }
            - { c: n, t: "U tuyến yên" }
      - name: "Mô liên kết, cận ung"
        sub: "qua ứ đọng dạ dày"
        cells:
          benh:
            - { c: n, t: "Xơ cứng hệ thống (hiếm khi gây nôn)" }
            - { c: n, t: "Hội chứng cận ung: tụy, phổi tế bào nhỏ, vú" }
  - label: "Nhiễm trùng"
    columns:
      - { id: benh, label: "Nguyên nhân" }
    rows:
      - name: "Đường tiêu hóa"
        cells:
          benh:
            - { c: a, t: "Ngộ độc thức ăn" }
            - { c: a, t: "Viêm dạ dày ruột do vi trùng, siêu vi" }
            - { c: n, t: "Ký sinh trùng đường tiêu hóa" }
      - name: "Toàn thân"
        cells:
          benh:
            - { c: a, t: "Nhiễm trùng huyết" }
            - { c: n, t: "AIDS" }
  - label: "Niệu dục, thai"
    columns:
      - { id: benh, label: "Nguyên nhân" }
    rows:
      - name: "Thận, niệu"
        cells:
          benh:
            - { c: a, t: "Viêm đài bể thận cấp" }
            - { c: n, t: "Bệnh thận tắc nghẽn" }
      - name: "Sinh dục nữ"
        cells:
          benh:
            - { c: n, t: "Viêm tai vòi" }
            - { c: n, t: "Viêm nội mạc tử cung" }
            - { c: n, t: "Lạc nội mạc tử cung" }
      - name: "Thai kỳ"
        cells:
          benh:
            - { c: n, t: "Thai nghén" }
            - { c: n, t: "Thai trứng" }
  - label: "Thuốc, độc, khác"
    columns:
      - { id: benh, label: "Nguyên nhân" }
    rows:
      - name: "Thuốc"
        cells:
          benh:
            - { c: n, t: "Kháng sinh, thuốc phiện, thuốc tránh thai" }
            - { c: n, t: "Thuốc chống loạn nhịp, hóa trị" }
            - { c: n, t: "Thuốc hướng tâm thần" }
      - name: "Độc chất"
        cells:
          benh:
            - { c: n, t: "Rượu, thuốc lá" }
            - { c: n, t: "Khí CO, kim loại nặng" }
      - name: "Tim mạch"
        cells:
          benh:
            - { c: a, t: "Nhồi máu cơ tim cấp" }
            - { c: n, t: "Suy tim sung huyết" }
      - name: "Điều trị"
        cells:
          benh:
            - { c: n, t: "Xạ trị" }
```

**Điểm nguồn chưa khớp:** bài «Nôn ói» coi trớ do tắc thực quản không phải nôn. Bài «Nuốt khó» vẫn dùng «nôn» cho co thắt tâm vị và túi thừa hầu.

**Lưu ý:**
- Các ô «chưa nêu» được giữ nguyên, chủ yếu ở cột túi thừa và u của vài tạng.
- Không thêm bệnh ngoài tài liệu, nên không có mục gắn `*`.
- Chấm cấp chỉ gắn khi tên bệnh hoặc bài có ý cấp tính.

**Bước kế tiếp:** giai đoạn 2, bảng **khẳng định** cho các nhóm lớn.


### Phân biệt

```matrix
title: "Buồn nôn, nôn: khẳng định, đặc điểm, loại trừ"
filters: [display]
columnStyle: box
tabs:
  - label: "Nhóm lớn"
    default: true
    layout: { head: 78, min: 960 }
    columns:
      - { id: th, label: "Tiêu hóa", sub: "Hay kèm đau bụng", highlight: true }
      - { id: tk, label: "Thần kinh", sub: "Não, tiền đình, mắt, tâm lý" }
      - { id: nt, label: "Nội tiết, chuyển hóa", sub: "Triệu chứng toàn thân" }
      - { id: nk, label: "Nhiễm trùng", sub: "Dịch tễ, ăn uống" }
      - { id: nd, label: "Niệu dục, thai", sub: "Thận, sinh dục, thai" }
      - { id: khac, label: "Thuốc, độc, khác", sub: "Tiền căn" }
    rows:
      - name: "Khẳng định"
        dot: green
        cells:
          th:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Khẳng định theo từng bệnh (thẻ Tiêu hóa)" }
          tk:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Chưa có trong nguồn, chờ phần nội khoa*" }
          nt:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Chưa nêu tiêu chuẩn khẳng định*" }
            - { k: CLS, t: "Bẫy: hạ Na+, K+ có thể là hậu quả của nôn" }
          nk:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Chưa có trong nguồn, chờ phần nội khoa*" }
          nd:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Chưa nêu tiêu chuẩn khẳng định*" }
          khac:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Chưa có trong nguồn, chờ phần nội khoa*" }
      - name: "Đặc điểm"
        dot: amber
        cells:
          th:
            - { k: LS, t: "Đau bụng trước hoặc cùng lúc nôn" }
            - { k: LS, t: "Sau nôn đỡ đau, hay nôn sau ăn: nghĩ tắc nghẽn" }
            - { k: LS, t: "Sau nôn không đỡ: phản ứng đau bụng, nhiễm trùng" }
            - { k: CLS, t: "Siêu âm, MSCT tìm nguyên nhân" }
          tk:
            - { k: LS, t: "Nôn vọt, rối loạn tri giác, dấu định vị, co giật" }
            - { k: LS, t: "Triệu chứng tiền đình, tai, mắt" }
            - { k: LS, t: "Tiền căn Migraine, rối loạn tâm lý" }
            - { k: CLS, t: "Chưa có trong nguồn*" }
          nt:
            - { k: LS, t: "Cường giáp: mệt, hồi hộp" }
            - { k: LS, t: "Urê huyết cao: phù, tiểu ít" }
            - { k: CLS, t: "Đường huyết, ion đồ, khí máu, hormon giáp" }
            - { k: CLS, t: "Hạ Na+ dưới 120 mEq/L hoặc giảm nhanh: gây nôn" }
          nk:
            - { k: LS, t: "Hội chứng nhiễm trùng" }
            - { k: LS, t: "Dịch tễ, thói quen ăn uống" }
            - { k: CLS, t: "Chưa có trong nguồn*" }
          nd:
            - { k: LS, t: "Triệu chứng hệ niệu, sinh dục" }
            - { k: LS, t: "Nghén, trễ kinh, tiền căn sản khoa" }
            - { k: CLS, t: "Beta HCG" }
          khac:
            - { k: LS, t: "Thuốc, hóa trị, rượu, độc chất, xạ trị" }
            - { k: LS, t: "Triệu chứng nhồi máu cơ tim, suy tim" }
            - { k: CLS, t: "NH3 khi nôn do rượu" }
      - name: "Loại trừ"
        dot: red
        cells:
          th:
            - { k: LS, t: "Bẫy: không đau bụng chưa loại trừ (ứ đọng dạ dày)" }
            - { k: CLS, t: "MSCT giúp loại trừ nhờ độ nhạy cao" }
            - { k: CLS, t: "Bẫy: MSCT không loại trừ ứ đọng dạ dày" }
          tk:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: LS, t: "Bẫy: nôn vọt không có buồn nôn báo trước" }
            - { k: CLS, t: "Chưa có trong nguồn*" }
          nt:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Chưa có trong nguồn*" }
          nk:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Chưa có trong nguồn*" }
          nd:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Chưa có trong nguồn*" }
          khac:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Chưa có trong nguồn*" }
  - label: "Tiêu hóa"
    sub: "chi tiết"
    layout: { head: 78, min: 900 }
    caption: "Nghi tắc ruột: chống chỉ định nội soi dạ dày. Tắc thực quản gây trớ, không phải nôn."
    columns:
      - { id: tr, label: "Tắc ruột cơ học", sub: "Đau, nôn, bí, trướng" }
      - { id: dd, label: "Tắc thoát dạ dày", sub: "Hẹp môn vị, tắc tá tràng" }
      - { id: ud, label: "Ứ đọng dạ dày", sub: "Không tắc cơ học" }
      - { id: cap, label: "Đau bụng cấp", sub: "Ruột thừa, mật, tụy, phúc mạc" }
      - { id: vu, label: "Viêm, u, liệt khác", sub: "Loét, GERD, Crohn, u, liệt ruột" }
    rows:
      - name: "Khẳng định"
        dot: green
        cells:
          tr:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "CLVT: nhạy và đặc hiệu trên 90%" }
          dd:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Nội soi: ống soi không qua chỗ hẹp" }
          ud:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Đã loại tắc cơ học + xạ hình tống xuất dạ dày" }
          cap:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "Theo tiêu chuẩn từng bệnh, chưa trích ở đây" }
          vu:
            - { k: LS, t: "Không có dấu hiệu đơn lẻ" }
            - { k: CLS, t: "U: nội soi sinh thiết định bản chất" }
            - { k: CLS, t: "Thiếu máu mạc treo: CLVT cản quang, DSA khi cần" }
      - name: "Đặc điểm"
        dot: amber
        cells:
          tr:
            - { k: LS, t: "Tắc cao: nôn sớm, nhiều, ít trướng" }
            - { k: LS, t: "Tắc thấp: nôn muộn hay chỉ buồn nôn, trướng nhiều" }
            - { k: LS, t: "Rắn bò, âm ruột tăng, sẹo mổ, thoát vị" }
            - { k: LS, t: "Thắt nghẹt: đau liên tục, nôn xong không đỡ" }
            - { k: CLS, t: "X-quang đứng: ruột dãn, mức nước hơi" }
            - { k: CLS, t: "Siêu âm: nhạy 85% nếu tắc hoàn toàn" }
          dd:
            - { k: LS, t: "Buồn nôn sau ăn, nôn muộn ra thức ăn cũ" }
            - { k: LS, t: "Tắc trên bóng Vater: chất nôn không có mật" }
            - { k: LS, t: "Óc ách lúc đói, dấu Bouveret, lõm lòng thuyền" }
            - { k: LS, t: "Đột ngột: polyp có cuống, xoắn dạ dày, sỏi mật" }
            - { k: CLS, t: "X-quang cản quang: barium đọng sau 4-6 giờ" }
            - { k: CLS, t: "CLVT: tìm nguyên nhân, nhất là ác tính" }
          ud:
            - { k: LS, t: "Buồn nôn 98%, nôn 68%, no sớm 60-86%" }
            - { k: LS, t: "Vô căn, ĐTĐ, sau mổ; thần kinh, mô liên kết, nội tiết" }
            - { k: LS, t: "Khám thường không bất thường" }
            - { k: CLS, t: "Nội soi: còn thức ăn dù nhịn qua đêm" }
          cap:
            - { k: LS, t: "Luôn kèm đau bụng, nôn xong không đỡ đau" }
            - { k: LS, t: "Ruột thừa: đau, rồi nôn, sau đó sốt" }
            - { k: LS, t: "Tụy cấp: thường nôn khan do phản xạ" }
            - { k: CLS, t: "Amylase, lipase, siêu âm, MSCT" }
          vu:
            - { k: LS, t: "Tiền căn viêm dạ dày lâu ngày" }
            - { k: LS, t: "U: sụt cân, có thể tắc thoát dạ dày" }
            - { k: LS, t: "Thiếu máu ruột: đau bụng, tiêu máu bầm" }
            - { k: LS, t: "Liệt ruột: triệu chứng bệnh nền" }
            - { k: CLS, t: "Thiếu máu ruột: X-quang có thể thấy dấu ấn ngón tay" }
      - name: "Loại trừ"
        dot: red
        cells:
          tr:
            - { k: LS, t: "Bẫy: còn trung đại tiện vẫn có thể tắc" }
            - { k: CLS, t: "CLVT âm tính giúp loại trừ (nhạy trên 90%)" }
            - { k: CLS, t: "Bẫy: X-quang bình thường không loại trừ (nhạy 60-80%)" }
          dd:
            - { k: LS, t: "Bẫy: giai đoạn sớm có thể chỉ đầy bụng, khó tiêu" }
            - { k: CLS, t: "Bẫy: giai đoạn sớm xét nghiệm máu chưa rối loạn" }
            - { k: CLS, t: "Bẫy: sinh thiết kém nhạy với u dưới niêm, chèn ngoài" }
          ud:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Xạ hình 4 giờ bình thường (nhạy 100%)" }
            - { k: CLS, t: "Bẫy: đặc hiệu chỉ 70%, ngưng thuốc ảnh hưởng trước đo" }
          cap:
            - { k: LS, t: "Không đau bụng: ít nghĩ nhóm này*" }
            - { k: LS, t: "Bẫy: người già, bệnh nặng có thể không điển hình" }
            - { k: CLS, t: "MSCT giúp loại trừ, phát hiện phần lớn nguyên nhân" }
          vu:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Chưa nêu xét nghiệm loại trừ chung*" }
```

**Lưu ý:**
- Dấu `*` là chỗ nguồn chưa có hoặc mình suy ra. Mình không lấy thêm nguồn ngoài.
- Cột «Đau bụng cấp» chưa có tiêu chuẩn khẳng định từng bệnh. Phần đó nên lấy từ bài riêng của ruột thừa, tụy và mật.

**Bước kế tiếp:** rà soát chéo với bản đồ giai đoạn 1 để tìm bệnh còn sót.