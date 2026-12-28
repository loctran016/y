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

## Đại cương

Âm thổi ở tim là một triệu chứng thực thể quan trọng có thể được phát hiện tình cờ khi khám sức khỏe tổng quát hoặc khi bệnh nhân đến khám vì một triệu chứng cơ năng của bệnh tim mạch.

Âm thổi xuất hiện do sự thay đổi dòng chảy sinh lý bình thường thành dòng chảy xoáy (turbulent flow), thường gặp nhất trong các bệnh lý van tim (hẹp/hở van hai lá, van động mạch chủ, van ba lá, van động mạch phổi), các bệnh tim bẩm sinh hoặc dãn buồng tim cơ năng.

---

| Bệnh lý van tim | Thì chu chuyển tim | Dạng & Âm sắc âm thổi | Vị trí nghe rõ nhất | Hướng lan đặc trưng | Tiếng tim & Nghiệm pháp kèm theo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Hở van 2 lá** | **Tâm thu** (Toàn tâm thu / Pansystolic) | Âm sắc cao, dạng dải đều (plateau) | **Mỏm tim** (KLS V đường trung đòn trái) | **Lan ra nách trái** và ra sau lưng | • **T1 mờ/mất**<br>• Có thể nghe tiếng **T3** ở mỏm nếu hở nặng |
| **Hẹp van ĐMC** | **Tâm thu** (Giữa tâm thu / Mid-systolic) | Dạng hình trám (Crescendo - Decrescendo), âm thô ráp | **Khoang liên sườn II bờ phải xương ức** (Ổ van ĐMC) | **Lan dọc lên 2 động mạch cảnh** ở cổ | • **Click phun máu** đầu tâm thu<br>• **T2 mờ** hoặc tách đôi đảo ngược khi hẹp nặng |
| **Hở van 3 lá** | **Tâm thu** (Toàn tâm thu) | Âm sắc êm dịu, dạng dải đều | **KLS IV – V bờ trái xương ức** hoặc vùng mũi ức | Lan sang phải hoặc xuống vùng thượng vị | • **Nghiệm pháp Carvallo (+):** Âm thổi **tăng cường độ rõ rệt khi hít vào sâu** |
| **Hẹp van ĐMP** | **Tâm thu** (Giữa tâm thu) | Dạng hình trám, âm thô ráp | **KLS II bờ trái xương ức** (Ổ van ĐMP) | Lan lên vai trái và xương đòn trái | • Âm thổi tăng nhẹ khi hít vào<br>• Tiếng **P2 mờ** hoặc tách đôi rộng |
| **Hẹp van 2 lá** | **Tâm trương** (Rù tâm trương + Nhấn mạnh tiền tâm thu) | Âm trầm, như tiếng ve vỗ cánh / rù | **Mỏm tim** (Nghe bằng chuông, nằm nghiêng trái, thở ra hết sức) | Thường khu trú tại mỏm, **ít lan** | • **T1 đanh**<br>• **Clac mở van (OS)** ở đầu tâm trương<br>• **P2 mạnh** nếu có tăng áp ĐMP |
| **Hở van ĐMC** | **Tâm trương** (Đầu tâm trương / Early diastolic) | Dạng giảm dần (Decrescendo), âm sắc cao êm dịu như tiếng thở | **KLS III bờ trái ức** (Ổ Erb-Botkin) hoặc KLS II bờ phải ức | **Lan dọc bờ trái xương ức** xuống vùng mỏm tim | • Nghe rõ nhất khi bệnh nhân **ngồi cúi người ra trước, thở ra hết sức và nín thở**<br>• Dấu hiệu động tuần hoàn (Mạch Corrigan, dấu Hill) |
| **Hở van ĐMP** *(Graham Steell)* | **Tâm trương** (Đầu tâm trương) | Dạng giảm dần (Decrescendo), âm sắc cao | **KLS II – III bờ trái xương ức** | Lan dọc bờ trái xương ức xuống dưới | • Thường xuất hiện thứ phát sau **Tăng áp lực động mạch phổi nặng** (P2 rất mạnh) |
| **Hẹp van 3 lá** | **Tâm trương** (Rù tâm trương) | Âm trầm | **KLS IV – V bờ trái xương ức** | Khu trú | • **Nghiệm pháp Carvallo (+):** Tăng cường độ khi hít vào sâu |

