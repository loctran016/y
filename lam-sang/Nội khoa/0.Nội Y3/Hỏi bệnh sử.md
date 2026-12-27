Được nha. Mình tạo một ma trận thử nghiệm về khai thác đau ngực, dùng đúng schema bạn đưa. Bản này kiểm tra các thành phần cơ bản: tiêu đề, cột, hàng, nhiều mục trong một ô và nội dung ô chưa có dữ liệu.

```matrix
title: "Ma trận thử nghiệm: Khai thác đau ngực"
columns:
  - { id: cau-hoi, label: "Câu hỏi khai thác" }
  - { id: dinh-huong, label: "Giá trị định hướng" }
rows:
  - name: "Hoàn cảnh khởi phát"
    cells:
      cau-hoi:
        - { t: "Đau xuất hiện khi gắng sức hay lúc nghỉ?" }
        - { t: "Khởi phát đột ngột hay từ từ?" }
      dinh-huong:
        - { t: "Đau khi gắng sức: gợi ý thiếu máu cơ tim." }
        - { t: "Đau đột ngột: cần lưu ý nguyên nhân nguy hiểm." }
  - name: "Vị trí"
    cells:
      cau-hoi:
        - { t: "Đau ở đâu? Một điểm hay vùng rộng?" }
        - { t: "Có thể dùng một ngón tay chỉ đúng vị trí đau không?" }
      dinh-huong:
        - { t: "Đau sau xương ức: có thể gặp trong bệnh lý tim mạch." }
        - { t: "Đau khu trú: cần khai thác thêm nguyên nhân thành ngực." }
  - name: "Hướng lan"
    cells:
      cau-hoi:
        - { t: "Đau có lan lên cổ, hàm, vai hoặc xuống tay không?" }
        - { t: "Đau có lan ra sau lưng không?" }
      dinh-huong:
        - { t: "Lan lên hàm hoặc tay: gợi ý thiếu máu cơ tim." }
        - { t: "Lan ra sau lưng: cần lưu ý bệnh lý động mạch chủ." }
  - name: "Tính chất"
    cells:
      cau-hoi:
        - { t: "Đau kiểu đè nặng, bóp nghẹt, thắt chặt hay nhói?" }
        - { t: "Cảm giác đau nông hay sâu?" }
      dinh-huong:
        - { t: "Đè nặng hoặc bóp nghẹt: gợi ý đau thắt ngực." }
        - { t: "Đau nhói: cần phối hợp các đặc điểm khác để định hướng." }
  - name: "Thời gian"
    cells:
      cau-hoi:
        - { t: "Mỗi cơn kéo dài bao lâu?" }
        - { t: "Tần suất xuất hiện và diễn tiến như thế nào?" }
      dinh-huong:
        - { t: "Cơn đau kéo dài hoặc tăng dần: cần đánh giá hội chứng vành cấp." }
        - { t: "Thời gian và tần suất giúp phân biệt kiểu đau cấp và tái diễn." }
  - name: "Yếu tố tăng"
    cells:
      cau-hoi:
        - { t: "Đau tăng khi gắng sức, hít sâu, ho hay thay đổi tư thế?" }
        - { t: "Ấn vào thành ngực có làm đau tăng không?" }
      dinh-huong:
        - { t: "Tăng khi gắng sức: gợi ý thiếu máu cơ tim." }
        - { t: "Tăng khi hít sâu: nghĩ đến nguyên nhân màng phổi hoặc màng tim." }
        - { t: "Đau tăng khi ấn: gợi ý nguyên nhân thành ngực." }
  - name: "Yếu tố giảm"
    cells:
      cau-hoi:
        - { t: "Nghỉ ngơi có giảm đau không?" }
        - { t: "Thay đổi tư thế hoặc dùng thuốc có giảm đau không?" }
      dinh-huong:
        - { t: "Giảm khi nghỉ: có thể gặp trong đau thắt ngực ổn định." }
        - { t: "Giảm khi cúi người ra trước: có thể gặp trong viêm màng ngoài tim." }
```

Bạn có thể dùng chính bản này để kiểm tra renderer trước. Sau đó mình có thể tạo bản phức tạp hơn để thử tabs, sections, group, legend và các dấu phân loại c.
## Tăng huyết áp

Các nguyên nhân gây tăng huyết áp *tim mạch - RL lipid, thừa cân; thận niệu; nội tiết; đái tháo đường*

1. Xác nhận BN có tăng HA:
   - Trị số HA đo được lần này / hôm nay
   - Trị số HA đo được những lần trước đó (HA dễ chịu, HA đỉnh/cao nhất)
   - Thuốc HA đang sử dụng? Toa thuốc & Khả năng tuân thủ điều trị của BN
