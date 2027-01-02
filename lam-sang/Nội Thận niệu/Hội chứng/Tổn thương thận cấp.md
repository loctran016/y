## Xác định hội chứng và mức độ khẩn

```matrix
title: "Tổn thương thận cấp: xác định hội chứng và mức độ khẩn"
note: "Gặp creatinin tăng hoặc thiểu niệu, tìm tình trạng đe dọa tính mạng (mục B) trước khi truy tìm bệnh nguyên*. Dấu * là ý cần kiểm chứng."
cellStyle: fill
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
layout: { min: 640 }
sections:
  - title: "A. Xác định hội chứng"
    columns:
      - { id: nd, label: "Nội dung" }
      - { id: dg, label: "Lưu ý diễn giải" }
    rows:
      - name: "Triệu chứng chỉ điểm"
        cells:
          nd:
            - { k: LS, t: "Tiểu ít hoặc vô niệu, phù, tăng cân" }
            - { k: LS, t: "Mệt, buồn nôn, rối loạn tri giác trong bối cảnh bệnh cấp" }
          dg:
            - { t: "Có thể không triệu chứng, chỉ phát hiện qua creatinin*" }
            - { t: "Nước tiểu bình thường không loại trừ" }
      - name: "Tiêu chuẩn xác định (KDIGO 2012)"
        sub: "ít nhất 1 tiêu chí*"
        cells:
          nd:
            - { k: CLS, t: "Creatinin tăng ≥ 0,3 mg/dL trong 48 giờ" }
            - { k: CLS, t: "Creatinin ≥ 1,5 lần mức cơ bản trong 7 ngày" }
            - { k: LS, t: "Nước tiểu < 0,5 mL/kg/giờ trên 6 giờ" }
          dg:
            - { t: "Cần so với mức cơ bản; chưa có thì đo lặp lại*" }
            - { t: "Chức năng thận chưa ổn định: công thức ước đoán GFR không chính xác*" }
      - name: "Dấu hiệu có giá trị chẩn đoán cao"
        cells:
          nd:
            - { k: CLS, t: "Creatinin tăng dần qua các lần đo liên tiếp" }
            - { k: LS, t: "Nước tiểu giảm rõ khi đo theo giờ" }
          dg:
            - { t: "Tài liệu không nêu tỉ số khả dĩ" }
      - name: "Chẩn đoán phân biệt ban đầu"
        cells:
          nd:
            - { t: "Bệnh thận mạn, bệnh thận cấp (AKD)" }
            - { t: "Bí tiểu; thiểu niệu do đáp ứng sinh lý (TCVĐ)" }
          dg:
            - { t: "BUN tăng đơn độc: xuất huyết tiêu hóa, dị hóa đạm, corticoid*" }
            - { t: "Creatinin tăng nhưng GFR không giảm: trimethoprim, cimetidin*" }
  - title: "B. Tình trạng đe dọa tính mạng"
    columns:
      - { id: nhan, label: "Nhận diện", dot: red }
      - { id: huong, label: "Định hướng tiếp theo" }
    rows:
      - name: "Tăng kali máu"
        dot: red
        cells:
          nhan:
            - { k: LS, t: "Yếu cơ, dị cảm, suy hô hấp; có thể không triệu chứng" }
            - { k: CLS, t: "Sóng T cao nhọn, PR dài, QRS giãn; hoặc kali ≥ 6,5 mmol/L*" }
          huong:
            - { t: "Đo điện tâm đồ ngay, theo dõi nhịp tim, xử trí cấp cứu*" }
            - { t: "Điện tâm đồ bình thường không loại trừ nguy cơ*" }
      - name: "Phù phổi cấp, quá tải dịch"
        dot: red
        cells:
          nhan:
            - { k: LS, t: "Khó thở phải ngồi, ran ẩm hai đáy, tĩnh mạch cổ nổi" }
            - { k: CLS, t: "SpO2 giảm, X quang ngực" }
          huong:
            - { t: "Đánh giá oxy máu; ngừng dịch truyền không cần thiết*" }
      - name: "Toan chuyển hóa nặng"
        dot: red
        cells:
          nhan:
            - { k: LS, t: "Thở nhanh sâu (Kussmaul)" }
          huong:
            - { t: "Khí máu động mạch, khoảng trống anion" }
            - { t: "Tìm toan lactic, nhiễm ceton đi kèm" }
      - name: "Biến chứng urê huyết"
        dot: red
        cells:
          nhan:
            - { k: LS, t: "Tiếng cọ màng ngoài tim, chèn ép tim" }
            - { k: LS, t: "Rối loạn tri giác, co giật, xuất huyết" }
          huong:
            - { t: "Xét điều trị thay thế thận khẩn*" }
      - name: "Sốc, nhiễm khuẩn huyết"
        dot: red
        cells:
          nhan:
            - { k: LS, t: "Tụt huyết áp, mạch nhanh, sốt, giảm tưới máu ngoại biên" }
          huong:
            - { t: "Hồi sức huyết động, tìm ổ nhiễm, cấy máu*" }
      - name: "Tắc nghẽn kèm nhiễm khuẩn"
        dot: amber
        cells:
          nhan:
            - { k: LS, t: "Sốt, đau hông lưng, cầu bàng quang, vô niệu" }
          huong:
            - { t: "Siêu âm khẩn; giải áp đường tiểu*" }
      - name: "Viêm cầu thận tiến triển nhanh, hội chứng phổi thận"
        dot: amber
        cells:
          nhan:
            - { k: LS, t: "Ho ra máu, phát ban, đau khớp" }
            - { k: CLS, t: "Hồng cầu biến dạng, trụ hồng cầu" }
          huong:
            - { t: "Huyết thanh chẩn đoán và sinh thiết thận sớm, hội chẩn chuyên khoa thận*" }
  - title: "C. Các trục phân loại"
    columns:
      - { id: the, label: "Các thể" }
      - { id: cc, label: "Căn cứ phân" }
      - { id: yn, label: "Ý nghĩa" }
    rows:
      - name: "Vị trí tổn thương"
        cells:
          the:
            - { t: "Trước thận, tại thận, sau thận" }
          cc:
            - { t: "Bệnh sử, cặn lắng, chỉ số niệu, siêu âm" }
          yn:
            - { t: "Định hướng bệnh nguyên; trục quyết định xử trí" }
      - name: "Mức độ"
        cells:
          the:
            - { t: "KDIGO giai đoạn 1, 2, 3" }
          cc:
            - { t: "Creatinin, thể tích nước tiểu" }
          yn:
            - { t: "Phân tầng độ nặng" }
      - name: "Thể tích nước tiểu"
        cells:
          the:
            - { t: "Không thiểu niệu, thiểu niệu, vô niệu" }
          cc:
            - { t: "Mốc 400 và 100 mL/ngày" }
          yn:
            - { t: "Nguy cơ quá tải dịch; gợi ý bệnh nguyên" }
      - name: "Diễn tiến"
        cells:
          the:
            - { t: "Cấp, bệnh thận cấp (AKD), đợt cấp trên nền mạn" }
          cc:
            - { t: "Mốc 7 ngày và 3 tháng" }
          yn:
            - { t: "Khả năng hồi phục, kế hoạch theo dõi*" }
      - name: "Nơi mắc phải"
        cells:
          the:
            - { t: "Cộng đồng, bệnh viện, ICU" }
          cc:
            - { t: "Thời điểm và nơi khởi phát" }
          yn:
            - { t: "Khác nhau về bệnh nguyên và tiên lượng" }
```

### Ghi chú

**Nguồn:** Bài 17 (định nghĩa, Bảng 17.1 và 17.2, mục 6), Bài 18, TCVĐ (Bài 10), khuyến cáo KDIGO 2012.

**Điểm cần đối chiếu:** Bài 17 dùng mốc thiểu niệu < 400 mL/ngày, còn Bảng 17.1 chẩn đoán theo mL/kg/giờ. Hai mốc dùng cho hai mục đích và không thay thế nhau.

**Cần kiểm chứng:**

- Mục A: tiêu chuẩn «ít nhất 1», giới hạn của GFR ước đoán, các nguyên nhân làm BUN hoặc creatinin tăng.
- Mục B: ngưỡng kali, thay đổi điện tâm đồ và phần lớn cột định hướng.

## Phân thể và tiêu chuẩn chẩn đoán

