## Tiếp cận

```matrix
title: "Âm thổi ở tim: phân thể và tiêu chuẩn chẩn đoán"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
tabs:
  - label: "Cơ năng hay thực thể"
    sub: "chỉ định siêu âm tim"
    default: true
    caption: "Định hướng theo thì, hình dạng, cường độ, hướng lan và triệu chứng đi kèm. Siêu âm tim xác định tổn thương, nguyên nhân, độ nặng và biến chứng."
    columns:
      - { id: co-nang, label: "Nghĩ cơ năng", dot: blue }
      - { id: thuc-the, label: "Cần siêu âm tim", sub: "nghĩ thực thể", dot: amber, highlight: true }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          co-nang:
            - { k: LS, t: "Không có triệu chứng cơ năng và thực thể khác của bệnh tim" }
          thuc-the:
            - { k: LS, t: "Khó thở, đau ngực, ngất, ho ra máu, mệt, phù" }
            - { k: LS, t: "Có thể không triệu chứng trong thời gian dài" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          co-nang: []
          thuc-the:
            - { k: LS, t: "Âm thổi mới kèm đau ngực hoặc suy tim cấp (TCVĐ)" }
            - { k: LS, t: "Đã có triệu chứng cơ năng: có thể diễn tiến nhanh đến tử vong" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          co-nang:
            - { k: LS, t: "Giữa tâm thu, cường độ ≤ 2/6 (Freeman Levine)" }
            - { k: LS, t: "Không lan xa" }
          thuc-the:
            - { k: LS, t: "Tâm trương hoặc liên tục" }
            - { k: LS, t: "Toàn tâm thu, cuối tâm thu hoặc cường độ ≥ 3/6*" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          co-nang:
            - { k: CLS, t: "Điện tâm đồ và X quang ngực bình thường" }
          thuc-the:
            - { k: CLS, t: "Siêu âm tim" }
            - { k: CLS, t: "Điện tâm đồ, X quang ngực: tìm lớn buồng tim, rối loạn nhịp" }
      - name: "Tiêu chuẩn chẩn đoán"
        group: "Chẩn đoán xác định"
        cells:
          co-nang:
            - { t: "Cần đủ tất cả: ≤ 2/6, giữa tâm thu, không lan xa, không biểu hiện lâm sàng" }
            - { t: "Điện tâm đồ, X quang ngực bình thường: không cần làm thêm" }
          thuc-the:
            - { t: "Chỉ cần một: tâm trương, liên tục, toàn hoặc cuối tâm thu, ≥ 3/6*" }
            - { t: "Hoặc giữa tâm thu ≤ 2/6 nhưng có triệu chứng, điện tâm đồ hay X quang bất thường" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          co-nang:
            - { t: "Tăng cung lượng tim: thiếu máu, sốt, thai kỳ, cường giáp*" }
            - { t: "[bổ sung từ Bệnh học]" }
          thuc-the:
            - { t: "Bệnh van tim: hậu thấp, thoái hóa, bẩm sinh" }
            - { t: "Tổn thương vách tim, bẩm sinh hoặc mắc phải [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          co-nang:
            - { t: "Âm nhỏ không loại trừ bệnh van nặng khi cung lượng tim thấp*" }
          thuc-the:
            - { t: "Tổn thương đa van hoặc một van đa tổn thương: khó xác định" }
            - { t: "Nhịp tim nhanh làm khó định thì âm thổi*" }

  - label: "Âm thổi tâm thu"
    sub: "3 tổn thương van"
    caption: "Siêu âm tim là tiêu chuẩn xác định chung. Khó thở, mệt không giúp phân biệt. Block nhĩ thất hay gặp ở bệnh van động mạch chủ. Biến chứng cần tìm: suy tim, tăng áp động mạch phổi, viêm nội tâm mạc, rung nhĩ, tổn thương gan, thuyên tắc."
    columns:
      - { id: ho-hai-la, label: "Hở van hai lá", dot: amber }
      - { id: hep-chu, label: "Hẹp van động mạch chủ", dot: red }
      - { id: ho-ba-la, label: "Hở van ba lá", sub: "cơ năng", dot: blue }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          ho-hai-la:
            - { k: LS, t: "Đau ngực hiếm, trừ khi kèm bệnh mạch vành" }
          hep-chu:
            - { k: LS, t: "Ngất khi hoặc sau gắng sức" }
            - { k: LS, t: "Đau ngực, khó thở khi gắng sức" }
          ho-ba-la:
            - { k: LS, t: "Suy tim phải: phù hai chân, tăng về chiều" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          ho-hai-la:
            - { k: LS, t: "Âm thổi mới sau nhồi máu cơ tim: hở van cấp (Bài 4)" }
            - { k: LS, t: "Âm thổi đầu tâm thu: hở cấp do viêm nội tâm mạc" }
          hep-chu:
            - { k: LS, t: "Ngất, đau ngực, khó thở gắng sức: nghĩ hẹp nặng" }
          ho-ba-la:
            - { k: LS, t: "Tĩnh mạch cảnh nổi, gan to, báng bụng" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          ho-hai-la:
            - { k: LS, t: "Mỏm; toàn tâm thu, dạng tràn, âm cao; lan nách" }
            - { k: LS, t: "Rung miêu tâm thu ở mỏm" }
          hep-chu:
            - { k: LS, t: "Liên sườn 2 phải; phụt giữa tâm thu hình trám, âm thô; lan hai động mạch cảnh" }
            - { k: LS, t: "Rung miêu tâm thu liên sườn 2 phải, 3 trái" }
          ho-ba-la:
            - { k: LS, t: "Trong mỏm, liên sườn 4–5 trái; dạng tràn; lan thượng vị" }
            - { k: LS, t: "Harzer, dấu nảy trước ngực khi thất phải dày" }
      - name: "Tiêu chuẩn chẩn đoán"
        group: "Chẩn đoán xác định"
        cells:
          ho-hai-la:
            - { k: LS, t: "Không to hơn khi hít vào" }
            - { k: LS, t: "Cường độ thường ≥ 3/6" }
          hep-chu:
            - { k: LS, t: "Không to hơn khi hít vào" }
          ho-ba-la:
            - { k: LS, t: "To hơn khi hít vào, giảm khi thở ra (Carvallo)" }
      - name: "Phân độ"
        group: "Chẩn đoán xác định"
        cells:
          ho-hai-la:
            - { k: LS, t: "Nặng: toàn tâm thu ≥ 4/6, T1 mờ hoặc mất, T3, rung tâm trương ngắn" }
            - { k: CLS, t: "Nặng (nguyên phát): EROA ≥ 0,40 cm², thể tích hở ≥ 60 mL/nhát*" }
          hep-chu:
            - { k: LS, t: "Nặng: âm thổi dài, mạnh, đạt đỉnh muộn; triệu chứng gắng sức" }
            - { k: CLS, t: "Nặng (chênh áp cao): Vmax ≥ 4,0 m/s, chênh áp trung bình ≥ 40 mmHg, diện tích van ≤ 1,0 cm²*" }
          ho-ba-la: "chưa nêu"
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          ho-hai-la:
            - { t: "Sa van, rối loạn cơ nhú, đứt thừng gân, viêm nội tâm mạc" }
            - { t: "Hậu thấp, thoái hóa, thứ phát do giãn thất trái [bổ sung từ Bệnh học]" }
          hep-chu:
            - { t: "Thoái hóa (người lớn tuổi), bẩm sinh, thấp tim" }
            - { t: "Không kèm bệnh van hai lá: thường bẩm sinh hoặc thoái hóa [bổ sung từ Bệnh học]" }
          ho-ba-la:
            - { t: "Thứ phát do thất phải lớn" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          ho-hai-la:
            - { t: "Hở cấp nặng hoặc suy thất trái: âm thổi giảm cuối tâm thu" }
            - { t: "Sa van: âm thổi cuối tâm thu, thường kèm click giữa tâm thu" }
          hep-chu:
            - { t: "Âm thổi truyền xuống mỏm, nhầm với hở hai lá (Gallavardin)*" }
            - { t: "Bệnh cơ tim phì đại: âm thổi tâm thu bờ trái xương ức, tăng khi Valsalva (TCVĐ)" }
          ho-ba-la:
            - { t: "Trùng vùng liên sườn 3–4 trái với hở hai lá, hẹp chủ" }
            - { t: "Thông liên thất sau nhồi máu: âm thổi tâm thu thô (TCVĐ)" }

  - label: "Âm thổi tâm trương"
    sub: "2 tổn thương van"
    caption: "Mọi âm thổi tâm trương đều cần siêu âm tim. Khó thở, mệt không giúp phân biệt."
    columns:
      - { id: hep-hai-la, label: "Hẹp van hai lá", dot: amber }
      - { id: ho-chu, label: "Hở van động mạch chủ", dot: amber }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          hep-hai-la:
            - { k: LS, t: "Ho ra máu" }
            - { k: LS, t: "Phù hai chân do suy tim phải" }
          ho-chu: "chưa nêu"
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          hep-hai-la:
            - { k: LS, t: "Phù phổi cấp, khạc đàm bọt hồng" }
            - { k: LS, t: "Thuyên tắc hệ thống: yếu nửa người, thiểu niệu, đau bụng" }
          ho-chu:
            - { k: LS, t: "Đau ngực cấp dữ dội: bóc tách động mạch chủ lên (TCVĐ)" }
            - { k: LS, t: "Âm thổi mới kèm sốt: viêm nội tâm mạc*" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          hep-hai-la:
            - { k: LS, t: "Mỏm; rù trầm (nghe bằng chuông), nhấn tiền tâm thu" }
            - { k: LS, t: "T1 đanh, clac mở van, rung miêu tâm trương" }
          ho-chu:
            - { k: LS, t: "Liên sườn 3 trái; giảm dần, âm cao, ngay sau A2 (nghe bằng màng, cúi ra trước)" }
            - { k: LS, t: "Khi nặng: mỏm lệch, mạch Corrigan và dấu ngoại biên" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          hep-hai-la:
            - { k: CLS, t: "Điện tâm đồ: lớn nhĩ trái, không phì đại thất trái" }
            - { k: CLS, t: "Rung nhĩ thường gặp" }
          ho-chu:
            - { k: CLS, t: "Điện tâm đồ: có thể block nhĩ thất" }
            - { k: CLS, t: "Điện tâm đồ, X quang ngực: dày, giãn thất trái*" }
      - name: "Tiêu chuẩn chẩn đoán"
        group: "Chẩn đoán xác định"
        cells:
          hep-hai-la:
            - { t: "Đơn thuần: không dày, giãn thất trái, không T3, T4 thất trái" }
          ho-chu:
            - { t: "Khi nặng: huyết áp tâm thu tăng, tâm trương giảm nhiều" }
            - { t: "Dấu Hill: huyết áp tâm thu chân cao hơn tay > 60 mmHg" }
      - name: "Phân độ"
        group: "Chẩn đoán xác định"
        cells:
          hep-hai-la:
            - { k: LS, t: "Khít: rù tâm trương kéo dài, T1 mờ, T1 tách đôi đảo ngược" }
            - { k: CLS, t: "Nặng: diện tích mở van ≤ 1,5 cm²; rất nặng ≤ 1,0 cm²*" }
          ho-chu:
            - { k: LS, t: "Nặng: âm thổi toàn tâm trương, hiệu áp rộng" }
            - { k: CLS, t: "Nặng: EROA ≥ 0,30 cm², thể tích hở ≥ 60 mL/nhát*" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          hep-hai-la:
            - { t: "Chủ yếu hậu thấp" }
            - { t: "[bổ sung từ Bệnh học]" }
          ho-chu:
            - { t: "Bẩm sinh, thấp tim, thoái hóa" }
            - { t: "Bóc tách động mạch chủ, viêm nội tâm mạc, hội chứng Marfan [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          hep-hai-la:
            - { t: "Rung nhĩ làm mất thành phần tiền tâm thu*" }
            - { t: "Van dày, vôi hóa, kém di động: T1 giảm cường độ" }
          ho-chu:
            - { t: "Rù tâm trương ở mỏm (Austin Flint), nhầm với hẹp hai lá*" }
            - { t: "Hở van động mạch phổi cũng thổi tâm trương liên sườn 3 trái" }
```

