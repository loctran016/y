## Nguyên nhân gây thiểu niệu

```matrix
title: "Thiểu niệu: bản đồ cơ quan × cơ chế"
cellStyle: fill
legend: [a, c, n]
courseLabels: { a: "Cấp / đột ngột (nguồn nêu)", c: "Mạn / từ từ (nguồn nêu)", n: "Nguồn chưa nói rõ" }
tabs:
  - label: "Trước thận"
    sub: "giảm tưới máu thận"
    default: true
    caption: "Kéo dài có thể thành hoại tử ống thận cấp. Bẫy: bệnh nhân phù (xơ gan, hội chứng thận hư) vẫn có thể thiếu dịch trong lòng mạch."
    layout: { head: 104, min: 720 }
    columns:
      - { id: the-tich, label: "Giảm thể tích nội mạch" }
      - { id: cung-luong, label: "Giảm cung lượng tim" }
      - { id: gian-mach, label: "Giãn mạch hệ thống" }
      - { id: co-mach, label: "Co mạch thận" }
    rows:
      - name: "Lượng nhập"
        cells:
          the-tich:
            - { c: n, t: "Ăn uống kém" }
            - { c: n, t: "Người già giảm cảm giác khát" }
          cung-luong: []
          gian-mach: []
          co-mach: []
      - name: "Tiêu hóa"
        sub: "tạng rỗng"
        cells:
          the-tich:
            - { c: n, t: "Nôn ói, tiêu chảy" }
            - { c: n, t: "Hút dịch dạ dày, dẫn lưu" }
            - { c: n, t: "Xuất huyết tiêu hóa" }
          cung-luong: []
          gian-mach: []
          co-mach: []
      - name: "Thận"
        sub: "mất qua thận"
        cells:
          the-tich:
            - { c: n, t: "Lợi tiểu quá mức" }
            - { c: n, t: "Đái tháo nhạt" }
            - { c: n, t: "Hội chứng thận hư: thoát dịch khoang thứ ba" }
          cung-luong: []
          gian-mach: []
          co-mach: []
      - name: "Da"
        cells:
          the-tich:
            - { c: n, t: "Bỏng" }
          cung-luong: []
          gian-mach: []
          co-mach: []
      - name: "Chấn thương, phẫu thuật"
        cells:
          the-tich:
            - { c: n, t: "Mất máu, xuất huyết nội" }
          cung-luong: []
          gian-mach: []
          co-mach: []
      - name: "Tụy"
        sub: "tạng đặc"
        cells:
          the-tich:
            - { c: a, t: "Viêm tụy cấp: khoang thứ ba" }
          cung-luong: []
          gian-mach: "chưa nêu"
          co-mach: []
      - name: "Gan"
        sub: "tạng đặc"
        cells:
          the-tich:
            - { c: n, t: "Xơ gan: giảm albumin, khoang thứ ba" }
          cung-luong: []
          gian-mach:
            - { c: n, t: "Xơ gan" }
          co-mach:
            - { c: n, t: "Hội chứng gan thận" }
      - name: "Tim"
        cells:
          the-tich: []
          cung-luong:
            - { c: n, t: "Suy tim (suy tim trái)" }
            - { c: n, t: "Sốc tim" }
            - { c: n, t: "Bệnh cơ tim hạn chế" }
          gian-mach: []
          co-mach: []
      - name: "Màng ngoài tim"
        cells:
          the-tich: []
          cung-luong:
            - { c: n, t: "Chèn ép tim" }
            - { c: n, t: "Viêm màng ngoài tim co thắt" }
          gian-mach: []
          co-mach: []
      - name: "Toàn thân"
        sub: "nhiễm trùng, phản vệ"
        cells:
          the-tich:
            - { c: n, t: "Nhiễm trùng: khoang thứ ba" }
          cung-luong:
            - { c: n, t: "Nhiễm khuẩn huyết" }
          gian-mach:
            - { c: n, t: "Nhiễm khuẩn huyết" }
            - { c: n, t: "Choáng nhiễm khuẩn, choáng phản vệ" }
          co-mach:
            - { c: n, t: "Nhiễm khuẩn huyết giai đoạn sớm" }
      - name: "Chuyển hóa"
        cells:
          the-tich: []
          cung-luong: []
          gian-mach: []
          co-mach:
            - { c: n, t: "Tăng calci máu" }
      - name: "Thuốc, can thiệp"
        cells:
          the-tich: []
          cung-luong:
            - { c: n, t: "Thông khí cơ học" }
          gian-mach: "chưa nêu"
          co-mach:
            - { c: n, t: "NSAIDs, ức chế hệ RAAS" }
            - { c: n, t: "Norepinephrin, vasopressin" }
            - { c: n, t: "Thuốc cản quang" }
  - label: "Tại thận"
    sub: "nhu mô và mạch máu"
    caption: "Khởi phát thiểu niệu trong hoại tử ống thận cấp: hai bài ghi khác nhau nên để chấm chưa rõ."
    sections:
      - title: "1. Nhu mô thận (tạng đặc: không có túi thừa)"
        columns:
          - { id: thieu-mau, label: "Thiếu máu cục bộ" }
          - { id: doc-chat, label: "Thuốc / độc chất" }
          - { id: mien-dich, label: "Viêm miễn dịch" }
          - { id: nhiem-trung, label: "Liên quan nhiễm trùng" }
          - { id: u, label: "U / thâm nhiễm" }
        rows:
          - name: "Cầu thận"
            sub: "viêm cầu thận cấp"
            cells:
              thieu-mau: []
              doc-chat: "chưa nêu"
              mien-dich:
                - { c: n, t: "Viêm cầu thận tiến triển nhanh, liềm" }
                - { c: n, t: "Kháng màng đáy, Goodpasture" }
                - { c: n, t: "Viêm mạch ANCA" }
                - { c: n, t: "Lupus, Henoch-Schönlein, bệnh thận IgA" }
                - { c: n, t: "Cryoglobulin máu, VCT tăng sinh màng" }
              nhiem-trung:
                - { c: a, t: "VCT hậu nhiễm liên cầu" }
                - { c: n, t: "VCT do viêm nội tâm mạc nhiễm khuẩn" }
              u: "chưa nêu"
          - name: "Ống thận"
            sub: "hoại tử ống thận cấp"
            cells:
              thieu-mau:
                - { c: n, t: "Tụt huyết áp, giảm tưới máu nặng" }
                - { c: n, t: "Nguyên nhân trước thận kéo dài" }
              doc-chat:
                - { c: n, t: "Myoglobin, hemoglobin, paraprotein, acid uric" }
                - { c: n, t: "Aminoglycosid, vancomycin, amphotericin B" }
                - { c: n, t: "Acyclovir, cidofovir, tenofovir, foscarnet" }
                - { c: n, t: "Cisplatin, ifosfamid, 5-FU, methotrexat" }
                - { c: n, t: "Cản quang, thuốc gây mê" }
                - { c: n, t: "Kim loại nặng, dung môi hữu cơ" }
                - { c: n, t: "Rắn cắn, ong đốt, mật cá, mật gấu" }
              mien-dich: "chưa nêu"
              nhiem-trung:
                - { c: n, t: "Nhiễm khuẩn huyết" }
              u: "chưa nêu"
          - name: "Mô kẽ"
            cells:
              thieu-mau: []
              doc-chat:
                - { c: a, t: "Viêm thận kẽ cấp dị ứng: β-lactam, sulfonamid, vancomycin, rifampin, ciprofloxacin" }
                - { c: a, t: "NSAIDs, PPI, lợi tiểu, chống động kinh, allopurinol" }
              mien-dich:
                - { c: n, t: "Lupus, thải ghép" }
                - { c: n, t: "Viêm thận kẽ kèm viêm màng bồ đào (TINU)" }
              nhiem-trung:
                - { c: a, t: "Viêm đài bể thận cấp" }
                - { c: n, t: "Staphylococcus, Streptococcus, E. coli, Leptospira" }
                - { c: n, t: "EBV, CMV, HIV, nấm, lao" }
              u:
                - { c: n, t: "Lymphoma, leukemia, sarcoid" }
          - name: "Vỏ thận, nhú thận"
            cells:
              thieu-mau:
                - { c: n, t: "Hoại tử vỏ thận 2 bên*" }
              doc-chat:
                - { c: n, t: "Hoại tử nhú do lạm dụng thuốc giảm đau" }
              mien-dich: []
              nhiem-trung:
                - { c: a, t: "Hoại tử nhú sau viêm đài bể thận trên thận thiếu máu" }
              u: []
      - title: "2. Mạch máu thận"
        columns:
          - { id: tac, label: "Tắc / huyết khối" }
          - { id: boc-tach, label: "Bóc tách, chấn thương, chèn ép" }
          - { id: viem, label: "Viêm mạch" }
          - { id: noi-mo, label: "Co mạch, tổn thương nội mô" }
        rows:
          - name: "Vi mạch"
            cells:
              tac:
                - { c: n, t: "HUS, TTP" }
              boc-tach: []
              viem: "xem Cầu thận"
              noi-mo:
                - { c: n, t: "Tăng huyết áp ác tính" }
                - { c: n, t: "Tiền sản giật, xơ cứng bì" }
                - { c: n, t: "Tăng calci máu, thuốc cản quang" }
          - name: "Động mạch thận"
            cells:
              tac:
                - { c: n, t: "Huyết khối; tắc 2 bên hay gây vô niệu hơn" }
              boc-tach:
                - { c: n, t: "Phình bóc tách, chấn thương" }
              viem:
                - { c: n, t: "Viêm mạch máu, viêm nút quanh động mạch" }
              noi-mo: []
          - name: "Tĩnh mạch thận"
            cells:
              tac:
                - { c: a, t: "Huyết khối 2 bên, đau cấp hông lưng" }
              boc-tach:
                - { c: n, t: "Chèn ép, chấn thương" }
              viem: []
              noi-mo: []
  - label: "Sau thận"
    sub: "tắc nghẽn đường niệu"
    caption: "Tắc niệu quản gây thiểu niệu khi tắc 2 bên, hoặc 1 bên trên thận độc nhất."
    sections:
      - title: "1. Đường tiểu dưới"
        columns:
          - { id: long, label: "Trong lòng" }
          - { id: viem, label: "Viêm / nhiễm" }
          - { id: u, label: "U / khối" }
          - { id: bam-sinh, label: "Túi thừa / bẩm sinh" }
          - { id: chuc-nang, label: "Thần kinh, thuốc, co thắt" }
          - { id: seo, label: "Hẹp, chấn thương" }
        rows:
          - name: "Niệu đạo"
            sub: "tạng rỗng"
            cells:
              long:
                - { c: n, t: "Sỏi, cục máu đông" }
              viem:
                - { c: n, t: "Nhiễm khuẩn, lao" }
              u:
                - { c: n, t: "U niệu đạo" }
              bam-sinh:
                - { c: n, t: "Van niệu đạo sau" }
              chuc-nang:
                - { c: n, t: "Co thắt niệu đạo" }
              seo:
                - { c: c, t: "Hẹp niệu đạo (kèm xuất tiết mạn)" }
                - { c: n, t: "Chấn thương niệu đạo" }
          - name: "Tuyến tiền liệt"
            sub: "tạng đặc, ép từ ngoài"
            cells:
              long: []
              viem: "chưa nêu"
              u:
                - { c: n, t: "Phì đại lành tính" }
                - { c: n, t: "Ung thư" }
              bam-sinh: []
              chuc-nang: []
              seo: []
          - name: "Bàng quang, cổ bàng quang"
            sub: "tạng rỗng"
            cells:
              long:
                - { c: n, t: "Sỏi, cục máu đông" }
              viem:
                - { c: n, t: "Nhiễm khuẩn" }
              u:
                - { c: n, t: "Ung thư, bướu bàng quang" }
              bam-sinh: "chưa nêu"
              chuc-nang:
                - { c: n, t: "Bàng quang thần kinh (chấn thương tủy, đái tháo đường)" }
                - { c: n, t: "Kháng cholinergic, đồng vận giao cảm" }
              seo: "chưa nêu"
      - title: "2. Niệu quản"
        columns:
          - { id: long, label: "Trong lòng" }
          - { id: thanh, label: "Viêm / hẹp tại thành" }
          - { id: u, label: "U" }
          - { id: bam-sinh, label: "Túi thừa / bẩm sinh" }
          - { id: thu-thuat, label: "Phẫu thuật, chấn thương" }
        rows:
          - name: "Niệu quản"
            sub: "tạng rỗng"
            cells:
              long:
                - { c: n, t: "Sỏi, cục máu đông" }
                - { c: n, t: "Nhú thận bong" }
                - { c: n, t: "Tinh thể sulfonamid, acyclovir" }
              thanh:
                - { c: n, t: "Hẹp niệu quản" }
              u:
                - { c: n, t: "Ung thư" }
              bam-sinh: "chưa nêu"
              thu-thuat:
                - { c: n, t: "Cột nhầm khi mổ vùng chậu" }
                - { c: n, t: "Chấn thương" }
      - title: "3. Chèn ép niệu quản từ ngoài"
        columns:
          - { id: viem, label: "Viêm / xơ" }
          - { id: u, label: "U / khối" }
          - { id: khac, label: "Khác" }
        rows:
          - name: "Sau phúc mạc, hạch"
            cells:
              viem:
                - { c: n, t: "Xơ hóa sau phúc mạc" }
              u:
                - { c: n, t: "U sau phúc mạc, hạch lympho" }
              khac:
                - { c: n, t: "Khối máu tụ" }
          - name: "Tử cung, cổ tử cung"
            cells:
              viem: "chưa nêu"
              u:
                - { c: n, t: "Ung thư cổ tử cung, u tử cung" }
              khac:
                - { c: n, t: "Thai" }
          - name: "Buồng trứng"
            sub: "tạng đặc"
            cells:
              viem: "chưa nêu"
              u:
                - { c: n, t: "U buồng trứng" }
              khac: []
```