---

### Van 2 lá (Mitral Valve)

**Hở van 2 lá (Mitral Regurgitation - MR):**

- **Cơ chế:** Dòng máu phụt ngược từ thất trái về nhĩ trái trong kỳ tâm thu.
- **Khám nghe:** Âm thổi toàn tâm thu nghe rõ nhất ở **mỏm tim**, lan ra **nách trái**. T1 mờ do lá van đóng không kín. Xuất hiện tiếng **T3** khi có quá tải thể tích thất trái.

**Hẹp van 2 lá (Mitral Stenosis - MS):**

- **Cơ chế:** Cản trở dòng máu đổ từ nhĩ trái xuống thất trái trong kỳ tâm trương.
- **Khám nghe:** **Bộ 3 triệu chứng kinh điển tại mỏm tim:** **(1) T1 đanh**, **(2) Clac mở van (OS)** ở đầu tâm trương, và **(3) Rù tâm trương** có nhấn mạnh tiền tâm thu. Nghe rõ nhất bằng **ống nghe chuông**, cho bệnh nhân **nằm nghiêng trái** và nín thở ở thì thở ra.

### Van ĐỘNG MẠCH CHỦ (Aortic Valve)

**Hẹp van ĐMC (Aortic Stenosis - AS):**

- **Cơ chế:** Cản trở dòng máu tống từ thất trái ra động mạch chủ trong kỳ tâm thu.
- **Khám nghe:** Âm thổi giữa tâm thu dạng **hình trám (Crescendo-Decrescendo)**, thô ráp, nghe rõ nhất ở **KLS II bờ phải xương ức**, lan **dọc lên 2 động mạch cảnh**. Khi hẹp van nặng, đỉnh âm thổi đến muộn và tiếng T2 mờ/mất.

**Hở van ĐMC (Aortic Regurgitation - AR):**

- **Cơ chế:** Dòng máu phụt ngược từ động mạch chủ về thất trái trong kỳ tâm trương.
- **Khám nghe:** Âm thổi đầu tâm trương dạng **giảm dần (Decrescendo)**, âm sắc cao êm dịu. Nghe rõ nhất ở **ổ Erb (KLS III bờ trái ức)** khi bệnh nhân **ngồi cúi người ra trước, thở ra hết sức và nín thở**. Lan dọc bờ trái xương ức xuống mỏm.

### Van 3 lá và van ĐM Phổi (Tricuspid & Pulmonic Valves)

**Quy tắc phân biệt tim Phải vs. tim Trái (Nghiệm pháp Carvallo):**

- Các âm thổi xuất phát từ **tim phải (van 3 lá, van ĐMP)** sẽ **tăng cường độ khi bệnh nhân hít vào sâu** (**Carvallo (+)**) do áp lực âm lồng ngực hút nhiều máu tĩnh mạch trở về tim phải.
- Các âm thổi xuất phát từ **tim trái (van 2 lá, van ĐMC)** thường không đổi hoặc giảm nhẹ khi hít vào.

---

## Tiếp cận lâm sàng

### Triệu chứng cơ năng

Các triệu chứng cơ năng gợi ý bệnh van tim và mức độ ảnh hưởng huyết động:

- **Khó thở:** Xuất hiện khi gắng sức, tăng dần đến khó thở khi nằm, khó thở kịch phát về đêm.
- **Đau ngực:** Gợi ý hẹp van động mạch chủ (do giảm tưới máu mạch vành) hoặc hở van động mạch chủ.
- **Ngất / Tiền ngất:** Xuất hiện khi gắng sức, đặc trưng trong hẹp van động mạch chủ do không tăng đủ cung lượng tim.
- **Ho ra máu:** Hay gặp trong hẹp van hai lá (do tăng áp lực tĩnh mạch phổi gây phù phổi cấp hoặc vỡ tĩnh mạch phế quản).
- **Triệu chứng thuyên tắc mạch do cục máu đông:** Đột quỵ não, tắc mạch chi, tắc mạch mạc treo (do huyết khối từ nhĩ trái văng ra trong hẹp van hai lá kèm rung nhĩ).
- **Mệt mỏi, giảm khả năng gắng sức:** Do giảm cung lượng tim.
- **Phù:** Phù mềm 2 chân do suy tim phải / suy tim toàn bộ ứ huyết.