### Ghi chú

**1. Nguồn đối chiếu**

- Tiếp cận chẩn đoán bệnh Nội khoa: Bài 1 (chính), Bài 3 và Bài 4. Các ý ghi «TCVĐ» lấy từ Bài 1 và Bài 2 của giáo trình kia.
- Ngưỡng siêu âm không có trong Bài 1, lấy từ khuyến cáo ACC/AHA 2020 (qua bản tóm lược). Hẹp chủ chênh áp cao: Vmax từ 4,0 m/s, chênh áp trung bình từ 40 mmHg, diện tích van không quá 1,0 cm².
- Ngưỡng hở chủ, hẹp hai lá và hở hai lá theo bảng phân giai đoạn bệnh van tim ở người lớn. Tôi chưa đối chiếu với khuyến cáo ESC.

**2. Điểm cần đối chiếu trong tài liệu**

- Sơ đồ 1.1 xếp độ II vào cả hai nhánh. Bảng chọn ≥ 3/6 cho khớp mục 6.1; một tài liệu ngoài cũng chỉ định siêu âm khi âm thổi lớn hơn độ 2.
- Mục 6.1 không nói cần đủ hay chỉ một tiêu chuẩn để nghĩ cơ năng; bảng hiểu là đủ tất cả. Mục 6.4 cũng không nói cần mấy dấu hiệu để gọi là nặng.
- Mục 6.4 ghi «T1 mờ» trong hẹp hai lá khít, trong khi mục 4.3 ghi T1 đanh. T1 mờ chủ yếu do van dày, vôi hóa.
- TCVĐ Bài 2 mô tả âm thổi bệnh cơ tim phì đại là toàn tâm thu, còn kinh điển là dạng phụt*.
- Bài 1 viết cả «Corvallo» và «Carvallo»; tên đúng là Carvallo.

**3. Danh mục cần kiểm chứng**

- Tab cơ năng/thực thể: ngưỡng ≥ 3/6, bệnh nguyên cơ năng, yếu tố gây nhiễu.
- Tab tâm thu: ngưỡng siêu âm, hiện tượng Gallavardin.
- Tab tâm trương: viêm nội tâm mạc, dày giãn thất trái, ngưỡng siêu âm, rung nhĩ, Austin Flint.
- Hẹp chủ lưu lượng thấp, chênh áp thấp vẫn có thể là hẹp nặng dù không đạt ngưỡng Vmax trong bảng.

**4. Thể không lập cột:** hẹp và hở van động mạch phổi, thông liên nhĩ, thông liên thất, còn ống động mạch, bệnh cơ tim phì đại, âm thổi Carey Coombs. Sa van hai lá được gộp vào hở hai lá.

## Van tim - thêm Cheatsheet

Dưới đây là đủ bộ bốn bảng theo trình tự khám. Bảng 2 đã được cập nhật theo tài liệu bạn gửi, ghi tắt là **(CS)**. Tài liệu này có vài chỗ cần sửa trước khi học thuộc (xem mục 2 ở phần Ghi chú).

#### Bảng 1. Xác định và mức độ khẩn

```matrix
title: "Âm thổi ở tim: xác định và mức độ khẩn"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
sections:
  - title: "A. Xác định âm thổi và phân biệt ban đầu"
    columns:
      - { id: nhan-dien, label: "Cách nhận diện" }
      - { id: huong, label: "Định hướng tiếp theo" }
    rows:
      - name: "Âm thổi tim"
        cells:
          nhan-dien:
            - { k: LS, t: "Định thì theo T1 (trước mạch cảnh nảy) và T2 (CS)" }
            - { k: LS, t: "Mô tả: vị trí, thì, cường độ, hình dạng, âm sắc, hướng lan, tư thế và hô hấp (CS)" }
          huong:
            - { t: "Phân biệt cơ năng với thực thể" }
      - name: "Dấu hiệu giá trị cao"
        cells:
          nhan-dien:
            - { k: LS, t: "Rung miêu: cường độ từ 4/6 (CS)" }
            - { k: LS, t: "Âm thổi tâm trương hoặc liên tục" }
          huong:
            - { k: CLS, t: "Siêu âm tim" }
      - name: "Tiếng cọ màng ngoài tim"
        cells:
          nhan-dien:
            - { k: LS, t: "Gặp trong viêm màng ngoài tim khi chưa có tràn dịch (TCVĐ)" }
          huong:
            - { k: CLS, t: "Điện tâm đồ: ST chênh lên lan tỏa, PR chênh xuống (TCVĐ)" }
      - name: "Tiếng tim thêm"
        cells:
          nhan-dien:
            - { k: LS, t: "Tiếng ngắn: T3, T4, clac mở van, click" }
            - { k: LS, t: "T2 tách đôi" }
          huong:
            - { t: "Tìm suy tim, tăng áp động mạch phổi, bệnh van kèm theo" }
      - name: "Tiếng thổi ngoài tim"
        cells:
          nhan-dien:
            - { k: LS, t: "Âm thổi động mạch cảnh, động mạch thận" }
            - { k: LS, t: "Tiếng thổi tĩnh mạch cổ, mất khi đè tĩnh mạch hoặc nằm*" }
          huong:
            - { t: "Âm lan lên cổ: phân biệt với hẹp van động mạch chủ" }

  - title: "B. Tình huống đe dọa tính mạng"
    columns:
      - { id: nhan-dien, label: "Nhận diện" }
      - { id: lam-ngay, label: "Làm ngay" }
      - { id: luu-y, label: "Lưu ý" }
    rows:
      - name: "Hở van hai lá cấp"
        dot: red
        cells:
          nhan-dien:
            - { k: LS, t: "Phù phổi cấp đột ngột, tụt huyết áp" }
            - { k: LS, t: "Âm thổi tâm thu mới, có thể ngắn" }
          lam-ngay:
            - { k: CLS, t: "Điện tâm đồ, troponin" }
            - { k: CLS, t: "Siêu âm tim khẩn" }
          luu-y:
            - { t: "Âm nhỏ không có nghĩa là hở nhẹ" }
      - name: "Thủng vách liên thất"
        dot: red
        cells:
          nhan-dien:
            - { k: LS, t: "Âm thổi tâm thu thô mới sau nhồi máu cơ tim (TCVĐ)" }
          lam-ngay:
            - { k: CLS, t: "Siêu âm Doppler tim khẩn (Bài 4)" }
          luu-y:
            - { t: "Cần siêu âm để phân biệt với hở hai lá cấp" }
      - name: "Bóc tách động mạch chủ lên"
        dot: red
        cells:
          nhan-dien:
            - { k: LS, t: "Đau ngực dữ dội như xé, lan sau lưng (TCVĐ)" }
            - { k: LS, t: "Âm thổi tâm trương mới, mất mạch (TCVĐ)" }
          lam-ngay:
            - { k: CLS, t: "X quang: trung thất giãn rộng (TCVĐ)" }
            - { k: CLS, t: "Chụp cắt lớp vi tính (TCVĐ)" }
          luu-y:
            - { t: "Loại trừ trước khi dùng kháng đông, tiêu sợi huyết*" }
      - name: "Viêm nội tâm mạc nhiễm khuẩn"
        dot: red
        cells:
          nhan-dien:
            - { k: LS, t: "Sốt kèm âm thổi mới hoặc đổi tính chất" }
            - { k: LS, t: "Nốt Osler, xuất huyết dưới móng, thuyên tắc" }
          lam-ngay:
            - { k: CLS, t: "Cấy máu trước khi dùng kháng sinh*" }
            - { k: CLS, t: "Siêu âm tim; tiêu chuẩn Duke cải biên" }
          luu-y:
            - { t: "Ít gặp ở hẹp hai lá đơn thuần" }
      - name: "Hẹp chủ nặng có triệu chứng"
        dot: red
        cells:
          nhan-dien:
            - { k: LS, t: "Ngất, đau ngực, suy tim" }
            - { k: LS, t: "Âm thổi phụt lan cổ, mạch tăng chậm (CS)" }
          lam-ngay:
            - { k: CLS, t: "Điện tâm đồ" }
            - { k: CLS, t: "Siêu âm tim" }
          luu-y:
            - { t: "Chống chỉ định tuyệt đối điện tâm đồ gắng sức (Bài 5)" }
      - name: "Hẹp hai lá mất bù"
        dot: red
        cells:
          nhan-dien:
            - { k: LS, t: "Phù phổi cấp, ho ra máu" }
            - { k: LS, t: "Loạn nhịp hoàn toàn, tần số nhanh" }
          lam-ngay:
            - { k: CLS, t: "Điện tâm đồ, X quang ngực" }
            - { k: CLS, t: "Siêu âm tim: tìm huyết khối nhĩ trái" }
          luu-y:
            - { t: "Tìm yếu tố thúc đẩy: thai, sốt, viêm phổi, gắng sức" }

  - title: "C. Các trục phân loại"
    columns:
      - { id: nhom, label: "Các nhóm" }
      - { id: can-cu, label: "Căn cứ" }
    rows:
      - name: "Thì"
        cells:
          nhom:
            - { t: "Tâm thu, tâm trương, liên tục" }
          can-cu:
            - { k: LS, t: "T1, T2 đối chiếu mạch cảnh" }
      - name: "Ý nghĩa"
        cells:
          nhom:
            - { t: "Cơ năng, thực thể" }
          can-cu:
            - { t: "Đặc điểm âm thổi và biểu hiện đi kèm" }
      - name: "Bên tim"
        cells:
          nhom:
            - { t: "Tim trái, tim phải" }
          can-cu:
            - { k: LS, t: "Nghiệm pháp Carvallo" }
      - name: "Cơ chế"
        cells:
          nhom:
            - { t: "Hẹp, hở, luồng thông" }
          can-cu:
            - { k: CLS, t: "Siêu âm Doppler tim" }
      - name: "Diễn tiến"
        cells:
          nhom:
            - { t: "Cấp, mạn" }
          can-cu:
            - { t: "Thời điểm xuất hiện âm thổi và triệu chứng" }
      - name: "Độ nặng"
        cells:
          nhom:
            - { t: "Nhẹ, vừa, nặng" }
          can-cu:
            - { k: CLS, t: "Thông số siêu âm tim" }
```

