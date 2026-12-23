## Nguyên nhân tiểu máu

```matrix
title: "Nguyên nhân tiểu máu"
note: "Chấm đầu cột: đỏ = cấp, xanh dương = mạn, xám = sách chưa nêu rõ. Dấu * = tự suy luận, không có trong sách, chưa tra nguồn ngoài."
layout: { head: 92, min: 720 }
tabs:
  - label: "Trước / ngoài cầu thận"
    sub: "mạch máu, thận, đường tiết niệu"
    default: true
    sections:
      - title: "1. Cả nhóm"
        columns:
          - { id: ngoai, label: "Ngoài cầu thận" }
        rows:
          - name: "Khẳng định"
            cells:
              ngoai:
                - { k: LS, t: "Máu cục hoặc sợi máu: gần như chắc chắn từ đường tiết niệu" }
                - { k: CLS, t: "Hình ảnh học hoặc soi bàng quang thấy tổn thương giải thích được" }
          - name: "Đặc điểm"
            cells:
              ngoai:
                - { k: LS, t: "Đầu hoặc cuối dòng, có thể toàn dòng nếu nặng hoặc tại thận; hồng, đỏ tươi" }
                - { k: LS, t: "Kích thích đường tiểu dưới, cơn đau quặn thận, bí tiểu" }
                - { k: LS, t: "Tiền căn nhiễm trùng tiểu, sỏi, lạm dụng giảm đau, chấn thương, nguy cơ ung thư" }
                - { k: CLS, t: "Hồng cầu đồng dạng (tròn đều hoặc gai đều), không trụ hồng cầu" }
                - { k: CLS, t: "Đạm niệu ít gặp, < 1 g/L khi tiểu máu nhiều" }
          - name: "Loại trừ"
            cells:
              ngoai:
                - { k: LS, t: "Không có yếu tố chắc chắn; toàn dòng vẫn có thể ngoài cầu thận" }
                - { k: CLS, t: "Hình ảnh học âm tính chưa loại được: cần soi bàng quang" }
      - title: "2. Trước cầu thận: đông máu, mạch máu"
        columns:
          - { id: dong-mau, label: "Rối loạn đông máu", sub: "Chưa rõ", dot: gray }
          - { id: tac-mach, label: "Tắc mạch thận", sub: "Cấp", dot: red }
          - { id: di-dang, label: "Dị dạng, rò, phình mạch", sub: "Chưa rõ", dot: gray }
          - { id: tha, label: "THA ác tính", sub: "Cấp", dot: red }
        rows:
          - name: "Khẳng định"
            cells:
              dong-mau: "chưa nêu"
              tac-mach:
                - { k: CLS, t: "CTA / MRA: tắc hẹp động mạch thận" }
                - { k: CLS, t: "Siêu âm mạch máu: huyết khối tĩnh mạch thận" }
              di-dang:
                - { k: CLS, t: "CTA / MRA thấy rò động tĩnh mạch, túi phình, u mạch" }
              tha:
                - { k: LS, t: "THA độ 3" }
                - { k: CLS, t: "Đáy mắt xuất huyết võng mạc và/hoặc phù gai" }
          - name: "Đặc điểm"
            cells:
              dong-mau:
                - { k: LS, t: "Hemophilia, quá liều aspirin, heparin, warfarin" }
                - { k: LS, t: "Thường kèm xuất huyết nơi khác" }
              tac-mach:
                - { k: LS, t: "Đau hông lưng cấp kèm tiểu máu" }
                - { k: LS, t: "Huyết khối tĩnh mạch: biến chứng của hội chứng thận hư" }
              di-dang:
                - { k: CLS, t: "Nghĩ đến khi tiểu máu không rõ nguyên nhân" }
              tha:
                - { k: LS, t: "Đau đầu, suy tim, dấu thần kinh" }
                - { k: CLS, t: "Hồng cầu, protein niệu có khi (+), hiếm trụ hồng cầu" }
          - name: "Loại trừ"
            cells:
              dong-mau:
                - { k: LS, t: "Đang dùng kháng đông KHÔNG loại nguyên nhân khác, vẫn phải tầm soát" }
              tac-mach: "chưa nêu"
              di-dang: "chưa nêu"
              tha:
                - { k: LS, t: "Huyết áp không tăng nặng thì không nghĩ đến*" }
      - title: "3. Thận"
        columns:
          - { id: vdbt, label: "Viêm đài bể thận cấp", sub: "Cấp", dot: red }
          - { id: lao, label: "Lao niệu", sub: "Chưa rõ", dot: gray }
          - { id: u-than, label: "U thận", sub: "Chưa rõ", dot: gray }
          - { id: da-nang, label: "Thận đa nang", sub: "Mạn", dot: blue }
        rows:
          - name: "Khẳng định"
            cells:
              vdbt:
                - { k: LS, t: "Triệu chứng kèm bạch cầu niệu, vi trùng niệu (≥ 2/3 tiêu chuẩn)" }
                - { k: CLS, t: "Cấy ≥ 10^4 khúm/mL (nữ, không phức tạp)" }
              lao:
                - { k: CLS, t: "Soi Ziehl-Neelsen, cấy Loewenstein hoặc PCR lao nước tiểu" }
              u-than:
                - { k: CLS, t: "CT / MRI thấy khối u" }
              da-nang:
                - { k: CLS, t: "Siêu âm: thận lớn, nhiều nang, mất ranh vỏ tủy" }
          - name: "Đặc điểm"
            cells:
              vdbt:
                - { k: LS, t: "Sốt cao lạnh run, đau góc sườn lưng, rung thận (+)" }
                - { k: CLS, t: "Bạch cầu niệu, trụ bạch cầu" }
              lao:
                - { k: LS, t: "Gầy suy kiệt, gia đình có người lao, tổn thương mào tinh" }
                - { k: CLS, t: "Tiểu bạch cầu vô khuẩn" }
              u-than:
                - { k: LS, t: "> 35 tuổi, nam, hút thuốc, aristolochic acid; thiếu máu" }
              da-nang:
                - { k: LS, t: "Di truyền trội; đau hông lưng; tiểu máu sau gắng sức; THA sớm" }
                - { k: CLS, t: "Có thể kèm nang gan, nang tụy" }
          - name: "Loại trừ"
            cells:
              vdbt:
                - { k: LS, t: "Không sốt ở người già, đái tháo đường KHÔNG loại trừ" }
              lao:
                - { k: CLS, t: "Cấy nước tiểu thường âm tính không loại được lao*" }
              u-than:
                - { k: CLS, t: "Siêu âm không phân biệt lành, ác (trừ angiomyolipoma)" }
                - { k: CLS, t: "CT có thể bỏ sót u nhỏ" }
              da-nang:
                - { k: LS, t: "Khoảng 5% không có tiền căn gia đình" }
      - title: "4. Thận: mô kẽ, chấn thương, gắng sức"
        columns:
          - { id: mo-ke, label: "Viêm mô kẽ thận cấp", sub: "Cấp", dot: red }
          - { id: nhu, label: "Hoại tử nhú thận", sub: "Chưa rõ", dot: gray }
          - { id: chan-thuong, label: "Chấn thương, thủ thuật", sub: "Cấp", dot: red }
          - { id: gang-suc, label: "Gắng sức", sub: "Cấp", dot: red }
        rows:
          - name: "Khẳng định"
            cells:
              mo-ke:
                - { k: CLS, t: "Sinh thiết thận" }
              nhu:
                - { k: CLS, t: "Siêu âm, chụp đài bể thận ngược dòng cản quang" }
              chan-thuong:
                - { k: CLS, t: "CT / MRI thấy tổn thương" }
              gang-suc:
                - { k: CLS, t: "Thử lại sau nghỉ 4-6 tuần thấy hết tiểu máu" }
          - name: "Đặc điểm"
            cells:
              mo-ke:
                - { k: LS, t: "Dùng thuốc (kháng sinh, NSAIDs); sốt, phát ban, đau khớp" }
                - { k: CLS, t: "Bạch cầu ái toan máu và niệu, trụ bạch cầu" }
              nhu:
                - { k: LS, t: "Lạm dụng giảm đau, đái tháo đường, hồng cầu hình liềm, ghép thận" }
              chan-thuong:
                - { k: LS, t: "Té ngã, va đập, đặt thông tiểu, soi bàng quang" }
              gang-suc:
                - { k: LS, t: "Sau vận động nặng, lành tính, thoáng qua" }
          - name: "Loại trừ"
            cells:
              mo-ke:
                - { k: LS, t: "Chỉ khoảng 30% đủ tam chứng: thiếu không loại trừ" }
              nhu: "chưa nêu"
              chan-thuong: "chưa nêu"
              gang-suc:
                - { k: CLS, t: "Còn tiểu máu sau nghỉ: phải tìm nguyên nhân khác*" }
      - title: "5. Niệu quản, bàng quang"
        columns:
          - { id: soi, label: "Sỏi niệu", sub: "Chưa rõ", dot: gray }
          - { id: vbq, label: "Viêm bàng quang cấp", sub: "Cấp", dot: red }
          - { id: vbq-xh, label: "VBQ xuất huyết", sub: "Chưa rõ", dot: gray }
          - { id: u-bq, label: "U bàng quang", sub: "Chưa rõ", dot: gray }
          - { id: san, label: "Sán máng", sub: "Chưa rõ", dot: gray }
        rows:
          - name: "Khẳng định"
            cells:
              soi:
                - { k: LS, t: "Tiểu ra sỏi" }
                - { k: CLS, t: "Thấy sỏi trên KUB, siêu âm, CT" }
              vbq:
                - { k: CLS, t: "Triệu chứng kèm cấy ≥ 10^3 khúm/mL (nữ)" }
              vbq-xh:
                - { k: CLS, t: "Soi bàng quang" }
              u-bq:
                - { k: CLS, t: "Soi bàng quang thấy u" }
              san: "chưa nêu"
          - name: "Đặc điểm"
            cells:
              soi:
                - { k: LS, t: "Đau quặn thận lan bẹn đùi, tiền căn sỏi" }
                - { k: CLS, t: "Có thể tăng canxi, acid uric niệu" }
              vbq:
                - { k: LS, t: "Gắt buốt, lắt nhắt, đau hạ vị, máu cuối dòng, không sốt" }
                - { k: CLS, t: "Bạch cầu niệu, nitrite (+)" }
              vbq-xh:
                - { k: LS, t: "Cyclophosphamide, xạ trị vùng chậu" }
              u-bq:
                - { k: LS, t: "Lớn tuổi, thuốc lá, hóa chất nhuộm; máu cục" }
                - { k: CLS, t: "Tế bào học nước tiểu tìm tế bào ác" }
              san:
                - { k: LS, t: "Schistosoma haematobium; viêm bàng quang, niệu đạo; có thể gây ung thư" }
          - name: "Loại trừ"
            cells:
              soi:
                - { k: CLS, t: "KUB âm tính không loại được sỏi không cản quang*" }
              vbq:
                - { k: CLS, t: "Nitrite và leukocyte esterase đều âm: tìm nguyên nhân khác, cấy (thai phụ: không loại trừ)" }
              vbq-xh: "chưa nêu"
              u-bq:
                - { k: CLS, t: "Hình ảnh học âm tính không loại: soi bàng quang" }
              san: "chưa nêu"
      - title: "6. Niệu đạo, tiền liệt tuyến"
        columns:
          - { id: nieu-dao, label: "Viêm niệu đạo cấp", sub: "Cấp", dot: red }
          - { id: vtlt, label: "Viêm tiền liệt tuyến cấp", sub: "Cấp", dot: red }
          - { id: u-tlt, label: "Phì đại, u tiền liệt tuyến", sub: "Chưa rõ", dot: gray }
        rows:
          - name: "Khẳng định"
            cells:
              nieu-dao: "chưa nêu"
              vtlt: "chưa nêu"
              u-tlt:
                - { k: CLS, t: "Siêu âm, soi bàng quang phát hiện" }
          - name: "Đặc điểm"
            cells:
              nieu-dao:
                - { k: LS, t: "Hội chứng niệu đạo cấp, tiểu đục đầu dòng" }
                - { k: LS, t: "Chlamydia, lậu, Herpes simplex" }
              vtlt:
                - { k: LS, t: "Sốt cao lạnh run, đau gần hậu môn, tuyến sưng nóng đau" }
                - { k: LS, t: "Thể mạn: nhiễm trùng tiểu tái phát" }
              u-tlt:
                - { k: LS, t: "Nam > 50 tuổi, tiểu ngập ngừng, tia yếu" }
          - name: "Loại trừ"
            cells:
              nieu-dao: "chưa nêu"
              vtlt: "chưa nêu"
              u-tlt: "chưa nêu"
  - label: "Tại cầu thận"
    sub: "bệnh cầu thận nguyên phát, thứ phát"
    caption: "Ít gây tiểu máu, không nghĩ đầu tiên: đái tháo đường (tiểu đạm đơn thuần), sang thương tối thiểu (cặn lắng thường bình thường), bệnh cầu thận màng."
    sections:
      - title: "1. Cả nhóm"
        columns:
          - { id: cau-than, label: "Tại cầu thận" }
        rows:
          - name: "Khẳng định"
            cells:
              cau-than:
                - { k: CLS, t: "Trụ hồng cầu" }
                - { k: CLS, t: "Hồng cầu biến dạng > 80%, acanthocyte ≥ 5%" }
          - name: "Đặc điểm"
            cells:
              cau-than:
                - { k: LS, t: "Toàn dòng; đỏ sậm, nâu, màu coca" }
                - { k: LS, t: "Phù, THA, tiểu ít, đau hông lưng nhẹ" }
                - { k: LS, t: "Tiền căn nhiễm trùng hầu họng, da; gia đình có bệnh thận" }
                - { k: CLS, t: "Đạm niệu > 1-2 g/L; giảm chức năng thận khi viêm hoạt tính cao" }
          - name: "Loại trừ"
            cells:
              cau-than:
                - { k: LS, t: "Máu cục hầu như không gặp, nhưng không loại được (bệnh thận IgA)" }
                - { k: CLS, t: "Không đạm niệu không loại được (tiểu máu đơn độc)" }
      - title: "2. Tiểu máu đơn độc hoặc tái phát"
        columns:
          - { id: iga, label: "Bệnh thận IgA", sub: "Mạn, có đợt cấp", dot: blue }
          - { id: mdm, label: "Màng đáy mỏng", sub: "Chưa rõ", dot: gray }
          - { id: alport, label: "Alport", sub: "Mạn, tiến triển", dot: blue }
        rows:
          - name: "Khẳng định"
            cells:
              iga:
                - { k: CLS, t: "Sinh thiết: lắng đọng ưu thế IgA ở gian mạch" }
              mdm:
                - { k: CLS, t: "Mô bệnh học: màng đáy cầu thận mỏng" }
              alport: "chưa nêu"
          - name: "Đặc điểm"
            cells:
              iga:
                - { k: LS, t: "Tiểu máu đại thể ngay sau nhiễm trùng hô hấp trên hoặc tiêu hóa" }
                - { k: LS, t: "Hay gặp 20-30 tuổi, nam > nữ" }
                - { k: CLS, t: "IgA máu tăng (khoảng 30%); C3, C4 bình thường" }
              mdm:
                - { k: LS, t: "Có tính gia đình, tiên lượng tốt, hiếm suy thận" }
                - { k: CLS, t: "Tiểu máu đơn độc kéo dài" }
              alport:
                - { k: LS, t: "Di truyền; điếc, giảm thị lực" }
                - { k: CLS, t: "Tiểu đạm, giảm chức năng thận; có thể phân tích gen" }
          - name: "Loại trừ"
            cells:
              iga:
                - { k: CLS, t: "IgA máu bình thường không loại trừ" }
              mdm: "không có yếu tố chắc chắn"
              alport: "không có yếu tố chắc chắn"
      - title: "3. Viêm thận cấp, tiến triển nhanh"
        columns:
          - { id: hau-nhiem, label: "Hậu nhiễm liên cầu", sub: "Cấp", dot: red }
          - { id: gbm, label: "Goodpasture", sub: "Cấp", dot: red }
          - { id: anca, label: "Viêm mạch ANCA", sub: "Cấp", dot: red }
          - { id: vntm, label: "Do viêm nội tâm mạc", sub: "Cấp", dot: red }
        rows:
          - name: "Khẳng định"
            cells:
              hau-nhiem:
                - { k: LS, t: "Bệnh cảnh điển hình là đủ, không cần sinh thiết" }
              gbm:
                - { k: LS, t: "Ho ra máu kèm viêm cầu thận tiến triển nhanh" }
                - { k: CLS, t: "Anti-GBM nồng độ cao" }
              anca:
                - { k: LS, t: "Triệu chứng toàn thân của viêm mạch" }
                - { k: CLS, t: "ANCA cao, cấy máu âm, sinh thiết cơ quan khác có viêm mạch" }
              vntm: "chưa nêu"
          - name: "Đặc điểm"
            cells:
              hau-nhiem:
                - { k: LS, t: "1-2 tuần sau viêm họng, viêm da; hay gặp trẻ 2-6 tuổi" }
                - { k: LS, t: "Phù, THA, tiểu ít" }
                - { k: CLS, t: "ASO, C3 giảm, C4 bình thường" }
              gbm:
                - { k: LS, t: "Xuất huyết phổi" }
                - { k: CLS, t: "Viêm cầu thận liềm; đôi khi ANCA (+)" }
              anca:
                - { k: LS, t: "Wegener: tổn thương hô hấp trên và dưới" }
                - { k: CLS, t: "c-ANCA (Wegener); p-ANCA (viêm đa động mạch vi thể)" }
              vntm:
                - { k: LS, t: "Âm thổi ở tim, dấu nhiễm khuẩn huyết" }
                - { k: CLS, t: "Cấy máu; C3 giảm, C4 bình thường" }
          - name: "Loại trừ"
            cells:
              hau-nhiem:
                - { k: CLS, t: "Không điển hình hoặc không cải thiện: sinh thiết để phân biệt IgA, tăng sinh màng, liềm" }
              gbm: "chưa nêu"
              anca: "chưa nêu"
              vntm: "chưa nêu"
      - title: "4. Bệnh hệ thống"
        columns:
          - { id: lupus, label: "Viêm thận lupus", sub: "Mạn, từng đợt", dot: blue }
          - { id: hsp, label: "Henoch-Schönlein", sub: "Chưa rõ", dot: gray }
          - { id: hus, label: "HUS / TTP", sub: "Cấp", dot: red }
        rows:
          - name: "Khẳng định"
            cells:
              lupus:
                - { k: LS, t: "Đã đủ tiêu chuẩn chẩn đoán lupus" }
                - { k: CLS, t: "Đạm > 0,5 g/24 giờ, trụ hồng cầu, hoặc sinh thiết phù hợp kèm ANA / anti-dsDNA (+)" }
              hsp: "chưa nêu"
              hus:
                - { k: CLS, t: "Thiếu máu, giảm tiểu cầu, mảnh vỡ hồng cầu, LDH tăng; sinh thiết thận" }
          - name: "Đặc điểm"
            cells:
              lupus:
                - { k: LS, t: "Nữ tuổi sinh đẻ; hồng ban, đau khớp, loét miệng" }
                - { k: CLS, t: "C3, C4 giảm" }
              hsp:
                - { k: LS, t: "Ban xuất huyết, đau bụng, viêm khớp" }
                - { k: CLS, t: "IgA máu tăng (khoảng 30%); C3, C4 bình thường" }
              hus:
                - { k: LS, t: "Đau bụng, nhiễm khuẩn tiêu hóa, bầm máu, dấu thần kinh" }
          - name: "Loại trừ"
            cells:
              lupus: "chưa nêu"
              hsp: "chưa nêu"
              hus:
                - { k: CLS, t: "Nước tiểu bình thường không loại trừ" }
      - title: "5. Tổn thương mô học khác"
        columns:
          - { id: mpgn, label: "VCT tăng sinh màng", sub: "Chưa rõ", dot: gray }
          - { id: fsgs, label: "Xơ chai khu trú từng vùng", sub: "Mạn", dot: blue }
        rows:
          - name: "Khẳng định"
            cells:
              mpgn:
                - { k: CLS, t: "Sinh thiết: dày màng đáy, tăng sinh gian mạch và nội mô" }
              fsgs:
                - { k: CLS, t: "Sinh thiết: xơ hóa từng vùng ở một số cầu thận" }
          - name: "Đặc điểm"
            cells:
              mpgn:
                - { k: LS, t: "Trẻ 8-16 tuổi; thường sau nhiễm khuẩn hô hấp trên" }
                - { k: LS, t: "Thứ phát: HBV, HCV, lupus" }
                - { k: CLS, t: "C3 giảm" }
              fsgs:
                - { k: LS, t: "Khởi phát từ từ; THA, suy thận; HIV, béo phì" }
                - { k: CLS, t: "Bổ thể bình thường" }
          - name: "Loại trừ"
            cells:
              mpgn: "chưa nêu"
              fsgs:
                - { k: CLS, t: "Sinh thiết không đủ sâu dễ lầm sang thương tối thiểu" }
```

