## Bảng 1. Xác định hội chứng và mức độ khẩn

```matrix
title: "Xác định hội chứng nhiễm khuẩn hô hấp dưới và mức độ khẩn"
sections:
  - title: "A. Xác định hội chứng"
    columns:
      - { id: tc, label: "Tiêu chuẩn xác định" }
      - { id: gt, label: "Dấu hiệu có giá trị chẩn đoán cao" }
      - { id: pb, label: "Chẩn đoán phân biệt ban đầu" }
    rows:
      - name: "Nhiễm khuẩn hô hấp dưới cấp"
        cells:
          tc:
            - { t: "Bệnh ≤ 21 ngày, thường ho là chính, kèm ≥ 1: khạc đàm, khó thở, khò khè, đau ngực" }
            - { t: "Không có chẩn đoán khác phù hợp" }
          gt:
            - { t: "Hội chứng nhiễm khuẩn kết hợp triệu chứng hô hấp dưới cấp" }
            - { t: "Đàm mủ, đau ngực kiểu màng phổi, khó thở" }
          pb:
            - { t: "Nhiễm virus hô hấp trên, viêm xoang" }
            - { t: "Viêm họng do liên cầu (thường không ho), hen" }
      - name: "Có tổn thương nhu mô (viêm phổi)"
        cells:
          tc:
            - { t: "Ho và ≥ 1: dấu khu trú lồng ngực mới, sốt, khó thở hoặc thở nhanh" }
            - { t: "Kèm hình mờ phổi mới trên X-quang hoặc CT ngực" }
          gt:
            - { t: "Âm phế quản LR+ 3,5; rối loạn tri giác LR+ 3,4; âm phế bào giảm LR+ 2,3" }
            - { t: "Không ho làm giảm khả năng (LR− 0,31); không triệu chứng đơn độc nào đủ xác định hay loại trừ" }
          pb:
            - { t: "Phù phổi cấp, nhồi máu phổi, xuất huyết phổi, xẹp phổi" }
            - { t: "Ung thư, viêm phổi do tia xạ, viêm mạch, viêm phổi tăng eosinophil hoặc tổ chức hóa" }
  - title: "B. Tình trạng đe dọa tính mạng"
    columns:
      - { id: nd, label: "Nhận diện", dot: red }
      - { id: dh, label: "Định hướng tiếp theo" }
    rows:
      - name: "Suy hô hấp"
        cells:
          nd:
            - { t: "SpO₂ < 90%, nhịp thở > 30 lần/phút, co kéo cơ hô hấp phụ, không nói được thành câu (TCVĐ)" }
            - { t: "Rối loạn tri giác, xanh tím: nguy cơ ngưng thở (TCVĐ)" }
          dh:
            - { t: "Hỗ trợ hô hấp ngay, khí máu động mạch" }
            - { t: "Đánh giá tiêu chuẩn nhập hồi sức" }
      - name: "Nhiễm khuẩn huyết, sốc nhiễm khuẩn"
        cells:
          nd:
            - { t: "qSOFA ≥ 2 (ngoài hồi sức); SOFA (tại hồi sức)" }
            - { t: "Tụt huyết áp không đáp ứng bù dịch, cần vận mạch; lactate máu tăng" }
          dh:
            - { t: "Cấy máu, lactate, đánh giá chức năng các cơ quan" }
            - { t: "Chuyển hồi sức tích cực" }
      - name: "Tràn dịch màng phổi cận viêm, mủ màng phổi"
        cells:
          nd:
            - { t: "Hội chứng ba giảm, viêm phổi không đáp ứng điều trị" }
          dh:
            - { t: "X-quang, siêu âm; chọc dịch trong 24 giờ" }
            - { t: "pH giảm, glucose < 60 mg/dL gợi ý nhiễm khuẩn màng phổi (Bài 7)" }
      - name: "Áp-xe phổi, viêm não - màng não"
        cells:
          nd:
            - { t: "Áp-xe: triệu chứng kéo dài trên 2 tuần, đàm tăng đột ngột (ộc mủ)" }
            - { t: "Thần kinh trung ương: sốt kéo dài, đổi tri giác, cổ gượng" }
          dh:
            - { t: "Áp-xe: hình ảnh học ngực" }
            - { t: "Viêm não - màng não: chọc dò dịch não tủy" }
  - title: "C. Các trục phân loại"
    columns:
      - { id: nhom, label: "Các nhóm" }
      - { id: yn, label: "Ý nghĩa định hướng" }
    rows:
      - name: "Nơi mắc"
        cells:
          nhom:
            - { t: "Cộng đồng; bệnh viện (sau 48 giờ nhập viện); thở máy (sau 48 giờ đặt nội khí quản)" }
          yn:
            - { t: "Thay đổi phổ tác nhân" }
      - name: "Cơ địa"
        cells:
          nhom:
            - { t: "Không bệnh phổi nền; có bệnh đường thở mạn; suy giảm miễn dịch" }
          yn:
            - { t: "Quyết định bệnh cảnh và tác nhân" }
      - name: "Vị trí tổn thương"
        cells:
          nhom:
            - { t: "Đường thở (viêm phế quản, đợt cấp); nhu mô (viêm phổi)" }
          yn:
            - { t: "Phân biệt bằng hình ảnh học" }
      - name: "Mức độ nặng viêm phổi"
        cells:
          nhom:
            - { t: "Ngoại trú; nội trú; hồi sức tích cực" }
          yn:
            - { t: "Nơi điều trị và tác nhân theo kinh nghiệm" }
```

## Bảng 3. Chẩn đoán phân biệt