```matrix
title: "Tổn thương thận cấp: phân thể và tiêu chuẩn chẩn đoán"
cellStyle: fill
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
tabs:
  - label: "Vị trí tổn thương"
    sub: "trước, tại, sau thận"
    default: true
    caption: "Chẩn đoán theo KDIGO 2012 khi có ít nhất 1 tiêu chí*: creatinin huyết thanh tăng ≥ 0,3 mg/dL trong 48 giờ; hoặc ≥ 1,5 lần mức cơ bản trong 7 ngày; hoặc nước tiểu < 0,5 mL/kg/giờ trên 6 giờ. Mọi người bệnh đều cần loại trừ tắc nghẽn và theo dõi tăng kali máu, quá tải dịch, toan chuyển hóa."
    layout: { min: 720 }
    columns:
      - { id: truoc, label: "Trước thận", sub: "giảm tưới máu", dot: amber }
      - { id: tai, label: "Tại thận", sub: "tổn thương nhu mô", dot: red }
      - { id: sau, label: "Sau thận", sub: "tắc nghẽn", dot: amber }
    rows:
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          truoc:
            - { k: LS, t: "Sốc hoặc giảm tưới máu kéo dài: nguy cơ chuyển thành hoại tử ống thận cấp" }
          tai:
            - { k: LS, t: "Ho ra máu, tiểu máu kèm suy thận tiến triển nhanh" }
            - { t: "Thiếu máu, giảm tiểu cầu, dấu thần kinh; hoặc tăng huyết áp kèm phù gai thị" }
          sau:
            - { k: LS, t: "Vô niệu: gợi ý tắc hoàn toàn (TCVĐ)" }
            - { k: LS, t: "Tắc nghẽn kèm sốt, nhiễm khuẩn: cần giải áp khẩn*" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          truoc:
            - { k: LS, t: "Giảm thể tích thật: khát, hạ huyết áp tư thế, môi lưỡi khô, tĩnh mạch cổ xẹp" }
            - { k: LS, t: "Giảm thể tích hiệu quả (suy tim, xơ gan, hội chứng thận hư): có thể vẫn phù" }
          tai:
            - { k: LS, t: "Có tác nhân gây tổn thương nhu mô: thiếu máu kéo dài, độc chất, thuốc, nhiễm khuẩn" }
            - { t: "Biểu hiện khác nhau theo cấu trúc tổn thương (xem tab «Tại thận»)" }
          sau:
            - { k: LS, t: "Cầu bàng quang (tắc đường tiểu dưới), đau hông lưng" }
            - { k: LS, t: "Không có cầu bàng quang không loại trừ tắc đường tiểu trên*" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          truoc:
            - { k: CLS, t: "Cặn lắng sạch, có thể có trụ trong (hyalin)" }
          tai:
            - { k: CLS, t: "Cặn lắng bất thường: trụ hạt nâu bùn, trụ hồng cầu hoặc trụ bạch cầu" }
          sau:
            - { k: CLS, t: "Siêu âm bụng, đo nước tiểu tồn lưu, X quang bụng (KUB)" }
            - { k: CLS, t: "Ứ nước đài bể thận, niệu quản (TCVĐ)" }
      - name: "Tiêu chuẩn và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          truoc:
            - { k: CLS, t: "FENa < 1%; Na niệu < 20 mmol/L; chỉ số suy thận < 1" }
            - { k: CLS, t: "Tỉ trọng > 1,018; áp lực thẩm thấu niệu > 500 mosm/kg H2O" }
            - { k: CLS, t: "BUN/creatinin máu > 20; creatinin niệu/máu > 40; urê niệu/máu > 8" }
          tai:
            - { k: CLS, t: "Số liệu của hoại tử ống thận cấp: FENa > 2%; Na niệu > 40 mmol/L; chỉ số suy thận > 1" }
            - { k: CLS, t: "Tỉ trọng < 1,010; áp lực thẩm thấu niệu khoảng 300 mosm/kg H2O" }
            - { k: CLS, t: "BUN/creatinin máu 10–15; creatinin niệu/máu < 20; urê niệu/máu < 3" }
          sau:
            - { k: CLS, t: "Nước tiểu tồn lưu từ 100–150 mL: gợi ý tắc đường thoát bàng quang" }
            - { k: CLS, t: "Hình ảnh học cho thấy tắc nghẽn là căn cứ xác định*" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          truoc:
            - { t: "Giảm thể tích nội mạch; giảm cung lượng tim" }
            - { t: "Giãn mạch hệ thống; co mạch thận (hội chứng gan thận, NSAIDs, thuốc cản quang) [bổ sung từ Bệnh học]" }
          tai:
            - { t: "Hoại tử ống thận cấp (thiếu máu, độc chất): thường gặp nhất" }
            - { t: "Ống thận mô kẽ, cầu thận, vi mạch, mạch máu lớn [bổ sung từ Bệnh học]" }
          sau:
            - { t: "Đường tiểu trên: sỏi, u, hạch, thắt hoặc hẹp niệu quản" }
            - { t: "Đường tiểu dưới: tuyến tiền liệt, cổ bàng quang, bàng quang thần kinh, niệu đạo [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          truoc:
            - { t: "Đang dùng lợi tiểu: FENa có thể > 1%" }
            - { t: "Hội chứng gan thận: xếp trước thận nhưng không đáp ứng sau 2 ngày ngưng lợi tiểu và truyền albumin (Bài 12)" }
          tai:
            - { t: "FENa < 1% vẫn gặp trong hoại tử ống thận cấp do thuốc cản quang, ly giải cơ vân" }
            - { t: "Thể không thiểu niệu do thuốc độc thận dễ bị bỏ sót*" }
          sau:
            - { t: "Tắc niệu quản gây suy thận thường là hai bên hoặc trên thận độc nhất (TCVĐ)" }
            - { t: "Còn nước tiểu không loại trừ tắc không hoàn toàn*" }
  - label: "Tại thận"
    sub: "theo cấu trúc tổn thương"
    caption: "Loại trừ trước thận và sau thận rồi mới phân thể tại thận. Sinh thiết thận khi lâm sàng gợi ý nguyên nhân ngoài thiếu máu và độc chất, mà điều trị đặc hiệu có thể hồi phục chức năng thận."
    layout: { min: 980 }
    columns:
      - { id: ong, label: "Hoại tử ống thận cấp", dot: amber, highlight: true }
      - { id: mk, label: "Viêm thận mô kẽ cấp", dot: amber }
      - { id: ct, label: "Cầu thận, viêm mạch", dot: red }
      - { id: vm, label: "Vi mạch thận", dot: red }
      - { id: mml, label: "Mạch máu lớn", dot: red }
    rows:
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          ong:
            - { k: LS, t: "Giảm tưới máu nặng, kéo dài, thường kèm NSAIDs, thuốc ức chế hệ renin-angiotensin" }
            - { k: LS, t: "Hoặc thuốc độc thận, ly giải cơ, tán huyết, ly giải bướu" }
          mk:
            - { k: LS, t: "Tiếp xúc thuốc, kèm sốt, phát ban, đau khớp" }
          ct:
            - { k: LS, t: "Viêm họng, nhiễm khuẩn da gần đây; phù, tăng huyết áp" }
            - { k: LS, t: "Ho ra máu, phát ban, đau khớp" }
          vm:
            - { k: LS, t: "HUS/TTP: đau bụng, nhiễm khuẩn tiêu hóa, xanh xao, bầm máu, dấu thần kinh" }
            - { k: LS, t: "Tăng huyết áp ác tính: huyết áp rất cao, đau đầu, suy tim, phù gai thị" }
          mml:
            - { k: LS, t: "Tắc động mạch hai bên: đau hông lưng, bụng trên; thường vô niệu (TCVĐ)" }
            - { k: LS, t: "Tắc tĩnh mạch hai bên: đau hông lưng, tiểu máu, thận to, phù (TCVĐ)" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          ong:
            - { k: CLS, t: "Trụ hạt nâu bùn" }
          mk:
            - { k: CLS, t: "Bạch cầu niệu, trụ bạch cầu, protein niệu" }
            - { k: CLS, t: "Hồng cầu niệu không kèm trụ hồng cầu" }
          ct:
            - { k: CLS, t: "Protein niệu, trụ hồng cầu, trụ hạt" }
          vm:
            - { k: CLS, t: "Nước tiểu có thể bình thường; đôi khi có hồng cầu, protein; hiếm trụ" }
          mml:
            - { k: CLS, t: "Cộng hưởng từ mạch máu khi nghi hẹp động mạch thận" }
            - { k: CLS, t: "Cân nhắc nguy cơ của thuốc cản từ gadolinium" }
      - name: "Tiêu chuẩn và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          ong:
            - { t: "Kết hợp bối cảnh với FENa > 2%, Na niệu > 40 mmol/L, tỉ trọng < 1,010" }
            - { k: CLS, t: "Ly giải cơ: myoglobin niệu dương tính, CPK tăng" }
          mk:
            - { k: CLS, t: "Sinh thiết thận" }
            - { k: CLS, t: "Tăng bạch cầu ái toan máu: chỉ có giá trị gợi ý" }
          ct:
            - { k: CLS, t: "C3, C4, ANCA, ASO, anti-dsDNA, anti-GBM theo hướng lâm sàng" }
            - { k: CLS, t: "Sinh thiết thận" }
          vm:
            - { k: CLS, t: "HUS/TTP: thiếu máu, giảm tiểu cầu, mảnh vỡ hồng cầu, LDH tăng" }
            - { t: "Tăng huyết áp ác tính: thận hồi phục khi kiểm soát được huyết áp" }
          mml: "chưa nêu"
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          ong:
            - { t: "Thiếu máu cục bộ; độc chất ngoại sinh (aminoglycosid, vancomycin, cisplatin, thuốc cản quang)" }
            - { t: "Độc chất nội sinh (myoglobin, hemoglobin, paraprotein, acid uric) [bổ sung từ Bệnh học]" }
          mk:
            - { t: "Thuốc (kháng sinh, NSAIDs), nhiễm khuẩn" }
            - { t: "Thâm nhiễm (lymphoma, leukemia, sarcoid), thải ghép [bổ sung từ Bệnh học]" }
          ct:
            - { t: "Kháng màng đáy, viêm mạch ANCA, cryoglobulin máu" }
            - { t: "Viêm cầu thận tăng sinh màng, lupus, Henoch-Schönlein, viêm nút quanh động mạch [bổ sung từ Bệnh học]" }
          vm:
            - { t: "Tăng huyết áp ác tính, HUS/TTP, xơ cứng bì" }
            - { t: "Tiền sản giật, tăng calci máu, thuốc cản quang [bổ sung từ Bệnh học]" }
          mml:
            - { t: "Động mạch: huyết khối, viêm mạch, phình bóc tách, chấn thương" }
            - { t: "Tĩnh mạch: huyết khối, chèn ép, chấn thương [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          ong:
            - { t: "Que nhúng dương tính với máu nhưng không thấy hồng cầu: nghĩ myoglobin, hemoglobin" }
            - { t: "Do thuốc cản quang, ly giải cơ vân: FENa có thể < 1%" }
          mk:
            - { t: "Chỉ khoảng 30% có đủ sốt, phát ban, tăng bạch cầu ái toan (Bài 14)" }
            - { t: "Bạch cầu ái toan niệu ít giá trị khẳng định hay loại trừ*" }
          ct:
            - { t: "ANCA có thể dương tính trong viêm nội tâm mạc (Bài 16)" }
          vm:
            - { t: "Nước tiểu gần bình thường dễ nhầm với trước thận*" }
          mml:
            - { t: "Vô niệu dễ nhầm với tắc đường tiểu, cần siêu âm loại trừ*" }
  - label: "Giai đoạn KDIGO"
    sub: "mức độ nặng"
    caption: "Xếp giai đoạn theo tiêu chí nặng nhất, creatinin hoặc nước tiểu*. RIFLE và AKIN là các thang trước đó (Bảng 17.1)."
    columns:
      - { id: g1, label: "Giai đoạn 1", dot: blue }
      - { id: g2, label: "Giai đoạn 2", dot: amber }
      - { id: g3, label: "Giai đoạn 3", dot: red }
    rows:
      - name: "Creatinin huyết thanh"
        group: "Chẩn đoán xác định"
        cells:
          g1:
            - { k: CLS, t: "Tăng ≥ 0,3 mg/dL, hoặc 1,5 đến dưới 2 lần mức cơ bản" }
          g2:
            - { k: CLS, t: "Từ 2 đến dưới 3 lần mức cơ bản" }
          g3:
            - { k: CLS, t: "Từ 3 lần mức cơ bản trở lên" }
            - { k: CLS, t: "Hoặc creatinin ≥ 4 mg/dL, hoặc bắt đầu điều trị thay thế thận*" }
      - name: "Thể tích nước tiểu"
        group: "Chẩn đoán xác định"
        cells:
          g1:
            - { k: LS, t: "< 0,5 mL/kg/giờ trên 6 giờ" }
          g2:
            - { k: LS, t: "< 0,5 mL/kg/giờ trên 12 giờ" }
          g3:
            - { k: LS, t: "< 0,3 mL/kg/giờ trên 24 giờ" }
            - { k: LS, t: "Hoặc vô niệu trên 12 giờ" }
  - label: "Thể tích nước tiểu"
    sub: "theo ngày"
    caption: "Ngưỡng mL/ngày dùng để mô tả thể; ngưỡng mL/kg/giờ dùng để chẩn đoán và xếp giai đoạn."
    columns:
      - { id: kth, label: "Không thiểu niệu", dot: blue }
      - { id: th, label: "Thiểu niệu", dot: amber }
      - { id: vn, label: "Vô niệu", dot: red }
    rows:
      - name: "Tiêu chuẩn và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          kth:
            - { k: LS, t: "> 400 mL/ngày" }
          th:
            - { k: LS, t: "< 400 mL/ngày (chưa tới mức vô niệu)" }
          vn:
            - { k: LS, t: "< 100 mL/ngày" }
            - { k: LS, t: "Vô niệu hoàn toàn: < 50 mL/ngày" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          kth:
            - { t: "Thuốc độc thận: aminoglycosid, amphotericin B, cisplatin [bổ sung từ Bệnh học]" }
          th:
            - { t: "Trước thận; hoại tử ống thận cấp giai đoạn duy trì [bổ sung từ Bệnh học]" }
          vn:
            - { t: "Tắc nghẽn hoàn toàn, tắc mạch thận hai bên, sốc nặng, hoại tử vỏ thận (TCVĐ) [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          kth:
            - { t: "Lượng nước tiểu còn đủ không loại trừ tổn thương thận cấp*" }
            - { t: "Thể do thuốc có thể hạ kali máu thay vì tăng" }
          th:
            - { t: "Cần phân biệt với bí tiểu (TCVĐ)" }
          vn:
            - { t: "Đặt thông tiểu để loại trừ tắc đường tiểu dưới (TCVĐ)" }
```

