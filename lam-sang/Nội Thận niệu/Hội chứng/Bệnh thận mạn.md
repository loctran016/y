**Đính chính lượt trước:**

- Project không có giáo trình TCVĐ. Ba ý mình ghi «(TCVĐ)» chưa kiểm được, nên coi là `*`: thận teo < 8 cm (Bảng 3.1), hai thận chênh > 1,5–2 cm và tiểu máu đại thể gây tiểu đạm (Bảng 2).
- Ngưỡng Hb ở Bảng 4 có trong giáo trình Điều trị, Bài 21: thiếu máu khi Hb < 130 g/L (nam), < 120 g/L (nữ).

## Phần 1, Bảng 5

```matrix
title: "Bảng 5. Cận lâm sàng theo vai trò"
filters: [cls]
layout: { head: 100, min: 760 }
note: "Dấu * là ý ngoài tài liệu, cần kiểm chứng. Cột giới hạn chỉ lấy từ tài liệu."
sections:
  - title: "1. Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Hồng cầu, Hb"
        cells:
          y:
            - { cls: td, t: "Có thiếu máu? Hb < 13 g/dL (nam), < 12 g/dL (nữ) → khảo sát nguyên nhân; theo dõi đáp ứng điều trị" }
            - { cls: pb, t: "Do thận hay do nguyên nhân khác? Đẳng sắc đẳng bào hợp với thiếu erythropoietin; hồng cầu nhỏ → tìm thiếu sắt, xuất huyết, bệnh hemoglobin" }
          thay:
            - "Thiếu máu gặp cả ở AKI, không chứng minh tính mạn"
      - name: "Bạch cầu"
        cells:
          y:
            - { cls: td, t: "Có nhiễm khuẩn thúc đẩy suy giảm? Bạch cầu tăng hoặc công thức lệch → tìm ổ nhiễm" }
          thay:
            - "Người bệnh thận mạn nhiễm khuẩn có thể ít sốt, đáp ứng bạch cầu kém"
      - name: "Tiểu cầu"
        cells:
          y:
            - { cls: pb, t: "Xuất huyết do giảm số lượng hay chức năng? Tiểu cầu giảm kèm thiếu máu, suy thận cấp → tìm bệnh vi mạch huyết khối*" }
          thay:
            - "Số lượng không phản ánh rối loạn chức năng tiểu cầu do urea huyết cao"
  - title: "2. Đánh giá chức năng gan"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Albumin máu"
        cells:
          y:
            - { cls: pb, t: "Có hội chứng thận hư? Albumin < 30 g/L kèm tiểu đạm > 3,5 g/ngày → hướng bệnh cầu thận" }
            - { cls: td, t: "Dinh dưỡng và nguy cơ tiến triển? Albumin giảm dần → rà khẩu phần, mất đạm" }
          thay: "chưa nêu"
  - title: "3. Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Creatinine và eGFR"
        cells:
          y:
            - { cls: cd, t: "GFR có giảm mạn? eGFR < 60 mL/phút/1,73 m² trên 3 tháng → bệnh thận mạn, xếp giai đoạn G" }
            - { cls: pb, t: "Cấp hay mạn? Tăng ≥ 0,3 mg/dL trong 48 giờ hoặc ≥ 50% trong dưới 7 ngày → AKI, tìm yếu tố thúc đẩy" }
            - { cls: td, t: "Tiến triển nhanh? eGFR giảm > 5 mL/phút/1,73 m²/năm → rà yếu tố tiến triển, chuyển chuyên khoa" }
          thay:
            - "AKI: creatinine tăng chậm nên eGFR cao hơn thực tế"
            - "Khối cơ bất thường (đoạn chi) làm sai: dùng eGFR theo cystatin C"
            - "Tăng tới 30% khi dùng ƯCMC hoặc ƯCTT, không thiếu dịch: không coi là AKI"
      - name: "Urea (BUN)"
        cells:
          y:
            - { cls: pb, t: "Trước thận? BUN/creatinine > 20 → gợi ý giảm tưới máu, đánh giá thể tích" }
            - { cls: td, t: "Tích tụ chất thải? BUN tăng kèm triệu chứng → đánh giá chỉ định lọc máu" }
          thay:
            - "BUN tăng không tương xứng khi xuất huyết tiêu hóa hoặc tăng dị hóa"
      - name: "Cystatin C"
        cells:
          y:
            - { cls: cd, t: "eGFR creatinine có đáng tin? Khối cơ bất thường → tính lại eGFR bằng cystatin C" }
          thay: "chưa nêu"
      - name: "Kali"
        cells:
          y:
            - { cls: td, t: "Có tăng kali đe dọa? Kali tăng → điện tâm đồ ngay; trước giai đoạn cuối phải tìm thuốc, ăn uống, tán huyết, nhiễm khuẩn" }
            - { cls: pb, t: "Bệnh ống thận? Hạ kali không giải thích được → khảo sát mất kali qua thận, loại trừ giảm nhập và lợi tiểu" }
          thay: "chưa nêu"
      - name: "Natri, clo"
        cells:
          y:
            - { cls: td, t: "Rối loạn nước? Hạ natri kèm phù, tăng cân → giảm nước nhập, chỉnh lợi tiểu*" }
          thay: "chưa nêu"
      - name: "Calci, phospho"
        cells:
          y:
            - { cls: td, t: "Có rối loạn khoáng xương? Phospho tăng, calci giảm → đo PTH, điều chỉnh chế độ ăn và thuốc" }
          thay:
            - "Phospho thường còn bình thường khi eGFR > 30"
            - "Cũng gặp ở AKI, không phân biệt cấp và mạn"
  - title: "4. Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Siêu âm bụng"
        cells:
          y:
            - { cls: cd, t: "Có tổn thương cấu trúc? Nhiều nang, sẹo vỏ, loạn sản, thận teo → dấu tổn thương thận" }
            - { cls: pb, t: "Gợi ý mạn? Thận teo, mất ranh giới vỏ tủy → nghiêng về mạn" }
            - { cls: lt, t: "Có tắc nghẽn? Không ứ nước → tắc đường tiểu ít khả năng; còn nghi thì khảo sát thêm*" }
          thay:
            - "Kích thước bình thường không loại trừ bệnh thận mạn"
            - "Thận to: ĐTĐ, thoái biến dạng bột, HIV"
      - name: "Siêu âm Doppler động mạch thận"
        cells:
          y:
            - { cls: pb, t: "Bệnh mạch thận? Hẹp động mạch, creatinine tăng > 30% sau ƯCMC/ƯCTT → đánh giá tái thông hoặc đổi thuốc" }
          thay: "chưa nêu"
      - name: "X-quang KUB"
        cells:
          y:
            - { cls: pb, t: "Có sỏi? Hình cản quang đường niệu → tìm tắc nghẽn" }
          thay:
            - "Phối hợp hoặc thay bằng siêu âm, CLVT"
      - name: "CLVT bụng"
        cells:
          y:
            - { cls: pb, t: "Nguyên nhân tắc? Sỏi, u, chèn ép → hội chẩn niệu khoa" }
          thay:
            - "Cản quang iod độc thận; phòng ngừa bằng truyền dịch, ngưng NSAIDs, ƯCMC/ƯCTT"
            - "eGFR 30–60 đang dùng metformin: tạm ngưng khi chụp cản quang"
      - name: "Chụp mạch thận"
        cells:
          y:
            - { cls: cd, t: "Xác định hẹp hoặc tắc mạch thận khi Doppler gợi ý*" }
          thay:
            - "Dùng cản quang: cân nhắc nguy cơ độc thận"
      - name: "X-quang ngực"
        cells:
          y:
            - { cls: td, t: "Quá tải hay nhiễm khuẩn? Phù phế nang, tràn dịch, đông đặc → chỉnh dịch hoặc điều trị nhiễm khuẩn*" }
          thay: "chưa nêu"
      - name: "Siêu âm tim"
        cells:
          y:
            - { cls: td, t: "Biến chứng tim? Dày thất trái, giảm chức năng, tràn dịch → chỉnh điều trị; chèn ép tim xử trí khẩn" }
          thay: "chưa nêu"
  - title: "5. Xét nghiệm"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Tổng phân tích nước tiểu"
        cells:
          y:
            - { cls: cd, t: "Có dấu tổn thương thận? Đạm, máu kéo dài → định lượng và soi cặn lắng" }
          thay:
            - "Que nhúng bỏ sót chuỗi nhẹ: định lượng protein nếu nghi"
      - name: "Cặn lắng nước tiểu"
        cells:
          y:
            - { cls: pb, t: "Máu từ cầu thận? Acanthocyte > 5% hoặc trụ hồng cầu → hướng bệnh cầu thận" }
            - { cls: pb, t: "Ống thận mô kẽ? Trụ bạch cầu, bạch cầu niệu → tìm nhiễm khuẩn, thuốc" }
          thay: "chưa nêu"
      - name: "ACR"
        cells:
          y:
            - { cls: cd, t: "Có albumin niệu kéo dài? ≥ 30 mg/g trên 3 tháng → tổn thương thận, xếp A" }
            - { cls: td, t: "Đáp ứng thuốc ức chế renin? ACR giảm → tiếp tục; còn cao → tăng tới liều tối đa dung nạp" }
          thay:
            - "Dao động > 20%: cần 2 trong 3 mẫu trong 3–6 tháng"
            - "Dương tính giả: gắng sức, sốt, nhiễm trùng, suy tim, tăng đường huyết, tăng huyết áp, kinh nguyệt"
      - name: "Protein niệu (PCR hoặc 24 giờ)"
        cells:
          y:
            - { cls: pb, t: "Cầu thận hay ống thận? > 3,5 g/ngày → cầu thận; thường < 2 g/ngày → có thể ống thận" }
            - { cls: td, t: "Đạt đích? Dưới 0,5 g/24 giờ → giữ phác đồ; trên đích → tăng điều trị giảm đạm" }
          thay:
            - "Nước tiểu 24 giờ tốn công; mẫu bất kỳ kèm creatinine niệu thay được trong tầm soát"
      - name: "Khí máu"
        cells:
          y:
            - { cls: td, t: "Toan chuyển hóa? HCO₃⁻ < 16 mEq/L → xét bù bicarbonate, chú ý quá tải" }
          thay: "chưa nêu"
      - name: "PTH, vitamin D"
        cells:
          y:
            - { cls: td, t: "Cường cận giáp thứ phát? PTH tăng → kiểm soát phospho, calci, xét calcitriol" }
          thay: "chưa nêu"
      - name: "Sắt, ferritin, TSAT"
        cells:
          y:
            - { cls: pb, t: "Thiếu sắt? Dự trữ hoặc sắt sẵn dùng thấp → điều chỉnh sắt trước thuốc kích thích hồng cầu" }
          thay:
            - "Làm kèm hồng cầu lưới, B12, folate, máu ẩn trong phân"
      - name: "Đường huyết, HbA1c"
        cells:
          y:
            - { cls: td, t: "Kiểm soát đường huyết? So với đích cá thể < 6,5% đến < 8% → chỉnh thuốc" }
          thay:
            - "Thấp giả: thiếu máu, truyền máu, thuốc kích thích hồng cầu, bổ sung sắt"
            - "Cao giả: toan, carbamyl hóa; G4–G5 kém tin cậy, xét theo dõi glucose liên tục"
      - name: "Lipid máu"
        cells:
          y:
            - { cls: td, t: "Nguy cơ tim mạch? LDL-C ≥ 100 mg/dL → điều trị statin" }
          thay: "chưa nêu"
      - name: "Điện tâm đồ"
        cells:
          y:
            - { cls: td, t: "Ảnh hưởng tim do kali? Sóng T cao nhọn, rối loạn dẫn truyền → cấp cứu ngay" }
            - { cls: pb, t: "Viêm màng ngoài tim? ST và T tăng lan tỏa → tìm nguyên nhân ngoài urea huyết cao" }
          thay:
            - "Viêm màng ngoài tim do urea huyết cao ít có ST tăng lan tỏa: dùng siêu âm tim"
      - name: "Bổ thể C3, C4"
        cells:
          y:
            - { cls: pb, t: "Viêm cầu thận giảm bổ thể? C3, C4 giảm → lupus; C3 giảm, C4 bình thường → hậu nhiễm liên cầu" }
          thay: "chưa nêu"
      - name: "Tự kháng thể"
        cells:
          y:
            - { cls: pb, t: "Bệnh tự miễn hoặc viêm mạch? ANA, anti-dsDNA, ANCA, anti-GBM dương tính → hội chẩn, xét sinh thiết" }
          thay: "chưa nêu"
      - name: "HBsAg, anti-HCV, anti-HIV, ASO"
        cells:
          y:
            - { cls: pb, t: "Bệnh cầu thận do nhiễm? Dương tính phù hợp lâm sàng → điều trị tác nhân, xét sinh thiết" }
          thay: "chưa nêu"
      - name: "Điện di, chuỗi nhẹ tự do"
        cells:
          y:
            - { cls: pb, t: "Bệnh protein đơn dòng? Dải đơn dòng, tỉ số chuỗi nhẹ bất thường → hội chẩn huyết học" }
          thay: "chưa nêu"
      - name: "Cấy nước tiểu"
        cells:
          y:
            - { cls: pb, t: "Nhiễm trùng tiểu? Cấy dương kèm lâm sàng → điều trị, chỉnh liều theo eGFR" }
          thay: "chưa nêu"
      - name: "Sinh thiết thận"
        cells:
          y:
            - { cls: cd, t: "Tổn thương mô học là gì? Kết quả quyết định bệnh nguyên, điều trị, tiên lượng" }
          thay:
            - "Có thể không cần khi bệnh thận do ĐTĐ có đặc điểm phù hợp, hoặc bất thường nước tiểu nhẹ với chức năng bảo tồn"
```