```matrix
title: "Viêm phổi cộng đồng và viêm phế quản cấp"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
note: "Ho, khạc đàm và đàm mủ gặp ở cả hai, không giúp phân biệt."
columns:
  - { id: vp, label: "Viêm phổi cộng đồng", dot: red }
  - { id: vpq, label: "Viêm phế quản cấp", dot: blue }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      vp:
        - { k: LS, t: "Ho và ≥ 1: dấu khu trú mới, sốt, khó thở hoặc thở nhanh" }
        - { k: CLS, t: "Bắt buộc có hình mờ phổi mới" }
      vpq:
        - { k: LS, t: "Không bệnh phổi mạn; ho kèm triệu chứng nhiễm khuẩn hô hấp; không chẩn đoán khác phù hợp" }
        - { k: CLS, t: "X-quang (nếu chụp) không tổn thương nhu mô" }
  - name: "Đặc điểm gợi ý"
    cells:
      vp:
        - { k: LS, t: "Sốt cao, lạnh run, đau ngực kiểu màng phổi" }
        - { k: LS, t: "Thở nhanh, ran nổ, âm phế quản" }
      vpq:
        - { k: LS, t: "Viêm hô hấp trên đi trước, sốt nhẹ hoặc không sốt" }
        - { k: LS, t: "Ho thường 1–3 tuần" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      vp:
        - { k: CLS, t: "Không có hình mờ mới làm ít khả năng; lâm sàng nghi mạnh thì chụp CT ngực" }
      vpq:
        - { k: CLS, t: "Có hình mờ phổi mới phù hợp nhiễm khuẩn" }
```

```matrix
title: "Viêm phổi trên nền COPD và đợt cấp COPD đơn thuần"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
note: "Tăng khó thở, tăng đàm và đàm mủ gặp ở cả hai, không giúp phân biệt."
columns:
  - { id: vp, label: "Viêm phổi trên nền COPD", dot: red }
  - { id: copd, label: "Đợt cấp COPD", dot: amber }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      vp:
        - { k: LS, t: "Người bệnh COPD có biểu hiện cấp của nhiễm khuẩn hô hấp dưới" }
        - { k: CLS, t: "Hình mờ phổi mới phù hợp nhiễm khuẩn" }
      copd:
        - { k: LS, t: "Triệu chứng nền xấu đi vượt dao động hằng ngày, cần đổi điều trị" }
        - { k: CLS, t: "Bệnh nền: FEV₁/FVC < 0,7 sau thuốc giãn phế quản (Bài 8)" }
  - name: "Đặc điểm gợi ý"
    cells:
      vp:
        - { k: LS, t: "Sốt cao, lạnh run, đau ngực kiểu màng phổi" }
        - { k: LS, t: "Ran nổ khu trú, âm phế quản" }
      copd:
        - { k: LS, t: "Khò khè, ran rít ngáy lan tỏa hai bên, thở ra kéo dài" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      vp:
        - { k: CLS, t: "Không có hình mờ mới so với phim cũ (khí phế thũng làm giảm độ nhạy X-quang)" }
      copd:
        - { k: CLS, t: "Có hình mờ mới: xếp vào viêm phổi, không còn là đợt cấp đơn thuần" }
```

```matrix
title: "Viêm phổi cộng đồng và phù phổi cấp do tim"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
note: "Khó thở, ran nổ và hình mờ phổi gặp ở cả hai. Hai bệnh có thể cùng tồn tại, vì nhiễm khuẩn là yếu tố thúc đẩy suy tim cấp."
columns:
  - { id: vp, label: "Viêm phổi cộng đồng", dot: red }
  - { id: ppc, label: "Phù phổi cấp do tim", dot: red }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      vp:
        - { k: CLS, t: "Hình mờ phổi mới phù hợp nhiễm khuẩn, kèm lâm sàng phù hợp" }
      ppc:
        - { k: CLS, t: "NT-proBNP > 450 (< 50 tuổi), > 900 (50–75), > 1.800 pg/mL (> 75) ở người khó thở cấp (Bài 3)" }
        - { k: CLS, t: "Siêu âm tim có bất thường cấu trúc hoặc chức năng (Bài 3)" }
  - name: "Đặc điểm gợi ý"
    cells:
      vp:
        - { k: LS, t: "Sốt, lạnh run, đàm mủ, đau ngực kiểu màng phổi" }
        - { k: CLS, t: "Đông đặc khu trú, bạch cầu trung tính tăng" }
      ppc:
        - { k: LS, t: "Gallop T3 (LR+ 11), phản hồi bụng - tĩnh mạch cảnh (LR+ 6,4) (Bài 3)" }
        - { k: CLS, t: "Bóng tim to, tái phân bố tuần hoàn phổi, đường Kerley B" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      vp:
        - { k: CLS, t: "Không có hình mờ nhu mô (lưu ý âm tính giả giai đoạn sớm)" }
      ppc:
        - { k: CLS, t: "BNP < 100 pg/mL trong khó thở cấp: suy tim ít khả năng (TCVĐ)" }
        - { k: CLS, t: "NT-proBNP < 300 pg/mL trong bối cảnh cấp*" }
```

