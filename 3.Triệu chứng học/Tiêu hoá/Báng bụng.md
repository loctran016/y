## Nguyên nhân báng bụng

```matrix
title: "Báng bụng: bản đồ cơ quan × cơ chế"
note: "Dấu * = ý bổ sung ngoài tài liệu đính kèm, cần đối chiếu lại nguồn. Không tự xếp cấp/mạn khi tài liệu chưa nêu (dùng chấm n)."
cellStyle: fill
legend: [a, c, n]
courseLabels: { a: "Cấp", c: "Mạn", n: "Thay đổi / chưa nêu" }
layout: { head: 112, min: 920 }
tabs:
  - label: "Trong ổ bụng"
    sub: "gan – mạch gan, phúc mạc, tiêu hóa, tụy – mật"
    default: true
    caption: "Khoảng 5% báng bụng có hơn một nguyên nhân (vd: xơ gan + lao màng bụng); SBP là nhiễm khuẩn dịch báng sẵn có, thường trên nền xơ gan."
    columns:
      - { id: tang-ap, label: "Tăng áp cửa / thủy tĩnh" }
      - { id: giam-keo, label: "Giảm áp lực keo", sub: "giảm albumin" }
      - { id: mang-bung, label: "Viêm / ác tính / tăng tính thấm", sub: "tại màng bụng" }
      - { id: bach-huyet, label: "Tắc bạch huyết", sub: "dưỡng trấp" }
      - { id: ro-khac, label: "Rò dịch / cơ chế khác" }
    rows:
      - name: "Gan – mạch máu gan"
        cells:
          tang-ap:
            - { c: c, t: "Xơ gan" }
            - { c: n, t: "Viêm gan do rượu" }
            - { c: a, t: "Suy gan cấp / tối cấp" }
            - { c: n, t: "HC Budd-Chiari / thuyên tắc tĩnh mạch trên gan (sau xoang)" }
            - { c: n, t: "Tắc tĩnh mạch cửa" }
            - { c: n, t: "Sán máng" }
            - { c: n, t: "Bệnh tắc tĩnh mạch gan*" }
            - { c: n, t: "Ung thư gan / di căn gan lan rộng*" }
          giam-keo:
            - { c: c, t: "Xơ gan: giảm tổng hợp albumin" }
          mang-bung:
            - { c: n, t: "Áp xe gan vỡ (viêm phúc mạc thứ phát)*" }
            - { c: n, t: "Viêm quanh gan Fitz-Hugh-Curtis (hiếm)*" }
          bach-huyet:
            - { c: c, t: "Xơ gan: tắc nghẽn dẫn lưu bạch huyết ở gan" }
          ro-khac:
            - { c: n, t: "Rò mật sau chấn thương / phẫu thuật*" }
      - name: "Khoang phúc mạc"
        cells:
          tang-ap: "—"
          giam-keo: "—"
          mang-bung:
            - { c: n, t: "Nhiễm vi khuẩn" }
            - { c: n, t: "Lao màng bụng" }
            - { c: n, t: "Nhiễm nấm" }
            - { c: n, t: "Nhiễm ký sinh trùng" }
            - { c: n, t: "SBP: nhiễm khuẩn dịch báng sẵn có" }
            - { c: n, t: "Ung thư biểu mô màng bụng nguyên phát" }
            - { c: n, t: "Ung thư di căn màng bụng" }
            - { c: n, t: "Thẩm phân phúc mạc" }
            - { c: n, t: "Viêm thanh mạc (bệnh mô liên kết)" }
            - { c: n, t: "Lupus ban đỏ hệ thống*" }
          bach-huyet:
            - { c: n, t: "Ung thư, lao màng bụng: dịch có thể dưỡng trấp" }
          ro-khac:
            - { c: n, t: "Dính phúc mạc sau lao / viêm gây dịch khu trú*" }
      - name: "Ống tiêu hóa"
        cells:
          tang-ap: "—"
          giam-keo:
            - { c: n, t: "Bệnh ruột mất protein" }
          mang-bung:
            - { c: n, t: "Viêm dạ dày ruột tăng bạch cầu ái toan" }
          bach-huyet:
            - { c: n, t: "Giãn mạch bạch huyết ruột*" }
          ro-khac:
            - { c: n, t: "Thủng ống tiêu hóa (viêm phúc mạc thứ phát)" }
      - name: "Tụy – đường mật"
        cells:
          tang-ap:
            - { c: n, t: "Huyết khối tĩnh mạch cửa do viêm / u tụy*" }
            - { c: n, t: "Huyết khối tĩnh mạch lách đơn độc (hiếm khi gây báng)*" }
          giam-keo: "—"
          mang-bung:
            - { c: n, t: "Kích thích phúc mạc do viêm tụy*" }
          bach-huyet:
            - { c: n, t: "Báng do tụy: dịch có thể dưỡng trấp" }
          ro-khac:
            - { c: n, t: "Báng bụng do tụy" }
            - { c: n, t: "Rò ống tụy / nang giả tụy*" }
            - { c: n, t: "Thủng túi mật" }
  - label: "Ngoài ổ bụng"
    sub: "tim, thận – niệu, bạch huyết / huyết học"
    caption: "Đừng bỏ sót nguyên nhân ngoài ổ bụng, kể cả khi đã có xơ gan (vd: xơ gan + suy tim)."
    columns:
      - { id: tang-ap, label: "Tăng áp cửa / thủy tĩnh" }
      - { id: giam-keo, label: "Giảm áp lực keo", sub: "giảm albumin" }
      - { id: mang-bung, label: "Viêm / ác tính / tăng tính thấm", sub: "tại màng bụng" }
      - { id: bach-huyet, label: "Tắc bạch huyết", sub: "dưỡng trấp" }
      - { id: ro-khac, label: "Rò dịch / cơ chế khác" }
    rows:
      - name: "Tim – màng ngoài tim"
        cells:
          tang-ap:
            - { c: n, t: "Suy tim (nhất là suy tim phải)" }
            - { c: n, t: "Viêm màng ngoài tim co thắt" }
            - { c: n, t: "Hở van ba lá nặng*" }
            - { c: n, t: "Bệnh cơ tim hạn chế*" }
            - { c: a, t: "Chèn ép tim cấp (hiếm khi kịp gây báng)*" }
          giam-keo: "chưa nêu"
          mang-bung: "—"
          bach-huyet: "chưa nêu"
          ro-khac: "—"
      - name: "Thận – tiết niệu"
        cells:
          tang-ap:
            - { c: n, t: "Báng liên quan chạy thận nhân tạo (giáo trình xếp tăng áp cửa)" }
            - { c: n, t: "Chạy thận: cơ chế đa yếu tố, SAAG thường thấp*" }
          giam-keo:
            - { c: n, t: "Hội chứng thận hư" }
          mang-bung:
            - { c: n, t: "Viêm phúc mạc nguyên phát trên nền hội chứng thận hư (hay gặp ở trẻ em)" }
          bach-huyet:
            - { c: n, t: "Hội chứng thận hư: dịch có thể dưỡng trấp" }
          ro-khac:
            - { c: n, t: "Chấn thương niệu quản" }
            - { c: n, t: "Vỡ bàng quang*" }
      - name: "Bạch huyết / huyết học"
        cells:
          tang-ap:
            - { c: n, t: "Bệnh tăng sinh tủy / tăng đông gây huyết khối tĩnh mạch gan, cửa*" }
          giam-keo: "—"
          mang-bung:
            - { c: n, t: "U lympho thâm nhiễm phúc mạc*" }
          bach-huyet:
            - { c: n, t: "Báng bụng dưỡng trấp" }
            - { c: n, t: "U lympho gây tắc bạch mạch*" }
            - { c: n, t: "Giun chỉ*" }
            - { c: n, t: "Chấn thương / phẫu thuật làm vỡ bạch mạch*" }
          ro-khac: "—"
  - label: "Phụ khoa – Nội tiết – Toàn thân"
    sub: "phụ khoa, nội tiết, dinh dưỡng"
    caption: "Nữ báng bụng chưa rõ nguyên nhân cần rà buồng trứng."
    columns:
      - { id: tang-ap, label: "Tăng áp cửa / thủy tĩnh" }
      - { id: giam-keo, label: "Giảm áp lực keo", sub: "giảm albumin" }
      - { id: mang-bung, label: "Viêm / ác tính / tăng tính thấm", sub: "tại màng bụng" }
      - { id: bach-huyet, label: "Tắc bạch huyết", sub: "dưỡng trấp" }
      - { id: ro-khac, label: "Rò dịch / cơ chế khác" }
    rows:
      - name: "Phụ khoa"
        cells:
          tang-ap: "—"
          giam-keo: "—"
          mang-bung:
            - { c: n, t: "Ung thư buồng trứng di căn phúc mạc*" }
            - { c: n, t: "Hội chứng quá kích buồng trứng*" }
          bach-huyet: "chưa nêu"
          ro-khac:
            - { c: n, t: "Hội chứng Meigs (u buồng trứng lành, báng, tràn dịch màng phổi)*" }
      - name: "Nội tiết – chuyển hóa – toàn thân"
        cells:
          tang-ap: "—"
          giam-keo:
            - { c: n, t: "Suy dinh dưỡng" }
          mang-bung:
            - { c: n, t: "Suy giáp / phù niêm*" }
          bach-huyet: "—"
          ro-khac: "—"
```