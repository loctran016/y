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