```matrix
title: "Viêm phổi cộng đồng và thuyên tắc phổi có nhồi máu phổi"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
note: "Sốt, ho ra máu, đau ngực kiểu màng phổi và tăng bạch cầu có thể gặp ở cả hai."
columns:
  - { id: vp, label: "Viêm phổi cộng đồng", dot: red }
  - { id: ttp, label: "Thuyên tắc phổi", dot: red }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      vp:
        - { k: CLS, t: "Hình mờ phổi mới phù hợp nhiễm khuẩn, kèm lâm sàng phù hợp" }
      ttp:
        - { k: CLS, t: "Huyết khối trên CT mạch máu phổi có cản quang (TCVĐ)" }
  - name: "Đặc điểm gợi ý"
    cells:
      vp:
        - { k: LS, t: "Sốt cao, lạnh run, đàm mủ" }
      ttp:
        - { k: LS, t: "Khó thở đột ngột; bất động, hậu phẫu, ung thư, sưng một chân" }
        - { k: CLS, t: "Giảm oxy máu bất thường dù X-quang gần bình thường (Bài 6)" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      vp:
        - { k: CLS, t: "Không có hình mờ nhu mô (lưu ý âm tính giả giai đoạn sớm)" }
      ttp:
        - { k: CLS, t: "Wells < 2 (nguy cơ thấp) và D-dimer âm tính (TCVĐ)" }
        - { k: CLS, t: "D-dimer dương tính không khẳng định; nguy cơ trung bình hoặc cao không dùng D-dimer để loại trừ (TCVĐ)" }
```

## Bảng 4. Trình tự chẩn đoán và kết luận

```matrix
title: "Trình tự chẩn đoán dùng khi làm bệnh án"
note: "Mẫu câu: Viêm phổi (vị trí) mắc phải cộng đồng, nghĩ do (tác nhân), mức độ (nhẹ, trung bình, nặng; CURB-65 … điểm), biến chứng (…), trên cơ địa (bệnh đồng mắc). Đợt cấp: Đợt cấp COPD, Anthonisen loại …, yếu tố thúc đẩy (nhiễm khuẩn hô hấp dưới), nhóm (A, B, C, D), biến chứng (…)."
sections:
  - title: "A. Trình tự từng bước"
    columns:
      - { id: pt, label: "Phương tiện" }
      - { id: cc, label: "Căn cứ quyết định" }
      - { id: ghi, label: "Ghi vào chẩn đoán" }
    rows:
      - name: "1. Xác định hội chứng"
        cells:
          pt:
            - { t: "Hỏi bệnh, khám" }
          cc:
            - { t: "Hội chứng nhiễm khuẩn và triệu chứng hô hấp dưới" }
          ghi:
            - { t: "Nhiễm khuẩn hô hấp dưới" }
      - name: "2. Diễn tiến"
        cells:
          pt:
            - { t: "Thời điểm khởi phát, bệnh phổi sẵn có" }
          cc:
            - { t: "Cấp khi ≤ 21 ngày; đợt cấp trên nền mạn" }
          ghi:
            - { t: "Cấp, hoặc đợt cấp" }
      - name: "3. Phân thể"
        cells:
          pt:
            - { t: "X-quang ngực, CT khi cần; tiền căn" }
          cc:
            - { t: "Hình mờ mới: viêm phổi" }
            - { t: "Không hình mờ: viêm phế quản, cúm, hoặc đợt cấp theo bệnh nền" }
          ghi:
            - { t: "Tên thể bệnh, vị trí tổn thương" }
      - name: "4. Mức độ"
        cells:
          pt:
            - { t: "Sinh hiệu, SpO₂, urea, khí máu" }
          cc:
            - { t: "CURB-65 hoặc PSI; ATS/IDSA hoặc SMART-COP" }
            - { t: "Đợt cấp COPD: Anthonisen, mức suy hô hấp" }
          ghi:
            - { t: "Mức độ nặng, điểm số" }
      - name: "5. Biến chứng"
        cells:
          pt:
            - { t: "Khám, khí máu, siêu âm, cấy máu" }
          cc:
            - { t: "Suy hô hấp, tràn dịch hoặc mủ màng phổi, nhiễm khuẩn huyết, áp-xe" }
          ghi:
            - { t: "Biến chứng cụ thể" }
      - name: "6. Bệnh nguyên"
        cells:
          pt:
            - { t: "Dịch tễ, cơ địa, vi sinh" }
          cc:
            - { t: "Vi sinh dương tính phù hợp; chưa có thì theo mức độ và yếu tố nguy cơ" }
          ghi:
            - { t: "«Do …» hoặc «nghĩ do …»" }
      - name: "7. Yếu tố thuận lợi, thúc đẩy"
        cells:
          pt:
            - { t: "Tiền căn, thói quen" }
          cc:
            - { t: "Hút thuốc, nghiện rượu, hít sặc, tắc phế quản, giãn phế quản, kháng sinh trong 90 ngày" }
          ghi:
            - { t: "Yếu tố thúc đẩy" }
      - name: "8. Bệnh đồng mắc"
        cells:
          pt:
            - { t: "Tiền căn, hồ sơ cũ, xét nghiệm thường quy" }
          cc:
            - { t: "Ung thư, bệnh gan, suy tim, bệnh mạch máu não, bệnh thận, đái tháo đường, COPD" }
          ghi:
            - { t: "«Trên cơ địa …»" }
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: gy, label: "Gợi ý lâm sàng và dịch tễ" }
      - { id: xn, label: "Cận lâm sàng" }
    rows:
      - name: "Vi khuẩn điển hình"
        cells:
          gy:
            - { t: "Khởi phát cấp, sốt cao, đau ngực kiểu màng phổi, đàm mủ" }
          xn:
            - { t: "Soi nhuộm Gram và cấy đàm, cấy máu, cấy dịch màng phổi" }
            - { t: "CRP, procalcitonin (không dùng đơn độc để quyết định kháng sinh)" }
      - name: "Vi khuẩn không điển hình"
        cells:
          gy:
            - { t: "Lymphô bào có thể tăng; hạ natri máu gợi ý Legionella" }
          xn:
            - { t: "Huyết thanh chẩn đoán" }
            - { t: "PCR; kháng nguyên Legionella trong nước tiểu*" }
      - name: "Virus"
        cells:
          gy:
            - { t: "Mùa dịch, tiếp xúc, triệu chứng toàn thân; giảm lymphô bào" }
          xn:
            - { t: "Xét nghiệm nhanh hoặc RT-PCR*" }
      - name: "Lao"
        cells:
          gy:
            - { t: "Diễn tiến mạn, vùng lưu hành cao; tổn thương thùy trên, giữa (có thể khác ở người suy giảm miễn dịch)" }
          xn:
            - { t: "AFB đàm, PCR lao, cấy (Bài 6)" }
      - name: "Hít sặc, áp-xe, tác nhân cơ hội"
        cells:
          gy:
            - { t: "Hít sặc, tạo hang; suy giảm miễn dịch, tiếp xúc chất thải dơi, chim" }
          xn:
            - { t: "CT ngực; soi cấy bệnh phẩm đường hô hấp dưới (vi khuẩn, nấm)" }
            - { t: "Nội soi phế quản khi nghi tắc nghẽn hoặc không đáp ứng*" }
```