#### Bảng 2. Phân thể và tiêu chuẩn chẩn đoán

```matrix
title: "Âm thổi ở tim: phân thể và tiêu chuẩn chẩn đoán"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
tabs:
  - label: "Cơ năng hay thực thể"
    sub: "chỉ định siêu âm tim"
    default: true
    caption: "Siêu âm tim xác định tổn thương, nguyên nhân, độ nặng và biến chứng. (CS) là cheat sheet tham khảo thêm."
    columns:
      - { id: co-nang, label: "Nghĩ cơ năng", dot: blue }
      - { id: thuc-the, label: "Cần siêu âm tim", sub: "nghĩ thực thể", dot: amber, highlight: true }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          co-nang:
            - { k: LS, t: "Không có triệu chứng cơ năng và thực thể khác của bệnh tim" }
          thuc-the:
            - { k: LS, t: "Khó thở, đau ngực, ngất, ho ra máu, mệt, phù" }
            - { k: LS, t: "Có thể không triệu chứng trong thời gian dài" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          co-nang: []
          thuc-the:
            - { k: LS, t: "Âm thổi mới kèm đau ngực, sốt hoặc suy tim cấp" }
            - { k: LS, t: "Đã có triệu chứng cơ năng: có thể diễn tiến nhanh đến tử vong" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          co-nang:
            - { k: LS, t: "Giữa tâm thu, cường độ ≤ 2/6 (Freeman Levine)" }
            - { k: LS, t: "Không lan xa" }
          thuc-the:
            - { k: LS, t: "Tâm trương hoặc liên tục" }
            - { k: LS, t: "Toàn tâm thu, cuối tâm thu hoặc cường độ ≥ 3/6" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          co-nang:
            - { k: CLS, t: "Điện tâm đồ và X quang ngực bình thường" }
          thuc-the:
            - { k: CLS, t: "Siêu âm tim" }
            - { k: CLS, t: "Điện tâm đồ, X quang ngực: tìm lớn buồng tim, rối loạn nhịp" }
      - name: "Tiêu chuẩn chẩn đoán"
        group: "Chẩn đoán xác định"
        cells:
          co-nang:
            - { t: "Cần đủ tất cả: ≤ 2/6, giữa tâm thu, không lan xa, không biểu hiện lâm sàng" }
            - { t: "Điện tâm đồ, X quang ngực bình thường: không cần làm thêm" }
          thuc-the:
            - { t: "Chỉ cần một: tâm trương, liên tục, toàn hoặc cuối tâm thu, ≥ 3/6" }
            - { t: "Hoặc giữa tâm thu ≤ 2/6 nhưng có triệu chứng, điện tâm đồ hay X quang bất thường" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          co-nang:
            - { t: "Tăng cung lượng tim: thiếu máu, sốt, thai kỳ, cường giáp*" }
            - { t: "[bổ sung từ Bệnh học]" }
          thuc-the:
            - { t: "Bệnh van tim: hậu thấp, thoái hóa, bẩm sinh" }
            - { t: "Tổn thương vách tim, bẩm sinh hoặc mắc phải [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          co-nang:
            - { t: "Âm nhỏ không loại trừ bệnh van nặng khi cung lượng tim thấp*" }
            - { t: "Âm liên tục lành tính: tiếng thổi tĩnh mạch, tuyến vú khi mang thai*" }
          thuc-the:
            - { t: "Tổn thương đa van hoặc một van đa tổn thương: khó xác định" }
            - { t: "Nhịp tim nhanh làm khó định thì âm thổi*" }

  - label: "Âm thổi tâm thu"
    sub: "3 tổn thương van"
    caption: "Siêu âm tim là tiêu chuẩn xác định chung. Block nhĩ thất hay gặp ở bệnh van động mạch chủ."
    columns:
      - { id: ho-hai-la, label: "Hở van hai lá", dot: amber }
      - { id: hep-chu, label: "Hẹp van động mạch chủ", dot: red }
      - { id: ho-ba-la, label: "Hở van ba lá", sub: "cơ năng", dot: blue }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          ho-hai-la:
            - { k: LS, t: "Mệt, khó thở gắng sức, khi nằm, kịch phát về đêm (CS)" }
            - { k: LS, t: "Đau ngực hiếm, trừ khi kèm bệnh mạch vành" }
          hep-chu:
            - { k: LS, t: "Đau ngực, ngất, khó thở khi gắng sức" }
            - { k: LS, t: "Thường không triệu chứng trong thời gian dài (CS)" }
          ho-ba-la:
            - { k: LS, t: "Suy tim phải: phù hai chân, tăng về chiều" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          ho-hai-la:
            - { k: LS, t: "Âm thổi mới sau nhồi máu cơ tim: hở van cấp (Bài 4)" }
            - { k: LS, t: "Âm thổi đầu tâm thu: hở cấp do viêm nội tâm mạc" }
          hep-chu:
            - { k: LS, t: "Ngất, đau ngực, khó thở gắng sức: nghĩ hẹp nặng" }
          ho-ba-la:
            - { k: LS, t: "Tĩnh mạch cảnh nổi, gan to, báng bụng" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          ho-hai-la:
            - { k: LS, t: "Mỏm; toàn tâm thu, dạng tràn, âm cao; lan nách" }
            - { k: LS, t: "Rung miêu tâm thu ở mỏm" }
          hep-chu:
            - { k: LS, t: "Liên sườn 2 phải; phụt giữa tâm thu hình trám, âm thô; lan hai động mạch cảnh" }
            - { k: LS, t: "Mạch tăng chậm, nhỏ, kéo dài (CS)" }
          ho-ba-la:
            - { k: LS, t: "Trong mỏm, liên sườn 4–5 trái; dạng tràn; lan thượng vị" }
            - { k: LS, t: "Sóng v lớn ở tĩnh mạch cảnh, gan đập theo mạch (Bài 3)" }
      - name: "Tiêu chuẩn chẩn đoán"
        group: "Chẩn đoán xác định"
        cells:
          ho-hai-la:
            - { k: LS, t: "Không to hơn khi hít vào" }
            - { k: LS, t: "Cường độ thường ≥ 3/6" }
          hep-chu:
            - { k: LS, t: "Không to hơn khi hít vào" }
          ho-ba-la:
            - { k: LS, t: "To hơn khi hít vào, giảm khi thở ra (Carvallo)" }
      - name: "Phân độ"
        group: "Chẩn đoán xác định"
        cells:
          ho-hai-la:
            - { k: LS, t: "Nặng: toàn tâm thu ≥ 4/6, T1 mờ hoặc mất, T3, rung tâm trương ngắn" }
            - { k: CLS, t: "Nặng (nguyên phát): EROA ≥ 0,40 cm², thể tích hở ≥ 60 mL/nhát*" }
          hep-chu:
            - { k: LS, t: "Nặng: âm thổi dài, mạnh, đạt đỉnh muộn; triệu chứng gắng sức" }
            - { k: CLS, t: "Nặng (chênh áp cao): Vmax ≥ 4,0 m/s, chênh áp trung bình ≥ 40 mmHg, diện tích van ≤ 1,0 cm²" }
          ho-ba-la: "chưa nêu"
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          ho-hai-la:
            - { t: "Sa van, đứt thừng gân, tổn thương cơ nhú do thiếu máu, viêm nội tâm mạc" }
            - { t: "Hậu thấp, vôi hóa, giãn thất trái, lupus, Marfan [bổ sung từ Bệnh học]" }
          hep-chu:
            - { t: "Vôi hóa thoái hóa, van một lá hoặc hai lá bẩm sinh, thấp tim" }
            - { t: "Không kèm bệnh van hai lá: thường bẩm sinh hoặc thoái hóa [bổ sung từ Bệnh học]" }
          ho-ba-la:
            - { t: "Thứ phát do thất phải lớn" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          ho-hai-la:
            - { t: "Hở cấp nặng hoặc suy thất trái: âm thổi giảm cuối tâm thu" }
            - { t: "Sa van: âm thổi cuối tâm thu, thường kèm click giữa tâm thu" }
          hep-chu:
            - { t: "Âm thổi truyền xuống mỏm, nhầm với hở hai lá (Gallavardin)*" }
            - { t: "Bệnh cơ tim phì đại: âm thổi tâm thu bờ trái xương ức, tăng khi Valsalva (TCVĐ)" }
          ho-ba-la:
            - { t: "Trùng vùng liên sườn 3–4 trái với hở hai lá, hẹp chủ" }
            - { t: "Thông liên thất sau nhồi máu: âm thổi tâm thu thô (TCVĐ)" }

  - label: "Âm thổi tâm trương"
    sub: "2 tổn thương van"
    caption: "Mọi âm thổi tâm trương đều cần siêu âm tim. Khó thở, mệt không giúp phân biệt."
    columns:
      - { id: hep-hai-la, label: "Hẹp van hai lá", dot: amber }
      - { id: ho-chu, label: "Hở van động mạch chủ", dot: amber }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          hep-hai-la:
            - { k: LS, t: "Khó thở khi gắng sức, khi nằm; ho ra máu (CS)" }
            - { k: LS, t: "Hồi hộp, biểu hiện tắc mạch (CS)" }
          ho-chu: "chưa nêu"
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          hep-hai-la:
            - { k: LS, t: "Phù phổi cấp, khạc đàm bọt hồng" }
            - { k: LS, t: "Thuyên tắc hệ thống: yếu nửa người, thiểu niệu, đau bụng" }
          ho-chu:
            - { k: LS, t: "Đau ngực cấp dữ dội: bóc tách động mạch chủ lên (TCVĐ)" }
            - { k: LS, t: "Âm thổi mới kèm sốt: viêm nội tâm mạc" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          hep-hai-la:
            - { k: LS, t: "Mỏm; rù trầm (nghe bằng chuông), nhấn tiền tâm thu" }
            - { k: LS, t: "T1 đanh, clac mở van, rung miêu tâm trương" }
          ho-chu:
            - { k: LS, t: "Liên sườn 3 trái; giảm dần, âm cao, ngay sau A2 (nghe bằng màng, cúi ra trước)" }
            - { k: LS, t: "Khi nặng: mỏm lệch, mạch Corrigan và dấu ngoại biên" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          hep-hai-la:
            - { k: CLS, t: "Điện tâm đồ: lớn nhĩ trái, không phì đại thất trái" }
            - { k: CLS, t: "Rung nhĩ thường gặp" }
          ho-chu:
            - { k: CLS, t: "Điện tâm đồ: có thể block nhĩ thất" }
            - { k: CLS, t: "Điện tâm đồ, X quang ngực: dày, giãn thất trái*" }
      - name: "Tiêu chuẩn chẩn đoán"
        group: "Chẩn đoán xác định"
        cells:
          hep-hai-la:
            - { t: "Đơn thuần: không dày, giãn thất trái, không T3, T4 thất trái" }
          ho-chu:
            - { t: "Khi nặng: huyết áp tâm thu tăng, tâm trương giảm nhiều" }
            - { t: "Dấu Hill: huyết áp tâm thu chân cao hơn tay > 60 mmHg" }
      - name: "Phân độ"
        group: "Chẩn đoán xác định"
        cells:
          hep-hai-la:
            - { k: LS, t: "Khít: rù tâm trương kéo dài, T1 mờ, T1 tách đôi đảo ngược" }
            - { k: CLS, t: "Nặng: diện tích mở van ≤ 1,5 cm²; rất nặng ≤ 1,0 cm²*" }
          ho-chu:
            - { k: LS, t: "Nặng: âm thổi toàn tâm trương, hiệu áp rộng" }
            - { k: CLS, t: "Nặng: EROA ≥ 0,30 cm², thể tích hở ≥ 60 mL/nhát, phân suất hở ≥ 50% (CS)" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          hep-hai-la:
            - { t: "Đa số do thấp tim" }
            - { t: "Bẩm sinh, vôi hóa [bổ sung từ Bệnh học]" }
          ho-chu:
            - { t: "Lá van: bẩm sinh, thấp tim, vôi hóa, viêm nội tâm mạc, chấn thương" }
            - { t: "Gốc động mạch chủ: tăng huyết áp, bóc tách, Marfan, giang mai [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu"
        group: "Bệnh nguyên và phân biệt"
        cells:
          hep-hai-la:
            - { t: "Có thể không nghe rù: thành ngực dày, nhịp quá nhanh, hẹp quá nặng (CS)" }
            - { t: "Van vôi hóa cứng: mất T1 đanh và clac mở van (CS)" }
          ho-chu:
            - { t: "Rù tâm trương ở mỏm (Austin Flint), nhầm với hẹp hai lá*" }
            - { t: "Hở van động mạch phổi cũng thổi tâm trương liên sườn 3 trái" }
```