### Phân biệt các nguyên nhân tiểu máu


```matrix
title: "Các nguyên nhân tiểu máu: khẳng định, đặc điểm, loại trừ"
filters: [display]
columnStyle: box
layout: { head: 78, min: 580 }
note: "Dấu * là ý chưa có trong hai sách, cần kiểm chứng; mục ghi «nguồn ngoài» là đã tra, còn lại là suy luận."
tabs:
  - label: "3 nhóm lớn"
    default: true
    layout: { min: 720 }
    columns:
      - { id: truoc, label: "Trước thận", sub: "Giảm tưới máu thận" }
      - { id: tai, label: "Tại thận", sub: "Tổn thương chủ mô" }
      - { id: sau, label: "Sau thận", sub: "Tắc nghẽn đường niệu", highlight: true }
    rows:
      - name: "Khẳng định"
        dot: green
        cells:
          truoc:
            - { k: LS, t: "Không xét" }
            - { k: CLS, t: "Không có xét nghiệm đơn lẻ nào khẳng định" }
            - { k: CLS, t: "Thận hồi phục nhanh khi phục hồi tưới máu (khẳng định hồi cứu)" }
            - { k: CLS, t: "Đôi khi cần theo dõi huyết động khi bù dịch" }
          tai:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Trụ hồng cầu: khẳng định tiểu máu từ cầu thận" }
            - { k: CLS, t: "Sinh thiết thận: xác định tổn thương mô học" }
          sau:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Không có xét nghiệm khẳng định" }
            - { k: CLS, t: "Đặt thông tiểu ra nước tiểu: xác định bí tiểu" }
            - { k: CLS, t: "Hình ảnh thấy vật tắc kèm ứ nước phía trên" }
      - name: "Đặc điểm"
        dot: gray
        cells:
          truoc:
            - { k: LS, t: "Biến chứng cần theo dõi của bệnh cảnh mất dịch, suy tim, xơ gan, nhiễm trùng" }
            - { k: LS, t: "Dấu thiếu dịch lòng mạch, hoặc dấu suy tim, phù" }
            - { k: CLS, t: "FENa < 1%; UNa < 20 (bảng khác ghi < 10)" }
            - { k: CLS, t: "Tỉ trọng > 1,018; thẩm thấu > 500" }
            - { k: CLS, t: "Creatinin niệu/máu > 40; urea niệu/máu > 8" }
            - { k: CLS, t: "Cặn sạch, có thể có trụ hyalin" }
            - { k: CLS, t: "Đang lợi tiểu: FEUrea < 35% (nguồn ngoài)*" }
            - { k: CLS, t: "BUN/creatinin > 20" }
            - { k: CLS, t: "Tỉ số này phân biệt kém (nguồn ngoài)*" }
            - { k: CLS, t: "Không có tắc nghẽn; siêu âm tim, X-quang ngực khi nghi suy tim" }
          tai:
            - { k: LS, t: "Thuốc, độc chất, cản quang; nhiễm trùng gần đây; bệnh hệ thống" }
            - { k: LS, t: "Giảm tưới máu nặng, kéo dài" }
            - { k: LS, t: "Phù, THA (cầu thận); sốt, phát ban (mô kẽ)" }
            - { k: CLS, t: "Hoại tử ống: FENa > 2% (bảng khác > 1%); UNa > 40 (hoặc > 20)" }
            - { k: CLS, t: "Tỉ trọng < 1,010; thẩm thấu khoảng 300" }
            - { k: CLS, t: "Creatinin niệu/máu < 20; urea niệu/máu < 3" }
            - { k: CLS, t: "Cặn lắng bất thường: trụ, hồng cầu, bạch cầu" }
            - { k: CLS, t: "BUN/creatinin 10–15" }
            - { k: CLS, t: "Siêu âm: kích thước thận, ranh giới vỏ tủy (phân biệt mạn)" }
          sau:
            - { k: LS, t: "Tiểu khó, đau quặn thận, tiểu máu, tức hạ vị" }
            - { k: LS, t: "Sỏi niệu, phì đại tiền liệt tuyến, u vùng chậu" }
            - { k: LS, t: "Cầu bàng quang, đau hông lưng, chạm thận" }
            - { k: CLS, t: "Hồng cầu niệu nếu sỏi, phì đại tiền liệt tuyến" }
            - { k: CLS, t: "FENa có thể > 1% (nguồn ngoài)*" }
            - { k: CLS, t: "Urea, creatinin tăng" }
            - { k: CLS, t: "Thận ứ nước, giãn đường niệu" }
            - { k: CLS, t: "Tồn lưu 100–150 mL: tắc đường ra bàng quang" }
      - name: "Loại trừ"
        dot: red
        cells:
          truoc:
            - { k: LS, t: "Không xét" }
            - { k: CLS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Bẫy: đang lợi tiểu, FENa > 1% vẫn có thể trước thận" }
            - { k: CLS, t: "Bẫy: bệnh thận mạn làm FENa kém giá trị (nguồn ngoài)*" }
            - { k: CLS, t: "Không có hình ảnh loại trừ được" }
          tai:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Bẫy: FENa < 1% vẫn gặp do cản quang, ly giải cơ" }
            - { k: CLS, t: "Không có hình ảnh loại trừ được cả nhóm" }
          sau:
            - { k: LS, t: "Bẫy: tắc nghẽn có thể không triệu chứng" }
            - { k: CLS, t: "Không có xét nghiệm loại trừ" }
            - { k: CLS, t: "Siêu âm giúp loại nguyên nhân sau thận" }
            - { k: CLS, t: "Bẫy: không giãn chưa loại hẳn (giai đoạn sớm, thiếu dịch, xơ sau phúc mạc)*" }
  - label: "Tại thận"
    layout: { min: 960 }
    columns:
      - { id: ong, label: "Hoại tử ống thận" }
      - { id: cau, label: "Cầu thận" }
      - { id: ke, label: "Ống thận mô kẽ" }
      - { id: vi, label: "Vi mạch" }
      - { id: mach, label: "Mạch máu lớn" }
    rows:
      - name: "Khẳng định"
        dot: green
        cells:
          ong:
            - { k: LS, t: "Không có" }
            - { k: CLS, t: "Không có xét nghiệm đơn lẻ, phải kết hợp lâm sàng" }
            - { k: CLS, t: "Hình ảnh không có; sinh thiết khi nghi chẩn đoán khác" }
          cau:
            - { k: LS, t: "Không có" }
            - { k: CLS, t: "Goodpasture: ho ra máu, VCT tiến triển nhanh, anti-GBM cao" }
            - { k: CLS, t: "Viêm mạch: biểu hiện hệ thống, ANCA cao, cấy máu âm, sinh thiết cơ quan khác" }
            - { k: CLS, t: "Sinh thiết thận" }
          ke:
            - { k: LS, t: "Không có" }
            - { k: CLS, t: "Viêm đài bể thận: cấy nước tiểu, cấy máu" }
            - { k: CLS, t: "Sinh thiết thận" }
          vi:
            - { k: LS, t: "THA nặng kèm xuất huyết võng mạc, phù gai: THA ác tính" }
            - { k: CLS, t: "HUS/TTP: thiếu máu, giảm tiểu cầu, mảnh vỡ hồng cầu, LDH tăng" }
            - { k: CLS, t: "Sinh thiết thận" }
          mach:
            - { k: LS, t: "Không có" }
            - { k: CLS, t: "Không có xét nghiệm khẳng định" }
            - { k: CLS, t: "MRI mạch máu: hẹp động mạch thận" }
            - { k: CLS, t: "Doppler, CT mạch: thấy huyết khối, chỗ tắc*" }
      - name: "Đặc điểm"
        dot: gray
        cells:
          ong:
            - { k: LS, t: "Tụt huyết áp, thuốc độc thận, ly giải cơ, tán huyết, ly giải u" }
            - { k: LS, t: "Khám theo nguyên nhân, không đặc hiệu" }
            - { k: CLS, t: "Trụ hạt nâu bùn" }
            - { k: CLS, t: "Que thử máu dương, không thấy hồng cầu: myoglobin, hemoglobin" }
            - { k: CLS, t: "CPK tăng; acid uric, K, phospho tăng" }
            - { k: CLS, t: "Siêu âm chủ yếu để loại sau thận" }
          cau:
            - { k: LS, t: "Viêm họng, da trước 1–2 tuần; tiểu máu, ho ra máu" }
            - { k: LS, t: "Phù, THA; hồng ban, khớp" }
            - { k: CLS, t: "Nước tiểu: protein, hồng cầu biến dạng, trụ hồng cầu" }
            - { k: CLS, t: "FENa có thể < 1% (nguồn ngoài)*" }
            - { k: CLS, t: "C3, C4; ANA, anti-dsDNA; ANCA; ASO; anti-GBM" }
            - { k: CLS, t: "Hình ảnh: thận bình thường hoặc to; teo gợi ý mạn" }
          ke:
            - { k: LS, t: "Dùng thuốc; sốt, phát ban, đau khớp" }
            - { k: LS, t: "Viêm đài bể thận: rung thận, vẻ nhiễm trùng" }
            - { k: CLS, t: "Nước tiểu: bạch cầu vô khuẩn, trụ bạch cầu, bạch cầu ái toan" }
            - { k: CLS, t: "Protein niệu thường 1–2 g/24 giờ" }
            - { k: CLS, t: "Máu: bạch cầu ái toan tăng" }
            - { k: CLS, t: "Hình ảnh: chưa có trong nguồn, cần bổ sung*" }
          vi:
            - { k: LS, t: "Đau bụng, nhiễm trùng tiêu hóa, dấu thần kinh (HUS/TTP)" }
            - { k: LS, t: "Nhức đầu, mờ mắt (THA ác tính)" }
            - { k: LS, t: "Xanh xao, bầm máu; THA nặng, bệnh võng mạc" }
            - { k: CLS, t: "Nước tiểu: có thể bình thường, hoặc hồng cầu, protein" }
            - { k: CLS, t: "Thiếu máu, giảm tiểu cầu, mảnh vỡ hồng cầu, LDH tăng" }
            - { k: CLS, t: "THA ác tính: phì đại thất trái (ECG, X-quang)" }
          mach:
            - { k: LS, t: "Đau hông lưng, bụng trên; buồn nôn" }
            - { k: LS, t: "Hội chứng thận hư (tắc tĩnh mạch)" }
            - { k: LS, t: "Tắc tĩnh mạch: thận to, đề kháng góc sườn lưng" }
            - { k: LS, t: "Tắc động mạch: sốt sau 1–2 ngày, THA tâm trương" }
            - { k: CLS, t: "Tắc tĩnh mạch: tiểu máu" }
            - { k: CLS, t: "Máu: chưa có trong nguồn, cần bổ sung*" }
            - { k: CLS, t: "Hẹp, huyết khối trên chụp mạch" }
      - name: "Loại trừ"
        dot: red
        cells:
          ong:
            - { k: LS, t: "Không có" }
            - { k: CLS, t: "Bẫy: FENa < 1% không loại trừ" }
            - { k: CLS, t: "Không có hình ảnh loại trừ" }
          cau:
            - { k: LS, t: "Bẫy: VCT tiến triển nhanh thường huyết áp bình thường" }
            - { k: CLS, t: "Bẫy: C3, C4 bình thường không loại (bệnh thận IgA)" }
            - { k: CLS, t: "Bẫy: siêu âm thận bình thường không loại trừ" }
          ke:
            - { k: LS, t: "Bẫy: chỉ khoảng 30% đủ sốt, phát ban, tăng ái toan" }
            - { k: CLS, t: "Bẫy: ái toan không tăng không loại trừ*" }
            - { k: CLS, t: "Hình ảnh: chưa có trong nguồn, cần bổ sung*" }
          vi:
            - { k: LS, t: "Không có" }
            - { k: CLS, t: "Bẫy: nước tiểu bình thường không loại trừ" }
            - { k: CLS, t: "Hình ảnh: chưa có trong nguồn, cần bổ sung*" }
          mach:
            - { k: LS, t: "Không có" }
            - { k: CLS, t: "Chưa có trong nguồn, cần bổ sung*" }
  - label: "Sau thận"
    layout: { min: 720 }
    columns:
      - { id: duoi, label: "Đường tiểu dưới" }
      - { id: nq, label: "Niệu quản" }
      - { id: ep, label: "Chèn ép từ ngoài" }
    rows:
      - name: "Khẳng định"
        dot: green
        cells:
          duoi:
            - { k: LS, t: "Tiểu ra sỏi: có sỏi niệu (chưa chắc đang gây tắc)" }
            - { k: CLS, t: "Không có xét nghiệm khẳng định" }
            - { k: CLS, t: "Đặt thông tiểu ra nước tiểu: xác định bí tiểu" }
            - { k: CLS, t: "Soi bàng quang, niệu đạo thấy sỏi, u, hẹp" }
          nq:
            - { k: LS, t: "Tiểu ra sỏi: có sỏi niệu (chưa chắc đang gây tắc)" }
            - { k: CLS, t: "Không có xét nghiệm khẳng định" }
            - { k: CLS, t: "Siêu âm, KUB, CT thấy sỏi kèm ứ nước" }
            - { k: CLS, t: "Chụp niệu quản bể thận ngược dòng: thấy chỗ hẹp, tắc" }
          ep:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Không có xét nghiệm khẳng định" }
            - { k: CLS, t: "CT bụng chậu dựng hình hệ niệu thấy khối chèn ép" }
      - name: "Đặc điểm"
        dot: gray
        cells:
          duoi:
            - { k: LS, t: "Tiểu lắt nhắt, ngập ngừng, tia yếu, tiểu đêm" }
            - { k: LS, t: "Bàng quang thần kinh, kháng cholinergic, hẹp niệu đạo" }
            - { k: LS, t: "Cầu bàng quang: căng, gõ đục" }
            - { k: CLS, t: "Tiểu máu, tiểu mủ (sỏi, nhiễm trùng)" }
            - { k: CLS, t: "Urea, creatinin tăng" }
            - { k: CLS, t: "Tồn lưu 100–150 mL, tiền liệt tuyến to" }
          nq:
            - { k: LS, t: "Đau quặn thận lan bẹn, tiểu máu, buồn nôn" }
            - { k: LS, t: "Tiền căn sỏi" }
            - { k: LS, t: "Đau góc sườn lưng, chạm thận" }
            - { k: CLS, t: "Tiểu máu" }
            - { k: CLS, t: "Urea, creatinin tăng" }
            - { k: CLS, t: "KUB: sỏi cản quang; siêu âm: ứ nước, giãn niệu quản" }
          ep:
            - { k: LS, t: "U vùng chậu, mổ vùng chậu" }
            - { k: LS, t: "Đau hạ vị, phù một chân, ra huyết âm đạo (câu hỏi lượng giá)" }
            - { k: LS, t: "Khối vùng bụng chậu" }
            - { k: CLS, t: "Nước tiểu: chưa có trong nguồn, cần bổ sung*" }
            - { k: CLS, t: "Urea, creatinin tăng" }
            - { k: CLS, t: "CT, MRI: u, hạch, xơ sau phúc mạc" }
      - name: "Loại trừ"
        dot: red
        cells:
          duoi:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Không có xét nghiệm loại trừ" }
            - { k: CLS, t: "Đặt thông tiểu để loại tắc đường tiểu dưới" }
            - { k: CLS, t: "Thông ra < 75 mL: nghĩ rối loạn thận hoặc tắc cao hơn" }
          nq:
            - { k: LS, t: "Bẫy: không đau quặn chưa loại tắc" }
            - { k: CLS, t: "Không có xét nghiệm loại trừ" }
            - { k: CLS, t: "Bẫy: KUB chỉ thấy sỏi cản quang" }
            - { k: CLS, t: "Bẫy: siêu âm không giãn chưa loại hẳn*" }
          ep:
            - { k: LS, t: "Bẫy: có thể diễn tiến âm thầm" }
            - { k: CLS, t: "Không có xét nghiệm loại trừ" }
            - { k: CLS, t: "Bẫy: siêu âm không giãn chưa loại chèn ép*" }
```