### Ghi chú

**Nguồn:** Bài 9, bổ sung Bài 3, 6, 7, 8 và TCVĐ Bài 3.

**Điểm cần đối chiếu trong tài liệu**

- Bài 9 viết tiêu chuẩn sốc theo Sepsis-3 là cần vận mạch «hoặc» tăng lactate. Định nghĩa gốc yêu cầu cả hai: vận mạch để giữ huyết áp trung bình ≥ 65 mmHg và lactate > 2 mmol/L sau bù đủ dịch.*
- Ngưỡng NT-proBNP < 125 pg/mL ở Bài 3 không nên dùng để loại trừ trong bối cảnh cấp.*

**Cần kiểm chứng**

- Bảng 3, phù phổi cấp, hàng Tiêu chuẩn loại trừ: NT-proBNP < 300 pg/mL.
- Bảng 4, mục B: kháng nguyên *Legionella* trong nước tiểu, xét nghiệm virus, chỉ định nội soi phế quản.

**Cặp chưa lập:** viêm phổi với lao phổi, ung thư phổi và viêm phổi tổ chức hóa.

**Bước tiếp theo:** có thể làm tiếp hội chứng tắc nghẽn hô hấp dưới (Bài 8) hoặc tràn dịch màng phổi (Bài 7).

## Ý nghĩa CLS