#### Bảng 3. Chẩn đoán phân biệt

```matrix
title: "Hẹp van động mạch chủ và hở van hai lá"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
columns:
  - { id: hep-chu, label: "Hẹp van động mạch chủ", dot: red }
  - { id: ho-hai-la, label: "Hở van hai lá", dot: amber }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      hep-chu:
        - { k: CLS, t: "Siêu âm: van hạn chế mở, tăng vận tốc qua van" }
      ho-hai-la:
        - { k: CLS, t: "Siêu âm Doppler: dòng phụt ngược vào nhĩ trái" }
  - name: "Đặc điểm gợi ý"
    cells:
      hep-chu:
        - { k: LS, t: "Liên sườn 2 phải, phụt hình trám, lan động mạch cảnh" }
        - { k: LS, t: "Mạch tăng chậm, nhỏ (CS)" }
      ho-hai-la:
        - { k: LS, t: "Mỏm, toàn tâm thu dạng tràn, lan nách" }
        - { k: LS, t: "Nắm chặt tay làm âm thổi to hơn*" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      hep-chu:
        - { k: CLS, t: "Van mở tốt và Vmax < 2,0 m/s*" }
      ho-hai-la:
        - { k: CLS, t: "Doppler màu không có dòng hở" }
note: "Khó thở, mệt và việc không to hơn khi hít vào gặp ở cả hai, không giúp phân biệt."
```

```matrix
title: "Hở van hai lá và hở van ba lá"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
columns:
  - { id: ho-hai-la, label: "Hở van hai lá", dot: amber }
  - { id: ho-ba-la, label: "Hở van ba lá", dot: blue }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      ho-hai-la:
        - { k: CLS, t: "Siêu âm Doppler: dòng phụt ngược vào nhĩ trái" }
      ho-ba-la:
        - { k: CLS, t: "Siêu âm Doppler: dòng phụt ngược vào nhĩ phải" }
  - name: "Đặc điểm gợi ý"
    cells:
      ho-hai-la:
        - { k: LS, t: "Mỏm, lan nách; không to hơn khi hít vào" }
        - { k: LS, t: "Khó thở khi nằm, ran phổi" }
      ho-ba-la:
        - { k: LS, t: "Bờ trái liên sườn 4–5; to hơn khi hít vào" }
        - { k: LS, t: "Sóng v lớn ở tĩnh mạch cảnh, gan đập theo mạch (Bài 3)" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      ho-hai-la:
        - { k: CLS, t: "Doppler màu không có dòng hở hai lá" }
      ho-ba-la:
        - { k: CLS, t: "Doppler màu không có dòng hở ba lá" }
note: "Hai tổn thương có thể cùng tồn tại: Carvallo dương tính không loại trừ hở hai lá kèm theo."
```

```matrix
title: "Hẹp van hai lá và rù tâm trương do hở chủ"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
filters: [display]
columnStyle: box
columns:
  - { id: hep-hai-la, label: "Hẹp van hai lá", dot: amber }
  - { id: flint, label: "Hở chủ có âm Austin Flint", dot: amber }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      hep-hai-la:
        - { k: CLS, t: "Diện tích mở van ≤ 1,5 cm² là hẹp nặng*" }
        - { k: CLS, t: "Hậu thấp: lá van dày, dính mép, hạn chế vận động (CS)" }
      flint:
        - { k: CLS, t: "Dòng hở chủ, thường mức độ nặng*" }
        - { k: CLS, t: "Van hai lá không hẹp*" }
  - name: "Đặc điểm gợi ý"
    cells:
      hep-hai-la:
        - { k: LS, t: "T1 đanh, clac mở van" }
        - { k: CLS, t: "Lớn nhĩ trái, rung nhĩ, không phì đại thất trái" }
      flint:
        - { k: LS, t: "Thổi tâm trương giảm dần dọc bờ trái xương ức" }
        - { k: LS, t: "Hiệu áp rộng, mỏm tim lệch" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      hep-hai-la:
        - { k: CLS, t: "Siêu âm: van hai lá mở bình thường" }
      flint:
        - { k: CLS, t: "Doppler không có dòng hở chủ" }
note: "Thiếu T1 đanh và clac không loại trừ hẹp hai lá khi van đã vôi hóa. Hai bệnh có thể phối hợp do hậu thấp."
```