## Bệnh lý thường gặp gây tiểu máu

Khi **tiểu máu (đặc biệt là tiểu máu đại thể rầm rộ hoặc tiểu máu kéo dài)** trở thành **triệu chứng chính/hằng định (nghĩa là hễ mắc bệnh đó thì gần như chắc chắn sẽ tiểu máu và là lý do chính khiến bệnh nhân đi khám)** , trong y khoa sẽ chia thành 2 nhóm nguyên nhân cốt lõi: **Nguồn gốc từ Cầu thận** và **Nguồn gốc từ Đường tiết niệu (ngoài cầu thận)** .

---

| Bệnh lý nghi ngờ hàng đầu      | Đặc điểm tiểu máu đặc trưng                   | Triệu chứng & Tiền căn đi kèm                                      |
| :—————————— | :——————————————— | :—————————————————————— |
| **Bệnh thận IgA**              | Tiểu máu đại thể **KHÔNG MÁU CỤC** .          | Xuất hiện **rất sớm (1–2 ngày)** trùng đợt viêm họng/cảm cúm .     |
| **Viêm cầu thận cấp (VCTC)**   | Nước tiểu màu coca/xá xị, **KHÔNG MÁU CỤC** . | Xuất hiện **sau 1–2 tuần** nhiễm liên cầu, kèm Phù mặt + Tăng HA . |
| **Sỏi đường tiết niệu**        | Tiểu máu đỏ tươi **CÓ MÁU CỤC** .             | Xuất hiện sau **Cơn đau quặn thận** hoặc vận động mạnh .           |
| **Ung thư Bàng quang / Thận**  | Tiểu máu đại thể **CÓ MÁU CỤC, VÔ ĐAU** .     | Nam giới >35–50t, hút thuốc lá, tiểu máu lặp lại không đau .       |
| **Viêm bàng quang xuất huyết** | Tiểu máu **CÓ MÁU CỤC** .                     | Đi kèm **Tiểu buốt rát dữ dội**, tiểu lắt nhắt, đau hạ vị .        |
| **Hội chứng Alport**           | Tiểu máu kéo dài dai dẳng .                   | Tiền căn gia đình, kèm **Điếc thần kinh** & tổn thương mắt .       |