### Ghi chú

**1. Nguồn đối chiếu**

- Bài 17 (Bảng 17.1, 17.3, 17.4; mục 4 và 5), khuyến cáo KDIGO 2012.
- Bài 12, 14, 16 và giáo trình TCVĐ (Bài 10, 11).

**2. Điểm cần đối chiếu trong tài liệu**

- Mức Failure (RIFLE), cùng hàng với giai đoạn 3: Bảng 17.1 ghi nước tiểu < 0,5 mL/kg/giờ trên 24 giờ, đáp án câu 1 là < 0,3. Tôi chọn < 0,3.
- Chỉ số niệu: Bảng 17.3 dùng Na niệu < 10 (trước thận) và > 20, FENa > 1% (hoại tử ống thận cấp). Tôi chọn Bảng 17.4 vì là bảng so sánh trực tiếp. FENa 1–2% và Na niệu 20–40 mmol/L là vùng không phân định*.
- Creatinin theo KDIGO: Bảng 17.1 ghi > 1,5 lần, Bảng 14.5 ghi ≥ 1,5 lần. Tôi chọn ≥.
- Nước tiểu tồn lưu: Bài 17 ghi 100–150 mL, TCVĐ ghi > 75 mL khi đặt thông. Tôi chọn Bài 17.
- HUS/TTP được liệt kê ở tổn thương cầu thận (mục 4.2.3), tôi xếp vào cột vi mạch.
- Mục 5.3 ghi gadolinium gây «xơ hóa thận». Thuật ngữ đúng có lẽ là xơ hóa hệ thống do thận*.
- Tỉ lệ trước thận «4–55%» (mục 4.1) nhiều khả năng in sai từ 40–55%*.

**3. Danh mục cần kiểm chứng**

- Các ý có dấu `*` trong bảng và chú thích bảng.
- Tỉ số BUN/creatinin cần hiểu là cả hai cùng tính bằng mg/dL*.

**4. Thể không lập cột**

Ba giai đoạn hoặc hơn của diễn tiến hoại tử ống thận cấp (khởi phát, duy trì, hồi phục), nơi mắc phải (cộng đồng, bệnh viện, ICU), bệnh thận cấp (AKD).

**5. Bước tiếp theo:** tôi có thể làm Bảng 3, phân biệt trước thận với hoại tử ống thận cấp và tổn thương thận cấp với bệnh thận mạn.

## Phân biệt

Bảng 3 gồm 4 cặp phân biệt, xếp theo khả năng nhầm và hậu quả khi nhầm.