### Tiền căn

Khai thác kỹ các bệnh lý nền và yếu tố nguy cơ liên quan:

- Tiền căn **thấp khớp cấp** (sốt thắt khớp), viêm đa khớp dạng thấp, Lupus ban đỏ hệ thống.
- Tiền căn **bệnh van tim bẩm sinh**, bệnh lý mô liên kết (Hội chứng Marfan).
- Tiền căn chấn thương ngực, bệnh tim thiếu máu cục bộ, tăng huyết áp.
- Dùng thuốc (thuốc gây bệnh van tim), thai kỳ.

### Triệu chứng thực thể

#### Nhìn

- Lồng ngực có thể bình thường hoặc **gồ bên trái** (do thất phải to xuất hiện từ trước tuổi trưởng thành).

#### Sờ

- **Mỏm tim:** Vị trí, diện đập (mỏm nảy mạnh kéo dài do phì đại thất trái, lệch xuống dưới và ra ngoài trong dãn thất trái).
- **Rung miêu (Thrill):** Cảm giác rung cảm của âm thổi có cường độ **`≥ 4/6`**:
  - *Rung miêu tâm trương ở mỏm:* Hẹp van hai lá.
  - *Rung miêu tâm thu ở mỏm:* Hở van hai lá.
  - *Rung miêu tâm thu ở KLS 2 bờ phải xương ức:* Hẹp van động mạch chủ.
  - *Rung miêu tâm trương dọc bờ trái xương ức:* Hở van động mạch chủ.
- **Dấu Harzer (+):** Thất phải to dãn đập ở vùng hố dưới mũi ức.
- **Dấu nảy trước ngực:** Do dày thành trước thất phải.

#### Nghe tim (Phân tích 6 đặc điểm âm thổi)

Khi nghe thấy âm thổi ở tim, bắt buộc phải phân tích đầy đủ các thuộc tính:

1. **Vị trí nghe rõ nhất:**
   - *Mỏm tim (vùng van 2 lá):* Hở van hai lá, hẹp van hai lá.
   - *KLS 2 bờ phải xương ức (vùng van ĐMC):* Hẹp van động mạch chủ.
   - *KLS 3 bờ trái xương ức (vùng EBS / hở ĐMC):* Hở van động mạch chủ.
   - *KLS 4–5 bờ trái xương ức (vùng van 3 lá):* Hở/hẹp van ba lá, thông liên thất.
   - *KLS 2 bờ trái xương ức (vùng van ĐMP):* Hẹp/hở van động mạch phổi, còn ống động mạch.
2. **Thời gian trong chu chuyển tim (Thì):**
   - *Âm thổi tâm thu:* Giữa T1 và T2 (toàn tâm thu, giữa tâm thu hoặc cuối tâm thu).
   - *Âm thổi tâm trương:* Sau T2 và trước T1.
   - *Âm thổi liên tục:* Kéo dài liên tục từ tâm thu sang tâm trương vượt qua T2 (ví dụ: Còn ống động mạch).
3. **Cường độ (Phân độ Freeman - Levine 6 mức độ):**
   - `1/6`: Âm thổi rất nhỏ, nghe kỹ trong phòng yên tĩnh mới phát hiện.
   - `2/6`: Âm thổi nhỏ nhưng đặt ống nghe vào là nghe thấy ngay.
   - `3/6`: Âm thổi vừa, nghe rõ.
   - `4/6`: Âm thổi lớn, **bắt đầu có rung miêu**.
   - `5/6`: Âm thổi rất lớn, nhấc nhẹ 1 bờ ống nghe vẫn nghe thấy.
   - `6/6`: Âm thổi cực lớn, nhấc ống nghe khỏi thành ngực vẫn nghe thấy.