—

## Tiểu máu tại Cầu thận

_Đặc điểm nhận diện:_ Nước tiểu màu đỏ sậm, nâu, xá xị hoặc màu nước trà đậm, luôn tiểu máu toàn dòng, **KHÔNG CÓ MÁU CỤC** (do cơ chế giải phóng urokinase ở cầu thận) .

### Bệnh thận IgA (IgA Nephropathy / Bệnh Berger)

- **Tần suất & Mức độ:** Là bệnh lý cầu thận nguyên phát phổ biến nhất trên thế giới . **Tiểu máu đại thể tái phát từng đợt** là triệu chứng cơ năng điển hình nhất của bệnh .
- **Đặc điểm kinh điển:** Đợt tiểu máu đại thể xuất hiện rất sớm, **trùng hợp hoặc chỉ sau 1–2 ngày** khi bệnh nhân bị đợt nhiễm trùng đường hô hấp trên (viêm họng, cảm cúm) . Bệnh nhân tiểu ra nước tiểu màu xá xị nhưng thường không đau, không có máu cục .

### Viêm cầu thận cấp (VCTC – Đặc biệt là VCTC hậu nhiễm liên cầu trùng)

- **Tần suất & Mức độ:** **Gần như 100%** bệnh nhân VCTC đều có tiểu máu (vi thể hoặc đại thể) .
- **Đặc điểm kinh điển:** Nước tiểu sẫm màu như màu coca/xá xị xuất hiện rầm rộ **sau 1–2 tuần bị viêm họng** hoặc **2–6 tuần sau viêm da mủ** , đi kèm bộ ba triệu chứng: _Tiểu máu + Tăng huyết áp + Phù mi mắt/mặt_ .