```matrix
title: "Bảng 5. Cận lâm sàng theo vai trò: nhiễm khuẩn hô hấp dưới cấp tính mắc phải trong cộng đồng"
filters: [cls]
layout: { head: 92, min: 640 }
sections:
  - title: "1. Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Bạch cầu"
        cells:
          y:
            - { cls: pb, t: "Vi khuẩn, virus hay không điển hình? Tăng, neutrophil ưu thế → nghiêng về vi khuẩn; giảm lympho → cúm, SARS-CoV-2; tăng lympho → có thể Mycoplasma, Chlamydia, Coxiella" }
            - { cls: td, t: "Nặng đến đâu? < 4.000/mm³ → 1 tiêu chuẩn phụ ICU (ATS/IDSA); < 4.000 hoặc > 12.000/mm³ → 1 tiêu chuẩn SIRS" }
          thay:
            - "Người cao tuổi, suy giảm miễn dịch có thể không tăng bạch cầu"
            - "Viêm phổi do virus có thể có bạch cầu bình thường"
      - name: "Tiểu cầu"
        cells:
          y:
            - { cls: td, t: "Có tiêu chuẩn nặng? < 100.000/mm³ → 1 tiêu chuẩn phụ ICU (ATS/IDSA)" }
          thay: "chưa nêu"
      - name: "Hồng cầu (Hct)"
        cells:
          y:
            - { cls: td, t: "Tăng nguy cơ tử vong? Hct < 30% → cộng 10 điểm PSI" }
          thay: "chưa nêu"
  - title: "2. Đánh giá chức năng gan"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "AST, ALT, phosphatase kiềm, bilirubin"
        cells:
          y:
            - { cls: td, t: "Có ảnh hưởng ngoài phổi? Tăng → gặp được trong viêm phổi; kèm tụt huyết áp → đánh giá suy đa cơ quan do nhiễm khuẩn huyết" }
          thay: "chưa nêu"
      - name: "Albumin"
        cells:
          y:
            - { cls: td, t: "Có cần hồi sức? < 3,5 g/dL → cộng 1 điểm SMART-COP" }
          thay: "chưa nêu"
  - title: "3. Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Urea máu (BUN)"
        cells:
          y:
            - { cls: td, t: "Nơi điều trị nào? Urea > 7 mmol/L → 1 điểm CURB-65; BUN ≥ 20 mg/dL → 1 tiêu chuẩn phụ ICU; BUN > 30 mg/dL → 20 điểm PSI" }
          thay: "chưa nêu"
      - name: "Natri máu"
        cells:
          y:
            - { cls: td, t: "Tăng nguy cơ tử vong? Na < 130 mmol/L → cộng 20 điểm PSI" }
            - { cls: pb, t: "Có gợi ý Legionella? Hạ natri do tiết ADH không thích hợp → nghĩ thêm Legionella, không đủ xác định tác nhân" }
          thay: "chưa nêu"
  - title: "4. Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "X-quang ngực thẳng"
        cells:
          y:
            - { cls: cd, t: "Có viêm phổi không? Hình mờ phổi mới (đông đặc có khí phế quản đồ, kính mờ, mô kẽ) kèm lâm sàng phù hợp → xác định viêm phổi" }
            - { cls: pb, t: "Viêm phế quản hay viêm phổi? Không tổn thương nhu mô → nghiêng viêm phế quản; hình mờ mới trên COPD, giãn phế quản → viêm phổi trên bệnh nền" }
            - { cls: td, t: "Nặng, biến chứng, diễn tiến? Nhiều thùy, tạo hang, tràn dịch → nâng mức độ nặng; so phim theo thời gian" }
          thay:
            - "Độ nhạy 75%: phim bình thường không đủ loại trừ"
            - "Giảm nhạy: khí phế thũng, bóng khí, béo phì, giai đoạn sớm, mất nước, giảm bạch cầu hạt"
            - "Không xác định tác nhân; cải thiện trên phim chậm hơn lâm sàng"
            - "COPD, giãn phế quản: cần phim cũ để so sánh"
      - name: "Cắt lớp vi tính ngực"
        cells:
          y:
            - { cls: cd, t: "Lâm sàng gợi ý nhưng X-quang không rõ? Tổn thương nhu mô nhỏ, COVID-19 sớm → phát hiện viêm phổi bị bỏ sót" }
            - { cls: pb, t: "Có bệnh nền hay chẩn đoán khác? Khảo sát giãn phế quản, khí phế thũng, tổn thương không do nhiễm khuẩn → đổi hướng" }
            - { cls: td, t: "Không đáp ứng lâm sàng? Tìm tổn thương lan rộng, biến chứng → đổi xử trí" }
          thay:
            - "Liều chiếu xạ cao"
      - name: "Siêu âm phổi, màng phổi"
        cells:
          y:
            - { cls: cd, t: "Có đông đặc sát thành ngực? Hữu ích khi khó di chuyển (tụt huyết áp, thở máy) → hỗ trợ xác định" }
            - { cls: td, t: "Có biến chứng màng phổi? Tràn dịch, vách hóa, tràn khí → chọc dịch, dẫn lưu" }
          thay:
            - "Độ nhạy 60-90%, độ đặc hiệu 90%"
            - "Do bác sĩ chuyên khoa thực hiện; hữu ích cho tổn thương sát thành ngực"
  - title: "5. Xét nghiệm"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Khí máu động mạch, SpO₂"
        cells:
          y:
            - { cls: td, t: "Suy hô hấp nặng không? Cần FiO₂ 35% để giữ SpO₂ > 90% hoặc PaO₂ 60 mmHg, hay PaCO₂ > 50 mmHg → hỗ trợ hô hấp" }
            - { cls: td, t: "Cần ICU? PaO₂/FiO₂ ≤ 250 (ATS/IDSA); pH < 7,35 → 2 điểm SMART-COP, 30 điểm PSI" }
            - { cls: td, t: "Điểm oxy? PSI: PaO₂ < 60 mmHg hoặc SpO₂ < 90%; SMART-COP: tuổi ≤ 50 thì PaO₂ < 70 mmHg hoặc SpO₂ ≤ 93%, tuổi > 50 thì PaO₂ < 60 mmHg hoặc SpO₂ ≤ 90%" }
          thay: "chưa nêu"
      - name: "CRP"
        cells:
          y:
            - { cls: pb, t: "Có nghiêng về vi khuẩn? Tăng → ủng hộ, không đủ xác định" }
            - { cls: td, t: "Đáp ứng ra sao? Theo xu hướng → đánh giá diễn tiến" }
            - { cls: td, t: "Viêm phế quản cấp có cần kháng sinh? > 50 mg/L → xem xét kháng sinh" }
          thay:
            - "Không dựa đơn độc để bắt đầu hay ngưng kháng sinh"
      - name: "Procalcitonin"
        cells:
          y:
            - { cls: pb, t: "Có nghiêng về vi khuẩn? Tăng → ủng hộ, thường được cho là đặc hiệu hơn CRP" }
            - { cls: td, t: "Diễn tiến ra sao? Theo xu hướng, đọc cùng lâm sàng" }
          thay:
            - "ATS 2019 không khuyến cáo dùng để quyết định kháng sinh: chưa xác định điểm cắt"
            - "Chứng cứ còn mâu thuẫn"
      - name: "LDH, ferritin, D-dimer"
        cells:
          y:
            - { cls: td, t: "COVID-19 có tiên lượng nặng? Tăng → theo dõi sát" }
          thay:
            - "Chỉ dấu viêm không đặc hiệu"
      - name: "Lactate máu"
        cells:
          y:
            - { cls: td, t: "Có sốc nhiễm khuẩn? Lactate tăng kèm tụt huyết áp cần vận mạch → hội chẩn hồi sức" }
          thay: "chưa nêu"
      - name: "Đường huyết"
        cells:
          y:
            - { cls: td, t: "Tăng nguy cơ tử vong? Glucose > 250 mg/dL → cộng 10 điểm PSI" }
          thay: "chưa nêu"
      - name: "Soi, nhuộm Gram đàm"
        cells:
          y:
            - { cls: cd, t: "Định hướng tác nhân nào? Hình thái vi khuẩn ưu thế → chọn kháng sinh ban đầu" }
          thay:
            - "Độ nhạy, độ đặc hiệu có giới hạn"
      - name: "Cấy đàm, kháng sinh đồ"
        cells:
          y:
            - { cls: cd, t: "Tác nhân và độ nhạy cảm? Vi khuẩn phù hợp bệnh cảnh → chuyển điều trị đích" }
            - { cls: pb, t: "Lấy mẫu trước liều kháng sinh đầu nếu không làm trễ điều trị*" }
          thay:
            - "Cần thời gian"
            - "COPD ổn định có thể cư trú vi khuẩn: cấy dương chưa chứng minh nhiễm khuẩn"
      - name: "Cấy máu, kháng sinh đồ"
        cells:
          y:
            - { cls: cd, t: "Có vi khuẩn huyết? Mọc tác nhân phù hợp → xác định căn nguyên, chỉnh kháng sinh" }
          thay: "chưa nêu"
      - name: "Huyết thanh vi khuẩn không điển hình"
        cells:
          y:
            - { cls: cd, t: "Có Mycoplasma, Chlamydia, Legionella? Dương tính phù hợp lâm sàng → điều chỉnh kháng sinh" }
          thay: "chưa nêu"
      - name: "Xét nghiệm virus (PCR, test nhanh)"
        cells:
          y:
            - { cls: cd, t: "Cúm hay COVID-19? Dương tính trong bối cảnh dịch tễ → cách ly, xét thuốc kháng virus*" }
          thay: "chưa nêu"
      - name: "Kháng nguyên nước tiểu"
        cells:
          y:
            - { cls: cd, t: "Có phế cầu hoặc Legionella? Dương tính → định hướng điều trị đích*" }
          thay: "chưa nêu"
      - name: "Phân tích dịch màng phổi"
        cells:
          y:
            - { cls: cd, t: "Cần đặt dẫn lưu? Một trong: mủ, nhuộm hoặc cấy dương, glucose < 60 mg/dL, pH < 7,2, LDH > 1.000 U/L, vách hóa → đặt ống dẫn lưu" }
            - { cls: pb, t: "Có nghĩ lao? Dịch tiết, lympho ưu thế, ADA > 40 U/L → tìm lao" }
          thay:
            - "ADA cũng tăng trong cận viêm, mủ màng phổi"
            - "Glucose thấp có thể không do nhiễm khuẩn (thấp khớp)"
      - name: "Dịch não tủy"
        cells:
          y:
            - { cls: cd, t: "Có viêm não – màng não? Sốt kéo dài, đổi tri giác, cổ gượng → chọc dò xác định" }
          thay: "chưa nêu"
      - name: "Hô hấp ký (FEV₁)"
        cells:
          y:
            - { cls: pb, t: "Đợt cấp COPD phức tạp không? FEV₁ < 50% dự đoán → nghĩ tác nhân kháng thuốc" }
          thay: "chưa nêu"
```