4. **Hình dạng âm thổi (Shape):**
   - *Dạng tràn (Plateau):* Cường độ hằng định suốt thì tâm thu (Hở van 2 lá, hở van 3 lá, thông liên thất).
   - *Dạng hình trám (Crescendo-Decrescendo / Phun phụt):* Tăng dần rồi giảm dần (Hẹp van ĐMC, hẹp van ĐMP).
   - *Dạng phụt / Giảm dần (Decrescendo):* Cường độ lớn nhất ngay sau T2 rồi nhỏ dần (Hở van ĐMC, hở van ĐMP).
   - *Rù tâm trương (Rumble):* Âm trầm, nghe bằng chuông ở mỏm (Hẹp van hai lá).
5. **Hướng lan:**
   - *Hở van hai lá:* Lan ra nách trái hoặc sau lưng.
   - *Hẹp van động mạch chủ:* Lan dọc lên 2 động mạch cảnh ở cổ.
   - *Hở van động mạch chủ:* Lan dọc bờ trái xương ức xuống mỏm tim.
6. **Nghiệm pháp thay đổi theo hô hấp:**
   - **Nghiệm pháp Carvallo (+):** Âm thổi bên tim phải (hở/hẹp van 3 lá, hẹp/hở van ĐMP) **tăng cường độ khi hít vào sâu** (do tăng lượng máu về tim phải).

#### Các triệu chứng đi kèm cần phát hiện

- **Thay đổi tiếng tim:**
  - *T1 đanh, clac mở van (OS):* Hẹp van hai lá.
  - *T2 mạnh, T2 tách đôi rộng:* Tăng áp động mạch phổi.
  - *Tiếng T3, T4:* Dấu hiệu suy tim hoặc giảm độ giãn thất.
- **Dấu hiệu ngoại biên của Hở van Động mạch chủ nặng:**
  - *Mạch Corrigan:* Mạch nảy mạnh chìm nhanh.
  - *Dấu hiệu Hill:* Huyết áp tâm thu ở chân cao hơn ở tay **`> 60 mmHg`**.
  - *Dấu Musset:* Đầu gật gụ theo nhịp đập tim.
  - *Dấu Quincke:* Nhấp nháy móng tay.
  - *Dấu Duroziez:* Âm thổi đôi ở động mạch đùi.

---

## Cận lâm sàng

Điện tâm đồ (ECG)

- Lớn nhĩ trái / nhĩ phải (Lớn nhĩ trái hay gặp trong hẹp/hở van hai lá).
- Phì đại thất trái / thất phải.
- Rối loạn nhịp: Rung nhĩ (rất hay gặp trong bệnh van hai lá do thấp).

X-quang lồng ngực

- Đánh giá chỉ số tim - lồng ngực (bóng tim to).
- Tăng tuần hoàn phổi, cung động mạch phổi nổi, phù mô kẽ / phù phế nang.

Siêu âm tim (Tiêu chuẩn vàng chẩn đoán)

Là phương tiện cận lâm sàng **quan trọng nhất**:

- Chẩn đoán xác định tổn thương van tim, nguyên nhân và cơ chế (hẹp, hở, sa van, vôi hóa, sùi).
- Đánh giá chính xác mức độ nặng (diện tích lỗ van, chênh áp, phân độ hở van).
- Đánh giá kích thước các buồng tim, chức năng tâm thu thất trái (`EF`), áp lực động mạch phổi (`PAPs`) và huyết khối buồng tim.

---

## Các bước tiếp cận âm thổi ở tim để chẩn đoán bệnh van tim

### Bước 1: Âm thổi này là Thực thể hay Cơ năng?

**Âm thổi cơ năng (Lành tính):** Âm thổi tâm thu, cường độ **`≤ 2/6`**, dạng giữa tâm thu, nghe ngắn, không lan, KHÔNG kèm triệu chứng bệnh tim khác, ECG và X-quang bình thường.

**Âm thổi thực thể:** TẤT CẢ âm thổi tâm trương hoặc liên tục; âm thổi tâm thu cường độ **`≥ 3/6`** hoặc có rung miêu; âm thổi toàn tâm thu/cuối tâm thu; hoặc có kèm triệu chứng bệnh tim khác.