2. Triệu chứng chính của tăng HA: Đau đầu vùng chẩm sau khi thức dậy
3. Triệu chứng tổn thương cơ quan đích:
   - Não: Đau đầu, chóng mặt, yếu tay chân, rối loạn tri giác
   - Mắt: Nhìn mờ, giảm thị lực
   - Tim: Đau ngực? Khó thở? Khó thở khi nằm? Hồi hộp, đánh trống ngực
   - Thận: Tiểu đêm, tiểu ít, tiểu bọt, tiểu đục, tiểu máu, phù
   - Mạch máu ngoại biên: Đau cách hồi ở tay/chân (đau khi đi lại, giảm khi nghỉ), đau ngực, đau bụng
4. Tiền căn nội khoa:
   - Tim mạch: HC vành cấp (HCVC) & HC vành mạn (HCVM), nhồi máu cơ tim (NMCT), bệnh van tim, tim bẩm sinh
   - Chuyển hóa: Rối loạn lipid máu, béo phì, tăng cân
   - Thận niệu: Suy thận mạn/cấp, hội chứng thận hư (HCTH), viêm cầu thận
   - Nội tiết: Đái tháo đường, cường giáp, Hội chứng Cushing, u tủy thượng thận
   - Thuốc gây tăng HA: Thuốc ngừa thai, cam thảo, Corticoid, NSAIDs, Cyclosporine...
5. Tiền căn ngoại khoa: Mổ bắc cầu mạch vành? Đặt stent mạch vành? Phẫu thuật hẹp động mạch thận?
6. Thói quen - Dị ứng: Hút thuốc lá, uống rượu bia, chế độ ăn mặn (thói quen ăn muối), stress
7. Gia đình: Tiền căn gia đình có bệnh tim mạch sớm, Tăng huyết áp, Đột quỵ, bệnh thận mạn...

---

## Đau ngực

Các nguyên nhân gây đau ngực: *tim mạch - RL lipid, hô hấp; tiêu hoá; đái tháo đường*

1. Hỏi 7 tính chất đau ngực:
   - Hoàn cảnh khởi phát: Đột ngột / từ từ? Khi nghỉ ngơi hay khi gắng sức? Sau xúc động mạnh? Sau ăn?
   - Vị trí: Sau xương ức, trước tim, hay khu trú 1 bên ngực?
   - Hướng lan: Lan lên cổ, hàm, vai, mặt trong cánh tay trái hay lan xuyên ra sau lưng?
   - Thời gian & Tần suất: Đau kéo dài bao lâu (vài giây, vài phút, 15-20 phút hay kéo dài liên tục nhiều giờ)? Đau từng cơn hay liên tục?
   - Kiểu đau / Cường độ: Đè ép, siết chặt, bóp nghẹt, như dao đâm, nóng rát hay xé rách? Mức độ đau (thang điểm 1-10)?
   - Yếu tố tăng: Hít sâu, ho, cử động lồng ngực (kiểu màng phổi/thành ngực); khi gắng sức, ăn no, nằm ngửa?
   - Yếu tố giảm: Nghỉ ngơi, ngậm/xịt Nitroglycerin; ngồi cúi người ra trước (viêm màng ngoài tim); uống thuốc trung hòa acid (GERD)?
2. Triệu chứng kèm theo:
   - Vã mồ hôi, lạnh chân tay
   - Khó thở
   - Hồi hộp, đánh trống ngực
   - Ngất, tiền ngất, choáng váng
   - Sốt
   - Ho, ho ra máu
   - Ợ nóng, ợ chua, khó tiêu, buồn nôn/nôn
   - Đau khu trú trên thành ngực? Bóng nước/mụn nước (Herpes Zoster)?
3. Tiền căn nội khoa:
   - Tim mạch: Bệnh mạch vành (HCVC, HCVM, NMCT), THA, bệnh van tim, bệnh tim bẩm sinh, viêm màng ngoài tim
   - Hô hấp: Thuyên tắc phổi, tràn khí màng phổi, viêm phổi, lao màng phổi
   - Tiêu hóa: GERD, viêm loét dạ dày - tá tràng, co thắt thực quản
   - Chuyển hóa & Yếu tố nguy cơ: Rối loạn lipid máu, ĐTĐ, thừa cân/béo phì
4. Tiền căn ngoại khoa: Phẫu thuật tim/ngực, đặt stent mạch vành, phẫu thuật dạ dày
5. Thói quen - Dị ứng: Hút thuốc lá (gói-năm), uống rượu bia, căng thẳng/stress, thuốc đang dùng (kháng đông, kháng tiểu cầu, NSAIDs...)
6. Gia đình: Bệnh lý mạch vành sớm, đột tử do tim

---

## Khó thở

Các nguyên nhân gây khó thở: *tim mạch - RL lipid; hô hấp; phù - thận; đái tháo đường*

1. Xác nhận BN có thực sự khó thở:
   - Cảm giác thiếu không khí, ngộp thở, hụt hơi, thở không sâu
   - Mức độ khó thở (theo mMRC hoặc NYHA): Khó thở khi gắng sức nhẹ, khi đi bộ đường bằng, hay khó thở cả khi nghỉ ngơi/thay quần áo?
