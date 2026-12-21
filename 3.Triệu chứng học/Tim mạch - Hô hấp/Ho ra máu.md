```matrix
title: "Bản đồ ho ra máu: nguồn chảy máu × cơ chế"
cellStyle: fill
legend: [a, c, n]
courseLabels: { a: "nguồn nói khởi phát cấp", c: "nguồn nói diễn tiến mạn", n: "nguồn chưa nêu cấp hay mạn" }
note: "† = lấy từ bài khác trong hai sách bạn cung cấp, không phải Bài 6 sách 2023. Ô ghi 'chưa nêu' = nguồn không nói. Nguồn ghi 15 – 20% ho ra máu không tìm được nguyên nhân."
tabs:
  - label: "Giả ho ra máu"
    sub: "máu không từ đường hô hấp dưới"
    default: true
    columns:
      - { id: viem, label: "Viêm / loét" }
      - { id: u, label: "U / khối" }
      - { id: mach, label: "Mạch máu" }
      - { id: tui, label: "Túi thừa" }
      - { id: khac, label: "Khác" }
    rows:
      - name: "Mũi – họng – khoang miệng"
        sub: "tạng rỗng"
        cells:
          viem: "chưa nêu"
          u:
            - { c: n, t: "Ung thư mũi họng" }
          mach:
            - { c: n, t: "Giãn tĩnh mạch đáy lưỡi" }
            - { c: n, t: "Chảy máu cam" }
          tui: "chưa nêu"
          khac:
            - { c: n, t: "Chảy máu răng, nướu, lưỡi, a-mi-đan†" }
      - name: "Tiêu hóa trên"
        sub: "thực quản – dạ dày – tá tràng"
        cells:
          viem:
            - { c: n, t: "Loét dạ dày – tá tràng" }
            - { c: n, t: "Viêm loét thực quản, viêm trợt dạ dày – tá tràng†" }
          u:
            - { c: n, t: "Ung thư thực quản, ung thư dạ dày†" }
          mach:
            - { c: n, t: "Vỡ giãn tĩnh mạch thực quản – dạ dày, bệnh dạ dày do tăng áp cửa (tiền căn xơ gan)†" }
          tui: "chưa nêu"
          khac:
            - { c: n, t: "Hội chứng Mallory – Weiss†" }
      - name: "Vi khuẩn sinh sắc tố"
        sub: "không phải tổn thương cơ quan"
        cells:
          viem: []
          u: []
          mach: []
          tui: []
          khac:
            - { c: n, t: "Serratia marcescens: sắc tố đỏ prodigiosin (nguồn: không thường gặp)" }

  - label: "Đường dẫn khí"
    sub: "khí quản – phế quản"
    columns:
      - { id: trong-long, label: "Trong lòng" }
      - { id: viem, label: "Viêm" }
      - { id: u, label: "U / khối" }
      - { id: tui, label: "Túi thừa" }
    rows:
      - name: "Khí quản – phế quản"
        sub: "tạng rỗng"
        cells:
          trong-long:
            - { c: n, t: "Dị vật" }
          viem:
            - { c: n, t: "Viêm phế quản (cấp; đợt cấp viêm phế quản mạn†)" }
            - { c: c, t: "Giãn phế quản" }
          u:
            - { c: n, t: "U bướu (Tumour) – ung thư phổi" }
            - { c: n, t: "U dạng carcinoid" }
            - { c: n, t: "Sarcom Kaposi nội phế quản (bệnh nhân AIDS)†" }
          tui: "chưa nêu"

  - label: "Nhu mô phổi"
    sub: "mô phổi – phế nang"
    columns:
      - { id: viem, label: "Viêm / nhiễm trùng" }
      - { id: u, label: "U / khối" }
      - { id: xhpn, label: "Xuất huyết phế nang" }
      - { id: khac, label: "Khác" }
    rows:
      - name: "Nhu mô phổi – phế nang"
        sub: "tạng đặc"
        cells:
          viem:
            - { c: a, t: "Viêm phổi (ho ra máu gặp khoảng 15%†)" }
            - { c: c, t: "Lao phổi" }
            - { c: n, t: "Áp-xe phổi" }
            - { c: n, t: "U nấm (Aspergilloma), bệnh phổi do nấm" }
            - { c: n, t: "Sán lá phổi (ăn cua suối – Paragonimus westermani†)" }
            - { c: n, t: "Viêm phổi hoại tử" }
          u:
            - { c: n, t: "U bướu (Tumour) – ung thư phổi" }
            - { c: n, t: "Lymphoma, ung thư di căn (khi X-quang nhiều nốt hoặc đông đặc hang hóa)" }
          xhpn:
            - { c: n, t: "Hội chứng xuất huyết phế nang: ho máu ít + thiếu máu tiến triển + X-quang tổn thương lan tỏa hai phế trường" }
            - { c: n, t: "Hội chứng Goodpasture (hội chứng thận – phổi)" }
            - { c: n, t: "Bệnh tự miễn: lupus ban đỏ hệ thống†" }
          khac:
            - { c: n, t: "Lạc nội mạc tử cung" }

  - label: "Mạch máu phổi"
    sub: "tuần hoàn phổi"
    caption: "Cơ chế chung (Bài 6): 99% máu phổi từ động mạch phổi, 1% từ động mạch phế quản. Khi tuần hoàn phổi suy giảm (thuyên tắc, viêm mạch, co mạch do thiếu oxy) hoặc viêm mạn, ung thư kích thích tăng sinh mạch, các mạch bàng hệ và thông nối thành mỏng dễ vỡ vào phế nang, phế quản."
    columns:
      - { id: tac, label: "Tắc" }
      - { id: phinh, label: "Phình / bóc tách" }
      - { id: viem, label: "Viêm" }
      - { id: di-dang, label: "Dị dạng" }
    rows:
      - name: "Mạch máu phổi"
        cells:
          tac:
            - { c: a, t: "Thuyên tắc phổi (đau ngực kiểu màng phổi khởi phát đột ngột†), nhồi máu phổi†" }
          phinh: "chưa nêu"
          viem:
            - { c: n, t: "Viêm mạch máu (u hạt Wegener; u hạt với viêm đa động mạch)" }
          di-dang:
            - { c: n, t: "Dị dạng động tĩnh mạch phổi (gặp trong Rendu – Osler – Weber†)" }

  - label: "Tim và máu"
    sub: "ngoài phổi"
    sections:
      - title: "1. Tim"
        columns:
          - { id: van, label: "Bệnh van tim" }
          - { id: suy-tim, label: "Suy tim" }
        rows:
          - name: "Tim trái"
            cells:
              van:
                - { c: n, t: "Hẹp van hai lá (hay gặp ho ra máu†)" }
              suy-tim:
                - { c: a, t: "Phù phổi cấp: đờm bọt hồng†" }
      - title: "2. Đông cầm máu"
        columns:
          - { id: benh, label: "Bệnh lý" }
          - { id: thuoc, label: "Thuốc" }
        rows:
          - name: "Đông cầm máu"
            cells:
              benh:
                - { c: n, t: "Bất thường đông máu (Coagulopathy)" }
                - { c: n, t: "Giảm tiểu cầu" }
              thuoc:
                - { c: n, t: "Thuốc kháng đông, thuốc ảnh hưởng tiểu cầu†" }
```
