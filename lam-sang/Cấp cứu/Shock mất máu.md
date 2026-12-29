Mình đã viết lại hai skill theo kế hoạch. Mỗi skill có hai thẻ tệp cùng nội dung, bạn chỉ cần lấy một bản `tiep-can-hoi-chung` và một bản `nhan-benh-theo-doi`. Mình chưa chạy thử trọn một hội chứng.

- **Hội chứng:** thêm Bảng 5 cận lâm sàng, bỏ mục cận lâm sàng cũ ở Bảng 4. Nếu không nói rõ, skill vẫn chỉ làm Bảng 2.
- **Nhận bệnh:** gồm danh sách rà chẩn đoán, Bảng 1 rà bất thường và Bảng 2 không đỡ, rà phác đồ.
- **Màu chấm:** định dạng hiện tại không cho chọn đúng xanh lá hay đỏ, trình hiển thị tự quyết định màu. «Loại trừ» có trong chú giải nhưng không có nút lọc.

Bạn xem thử kiểu chấm của Bảng 5:

```matrix
filters: [course]
legend: [a, c, n, x]
courseLabels: { a: "CĐ: Chẩn đoán", c: "TD: Theo dõi", n: "PB: Phân biệt", x: "LT: Loại trừ" }
note: "CĐ = chẩn đoán, LT = loại trừ, PB = phân biệt, TD = theo dõi. Dấu * = cần kiểm chứng."
cellStyle: fill
layout: { head: 92, min: 520 }
sections:
  - title: "Hình ảnh học"
    columns:
      - { id: ynghia, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Không làm được" }
    rows:
      - name: "CLVT bụng"
        cells:
          ynghia:
            - { c: a, t: "Quai dãn cạnh quai xẹp, vùng chuyển tiếp, nguyên nhân" }
            - { c: x, t: "Không có vùng chuyển tiếp: ít nghĩ tắc cơ học*" }
            - { c: n, t: "Liệt ruột, giả tắc, nhồi máu mạc treo" }
            - { c: c, t: "Chụp lại khi lâm sàng xấu đi, tìm thiếu máu ruột*" }
          thay:
            - { t: "Suy thận, dị ứng cản quang, thai: cân nhắc siêu âm hoặc cộng hưởng từ" }
  - title: "Xét nghiệm"
    columns:
      - { id: ynghia, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Không làm được" }
    rows:
      - name: "LDH, khí máu"
        cells:
          ynghia:
            - { c: n, t: "Toan chuyển hóa, LDH tăng gợi ý thắt nghẹt" }
            - { c: c, t: "Tăng dần: đánh giá lại chỉ định mổ*" }
          thay: []
      - name: "Amylase, lipase"
        cells:
          ynghia:
            - { c: n, t: "Phân biệt với viêm tụy cấp" }
          thay: []
```

Dưới đây là lưu đồ tiếp cận và xử trí nhằm ngăn chặn sốc mất máu ở bệnh nhân tai nạn giao thông, tổng hợp theo nguyên tắc ATLS (ABCDE) và phác đồ xử trí chấn thương chỉnh hình trong tài liệu của bạn:
[BỆNH NHÂN TAI NẠN GIAO THÔNG / ĐA CHẤN THƯƠNG]
(Áp dụng liên tục: Tại hiện trường -> Vận chuyển -> Phòng cấp cứu)
                              │
                              ▼
┌──────────────────────────────────────────────────────────┐
│ 1. A & B: ĐƯỜNG THỞ - CỘT SỐNG CỔ - HÔ HẤP               │
│ • Thông thoáng đường thở + bảo vệ, bất động cột sống cổ  │
│ • Đánh giá nhịp thở, kiểu thở, chấn thương thành ngực    │
│ • Đo SaO2, cho thở oxy (canula 1–6 L/ph; mask đơn giản   │
│   8–10 L/ph; mask không thở lại 10–15 L/ph nếu cần;      │
│   mask túi/đặt nội khí quản khi suy hô hấp nặng)         │
│ • Chụp X-quang ngực khi có thể; xử trí ngay tổn thương   │
│   hô hấp đe dọa tính mạng                                │
└─────────────────────────────┬────────────────────────────┘
                              │
                              ▼
┌──────────────────────────────────────────────────────────┐
│ 2. C: TUẦN HOÀN & KHỐNG CHẾ CHẢY MÁU                     │
│ (Không chỉ nhìn một chỗ chảy máu: 30% gãy hở có kèm      │
│  nhiều tổn thương khác)                                  │
└─────────────────────────────┬────────────────────────────┘
          ┌───────────────────┴───────────────────┐
          ▼                                       ▼