2. Tính chất khó thở:
   - Hoàn cảnh khởi phát: Đột ngột (tràn khí màng phổi, thuyên tắc phổi, phù phổi cấp, phản vệ) hay từ từ kéo dài (suy tim, COPD, hen)?
   - Thì khó thở: Khó thở thì hít vào (dị vật, phù nề thanh quản), khó thở thì thở ra (hen, COPD) hay cả 2 thì?
   - Diễn tiến & Khó thở theo tư thế:
     - Có khó thở khi nằm phẳng? Giảm khi ngồi dậy (khó thở tựa / orthopnea - gợi ý suy tim)?
     - Khó thở kịch phát về đêm (PND - đột ngột thức giấc phải ngồi dậy thở)?
   - Yếu tố tăng / giảm: Tăng khi gắng sức, thời tiết lạnh, tiếp xúc dị nguyên, khói bụi; Giảm khi nghỉ ngơi, thở oxy, xịt thuốc dãn phế quản?
3. Triệu chứng kèm theo:
   - Ho, khạc đàm (màu sắc, lượng, đàm mủ/nhầy dính)
   - Ho ra máu
   - Khò khè, thở rít (stridor)
   - Đau ngực (kiểu mạch vành hay kiểu màng phổi)
   - Sốt, lạnh run, vã mồ hôi
   - Phù 2 chân, tiểu ít, tăng cân nhanh
   - Hồi hộp, đánh trống ngực, ngất / tiền ngất
4. Tiền căn nội khoa:
   - Tim mạch: Suy tim, Tăng huyết áp, Bệnh mạch vành, Bệnh van tim (hẹp van 2 lá)
   - Hô hấp: Hen phế quản, COPD, Lao phổi, Xơ phổi, Dãn phế quản, Thuyên tắc phổi
   - Khác: Suy thận mạn, Béo phì, Thiếu máu nặng, GERD, Dị ứng/Phản vệ
5. Tiền căn ngoại khoa: Phẫu thuật ngực/tim, chấn thương lồng ngực
6. Thói quen - Dị ứng: Hút thuốc lá (tính số gói-năm), tiếp xúc bụi nghề nghiệp/hóa chất, dị ứng thời tiết/thức ăn
7. Gia đình: Hen phế quản, bệnh lý dị ứng, lao phổi, bệnh tim mạch

---

## Sốt

1. Xác định có thực sự là sốt không:
   - Có đo nhiệt độ bằng nhiệt kế không? (Nhiệt độ bao nhiêu? Đo ở vị trí nào: nách, miệng, hậu môn, tai)
2. Tính chất sốt:
   - Hoàn cảnh khởi phát & Thời gian: Khởi phát cách đây bao lâu? Đột ngột hay từ từ?
   - Mức độ & Tốc độ tăng: Bao nhiêu độ? Tăng nhanh hay tăng chậm?
   - Kiểu sốt & Chu kỳ: Sốt liên tục hay từng cơn? (Thời gian mỗi cơn và khoảng cách giữa các cơn; sốt cách nhật, sốt về chiều...)
   - Dấu hiệu kèm theo cơn sốt: Có lạnh run? Vã mồ hôi? Co giật? Hôn mê?
   - Yếu tố tăng: Sốt nhiều vào buổi nào trong ngày (sáng/chiều/đêm)?
   - Yếu tố giảm: Có dùng thuốc hạ sốt không? Có đáp ứng hạ nhiệt độ tốt không?
3. Triệu chứng kèm theo (Khai thác theo cơ quan):
   - Thần kinh: Nhức đầu, nôn ói, yếu liệt tay chân, choáng váng, ngất, cổ cứng/gượng
   - Hô hấp: Ho, khạc đàm, đau ngực, sổ mũi, nghẹt mũi, khó thở
   - Tim mạch: Đau ngực, khó thở, hồi hộp
   - Tiêu hóa: Đau bụng, vàng da, nôn ói, tiêu chảy
   - Tiết niệu - Sinh dục: Đau hông lưng, đau hạ vị, tiểu buốt, tiểu gắt, tiểu máu, nước tiểu hôi/đục/mủ, kinh nguyệt/xuất huyết âm đạo
   - Cơ xương khớp: Đau nhức cơ, đau khớp, sưng nóng đỏ khớp
   - Da - Mô mềm: Phát ban, ban xuất huyết, vết loét, mụn nhọt, hoại tử, vết cắn/đốt
   - Không do nhiễm trùng (Sụt cân, sợ nóng, rụng tóc): Cường giáp, Bệnh tự miễn (Lupus), Bệnh ác tính / Hội chứng cận ung, Do thuốc, Chấn thương dập cơ