## Phần 2: Nhận bệnh và theo dõi

Phạm vi là bệnh thận mạn chưa lọc máu, chưa ghép. Trước khi đọc bảng, xếp bốn mốc creatinine, kali, albumin niệu: khởi phát → trước điều trị → đang điều trị → lúc nhận.

### A. Rà soát chẩn đoán chuyển đến

1. Có đúng bệnh thận mạn (> 3 tháng, GFR < 60 hoặc có tổn thương thận)? → Bảng 1A, 2.
2. Có đe dọa tính mạng ngay lúc này? → Bảng 1B.
3. Phân thể nguyên nhân nào: cầu thận, ống thận, mạch máu, nang? → Bảng 2 tab C.
4. G và A hiện tại, đo lúc chức năng ổn định chưa? → Bảng 2 tab G, A.
5. Bệnh nguyên đã có bằng chứng hay mới là «nghĩ đến»? → Bảng 4B, 5.
6. Đã loại AKI chồng lên và bệnh thận khác ngoài ĐTĐ chưa? → Bảng 3.
7. Bệnh đồng mắc và biến chứng nào còn thiếu? → Bảng 4A.

### B. Rà soát bất thường

```matrix
title: "Bảng 1. Rà soát bất thường khi nhận bệnh"
layout: { head: 92, min: 640 }
note: "Với bệnh thận mạn, 'đang đỡ' là biến chứng cải thiện, phần cấp hồi phục, tốc độ giảm chậm lại; không chờ giai đoạn G trở về bình thường."
sections:
  - title: "Lâm sàng"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: xau, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Sinh hiệu, nước tiểu"
        cells:
          do:
            - "Huyết áp tiến về đích, mạch ổn"
            - "Nước tiểu ổn định hoặc tăng lại, cân về cân khô"
          xau:
            - "Mạch chậm, loạn nhịp: điện tâm đồ và kali ngay"
            - "Tụt huyết áp: đánh giá thể tích, tim, nhiễm khuẩn; tạm ngưng thuốc hạ áp, lợi tiểu*"
            - "Thiểu niệu mới, cân tăng nhanh: đo creatinine, siêu âm"
          nghi:
            - "Bệnh: tăng kali, viêm màng ngoài tim, nhiễm khuẩn, AKI"
            - "Điều trị: quá liều hạ áp hoặc lợi tiểu, ƯCMC/ƯCTT"
      - name: "Triệu chứng chính"
        cells:
          do:
            - "Bớt khó thở, ăn được, hết buồn nôn, tỉnh táo hơn"
          xau:
            - "Lơ mơ, run vẩy, co giật: kiểm đường huyết, điện giải; hội chẩn lọc máu khẩn"
            - "Khó thở phải ngồi: xử trí phù phổi ngay"
            - "Buồn nôn, chán ăn, ngứa tăng dần"
          nghi:
            - "Bệnh: hội chứng urea huyết cao, quá tải"
            - "Điều trị: hạ đường huyết, tích lũy thuốc không chỉnh liều"
      - name: "Dấu khám"
        cells:
          do:
            - "Giảm phù, hết ran, tĩnh mạch cổ bớt nổi"
          xau:
            - "Tiếng cọ màng ngoài tim, tiếng tim mờ: siêu âm tim, hội chẩn lọc máu khẩn"
            - "Phù, ran tăng"
            - "Dấu mất nước, hạ huyết áp tư thế, bầm máu"
          nghi:
            - "Bệnh: viêm màng ngoài tim, quá tải, rối loạn chức năng tiểu cầu"
            - "Điều trị: lợi tiểu quá mức, thuốc chống đông hoặc kháng tiểu cầu"
      - name: "Ống thông, đường vào mạch"
        cells:
          do:
            - "Chân ống sạch, lỗ thông động tĩnh mạch còn rung miu*"
          xau:
            - "Sốt, đỏ, mủ chân ống: cấy máu, hội chẩn*"
            - "Mất rung miu: hội chẩn mạch máu khẩn*"
            - "Ống thông tiểu không ra nước: kiểm tra tắc"
          nghi:
            - "Điều trị: nhiễm khuẩn, huyết khối, chảy máu, tắc ống"
      - name: "Hô hấp, cơ quan khác"
        cells:
          do:
            - "SpO₂ cải thiện, hết đau ngực, hết xuất huyết"
          xau:
            - "Đau ngực, khó thở: điện tâm đồ, đánh giá mạch vành"
            - "Tiêu phân đen, nôn máu: xử trí xuất huyết tiêu hóa ngay"
            - "Nhiễm khuẩn có thể không sốt"
          nghi:
            - "Bệnh: bệnh mạch vành, urea huyết cao, suy giảm miễn dịch"
            - "Điều trị: thuốc kháng tiểu cầu, chống đông, ức chế miễn dịch"
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: xau, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Công thức máu"
        cells:
          do:
            - "Hb tiến về 11–12 g/dL khi đang điều trị thiếu máu"
          xau:
            - "Hb tụt nhanh: tìm chảy máu, tán huyết ngay"
            - "Hb > 13 g/dL khi dùng thuốc kích thích hồng cầu"
            - "Bạch cầu tăng, tiểu cầu giảm"
          nghi:
            - "Bệnh: thiếu erythropoietin, thiếu sắt, xuất huyết, nhiễm khuẩn"
            - "Điều trị: quá liều thuốc kích thích hồng cầu, tăng nguy cơ tắc mạch"
  - title: "Đánh giá chức năng gan"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: xau, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Albumin máu"
        cells:
          do:
            - "Albumin tăng dần, cân khô ổn"
          xau:
            - "Albumin giảm"
          nghi:
            - "Bệnh: mất đạm qua thận, suy dinh dưỡng"
            - "Điều trị: tiết chế đạm quá mức"
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: xau, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Creatinine, urea"
        cells:
          do:
            - "Creatinine giảm về nền hoặc đi ngang"
          xau:
            - "Đạt tiêu chuẩn AKI: tìm nguyên nhân ngay, hội chẩn thận"
            - "Tăng > 30% sau khởi đầu ƯCMC/ƯCTT"
          nghi:
            - "Bệnh: giảm thể tích, nhiễm khuẩn, tắc nghẽn, bệnh tiến triển"
            - "Điều trị: NSAIDs, cản quang, kháng sinh độc thận, ƯCMC/ƯCTT, lợi tiểu"
      - name: "Kali, natri"
        cells:
          do:
            - "Kali, natri về giới hạn bình thường"
          xau:
            - "Kali tăng: điện tâm đồ ngay; có biến đổi thì ổn định màng cơ tim"
            - "Hạ kali hoặc hạ natri"
          nghi:
            - "Bệnh: thiểu niệu, toan, ly giải cơ, tán huyết"
            - "Điều trị: ƯCMC/ƯCTT, lợi tiểu giữ kali hoặc mất kali, NSAIDs"
      - name: "Bicarbonate, calci, phospho"
        cells:
          do:
            - "HCO₃⁻ tăng, phospho về đích"
          xau:
            - "HCO₃⁻ < 16 mEq/L"
            - "Phospho tăng, calci bất thường"
          nghi:
            - "Bệnh: toan chuyển hóa, rối loạn khoáng xương"
            - "Điều trị: chất gắn phospho chứa calci, calcitriol gây tăng calci*"
  - title: "Hình ảnh học"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: xau, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Thận, tim, phổi"
        cells:
          do:
            - "Hết ứ nước sau giải áp, giảm ứ dịch ở phổi"
          xau:
            - "Ứ nước mới hoặc tăng: hội chẩn niệu khoa"
            - "Tràn dịch màng tim: đánh giá chèn ép ngay"
            - "Phù phổi, đông đặc"
          nghi:
            - "Bệnh: tắc nghẽn, urea huyết cao, quá tải, viêm phổi"
            - "Điều trị: tắc ống dẫn lưu, truyền dịch quá mức"
  - title: "Xét nghiệm"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: xau, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Albumin, protein niệu"
        cells:
          do:
            - "Giảm so trước điều trị, tiến tới < 0,5 g/24 giờ"
          xau:
            - "Không giảm hoặc tăng lại"
          nghi:
            - "Bệnh: bệnh cầu thận hoạt động, huyết áp hay đường huyết chưa đạt"
            - "Điều trị: chưa đủ liều, không tuân thủ"
      - name: "Cặn lắng"
        cells:
          do:
            - "Giảm hồng cầu niệu, mất trụ"
          xau:
            - "Trụ hồng cầu mới: nghi viêm cầu thận hoạt động, hội chẩn sớm"
          nghi:
            - "Bệnh: viêm cầu thận, viêm mạch"
      - name: "HbA1c, PTH, lipid"
        cells:
          do:
            - "Về đích cá thể"
          xau:
            - "Hạ đường huyết: xử trí ngay"
            - "PTH, LDL-C tăng"
          nghi:
            - "Bệnh: giảm thải insulin, cường cận giáp thứ phát"
            - "Điều trị: thuốc hạ đường huyết chưa chỉnh liều"
```

