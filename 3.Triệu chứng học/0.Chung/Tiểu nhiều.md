## Các nguyên nhân đa niệu

```matrix
title: "Rà soát nguyên nhân đa niệu: nhóm lớn trước, tại, sau thận × cơ chế"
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