## Nhận bệnh và theo dõi

### A. Rà soát chẩn đoán chuyển đến

1. Có đúng nhiễm khuẩn hô hấp dưới cấp (≤ 21 ngày)? → Bảng 1, mục A
2. Có suy hô hấp, sốc, rối loạn tri giác? → Bảng 1, mục B (xử trí ngay)
3. Thể nào: viêm phế quản, viêm phổi, cúm/COVID-19, đợt cấp COPD hay giãn phế quản? → Bảng 2
4. Mức độ lúc khởi phát và hiện tại? → Bảng 2, Bảng 5
5. Tác nhân là gì, mẫu lấy trước hay sau kháng sinh? → Bảng 5
6. Có bệnh giống viêm phổi bị bỏ sót? → Bảng 3
7. Bệnh đồng mắc, nguy cơ kháng thuốc, mốc khởi phát và liều kháng sinh đầu? → Bảng 4

### B. Bảng 1

```matrix
title: "Bảng 1. Rà soát bất thường khi nhận bệnh"
layout: { head: 92, min: 640 }
sections:
  - title: "Lâm sàng"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Sinh hiệu, nước tiểu"
        cells:
          do:
            - "Nhiệt độ, mạch, nhịp thở giảm dần"
            - "Huyết áp ổn định, giảm nhu cầu vận mạch"
          bat:
            - "Tụt huyết áp không đáp ứng bù dịch: vận mạch, hội chẩn hồi sức ngay"
            - "Sốt kéo dài hoặc sốt trở lại"
          nghi:
            - "Bệnh: nhiễm khuẩn huyết, sốc nhiễm khuẩn"
            - "Bệnh: mủ màng phổi, áp xe phổi"
            - "Điều trị: sốt do thuốc*"
      - name: "Triệu chứng chính"
        cells:
          do:
            - "Ho, đàm, khó thở, đau ngực giảm"
            - "Viêm phế quản cấp: ho còn trong 1-3 tuần chưa phải thất bại"
          bat:
            - "Khó thở tăng: đo SpO₂, khí máu ngay"
            - "Đàm tăng đột ngột, ộc mủ, ho ra máu"
          nghi:
            - "Bệnh: tổn thương lan rộng, áp xe phổi"
            - "Bệnh: chẩn đoán khác (phù phổi, nhồi máu phổi)"
            - "Điều trị: quá tải dịch*"
      - name: "Dấu khám"
        cells:
          do:
            - "Ran nổ giảm, hết co kéo cơ hô hấp phụ"
          bat:
            - "Cổ gượng, đổi tri giác: hội chẩn, đánh giá chọc dò dịch não tủy ngay"
            - "Gõ đục, giảm âm phế bào mới hoặc tăng: siêu âm màng phổi"
          nghi:
            - "Bệnh: viêm não – màng não"
            - "Bệnh: tràn dịch cận viêm, mủ màng phổi"
      - name: "Ống thông, dẫn lưu"
        cells:
          do:
            - "Dịch dẫn lưu giảm, trong dần*"
          bat:
            - "Còn sốt, còn dịch dù ống ngưng ra: kiểm ống, siêu âm, hội chẩn ngoại"
            - "Chân đường truyền đỏ, đau*"
          nghi:
            - "Bệnh: ổ mủ vách hóa"
            - "Điều trị: ống tắc hoặc lệch*"
            - "Điều trị: nhiễm khuẩn catheter*"
      - name: "Hô hấp, cơ quan khác"
        cells:
          do:
            - "SpO₂ cải thiện, giảm nhu cầu oxy"
            - "Tri giác về mức nền"
          bat:
            - "Cần tăng FiO₂, lơ mơ: khí máu, hội chẩn ICU ngay"
            - "Khó thở, đau ngực đột ngột: loại tràn khí, thuyên tắc phổi ngay*"
            - "Tiêu chảy mới hoặc tăng: xét nghiệm Clostridioides difficile*"
          nghi:
            - "Bệnh: suy hô hấp tiến triển"
            - "Bệnh: triệu chứng tiêu hóa của viêm phổi"
            - "Điều trị: viêm đại tràng do kháng sinh*"
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Bạch cầu"
        cells:
          do:
            - "Bạch cầu, neutrophil dần về bình thường"
          bat:
            - "< 4.000/mm³: đánh giá ngay tiêu chuẩn ICU"
            - "Tăng trở lại hoặc không giảm"
          nghi:
            - "Bệnh: nhiễm khuẩn huyết, ổ mủ, tác nhân chưa bao phủ"
            - "Điều trị: giảm bạch cầu do thuốc*"
      - name: "Tiểu cầu, Hct"
        cells:
          do:
            - "Tiểu cầu hồi phục, Hct ổn định"
          bat:
            - "Tiểu cầu < 100.000/mm³ hoặc giảm dần: đánh giá nhiễm khuẩn huyết ngay"
            - "Hct giảm"
          nghi:
            - "Bệnh: nhiễm khuẩn huyết"
            - "Điều trị: pha loãng do dịch, giảm tiểu cầu do thuốc*"
  - title: "Đánh giá chức năng gan"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Men gan, bilirubin"
        cells:
          do:
            - "Giảm dần so với trước"
          bat:
            - "Tăng mới hoặc tăng dần"
          nghi:
            - "Bệnh: suy đa cơ quan"
            - "Điều trị: độc gan do thuốc*"
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Urea, creatinine"
        cells:
          do:
            - "Giảm về mức nền"
          bat:
            - "Tăng dần: đánh giá huyết động và xem lại liều thuốc ngay*"
          nghi:
            - "Bệnh: suy thận trong nhiễm khuẩn huyết"
            - "Điều trị: độc thận do aminoglycoside, vancomycin*"
      - name: "Natri"
        cells:
          do:
            - "Về bình thường"
          bat:
            - "< 130 mmol/L hoặc giảm dần"
          nghi:
            - "Bệnh: tiết ADH không thích hợp, lưu ý Legionella"
            - "Điều trị: rối loạn do dịch truyền*"
  - title: "Hình ảnh học"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "X-quang ngực"
        cells:
          do:
            - "Tổn thương thu hẹp; chậm hơn lâm sàng"
          bat:
            - "Dịch mới: siêu âm, chọc dịch trong 24 giờ"
            - "Lan thêm thùy, tạo hang: làm cắt lớp vi tính"
          nghi:
            - "Bệnh: biến chứng, tác nhân kháng thuốc, sai chẩn đoán"
            - "Điều trị: tràn khí sau thủ thuật*"
      - name: "Siêu âm, cắt lớp vi tính"
        cells:
          do:
            - "Ổ đông đặc, lượng dịch giảm"
          bat:
            - "Dịch vách hóa: dẫn lưu, hội chẩn sớm"
          nghi:
            - "Bệnh: mủ màng phổi, áp xe phổi"
  - title: "Xét nghiệm"
    columns:
      - { id: do, label: "Đang đỡ" }
      - { id: bat, label: "Bất thường cần bắt" }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "CRP, procalcitonin"
        cells:
          do:
            - "Giảm so với đỉnh"
          bat:
            - "Tăng lại hoặc không giảm, đọc cùng lâm sàng"
          nghi:
            - "Bệnh: ổ nhiễm chưa kiểm soát"
            - "Điều trị: bội nhiễm*"
      - name: "Khí máu, lactate"
        cells:
          do:
            - "PaO₂/FiO₂ tăng, lactate giảm*"
          bat:
            - "pH < 7,35, PaO₂/FiO₂ ≤ 250 hoặc lactate tăng: hội chẩn ICU ngay"
          nghi:
            - "Bệnh: suy hô hấp, sốc nhiễm khuẩn"
            - "Điều trị: tăng CO₂ do thở oxy ở người bệnh COPD*"
      - name: "Vi sinh"
        cells:
          do:
            - "Cấy máu lại âm tính nếu trước đó dương*"
          bat:
            - "Kháng thuốc đang dùng: đổi theo kháng sinh đồ ngay"
          nghi:
            - "Điều trị: phác đồ chưa bao phủ"
            - "Bệnh: vi khuẩn cư trú ở COPD, cần đối chiếu lâm sàng"
```