4. Tiền căn:
   - Tiền căn sốt trước đây? Tính chất có giống lần này không? Được chẩn đoán và điều trị gì?
   - Bệnh lý nội khoa: Hô hấp (Lao, tiếp xúc nguồn lao, COVID-19), Tim mạch (THA, viêm nội tâm mạc), Tiêu hóa (Viêm gan, xơ gan, áp-xe gan), Thận niệu (Nhiễm trùng tiểu), Chuyển hóa (Cường giáp, ĐTĐ), Tự miễn (Lupus, viêm khớp dạng thấp), Bệnh ác tính
   - Yếu tố dịch tễ: Đi du lịch gần đây? Nằm viện? Yếu tố nguy cơ lây nhiễm? Tiếp xúc gia súc, gia cầm? Vùng lưu hành sốt xuất huyết, sốt rét?
   - Thuốc đang dùng: Thuốc hạ sốt, kháng sinh, Corticoid, thuốc gây sốt do thuốc
5. Tiền căn ngoại khoa / Thủ thuật: Phẫu thuật gần đây, đặt thông tiểu, cấy ghép thiết bị
6. Thói quen - Dị ứng: Tiêm ngừa/tiêm vắc-xin, dị ứng thuốc, tiếp xúc độc chất
7. Gia đình: Tiền căn lao, ung thư, bệnh lý truyền nhiễm

---

## Ho ra máu

1. Xác nhận có thực sự ho ra máu không:
   - Phân biệt nôn ra máu: Máu xuất hiện sau cơn ho hay sau khi ói?
   - Phân biệt chảy máu hầu họng/mũi miệng: Có cảm giác ngứa cổ, gãi cổ, muốn ho không? Có chảy máu chân răng, chảy máu mũi rồi chảy xuống họng không?
   - Tính chất chất tiết: Máu có lẫn đàm, có bọt, hay lẫn thức ăn/dịch vị? Máu có tính kiềm hay tính acid?
2. Tính chất ho ra máu:
   - Hoàn cảnh khởi phát: Đột ngột, sau khi vận động/gắng sức, khi nằm, hay sau đau ngực?
   - Tính chất máu: Máu dây/sợi trong đàm, máu loãng đỏ tươi, hay máu cục? Có đuôi khái huyết (máu sậm màu dần rồi hết) không?
   - Màu sắc: Đỏ tươi, đỏ bầm, sẫm màu?
   - Lượng máu & Tần suất:
     - Số lần ho ra máu? Lượng máu mỗi lần (ước lượng ml, muỗng cà phê, chén)?
     - Phân loại mức độ: Lượng ít (chỉ vệt đàm / < 50 ml/24h), Trung bình, Lượng nhiều (> 100 ml/24h hoặc > 200 ml/24h)
   - Diễn tiến: Thể tích máu ra tăng hay giảm? Tần suất tăng/giảm? Màu sắc thay đổi như thế nào?
3. Triệu chứng kèm theo:
   - Choáng váng, hoa mắt, ngất, muốn ngất (dấu hiệu mất máu cấp)
   - Vã mồ hôi, lạnh tay chân
   - Khó thở, thở nhanh
   - Sốt, lạnh run
   - Chán ăn, sụt cân, vã mồ hôi đêm (hội chứng nhiễm lao / chán ăn ác tính)
   - Nước tiểu (lượng nước tiểu, màu sắc - tầm soát hội chứng thận-phổi)
4. Tiền căn:
   - Tiền căn ho ra máu trước đây? Ho đàm kéo dài trước đây? Khó thở trước đây?
   - Bệnh lý đường hô hấp: Lao phổi (tiếp xúc người bệnh lao), ung thư phổi, dãn phế quản, hen, COPD, nấm phổi (Aspergilloma), áp-xe phổi
   - Bệnh lý tim mạch: Tăng huyết áp, suy tim, bệnh mạch vành, hẹp van 2 lá, thuyên tắc phổi (yếu tố nguy cơ: nằm lâu, DVT)
   - Bệnh lý thận - Hệ thống: Hội chứng Goodpasture, u hạt Wegener, Lupus ban đỏ
   - Bệnh lý khác: Đái tháo đường, rối loạn đông máu
5. Tiền căn ngoại khoa / Thủ thuật: Phẫu thuật lồng ngực, soi phế quản, chấn thương ngực
6. Thói quen - Dị ứng: Hút thuốc lá (tính gói-năm), ăn cua/ốc sống (sán lá phổi Paragonimus)
7. Gia đình: Lao phổi, ung thư phổi, bệnh lý rối loạn đông máu

---

## Tiểu ít / vô niệu

1. Xác định bệnh nhân có thực sự tiểu ít / vô niệu:
   - Hoàn cảnh khởi phát & Thời gian: Xuất hiện đột ngột hay từ từ? Cách đây bao lâu?
   - Lượng nước xuất:
     - Số lần đi tiểu? Lượng nước tiểu mỗi lần (tổng lượng nước tiểu 24g < 400 ml/24h là tiểu ít, < 100 ml/24h là vô niệu)?
     - Các đường mất nước khác: Nôn ói, tiêu chảy, vã mồ hôi, xuất huyết, bỏng, dịch dẫn lưu (khai thác đầy đủ số lần, lượng)?
   - Lượng nước nhập: Lượng nước uống, thức ăn lỏng (cháo, súp), lượng dịch truyền nhập vào?
   - Bilan nước: Đánh giá cân bằng nước nhập - xuất? Sự tăng/giảm cân nặng ngắn hạn?