### C. Không đỡ và rà phác đồ

Chọn cận lâm sàng theo dõi ở Bảng 5, lọc vai trò «Theo dõi».

```matrix
title: "Bảng 2. Không đỡ và rà phác đồ"
layout: { head: 100, min: 660 }
sections:
  - title: "1. Vì sao không đỡ"
    columns:
      - { id: goi, label: "Gợi ý" }
      - { id: lam, label: "Việc cần làm" }
    rows:
      - name: "Sai chẩn đoán"
        cells:
          goi:
            - "Diễn tiến không hợp bệnh nguyên đã ghi"
            - "ĐTĐ có hồng cầu niệu hoặc không có bệnh võng mạc kèm thận hư"
          lam:
            - "Làm lại Bảng 3; soi cặn lắng, huyết thanh học"
            - "Hội chẩn thận, xét sinh thiết"
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          goi:
            - "Còn thiếu dịch, nhiễm khuẩn, tụt huyết áp"
            - "Chức năng xấu đi không rõ lý do; còn dùng thuốc độc thận"
          lam:
            - "Bù hoặc rút dịch theo thể tích, điều trị nhiễm khuẩn, ngưng thuốc độc thận"
            - "Siêu âm: tắc mạn tính có thể không triệu chứng, nước tiểu vẫn bình thường"
      - name: "Biến chứng mới"
        cells:
          goi:
            - "AKI, tăng kali, phù phổi, viêm màng ngoài tim, xuất huyết, bệnh não"
          lam:
            - "Xử trí cấp cứu ngay, đánh giá chỉ định lọc máu"
      - name: "Điều trị chưa đủ"
        cells:
          goi:
            - "Huyết áp, protein niệu, đường huyết trên đích"
            - "Không tuân thủ thuốc hoặc chế độ ăn"
          lam:
            - "Đối chiếu toa thực uống, liều, muối và đạm nhập"
            - "Sửa theo mục 2"
  - title: "2. Rà phác đồ"
    columns:
      - { id: kiem, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          kiem:
            - "Bệnh nguyên, huyết áp, đường huyết, protein niệu"
          sua:
            - "Protein niệu > 1 g/24 giờ, G1–G4: hạ huyết áp về ≤ 125/75 mmHg"
            - "Protein niệu < 1 g/24 giờ hoặc G5: đích ≤ 140/90 mmHg"
            - "G5 có huyết áp tâm thu < 110 mmHg: giảm thuốc hạ áp"
            - "HbA1c trên đích cá thể: tăng cường hạ đường huyết; có hạ đường huyết: giảm liều, nới đích"
      - name: "ƯCMC hoặc ƯCTT"
        cells:
          kiem:
            - "Creatinine, kali sau 2–4 tuần khởi đầu hoặc đổi liều"
          sua:
            - "Còn protein niệu, kali và creatinine chấp nhận được: tăng dần mỗi 2–4 tuần tới liều tối đa dung nạp"
            - "Creatinine tăng < 30%, không thiếu dịch: giữ thuốc"
            - "Creatinine tăng > 30%: tìm thiếu dịch, AKI, hẹp động mạch thận; giảm hoặc ngưng là cách cuối"
            - "Tăng kali: rà thuốc kèm, giảm kali ăn, lợi tiểu, bicarbonate, nhựa trao đổi; vẫn tăng mới giảm hoặc ngưng"
            - "Đang phối hợp cả hai: ngưng một thuốc"
            - "AKI có giảm tưới máu hoặc tăng kali: tạm ngưng"
      - name: "Thuốc hạ áp khác, lợi tiểu"
        cells:
          kiem:
            - "Huyết áp, phù, cân, điện giải"
          sua:
            - "Chưa đạt đích: thêm lợi tiểu mất kali, rồi ức chế calci hoặc ức chế beta"
            - "Quá tải: giảm muối, dùng lợi tiểu quai"
            - "eGFR < 20 đang đơn trị thiazide: đổi hoặc thêm lợi tiểu quai"
      - name: "Hạ đường huyết, SGLT2"
        cells:
          kiem:
            - "eGFR hiện tại, tình trạng ăn uống, thủ thuật sắp làm"
          sua:
            - "eGFR < 30: ngưng metformin"
            - "eGFR 30–44: giảm còn nửa liều metformin"
            - "ĐTĐ type 2 hoặc còn albumin niệu, eGFR ≥ 20, chưa dùng ức chế SGLT2: xét khởi đầu*"
            - "Nhịn ăn kéo dài, phẫu thuật, bệnh nặng: tạm ngưng ức chế SGLT2*"
            - "ĐTĐ type 2 còn albumin niệu dù ƯCMC/ƯCTT tối đa, eGFR > 25, kali bình thường: xét finerenone*"
      - name: "Toan, khoáng xương, thiếu máu"
        cells:
          kiem:
            - "HCO₃⁻, calci, phospho, PTH, Hb, sắt"
          sua:
            - "HCO₃⁻ < 16 mEq/L: natri bicarbonate 0,5 mEq/kg/ngày, theo dõi quá tải"
            - "Phospho trên đích: hạn chế phosphat, thêm chất gắn phospho; > 7 mg/dL: xét nhôm hydroxyd ngắn hạn"
            - "Thiếu máu: loại nguyên nhân khác, bù thiếu hụt trước thuốc kích thích hồng cầu"
            - "Hb > 13 g/dL khi dùng thuốc kích thích hồng cầu: giảm hoặc tạm ngưng*"
      - name: "Dịch và hỗ trợ cơ quan"
        cells:
          kiem:
            - "Cân, xuất nhập, muối, đạm, năng lượng"
          sua:
            - "Quá tải không đáp ứng lợi tiểu: hội chẩn lọc máu khẩn"
            - "Kali tăng từ trung bình: calci ngay, insulin kèm glucose hoặc salbutamol, thải kali; không đáp ứng thì lọc máu"
            - "Đạm nhập cao: đưa về khoảng 0,8 g/kg/ngày"
            - "Suy dinh dưỡng do tiết chế: nới tiết chế, xét lọc máu sớm"
      - name: "Thuốc nền và tương tác"
        cells:
          kiem:
            - "Mọi thuốc đang dùng, kể cả giảm đau và thuốc không kê toa"
          sua:
            - "eGFR < 60: chỉnh liều hoặc khoảng cách liều thuốc thải qua thận"
            - "Đang dùng NSAIDs hoặc thuốc độc thận: ngưng hoặc thay"
            - "eGFR < 30 đang dùng ranolazine hoặc trimetazidine: ngưng"
            - "LDL-C trên đích 100 mg/dL: thêm hoặc chỉnh statin"
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          kiem:
            - "Đường vào lọc máu, sinh thiết, chụp cản quang, tiêm ngừa"
          sua:
            - "Sắp chụp cản quang: truyền dịch phòng ngừa, tạm ngưng NSAIDs, ƯCMC/ƯCTT, metformin theo eGFR"
            - "Đang xuất huyết hoặc sắp thủ thuật: chỉnh thiếu máu, desmopressin, kết tủa lạnh, lọc máu"
            - "G4–G5: chuẩn bị đường vào mạch máu, tiêm viêm gan B và phế cầu; mọi giai đoạn tiêm cúm hằng năm"
      - name: "Mốc và người quyết định"
        cells:
          kiem:
            - "Lịch theo G và A, ai chịu trách nhiệm"
          sua:
            - "eGFR < 30, ACR ≥ 300 mg/g, AKI, tiến triển nhanh, kali rối loạn kéo dài: chuyển chuyên khoa thận"
            - "Urea huyết cao, quá tải hoặc huyết áp không kiểm soát, suy dinh dưỡng kháng trị, giảm nhận thức: bắt đầu lọc máu"
            - "Viêm màng ngoài tim không giải thích được hoặc bệnh thần kinh do urea huyết: lọc máu khẩn"
            - "eGFR < 20, tiến triển không hồi phục 6–12 tháng: tư vấn ghép thận đón đầu"
```