```matrix
title: "Cặp 1: Trước thận và hoại tử ống thận cấp"
note: "Tiền sử giảm tưới máu gặp ở cả hai, nên không dùng riêng để phân biệt. Hội chứng gan thận có chỉ số niệu giống trước thận nhưng không đáp ứng với bù albumin."
cellStyle: fill
columnStyle: box
filters: [display]
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: truoc, label: "Trước thận", dot: amber }
  - { id: atn, label: "Hoại tử ống thận cấp", dot: red }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      truoc:
        - { t: "Chức năng thận hồi phục nhanh sau khi khôi phục tưới máu thận" }
      atn:
        - { t: "Kết hợp bối cảnh thiếu máu hoặc độc chất với cận lâm sàng, sau khi loại trừ nguyên nhân khác" }
        - { t: "Chức năng thận không hồi phục ngay dù đã khôi phục tưới máu*" }
  - name: "Đặc điểm gợi ý"
    cells:
      truoc:
        - { k: CLS, t: "Cặn lắng sạch hoặc trụ trong" }
        - { k: CLS, t: "FENa < 1%; Na niệu < 20 mmol/L; tỉ trọng > 1,018; áp lực thẩm thấu niệu > 500 mosm/kg H2O" }
        - { k: CLS, t: "BUN/creatinin máu > 20" }
      atn:
        - { k: CLS, t: "Trụ hạt nâu bùn" }
        - { k: CLS, t: "FENa > 2%; Na niệu > 40 mmol/L; tỉ trọng < 1,010; áp lực thẩm thấu niệu khoảng 300 mosm/kg H2O" }
        - { k: CLS, t: "BUN/creatinin máu 10–15" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      truoc:
        - { t: "Không cải thiện sau khi huyết động đã được phục hồi đầy đủ: ít khả năng trước thận đơn thuần*" }
        - { t: "FENa > 1% khi đang dùng lợi tiểu không đủ để loại trừ" }
      atn:
        - { t: "Creatinin về mức cơ bản nhanh sau bù dịch: ít khả năng*" }
        - { t: "FENa < 1% không đủ để loại trừ (thuốc cản quang, ly giải cơ vân)" }
```

```matrix
title: "Cặp 2: Tổn thương thận cấp và bệnh thận mạn"
note: "Đợt cấp trên nền mạn thỏa cả hai. Diễn tiến trên 7 ngày và dưới 3 tháng được xếp vào bệnh thận cấp (AKD). Thiếu máu, tăng phospho, hạ calci máu gặp ở cả hai, không đủ để phân biệt."
cellStyle: fill
columnStyle: box
filters: [display]
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: aki, label: "Tổn thương thận cấp", dot: red }
  - { id: ckd, label: "Bệnh thận mạn", dot: blue }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      aki:
        - { k: CLS, t: "Creatinin tăng ≥ 0,3 mg/dL trong 48 giờ, hoặc ≥ 1,5 lần mức cơ bản trong 7 ngày" }
        - { k: LS, t: "Hoặc nước tiểu < 0,5 mL/kg/giờ trên 6 giờ" }
      ckd:
        - { t: "Bất thường cấu trúc hoặc chức năng thận trên 3 tháng" }
        - { k: CLS, t: "Ít nhất một: GFR < 60 mL/phút/1,73 m², hoặc dấu chứng tổn thương thận" }
  - name: "Đặc điểm gợi ý"
    cells:
      aki:
        - { k: CLS, t: "Creatinin trước đó bình thường, nay thay đổi theo giờ đến ngày" }
        - { k: CLS, t: "Kích thước thận thường bình thường*" }
      ckd:
        - { k: CLS, t: "Creatinin đã cao từ trên 3 tháng trước" }
        - { k: CLS, t: "Hai thận teo, giới hạn vỏ tủy không rõ" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      aki:
        - { k: CLS, t: "Creatinin cao nhưng ổn định qua nhiều tháng: ít khả năng tổn thương cấp*" }
      ckd:
        - { k: CLS, t: "Chức năng thận và dấu tổn thương trở về bình thường trước 3 tháng*" }
        - { t: "Thận không teo không loại trừ (đái tháo đường, thoái biến dạng bột, HIV)" }
```

```matrix
title: "Cặp 3: Hoại tử ống thận cấp và viêm cầu thận, viêm mạch"
note: "Nhiễm khuẩn có thể dẫn đến cả hai, nên không dùng riêng để phân biệt. Bỏ sót viêm cầu thận tiến triển nhanh làm chậm điều trị đặc hiệu."
cellStyle: fill
columnStyle: box
filters: [display]
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: atn, label: "Hoại tử ống thận cấp", dot: amber }
  - { id: gn, label: "Cầu thận, viêm mạch", dot: red }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      atn:
        - { t: "Bối cảnh và cận lâm sàng phù hợp; sinh thiết khi nghi nguyên nhân khác" }
      gn:
        - { k: CLS, t: "Sinh thiết thận" }
        - { k: CLS, t: "Có thể không cần sinh thiết thận khi bệnh cảnh và huyết thanh điển hình (anti-GBM, ANCA)" }
  - name: "Đặc điểm gợi ý"
    cells:
      atn:
        - { k: LS, t: "Giảm tưới máu kéo dài hoặc tiếp xúc độc chất" }
        - { k: CLS, t: "Trụ hạt nâu bùn" }
      gn:
        - { k: LS, t: "Ho ra máu, phát ban, đau khớp; phù, tăng huyết áp" }
        - { k: CLS, t: "Hồng cầu biến dạng, trụ hồng cầu, protein niệu" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      atn:
        - { k: CLS, t: "Trụ hồng cầu không giải thích được bằng hoại tử ống thận đơn thuần*" }
      gn:
        - { k: CLS, t: "Cặn lắng sạch qua nhiều lần soi: ít khả năng*" }
        - { k: CLS, t: "C3, C4 bình thường không loại trừ (bệnh thận IgA, viêm mạch ANCA)*" }
```

```matrix
title: "Cặp 4: Viêm thận mô kẽ cấp và hoại tử ống thận cấp"
note: "Cả hai đều có thể do thuốc: cần xác định loại thuốc và thời điểm dùng."
cellStyle: fill
columnStyle: box
filters: [display]
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: ain, label: "Viêm thận mô kẽ cấp", dot: amber }
  - { id: atn, label: "Hoại tử ống thận cấp", dot: red }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      ain:
        - { k: CLS, t: "Sinh thiết thận" }
      atn:
        - { t: "Bối cảnh và cận lâm sàng phù hợp, sau khi loại trừ nguyên nhân khác" }
  - name: "Đặc điểm gợi ý"
    cells:
      ain:
        - { k: LS, t: "Kháng sinh beta-lactam, NSAIDs, ức chế bơm proton; kèm sốt, phát ban, đau khớp" }
        - { k: CLS, t: "Bạch cầu niệu vô khuẩn, trụ bạch cầu; protein niệu thường 1–2 g/24 giờ" }
      atn:
        - { k: LS, t: "Tụt huyết áp, aminoglycosid, cisplatin, thuốc cản quang" }
        - { k: CLS, t: "Trụ hạt nâu bùn" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      ain:
        - { t: "Thiếu tam chứng sốt, phát ban, tăng bạch cầu ái toan không loại trừ (chỉ khoảng 30% có đủ)" }
      atn: "chưa nêu"
```

### Ghi chú

**Nguồn:** Bài 17 (Bảng 17.3, 17.4), Bài 14, 16, 18, khuyến cáo KDIGO 2012.

**Điểm cần đối chiếu:** đáp án câu 2 Bài 17 cho rằng soi cặn lắng «còn có giá trị» phân biệt trước thận và tại thận, nhưng bài không nêu ngưỡng FEUrea. Khi đang dùng lợi tiểu, FEUrea < 35% gợi ý trước thận*.

**Cần kiểm chứng:** tài liệu không lập tiêu chuẩn loại trừ riêng, nên nhiều ý ở hàng này là suy luận (có dấu `*`). Ngoài ra còn các ý có dấu `*` ở cặp 1 (khẳng định) và cặp 2 (gợi ý).

**Bước tiếp theo:** Bảng 4, trình tự chẩn đoán và mẫu câu kết luận cho bệnh án.

## Chẩn đoán