#### Bảng 4. Trình tự chẩn đoán và kết luận

```matrix
title: "Âm thổi ở tim: trình tự làm bệnh án"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
sections:
  - title: "A. Trình tự từng bước"
    columns:
      - { id: phuong-tien, label: "Phương tiện" }
      - { id: can-cu, label: "Căn cứ quyết định" }
      - { id: ghi, label: "Ghi vào chẩn đoán" }
    rows:
      - name: "1. Xác định âm thổi"
        cells:
          phuong-tien:
            - { k: LS, t: "Nghe tim, sờ rung miêu" }
          can-cu:
            - { t: "Thì, vị trí, hướng lan" }
          ghi:
            - { t: "Âm thổi: thì, ổ van, cường độ trên 6" }
      - name: "2. Cơ năng hay thực thể"
        cells:
          phuong-tien:
            - { k: LS, t: "Bệnh sử, khám toàn diện" }
            - { k: CLS, t: "Điện tâm đồ, X quang ngực" }
          can-cu:
            - { t: "Bảng 2, tab đầu" }
          ghi:
            - { t: "Thực thể thì làm tiếp các bước sau" }
      - name: "3. Diễn tiến"
        cells:
          phuong-tien:
            - { k: LS, t: "Bệnh sử, hồ sơ cũ" }
          can-cu:
            - { t: "Âm thổi mới, triệu chứng đột ngột" }
          ghi:
            - { t: "Cấp, mạn hoặc đợt mất bù" }
      - name: "4. Phân thể"
        cells:
          phuong-tien:
            - { k: CLS, t: "Siêu âm Doppler tim" }
          can-cu:
            - { t: "Van tổn thương; hẹp hay hở" }
          ghi:
            - { t: "Tên tổn thương, đơn thuần hay phối hợp" }
      - name: "5. Mức độ"
        cells:
          phuong-tien:
            - { k: CLS, t: "Thông số siêu âm tim" }
            - { k: LS, t: "Dấu hiệu nặng khi khám" }
          can-cu:
            - { t: "Ngưỡng ở hàng Phân độ, Bảng 2" }
          ghi:
            - { t: "Nhẹ, vừa, nặng (khít)" }
      - name: "6. Bệnh nguyên"
        cells:
          phuong-tien:
            - { k: LS, t: "Tuổi, tiền căn" }
            - { k: CLS, t: "Hình thái van trên siêu âm" }
          can-cu:
            - { t: "Mục B bên dưới" }
          ghi:
            - { t: "Hậu thấp, thoái hóa, bẩm sinh hoặc khác" }
      - name: "7. Biến chứng"
        cells:
          phuong-tien:
            - { k: CLS, t: "Điện tâm đồ, siêu âm tim, NT-proBNP, cấy máu khi sốt" }
          can-cu:
            - { t: "Mục C bên dưới" }
          ghi:
            - { t: "Suy tim kèm NYHA, rung nhĩ, tăng áp phổi, thuyên tắc, viêm nội tâm mạc" }
      - name: "8. Yếu tố thúc đẩy"
        cells:
          phuong-tien:
            - { k: LS, t: "Tuân trị, thuốc, thai, nhiễm trùng" }
            - { k: CLS, t: "Công thức máu, TSH, điện tâm đồ" }
          can-cu:
            - { t: "Nhóm CHAMPIT và các yếu tố thường gặp (Bài 3)" }
          ghi:
            - { t: "Yếu tố làm nặng đợt này" }
      - name: "9. Bệnh đồng mắc"
        cells:
          phuong-tien:
            - { k: LS, t: "Tiền căn, thuốc đang dùng" }
            - { k: CLS, t: "Đường huyết, chức năng thận, lipid máu" }
          can-cu:
            - { t: "Ảnh hưởng đến tiên lượng và điều trị" }
          ghi:
            - { t: "Tăng huyết áp, đái tháo đường, bệnh mạch vành, bệnh thận" }

  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: goi-y, label: "Gợi ý lâm sàng" }
      - { id: cls, label: "Cận lâm sàng" }
    rows:
      - name: "Hậu thấp"
        cells:
          goi-y:
            - { k: LS, t: "Tiền căn thấp khớp, tổn thương nhiều van" }
          cls:
            - { k: CLS, t: "Siêu âm: dính mép van, dày co rút, tổn thương bộ máy dưới van (CS)" }
      - name: "Thoái hóa, vôi hóa"
        cells:
          goi-y:
            - { k: LS, t: "Lớn tuổi, tăng huyết áp, xơ vữa" }
          cls:
            - { k: CLS, t: "Siêu âm: vôi hóa vòng van, lá van (CS)" }
      - name: "Bẩm sinh"
        cells:
          goi-y:
            - { k: LS, t: "Người trẻ, âm thổi từ nhỏ" }
          cls:
            - { k: CLS, t: "Siêu âm qua thành ngực hoặc qua thực quản" }
      - name: "Viêm nội tâm mạc"
        cells:
          goi-y:
            - { k: LS, t: "Sốt, dấu hiệu ngoại biên, thuyên tắc" }
          cls:
            - { k: CLS, t: "Cấy máu" }
            - { k: CLS, t: "Siêu âm tim tìm sùi" }
      - name: "Thiếu máu cục bộ"
        cells:
          goi-y:
            - { k: LS, t: "Đau ngực, yếu tố nguy cơ mạch vành" }
          cls:
            - { k: CLS, t: "Điện tâm đồ, troponin" }
            - { k: CLS, t: "Siêu âm: rối loạn vận động vùng, cơ nhú" }
      - name: "Bệnh gốc động mạch chủ"
        cells:
          goi-y:
            - { k: LS, t: "Tăng huyết áp, hội chứng Marfan, đau như xé" }
          cls:
            - { k: CLS, t: "Siêu âm đo gốc động mạch chủ" }
            - { k: CLS, t: "Chụp cắt lớp vi tính hoặc cộng hưởng từ" }
      - name: "Tự miễn"
        cells:
          goi-y:
            - { k: LS, t: "Lupus, viêm cột sống dính khớp" }
          cls:
            - { k: CLS, t: "ANA và xét nghiệm thấp khớp (Bài 3)" }
      - name: "Cơ năng"
        cells:
          goi-y:
            - { k: LS, t: "Xanh xao, sốt, mang thai, sụt cân, run tay" }
          cls:
            - { k: CLS, t: "Công thức máu, TSH, FT4" }
            - { k: CLS, t: "Thử thai ở phụ nữ tuổi sinh đẻ*" }

  - title: "C. Biến chứng cần tìm theo van (CS)"
    columns:
      - { id: hep-hai-la, label: "Hẹp hai lá" }
      - { id: ho-hai-la, label: "Hở hai lá" }
      - { id: hep-chu, label: "Hẹp chủ" }
      - { id: ho-chu, label: "Hở chủ" }
    rows:
      - name: "Biến chứng chính"
        cells:
          hep-hai-la:
            - { t: "Rung nhĩ, huyết khối và thuyên tắc" }
            - { t: "Phù phổi, suy tim phải" }
          ho-hai-la:
            - { t: "Rối loạn nhịp nhĩ, nhồi máu não" }
            - { t: "Suy tim trái hoặc toàn bộ" }
          hep-chu:
            - { t: "Suy tim trái, thiếu máu cơ tim" }
            - { t: "Viêm nội tâm mạc, tử vong" }
          ho-chu:
            - { t: "Suy tim trái, thiếu máu cơ tim" }
            - { t: "Viêm nội tâm mạc" }
      - name: "Phương tiện theo dõi"
        cells:
          hep-hai-la:
            - { k: CLS, t: "Điện tâm đồ" }
            - { k: CLS, t: "Siêu âm: huyết khối nhĩ trái, áp lực động mạch phổi" }
          ho-hai-la:
            - { k: CLS, t: "Siêu âm: kích thước và phân suất tống máu thất trái" }
          hep-chu:
            - { k: CLS, t: "Điện tâm đồ, troponin khi đau ngực" }
            - { k: CLS, t: "Siêu âm: phân suất tống máu thất trái" }
          ho-chu:
            - { k: CLS, t: "Siêu âm: đường kính và phân suất tống máu thất trái" }
```

**Mẫu câu chẩn đoán:** *Hẹp van hai lá khít, hậu thấp, biến chứng rung nhĩ đáp ứng thất nhanh và tăng áp động mạch phổi, suy tim NYHA III, đợt mất bù do viêm phổi; tăng huyết áp.*

### Ghi chú

**1. Nguồn đối chiếu**

- Tiếp cận chẩn đoán bệnh Nội khoa: Bài 1, 3, 4, 5.
- Tiếp cận các vấn đề Nội khoa thường gặp (TCVĐ) và cheat sheet (CS).
- Ngưỡng siêu âm được đối chiếu theo ACC/AHA 2020.

**2. Điểm cần đối chiếu trong cheat sheet**

- **Carvallo:** tim phải gồm van ba lá và van động mạch phổi. Bản CS ghi «van ĐMC» là nhầm.
- **Hẹp hai lá:** CS xếp 1,0–1,5 cm² là hẹp vừa. Phân loại mới coi từ 1,5 cm² trở xuống là nặng, từ 1,0 cm² là rất nặng, và bảng dùng mốc này.
- **Hẹp chủ:** CS dùng dấu > và <. Mốc đúng gồm cả giá trị biên: ≥4,0 m/s, ≥40 mmHg, ≤1,0 cm².
- **Dày lệch tâm:** CS định nghĩa là chỉ dày một thành, đó là phì đại không đối xứng. Dày lệch tâm là giãn buồng thất kèm tăng khối cơ do quá tải thể tích*.
- **Tăng áp phổi:** CS ghi áp lực động mạch phổi trung bình > 25 mmHg. ESC/ERS 2022 dùng > 20 mmHg*.
- **Hở chủ:** các dấu ngoại biên đang nằm ở hàng triệu chứng cơ năng, thực ra là dấu hiệu thực thể.