2. Tính chất của nước tiểu:
   - Màu sắc (vàng trong, sậm màu như trà đặc, đỏ, xá xị...), độ đục/trong
   - Mùi nước tiểu (khai, hôi...)
   - Có kèm máu, máu cục, bọt (tiểu bọt), sỏi, mủ không?
3. Triệu chứng kèm theo:
   - Rối loạn đi tiểu: Tiểu khó, tiểu rát, tiểu buốt, tiểu đêm, tia nước tiểu yếu/ngắt quãng
   - Đau bụng, đau vùng hạ vị, đau hông lưng (cơn đau quặn thận)
   - Sốt, lạnh run, vã mồ hôi
   - Khát nước nhiều, chóng mặt, hoa mắt (dấu hiệu mất nước / hạ huyết áp tư thế)
   - Phù (nặng mi mắt, phù chân)
   - Bệnh hệ thống: Phát ban trên da, đau khớp, loét miệng, nhạy cảm ánh sáng
4. Tiền căn:
   - Tiền căn tiểu ít trước đây? Giống lần này không? Chẩn đoán và điều trị?
   - Bệnh lý hệ tiết niệu: Bệnh tuyến tiền liệt (phì đại/ung thư TTL), suy thận mạn/cấp, nhiễm trùng tiểu, u bướu hệ niệu, sỏi thận-niệu quản
   - Bệnh lý tim mạch: THA, suy tim
   - Bệnh lý gan mật: Viêm gan, xơ gan (hội chứng gan thận)
   - Chuyển hóa: Đái tháo đường, Gout
   - Bệnh hệ thống: Lupus ban đỏ, Amyloidosis, hội chứng Goodpasture
   - Thuốc đang dùng: Thuốc hạ HA (ức chế men chuyển, ức chế thụ thể), NSAIDs, thuốc cản quang, thuốc lợi tiểu, kháng sinh độc thận (Aminoglycosides, Vancomycin...)
5. Tiền căn ngoại khoa / Thủ thuật: Phẫu thuật hệ tiết niệu, mổ tuyến tiền liệt, xạ trị vùng chậu
6. Thói quen - Dị ứng: Hút thuốc lá, uống rượu bia, dị ứng thuốc, tiếp xúc độc chất (kim loại nặng, mật gấu, mật cá, ong đốt, rắn cắn)
7. Gia đình: Bệnh thận mạn, bệnh thận đa nang, hội chứng Alport, bệnh tim mạch

---

## Tiểu máu

1. Xác nhận có thực sự là tiểu máu không:
   - Loại trừ do thực phẩm: Có sử dụng thực phẩm màu đỏ (củ cải đường, củ cải đỏ, mâm xôi, việt quất, thực phẩm phẩm màu)?
   - Loại trừ do thuốc: Khai thác dùng thuốc Rifampicin, Chloroquine, Methyldopa, Levodopa...
   - Loại trừ máu từ nguồn khác: Có đang hành kinh (đối với nữ)? Có chảy máu từ trĩ, nứt kẽ hậu môn?
   - Khác: Tiền căn chấn thương, dập nát cơ (tiểu Myoglobin)?
2. Tính chất tiểu máu:
   - Hoàn cảnh khởi phát: Đột ngột, sau vận động mạnh, sau chấn thương, sau cơn đau hông lưng? Cách đây bao lâu?
   - Thời điểm xuất hiện (Nghiệm pháp 3 ly): Xuất hiện lúc bắt đầu đi tiểu (đầu dòng - niệu đạo)? Kết thúc đi tiểu (cuối dòng - bàng quang/tuyến tiền liệt)? Hay toàn bộ quá trình đi tiểu (toàn dòng - thận/niệu quản)?
   - Lượng & Tần suất: Lượng nước tiểu? Số lần đi tiểu?
   - Màu sắc: Đỏ hồng, đỏ cam, xá xị, trà đậm...
   - Thành phần bất thường: Có lẫn máu cục không? Có đục/trong? Có lẫn sỏi, mủ, bọt không?
3. Triệu chứng kèm theo:
   - Đau bụng, đau hông lưng (cơn đau quặn thận), đau hạ vị
   - Sốt, lạnh run
   - Tiểu rát, tiểu buốt, tiểu lắt nhắt, tiểu gấp
   - Phù (mặt, mi mắt, chân)
   - Bệnh hệ thống: Đau khớp, hồng ban trên da (hình cánh bướm), ho ra máu (hội chứng thận-phổi)
