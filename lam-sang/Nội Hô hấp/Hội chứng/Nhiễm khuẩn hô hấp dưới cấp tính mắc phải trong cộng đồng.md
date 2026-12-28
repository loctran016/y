```matrix
title: "Nhiễm khuẩn hô hấp dưới cấp mắc phải trong cộng đồng (người lớn): phân thể và tiêu chuẩn chẩn đoán"
tabs:
  - label: "Không bệnh phổi nền"
    sub: "Viêm phổi, cúm và COVID-19, viêm phế quản"
    caption: "Nhiễm khuẩn hô hấp dưới cấp: bệnh ≤ 21 ngày, thường ho là chính, kèm ≥ 1 triệu chứng hô hấp dưới khác (khạc đàm, khó thở, khò khè, đau ngực), không có chẩn đoán khác phù hợp. Hội chứng đáp ứng viêm toàn thân: ≥ 2/4 tiêu chuẩn (nhiệt độ < 36 hoặc > 38 °C; nhịp tim > 90 lần/phút; nhịp thở > 20 lần/phút; bạch cầu < 4.000 hoặc > 12.000/mm³)."
    columns:
      - { id: vp, label: "Viêm phổi cộng đồng", dot: red, highlight: true }
      - { id: cum, label: "Cúm và COVID-19", dot: amber }
      - { id: vpq, label: "Viêm phế quản cấp", dot: blue }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          vp:
            - { t: "Sốt cao, lạnh run, ho đàm đục hoặc lẫn máu, khó thở, đau ngực kiểu màng phổi" }
            - { t: "Người cao tuổi: có thể chỉ rối loạn tri giác" }
          cum:
            - { t: "Cúm: sốt, ho, đau họng, đau đầu, đau cơ trong mùa dịch" }
            - { t: "COVID-19: ho, sốt, khó thở kèm yếu tố dịch tễ" }
          vpq:
            - { t: "Ho nổi bật, nặng và kéo dài hơn cảm lạnh, thường 1–3 tuần" }
            - { t: "Triệu chứng viêm hô hấp trên; sốt nhẹ hoặc không sốt" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          vp:
            - { t: "Sốc nhiễm khuẩn, suy hô hấp, suy đa cơ quan" }
            - { t: "qSOFA ≥ 2/3: nhịp thở ≥ 22 lần/phút, thay đổi tri giác, huyết áp tâm thu < 100 mmHg" }
          cum:
            - { t: "Khó thở, SpO₂ giảm: nghĩ viêm phổi do virus" }
            - { t: "COVID-19: CRP, LDH, ferritin, D-dimer tăng gợi ý tiên lượng nặng" }
          vpq:
            - { t: "Sốt cao, thở nhanh hoặc ran nổ: không còn phù hợp, cần X-quang ngực" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          vp:
            - { t: "Âm phế quản (LR+ 3,5), gõ đục (LR+ 2,2)" }
            - { t: "Ran nổ, âm phế bào giảm" }
          cum:
            - { t: "Triệu chứng toàn thân nổi trội, có yếu tố dịch tễ" }
            - { t: "Mất mùi, mất vị, nôn, tiêu chảy gợi ý COVID-19" }
          vpq:
            - { t: "Thường không lạnh run, không đau ngực kiểu màng phổi" }
            - { t: "Thường không thở nhanh, không ran nổ" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          vp:
            - { t: "X-quang ngực thẳng (độ nhạy 75%)" }
            - { t: "CT ngực khi lâm sàng gợi ý mà X-quang không rõ" }
          cum:
            - { t: "Công thức máu: giảm lympho bào" }
            - { t: "Xét nghiệm phát hiện virus (kháng nguyên nhanh, RT-PCR)*" }
          vpq:
            - { t: "X-quang (nếu chụp) không tổn thương nhu mô" }
            - { t: "Thường không cần tìm tác nhân" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          vp:
            - { t: "Ho và ≥ 1: dấu khu trú lồng ngực mới, sốt, khó thở hoặc thở nhanh" }
            - { t: "Bắt buộc kèm hình mờ phổi mới trên X-quang" }
          cum:
            - { t: "Cúm: bệnh cấp, thường sốt, ≥ 1 (đau đầu, đau cơ, ho, đau họng) và dịch tễ cúm" }
            - { t: "COVID-19: bệnh cấp, thường ho, sốt hoặc khó thở và dịch tễ" }
          vpq:
            - { t: "Không mắc bệnh phổi mạn" }
            - { t: "Ho có hoặc không đàm, kèm triệu chứng gợi ý nhiễm khuẩn hô hấp" }
            - { t: "Không có chẩn đoán khác phù hợp (viêm xoang, hen)" }
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          vp:
            - { t: "CURB-65, PSI, ATS/IDSA, SMART-COP (xem thẻ Mức độ nặng)" }
          cum: "chưa nêu"
          vpq:
            - { t: "Không có thang điểm; thường tự giới hạn" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          vp:
            - { t: "S. pneumoniae, H. influenzae, vi khuẩn không điển hình" }
            - { t: "Virus; lao khi diễn tiến mạn [bổ sung từ Bệnh học]" }
          cum:
            - { t: "Virus cúm; SARS-CoV-2 [bổ sung từ Bệnh học]" }
          vpq:
            - { t: "Virus chiếm khoảng 80% [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          vp:
            - { t: "X-quang âm tính giả: giai đoạn sớm, khí phế thũng, béo phì, mất nước nặng, giảm bạch cầu hạt" }
            - { t: "Hình mờ không do nhiễm khuẩn: phù phổi, nhồi máu phổi, xuất huyết phế nang, ung thư" }
          cum:
            - { t: "Có hình mờ phổi mới: đánh giá là viêm phổi" }
            - { t: "COVID-19: tổn thương trên X-quang có thể muộn hơn CT" }
          vpq:
            - { t: "Đàm mủ gặp ở 50% người bệnh dù không nhiễm khuẩn" }
            - { t: "Ho kéo dài: khoảng 50% chỉ hết ho sau ngày 18" }

  - label: "Có bệnh đường thở mạn"
    sub: "Đợt cấp COPD, đợt cấp giãn phế quản"
    caption: "Đợt cấp: triệu chứng nền (khó thở, ho, đàm) xấu đi vượt dao động hằng ngày đến mức cần đổi điều trị. Ba triệu chứng này gặp ở cả hai bệnh nên không giúp phân biệt. Có hình mờ mới trên X-quang phù hợp nhiễm khuẩn thì được coi là viêm phổi cộng đồng."
    columns:
      - { id: copd, label: "Đợt cấp bệnh phổi tắc nghẽn mạn tính (COPD)", dot: red, highlight: true }
      - { id: gpq, label: "Đợt cấp giãn phế quản", dot: amber }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          copd:
            - { t: "Tăng khó thở, tăng lượng đàm, đàm chuyển mủ" }
          gpq:
            - { t: "Tăng ho, tăng đàm, sốt > 38 °C" }
            - { t: "Mệt lả, giảm khả năng gắng sức" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          copd:
            - { t: "Thay đổi tri giác cấp, giảm oxy máu không đáp ứng hoặc cần FiO₂ > 40% (Bài 8)" }
            - { t: "PaCO₂ > 60 mmHg hoặc pH ≤ 7,25 (Bài 8)" }
          gpq:
            - { t: "Suy hô hấp tăng CO₂" }
            - { t: "Ho ra máu lượng nhiều, > 100 mL/24 giờ (Bài 6)" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          copd:
            - { t: "Hút thuốc lá, phơi nhiễm khói bụi; khó thở tiến triển" }
            - { t: "Lồng ngực hình thùng, gõ vang, khò khè" }
          gpq:
            - { t: "Đàm mạn lượng nhiều (> 100 mL/24 giờ), phân ba lớp; ho ra máu" }
            - { t: "Ran nổ hai thì; ngón tay dùi trống (3%)" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          copd:
            - { t: "Khí máu động mạch" }
            - { t: "X-quang ngực, so với phim cũ" }
          gpq:
            - { t: "X-quang ngực, so với phim cũ" }
            - { t: "CT ngực khi chưa xác định bệnh nền" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          copd:
            - { t: "Bệnh nền: FEV₁/FVC < 0,7 sau thuốc giãn phế quản (Bài 8)" }
          gpq:
            - { t: "Bệnh nền: giãn phế quản trên CT ngực" }
            - { t: "Số dấu hiệu tối thiểu của đợt cấp: tài liệu không nêu" }
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          copd:
            - { t: "Anthonisen: loại 1 đủ 3 triệu chứng chính; loại 2 có 2/3; loại 3 có 1/3 và ≥ 1 dấu hiệu phụ" }
            - { t: "Nhóm phức tạp: > 65 tuổi, FEV₁ < 50%, ≥ 4 đợt cấp/năm, bệnh tim mạch, oxy tại nhà, kháng sinh trong 90 ngày" }
          gpq:
            - { t: "Theo bệnh nền và toàn trạng, không chỉ dựa vào nhiễm khuẩn; không nêu thang điểm" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          copd:
            - { t: "Nhóm không phức tạp: vi khuẩn ít đề kháng" }
            - { t: "Nhóm phức tạp: tác nhân đề kháng, như Pseudomonas [bổ sung từ Bệnh học]" }
          gpq:
            - { t: "Chưa từng nhiễm Pseudomonas: H. influenzae, S. aureus" }
            - { t: "Từng nhiễm: P. aeruginosa [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          copd:
            - { t: "Thuyên tắc phổi: 25% đợt cấp, nghĩ đến khi không đáp ứng điều trị chuẩn (TCVĐ)" }
          gpq:
            - { t: "Giãn phế quản thùy trên có thể 'khô': ít đàm, chủ yếu ho ra máu" }

  - label: "Mức độ nặng viêm phổi"
    sub: "Định hướng nơi điều trị"
    default: true
    caption: "CURB-65 (mỗi ý 1 điểm): mất định hướng; urea máu > 7 mmol/L; nhịp thở ≥ 30; huyết áp tâm thu ≤ 90 hoặc tâm trương ≤ 60 mmHg; tuổi > 65. ATS/IDSA, tiêu chuẩn phụ: rối loạn tri giác; nhịp thở > 30; BUN ≥ 20 mg/dL; PaO₂/FiO₂ ≤ 250; bạch cầu < 4.000/mm³; tiểu cầu < 100.000/mm³; nhiệt độ < 36 °C; tụt huyết áp cần bù dịch; tổn thương nhiều thùy. SMART-COP: 2 điểm cho mỗi ý huyết áp tâm thu < 90, oxy máu thấp theo tuổi, pH < 7,35; 1 điểm cho mỗi ý tổn thương nhiều thùy, albumin < 3,5 g/dL, nhịp thở nhanh (≥ 25 nếu ≤ 50 tuổi, ≥ 30 nếu > 50 tuổi), nhịp tim ≥ 125, lú lẫn mới. Oxy máu thấp: ≤ 50 tuổi khi PaO₂ < 70 mmHg, SaO₂ ≤ 93% hoặc PaO₂/FiO₂ < 333; > 50 tuổi khi PaO₂ < 60 mmHg, SaO₂ ≤ 90% hoặc PaO₂/FiO₂ < 250."
    columns:
      - { id: ngoai, label: "Ngoại trú", dot: blue }
      - { id: noi, label: "Nội trú (khoa Nội phổi)", dot: amber }
      - { id: icu, label: "Hồi sức tích cực", dot: red, highlight: true }
    rows:
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          ngoai:
            - { t: "CURB-65: 0–1 điểm" }
            - { t: "PSI: nhóm I–III (≤ 90 điểm)" }
          noi:
            - { t: "CURB-65: 2 điểm" }
            - { t: "PSI: nhóm IV–V (> 90 điểm)" }
          icu:
            - { t: "CURB-65: 3–5 điểm" }
            - { t: "ATS/IDSA: ≥ 1 tiêu chuẩn chính (thở máy xâm lấn; sốc nhiễm khuẩn cần vận mạch)" }
            - { t: "Hoặc ≥ 3 tiêu chuẩn phụ" }
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          ngoai:
            - { t: "Tử vong 30 ngày theo CURB-65: 0,7–2,1%" }
            - { t: "PSI I–III: 0,1–2,8%" }
          noi:
            - { t: "Tử vong 30 ngày theo CURB-65: 9,2%" }
            - { t: "PSI IV: 8,2–9,3%; PSI V: 27–29,2%" }
          icu:
            - { t: "Tử vong 30 ngày theo CURB-65: 14,5–57%" }
            - { t: "SMART-COP (nhu cầu thông khí hoặc vận mạch): 0–2 thấp; 3–4 trung bình; 5–6 cao; ≥ 7 rất cao" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          ngoai:
            - { t: "S. pneumoniae, M. pneumoniae, C. pneumoniae, H. influenzae" }
            - { t: "Virus, nấm [bổ sung từ Bệnh học]" }
          noi:
            - { t: "S. pneumoniae, H. influenzae, vi khuẩn không điển hình" }
            - { t: "Thêm trực khuẩn Gram âm đường ruột, Legionella, vi khuẩn kỵ khí [bổ sung từ Bệnh học]" }
          icu:
            - { t: "S. pneumoniae, Legionella, trực khuẩn Gram âm đường ruột" }
            - { t: "Thêm S. aureus, P. aeruginosa [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          ngoai:
            - { t: "Vẫn cần nhập viện nếu không uống được, neo đơn hoặc có vấn đề tâm lý xã hội" }
          noi:
            - { t: "PSI có thể đánh giá không đúng độ nặng ở người trẻ" }
          icu:
            - { t: "CURB-65 và PSI không tiên lượng chính xác nhu cầu hồi sức" }
```