**3. Danh mục cần kiểm chứng**

- Bảng 1: tiếng thổi tĩnh mạch, lưu ý kháng đông khi bóc tách, cấy máu.
- Bảng 2: nguyên nhân và yếu tố gây nhiễu của âm thổi cơ năng, ngưỡng hở hai lá và hẹp hai lá, Gallavardin, Austin Flint, dày giãn thất trái.
- Bảng 3: nghiệm pháp nắm tay, Vmax < 2,0 m/s, các tiêu chuẩn của Austin Flint.
- Bảng 4: thử thai.

**4. Thể không lập cột:** hẹp và hở van động mạch phổi, hẹp van ba lá, thông liên nhĩ, còn ống động mạch, âm thổi Carey Coombs.

**5. Ngoài khuôn chuẩn:** tôi thêm mục C vào Bảng 4 để tìm biến chứng theo từng van. Bước tiếp theo có thể là một cặp phân biệt giữa hẹp chủ và bệnh cơ tim phì đại.

## Ý nghĩa của CLS

```matrix
title: "Bệnh van tim: cận lâm sàng theo vai trò"
filters: [cls]
sections:
  - title: "1. Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Siêu âm tim qua thành ngực"
        cells:
          y:
            - { cls: cd, t: "Van nào tổn thương? Hạn chế mở kèm tăng vận tốc, hoặc dòng phụt ngược → xác định hẹp hay hở" }
            - { cls: pb, t: "Âm thổi do van, thông liên thất hay bệnh cơ tim phì đại? Luồng thông, vách dày gây tắc đường ra → tách khỏi bệnh van*" }
            - { cls: lt, t: "Có bệnh van đáng kể không? Hình ảnh đủ chất lượng, van mở tốt, không có dòng hở đáng kể → loại trừ*" }
            - { cls: nn, t: "Tổn thương do đâu? Dính mép và co rút (hậu thấp), vôi hóa, sa van, sùi → định bệnh nguyên" }
            - { cls: md, t: "Hẹp hai lá nặng đến đâu? ≤ 1,5 cm² (PHT ≥ 150 ms) là nặng, ≤ 1 cm² (PHT ≥ 220 ms) là rất nặng → xét can thiệp" }
            - { cls: md, t: "Hẹp chủ nặng không? Vmax ≥ 4 m/s, chênh áp trung bình ≥ 40 mmHg, diện tích ≤ 1 cm² → đối chiếu triệu chứng để xét thay van" }
            - { cls: md, t: "Hở nặng không? Hai lá nguyên phát: EROA ≥ 0,4 cm², VC ≥ 7 mm; chủ: EROA ≥ 0,3 cm², VC > 6 mm; cả hai: thể tích hở ≥ 60 mL, phân suất hở ≥ 50% → xét mổ" }
            - { cls: md, t: "Tim bị ảnh hưởng ra sao? LVEF, đường kính thất trái, nhĩ trái, áp lực động mạch phổi → phân tầng, định thời điểm mổ" }
            - { cls: td, t: "Bệnh có tiến triển, can thiệp có hiệu quả? So diện tích van, chênh áp, chức năng thất với lần trước → giữ hoặc đổi kế hoạch" }
          thay:
            - "Triệu chứng không đổi ở hẹp hai lá, hở hai lá nhẹ: không nhất thiết lặp hằng năm"
            - "Không khảo sát được qua thành ngực: siêu âm qua thực quản"
      - name: "Siêu âm tim qua thực quản"
        cells:
          y:
            - { cls: lt, t: "Có huyết khối nhĩ trái không? Không thấy → cho phép sốc điện chuyển nhịp kèm heparin; thấy → không nong van, dùng kháng đông" }
            - { cls: cd, t: "Có viêm nội tâm mạc khi qua thành ngực chưa rõ? Sùi, áp xe quanh van → ủng hộ chẩn đoán*" }
            - { cls: md, t: "Nhiễm khuẩn đã phá hủy đến đâu? Áp xe, thủng lá van → hội chẩn phẫu thuật*" }
          thay: "chưa nêu"
      - name: "X quang ngực"
        cells:
          y:
            - { cls: pb, t: "Khó thở do tim hay phổi? Bóng tim to, ứ huyết → nghiêng về tim; tổn thương nhu mô, màng phổi → tìm bệnh phổi" }
            - { cls: md, t: "Sung huyết và lớn buồng tim đến đâu? Phù phổi, lớn nhĩ thất, động mạch phổi nổi → đánh giá độ nặng" }
            - { cls: td, t: "Sung huyết có cải thiện? So với phim trước, ứ huyết giảm → ủng hộ đáp ứng*" }
          thay: "chưa nêu"
      - name: "CLVT hoặc cộng hưởng từ động mạch chủ"
        cells:
          y:
            - { cls: cd, t: "Có bóc tách gây hở chủ cấp? Lớp nội mạc bị tách → mổ cấp cứu*" }
            - { cls: nn, t: "Hở chủ có do bệnh gốc động mạch chủ? Giãn gốc, phình → tìm Marfan, van hai mảnh, tăng huyết áp*" }
            - { cls: md, t: "Gốc giãn đến ngưỡng mổ? ≥ 45 mm (Marfan), ≥ 50 mm (van hai mảnh), ≥ 55 mm (khác) → xét mổ" }
          thay: "chưa nêu"
      - name: "Chụp mạch vành"
        cells:
          y:
            - { cls: nn, t: "Có bệnh mạch vành gây hở hai lá hoặc đi kèm? Hẹp đáng kể → xử trí mạch vành, mổ phối hợp bắc cầu" }
          thay:
            - "Có thể dùng CLVT động mạch vành (Bài 3)"

  - title: "2. Thăm dò chức năng"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Nghiệm pháp hoặc siêu âm gắng sức"
        cells:
          y:
            - { cls: pb, t: "Triệu chứng có do hẹp hai lá > 1,5 cm²? PCWP > 25 mmHg khi gắng sức, không có nguyên nhân khác → xét nong van" }
            - { cls: md, t: "Người không triệu chứng dung nạp ra sao? Dung nạp kém, áp lực động mạch phổi tăng khi gắng sức → đánh giá lại nguy cơ" }
          thay:
            - "Chống chỉ định tuyệt đối: hẹp chủ nặng có triệu chứng, suy tim có triệu chứng, bóc tách động mạch chủ cấp (Bài 5)"

  - title: "3. Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Hồng cầu"
        cells:
          y:
            - { cls: nn, t: "Thiếu máu có gây tăng cung lượng hoặc thúc đẩy suy tim? Hb giảm → tìm nguyên nhân và xử trí" }
            - { cls: td, t: "Có chảy máu khi dùng kháng đông? Hb giảm dần → tìm nguồn chảy máu*" }
          thay: "chưa nêu"
      - name: "Bạch cầu"
        cells:
          y:
            - { cls: nn, t: "Nhiễm trùng có thúc đẩy đợt này? Bạch cầu, neutrophil tăng → tìm ổ nhiễm, viêm nội tâm mạc" }
            - { cls: td, t: "Nhiễm khuẩn có được kiểm soát? Bạch cầu giảm dần → ủng hộ đáp ứng*" }
          thay: "chưa nêu"
      - name: "Tiểu cầu"
        cells:
          y:
            - { cls: td, t: "Có giảm tiểu cầu khi dùng heparin? Số lượng giảm nhanh → xét ngừng, đổi kháng đông*" }
          thay: "chưa nêu"

  - title: "4. Đánh giá chức năng gan"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "AST, ALT, bilirubin"
        cells:
          y:
            - { cls: md, t: "Suy tim đã ảnh hưởng gan? Tăng bilirubin trực tiếp và gián tiếp → sung huyết gan muộn" }
            - { cls: td, t: "Gan có hồi phục khi hết sung huyết? Men, bilirubin giảm dần → ủng hộ đáp ứng*" }
          thay: "chưa nêu"

  - title: "5. Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "BUN, creatinin"
        cells:
          y:
            - { cls: md, t: "Có rối loạn chức năng thận kèm theo? Creatinin tăng → nguy cơ cao hơn, chỉnh thuốc" }
            - { cls: td, t: "Thận chịu được điều trị không? Creatinin tăng dần khi dùng lợi tiểu, ức chế men chuyển → giảm hoặc chỉnh thuốc" }
          thay: "chưa nêu"
      - name: "Natri, kali"
        cells:
          y:
            - { cls: nn, t: "Loạn nhịp có do rối loạn điện giải? Kali bất thường → điều chỉnh yếu tố thúc đẩy" }
            - { cls: td, t: "Thuốc có gây rối loạn? Hạ hoặc tăng kali, hạ natri khi điều trị → chỉnh thuốc" }
          thay: "chưa nêu"
      - name: "Tổng phân tích nước tiểu"
        cells:
          y:
            - { cls: md, t: "Viêm nội tâm mạc có tổn thương thận? Tiểu máu, đạm niệu → biến chứng thận, đánh giá thêm" }
          thay: "chưa nêu"

  - title: "6. Xét nghiệm"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Điện tâm đồ"
        cells:
          y:
            - { cls: cd, t: "Có rung nhĩ? Mất sóng P, RR không đều → xác định, xét kháng đông và kiểm soát tần số" }
            - { cls: pb, t: "Buồng nào quá tải? Lớn nhĩ trái không phì đại thất trái → hợp hẹp hai lá; có phì đại → tìm tổn thương khác hoặc phối hợp" }
            - { cls: nn, t: "Loạn nhịp hay thiếu máu cục bộ thúc đẩy đợt này? Nhịp nhanh, đổi ST → xử trí nguyên nhân" }
            - { cls: md, t: "Có biến chứng dẫn truyền? Block nhĩ thất mới → theo dõi sát, tìm áp xe quanh van chủ*" }
            - { cls: td, t: "Nhịp có được kiểm soát? So tần số, nhịp với lần trước → chỉnh thuốc" }
          thay:
            - "Rung nhĩ kịch phát: Holter 24 giờ khi có hồi hộp"
      - name: "NT-proBNP hoặc BNP"
        cells:
          y:
            - { cls: lt, t: "Ngoại trú, không cấp: có suy tim không? NT-proBNP < 125 pg/mL hoặc BNP < 35 pg/mL → loại trừ" }
            - { cls: pb, t: "Khó thở cấp do tim? NT-proBNP > 450 (< 50 tuổi), > 900 (50–75), > 1800 pg/mL (> 75) → ủng hộ suy tim" }
            - { cls: md, t: "Nguy cơ cao đến đâu? Mức cao trong bối cảnh suy tim → tiên lượng xấu hơn, theo dõi sát*" }
            - { cls: td, t: "Điều trị có đáp ứng? Giảm rõ theo thời gian → tiên lượng tốt" }
          thay:
            - "Bị ảnh hưởng bởi tuổi, giới, béo phì, suy thận, rung nhĩ, thiếu máu"
            - "Không có mức đích điều trị bắt buộc"
      - name: "Troponin"
        cells:
          y:
            - { cls: nn, t: "Nhồi máu có gây hở hai lá cấp? Tăng giảm động học kèm thiếu máu cục bộ → xử trí mạch vành" }
            - { cls: pb, t: "Đau ngực do hội chứng vành cấp hay do van? Động học điển hình → ưu tiên tìm hội chứng vành cấp*" }
          thay:
            - "Tăng cả trong suy tim, bệnh thận mạn, nhiễm trùng huyết (CS)"
      - name: "Cấy máu"
        cells:
          y:
            - { cls: cd, t: "Có viêm nội tâm mạc? Vi khuẩn điển hình ở nhiều mẫu, kèm tổn thương trên siêu âm → tiêu chuẩn Duke cải biên*" }
            - { cls: nn, t: "Tác nhân nào làm tổn thương van? Định danh, kháng sinh đồ → chọn kháng sinh*" }
            - { cls: td, t: "Đã sạch khuẩn? Còn dương tính → đổi kháng sinh, tìm áp xe*" }
          thay:
            - "Phải lấy mẫu trước khi dùng kháng sinh"
      - name: "PT, INR"
        cells:
          y:
            - { cls: td, t: "Kháng vitamin K đạt đích? INR 2–3 ở hẹp hai lá có chỉ định kháng đông → giữ; ngoài đích → chỉnh liều" }
          thay: "chưa nêu"
      - name: "TSH, FT4"
        cells:
          y:
            - { cls: nn, t: "Cường giáp có gây rung nhĩ, tăng cung lượng, đợt cấp? TSH giảm, FT4 tăng → điều trị nguyên nhân" }
          thay: "chưa nêu"
      - name: "ASO"
        cells:
          y:
            - { cls: nn, t: "Thấp tim tái hoạt có thúc đẩy đợt này? Hiệu giá tăng kèm tiêu chuẩn Jones → điều trị, phòng thấp*" }
          thay: "chưa nêu"
      - name: "ANA, xét nghiệm thấp khớp"
        cells:
          y:
            - { cls: nn, t: "Tổn thương van có do bệnh tự miễn? Dương tính kèm biểu hiện phù hợp → nghĩ lupus, viêm khớp dạng thấp" }
          thay: "chưa nêu"
      - name: "Khí máu động mạch"
        cells:
          y:
            - { cls: md, t: "Phù phổi cấp nặng đến đâu? PaO2 giảm, toan máu → tăng mức hỗ trợ hô hấp*" }
            - { cls: td, t: "Hô hấp có cải thiện? Oxy hóa máu, pH trở về bình thường → giảm dần hỗ trợ*" }
          thay: "chưa nêu"
```