4. Tiền căn:
   - Tiền căn tiểu đỏ / tiểu máu trước đây? Tính chất có giống lần này không? Được chẩn đoán và điều trị gì?
   - Bệnh lý hệ tiết niệu: Sỏi thận/niệu quản, u bướu hệ niệu, hội chứng Goodpasture, nhiễm trùng tiểu, viêm cầu thận
   - Tiền căn nhiễm trùng: Có viêm họng trước đó 2 tuần không? Viêm da/mụn nhọt trước đó 6 tuần không? (Nghi viêm cầu thận cấp hậu nhiễm liên cầu trùng)
   - Bệnh lý huyết học / Bệnh đông máu: Thalassemia, hồng cầu hình liềm, thiếu G6PD, giảm tiểu cầu, xuất huyết giảm tiểu cầu
   - Bệnh lý khác: Đái tháo đường, THA
   - Thủ thuật: Đặt thông tiểu, soi bàng quang gần đây
5. Tiền căn ngoại khoa: Phẫu thuật hệ tiết niệu, mổ lấy sỏi, tán sỏi
6. Thói quen - Dị ứng: Hút thuốc lá (yếu tố nguy cơ u bàng quang/thận), uống rượu bia, thuốc đang dùng (kháng đông, NSAIDs)
7. Gia đình: Tiền căn lao, ung thư, hội chứng Goodpasture, hội chứng Alport, bệnh thận màng đáy mỏng, thận đa nang

---

## Phù

1. BN có thực sự phù:
   - Nặng mi mắt
   - Mang dép chật, mặc quần chật, dây nịt chật, ngón tay đeo nhẫn chật
   - Bilan nước? (Tối thiểu ngày uống bao nhiêu nước và lượng nước tiểu)
2. Tính chất của phù:
   - Phù cách đây bao lâu và hoàn cảnh khởi phát
   - Phù diễn tiến theo vị trí - hướng lan với tốc độ nhanh/chậm + tăng cân
   - Yếu tố tăng / giảm
   - Mức độ phù: ảnh hưởng đến đời sống sinh hoạt
3. TC kèm theo:
   - Sưng, nóng, đỏ, đau vùng phù
   - Tính chất nước tiểu: màu sắc, mùi, kèm máu, mủ?
   - Khó thở, đau ngực
   - Sốt, sụt cân, chán ăn
   - Vàng da, nôn ra máu, tiêu phân đen, bụng to
   - Đau khớp, phát ban, loét miệng
4. Tiền căn nội khoa:
   - Bệnh lý tim mạch: Suy tim? THA?
   - Bệnh lý thận: Suy thận? Viêm họng, viêm da trước đó?
   - Các bệnh gây phù khu trú: Suy van tĩnh mạch? Chấn thương?
   - Bệnh lý gan: Viêm gan B (chích ngừa?), Xơ gan?
   - Chuyển hóa: Đái tháo đường?
   - Bệnh hệ thống: Lupus, Amyloidosis, hội chứng Goodpasture
   - Thuốc: NSAIDs, Cyclosporine, thuốc dãn mạch, Steroid...
5. Bệnh lý ngoại khoa: Phẫu thuật? Xạ trị?
6. Thói quen - Dị ứng: Hút thuốc lá, uống rượu bia, chế độ ăn, dị ứng, tiếp xúc độc chất: mật gấu, ong đốt, rắn cắn
7. Gia đình: Lao, ung thư, bệnh tim mạch, bệnh thận (bệnh thận mạn, bệnh thận IgA, hội chứng Alport, thận đa nang...)

---

## XHTH

1. Xác nhận sự hiện diện thực sự của XHTH:
   - Nôn ra máu: Phân biệt với ho ra máu (ngứa họng, ho khạc, máu có bọt), chảy máu hầu họng/mũi miệng chảy xuống rồi ói ra, nôn ra thực phẩm màu đỏ (tiết canh, dưa hấu, xí muội).
   - Tiêu phân đen / Tiêu máu: Phân biệt tiêu phân đen do thuốc (Bismuth, thực phẩm bổ sung sắt, than hoạt), thực phẩm màu đỏ/đen, táo bón.
2. Tính chất của XHTH:
   - Hoàn cảnh khởi phát: Đột ngột, sau gắng sức/chấn thương, sau nôn ói nhiều lần (Mallory-Weiss), sau dùng thuốc? Cách đây bao lâu?
   - Nôn ra máu: Số lần nôn? Lượng máu mỗi lần? Màu sắc (đỏ tươi, đỏ bầm, máu cục, lẫn thức ăn/dịch vị)? Hiện tại còn nôn ra máu không?
   - Tiêu phân đen / Tiêu máu: Số lần đi tiêu? Lượng phân mỗi lần? Màu sắc (đen như nhựa đường/bã cà phê, đỏ bầm, đỏ tươi, đen toàn bãi hay lẫn phân vàng)? Mùi phân (hôi khắm đặc trưng)? Tính chất phân (lỏng, sệt, đặc, bóng)?
   - Diễn tiến XHTH: Đang diễn tiến ồn ào, tạm ngưng hay tái phát?