### Bệnh thận màng đáy mỏng (Thin Basement Membrane Disease) & Hội chứng Alport

- **Bệnh thận màng đáy mỏng (Tiểu máu gia đình lành tính):** Bệnh nhân bị **tiểu máu kéo dài dai dẳng suốt đời** (chủ yếu là vi thể, đôi khi bùng phát đại thể khi sốt) nhưng chức năng thận hoàn toàn bình thường, không suy thận, không phù .
- **Hội chứng Alport (Viêm thận di truyền):** Bệnh nhân bị **tiểu máu dai dẳng từ nhỏ** , đi kèm với hai bất thường đặc trưng là **điếc thần kinh giác quan** và **bất thường ở mắt** (thủy tinh thể hình nón) .

---

## Tiểu máu ngoài cầu thận - Bệnh lý Đường tiết niệu

_Đặc điểm nhận diện:_ Nước tiểu màu đỏ tươi, đỏ hồng, có thể **CÓ CỤC MÁU ĐÔNG / DÂY MÁU** (dấu hiệu gần như chắc chắn loại trừ nguyên nhân cầu thận) .

### Sỏi hệ tiết niệu (Sỏi thận, Sỏi niệu quản, Sỏi bàng quang)

- **Tần suất & Mức độ:** Tiểu máu đại thể rầm rộ là triệu chứng chính rất thường gặp khi viên sỏi di chuyển gây rách/tổn thương niêm mạc đường niệu .
- **Đặc điểm kinh điển:** Bệnh nhân đi tiểu ra máu tươi kèm máu cục ngay sau **Cơn đau quặn thận** dữ dội (đau hông lưng lan xuống hạ vị/bẹn) hoặc sau khi vận động mạnh, đi xe xóc .