**Thiểu niệu** và **Vô niệu** phản ánh tình trạng suy giảm cấp tính chức năng lọc của thận, hướng trực tiếp đến **Tổn thương thận cấp (AKI - Acute Kidney Injury)**.

- **Thiểu niệu (Oliguria):** Thể tích nước tiểu **(< 400 mL/24 giờ)** (hoặc (< 0,5 mL/kg/giờ]) kéo dài (> 6 giờ])).
- **Vô niệu (Anuria):** Thể tích nước tiểu **(< 100 mL/24 giờ)** (hoặc hoàn toàn không có nước tiểu).
- ⚠️ **Phân biệt quan trọng:** Cần phân biệt **Thiểu niệu/Vô niệu** _(thận không tạo ra được nước tiểu)_ với **Bí tiểu (Urinary retention)** _(thận vẫn tạo ra nước tiểu nhưng bị kẹt lại ở bàng quang không đi ra ngoài được, khám thấy **Cầu bàng quang (+)**)_.

---

## Tiếp cận Chẩn đoán Nguyên nhân theo 3 Nhóm (Trước thận – Tại thận – Sau thận)

Khi gặp bệnh nhân thiểu niệu/vô niệu, tư duy lâm sàng sẽ bóc tách theo **3 nhóm vị trí giải phẫu** :