◆ Có chảy máu ngoài?                    ◆ Nghi mất máu âm thầm /
  │                                       chấn thương xương-mạch?
  ├─► Băng ép có trọng điểm               ├─► Tìm ổ mất máu lớn: ngực,
  │   (KHÔNG kẹp cầm máu mù tại CC)       │   bụng, khung chậu, xương dài
  ├─► Vẫn không kiểm soát được?           ├─► Nắn nhẹ di lệch, nắn sớm
  │   • Có ─► Đặt ga rô đúng nguyên tắc   │   trật khớp gối/cổ chân
  │           & chuyển mổ càng sớm        ├─► Bất động nẹp vững chắc
  │           càng tốt*                   │   trước khi vận chuyển
  │   (*Không ga rô sơ cứu vết thương     ├─► Giảm đau (gây tê/phong bế
  │     bàn tay)                          │   ổ gãy; morphine TM nếu
  └─► Băng vô trùng ẩm nước muối,         │   không chấn thương đầu)
      bỏ mảnh vụn bề mặt, KHÔNG bỏ        └─► Kiểm tra mạch máu chi:
      mảnh xương                              • Dấu "cứng" (phun máu theo
                                                nhịp, 6P, máu tụ lớn lan
                                                nhanh, mất dấu Doppler)
                                                ─► Mổ thám sát ngay
                                              • Dấu "mềm" ─► Đo ABI,
                                                siêu âm Doppler; nếu
                                                ABI ≤ 0,9 ─► CT mạch máu
                                                hoặc DSA
          └───────────────────┬───────────────────┘
                              │
                              ▼
┌──────────────────────────────────────────────────────────┐
│ 3. THIẾT LẬP ĐƯỜNG TRUYỀN & CẬN LÂM SÀNG                 │
│ • Lập ít nhất 2 đường truyền TM chi trên (có thể thêm    │
│   TM đùi; thay đường truyền cấp cứu sau 24 giờ ổn định)  │
│ • Xét nghiệm: CTM, đông máu (PT, PTT, tiểu cầu), nhóm    │
│   máu & phản ứng chéo, điện giải, BUN, Creatinine,       │
│   Amylase, thẩm thấu, khí máu ĐM, lactat, nước tiểu      │
│ • Đánh giá mức độ mất máu & dấu giảm thể tích tuần hoàn  │
└─────────────────────────────┬────────────────────────────┘
                              │
              ┌───────────────┴───────────────┐
              ▼                               ▼
   ◆ Mất máu độ I – II             ◆ Mất máu độ III – IV
   └─► Truyền dung dịch            └─► Truyền dung dịch
       điện giải                       điện giải + Truyền máu
              │                               │
              └───────────────┬───────────────┘
                              ▼
     ◆ Đã truyền 1500 – 2000 mL điện giải mà HA vẫn thấp?
       ├─► Có ─► Chỉ định truyền máu (hồng cầu lắng, huyết
       │         tương tươi, tiểu cầu, kết tủa lạnh tùy
       │         tình huống) + Đánh giá phẫu thuật cầm máu
       │         cấp cứu.
       │         (Nếu > 10 đơn vị máu: cho 2 ống Calcium
       │          Clorua + 1 đv tiểu cầu + 1 đv plasma)
       └─► Không ─► Theo dõi sát mạch, HA, SaO2, nước tiểu,
                    CVP
                              │
                              ▼
       ◆ Bù đủ máu nhưng vẫn trụy tuần hoàn?
         ├─► Có ─► Dùng vận mạch (Dopamin / Dobutamin)
         │         + Loại trừ ngay:
         │         • Sốc thần kinh (tổn thương tủy sống)
         │         • Sốc tim (chèn ép tim cấp, tràn máu/khí
         │           màng phổi, xuất huyết nội, chấn thương tim)
         └─► Không ─► Duy trì hồi sức & theo dõi
                              │
                              ▼
┌──────────────────────────────────────────────────────────┐
│ 4. D & E: THẦN KINH - BỘC LỘ TOÀN THÂN - GIỮ ẤM          │
│ • D: Kiểm tra đồng tử, tri giác. Nếu giảm tri giác       │
│   ─► Lặp lại đánh giá A – B – C (nguy cơ giảm tưới máu   │
│   não)                                                   │
│ • E: Bộc lộ toàn bộ tứ chi & thân mình tìm vết thương    │
│   kín đáo + Giữ ấm cơ thể tránh mất nhiệt (gây rối loạn  │
│   nhịp, rối loạn tuần hoàn ngoại biên)                   │
└─────────────────────────────┬────────────────────────────┘
                              │
                              ▼