```matrix
title: "Tổn thương thận cấp: trình tự chẩn đoán và kết luận"
note: "Mẫu câu: Tổn thương thận cấp [thể tích nước tiểu], giai đoạn [1–3] theo KDIGO, [trước, tại hoặc sau thận], nghĩ do [bệnh nguyên], yếu tố thúc đẩy [...], biến chứng [...], trên nền [bệnh đồng mắc]. Kali máu, điện tâm đồ và SpO2 cần kiểm tra ngay từ đầu, không chờ hết trình tự*. Dấu * là ý cần kiểm chứng."
cellStyle: fill
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
layout: { min: 720 }
sections:
  - title: "A. Trình tự từng bước"
    columns:
      - { id: pt, label: "Phương tiện" }
      - { id: cc, label: "Căn cứ quyết định" }
      - { id: ghi, label: "Ghi vào chẩn đoán", highlight: true }
    rows:
      - name: "1. Xác định hội chứng"
        cells:
          pt:
            - { k: CLS, t: "Creatinin huyết thanh hiện tại và mức cơ bản" }
            - { k: LS, t: "Đo nước tiểu theo giờ" }
          cc:
            - { t: "Đạt ít nhất 1 tiêu chí KDIGO về creatinin hoặc nước tiểu" }
            - { t: "Không có mức cơ bản: theo dõi creatinin lặp lại*" }
          ghi:
            - { t: "Tổn thương thận cấp" }
      - name: "2. Diễn tiến"
        cells:
          pt:
            - { k: LS, t: "Bệnh sử, hồ sơ creatinin cũ" }
            - { k: CLS, t: "Siêu âm: kích thước thận, giới hạn vỏ tủy" }
          cc:
            - { t: "Trong 7 ngày: cấp; trên 3 tháng: mạn" }
            - { t: "Creatinin cơ bản đã cao: đợt cấp trên nền mạn" }
          ghi:
            - { t: "«Trên nền bệnh thận mạn» nếu có" }
      - name: "3. Phân thể"
        cells:
          pt:
            - { k: CLS, t: "Siêu âm bụng, nước tiểu tồn lưu" }
            - { k: CLS, t: "Tổng phân tích, cặn lắng, chỉ số niệu" }
          cc:
            - { t: "Loại trừ sau thận trước" }
            - { t: "Sau đó phân biệt trước thận với tại thận" }
          ghi:
            - { t: "Trước thận, tại thận hoặc sau thận" }
      - name: "4. Mức độ"
        cells:
          pt:
            - { k: CLS, t: "Creatinin so với mức cơ bản" }
            - { k: LS, t: "Nước tiểu theo cân nặng và thời gian" }
          cc:
            - { t: "Lấy theo tiêu chí nặng nhất*" }
          ghi:
            - { t: "Giai đoạn KDIGO 1, 2 hoặc 3" }
            - { t: "Không thiểu niệu, thiểu niệu hoặc vô niệu" }
      - name: "5. Bệnh nguyên"
        cells:
          pt:
            - { k: LS, t: "Bệnh sử, thuốc đang dùng, khám toàn thân" }
            - { k: CLS, t: "Xét nghiệm theo hướng (mục B)" }
          cc:
            - { t: "Lâm sàng và cận lâm sàng phù hợp nhau" }
            - { t: "Chưa rõ, nghi có điều trị đặc hiệu: sinh thiết thận" }
          ghi:
            - { t: "«Nghĩ do...», kèm chẩn đoán phân biệt" }
      - name: "6. Yếu tố thúc đẩy"
        cells:
          pt:
            - { k: LS, t: "Sinh hiệu, cân bằng dịch, rà soát thuốc" }
          cc:
            - { t: "Giảm thể tích, thay đổi huyết áp, nhiễm khuẩn" }
            - { t: "Tắc nghẽn, thuốc độc thận, biến chứng mạch máu thận" }
          ghi:
            - { t: "Liệt kê yếu tố tìm được" }
      - name: "7. Biến chứng"
        cells:
          pt:
            - { k: CLS, t: "Điện giải đồ, khí máu, điện tâm đồ, công thức máu" }
            - { k: LS, t: "Khám phổi, tim, thần kinh, dấu xuất huyết" }
          cc:
            - { t: "Tăng kali, toan chuyển hóa, quá tải dịch, phù phổi cấp" }
            - { t: "Viêm màng ngoài tim, rối loạn tri giác, xuất huyết, nhiễm khuẩn" }
          ghi:
            - { t: "Biến chứng cụ thể, hoặc «chưa ghi nhận»" }
      - name: "8. Bệnh đồng mắc"
        cells:
          pt:
            - { k: LS, t: "Tiền căn" }
          cc:
            - { t: "Bệnh thận mạn, đái tháo đường, tăng huyết áp, suy tim, xơ gan" }
          ghi:
            - { t: "«Trên nền...»" }
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: xn, label: "Chỉ định" }
      - { id: kq, label: "Kết quả định hướng" }
    rows:
      - name: "Trước thận"
        cells:
          xn:
            - { k: CLS, t: "BUN, creatinin, FENa, Na niệu, tỉ trọng" }
            - { k: CLS, t: "Theo nguồn gốc: công thức máu, albumin, chức năng gan, siêu âm tim" }
          kq:
            - { t: "FENa < 1%, Na niệu < 20 mmol/L" }
            - { t: "Hồi phục sau khôi phục tưới máu" }
      - name: "Sau thận"
        cells:
          xn:
            - { k: CLS, t: "Siêu âm bụng, đo tồn lưu" }
            - { k: CLS, t: "KUB, CT (cân nhắc nguy cơ thuốc cản quang)" }
          kq:
            - { t: "Ứ nước, cầu bàng quang, sỏi, u" }
      - name: "Hoại tử ống thận cấp"
        cells:
          xn:
            - { k: CLS, t: "Cặn lắng, FENa" }
            - { k: CLS, t: "CPK, myoglobin, hemoglobin niệu, acid uric, kali, phospho" }
          kq:
            - { t: "Trụ hạt nâu bùn" }
            - { t: "Gợi ý ly giải cơ, tán huyết hoặc ly giải bướu" }
      - name: "Viêm thận mô kẽ cấp"
        cells:
          xn:
            - { k: CLS, t: "Cặn lắng, công thức máu" }
            - { k: CLS, t: "Sinh thiết thận" }
          kq:
            - { t: "Bạch cầu niệu, trụ bạch cầu, có thể tăng bạch cầu ái toan máu" }
      - name: "Viêm đài bể thận cấp hai bên"
        cells:
          xn:
            - { k: CLS, t: "Cấy nước tiểu, cấy máu" }
          kq:
            - { t: "Bạch cầu niệu, cấy dương tính" }
      - name: "Cầu thận, viêm mạch"
        cells:
          xn:
            - { k: CLS, t: "C3, C4, ANA, anti-dsDNA, ANCA, ASO, anti-GBM" }
            - { k: CLS, t: "HBsAg, anti-HCV, anti-HIV; sinh thiết thận" }
          kq:
            - { t: "Hồng cầu biến dạng, trụ hồng cầu, protein niệu" }
      - name: "HUS/TTP"
        cells:
          xn:
            - { k: CLS, t: "Công thức máu, phết máu ngoại biên, LDH" }
          kq:
            - { t: "Thiếu máu, giảm tiểu cầu, mảnh vỡ hồng cầu, LDH tăng" }
      - name: "Tăng huyết áp ác tính"
        cells:
          xn:
            - { k: CLS, t: "Soi đáy mắt, điện tâm đồ, X quang ngực" }
          kq:
            - { t: "Phù gai thị, xuất huyết võng mạc, phì đại thất trái" }
      - name: "Paraprotein (đa u tủy)"
        cells:
          xn:
            - { k: CLS, t: "Điện di miễn dịch máu và nước tiểu, chuỗi nhẹ tự do" }
          kq:
            - { t: "Protein đơn dòng" }
            - { t: "Que nhúng protein âm tính nhưng định lượng cao" }
      - name: "Mạch máu lớn"
        cells:
          xn:
            - { k: CLS, t: "Siêu âm Doppler mạch thận*" }
            - { k: CLS, t: "Cộng hưởng từ mạch máu" }
          kq:
            - { t: "Hẹp hoặc tắc động mạch, tĩnh mạch thận" }
```

### Ghi chú

**Ví dụ câu chẩn đoán** (tình huống 1, Bài 17): Tổn thương thận cấp, nước tiểu khoảng 400 mL/ngày, giai đoạn 3 theo KDIGO, nghĩ trước thận do nôn ói và giảm lượng nhập, phân biệt với hoại tử ống thận cấp, trên nền tăng huyết áp.

**Nguồn:** Bài 17 (mục 4, 5, 6; Bảng 17.3), Bài 16, Bài 18 (mục 5.1), khuyến cáo KDIGO 2012.

**Cần kiểm chứng:** các ý có dấu `*` ở mục A (bước 1 và 4), siêu âm Doppler ở mục B và câu về kiểm tra kali ngay từ đầu.

**Bước tiếp theo:** còn Bảng 1 (xác định hội chứng và mức độ khẩn) là đủ bộ bốn bảng.

## Ý nghĩa CLS

Tôi kiểm tra lại file hướng dẫn để lấy đúng định nghĩa 6 vai trò.

Bảng 5 dưới đây dùng 6 vai trò, và xếp lại mục theo hướng dẫn mới, với mục chứa xét nghiệm xác định (creatinin) đặt đầu.