### Nhóm TRƯỚC THẬN (Prerenal) – Do giảm tưới máu nuôi thận

Thận hoàn toàn chưa bị tổn thương cấu trúc, chỉ bị "thiếu máu nuôi" do giảm thể tích hoặc giảm cung lượng tim :

- **Mất dịch / Mất máu:** Tiêu chảy nặng, nôn ói rầm rộ, xuất huyết tiêu hóa, bỏng rộng, lạm dụng thuốc lợi tiểu.
- **Giảm cung lượng tim:** Suy tim cấp, suy tim mất bù, sốc tim.
- **Thoát dịch vào khoang thứ 3 (Giảm thể tích tuần hoàn hiệu dụng):** Xơ gan báng bụng nặng (Hội chứng gan thận - HRS), Hội chứng Thận hư phù to, Nhiễm trùng huyết/sốc nhiễm trùng.
- **Do thuốc gây co/dãn tiểu động mạch thận:** Thuốc kháng viêm NSAIDs, thuốc chế men chuyển (ACEi) / ức chế thụ thể (ARB).
- 👉 _Dấu hiệu lâm sàng gợi ý:_ Khám thấy **dấu hiệu thiếu nước rõ** (mạch nhanh, hạ huyết áp tư thế, niêm mạc khô, véo da (+), mắt trũng).