## C. Bảng 2

```matrix
title: "Bảng 2. Không đỡ và rà phác đồ"
sections:
  - title: "1. Vì sao không đỡ"
    columns:
      - { id: goi, label: "Gợi ý" }
      - { id: viec, label: "Việc cần làm" }
    rows:
      - name: "Sai chẩn đoán"
        cells:
          goi:
            - "Diễn tiến, hình ảnh không phù hợp nhiễm khuẩn"
          viec:
            - "Xét phù phổi, nhồi máu phổi, xuất huyết phổi, ung thư, xẹp phổi"
            - "Xét viêm phổi tổ chức hóa, tăng eosinophil, viêm mạch; làm cắt lớp vi tính"
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          goi:
            - "Pseudomonas, MRSA, Burkholderia pseudomallei (đái tháo đường, mùa mưa)"
            - "Lao, nấm, virus; hít sặc, tắc nội phế quản"
          viec:
            - "Đối chiếu vi sinh, lấy lại bệnh phẩm"
            - "Nghi tắc: cắt lớp vi tính, hội chẩn nội soi phế quản*"
      - name: "Biến chứng mới"
        cells:
          goi:
            - "Sốt dai dẳng, đàm mủ tăng đột ngột, đau ngực, đổi tri giác"
          viec:
            - "Siêu âm, chọc dịch màng phổi sớm"
            - "Tìm áp xe; chọc dò dịch não tủy khi nghi"
      - name: "Điều trị chưa đủ"
        cells:
          goi:
            - "Dùng trễ, chưa bao phủ tác nhân, liều thấp, không uống được"
          viec:
            - "Kiểm giờ liều đầu, liều, đường dùng, tuân trị"
  - title: "2. Rà phác đồ"
    columns:
      - { id: kiem, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          kiem:
            - "Bệnh phẩm, ổ mủ, tắc nghẽn đường thở"
          sua:
            - "Dịch màng phổi mủ, vi sinh dương, glucose < 60 mg/dL, pH < 7,2, LDH > 1.000 U/L hoặc vách hóa: đặt ống dẫn lưu"
            - "Đặt ống dẫn lưu thất bại: hội chẩn ngoại khoa ngay"
      - name: "Thuốc chính"
        cells:
          kiem:
            - "Phác đồ hợp nơi điều trị và yếu tố nguy cơ"
            - "Viêm phổi: liều đầu trong 8 giờ; có sốc: trong 1 giờ"
          sua:
            - "Có kháng sinh đồ phù hợp bệnh cảnh: chuyển điều trị đích"
            - "Ngoại trú nghi không điển hình: dùng macrolide (azithromycin, clarithromycin)"
            - "Dị ứng betalactam: thay fluoroquinolone hô hấp"
            - "Nghi phế cầu kháng thuốc: dùng betalactam liều cao"
            - "Nội trú thường đang chỉ dùng betalactam: phối hợp macrolide hoặc quinolone hô hấp"
            - "ICU: betalactam phổ rộng hoặc ertapenem phối hợp macrolide hoặc quinolone hô hấp tĩnh mạch"
            - "Có nguy cơ Pseudomonas hoặc MRSA mà chưa bao phủ: thêm thuốc bao phủ"
            - "Nhiễm khuẩn màng phổi đang dùng aminoglycoside: ngưng, thay thuốc; chưa bao phủ kỵ khí: bổ sung"
            - "Đợt cấp COPD nhẹ, không viêm phổi: ngưng kháng sinh"
            - "Viêm phế quản cấp không có chỉ định kháng sinh: ngưng"
      - name: "Dịch, hỗ trợ cơ quan"
        cells:
          kiem:
            - "Oxy, thông khí, huyết động, cân bằng dịch"
          sua:
            - "Giảm oxy máu: tăng hỗ trợ oxy, làm lại khí máu"
            - "Tụt huyết áp không đáp ứng bù dịch: dùng vận mạch, chuyển ICU"
            - "Tăng CO₂ kèm toan: hội chẩn hồi sức, đánh giá thông khí hỗ trợ*"
      - name: "Thuốc nền, tương tác"
        cells:
          kiem:
            - "Corticoid, thuốc ức chế miễn dịch, kháng sinh trong 90 ngày, chức năng thận"
          sua:
            - "Suy thận: chỉnh liều thuốc thải qua thận*"
            - "Macrolide hoặc quinolone kèm thuốc kéo dài QT: đo ECG, đổi thuốc nếu QT dài*"
            - "Suy giảm miễn dịch: mở rộng tìm tác nhân cơ hội, hội chẩn*"
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          kiem:
            - "Chọc dịch, dẫn lưu, kết quả còn chờ"
          sua:
            - "Dịch do viêm phổi chưa được chọc: chọc trong 24 giờ"
            - "Đặt ống dẫn lưu mà chưa có phim kiểm tra: chụp X-quang ngực"
      - name: "Mốc và người quyết định"
        cells:
          kiem:
            - "Ngày khởi phát, giờ liều đầu, bác sĩ phụ trách"
          sua:
            - "Đạt 1 tiêu chuẩn chính hoặc ≥ 3 tiêu chuẩn phụ ATS/IDSA: chuyển ICU ngay"
```