### D. Ngoài bảng

**Nguồn:** giáo trình Chẩn đoán (Bài 16, 17, 18) và Điều trị (Bài 21, 22, 24; thuốc chống đau thắt ngực ở Bài 2). Lượt trước và lúc đầu mình nói giáo trình gần như không có phần chỉnh phác đồ là sai.

**Đối chiếu KDIGO 2024** (các mục `*` về thuốc):

- Chỉ ngưng thuốc ức chế renin khi creatinine tăng quá 30% trong 4 tuần sau khởi đầu hoặc đổi liều; nên xử trí tăng kali trước khi giảm liều.
- Ức chế SGLT2 đã khởi đầu có thể tiếp tục khi eGFR xuống dưới 20, và tạm ngưng khi nhịn ăn kéo dài, phẫu thuật hoặc bệnh nặng.
- Khuyến cáo này không áp dụng cho người đang lọc máu hoặc đã ghép thận.

**Chỗ nguồn không thống nhất** (bảng dùng số của giáo trình):

- Huyết áp đích: Bài 21 ghi nhiều bộ số (< 130/80 hoặc < 125/75 ở phần phòng ngừa; ≤ 125/75 hoặc ≤ 140/90 ở phần làm chậm tiến triển); Bài 24 ghi < 140/90, cân nhắc < 130/80. KDIGO 2024 hướng tới huyết áp tâm thu dưới 120.
- Ức chế SGLT2: Bài 24 không khởi động khi eGFR < 30; KDIGO 2024 cho ngưỡng 20.
- Bicarbonate: Bài 21 bù khi < 16; KDIGO 2024 gợi ý mốc dưới 18 mmol/L.
- Đạm: Bài 21 ghi 0,8–1, Bài 24 ghi khoảng 0,8 g/kg/ngày.
- Bài 21 ghi PTH thường giảm rõ ở giai đoạn cuối, không khớp với cơ chế cường cận giáp thứ phát. Cần hỏi lại giảng viên.
- Quy tắc chỉnh liều erythropoietin ở Bài 21 (tăng Hb > 3 hoặc < 2 g/dL) nên kiểm lại, nên mình không đưa vào bảng.
- Thiếu máu: đã có KDIGO 2026 riêng, mình chưa đối chiếu.

**Còn «chưa nêu»:** ngưỡng phân độ tăng kali, và giới hạn của nhiều xét nghiệm miễn dịch.