### Nhóm TẠI THẬN (Intrinsic / Renal) – Do tổn thương thực thể nhu mô thận

- **Hoại tử ống thận cấp (ATN):** Hậu quả của thiếu máu cục bộ thận kéo dài (trước thận không điều trị kịp) hoặc do độc chất (thuốc cản quang, kháng sinh Aminoglycoside, Vancomycin, ly giải cơ gai).
- **Bệnh lý Cầu thận cấp:** Viêm cầu thận cấp hậu nhiễm liên cầu, Viêm cầu thận tiến triển nhanh (RPGN), đợt bùng phát Bệnh thận Lupus.
- **Viêm ống thận mô kẽ cấp (AIN):** Thường do dị ứng thuốc (kháng sinh, NSAIDs, Allopurinol).
- 👉 _Dấu hiệu lâm sàng gợi ý:_ Thiểu niệu kèm theo **tiểu máu đại thể (màu xá xị), phù toàn thân, tăng huyết áp**, hoặc phát ban da, đau khớp sau khi dùng thuốc.

### Nhóm SAU THẬN (Postrenal) – Do bế tắc đường xuất nước tiểu

Nước tiểu vẫn được tạo ra từ cầu thận nhưng bị cản trở đường thoát :

- **Tắc nghẽn hạ vị (Niệu đạo / Cổ bàng quang):** Phì đại lành tính tuyến tiền liệt, Ung thư tuyến tiền liệt, K bàng quang, bàng quang thần kinh. _(Khám thấy **Cầu bàng quang (+)** hoặc ấn đau căng vùng hạ vị)_.
- **Tắc nghẽn 2 bên niệu quản (hoặc trên thận độc nhất):** Sỏi niệu quản 2 bên, khối u ổ bụng/chậu hông chèn ép, xơ hóa sau phúc mạc.
- 👉 _Đặc điểm cực kỳ quan trọng:_ **Vô niệu hoàn toàn đột ngột (0 mL nước tiểu)** trên lâm sàng thường hướng rất mạnh đến **Tắc nghẽn sau thận hoàn toàn** (hoặc tắc động/tĩnh mạch thận 2 bên).