### K / Ung thư Hệ tiết niệu (Ung thư Bàng quang, Ung thư Thận, Ung thư Tuyến tiền liệt)

- **Tần suất & Mức độ:** Tiểu máu đại thể là triệu chứng báo động số 1 và là lý do hàng đầu khiến bệnh nhân đi khám .
- **Đặc điểm kinh điển (Nguy hiểm):** **Tiểu máu đại thể VÔ ĐAU, có máu cục, lặp đi lặp lại từng đợt** . Rất đặc trưng ở người lớn tuổi (>35–50 tuổi), nam giới, có tiền căn hút thuốc lá nhiều năm hoặc tiếp xúc hóa chất độc hại .

### Nhiễm trùng tiểu nặng / Viêm bàng quang xuất huyết (Hemorrhagic Cystitis)

- **Tần suất & Mức độ:** Niêm mạc bàng quang bị viêm loét, sung huyết nặng gây tiểu máu ồ ạt .
- **Đặc điểm kinh điển:** Bệnh nhân **tiểu ra máu tươi cuối dòng hoặc toàn dòng kèm máu cục** , đi kèm **Hội chứng kích thích niệu đạo cấp dữ dội** (tiểu buốt rát, tiểu lắt nhắt liên tục, đau gắt vùng hạ vị) . Thường do vi khuẩn (E. coli), virus hoặc tác dụng phụ của thuốc hóa trị (như _Cyclophosphamide_) .

### Phì đại lành tính tuyến tiền liệt (BPH)

- Sự tăng sinh và căng dãn các mạch máu ở vùng cổ bàng quang/tuyến tiền liệt khiến chúng rất dễ vỡ , gây ra tình trạng **tiểu máu đầu dòng hoặc cuối dòng kèm máu cục** , xuất hiện trên người nam giới lớn tuổi có triệu chứng tiểu khó, tia nước tiểu yếu .