3. Triệu chứng kèm theo (Chẩn đoán mức độ mất máu & biến chứng):
   - Dấu hiệu mất máu / giảm tưới máu cơ quan: Hoa mắt, chóng mặt, xây sẩm khi thay đổi tư thế, vã mồ hôi lạnh, khát nước nhiều, ngất/tiền ngất, lo âu, lơ mơ
   - Thận: Nước tiểu ít, sậm màu (đánh giá suy thận cấp trước thận)
   - Tiêu hóa: Đau bụng (đau vùng thượng vị, đau dọc khung đại tràng), ợ hơi, ợ chua, chán ăn, sụt cân
   - Gan mật: Vàng da, bụng to, xuất huyết dưới da
4. Tiền căn:
   - Tiền căn XHTH trước đây? Tính chất giống lần này không? Tiền căn nội soi tiêu hóa (kết quả và chẩn đoán)?
   - Bệnh lý tiêu hóa: Trào ngược dạ dày thực quản (GERD), nhiễm *H. pylori*, loét dạ dày - tá tràng, trĩ, polyp, ung thư tiêu hóa
   - Bệnh lý gan mật (Tăng áp TMC): Viêm gan siêu vi B/C, xơ gan, chủng ngừa viêm gan, các hành vi nguy cơ (xăm mình, truyền máu, tiêm chích ma túy, quan hệ không an toàn)
   - Bệnh lý khác: Đái tháo đường, THA, bệnh tim mạch, bệnh lý huyết học/đông máu
   - Thuốc đang sử dụng (Rất quan trọng): NSAIDs, Corticoid, Aspirin, thuốc kháng kết tập tiểu cầu, thuốc kháng đông
5. Tiền căn ngoại khoa: Phẫu thuật dạ dày - ruột, cắt trĩ, phẫu thuật mạch máu
6. Thói quen - Dị ứng: Hút thuốc lá, uống rượu bia (tính lượng g cồn/ngày, số năm), stress cuộc sống
7. Gia đình: Lao, ung thư tiêu hóa, viêm gan B/C, xơ gan

---

## Bụng to

1. Xác nhận có thật sự là báng bụng không (Loại trừ 6F):
   - Béo phì (Fat): Bụng đã to sẵn từ trước chưa?
   - Thai (Fetus): Chu kỳ kinh nguyệt? Trễ kinh?
   - Ứ phân (Feces): Đi tiêu thế nào? Có táo bón kéo dài không?
   - Trướng hơi (Flatus): Có trung tiện (xì hơi) được không? Nghi ngờ tắc ruột?
   - U bụng (Fatal tumor): Có sờ thấy khối bất thường vùng bụng không?
   - Cầu bàng quang (Fluid / Bladder): Có mắc tiểu không? Đi tiểu được không?
2. Tính chất của báng bụng:
   - Hoàn cảnh khởi phát: Đột ngột hay từ từ tiến triển?
   - Thời gian: Bụng to xuất hiện bao lâu rồi?
   - Diễn tiến: Bụng to dần, tăng cân, chật quần áo/dây nịt, rốn lồi, hay xẹp bớt khi dùng thuốc lợi tiểu?
   - Yếu tố tăng / giảm: Thay đổi theo chế độ ăn mặn, tư thế nằm/ngồi, dùng thuốc?
   - Mức độ ảnh hưởng: Có gây khó thở khi nằm, thoát vị rốn/bẹn, ăn mau no, căng tức bụng nhiều không?
3. Triệu chứng kèm theo:
   - Phù 2 chân: Khai thác tính chất phù và thứ tự xuất hiện (phù chân xuất hiện trước bụng to hay bụng to trước phù chân).
   - Nước tiểu: Lượng nước tiểu, màu sắc, có bọt/đục không.
   - Gan mật: Vàng da, vàng mắt, sao mạch, lòng bàn tay son, xuất huyết dưới da.
   - Tiêu hóa: Chán ăn, sụt cân, tiêu chảy, táo bón, nôn ra máu, tiêu phân đen, phân bạc màu.
   - Hô hấp: Khó thở (đặc biệt khi nằm), ho, đau ngực.
   - Toàn thân: Sốt, lạnh run, vã mồ hôi đêm, ớn lạnh về chiều (hội chứng nhiễm lao / chán ăn ác tính).
4. Tiền căn:
   - Tiền căn bụng to trước đây? Tính chất so với lần này? Chẩn đoán và điều trị?
   - Bệnh gan: Viêm gan siêu vi B, C, xơ gan, viêm gan tự miễn, gan nhiễm mỡ.
   - Nguy cơ lây nhiễm viêm gan: Chích ngừa viêm gan? Tiêm chích ma túy, chữa răng, xăm mình/môi, truyền máu, QHTD không an toàn, chạy thận nhân tạo...
   - Bệnh thận: Hội chứng thận hư, suy thận mạn.
   - Bệnh tim mạch: Suy tim (suy tim toàn bộ/phải), THA, viêm màng ngoài tim co thắt.
   - Bệnh lý khác: Lao màng bụng (tiếp xúc nguồn lao), bệnh ác tính (ung thư gan, dạ dày, buồng trứng...), ĐTĐ, RLM.
   - Thuốc đang dùng điều trị.