---

### 📊 BẢNG TRA CỨU NHANH KHI ĐẶT CHẨN ĐOÁN CÓ THIỂU NIỆU / VÔ NIỆU

| Bức tranh Lâm sàng & Bệnh sử                                   | Vấn đề đặt ra                        | Định hướng Chẩn đoán sơ bộ                                                |
| :------------------------------------------------------------- | :----------------------------------- | :------------------------------------------------------------------------ |
| Thiểu niệu + Nôn/tiêu chảy/XHTH + Da khô, niêm nhợt, HA tụt    | Thiểu niệu cấp / Mất nước            | **Tổn thương thận cấp Trước thận do Mất dịch/Mất máu**.                   |
| Thiểu niệu + Phù mặt/mắt + Tăng HA + Tiểu máu xá xị            | Hội chứng Viêm cầu thận cấp          | **Viêm cầu thận cấp (Tổn thương thận cấp Tại thận)**.                     |
| Thiểu niệu + Nam lớn tuổi + Đau tức hạ vị + Cầu bàng quang (+) | Bí tiểu cấp / Thiểu niệu sau thận    | **Thiểu niệu do Bế tắc sau thận (Phì đại tuyến tiền liệt/K bàng quang)**. |
| Thiểu niệu + Uống thuốc cản quang / Kháng sinh Aminoglycoside  | Thiểu niệu cấp / Tiền căn dùng thuốc | **Hoại tử ống thận cấp (ATN) do độc chất/thuốc**.                         |
| **Vô niệu đột ngột (0 mL)** + Đau quặn lưng 2 bên              | Vô niệu cấp tính                     | **Sỏi niệu quản 2 bên gây Tắc nghẽn sau thận hoàn toàn**.                 | Khi bệnh nhân có thiểu niệu/vô niệu diễn tiến cấp tính, triệu chứng này bắt buộc phải đưa lên vị trí ưu tiên cao trong danh sách vấn đề: |