```matrix
title: "Tổn thương thận cấp: cận lâm sàng theo vai trò"
filters: [cls]
cellStyle: fill
layout: { min: 720 }
sections:
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Creatinin máu"
        cells:
          y:
            - { cls: cd, t: "Có tổn thương thận cấp không? Tăng ≥ 0,3 mg/dL trong 48 giờ hoặc ≥ 1,5 lần mức cơ bản trong 7 ngày → đạt tiêu chuẩn KDIGO 2012" }
            - { cls: md, t: "Giai đoạn mấy? 1,5 đến dưới 2 lần (hoặc tăng ≥ 0,3 mg/dL): 1; 2 đến dưới 3 lần: 2; ≥ 3 lần hoặc ≥ 4 mg/dL: 3" }
            - { cls: td, t: "Nặng lên hay hồi phục? Xu hướng qua các lần đo → đánh giá lại giai đoạn, đáp ứng" }
          thay:
            - "Tăng chậm nên eGFR ước đoán cao hơn thực tế"
            - "Người đái tháo đường dùng ức chế hệ renin-angiotensin: tăng đến 30%, không giảm thể tích, chưa hẳn là tổn thương cấp"
      - name: "BUN, urê máu"
        cells:
          y:
            - { cls: pb, t: "Trước thận hay hoại tử ống thận cấp? BUN/creatinin > 20 gợi ý trước thận; 10–15 gợi ý hoại tử ống thận" }
            - { cls: md, t: "Urê huyết nặng chưa? BUN > 100 mg/dL, rối loạn tri giác, xuất huyết tiêu hóa → xét điều trị thay thế thận" }
          thay:
            - "Xuất huyết tiêu hóa, tăng dị hóa đạm làm BUN tăng nhiều hơn creatinin"
      - name: "Tổng phân tích nước tiểu"
        cells:
          y:
            - { cls: pb, t: "Cầu thận hay mô kẽ, nhiễm khuẩn? Protein, hồng cầu → cầu thận; bạch cầu → mô kẽ, viêm đài bể thận" }
            - { cls: nn, t: "Có sắc tố niệu gây độc không? Máu dương tính nhưng không thấy hồng cầu → myoglobin, hemoglobin" }
          thay:
            - "Có thể bình thường trong HUS/TTP, tăng huyết áp ác tính"
      - name: "Soi cặn lắng"
        cells:
          y:
            - { cls: pb, t: "Trước thận, hoại tử ống thận hay cầu thận? Sạch, trụ trong → trước thận; trụ hạt nâu bùn → hoại tử ống thận; trụ hồng cầu → cầu thận, viêm mạch" }
            - { cls: nn, t: "Có bệnh thận do tinh thể không? Tinh thể urat, oxalat, thuốc → tìm ly giải bướu, ngộ độc, thuốc" }
          thay:
            - "Cặn lắng sạch còn gặp trong sau thận, tắc mạch, HUS/TTP, viêm mạch"
      - name: "Chỉ số sinh hóa niệu"
        sub: "FENa, Na niệu, thẩm thấu, tỉ trọng, FEUrea"
        cells:
          y:
            - { cls: pb, t: "Trước thận hay hoại tử ống thận cấp (thể thiểu niệu)? FENa < 1%, Na niệu < 20 mmol/L, thẩm thấu > 500 mosm/kg → trước thận; FENa > 2%, Na niệu > 40 mmol/L → hoại tử ống thận" }
            - { cls: pb, t: "Đã dùng lợi tiểu thì phân biệt thế nào? FEUrea < 35% gợi ý trước thận, > 50% gợi ý hoại tử ống thận" }
          thay:
            - "Lợi tiểu làm FENa > 1%; thuốc cản quang, ly giải cơ, nhiễm khuẩn huyết sớm có thể cho FENa < 1%"
            - "Kém tin cậy khi có bệnh thận mạn nền"
      - name: "Kali máu"
        cells:
          y:
            - { cls: md, t: "Có tăng kali đe dọa tính mạng không? Kali tăng → làm điện tâm đồ, xử trí ngay" }
            - { cls: td, t: "Kali thay đổi thế nào khi điều trị, khi đa niệu, khi dùng thuốc độc thận? Đo lặp lại → chỉnh phác đồ" }
          thay:
            - "Mức nhẹ có thể không có triệu chứng"
      - name: "Natri máu"
        cells:
          y:
            - { cls: md, t: "Có rối loạn natri nặng không? Rối loạn tri giác, co giật → xử trí khẩn" }
            - { cls: td, t: "Dịch đang bù có phù hợp không? Hạ natri khi thiểu niệu, tăng natri khi đa niệu → chỉnh lượng, loại dịch" }
          thay: "chưa nêu"
      - name: "Calci, phospho, magne"
        cells:
          y:
            - { cls: md, t: "Có biến chứng chuyển hóa không? Phospho, magne tăng, calci giảm → chỉnh chế độ ăn, thuốc" }
            - { cls: pb, t: "Cấp hay mạn? Rối loạn calci, phospho kèm PTH tăng ủng hộ bệnh thận mạn" }
          thay:
            - "Tổn thương thận cấp cũng có thể tăng phospho, hạ calci"
      - name: "Acid uric máu"
        cells:
          y:
            - { cls: nn, t: "Có bệnh thận do urat, ly giải bướu không? Acid uric tăng nhiều kèm kali, phospho tăng → hướng ly giải bướu" }
          thay:
            - "Tăng nhẹ thường gặp, không có triệu chứng"
  - title: "Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Siêu âm thận, bàng quang"
        cells:
          y:
            - { cls: lt, t: "Có loại được sau thận không? Không ứ nước, tồn lưu không tăng, không có yếu tố che lấp → loại tắc nghẽn, chuyển sang trước thận và tại thận" }
            - { cls: nn, t: "Tắc ở đâu, do gì? Ứ nước, sỏi, u; tồn lưu từ 100–150 mL → nghĩ tắc đường thoát bàng quang, giải áp" }
            - { cls: pb, t: "Cấp hay mạn? Thận teo, mất giới hạn vỏ tủy → nghĩ bệnh thận mạn" }
          thay:
            - "Có thể bỏ sót tắc nghẽn khi giảm thể tích, xơ hóa sau phúc mạc, khối u bao quanh"
      - name: "X quang bụng (KUB)"
        cells:
          y:
            - { cls: nn, t: "Có sỏi cản quang gây tắc không? → định hướng giải quyết tắc nghẽn" }
          thay: "chưa nêu"
      - name: "CT hệ niệu"
        cells:
          y:
            - { cls: nn, t: "Nguyên nhân tắc là gì? Sỏi, u chèn ép, di căn → chọn can thiệp" }
          thay:
            - "Thuốc cản quang nên tránh, chỉ dùng trong một số trường hợp"
      - name: "MRI mạch thận"
        cells:
          y:
            - { cls: nn, t: "Có hẹp động mạch thận không? → hội chẩn can thiệp mạch" }
          thay:
            - "Gadolinium có nguy cơ gây xơ hóa hệ thống do thận, hạn chế tối đa khi tổn thương nặng"
      - name: "X quang ngực"
        cells:
          y:
            - { cls: md, t: "Có phù phổi, viêm phổi không? → chỉnh dịch, xét siêu lọc, tìm ổ nhiễm*" }
          thay: "chưa nêu"
  - title: "Giải phẫu bệnh"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Sinh thiết thận"
        cells:
          y:
            - { cls: cd, t: "Bệnh tại thận nào đang gây tổn thương? Mô học viêm cầu thận, viêm mạch, viêm mô kẽ, vi mạch huyết khối → xác định chẩn đoán, chọn điều trị đặc hiệu" }
          thay:
            - "Đa số trường hợp không cần; làm sau khi loại trước thận, sau thận, độc chất, thiếu máu thận"
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Hồng cầu, phết máu"
        cells:
          y:
            - { cls: pb, t: "Có bệnh vi mạch huyết khối không? Thiếu máu, giảm tiểu cầu, mảnh vỡ hồng cầu → hướng HUS/TTP" }
            - { cls: td, t: "Có thiếu máu, xuất huyết mới không? Hemoglobin giảm dần → tìm chảy máu, tán huyết, pha loãng" }
          thay:
            - "Thiếu máu do suy thận thường xuất hiện từ tuần thứ 2"
      - name: "Bạch cầu"
        cells:
          y:
            - { cls: pb, t: "Có gợi ý viêm thận mô kẽ cấp không? Bạch cầu ái toan máu tăng sau dùng thuốc → ủng hộ, xét sinh thiết" }
            - { cls: md, t: "Có biến chứng nhiễm khuẩn không? Bạch cầu tăng kèm sốt → tìm ổ nhiễm, cấy bệnh phẩm*" }
          thay:
            - "Tăng bạch cầu ái toan chỉ có giá trị gợi ý"
      - name: "Tiểu cầu"
        cells:
          y:
            - { cls: pb, t: "Có đi cùng thiếu máu tán huyết không? Giảm tiểu cầu kèm mảnh vỡ hồng cầu → hướng HUS/TTP" }
          thay:
            - "Chảy máu còn có thể do rối loạn chức năng tiểu cầu"
  - title: "Đánh giá chức năng gan"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "AST, ALT, bilirubin, INR"
        cells:
          y:
            - { cls: nn, t: "Có bệnh gan làm nền không? Bằng chứng xơ gan → xét hội chứng gan thận cùng các nguyên nhân khác*" }
          thay:
            - "Chẩn đoán hội chứng gan thận cần đủ tiêu chuẩn ICA"
      - name: "Albumin máu"
        cells:
          y:
            - { cls: nn, t: "Có giảm thể tích tuần hoàn hiệu quả không? Albumin thấp → nghĩ xơ gan, hội chứng thận hư" }
          thay: "chưa nêu"
  - title: "Xét nghiệm"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Điện tâm đồ"
        cells:
          y:
            - { cls: md, t: "Tim đã bị ảnh hưởng chưa? Loạn nhịp, dấu tăng kali, QT dài → xử trí ngay" }
          thay: "chưa nêu"
      - name: "Khí máu, khoảng trống anion"
        cells:
          y:
            - { cls: md, t: "Toan nặng không? pH < 7,2 → xét bicarbonat" }
            - { cls: td, t: "Toan có đáp ứng không? pH, bicarbonat không cải thiện → xét điều trị thay thế thận" }
          thay: "chưa nêu"
      - name: "CPK, myoglobin, hemoglobin niệu"
        cells:
          y:
            - { cls: nn, t: "Có độc chất nội sinh không? CPK tăng kèm myoglobin niệu → ly giải cơ; hemoglobin niệu → tán huyết" }
          thay: "chưa nêu"
      - name: "LDH"
        cells:
          y:
            - { cls: pb, t: "Có tán huyết vi mạch không? LDH tăng kèm mảnh vỡ hồng cầu, giảm tiểu cầu → hướng HUS/TTP" }
          thay: "chưa nêu"
      - name: "Cấy máu, cấy nước tiểu"
        cells:
          y:
            - { cls: nn, t: "Nhiễm khuẩn có là nguyên nhân không? Cấy dương tính, bệnh cảnh phù hợp → viêm đài bể thận, nhiễm khuẩn huyết" }
          thay: "chưa nêu"
      - name: "Huyết thanh miễn dịch"
        sub: "C3, C4, ANA, anti-dsDNA, ANCA, anti-GBM, ASO"
        cells:
          y:
            - { cls: nn, t: "Bệnh cầu thận do gì, khi có trụ hồng cầu, protein niệu? Kiểu bổ thể và kháng thể → định hướng, xét ức chế miễn dịch" }
          thay:
            - "Bất thường tùy nguyên nhân; có thể vẫn cần sinh thiết thận"
      - name: "HBsAg, anti-HCV, anti-HIV, cryoglobulin"
        cells:
          y:
            - { cls: nn, t: "Bệnh cầu thận có thứ phát do virus, cryoglobulin không? → điều trị nguyên nhân*" }
          thay: "chưa nêu"
      - name: "Điện di protein máu, niệu"
        cells:
          y:
            - { cls: nn, t: "Có bệnh thận do đa u tủy không? Protein đơn dòng → hội chẩn huyết học, xét sinh thiết" }
          thay: "chưa nêu"
      - name: "Soi đáy mắt"
        cells:
          y:
            - { cls: nn, t: "Có tăng huyết áp ác tính không? Xuất huyết võng mạc, phù gai → kiểm soát huyết áp cấp" }
          thay: "chưa nêu"
      - name: "Dấu ấn sinh học"
        sub: "cystatin C, NGAL, KIM-1"
        cells:
          y:
            - { cls: pb, t: "Trước thận hay tại thận? NGAL niệu được đề xuất để phân biệt → chưa dùng làm căn cứ quyết định" }
          thay:
            - "Chưa được lượng giá để dùng thường quy"
```