### Bước 2: Xác định Âm thổi thực thể do tổn thương van nào?

Phối hợp **Vị trí + Thì + Hình dạng + Hướng lan**:

| Vị trí nghe rõ      | Thì tâm thu                                            | Thì tâm trương                                            |
| :------------------ | :----------------------------------------------------- | :-------------------------------------------------------- |
| **Mỏm tim**         | **Hở van hai lá** (Dạng tràn, lan nách).               | **Hẹp van hai lá** (Rù tâm trương, T1 đanh, clac mở van). |
| **KLS 2 bờ phải**   | **Hẹp van động mạch chủ** (Dạng hình trám, lan cổ).    | —                                                         |
| **KLS 3 bờ trái**   | —                                                      | **Hở van động mạch chủ** (Dạng phụt, decrescendo).        |
| **KLS 4–5 bờ trái** | **Hở van ba lá** (Carvallo [+]) / **Thông liên thất**. | **Hẹp van ba lá** (Rù tâm trương, Carvallo [+]).          |

### Bước 3: Chẩn đoán nguyên nhân gây tổn thương van

- **Thấp tim:** Hay gặp ở người trẻ/trung niên, tổn thương phối hợp nhiều van.
- **Thoái hóa / Vôi hóa:** Hay gặp ở người lớn tuổi (`> 60 - 70` tuổi).
- **Bẩm sinh:** Van ĐMC 2 lá van, hẹp van ĐMP, còn ống động mạch.
- **Viêm nội tâm mạc nhiễm trùng (IE):** Xuất hiện âm thổi mới hoặc thay đổi tính chất âm thổi cũ kèm sốt.

### Bước 4: Chẩn đoán mức độ nặng của tổn thương van

- **Hẹp ĐMC nặng:** Đau ngực/ngất/khó thở khi gắng sức, âm thổi đạt đỉnh muộn.
- **Hở ĐMC nặng:** Âm thổi toàn tâm trương, hiệu áp rộng, mạch Corrigan rõ.
- **Hẹp hai lá khít:** Rù tâm trương kéo dài, T1 đanh, khoảng cách T2 - Clac mở van ngắn.
- **Hở hai lá nặng:** Âm thổi toàn tâm thu **`≥ 4/6`**, mỏm nảy mạnh, tiếng T3 ở mỏm.

### Bước 5: Chẩn đoán Biến chứng

Tầm soát các biến chứng:

1. **Suy tim** (Suy tim trái / phải / toàn bộ).
2. **Tăng áp động mạch phổi**.
3. **Rung nhĩ** (đặc biệt trong hẹp/hở van hai lá).
4. **Viêm nội tâm mạc nhiễm trùng**.
5. **Thuyên tắc mạch do huyết khối** (đột quỵ, tắc mạch chi).

---

```
                       [ Bệnh nhân có ÂM THỔI Ở TIM ]
                                     |
              +----------------------+----------------------+
              |                                             |
     [ Âm thổi Tâm thu ]                    [ Âm thổi Tâm trương / Liên tục ]
              |                                             |
   +----------+----------+                                  v
   |                     |                            [ SIÊU ÂM TIM ]
[ Độ I, II & ]       [ Độ II trở lên, ]                      |
[ Giữa tâm thu ]     [ Toàn / Cuối tâm thu ]                  v
   |                     |                    [ Khám chuyên khoa Tim mạch ]
   +----------+----------+
              |
   +----------+----------+
   |                     |
[ KHÔNG triệu chứng ] [ CÓ triệu chứng cơ năng / ]
[ cơ năng / thực thể] [ thực thể bệnh tim khác ]
   |                     |
   v                     v
[ ECG & X-quang ]     [ SIÊU ÂM TIM ]
[ ngực bình thường ]     |
   |                     v
   v                  [ Khám chuyên khoa Tim mạch ]
[ Không cần làm gì ]
```

## Tiếng tim

### QUY TRÌNH THĂM KHÁM & MỐC NGUYÊN TẮC KHI NGHE TIM