### Ghi chú

**Thay đổi chính:** nguyên nhân và yếu tố thúc đẩy chuyển sang `nn`; ngưỡng độ nặng, biến chứng và phân tầng chuyển sang `md`; nghiệm pháp gắng sức tách thành nhóm riêng. Tôi bỏ nhóm giải phẫu bệnh và C3 vì không liên quan trực tiếp.

**Nguồn:** Chẩn đoán Bài 1, 3, 5; Điều trị Bài 4; cheat sheet (CS). Ngưỡng hẹp chủ theo CS và ACC/AHA 2020.

**Cần kiểm chứng:** các mục có `*`, nhất là ở hàng siêu âm tim, cấy máu, ASO và khí máu.

Skill nhận bệnh bản mới cũng đã đổi (cột thứ ba thành «Nghĩ đến», nhóm cận lâm sàng kế thừa Bảng 5). Nếu bạn muốn, tôi sẽ sửa phần 2 cho khớp.

## Phần 2: Nhận bệnh và theo dõi

Đây là khung chung. Với ca thật, hãy gửi giấy chuyển viện và y lệnh, nhớ xóa họ tên, số hồ sơ, địa chỉ.

### A. Rà soát chẩn đoán chuyển đến

1. Có đúng là bệnh van thực thể? → Bảng 2, tab cơ năng hay thực thể.
2. Có đe dọa tính mạng không? → Bảng 1, mục B.
3. Van nào, hẹp hay hở, đơn thuần hay phối hợp? → Bảng 2, hai tab âm thổi.
4. Mức độ lúc nhận ra sao? → Bảng 2, hàng phân độ; Bảng 5, siêu âm tim.
5. Nguyên nhân là gì? → Bảng 4, mục B.
6. Có chẩn đoán nào giải thích tốt hơn? → Bảng 3.
7. Biến chứng, yếu tố thúc đẩy, bệnh đồng mắc? → Bảng 4.

### B. Bảng 1: Rà soát bất thường

```matrix
title: "Nhận bệnh van tim: rà soát bất thường"
layout: { head: 92, min: 640 }
sections:
  - title: "Lâm sàng"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Sinh hiệu, nước tiểu"
        cells:
          do:
            - "Huyết áp ổn, tần số tim được kiểm soát"
            - "Đủ nước tiểu, cân giảm dần khi còn sung huyết"
          bat:
            - "Tụt huyết áp, choáng, thiểu niệu: xử trí ngay"
            - "Sốt mới hoặc kéo dài"
          bc:
            - "Bệnh: choáng tim, viêm nội tâm mạc"
            - "Điều trị: quá liều lợi tiểu, giãn mạch; chèn ép tim sau nong van"
      - name: "Triệu chứng chính"
        cells:
          do:
            - "Bớt khó thở, nằm đầu thấp được"
            - "Không ngất, không đau ngực"
          bat:
            - "Khó thở tăng đột ngột, ho ra máu: xử trí ngay"
            - "Ngất, đau ngực, hồi hộp mới"
          bc:
            - "Bệnh: phù phổi cấp, rung nhĩ, đợt mất bù"
            - "Điều trị: hở hai lá cấp sau nong van"
      - name: "Dấu khám"
        cells:
          do:
            - "Ran giảm, tĩnh mạch cảnh bớt nổi, phù giảm"
          bat:
            - "Tiếng tim mờ kèm tĩnh mạch cảnh nổi, tụt áp: xử trí ngay*"
            - "Âm thổi mới hoặc đổi tính chất so với lúc chuyển"
            - "Tiếng đóng van cơ học mờ đi*"
          bc:
            - "Bệnh: viêm nội tâm mạc, đứt thừng gân"
            - "Điều trị: hở van sau nong; kẹt hoặc huyết khối van nhân tạo*"
      - name: "Ống thông, dẫn lưu"
        cells:
          do:
            - "Chỗ chọc mạch khô, không tụ máu*"
          bat:
            - "Chi lạnh, mất mạch dưới chỗ chọc: xử trí ngay*"
            - "Đỏ, đau, mủ chân catheter*"
          bc:
            - "Điều trị: chảy máu, tổn thương mạch, nhiễm khuẩn catheter*"
      - name: "Hô hấp, cơ quan khác"
        cells:
          do:
            - "Giảm nhu cầu oxy, tri giác bình thường"
          bat:
            - "Yếu nửa người, rối loạn ngôn ngữ: xử trí ngay"
            - "Đau bụng, đau hông lưng"
            - "Tiêu phân đen, xuất huyết"
          bc:
            - "Bệnh: thuyên tắc từ nhĩ trái hoặc sùi, viêm phổi"
            - "Điều trị: chảy máu do kháng đông"

  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Hồng cầu"
        cells:
          do: ["Hb ổn định"]
          bat: ["Hb tụt: tìm chảy máu ngay"]
          bc:
            - "Điều trị: chảy máu do kháng đông; tán huyết do van nhân tạo*"
      - name: "Bạch cầu"
        cells:
          do: ["Giảm dần khi nhiễm khuẩn được kiểm soát"]
          bat: ["Tăng lại"]
          bc:
            - "Bệnh: viêm nội tâm mạc chưa kiểm soát, viêm phổi"
            - "Điều trị: nhiễm khuẩn catheter*"
      - name: "Tiểu cầu"
        cells:
          do: ["Ổn định"]
          bat: ["Giảm nhanh khi dùng heparin*"]
          bc: ["Điều trị: giảm tiểu cầu do heparin*"]

  - title: "Đánh giá chức năng gan"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "AST, ALT, bilirubin"
        cells:
          do: ["Giảm dần khi hết sung huyết*"]
          bat: ["Tăng nhanh kèm tụt huyết áp"]
          bc:
            - "Bệnh: sung huyết gan, gan thiếu máu, xơ gan tim"
            - "Điều trị: độc gan do amiodarone*"

  - title: "Chức năng thận và điện giải"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "BUN, creatinin"
        cells:
          do: ["Ổn định hoặc cải thiện"]
          bat: ["Tăng dần kèm thiểu niệu"]
          bc:
            - "Bệnh: giảm tưới máu, thuyên tắc thận"
            - "Điều trị: lợi tiểu quá mức, ức chế men chuyển"
      - name: "Natri, kali"
        cells:
          do: ["Trong giới hạn bình thường"]
          bat:
            - "Kali bất thường kèm loạn nhịp: xử trí ngay"
            - "Natri giảm dần"
          bc:
            - "Điều trị: lợi tiểu, ức chế men chuyển; hạ kali tăng độc tính digoxin*"
      - name: "Nước tiểu"
        cells:
          do: ["Không có bất thường mới"]
          bat: ["Tiểu máu, đạm niệu mới"]
          bc:
            - "Bệnh: tổn thương thận do viêm nội tâm mạc"
            - "Điều trị: chảy máu do kháng đông"

  - title: "Hình ảnh học"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Siêu âm tim"
        cells:
          do:
            - "Áp lực động mạch phổi giảm, chức năng thất ổn"
            - "Sau nong van: diện tích van tăng, chênh áp giảm"
          bat:
            - "Tràn dịch màng tim có chèn ép: xử trí ngay"
            - "LVEF giảm, thất giãn thêm"
            - "Sùi, áp xe, huyết khối mới"
          bc:
            - "Bệnh: suy chức năng thất, viêm nội tâm mạc"
            - "Điều trị: hở nặng sau nong, thủng tim; kẹt van nhân tạo*"
      - name: "X quang ngực"
        cells:
          do: ["Giảm ứ huyết phổi"]
          bat: ["Phù phổi, thâm nhiễm hoặc tràn dịch mới"]
          bc:
            - "Bệnh: suy tim tiến triển, viêm phổi"
            - "Điều trị: biến chứng đặt catheter*"

  - title: "Xét nghiệm"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: bc, label: "Nghĩ do biến chứng" }
    rows:
      - name: "Điện tâm đồ"
        cells:
          do: ["Nhịp xoang hoặc tần số thất ổn"]
          bat:
            - "Nhịp nhanh thất, block nhĩ thất mới: xử trí ngay"
            - "Rung nhĩ mới"
          bc:
            - "Bệnh: áp xe quanh van chủ gây block*"
            - "Điều trị: độc digoxin, nhịp chậm do thuốc*"
      - name: "NT-proBNP"
        cells:
          do: ["Giảm so với lần trước"]
          bat: ["Tăng lại"]
          bc: ["Bệnh: suy tim nặng lên, suy thận kèm theo"]
      - name: "INR"
        cells:
          do: ["Trong đích 2–3 ở hẹp hai lá"]
          bat:
            - "Tăng cao kèm chảy máu: xử trí ngay"
            - "Dưới đích"
          bc:
            - "Bệnh: thuyên tắc khi dưới đích"
            - "Điều trị: tương tác thuốc, kể cả kháng sinh*"
      - name: "Cấy máu"
        cells:
          do: ["Âm tính sau điều trị*"]
          bat: ["Còn dương tính"]
          bc:
            - "Bệnh: ổ nhiễm chưa kiểm soát, áp xe"
            - "Điều trị: kháng sinh chưa phù hợp*"
      - name: "Troponin"
        cells:
          do: ["Giảm dần"]
          bat: ["Tăng mới kèm đau ngực hoặc đổi ST: xử trí ngay"]
          bc:
            - "Bệnh: nhồi máu, thuyên tắc mạch vành"
            - "Điều trị: tổn thương cơ tim sau thủ thuật"
```