#### Ghi chú

- Vai trò «Loại trừ» chỉ gán cho siêu âm trong việc loại sau thận, kèm điều kiện không có yếu tố che lấp. Các xét nghiệm khác khi bình thường chỉ làm bệnh ít khả năng hơn.
- So với bản trước, tôi bỏ vài giới hạn không có trong tài liệu, vì hướng dẫn yêu cầu cột này chỉ lấy từ tài liệu.
- File nhận bệnh cũng đã đổi: cột thứ ba của Bảng 1 nay là «Nghĩ đến» và mục «Phải sửa khi» có dạng mới. Tôi có thể cập nhật luôn phần 2 nếu bạn muốn.

## Phần 2: Nhận bệnh và theo dõi

Trước khi dùng cho ca thật, cần xóa họ tên, số hồ sơ, địa chỉ.

### A. Rà soát chẩn đoán chuyển đến

1. Có đúng tổn thương thận cấp, mức cơ bản là bao nhiêu? → Bảng 1, mục A.
2. Còn tình trạng đe dọa tính mạng không? → Bảng 1, mục B.
3. Trước, tại hay sau thận, đã loại trừ tắc nghẽn chưa? → Bảng 2, tab Vị trí.
4. Giai đoạn KDIGO và thể tích nước tiểu lúc nhận? → Bảng 2, tab KDIGO.
5. Bệnh nguyên đã đủ căn cứ chưa? → Bảng 2, tab Tại thận.
6. Còn khả năng nào chưa loại trừ? → Bảng 3.
7. Bệnh đồng mắc, yếu tố thúc đẩy đã ghi đủ chưa? → Bảng 4.

### B. Bảng 1: Rà soát bất thường

```matrix
title: "Nhận bệnh: đáp ứng, thuyên giảm, biến chứng"
note: "Mốc giờ tính từ lúc khởi phát và lúc bắt đầu điều trị. Đọc xu hướng và khám lại, không dựa vào một trị số."
cellStyle: fill
layout: { head: 92, min: 640 }
sections:
  - title: "Lâm sàng"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bt, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Sinh hiệu, nước tiểu"
        cells:
          do:
            - { t: "Huyết động ổn, nước tiểu tăng dần, cân nặng hợp với cân bằng dịch*" }
          bt:
            - { t: "Tụt huyết áp, vô niệu" }
            - { t: "Đa niệu (có thể 4–5 L/ngày) kèm mạch nhanh, hạ huyết áp tư thế" }
          bc:
            - { t: "Điều trị: giảm thể tích do bù không đủ khi đa niệu" }
            - { t: "Bệnh: sốc, nhiễm khuẩn, tắc nghẽn" }
      - name: "Triệu chứng chính"
        cells:
          do:
            - { t: "Hết buồn nôn, ăn được, tỉnh táo*" }
          bt:
            - { t: "Lơ mơ, co giật" }
            - { t: "Đau ngực, khó thở, nôn nhiều, đi tiêu phân đen" }
          bc:
            - { t: "Bệnh: hội chứng urê huyết, hạ natri máu, xuất huyết tiêu hóa" }
            - { t: "Điều trị: rối loạn natri do dịch truyền" }
      - name: "Dấu khám"
        cells:
          do:
            - { t: "Giảm phù, tĩnh mạch cổ không nổi, phổi giảm ran*" }
          bt:
            - { t: "Ran ẩm tăng, tĩnh mạch cổ nổi, tiếng cọ màng tim" }
            - { t: "Môi lưỡi khô, tĩnh mạch cổ xẹp" }
          bc:
            - { t: "Bệnh: quá tải do thiểu niệu, viêm màng ngoài tim" }
            - { t: "Điều trị: quá tải do truyền dịch, giảm thể tích do lợi tiểu hoặc siêu lọc" }
      - name: "Ống thông, dẫn lưu"
        cells:
          do:
            - { t: "Thông tiểu, dẫn lưu chảy đều; chân catheter sạch*" }
          bt:
            - { t: "Nước tiểu giảm đột ngột: kiểm tra tắc thông tiểu ngay" }
            - { t: "Sốt, đỏ hoặc chảy máu chân catheter lọc máu" }
          bc:
            - { t: "Điều trị: nhiễm khuẩn, chảy máu do catheter; tắc thông" }
      - name: "Hô hấp, cơ quan khác"
        cells:
          do:
            - { t: "SpO2 ổn, giảm nhu cầu oxy*" }
          bt:
            - { t: "Suy hô hấp, ho ra máu" }
            - { t: "Yếu cơ, dị cảm, vọp bẻ" }
            - { t: "Sốt, ho đàm, tiểu đục" }
          bc:
            - { t: "Bệnh: phù phổi, hội chứng phổi thận, rối loạn kali, calci" }
            - { t: "Điều trị: nhiễm khuẩn bệnh viện" }
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bt, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Ba dòng tế bào"
        cells:
          do:
            - { t: "Hemoglobin, tiểu cầu ổn; bạch cầu về bình thường*" }
          bt:
            - { t: "Hemoglobin giảm nhanh" }
            - { t: "Giảm tiểu cầu, bạch cầu tăng mới" }
          bc:
            - { t: "Bệnh: xuất huyết, tán huyết, nhiễm khuẩn" }
            - { t: "Điều trị: pha loãng máu, mất máu khi lọc máu*" }
  - title: "Đánh giá chức năng gan"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bt, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Men gan, bilirubin, albumin"
        sub: "khi có bệnh gan hoặc sốc"
        cells:
          do:
            - { t: "Ổn định hoặc cải thiện*" }
          bt:
            - { t: "Men gan, bilirubin tăng; albumin giảm thêm*" }
          bc:
            - { t: "Bệnh: gan thiếu máu, suy đa cơ quan*" }
            - { t: "Điều trị: độc gan do thuốc*" }
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bt, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Creatinin, BUN"
        cells:
          do:
            - { t: "Giảm dần, hướng về mức cơ bản" }
          bt:
            - { t: "BUN > 100 mg/dL hoặc creatinin > 10 mg/dL: xét lọc máu ngay" }
            - { t: "Tiếp tục tăng, hoặc giảm rồi tăng lại" }
          bc:
            - { t: "Bệnh: nguyên nhân còn tiếp diễn" }
            - { t: "Điều trị: thuốc độc thận, giảm thể tích" }
      - name: "Kali, natri"
        cells:
          do:
            - { t: "Trong giới hạn, không cần xử trí lặp lại*" }
          bt:
            - { t: "Tăng kali hoặc hạ natri nặng" }
            - { t: "Hạ kali, tăng natri khi đa niệu" }
          bc:
            - { t: "Bệnh: thiểu niệu, ly giải tế bào" }
            - { t: "Điều trị: dịch nhược trương, lợi tiểu, thuốc giữ kali" }
      - name: "Toan kiềm, calci, phospho"
        cells:
          do:
            - { t: "pH, bicarbonat cải thiện; calci, phospho ổn*" }
          bt:
            - { t: "pH < 7,2" }
            - { t: "Phospho tăng, calci giảm có triệu chứng" }
          bc:
            - { t: "Bệnh: nhiễm khuẩn huyết, toan ceton, ly giải cơ" }
            - { t: "Điều trị: kiềm chuyển hóa, quá tải dịch do bicarbonat" }
  - title: "Hình ảnh học"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bt, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Siêu âm, X quang ngực"
        cells:
          do:
            - { t: "Hết ứ nước, phổi sáng hơn*" }
          bt:
            - { t: "Phù phổi" }
            - { t: "Ứ nước còn hoặc tái phát" }
          bc:
            - { t: "Bệnh: quá tải, tắc nghẽn chưa giải quyết" }
            - { t: "Điều trị: tắc dẫn lưu, tràn khí sau đặt catheter tĩnh mạch trung tâm*" }
  - title: "Xét nghiệm"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bt, label: "Bất thường cần bắt", dot: red }
      - { id: bc, label: "Nghĩ do biến chứng", dot: amber }
    rows:
      - name: "Điện tâm đồ, cấy, nước tiểu"
        cells:
          do:
            - { t: "Nhịp ổn, cấy âm tính, cặn lắng sạch dần*" }
          bt:
            - { t: "Loạn nhịp, dấu tăng kali, QT dài" }
            - { t: "Cấy dương tính, trụ mới xuất hiện" }
          bc:
            - { t: "Bệnh: rối loạn điện giải, nhiễm khuẩn huyết" }
            - { t: "Điều trị: nhiễm khuẩn từ catheter, thông tiểu" }
```