- **Cách 1 (Nhấn mạnh triệu chứng báo động):** _Thiểu niệu cấp tính (hoặc Vô niệu cấp tính)_.
- **Cách 2 (Khi đã gom đủ hội chứng):** _Hội chứng Viêm cầu thận cấp (Phù + THA + Tiểu máu + Thiểu niệu)_ hoặc _Tổn thương thận cấp (AKI) thể thiểu niệu/vô niệu_.

## Vô niệu

```matrix
title: "Bản đồ nguyên nhân đa niệu: nhóm lớn trước, tại, sau thận × cơ chế"
cellStyle: fill
legend: [a, c, n]
courseLabels: { a: "Tăng thải chất hòa tan (lợi niệu thẩm thấu)", c: "Tăng thải nước (uống nhiều, ADH)", n: "Nguồn chưa nói rõ cơ chế" }
layout: { head: 120, min: 640 }
note: "Chia trước, tại, sau thận là khung do người dùng chọn; nguồn chia đa niệu theo cơ chế (chất hòa tan, nước). Mọi mục đều lấy từ nguồn, không có mục nào từ ngoài nguồn."
tabs:
  - label: "Trước thận"
    sub: "ngoài thận: tâm thần, nội tiết, nhập, chất tan"
    default: true
    caption: "Quá tải muối: dư muối gây khát, bệnh nhân uống nhiều nước, kích thích yếu tố bài niệu natri, tăng thải natri kéo theo nước qua nước tiểu."
    columns:
      - { id: mac-phai, label: "Bệnh mắc phải" }
      - { id: chuyen-hoa, label: "Chuyển hóa, ăn uống, dịch truyền" }
      - { id: thuoc, label: "Thuốc, độc chất" }
    rows:
      - name: "Tâm thần"
        cells:
          mac-phai:
            - { c: c, t: "Rối loạn lo âu → uống quá nhiều nước (bệnh cuồng uống)" }
          chuyen-hoa: []
          thuoc: []
      - name: "Cảm giác khát"
        sub: "hạ đồi, niêm mạc miệng"
        cells:
          mac-phai:
            - { c: c, t: "Bệnh lý vùng hạ đồi ảnh hưởng trung tâm khát (ví dụ sarcoidosis) → cuồng uống" }
          chuyen-hoa: []
          thuoc:
            - { c: c, t: "Thuốc làm khô miệng, tăng cảm giác khát: thioridazine, chlorpromazine, anticholinergic → cuồng uống" }
      - name: "Tuyến yên"
        sub: "tiết ADH"
        cells:
          mac-phai:
            - { c: c, t: "Đái tháo nhạt trung ương: giảm hoặc ngưng tiết ADH → thận mất khả năng cô đặc nước tiểu" }
            - { c: c, t: "Nguyên nhân tổn thương tuyến yên: sau phẫu thuật, chấn thương, bướu, hội chứng Sheehan, nhiễm trùng, hội chứng Guillain-Barré, thuyên tắc" }
          chuyen-hoa: []
          thuoc: "chưa nêu"
      - name: "Chất thẩm thấu trong huyết tương"
        cells:
          mac-phai:
            - { c: a, t: "Ure (có trong lưu đồ đa niệu do chất hòa tan, nguồn chưa nêu bối cảnh)" }
          chuyen-hoa:
            - { c: a, t: "Đái tháo đường: glucose tăng vượt ngưỡng hấp thu của ống lượn gần" }
            - { c: a, t: "Ăn nhiều protein" }
          thuoc:
            - { c: a, t: "Truyền mannitol" }
            - { c: a, t: "Thuốc cản quang" }
      - name: "Muối và dịch nhập"
        cells:
          mac-phai:
            - { c: a, t: "Tái hấp thu dịch trong bệnh cảnh phù → quá tải muối" }
          chuyen-hoa:
            - { c: a, t: "Ăn mặn (ít gặp gây đa niệu); người lớn tuổi giảm vị giác nên có xu hướng ăn mặn hơn" }
            - { c: a, t: "Ăn qua ống thông với dung dịch nhiều muối" }
            - { c: a, t: "Truyền nhiều dịch chứa muối" }
          thuoc: []
  - label: "Tại thận"
    sub: "ống thận, nang thận, chủ mô thận"
    columns:
      - { id: mac-phai, label: "Bệnh mắc phải" }
      - { id: bam-sinh, label: "Bẩm sinh, di truyền" }
      - { id: thuoc, label: "Thuốc, độc chất" }
      - { id: hoi-phuc, label: "Giai đoạn hồi phục" }
    rows:
      - name: "Ống thận"
        sub: "đáp ứng ADH, tái hấp thu muối"
        cells:
          mac-phai:
            - { c: c, t: "Đái tháo nhạt do thận (ống thận giảm hoặc không đáp ứng ADH): viêm đài bể thận, bệnh thận do thuốc giảm đau, đa u tủy, thoái hóa dạng bột, bệnh thận tắc nghẽn, sarcoidosis, tăng calci máu, giảm kali máu, hội chứng Sjögren, thiếu máu hồng cầu hình liềm" }
            - { c: a, t: "Bệnh thận mất muối → tăng thải muối (nguồn chưa nêu mắc phải hay bẩm sinh)" }
          bam-sinh: "chưa nêu"
          thuoc:
            - { c: c, t: "Đái tháo nhạt do thuốc, độc chất: lithium, demeclocycline, methoxyphene, diphenylhydation, propoxyphene, amphotericin B (giữ nguyên văn nguồn)" }
            - { c: a, t: "Thuốc lợi tiểu ức chế tái hấp thu muối ở ống thận → tăng thải muối" }
          hoi-phuc: []
      - name: "Nang thận"
        cells:
          mac-phai: []
          bam-sinh:
            - { c: c, t: "Đái tháo nhạt do thận, bệnh di truyền bẩm sinh: bệnh thận đa nang" }
            - { c: n, t: "Bệnh nang tủy thận: mục đái tháo nhạt do thận xếp vào nhóm tăng thải nước, lưu đồ chẩn đoán xếp vào đa niệu do chất hòa tan" }
            - { c: a, t: "Bệnh nang thận → tăng thải muối" }
          thuoc: []
          hoi-phuc: []
      - name: "Chủ mô thận"
        sub: "hoại tử ống thận cấp"
        cells:
          mac-phai: []
          bam-sinh: []
          thuoc: []
          hoi-phuc:
            - { c: a, t: "Sau giai đoạn thiểu niệu (thường khoảng 2 tuần) là đa niệu; có thể đạt 4 – 5 L/ngày (Bài 17, sách 2023)" }
            - { c: a, t: "Ứ muối, nước trong giai đoạn thiểu, vô niệu → quá tải muối" }
  - label: "Sau thận"
    sub: "tắc nghẽn đường tiểu"
    caption: "Đa niệu thật khi thể tích nước tiểu > 3 L/24 giờ; tiểu nhiều lần nhưng thể tích thấp không tính là đa niệu."
    columns:
      - { id: boi-canh, label: "Bối cảnh tắc nghẽn", sub: "theo mục thiểu niệu" }
      - { id: sau-giai-quyet, label: "Sau giải quyết bế tắc" }
    rows:
      - name: "Niệu đạo, cổ bàng quang"
        cells:
          boi-canh:
            - { c: n, t: "Bướu lành tuyến tiền liệt, ung thư bàng quang, ung thư tuyến tiền liệt, bàng quang thần kinh, thuốc anticholinergic, co thắt hoặc hẹp niệu đạo, sỏi, cục máu đông" }
          sau-giai-quyet:
            - { c: a, t: "Giải quyết bế tắc đường tiểu → đa niệu (trước đó ứ muối, nước trong giai đoạn thiểu, vô niệu)" }
      - name: "Niệu quản"
        sub: "2 bên, hoặc 1 bên trên thận độc nhất"
        cells:
          boi-canh:
            - { c: n, t: "Trong niệu quản: sỏi, cục máu đông, nhú thận, ung thư" }
            - { c: n, t: "Ngoài niệu quản: u ác tính, xơ hóa sau phúc mạc, cột nhầm niệu quản khi phẫu thuật vùng chậu, chấn thương" }
          sau-giai-quyet:
            - { c: a, t: "Giải quyết bế tắc → đa niệu" }
            - { t: "Ví dụ ở câu 11 của bài: mới phẫu thuật nội soi lấy sỏi niệu quản 2 bên được 2 ngày, tiểu 4,5 L/24 giờ; đáp án là giai đoạn đa niệu của suy thận cấp" }
```