┌──────────────────────────────────────────────────────────┐
│ 5. DỰ PHÒNG BIẾN CHỨNG PHỐI HỢP                          │
│ • Gãy xương hở / vết thương: SAT/VAT, kháng sinh TM sớm  │
│   (ưu tiên Cephalosporin I/II; thêm Aminoglycoside cho   │
│   độ III; Penicillin ± Metronidazole nếu nhiễm bẩn hữu   │
│   cơ nặng), mổ cắt lọc sớm (thường trong vòng 6 giờ)     │
│ • Theo dõi biến chứng đi kèm: Chèn ép khoang, tắc mạch   │
│   máu do mỡ (chống sốc & bất động sớm giúp phòng ngừa)   │
└──────────────────────────────────────────────────────────┘

Tóm tắt phân độ mất máu và chỉ định bù dịch/máu
| Phân loại / Dấu hiệu | Lượng máu mất | Triệu chứng lâm sàng chính | Xử trí bù tuần hoàn |
|---|---|---|---|
| Độ I | ≤ 750 mL (~15% thể tích máu) | HA bình thường; mạch nhanh nhưng < 100 lần/phút; nước tiểu 40 mL/h; làm đầy mao mạch < 2 giây | Truyền dung dịch điện giải |
| Độ II | 800 – 1500 mL (15 – 30% thể tích máu) | HA tối đa giảm nhiều, HA kẹp; mạch 100 – 110 lần/phút; thở nhanh; nước tiểu 20 – 30 mL/h; làm đầy mao mạch kéo dài; niêm hồng nhạt, toát mồ hôi | Truyền dung dịch điện giải |
| Độ III – IV | (tài liệu chỉ nêu hướng điều trị) | Tụt HA/không đo được, giảm tưới máu nặng, thiểu niệu | Truyền dung dịch điện giải và truyền máu |
| Dấu cảnh báo chung | — | Mạch > 90 lần/phút là dấu sớm (ngay cả khi HA chưa tụt); mạch > 120 lần/phút chắc chắn giảm thể tích; làm đầy mao mạch > 2 giây; CVP < 8 cmH₂O | Truyền 1500 – 2000 mL điện giải mà HA vẫn thấp thì truyền máu (1 đv HCL 250 mL nâng Hb ~1 g/dL hoặc 3% Hct) |
Những nguyên tắc cốt lõi giúp ngăn sốc và tránh làm nặng thêm tình trạng
 * Bất động sớm và giảm đau đúng cách: Yếu tố dễ thúc đẩy choáng gồm gãy xương lớn (đùi, khung chậu), gãy nhiều xương, dập nát mô mềm nhiều, kèm tổn thương ngực/vỡ tạng đặc và đặc biệt là gãy xương không được bất động hoặc bất động kém mà vội vận chuyển. Bất động vững chắc giúp giảm đau, cầm máu ổ gãy và tránh tổn thương mạch máu – thần kinh thứ phát.
 * Kiểm soát vết thương an toàn: Không kẹp cầm máu mù tại phòng cấp cứu vì dễ làm tổn thương không hồi phục mạch máu, thần kinh. Tránh mở băng vết thương gãy hở nhiều lần; chụp ảnh vết thương để theo dõi. Với sơ cứu vết thương bàn tay, không ga rô và không rửa trực tiếp hoặc đổ thuốc sát trùng lên vết thương.
 * Không bỏ sót thương tổn kín: Dù chảy máu ngoài nhiều vẫn phải đánh giá toàn diện vùng ngực, bụng, khung chậu (kể cả nguy cơ rách trực tràng, âm đạo, tiết niệu trong gãy hở khung chậu) và có thể chụp CT scan toàn thân nhanh để tránh bỏ sót.
 * Phòng mất nhiệt và giữ huyết động ổn định sớm: Cơ thể mất nhiệt ở môi trường ướt, lạnh làm nặng thêm tình trạng sốc do rối loạn nhịp và rối loạn tuần hoàn ngoại biên; đồng thời việc chống sốc và bất động sớm cũng giúp phòng ngừa hiệu quả hội chứng tắc mạch máu do mỡ và hạn chế diễn tiến nặng của chèn ép khoang.
Bạn có muốn mình tóm gọn riêng phần xử trí tại hiện trường (trước khi vào viện) hoặc tạo bộ câu hỏi trắc nghiệm ôn tập từ lưu đồ này không?