### Ghi chú

**Nguồn:** Bài 9 (chẩn đoán), bài Tiếp cận điều trị nhiễm khuẩn hô hấp dưới, và phần tràn dịch màng phổi của hai giáo trình.

**Chỗ cần đối chiếu:**

- Đợt cấp COPD phức tạp: Bài 9 ghi tuổi > 65, ≥ 4 đợt/năm, kháng sinh trong 90 ngày. Bài điều trị ghi ≥ 65, ≥ 3 đợt/năm, 3 tháng. Khi rà kháng sinh, mình tạm chọn bài điều trị.
- Câu về FiO₂, PaO₂, PaCO₂ trong Bài 9 viết không rõ; Bảng 5 là cách mình hiểu.
- Sốc nhiễm khuẩn: Bài 9 ghi tụt huyết áp dù vận mạch «hoặc» tăng lactate. Theo Sepsis-3 cần cả cần vận mạch để giữ huyết áp trung bình ≥ 65 mmHg và lactate > 2 mmol/L*.
- CURB-65 trong bài ghi tuổi > 65; bản gốc là ≥ 65*.
- Đáp án câu 3 xem soi Gram không phù hợp với *M. catarrhalis*, trong khi vi khuẩn này thấy được trên phết Gram*.

**Cần kiểm chứng:** các mục có dấu * tại Bảng 5 (cấy đàm, xét nghiệm virus, kháng nguyên nước tiểu), Bảng 1 và Bảng 2 của phần nhận bệnh.

**Chưa nêu:** thời điểm đánh giá đáp ứng và thời gian dùng kháng sinh.

**Bước tiếp:** nên đối chiếu số bảng ở mục A với Bảng 1-4 bạn đang lưu.