1. **Các vị trí nghe tim chuẩn (4 ổ van chính):**
   - **Ổ van 2 lá:** Vùng mỏm tim (khoang liên sườn V đường trung đòn trái).
   - **Ổ van 3 lá:** Khoang liên sườn IV – V bờ trái xương ức.
   - **Ổ van Động mạch chủ:** Khoang liên sườn II bờ phải xương ức (và ổ Erb-Botkin ở KLS III bờ trái xương ức).
   - **Ổ van Động mạch phổi:** Khoang liên sườn II bờ trái xương ức.

2. **Kỹ thuật nghe & Bắt mạch kèm:**
   - Dùng **màng ống nghe** cho âm tần số cao (T1, T2, tiếng click, clac, âm thổi tâm thu/tâm trương).
   - Dùng **chuông ống nghe** cho âm tần số thấp (T3, T4, rù tâm trương).
   - **Bắt đồng thời mạch cảnh / mạch quay khi nghe:** Tiếng tim nào trùng với lúc mạch nảy lên là **tiếng T1** (mở đầu kỳ tâm thu).

—

### PHÂN TÍCH BẮT CẶP TIẾNG TIM SINH LÝ BAN ĐẦU (T1 & T2)

#### Tiếng T1 (Bắt đầu kỳ tâm thu)

- **Cơ chế:** Đóng van 2 lá (M1) và van 3 lá (T1).
- **Đặc tính:** Âm trầm, dài (“Bùm”), nghe rõ nhất ở **vùng mỏm tim**.
- **Biến đổi bất thường:**
  - **T1 đanh (Loud T1):** Dấu hiệu điển hình của **Hẹp van 2 lá** (khi lá van còn mềm dẻo) hoặc trạng thái tăng động (sốt, cường giáp, thiếu máu).
  - **T1 mờ / mất (Soft/Absent T1):** Gặp trong **Hở van 2 lá nặng** (lá van bị hư hại/không đóng kín), suy chức năng thất trái nặng, hoặc vôi hóa van nặng.
  - **T1 tách đôi (Split T1):** Van 2 lá và 3 lá đóng không đồng bộ (gặp trong Block nhánh phải - RBBB).

#### Tiếng T2 (Bắt đầu kỳ tâm trương)

- **Cơ chế:** Đóng van động mạch chủ (A2) và van động mạch phổi (P2).
- **Đặc tính:** Âm cao, ngắn, sắc (“Tắc”), nghe rõ nhất ở **vùng đáy tim** (KLS II bờ phải và bờ trái ức).
- **Biến đổi bất thường:**
  - **T2 mạnh / P2 mạnh:** Dấu hiệu của **Tăng áp lực động mạch phổi** (P2 mạnh nghe rõ ở KLS II bờ trái ức) hoặc Tăng huyết áp hệ thống (A2 mạnh).
  - **T2 mờ / mất:** Hẹp van ĐMC nặng, Hẹp van ĐMP nặng.
  - **T2 tách đôi cố định (Fixed splitting):** Tiếng T2 tách đôi ở cả 2 thì hít vào và thở ra, gặp điển hình trong **Thông liên nhĩ (ASD)**.
  - **T2 tách đôi đảo ngược (Paradoxical splitting):** Tách đôi ở thì thở ra, nhập lại ở thì hít vào (gặp trong Block nhánh trái - LBBB, Hẹp van ĐMC nặng).

—

### TIẾP CẬN TIẾNG TIM BẤT THƯỜNG TRONG KỲ TÂM TRƯƠNG (T3 & T4)

#### Tiếng T3 (Tiếng ngựa phi tâm trương / Ventricular Gallop)

- **Thời điểm & Cơ chế:** Xuất hiện ngay **đầu kỳ tâm trương** (ngay sau T2), do dòng máu dồn nhanh từ nhĩ xuống một thất trái dãn to hoặc quá tải thể tích.
- **Âm sắc:** Âm trầm, ngắn, nghe bằng **chuông** tại mỏm tim.
- **Ý nghĩa:** Có thể sinh lý ở trẻ em, người trẻ hoặc phụ nữ mang thai. Ở người > 40 tuổi, **T3 galop là dấu hiệu kinh điển của Suy tim cấp / Suy tim phân suất tống máu giảm (HFrEF)**.