### Ghi chú

**Nguồn:** chủ yếu Bài 9 (Bảng 9.3–9.12, Sơ đồ 9.1), bổ sung Bài 6, Bài 8 và TCVĐ.

**Điểm cần đối chiếu trong tài liệu**

- Câu 5 đáp án ghi CURB-65 là 4 điểm, nhưng tính theo Bảng 9.5 là 5 điểm. Bảng trên theo Bảng 9.5.
- Bản gốc CURB-65 dùng huyết áp tâm thu < 90 mmHg và tuổi ≥ 65; bản gốc ATS/IDSA dùng nhịp thở ≥ 30.*
- Bảng 9.6 ghi điểm tuổi «nam: tuổi − 10, nữ: + 10». Bản gốc PSI là nam bằng số tuổi, nữ bằng tuổi − 10.*
- Phân nhóm PSI ghi «< 70» và «71–90», bỏ sót mốc 70; nơi điều trị nhóm III trình bày không rõ. Bản gốc đề nghị theo dõi ngắn hạn cho nhóm III.*
- Bảng 9.10 đề cột nặng là «ngoại trú»; được hiểu là hồi sức tích cực.
- Câu 3 cho rằng soi nhuộm Gram đàm không phù hợp với *Moraxella catarrhalis*, trong khi đây là song cầu Gram âm có thể thấy trên tiêu bản.*

**Cần kiểm chứng:** Bảng 2, thẻ Không bệnh phổi nền, hàng Cận lâm sàng ban đầu: xét nghiệm phát hiện virus.

**Thể không lập cột:** người suy giảm miễn dịch; viêm phổi bệnh viện và thở máy; viêm tiểu phế quản ở trẻ em.

**Bước tiếp theo:** có thể làm Bảng 3, gồm viêm phổi với viêm phế quản cấp, viêm phổi với đợt cấp COPD, và viêm phổi với phù phổi cấp hoặc nhồi máu phổi.