5. Bệnh lý ngoại khoa: Phẫu thuật vùng bụng - chậu, hóa trị, xạ trị.
6. Sản khoa (ở nữ): Tiền căn PARA, kinh nguyệt, phẫu thuật phụ khoa.
7. Thói quen - Dị ứng: Hút thuốc lá, uống rượu bia (tính lượng g cồn/ngày, số năm), chế độ ăn mặn/thiếu đạm, lối sống.
8. Gia đình: Bệnh gan mật (viêm gan B/C, xơ gan), bệnh thận, lao, ung thư.

---

## Vàng da

1. Xác nhận có thật sự vàng da do tăng Bilirubin không:
   - Có thấy vàng da? Vàng mắt (củng mạc mắt)?
   - Loại trừ giả vàng da do thực phẩm: Ăn nhiều củ cải đỏ, cà rốt, đu đủ, cà chua, củ dền (chứa Beta-carotene) `\→` Củng mạc mắt KHÔNG vàng.
   - Loại trừ do thuốc: Quinine, Chloroquine, thuốc sốt rét...
2. Tính chất của vàng da:
   - Hoàn cảnh khởi phát: Sau truyền máu, sau phẫu thuật đường mật, sau nhiễm siêu vi/hội chứng giả cúm, sau dùng thuốc, hay khởi phát đột ngột?
   - Thời gian: Vàng da xuất hiện bao lâu rồi (cấp tính hay mạn tính)?
   - Diễn tiến: Vàng da tăng dần (bệnh lý ác tính chèn ép đường mật)? Hay lúc tăng lúc giảm/tái phát từng đợt (sỏi đường mật, tán huyết)?
   - Mức độ & Màu sắc: Vàng nhẹ từng đợt / vàng chanh (tán huyết); Vàng cam (bệnh tế bào gan); Vàng sậm ngả xanh rêu (tắc mật kéo dài)?
3. Triệu chứng kèm theo (Chẩn đoán nguyên nhân & Biến chứng đe dọa tử vong):
   - Hội chứng tắc mật: Đau bụng (cơn đau quặn mật HS (P)), ngứa toàn thân, phân bạc màu (như phân cò), nước tiểu sậm màu như nước trà đậm (có bọt vàng).
   - Dấu hiệu đe dọa tử vong cần loại trừ khẩn:
     - *Sốc nhiễm trùng đường mật:* Tam chứng Charcot (Đau HS (P) `\→` Sốt `\→` Vàng da) hoặc Ngũ chứng Reynolds (kèm vã mồ hôi, tụt HA, rối loạn tri giác).
     - *Suy gan cấp:* Rối loạn tri giác (Coma), rối loạn đông máu (Coagulation), vàng da tiến triển nhanh (Color) - Quy tắc 3C.
     - *Cơn tán huyết cấp:* Thiếu máu cấp, sốt, đau hông lưng, nước tiểu màu xá xị/đỏ sẫm.
   - Khác: Chán ăn, mệt mỏi, đau cơ, sụt cân, sốt, lạnh run, vã mồ hôi, nôn ra máu, tiêu phân đen, phù, bụng to.
4. Tiền căn:
   - Tiền căn vàng da trước đây? Tính chất so với lần này? Chẩn đoán và điều trị?
   - Bệnh gan: Viêm gan siêu vi B, C, xơ gan, viêm gan tự miễn...
   - Nguy cơ lây nhiễm viêm gan: Chích ngừa viêm gan? Tiêm chích ma túy, xăm mình/môi, xỏ khuyên, chữa răng, truyền máu, QHTD không an toàn, chạy thận nhân tạo...
   - Bệnh đường mật: Sỏi mật, nhiễm trùng đường mật, phẫu thuật đường mật cũ.
   - Bệnh lý huyết học: Tán huyết, thiếu máu mạn, du lịch vùng sốt rét...
   - Chuyển hóa & Khác: Đái tháo đường, RLM, bệnh tim mạch (suy tim).
   - Thuốc đang sử dụng: Thuốc độc cho gan (Paracetamol, INH, Rifampicin, thuốc nam/thuốc bắc...).
5. Tiền căn ngoại khoa: Phẫu thuật đường mật, cắt túi mật, phẫu thuật tụy/dạ dày.
6. Sản khoa (ở nữ): Tiền căn PARA, thai kỳ (vàng da ứ mật thai kỳ).
7. Thói quen - Dị ứng: Hút thuốc lá, uống rượu bia (tính g cồn/ngày, số năm).
8. Gia đình: Bệnh gan mật (viêm gan B/C, xơ gan), bệnh lý huyết học (thiếu máu tán huyết, bệnh Wilson, tăng Bilirubin bẩm sinh: Gilbert, Crigler-Najjar), ung thư, lao.