#### Tiếng T4 (Tiếng ngựa phi tiền tâm thu / Atrial Gallop)

- **Thời điểm & Cơ chế:** Xuất hiện **cuối kỳ tâm trương / ngay trước T1**, do tâm nhĩ phải co bóp tống máu vào một tâm thất cứng, kém đàn hồi (dày thất).
- **Âm sắc:** Âm rất trầm, nghe bằng chuông ở mỏm tim.
- **Ý nghĩa:** Luôn là bệnh lý. Gặp trong **Tăng huyết áp lâu năm (dày thất trái)**, **Bệnh cơ tim phì đại**, Bệnh cơ tim thiếu máu cục bộ / Nhồi máu cơ tim. *(Lưu ý: Không bao giờ nghe thấy T4 ở bệnh nhân Rung nhĩ do tâm nhĩ đã mất khả năng co bóp).*

—

### CÁC TIẾNG BẤT THƯỜNG KHÁC (EXTRA HEART SOUNDS)

1. **Clac mở van (Opening Snap - OS):**
   - Tiếng âm cao, ngắn, xuất hiện ngay sau T2 ở đầu kỳ tâm trương.
   - **Đặc trưng của Hẹp van 2 lá** (lá van còn dẻo bật mở ra dưới áp lực nhĩ trái cao).
2. **Tiếng Click phun máu (Ejection Click):**
   - Tiếng âm cao, đanh, xuất hiện ngay sau T1 ở đầu kỳ tâm thu.
   - Gặp trong Hẹp van ĐMC/ĐMP bẩm sinh hoặc dãn gốc động mạch.
3. **Tiếng Click giữa tâm thu (Mid-systolic Click):**
   - Xuất hiện giữa kỳ tâm thu, thường đi kèm âm thổi muộn tâm thu.
   - **Đặc trưng của Hội chứng Sa van 2 lá (Mitral Valve Prolapse)**.
4. **Tiếng Cọ màng ngoài tim (Pericardial Friction Rub):**
   - Tiếng thô ráp, sột soạt, nghe thấy ở cả tâm thu và tâm trương (2 hoặc 3 thì).
   - **Đặc trưng của Viêm màng ngoài tim cấp**.

—

### BẢNG PHÂN LOẠI ÂM THỔI TẠI TIM THƯỜNG GẶP (HEART MURMURS)

Khi phát hiện âm thổi, cần mô tả theo **6 đặc tính**: Vị trí, Thời gian, Cường độ (Levine 1/6 – 6/6), Âm sắc, Hướng lan, và Thay đổi theo hô hấp.

| Bệnh lý van tim | Thời gian âm thổi | Vị trí nghe rõ nhất | Hình dạng / Âm sắc | Hướng lan |
| :— | :— | :— | :— | :— |
| **Hở van 2 lá** | Tâm thu (Tràn toàn tâm thu) | Mỏm tim | Dạng dải đều (plateau), âm sắc cao | Lan ra nách trái |
| **Hẹp van động mạch chủ** | Giữa tâm thu | KLS II bờ phải xương ức | Dạng hình trám (Crescendo-Decrescendo), thô ráp | Lan lên động mạch cảnh 2 bên |
| **Hẹp van 2 lá** | Tâm trương (Rù tâm trương + Nhấn mạnh tiền tâm thu) | Mỏm tim (nghe bằng chuông, nằm nghiêng trái) | Âm trầm, như tiếng ve vỗ cánh / rù | Thường không lan xa |
| **Hở van động mạch chủ** | Đầu tâm trương | KLS III bờ trái ức (ổ Erb) | Dạng giảm dần (Decrescendo), âm sắc cao êm dịu | Lan dọc bờ trái xương ức xuống mỏm |
| **Hở van 3 lá** | Toàn tâm thu | KLS IV - V bờ trái ức | Êm dịu, **tăng lên khi hít vào sâu (Carvallo (+))** | Lan xuống vùng thượng vị |