### C. Bảng 2: Không đỡ và rà phác đồ

```matrix
title: "Bệnh van tim: không đỡ và rà phác đồ"
note: "Theo dõi bằng gì: xem các mục theo dõi ở Bảng 5 phần 1."
sections:
  - title: "1. Vì sao không đỡ"
    columns:
      - { id: goi-y, label: "Gợi ý" }
      - { id: viec, label: "Việc cần làm" }
    rows:
      - name: "Sai chẩn đoán"
        cells:
          goi-y:
            - "Triệu chứng nặng không tương xứng mức độ van"
          viec:
            - "Mở Bảng 3, đánh giá lại van"
            - "Tìm bệnh phổi, mạch vành, thiếu máu"
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          goi-y:
            - "Van nặng nhưng chỉ điều trị thuốc"
            - "Còn sốt, thiếu máu, cường giáp"
          viec:
            - "Hội chẩn can thiệp hoặc phẫu thuật tim"
            - "Điều trị yếu tố thúc đẩy"
      - name: "Biến chứng mới"
        cells:
          goi-y:
            - "Rung nhĩ, đột quỵ, âm thổi đổi, tụt huyết áp"
          viec:
            - "Xử trí cấp, rà Bảng 1 phần nhận bệnh"
      - name: "Điều trị chưa đủ"
        cells:
          goi-y:
            - "Còn sung huyết"
            - "Tần số thất còn nhanh"
            - "INR dưới đích"
          viec:
            - "Chỉnh lợi tiểu theo cân nặng, nước tiểu, thận, kali"
            - "Chỉnh thuốc kiểm soát tần số và kháng đông"

  - title: "2. Rà phác đồ"
    columns:
      - { id: kiem, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          kiem:
            - "Phòng thấp thứ phát ở bệnh van hậu thấp"
            - "Viêm nội tâm mạc: cấy máu rồi kháng sinh"
          sua:
            - "Thiếu phòng thấp: bổ sung"
            - "Chưa cấy máu mà sắp dùng kháng sinh: cấy trước"
      - name: "Thuốc chính"
        cells:
          kiem:
            - "Hẹp hai lá: lợi tiểu, chẹn beta hoặc chẹn calci theo tần số"
            - "Hở hai lá, hở chủ: giãn mạch khi có tăng huyết áp hoặc rối loạn chức năng thất trái"
            - "Hẹp chủ: thận trọng mọi thuốc hạ áp"
          sua:
            - "Hẹp chủ nặng dùng nitrate, ức chế men chuyển: ngừng hoặc giảm, theo dõi huyết áp"
            - "Hở hai lá cấp tụt áp đang dùng nitroprusside, nitroglycerin: ngừng, dùng vận mạch"
            - "Hở chủ cấp dùng chẹn beta: cân nhắc ngừng, trừ bóc tách còn ổn định"
      - name: "Dịch, hỗ trợ cơ quan"
        cells:
          kiem:
            - "Cân bằng dịch, hạn chế muối"
            - "Vận mạch, bóng đối xung trong động mạch chủ"
          sua:
            - "Hở chủ vừa đến nặng đang đặt bóng đối xung: rút bóng"
            - "Creatinin tăng khi đã hết sung huyết: giảm lợi tiểu*"
      - name: "Thuốc nền, tương tác"
        cells:
          kiem:
            - "Loại kháng đông phù hợp loại van"
            - "Thuốc tương tác với kháng vitamin K, thuốc giảm đau kháng viêm*"
          sua:
            - "Hẹp hai lá hậu thấp kèm rung nhĩ, hoặc van cơ học, đang dùng NOAC: đổi sang kháng vitamin K*"
            - "Hẹp hai lá kèm rung nhĩ chưa kháng đông: bắt đầu nếu không chống chỉ định"
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          kiem:
            - "Sau nong van: tràn máu màng tim, hở hai lá, tắc mạch, thông liên nhĩ tồn lưu"
            - "Trước nong van: huyết khối nhĩ trái, độ hở, vôi hóa"
          sua:
            - "Có huyết khối nhĩ trái: hoãn nong, kháng đông"
            - "Hở hai lá từ vừa trở lên hoặc vôi hóa nặng: không nong, hội chẩn phẫu thuật"
      - name: "Mốc, người quyết định"
        cells:
          kiem:
            - "Giờ khởi phát, giờ bắt đầu điều trị"
            - "Ai quyết định can thiệp, khi nào đánh giá lại"
          sua:
            - "Hẹp hai lá ≤ 1,5 cm² có triệu chứng: hội chẩn nong van"
            - "Hở hai lá nguyên phát nặng có triệu chứng, LVEF ≤ 60% hoặc LVESD ≥ 40 mm: hội chẩn mổ"
            - "Hẹp chủ nặng có triệu chứng: hội chẩn thay van"
            - "Hở chủ nặng có triệu chứng, LVEF < 50%, LVESD > 50 mm hoặc LVEDD > 65 mm: hội chẩn mổ"
```

### D. Ghi chú

**Nguồn:** Chẩn đoán Bài 1, 3, 5; Điều trị Bài 4 (bệnh van tim); cheat sheet (CS). Ngưỡng ở Bảng 2 phần 1 cho hẹp hai lá, hở hai lá và hở chủ có trong Điều trị Bài 4, nên có thể bỏ dấu `*`.

**Chỗ cần đối chiếu:**

- Mổ hở hai lá không triệu chứng: phần chữ ghi EF 25–60%, lưu đồ 4.2 ghi 30–60%. Bảng dùng mốc chung ≤ 60%.
- Hở chủ: lưu đồ 4.5 ghi LVESD > 65 mm, phần chữ ghi đường kính cuối tâm trương. Bảng chọn LVEDD.
- Ngưỡng thể tích nhĩ trái ghi «m/m²», đúng ra là mL/m²*.
- Dự phòng viêm nội tâm mạc trong Bài 4 rộng hơn khuyến cáo mới, vốn chủ yếu dành cho nhóm nguy cơ cao*.
- NOAC: theo ACC/AHA 2020, rung nhĩ kèm hẹp hai lá hậu thấp cần dùng kháng vitamin K, và van cơ học không được dùng NOAC.

**Kiểm chứng:** mọi mục có `*`, đặc biệt phần van nhân tạo, vì hai giáo trình gần như không đề cập theo dõi sau thay van.