### C. Bảng 2: Không đỡ và rà phác đồ

```matrix
title: "Không đỡ và rà phác đồ"
note: "Cần theo dõi bằng gì: xem vai trò «Theo dõi» ở Bảng 5 phần 1."
cellStyle: fill
layout: { min: 600 }
sections:
  - title: "1. Vì sao không đỡ"
    columns:
      - { id: gy, label: "Gợi ý" }
      - { id: vl, label: "Việc cần làm" }
    rows:
      - name: "Sai chẩn đoán"
        cells:
          gy:
            - { t: "Diễn tiến không hợp thể đã ghi; có trụ hồng cầu, ho ra máu" }
            - { t: "Thận teo, creatinin cao từ trước" }
          vl:
            - { t: "Mở lại Bảng 3; hội chẩn thận, xét sinh thiết" }
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          gy:
            - { t: "Còn giảm tưới máu, nhiễm khuẩn, tắc nghẽn, thuốc độc thận" }
          vl:
            - { t: "Tối ưu huyết động, kiểm soát ổ nhiễm, giải áp, ngưng thuốc" }
      - name: "Biến chứng mới"
        cells:
          gy:
            - { t: "Đang hồi phục rồi creatinin tăng lại" }
          vl:
            - { t: "Tìm giảm thể tích khi đa niệu, nhiễm khuẩn, độc chất mới" }
      - name: "Điều trị chưa đủ"
        cells:
          gy:
            - { t: "Còn quá tải, toan, tăng kali dù đã điều trị nội" }
          vl:
            - { t: "Xét điều trị thay thế thận (AEIOU)" }
  - title: "2. Rà phác đồ"
    columns:
      - { id: kt, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          kt:
            - { t: "Nguồn mất dịch, ổ nhiễm, tắc nghẽn, độc chất" }
          sua:
            - { t: "Còn tác nhân → ngưng hoặc giải quyết ngay" }
      - name: "Thuốc chính"
        sub: "theo biến chứng"
        cells:
          kt:
            - { t: "Kali: calci gluconat hoặc clorid 1 g; insulin thường 10 đơn vị với 50 mL dextrose 50%; đồng vận beta, lợi tiểu quai" }
            - { t: "Toan: bicarbonat khi pH < 7,2, đích bicarbonat > 15 mmol/L" }
          sua:
            - { t: "Kali còn cao → lặp đánh giá, xét lọc máu" }
            - { t: "Hạ đường huyết sau insulin → bù glucose, theo dõi đường huyết*" }
            - { t: "Quá tải do bicarbonat → ngưng, xét lọc máu" }
      - name: "Dịch, hỗ trợ cơ quan"
        cells:
          kt:
            - { t: "Loại dịch theo dịch đã mất; cân bằng xuất nhập; vận mạch" }
          sua:
            - { t: "Quá tải → hạn chế muối nước, lợi tiểu, siêu lọc" }
            - { t: "Đa niệu, thiếu dịch → tăng bù dịch, điện giải" }
            - { t: "Hạ natri → hạn chế nước, dịch nhược trương" }
      - name: "Thuốc nền, tương tác"
        cells:
          kt:
            - { t: "NSAIDs, ức chế men chuyển, chẹn thụ thể, aminoglycosid, lợi tiểu giữ kali, thuốc chứa magne" }
            - { t: "Liều và khoảng cách liều theo chức năng thận" }
          sua:
            - { t: "Còn thuốc độc thận → ngưng hoặc thay" }
            - { t: "Chức năng thận đổi → chỉnh liều lại; không chỉ dựa eGFR" }
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          kt:
            - { t: "Thông tiểu, giải áp, catheter lọc máu, sinh thiết" }
          sua:
            - { t: "Catheter nghi nhiễm → đánh giá rút, cấy*" }
            - { t: "Không còn chỉ định → rút sớm*" }
      - name: "Mốc, người quyết định"
        cells:
          kt:
            - { t: "Giờ đánh giá lại, ngưỡng gọi, bác sĩ phụ trách*" }
            - { t: "Dinh dưỡng 20–30 kcal/kg/ngày, đủ đạm" }
          sua:
            - { t: "Không đạt mục tiêu ở mốc hẹn → báo bác sĩ điều trị, hội chẩn thận*" }
```

### Ghi chú

**Nguồn:** sách Chẩn đoán, Bài 17; sách Điều trị, Bài 22 và phần tổn thương thận cấp ở người đái tháo đường.

**Nguồn không thống nhất:**

- Hoại tử ống thận cấp: Bảng 17.3 ghi FENa > 1%, Bảng 17.4 và 22.4 ghi > 2%. Tôi dùng > 2% để phân biệt, còn 1–2% coi là vùng không phân định*.
- Áp lực thẩm thấu niệu trong hoại tử ống thận: khoảng 300 (Bài 17) hoặc < 350 (Bài 22).
- Bảng 22.5 gợi ý dung dịch keo, trong khi chỗ khác trong sách Điều trị cảnh báo dextran, gelatin tăng nguy cơ tổn thương thận cấp. Tôi không đưa dung dịch keo vào bảng.

**Cần kiểm chứng:**

- Các ý có dấu `*`, nhất là cột «Đang đỡ» vì tài liệu không nêu tiêu chuẩn đáp ứng.
- Calci clorid và calci gluconat cùng 1 g không tương đương: clorid chứa calci nguyên tố khoảng gấp 3*.
- Bảng 22.5 khuyên acetylcystein dự phòng bệnh thận do cản quang. Nghiên cứu mới hơn không thấy lợi ích*.
