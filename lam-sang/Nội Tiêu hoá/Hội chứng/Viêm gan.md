## Bảng 1. Xác định hội chứng và mức độ khẩn

```matrix
cellStyle: fill
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
sections:
  - title: "A. Xác định hội chứng"
    columns:
      - { id: dau-hieu, label: "Dấu hiệu, tiêu chuẩn" }
      - { id: gia-tri, label: "Giá trị và giới hạn" }
    rows:
      - name: "Lâm sàng điển hình"
        group: "Chỉ điểm ban đầu"
        cells:
          dau-hieu:
            - { k: LS, t: "Vàng da, đau hạ sườn phải" }
            - { k: LS, t: "Mệt mỏi, chán ăn, đau cơ khớp, sốt nhẹ, tiểu sậm màu" }
          gia-tri:
            - { t: "Vàng da, đau hạ sườn phải chỉ gặp khoảng 25% trường hợp" }
            - { t: "Lâm sàng đơn thuần không phân biệt được bệnh nguyên" }
      - name: "Phát hiện tình cờ"
        group: "Chỉ điểm ban đầu"
        cells:
          dau-hieu:
            - { k: CLS, t: "Tăng aminotransferase ở người không triệu chứng rõ" }
          gia-tri:
            - { t: "Tình huống chiếm đa số" }
      - name: "Tiêu chuẩn xác định"
        group: "Xác định hội chứng"
        cells:
          dau-hieu:
            - { k: CLS, t: "Tăng alanine aminotransferase (ALT), aspartate aminotransferase (AST) trên giới hạn trên bình thường (ULN)" }
            - { k: CLS, t: "Mô học: tế bào viêm và hoại tử ở nhu mô gan và/hoặc khoảng cửa" }
          gia-tri:
            - { t: "Tăng aminotransferase là tiêu chí quan trọng nhất" }
            - { t: "Mức tăng tương quan kém với mức tổn thương, ít giá trị tiên lượng" }
      - name: "Giới hạn trên của ALT"
        group: "Xác định hội chứng"
        cells:
          dau-hieu:
            - { k: CLS, t: "Ngưỡng thường dùng: dưới 40 U/L là bình thường" }
            - { k: CLS, t: "Hiệp hội Nghiên cứu Bệnh gan Hoa Kỳ: nam 29–33 U/L, nữ 19–25 U/L" }
          gia-tri:
            - { t: "Tài liệu không nêu tỉ số khả dĩ" }
      - name: "Dấu hiệu giá trị cao"
        group: "Xác định hội chứng"
        cells:
          dau-hieu:
            - { k: CLS, t: "ALT hoặc AST trên 1.000 U/L hoặc trên 20–25 lần ULN" }
          gia-tri:
            - { t: "Gợi ý tổn thương cấp mức độ nặng, thu hẹp bệnh nguyên" }
            - { t: "Xơ gan: men có thể chỉ tăng ít hoặc không tăng" }
      - name: "Men tăng ngoài gan"
        group: "Phân biệt ban đầu"
        cells:
          dau-hieu:
            - { t: "AST ưu thế: ly giải cơ vân, bệnh cơ, vận động quá mức, macro-AST" }
            - { t: "Cường giáp, bệnh celiac" }
          gia-tri:
            - { k: CLS, t: "Đối chiếu creatine kinase, chức năng tuyến giáp*" }
      - name: "Vàng da do cơ chế khác"
        group: "Phân biệt ban đầu"
        cells:
          dau-hieu:
            - { t: "Tắc mật ngoài gan: phosphatase kiềm (ALP), γ-glutamyl transferase (GGT) tăng ưu thế" }
            - { t: "Tán huyết: tăng bilirubin gián tiếp" }
          gia-tri:
            - { k: CLS, t: "Siêu âm bụng tìm dãn đường mật" }
            - { k: CLS, t: "Công thức máu, bilirubin hai thành phần" }
  - title: "B. Tình trạng đe dọa tính mạng"
    columns:
      - { id: nhan-dien, label: "Nhận diện" }
      - { id: huong, label: "Định hướng tiếp theo" }
    rows:
      - name: "Suy gan cấp"
        cells:
          nhan-dien:
            - { k: LS, t: "Vàng da sậm, xuất huyết, rối loạn tri giác (TCVĐ)" }
            - { k: CLS, t: "INR từ 1,5 kèm bệnh não gan, chưa có bệnh gan trước, khởi phát dưới 26 tuần*" }
          huong:
            - { t: "Cấp cứu, hồi sức, đánh giá chỉ định ghép gan*" }
            - { k: CLS, t: "Yếu tố V giúp tiên lượng; nghiệm pháp Kohler tách thiếu vitamin K" }
      - name: "Mất bù trên nền gan mạn"
        cells:
          nhan-dien:
            - { k: LS, t: "Báng bụng, bệnh não gan, xuất huyết tiêu hóa" }
            - { k: CLS, t: "Bilirubin tăng, albumin giảm, thời gian prothrombin (PT) kéo dài" }
          huong:
            - { t: "Phân loại Child-Turcotte-Pugh" }
            - { t: "Tìm yếu tố thúc đẩy: nhiễm khuẩn, xuất huyết, thuốc" }
      - name: "Nhiễm trùng đường mật"
        cells:
          nhan-dien:
            - { k: LS, t: "Đau quặn mật, sốt lạnh run, vàng da (tam chứng Charcot)" }
            - { k: LS, t: "Thêm tụt huyết áp, rối loạn tri giác: choáng nhiễm trùng" }
          huong:
            - { k: CLS, t: "Cấy máu, siêu âm bụng khẩn" }
            - { t: "Hội chẩn giải áp đường mật*" }
      - name: "Tổn thương gan do choáng"
        cells:
          nhan-dien:
            - { k: LS, t: "Choáng, tụt huyết áp nặng" }
            - { k: CLS, t: "Aminotransferase tăng rất cao sau đó" }
          huong:
            - { t: "Tìm và xử trí nguyên nhân choáng" }
      - name: "Ngộ độc paracetamol"
        cells:
          nhan-dien:
            - { k: LS, t: "Bệnh sử uống quá liều, men gan tăng nhanh*" }
          huong:
            - { k: CLS, t: "Định lượng paracetamol máu ngay*" }
      - name: "Tán huyết cấp"
        cells:
          nhan-dien:
            - { k: LS, t: "Vàng da tăng nhanh, thiếu máu cấp, nước tiểu màu xá xị (TCVĐ)" }
          huong:
            - { k: CLS, t: "Công thức máu, tìm nguyên nhân tán huyết" }
            - { t: "Kèm men gan tăng: nghĩ đến bệnh Wilson bùng phát*" }
  - title: "C. Các trục phân loại"
    columns:
      - { id: nhom, label: "Các nhóm" }
      - { id: can-cu, label: "Căn cứ phân định" }
    rows:
      - name: "Thời gian"
        cells:
          nhom:
            - { t: "Cấp: tự giới hạn, dưới 6 tháng" }
            - { t: "Mạn: trên 6 tháng" }
          can-cu:
            - { t: "Bệnh sử, xét nghiệm cũ, dấu ấn huyết thanh" }
      - name: "Kiểu tổn thương sinh hóa"
        cells:
          nhom:
            - { t: "Tế bào gan: R từ 5" }
            - { t: "Ứ mật: R từ 2 trở xuống" }
            - { t: "Hỗn hợp: R trên 2 và dưới 5" }
          can-cu:
            - { k: CLS, t: "R = (ALT / ULN của ALT) chia cho (ALP / ULN của ALP)" }
      - name: "Mức tăng aminotransferase"
        cells:
          nhom:
            - { t: "Cấp nặng: trên 1.000 U/L" }
            - { t: "Mạn mức độ nhẹ: dưới 150 U/L hoặc dưới 5 lần ULN" }
          can-cu:
            - { k: CLS, t: "Phối hợp tỉ số AST/ALT (De Ritis)" }
      - name: "Nhóm bệnh nguyên"
        cells:
          nhom:
            - { t: "Nhiễm: virus, vi khuẩn, ký sinh trùng" }
            - { t: "Độc chất: rượu, thuốc" }
            - { t: "Chuyển hóa và di truyền, miễn dịch, mạch máu" }
          can-cu:
            - { t: "Dịch tễ, tiền căn, xét nghiệm đặc hiệu" }
      - name: "Mức độ"
        cells:
          nhom:
            - { t: "Chức năng gan: còn bảo tồn hoặc suy gan" }
            - { t: "Xơ hóa: F0 đến F4" }
          can-cu:
            - { k: CLS, t: "PT/INR, bilirubin, albumin" }
            - { k: CLS, t: "Đo độ đàn hồi gan hoặc sinh thiết" }
```

## Bảng 2. Phân thể và tiêu chuẩn chẩn đoán

```matrix
cellStyle: fill
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
tabs:
  - label: "Theo thời gian"
    sub: "Cấp và mạn"
    default: true
    caption: "Chung: tăng aminotransferase, lâm sàng đa số không đặc hiệu. Siêu âm, CT, MRI chủ yếu đánh giá hình thái và loại trừ tắc mật ngoài gan."
    columns:
      - { id: cap, label: "Viêm gan cấp", dot: amber, highlight: true }
      - { id: man, label: "Viêm gan mạn", dot: blue }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          cap:
            - { k: LS, t: "Tiền triệu giống cúm khoảng 1 tuần, sau đó vàng da" }
            - { k: LS, t: "Đau tức hạ sườn phải, tiểu sậm màu" }
          man:
            - { k: LS, t: "Không triệu chứng hoặc mệt mỏi kéo dài" }
            - { k: CLS, t: "Men gan tăng phát hiện tình cờ" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          cap:
            - { k: LS, t: "Rối loạn tri giác, xuất huyết" }
            - { k: CLS, t: "PT kéo dài" }
          man:
            - { k: LS, t: "Báng bụng, bệnh não gan, xuất huyết tiêu hóa" }
            - { k: LS, t: "Vàng da tăng nhanh trong đợt bùng phát" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          cap:
            - { k: LS, t: "Gan mấp mé bờ sườn, mềm, đau tức; lách có thể hơi to" }
            - { k: LS, t: "Sao mạch có thể thoáng qua" }
          man:
            - { k: LS, t: "Dấu suy tế bào gan, tăng áp cửa khi đã tiến triển xơ gan" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          cap:
            - { k: CLS, t: "ALT, AST, bilirubin, ALP, PT" }
            - { k: CLS, t: "IgM anti-HAV, HBsAg, IgM anti-HBc, anti-HCV, IgM anti-HEV" }
          man:
            - { k: CLS, t: "ALT, AST, albumin, điện di protein, PT, tiểu cầu" }
            - { k: CLS, t: "HBsAg, anti-HCV, siêu âm bụng" }
      - name: "Tiêu chuẩn và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          cap:
            - { t: "Tăng aminotransferase, diễn tiến dưới 6 tháng" }
            - { k: CLS, t: "Virus cấp: thường ALT cao hơn AST, có thể trên 1.000 U/L" }
          man:
            - { t: "Viêm gan kéo dài trên 6 tháng" }
            - { k: CLS, t: "Virus B: HBsAg dương tính trên 6 tháng" }
            - { k: CLS, t: "Gợi ý tiến triển xơ gan: De Ritis trên 1, albumin giảm, γ-globulin tăng" }
      - name: "Phân độ và phân tầng"
        group: "Chẩn đoán xác định"
        cells:
          cap:
            - { k: CLS, t: "PT/INR, yếu tố V" }
            - { k: LS, t: "Tri giác, phát hiện bệnh não gan" }
          man:
            - { k: CLS, t: "Xơ hóa F0–F4: sinh thiết (METAVIR), FibroScan hoặc xung lực bức xạ âm (ARFI)" }
            - { k: CLS, t: "Đã xơ gan: Child-Turcotte-Pugh A, B, C" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          cap:
            - { t: "Virus chiếm đa số" }
            - { t: "Thuốc, rượu, thiếu máu cục bộ, vi khuẩn [bổ sung từ Bệnh học]" }
          man:
            - { t: "Virus B, C, D; rượu; gan nhiễm mỡ" }
            - { t: "Tự miễn, Wilson, ứ sắt, thiếu α1-antitrypsin, thuốc [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          cap:
            - { t: "Đợt bùng phát của viêm gan mạn chưa biết dễ bị nhầm là viêm gan cấp" }
            - { t: "Sỏi ống mật chủ gây tắc cấp: men có thể 1.000–2.000 U/L" }
          man:
            - { t: "Men bình thường hoặc tăng nhẹ vẫn có thể đang tiến triển*" }
            - { t: "Tổn thương gan do thuốc: Bài 11 dùng mốc mạn là 3 tháng" }
  - label: "Virus"
    sub: "A, B, C, D, E"
    caption: "Bệnh cảnh cấp giống nhau giữa các virus. Phân định bằng dấu ấn huyết thanh và sinh học phân tử."
    layout: { min: 800 }
    columns:
      - { id: hav, label: "A", dot: blue }
      - { id: hbv, label: "B", dot: amber, highlight: true }
      - { id: hcv, label: "C", dot: blue }
      - { id: hdv, label: "D", dot: amber }
      - { id: hev, label: "E", dot: amber }
    rows:
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          hav:
            - { t: "Đường ăn uống, không chuyển mạn" }
            - { t: "Bùng phát nặng 0,1–0,8%" }
          hbv:
            - { t: "Máu, da niêm, tình dục, mẹ sang con" }
            - { t: "Chuyển mạn: dưới 10 tuổi hầu hết, người lớn 20%" }
          hcv:
            - { t: "Chủ yếu qua máu, da niêm" }
            - { t: "Gần 90% chuyển mạn" }
          hdv:
            - { t: "Chỉ gặp ở người nhiễm virus B" }
            - { t: "Đồng nhiễm hoặc bội nhiễm" }
          hev:
            - { t: "Đường ăn uống*" }
            - { t: "Nặng ở thai phụ; thể mạn chủ yếu ở người suy giảm miễn dịch*" }
      - name: "Tiêu chuẩn nhiễm cấp"
        group: "Chẩn đoán xác định"
        cells:
          hav:
            - { k: CLS, t: "IgM anti-HAV dương tính, còn kéo dài 3–6 tháng" }
          hbv:
            - { k: CLS, t: "HBsAg và IgM anti-HBc dương tính" }
            - { k: CLS, t: "Giai đoạn cửa sổ: HBsAg âm, IgM anti-HBc dương" }
          hcv:
            - { k: CLS, t: "HCV RNA hoặc HCV core Ag dương tính" }
            - { k: CLS, t: "Anti-HCV có thể còn âm tính giai đoạn sớm*" }
          hdv:
            - { k: CLS, t: "HBsAg và IgM anti-HDV dương tính" }
            - { k: CLS, t: "HDV RNA" }
          hev:
            - { k: CLS, t: "IgM anti-HEV dương tính" }
      - name: "Tiêu chuẩn nhiễm mạn"
        group: "Chẩn đoán xác định"
        cells:
          hav: []
          hbv:
            - { k: CLS, t: "HBsAg dương tính trên 6 tháng" }
            - { k: CLS, t: "HBV DNA, HBeAg, anti-HBe đánh giá hoạt tính" }
          hcv:
            - { k: CLS, t: "Anti-HCV và HCV RNA dương tính" }
          hdv:
            - { k: CLS, t: "IgG anti-HDV, HDV RNA" }
          hev:
            - { k: CLS, t: "HEV RNA" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          hav:
            - { t: "IgG anti-HAV dương tính chỉ là nhiễm cũ, đã miễn dịch" }
          hbv:
            - { t: "IgM anti-HBc có thể tăng lại trong đợt bùng phát mạn" }
            - { t: "HBeAg âm do đột biến tiền lõi dù virus đang nhân lên" }
          hcv:
            - { t: "Anti-HCV dương, HCV RNA âm: đã thải trừ hoặc đã điều trị khỏi" }
          hdv:
            - { t: "Bỏ sót nếu không tầm soát ở người HBsAg dương tính*" }
          hev:
            - { t: "IgG anti-HEV dương cả khi đã khỏi, giá trị không chắc chắn" }
  - label: "Mắc phải khác"
    sub: "Rượu, thuốc, thiếu máu, vi khuẩn"
    caption: "Cần làm huyết thanh virus viêm gan để loại trừ, nhất là trước khi kết luận do rượu hoặc thuốc."
    layout: { min: 720 }
    columns:
      - { id: ruou, label: "Rượu", dot: amber }
      - { id: thuoc, label: "Thuốc", dot: red, highlight: true }
      - { id: tmcb, label: "Thiếu máu cục bộ", dot: red }
      - { id: vk, label: "Vi khuẩn, ký sinh trùng", dot: red }
    rows:
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          ruou:
            - { k: LS, t: "Uống trên 100 g cồn/ngày nhiều năm, thường 40–60 tuổi" }
            - { k: LS, t: "Vàng da tiến triển, sụt cân, suy dinh dưỡng" }
          thuoc:
            - { k: LS, t: "Dùng thuốc, thực phẩm chức năng, thảo dược trước khởi phát" }
            - { k: LS, t: "Có thể sốt, phát ban kiểu quá mẫn" }
          tmcb:
            - { k: LS, t: "Sau choáng nặng, tụt huyết áp" }
            - { k: CLS, t: "Men tăng vọt, thoáng qua 7–10 ngày" }
          vk:
            - { k: LS, t: "Sốt nhiễm khuẩn, vàng da" }
            - { k: LS, t: "Bối cảnh nhiễm khuẩn huyết, đường mật, tiêu hóa; dịch tễ gợi ý" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          ruou:
            - { k: CLS, t: "AST, ALT, GGT, bilirubin" }
            - { k: CLS, t: "Sinh thiết khi có yếu tố gây nhiễu" }
          thuoc:
            - { k: CLS, t: "ALT, ALP, bilirubin, INR" }
            - { k: CLS, t: "Huyết thanh virus, tự kháng thể, siêu âm bụng" }
          tmcb:
            - { k: CLS, t: "ALT, AST, lactate dehydrogenase (LDH)" }
          vk:
            - { k: CLS, t: "Công thức máu, cấy máu" }
            - { k: CLS, t: "Huyết thanh chẩn đoán: Martin-Petit, Widal" }
      - name: "Tiêu chuẩn và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          ruou:
            - { k: LS, t: "Cần đủ: vàng da mới khởi phát trong 8 tuần" }
            - { k: LS, t: "Trên 40 g/ngày (nữ), 60 g/ngày (nam) từ 6 tháng, ngừng chưa quá 60 ngày trước vàng da*" }
            - { k: CLS, t: "AST trên 50, AST/ALT trên 1,5, cả hai dưới 400 IU/L, bilirubin toàn phần trên 3 mg/dL" }
          thuoc:
            - { k: CLS, t: "Tế bào gan: ALT từ 3 lần ULN và R từ 5" }
            - { k: CLS, t: "Ứ mật: ALP từ 3 lần ULN và R từ 2 trở xuống" }
            - { k: CLS, t: "Hỗn hợp: ALT và ALP đều trên 3 lần ULN, R trên 2 và dưới 5" }
          tmcb:
            - { k: CLS, t: "Sau choáng, men tăng rất cao, có thể trên 1.000 U/L" }
            - { k: CLS, t: "Viêm gan cấp: ALT/LDH dưới 1,5" }
          vk:
            - { k: CLS, t: "Cấy máu là xét nghiệm quyết định" }
            - { k: CLS, t: "Bạch cầu đa nhân trung tính tăng cao, men gan tăng" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          ruou:
            - { t: "Rượu lượng lớn kéo dài [bổ sung từ Bệnh học]" }
          thuoc:
            - { t: "Nội tại, phụ thuộc liều: paracetamol" }
            - { t: "Đặc dị, không dự đoán được [bổ sung từ Bệnh học]" }
          tmcb:
            - { t: "Choáng, tụt huyết áp [bổ sung từ Bệnh học]" }
          vk:
            - { t: "Gram âm đường ruột, Leptospira, Salmonella typhi, Rickettsia" }
            - { t: "Amip, sốt rét [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          ruou:
            - { t: "Thiếu máu cục bộ, thuốc trong 30 ngày, virus mạn, tự miễn" }
            - { t: "Lượng rượu khai báo không chắc chắn" }
          thuoc:
            - { t: "Là chẩn đoán loại trừ, dễ bỏ sót thảo dược" }
            - { t: "Phản ứng quá mẫn giống tăng bạch cầu đơn nhân nhiễm khuẩn" }
          tmcb:
            - { t: "Đợt tụt huyết áp thoáng qua có thể không được ghi nhận*" }
          vk:
            - { t: "Nhiễm trùng đường mật do tắc nghẽn cần siêu âm để phân định*" }
  - label: "Chuyển hóa, miễn dịch"
    sub: "Mỡ, tự miễn, di truyền"
    layout: { min: 800 }
    columns:
      - { id: nash, label: "Thoái hóa mỡ không do rượu", dot: blue }
      - { id: aih, label: "Tự miễn", dot: amber }
      - { id: wilson, label: "Wilson", dot: red, highlight: true }
      - { id: sat, label: "Ứ sắt di truyền", dot: blue }
      - { id: a1at, label: "Thiếu α1-antitrypsin", dot: blue }
    rows:
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          nash:
            - { k: LS, t: "Nữ, béo phì, đái tháo đường type 2, tăng triglycerid, corticoid dài hạn" }
            - { k: LS, t: "Không uống rượu, thường không triệu chứng" }
          aih:
            - { k: LS, t: "Nữ nhiều hơn, mọi lứa tuổi" }
            - { k: LS, t: "Kèm bệnh tự miễn khác: tuyến giáp, tán huyết, Sjögren" }
          wilson:
            - { k: LS, t: "Vòng Kayser-Fleischer, rối loạn tâm thần kinh" }
            - { k: LS, t: "Tán huyết không do miễn dịch, anh chị em cùng mắc" }
          sat:
            - { k: LS, t: "Sạm da, đái tháo đường, bệnh cơ tim" }
          a1at:
            - { k: LS, t: "Thường gặp ở trẻ em" }
            - { k: LS, t: "Kèm khí phế thủng" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          nash:
            - { k: CLS, t: "ALT, GGT, đường huyết, lipid máu" }
            - { k: CLS, t: "Siêu âm: gan phản âm dày" }
          aih:
            - { k: CLS, t: "Kháng thể kháng nhân (ANA), kháng cơ trơn (SMA), anti-LKM1" }
            - { k: CLS, t: "IgG, điện di protein" }
          wilson:
            - { k: CLS, t: "Ceruloplasmin, đồng niệu 24 giờ" }
            - { k: LS, t: "Khám mắt tìm vòng Kayser-Fleischer" }
          sat:
            - { k: CLS, t: "Sắt huyết thanh, ferritin, độ bão hòa transferrin" }
          a1at:
            - { k: CLS, t: "Định lượng α1-antitrypsin, điện di protein" }
      - name: "Tiêu chuẩn và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          nash:
            - { t: "Loại trừ rượu và virus" }
            - { k: CLS, t: "Sinh thiết là tiêu chuẩn vàng: tế bào viêm, không bào mỡ" }
          aih:
            - { t: "Cần đủ: loại trừ viêm gan virus" }
            - { k: CLS, t: "Tự kháng thể trên 1/80 (người lớn), trên 1/20 (trẻ em)" }
            - { k: CLS, t: "Kèm IgG tăng" }
          wilson:
            - { k: CLS, t: "Ceruloplasmin dưới 20 mg/dL" }
            - { k: CLS, t: "Đồng niệu trên 100 µg/24 giờ" }
            - { k: CLS, t: "Đồng mô gan: Bài 11 ghi trên 50 µg/g gan khô*" }
          sat:
            - { k: CLS, t: "Sắt huyết thanh trên 180 µg/dL, ferritin trên 200–300 ng/mL" }
            - { k: CLS, t: "Độ bão hòa transferrin trên 45%" }
            - { k: CLS, t: "Sinh thiết nhuộm Perls; gen HFE (C282Y, H63D)" }
          a1at:
            - { k: CLS, t: "α1-antitrypsin giảm thấp (bình thường 150–350 mg/dL)" }
            - { k: CLS, t: "Điện di không thấy đỉnh α1" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          nash:
            - { t: "Rối loạn chuyển hóa [bổ sung từ Bệnh học]" }
          aih:
            - { t: "Cơ địa di truyền kèm yếu tố khởi phát: virus, thuốc" }
            - { t: "Týp 1 (ANA, SMA), týp 2 (anti-LKM1) [bổ sung từ Bệnh học]" }
          wilson:
            - { t: "Gen ATP7B, di truyền lặn [bổ sung từ Bệnh học]" }
          sat:
            - { t: "Gen HFE, di truyền lặn [bổ sung từ Bệnh học]" }
          a1at:
            - { t: "Di truyền đồng trội [bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          nash:
            - { t: "Uống rượu không khai báo*" }
          aih:
            - { t: "Tự kháng thể có thể dương tính trong viêm gan virus" }
            - { t: "Có thể khởi phát như viêm gan cấp hoặc suy gan cấp" }
          wilson:
            - { t: "Ceruloplasmin giảm cả trong hội chứng thận hư, bệnh gan giai đoạn cuối" }
            - { t: "Thể bùng phát: AST/ALT trên 4, ALP thấp" }
          sat:
            - { t: "Ferritin tăng cả trong viêm gan C, viêm, ung thư" }
          a1at:
            - { t: "Bệnh gan có thể không kèm biểu hiện phổi*" }
```

## Bảng 3. Chẩn đoán phân biệt

```matrix
title: "Viêm gan cấp và tắc mật cấp ngoài gan"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: vg, label: "Viêm gan cấp" }
  - { id: tm, label: "Tắc mật cấp ngoài gan" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      vg:
        - { k: CLS, t: "Aminotransferase tăng ưu thế, ALP tăng dưới 3 lần ULN (TCVĐ)" }
        - { k: CLS, t: "Dấu ấn virus hoặc bệnh nguyên khác dương tính" }
      tm:
        - { k: CLS, t: "Thấy sỏi, u hoặc đường mật dãn trên siêu âm, chụp cộng hưởng từ mật tụy" }
        - { k: CLS, t: "ALP tăng trên 4 lần ULN (TCVĐ)" }
  - name: "Đặc điểm gợi ý"
    cells:
      vg:
        - { k: LS, t: "Tiền triệu nhiễm virus: mệt mỏi, đau cơ, chán ăn" }
        - { k: CLS, t: "PT kéo dài không điều chỉnh được bằng vitamin K" }
      tm:
        - { k: LS, t: "Đau quặn mật, sốt lạnh run rồi vàng da" }
        - { k: CLS, t: "PT điều chỉnh được bằng vitamin K" }
        - { k: CLS, t: "Men có thể 1.000–2.000 U/L rồi giảm nhanh" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      vg:
        - { k: CLS, t: "Aminotransferase bình thường trong giai đoạn triệu chứng cấp: ít khả năng*" }
      tm:
        - { k: CLS, t: "ALP bình thường thì ít nghĩ đến tắc mật" }
        - { k: CLS, t: "Ngoại lệ: viêm mủ đường mật giai đoạn đầu ALP còn bình thường" }
        - { k: CLS, t: "Đường mật không dãn chưa loại trừ được sỏi nhỏ hoặc tắc sớm*" }
```

```matrix
title: "Viêm gan virus cấp và tổn thương gan do thiếu máu cục bộ"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: vr, label: "Virus cấp" }
  - { id: tmcb, label: "Thiếu máu cục bộ" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      vr:
        - { k: CLS, t: "Dấu ấn cấp dương tính: IgM anti-HAV, IgM anti-HBc, IgM anti-HEV, HCV RNA" }
      tmcb:
        - { k: LS, t: "Choáng hoặc tụt huyết áp có trước khi men tăng" }
        - { k: CLS, t: "Huyết thanh virus âm tính" }
  - name: "Đặc điểm gợi ý"
    cells:
      vr:
        - { k: CLS, t: "ALT/LDH từ 1,5 trở lên" }
        - { k: LS, t: "Vàng da kéo dài 2–6 tuần" }
      tmcb:
        - { k: CLS, t: "ALT/LDH dưới 1,5" }
        - { k: CLS, t: "Men tăng vọt rồi giảm nhanh trong 7–10 ngày" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      vr:
        - { k: CLS, t: "Dấu ấn âm tính ở giai đoạn sớm chưa loại trừ được, cần lặp lại*" }
      tmcb:
        - { k: CLS, t: "Men không giảm sau khi huyết động hồi phục: tìm bệnh nguyên khác*" }
```

```matrix
title: "Viêm gan do thuốc và viêm gan tự miễn"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: thuoc, label: "Do thuốc" }
  - { id: aih, label: "Tự miễn" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      thuoc:
        - { k: LS, t: "Liên quan thời gian với thuốc hoặc thảo dược" }
        - { k: CLS, t: "Đã loại trừ virus, tự miễn, bệnh đường mật" }
      aih:
        - { k: CLS, t: "Tự kháng thể trên 1/80 (người lớn) kèm IgG tăng" }
        - { k: CLS, t: "Đã loại trừ viêm gan virus" }
  - name: "Đặc điểm gợi ý"
    cells:
      thuoc:
        - { k: LS, t: "Sốt, phát ban kiểu quá mẫn" }
        - { k: CLS, t: "Cải thiện sau khi ngừng thuốc*" }
      aih:
        - { k: LS, t: "Có bệnh tự miễn đi kèm" }
        - { k: CLS, t: "Sinh thiết: viêm hoại tử vùng giao diện, nhiều tương bào*" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      thuoc:
        - { k: LS, t: "Không phơi nhiễm thuốc, thảo dược trước khởi phát" }
      aih:
        - { k: CLS, t: "Tự kháng thể dương tính đơn độc không đủ chẩn đoán" }
        - { k: LS, t: "Có dùng thuốc không loại trừ được, vì thuốc có thể khởi phát bệnh" }
```

```matrix
title: "Viêm gan B cấp và đợt bùng phát viêm gan B mạn"
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: cap, label: "B cấp" }
  - { id: bp, label: "Bùng phát B mạn" }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      cap:
        - { k: CLS, t: "HBsAg, IgM anti-HBc dương, trước đó HBsAg âm*" }
        - { k: CLS, t: "Hồi phục: HBsAg âm, anti-HBs xuất hiện trong 6 tháng" }
      bp:
        - { k: CLS, t: "HBsAg đã dương tính trên 6 tháng" }
        - { k: CLS, t: "Men tăng kèm HBV DNA tăng*" }
  - name: "Đặc điểm gợi ý"
    cells:
      cap:
        - { k: LS, t: "Không có bệnh gan trước đó, có phơi nhiễm gần đây*" }
      bp:
        - { k: LS, t: "Dấu hiệu bệnh gan mạn, tiền căn gia đình nhiễm virus B*" }
        - { k: CLS, t: "Đã có xơ hóa trên đo đàn hồi gan*" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      cap:
        - { k: CLS, t: "HBsAg dương từ hơn 6 tháng trước: không phải nhiễm cấp" }
        - { k: CLS, t: "IgM anti-HBc âm: tìm nguyên nhân khác trên người mang virus" }
      bp:
        - { k: CLS, t: "IgM anti-HBc dương không loại trừ được đợt bùng phát" }
        - { t: "Cần loại trừ bội nhiễm virus A, D, E, thuốc, rượu*" }
```

## Bảng 4. Trình tự chẩn đoán và kết luận

```matrix
cellStyle: fill
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
note: "Mẫu câu: Viêm gan [cấp/mạn], kiểu [tế bào gan/ứ mật/hỗn hợp], do [bệnh nguyên], mức độ [suy gan, giai đoạn xơ hóa], yếu tố thúc đẩy [...], bệnh đồng mắc [...]. Ví dụ: Viêm gan virus B mạn đợt bùng phát, kiểu tế bào gan, xơ hóa F3, chưa suy gan, yếu tố thúc đẩy rượu, đồng mắc đái tháo đường type 2. Dấu * là ý cần kiểm chứng."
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
            - { k: CLS, t: "ALT, AST" }
          cc:
            - { t: "Tăng trên ULN, đã loại nguồn ngoài gan" }
          ghi:
            - { t: "Viêm gan" }
      - name: "2. Diễn tiến"
        cells:
          pt:
            - { k: LS, t: "Bệnh sử, xét nghiệm cũ" }
          cc:
            - { t: "Mốc 6 tháng" }
          ghi:
            - { t: "Cấp, mạn hoặc đợt bùng phát trên nền mạn" }
      - name: "3. Phân thể sinh hóa"
        cells:
          pt:
            - { k: CLS, t: "ALT, ALP, bilirubin" }
          cc:
            - { t: "Tỉ số R" }
          ghi:
            - { t: "Tế bào gan, ứ mật hoặc hỗn hợp" }
      - name: "4. Mức độ"
        cells:
          pt:
            - { k: CLS, t: "PT/INR, bilirubin, albumin, đo đàn hồi gan" }
            - { k: LS, t: "Tri giác, báng bụng" }
          cc:
            - { t: "Cấp: có suy gan hay không" }
            - { t: "Mạn: F0–F4, Child-Turcotte-Pugh khi đã xơ gan" }
          ghi:
            - { t: "Mức độ nặng, giai đoạn, biến chứng" }
      - name: "5. Bệnh nguyên"
        cells:
          pt:
            - { t: "Dịch tễ, tiền căn, xét nghiệm đặc hiệu" }
          cc:
            - { t: "Virus trước, rồi rượu, thuốc, mỡ, tự miễn, di truyền*" }
          ghi:
            - { t: "Tên bệnh nguyên, hoặc chưa rõ nguyên nhân" }
      - name: "6. Yếu tố thúc đẩy"
        cells:
          pt:
            - { k: LS, t: "Hỏi rượu, thuốc, ngừng thuốc kháng virus*" }
            - { k: CLS, t: "Tìm nhiễm khuẩn, bội nhiễm virus" }
          cc:
            - { t: "Liên quan thời gian với đợt nặng lên" }
          ghi:
            - { t: "Yếu tố thúc đẩy đợt này" }
      - name: "7. Bệnh đồng mắc"
        cells:
          pt:
            - { t: "Đường huyết, lipid máu, BMI, bệnh tim, thận" }
          cc:
            - { t: "Ảnh hưởng đến tiến triển hoặc diễn giải xét nghiệm" }
          ghi:
            - { t: "Bệnh đồng mắc liên quan" }
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: khi, label: "Nghĩ đến khi" }
      - { id: xn, label: "Xét nghiệm chỉ định" }
    rows:
      - name: "Virus"
        cells:
          khi:
            - { t: "Mọi trường hợp viêm gan" }
          xn:
            - { k: CLS, t: "IgM anti-HAV, HBsAg, IgM anti-HBc, anti-HCV, IgM anti-HEV" }
            - { k: CLS, t: "HBV DNA, HCV RNA; anti-HDV khi HBsAg dương" }
      - name: "Rượu"
        cells:
          khi:
            - { t: "Uống nhiều, AST/ALT trên 2" }
          xn:
            - { k: CLS, t: "GGT, bilirubin; sinh thiết khi chẩn đoán không chắc" }
      - name: "Thuốc"
        cells:
          khi:
            - { t: "Có phơi nhiễm trước khởi phát" }
          xn:
            - { k: CLS, t: "ALT, ALP để tính R; xét nghiệm loại trừ" }
      - name: "Gan nhiễm mỡ"
        cells:
          khi:
            - { t: "Béo phì, đái tháo đường, rối loạn lipid" }
          xn:
            - { k: CLS, t: "Siêu âm, FibroScan, sinh thiết khi cần" }
      - name: "Tự miễn"
        cells:
          khi:
            - { t: "Nữ, bệnh tự miễn kèm theo, γ-globulin tăng" }
          xn:
            - { k: CLS, t: "ANA, SMA, anti-LKM1, IgG, sinh thiết" }
            - { k: CLS, t: "Ứ mật: kháng thể kháng ty thể (AMA)" }
      - name: "Wilson"
        cells:
          khi:
            - { t: "Người trẻ, triệu chứng thần kinh, tán huyết" }
          xn:
            - { k: CLS, t: "Ceruloplasmin, đồng niệu 24 giờ, khám mắt, đồng mô gan" }
      - name: "Ứ sắt"
        cells:
          khi:
            - { t: "Sạm da, đái tháo đường, bệnh cơ tim" }
          xn:
            - { k: CLS, t: "Ferritin, độ bão hòa transferrin, gen HFE" }
      - name: "Thiếu α1-antitrypsin"
        cells:
          khi:
            - { t: "Khí phế thủng, bệnh gan khởi phát sớm" }
          xn:
            - { k: CLS, t: "Định lượng α1-antitrypsin" }
      - name: "Thiếu máu cục bộ"
        cells:
          khi:
            - { t: "Choáng, tụt huyết áp" }
          xn:
            - { k: CLS, t: "LDH, đánh giá tim và huyết động" }
      - name: "Vi khuẩn, ký sinh trùng"
        cells:
          khi:
            - { t: "Sốt, bạch cầu tăng, dịch tễ gợi ý" }
          xn:
            - { k: CLS, t: "Cấy máu, huyết thanh chẩn đoán, siêu âm bụng" }
```

### Ghi chú

**1. Nguồn đối chiếu**

- Bài 11 (Viêm gan, Bảng 11.1) là nguồn chính. Bổ sung từ Bài 10 (cận lâm sàng gan mật), Bài 12 (xơ gan) và TCVĐ Bài 8 (vàng da).
- Khuyến cáo được bài trích dẫn: Hiệp hội Nghiên cứu Bệnh gan Hoa Kỳ (ngưỡng ALT), Hội đồng các Tổ chức Nghiên cứu Y khoa Quốc tế (phân thể do thuốc), đồng thuận Viện Quốc gia Hoa Kỳ về lạm dụng rượu và nghiện rượu.

**2. Điểm cần đối chiếu trong tài liệu**

- **Giới hạn trên ALT:** bài nêu cả 40 U/L và ngưỡng theo giới. Bảng ghi cả hai; khi tính bội số ULN nên dùng ULN của phòng xét nghiệm.
- **Mốc mạn:** định nghĩa chung là 6 tháng, mục thuốc ghi 3 tháng. Bảng dùng 6 tháng làm mốc chung.
- **Tiêu chuẩn rượu:** bài viết «hoặc khởi phát vàng da dưới 60 ngày sau khi ngừng rượu». Bảng hiểu đây là điều kiện đi kèm, không phải tiêu chuẩn thay thế.
- **Ngưỡng tổn thương do thuốc:** ngưỡng ALT, ALP từ 3 lần ULN khác với tiêu chuẩn quốc tế hiện hành (thường là ALT từ 5 lần hoặc ALP từ 2 lần). Bảng giữ theo bài.
- **Ceruloplasmin:** Bài 11 ghi đơn vị mg/mL, Bài 10 ghi mg/dL. Bảng dùng mg/dL.
- **Đồng mô gan:** 50 µg/g là ngưỡng trên bình thường. Ngưỡng chẩn đoán Wilson thường dùng cao hơn nhiều (khoảng 250 µg/g).
- **Khả năng gắn sắt toàn phần:** bài ghi tăng trong ứ sắt, trong khi thường bình thường hoặc giảm. Bảng không đưa chỉ số này vào.
- **α1-antitrypsin:** khoảng bình thường ở Bài 11 là 150–350 mg/dL, Bài 10 là 85–213 mg/dL. Bảng theo Bài 11.
- **Chuyển mạn:** bài nêu virus B ở người lớn 20% và virus C gần 90%. Số liệu quốc tế thường thấp hơn (dưới 5–10% và 55–85%).
- **LDH:** khoảng 5–30 U/L là của đồng phân LDH5. Tỉ số ALT/LDH dùng LDH toàn phần.
- **Thể Mallory:** bài cho là không có trong thoái hóa mỡ không do rượu, nhưng thể này vẫn có thể gặp.
- **Câu lượng giá 2:** HBsAg, IgM anti-HBc dương và HBV DNA cao có đáp án là viêm gan B cấp. Dữ kiện này chưa loại được đợt bùng phát nếu không biết tiền sử HBsAg.

**3. Danh mục cần kiểm chứng**

- **Bảng 1:** đối chiếu creatine kinase và tuyến giáp; định nghĩa suy gan cấp; ghép gan; giải áp đường mật; paracetamol (nhận diện, định lượng); Wilson khi tán huyết.
- **Bảng 2, tab thời gian:** men bình thường vẫn có thể tiến triển.
- **Bảng 2, tab virus:** đường lây và thể nặng, thể mạn của virus E; anti-HCV âm giai đoạn sớm; bỏ sót virus D.
- **Bảng 2, tab mắc phải:** thời gian ngừng rượu; tụt huyết áp thoáng qua; siêu âm trong nhiễm trùng đường mật.
- **Bảng 2, tab chuyển hóa:** đồng mô gan; rượu không khai báo; α1-antitrypsin không kèm biểu hiện phổi.
- **Bảng 3:** các tiêu chuẩn loại trừ có dấu *; diễn tiến sau ngừng thuốc; mô học tự miễn; tiêu chuẩn và đặc điểm phân biệt B cấp với bùng phát.
- **Bảng 4:** thứ tự tìm bệnh nguyên; ngừng thuốc kháng virus.

**4. Thể không lập cột:** virus G, CMV, EBV, herpes, quai bị, rubella; gan nhiễm mỡ cấp trong thai kỳ; hội chứng Budd-Chiari; xơ gan ứ mật nguyên phát và viêm đường mật xơ hóa.

**5. Bước tiếp theo:** đối chiếu các mục ở phần 2 với giảng viên hoặc khuyến cáo mới trước khi học thuộc các ngưỡng.

## Bảng 5. Cận lâm sàng theo vai trò

```matrix
title: "Bảng 5. Cận lâm sàng theo vai trò"
filters: [cls]
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
sections:
  - title: "1. Đánh giá chức năng gan"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "ALT, AST"
        cells:
          y:
            - { cls: cd, t: "Có tổn thương tế bào gan không? ALT, AST trên ULN → xác định hội chứng khi đã loại nguồn ngoài gan" }
            - { cls: nn, t: "Mức tăng thu hẹp nguyên nhân nào? Trên 1.000 U/L → virus cấp, thuốc, độc chất, thiếu máu cục bộ, tự miễn, Wilson, tắc mật cấp" }
            - { cls: nn, t: "Tỉ số AST/ALT? Từ 2 trở lên → nghĩ đến rượu; trên 4 → nghĩ đến Wilson bùng phát" }
            - { cls: md, t: "Bệnh mạn đã tiến triển chưa? AST/ALT trên 1 → gợi ý xơ hóa tiến triển" }
            - { cls: td, t: "Diễn tiến thế nào? Men giảm cùng bilirubin, INR cải thiện → hồi phục; men giảm mà INR xấu đi → nghi hoại tử lan rộng*" }
          thay:
            - "Mức tăng tương quan kém với mức tổn thương"
            - "Xơ gan có thể chỉ tăng ít hoặc không tăng"
            - "AST kém đặc hiệu cho gan hơn ALT"
      - name: "Bilirubin"
        cells:
          y:
            - { cls: pb, t: "Tán huyết, Gilbert hay bệnh gan mật? Gián tiếp ưu thế → tán huyết, Gilbert; trực tiếp ưu thế → tế bào gan hoặc tắc mật" }
            - { cls: md, t: "Rối loạn bài tiết đến mức nào? Bilirubin toàn phần tăng cao (bình thường 0,8–1,2 mg/dL) → đánh giá thêm chức năng gan" }
            - { cls: td, t: "Vàng da đang lui hay tăng? So các lần đo → tăng tiếp thì tìm suy gan, tắc mật" }
          thay:
            - "Giảm chậm sau khi hết tắc mật do phần gắn albumin"
      - name: "ALP"
        cells:
          y:
            - { cls: pb, t: "Tổn thương tế bào gan hay ứ mật? Tỉ số R từ 5 trở lên → tế bào gan; từ 2 trở xuống → ứ mật" }
            - { cls: pb, t: "Viêm gan hay tắc mật? Tăng 3–10 lần ULN → nghiêng về ứ mật, khảo sát đường mật" }
          thay:
            - "Tăng cả do xương, thai 3 tháng cuối, trẻ đang lớn"
            - "Có thể bình thường giai đoạn đầu viêm mủ đường mật"
            - "5'-nucleotidase xác định nguồn gan"
      - name: "GGT"
        cells:
          y:
            - { cls: pb, t: "ALP tăng từ gan mật hay từ xương? GGT tăng cùng → gan mật; GGT bình thường → tìm nguồn từ xương" }
            - { cls: nn, t: "Có yếu tố rượu không? GGT tăng (nam trên 50, nữ trên 30 U/L) → khai thác việc uống rượu" }
            - { cls: td, t: "Còn uống rượu không? GGT duy trì cao → hỏi lại việc uống rượu" }
          thay:
            - "Rất nhạy nhưng không đặc hiệu: bệnh tụy, đái tháo đường, suy thận, thuốc chống động kinh"
      - name: "Albumin"
        cells:
          y:
            - { cls: pb, t: "Bệnh cấp hay mạn? Albumin dưới 33 g/L → nghiêng về bệnh gan mạn hoặc tổn thương rất nặng" }
            - { cls: md, t: "Chức năng tổng hợp suy đến đâu? Albumin giảm dần → dùng phân tầng Child-Turcotte-Pugh khi đã xơ gan" }
          thay:
            - "Bán hủy 18–20 ngày, không phản ánh bệnh cấp"
            - "Giảm cả trong suy dinh dưỡng, hội chứng thận hư, mất qua ruột"
      - name: "Điện di protein"
        cells:
          y:
            - { cls: pb, t: "Viêm gan cấp hay bệnh gan mạn? A/G dưới 1, γ-globulin tăng → nghiêng về mạn, xơ gan" }
            - { cls: nn, t: "Gợi ý căn nguyên nào? IgG đa dòng → tự miễn; cầu β–γ → rượu" }
          thay:
            - "Có thể bình thường trong viêm gan cấp"
      - name: "Amoniac máu"
        cells:
          y:
            - { cls: md, t: "Chức năng khử độc còn không? Trên 69 µg/dL → hỗ trợ đánh giá suy gan, đối chiếu tri giác" }
          thay:
            - "Không đáng tin cậy để chẩn đoán bệnh não gan"
            - "Máu động mạch chính xác hơn máu tĩnh mạch"
  - title: "2. Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Siêu âm bụng"
        cells:
          y:
            - { cls: pb, t: "Viêm gan hay tắc mật? Đường mật dãn, sỏi, u → hướng sang tắc mật" }
            - { cls: lt, t: "Loại được tắc mật ngoài gan chưa? Người vàng da mà đường mật không dãn, không sỏi, không u → hỗ trợ loại tắc mật ngoài gan" }
            - { cls: md, t: "Đã xơ gan, tăng áp cửa? Gan teo, bờ nốt, lách to, báng bụng → phân giai đoạn, tìm biến chứng" }
            - { cls: nn, t: "Có gan nhiễm mỡ? Gan phản âm dày, giảm âm vùng sâu → nghĩ đến thoái hóa mỡ" }
            - { cls: td, t: "Xuất hiện nốt mới? Khảo sát nhu mô mỗi 6 tháng cùng AFP ở viêm gan mạn, xơ gan" }
          thay:
            - "Phụ thuộc người làm; khí ruột che ống mật chủ, tụy"
            - "Siêu âm qua nội soi, CT, MRI"
      - name: "Đo độ đàn hồi gan"
        cells:
          y:
            - { cls: md, t: "Xơ hóa đến mức nào? Giai đoạn F0–F4 → phân tầng, quyết định tầm soát biến chứng" }
            - { cls: td, t: "Xơ hóa tiến triển hay thoái lui? So các lần đo → đánh giá hiệu quả kiểm soát nguyên nhân" }
          thay:
            - "Xơ gan F4: FibroScan độ nhạy 87%, đặc hiệu 91%; ARFI 90% và 87%"
            - "Không xâm nhập, lặp lại được"
      - name: "MRI, cộng hưởng từ mật tụy"
        cells:
          y:
            - { cls: pb, t: "Tắc do sỏi, u hay hẹp đường mật? Hình khuyết, khối, hẹp đoạn đường mật → định hướng xử trí" }
            - { cls: nn, t: "Có nhiễm mỡ, quá tải sắt? Tín hiệu bất thường của nhu mô → tìm căn nguyên" }
          thay:
            - "Chi phí cao, dễ mờ khi người bệnh không nằm yên"
            - "Không dùng khi có máy tạo nhịp, dụng cụ kim loại"
      - name: "CT bụng"
        cells:
          y:
            - { cls: pb, t: "Khối khu trú là gì? Bắt thuốc mạnh thì động mạch, thải thuốc thì tĩnh mạch → nghi ung thư tế bào gan" }
            - { cls: md, t: "Tổn thương lan đến đâu? Xâm lấn, di căn trong ổ bụng → xác định phạm vi" }
          thay:
            - "Chi phí cao, tiếp xúc tia X"
            - "Không bị cản trở bởi béo phì, khí ruột như siêu âm"
      - name: "Siêu âm Doppler"
        cells:
          y:
            - { cls: nn, t: "Có nguyên nhân mạch máu? Tắc tĩnh mạch gan hoặc tĩnh mạch cửa → hướng Budd-Chiari, huyết khối" }
          thay: "chưa nêu"
  - title: "3. Giải phẫu bệnh"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Sinh thiết gan"
        cells:
          y:
            - { cls: cd, t: "Có viêm gan trên mô học? Tế bào viêm và hoại tử ở nhu mô, khoảng cửa → xác định" }
            - { cls: nn, t: "Bệnh nguyên còn nghi ngờ? Mô học đặc trưng → hướng đến mỡ, tự miễn, sắt, đồng" }
            - { cls: md, t: "Viêm hoại tử và xơ hóa mức nào? Điểm hoạt động và giai đoạn xơ → tiên lượng, chọn điều trị" }
          thay:
            - "Không bắt buộc trong viêm gan cấp"
            - "Chống chỉ định: rối loạn đông máu, không hợp tác, nhiễm khuẩn vùng chọc, nghi u mạch máu, tắc mật ngoài gan nặng"
  - title: "4. Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Hồng cầu"
        cells:
          y:
            - { cls: pb, t: "Vàng da do tán huyết hay bệnh gan? Thiếu máu kèm bilirubin gián tiếp tăng → nghiêng về tán huyết" }
            - { cls: md, t: "Có biến chứng xuất huyết? Hemoglobin giảm → tìm nguồn chảy máu" }
          thay: "chưa nêu"
      - name: "Bạch cầu"
        cells:
          y:
            - { cls: nn, t: "Có nhiễm khuẩn gây bệnh hoặc thúc đẩy? Bạch cầu đa nhân trung tính tăng, kèm sốt → cấy máu, khảo sát đường mật" }
          thay: "chưa nêu"
      - name: "Tiểu cầu"
        cells:
          y:
            - { cls: md, t: "Đã có tăng áp cửa? Tiểu cầu giảm kèm lách to → nghĩ đến xơ gan" }
          thay: "chưa nêu"
  - title: "5. Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Creatinin, ure"
        cells:
          y:
            - { cls: md, t: "Có rối loạn chức năng thận kèm theo? Creatinin tăng ở người xơ gan báng bụng → đánh giá hội chứng gan thận" }
            - { cls: td, t: "Thận xấu đi hay hồi phục? Creatinin so với mức nền → chỉnh lợi tiểu, thuốc" }
          thay:
            - "Chẩn đoán hội chứng gan thận cần loại trừ tổn thương cấu trúc thận"
      - name: "Natri, kali"
        cells:
          y:
            - { cls: md, t: "Có biến chứng điện giải? Natri giảm trên nền xơ gan → đánh giá mất bù" }
            - { cls: td, t: "Lợi tiểu còn an toàn? Natri dưới 125 mmol/L, kali dưới 3 hoặc trên 6 mmol/L → ngưng lợi tiểu ở người báng bụng" }
          thay: "chưa nêu"
  - title: "6. Xét nghiệm"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "PT/INR, yếu tố V"
        group: "Đông máu và men"
        cells:
          y:
            - { cls: md, t: "Có suy gan không? INR từ 1,5 trong viêm gan cấp → đánh giá tri giác, nghĩ đến suy gan cấp*" }
            - { cls: pb, t: "Suy gan hay thiếu vitamin K? PT cải thiện sau tiêm 10 mg vitamin K → thiếu vitamin K; yếu tố V giảm → suy gan" }
            - { cls: td, t: "Suy gan đang tiến triển? Đo lặp lại yếu tố V → giúp tiên lượng suy gan bùng phát" }
          thay:
            - "PT kéo dài cả do thiếu yếu tố bẩm sinh, đông máu nội mạch lan tỏa"
            - "Không đánh giá được nguy cơ chảy máu ở xơ gan"
      - name: "LDH"
        group: "Đông máu và men"
        cells:
          y:
            - { cls: pb, t: "Thiếu máu cục bộ hay virus cấp? ALT/LDH dưới 1,5 → thiếu máu cục bộ; từ 1,5 trở lên → virus" }
            - { cls: nn, t: "Có thâm nhiễm ác tính? LDH tăng kèm ALP tăng kéo dài → khảo sát khối, thâm nhiễm" }
          thay:
            - "Có ở nhiều cơ quan, ít giá trị nếu đứng riêng"
      - name: "Anti-HAV"
        group: "Virus"
        cells:
          y:
            - { cls: nn, t: "Nguyên nhân là virus A? IgM dương tính → nhiễm cấp" }
            - { cls: pb, t: "Nhiễm cấp hay đã miễn dịch? Chỉ IgG dương tính → nhiễm cũ, tìm nguyên nhân khác" }
          thay:
            - "IgM còn dương tính 3–6 tháng"
      - name: "HBsAg, anti-HBs"
        group: "Virus"
        cells:
          y:
            - { cls: nn, t: "Có nhiễm virus B? HBsAg dương tính → đang nhiễm" }
            - { cls: lt, t: "Loại được viêm gan B cấp? HBsAg đã dương trên 6 tháng → nhiễm mạn, không phải nhiễm cấp" }
            - { cls: lt, t: "Cần tìm virus D không? HBsAg âm → loại viêm gan D" }
            - { cls: pb, t: "Tiêm ngừa hay đã nhiễm? Anti-HBs dương, anti-HBc âm → do tiêm ngừa" }
            - { cls: td, t: "Đã thải trừ chưa? HBsAg âm, anti-HBs dương → khỏi" }
          thay:
            - "HBsAg âm trong giai đoạn cửa sổ; làm thêm IgM anti-HBc"
      - name: "Anti-HBc"
        group: "Virus"
        cells:
          y:
            - { cls: nn, t: "Nhiễm B cấp? IgM dương tính → giai đoạn cấp, kể cả cửa sổ" }
            - { cls: pb, t: "Nhiễm cũ, mạn hay chưa phơi nhiễm? Anti-HBc toàn phần dương, IgM âm → nhiễm cũ hoặc mạn" }
          thay:
            - "IgM có thể tăng lại trong đợt bùng phát mạn"
      - name: "HBeAg, anti-HBe"
        group: "Virus"
        cells:
          y:
            - { cls: td, t: "Virus còn nhân lên? Chuyển đảo HBeAg sang anti-HBe → thường giảm hoạt động" }
          thay:
            - "Đột biến tiền lõi: HBeAg âm dù bệnh tiến triển; đo HBV DNA"
      - name: "HBV DNA"
        group: "Virus"
        cells:
          y:
            - { cls: nn, t: "Nhiễm thể tiềm ẩn hoặc đột biến? HBV DNA dương khi dấu ấn thường âm → quy cho virus B" }
            - { cls: td, t: "Có đáp ứng hay kháng thuốc? Xu hướng tải lượng → điều chỉnh điều trị" }
          thay: "chưa nêu"
      - name: "Anti-HCV"
        group: "Virus"
        cells:
          y:
            - { cls: nn, t: "Đã từng phơi nhiễm virus C? Dương tính → làm HCV RNA" }
          thay:
            - "Không cho biết đang nhiễm; còn dương sau khi khỏi"
      - name: "HCV RNA, HCV core Ag"
        group: "Virus"
        cells:
          y:
            - { cls: nn, t: "Đang nhiễm virus C? Dương tính → xác định căn nguyên" }
            - { cls: lt, t: "Anti-HCV dương có phải đang bệnh? HCV RNA âm → loại nhiễm C đang hoạt động tại thời điểm lấy mẫu" }
            - { cls: td, t: "Đáp ứng thuốc kháng virus? Tải lượng giảm đến không phát hiện → đáp ứng" }
          thay:
            - "HCV core Ag kém nhạy hơn HCV RNA"
      - name: "Anti-HDV, HDV RNA"
        group: "Virus"
        cells:
          y:
            - { cls: nn, t: "Đồng nhiễm hoặc bội nhiễm D? Ở người HBsAg dương, IgM hoặc RNA dương → xác định" }
          thay:
            - "IgM chỉ thoáng qua"
      - name: "Anti-HEV, HEV RNA"
        group: "Virus"
        cells:
          y:
            - { cls: nn, t: "Nguyên nhân là virus E? IgM dương → cấp; nghi mạn → HEV RNA" }
          thay:
            - "IgG không chắc chắn trong chẩn đoán thể mạn"
      - name: "Tự kháng thể, IgG"
        group: "Miễn dịch, chuyển hóa"
        cells:
          y:
            - { cls: nn, t: "Viêm gan tự miễn? ANA, SMA, anti-LKM1 trên 1/80 (người lớn) kèm IgG tăng, đã loại virus → xác định căn nguyên" }
            - { cls: pb, t: "Viêm gan tự miễn hay xơ gan ứ mật nguyên phát? AMA dương tính → hướng xơ gan ứ mật nguyên phát" }
          thay:
            - "Tự kháng thể dương tính đơn độc không đủ"
      - name: "Ceruloplasmin, đồng niệu"
        group: "Miễn dịch, chuyển hóa"
        cells:
          y:
            - { cls: nn, t: "Bệnh Wilson? Ceruloplasmin dưới 20 mg/dL, đồng niệu trên 100 µg/24 giờ → khám mắt, sinh thiết" }
          thay:
            - "Ceruloplasmin giảm cả trong hội chứng thận hư, bệnh gan giai đoạn cuối, thiếu đồng"
      - name: "Bộ sắt, gen HFE"
        group: "Miễn dịch, chuyển hóa"
        cells:
          y:
            - { cls: nn, t: "Ứ sắt di truyền? Ferritin tăng, độ bão hòa transferrin trên 45% → xét nghiệm gen HFE, nhuộm Perls" }
          thay:
            - "Ferritin tăng cả trong ung thư, viêm, nhiễm khuẩn, bệnh máu"
      - name: "α1-antitrypsin"
        group: "Miễn dịch, chuyển hóa"
        cells:
          y:
            - { cls: nn, t: "Thiếu α1-antitrypsin? Nồng độ giảm thấp kèm bệnh gan, khí phế thủng → xác định căn nguyên" }
          thay: "chưa nêu"
      - name: "Đường huyết, lipid máu"
        group: "Miễn dịch, chuyển hóa"
        cells:
          y:
            - { cls: nn, t: "Có yếu tố liên quan gan nhiễm mỡ? Đái tháo đường, tăng triglycerid → nghĩ đến thoái hóa mỡ không do rượu" }
          thay: "chưa nêu"
      - name: "Cấy máu, huyết thanh vi khuẩn"
        group: "Khác"
        cells:
          y:
            - { cls: nn, t: "Viêm gan do vi khuẩn? Cấy máu dương tính → xác định tác nhân" }
          thay:
            - "Widal, Martin-Petit theo bệnh cảnh"
      - name: "Paracetamol máu"
        group: "Khác"
        cells:
          y:
            - { cls: nn, t: "Ngộ độc paracetamol? Có nồng độ trong máu kèm bệnh sử phù hợp → xác định độc chất*" }
            - { cls: md, t: "Nguy cơ tổn thương gan? Nồng độ đối chiếu giờ uống → quyết định giải độc*" }
          thay: "chưa nêu"
      - name: "Tổng phân tích nước tiểu"
        group: "Khác"
        cells:
          y:
            - { cls: pb, t: "Tán huyết hay bệnh gan mật? Bilirubin niệu dương → tăng bilirubin trực tiếp; mất urobilinogen → tắc mật hoàn toàn" }
          thay:
            - "Bilirubin niệu dương sớm trước vàng da, âm trước khi máu giảm"
      - name: "AFP"
        group: "Khác"
        cells:
          y:
            - { cls: td, t: "Có ung thư gan mới xuất hiện? AFP tăng dần trên nền gan mạn → chụp hình ảnh động học" }
          thay:
            - "Tăng thoáng qua trong bệnh gan cấp, tăng nhẹ ở gan mạn"
            - "Bộ AFP, AFP-L3, PIVKA II nhạy và chuyên hơn"
```

## Phần 2A. Rà soát chẩn đoán chuyển đến

1. Có đúng là viêm gan, men tăng không phải từ ngoài gan? → Bảng 1A.
2. Có suy gan cấp, mất bù, choáng hoặc nhiễm trùng đường mật không? → Bảng 1B.
3. Cấp, mạn hay bùng phát trên nền mạn; tế bào gan, ứ mật hay hỗn hợp? → Bảng 1C và Bảng 2, tab thời gian.
4. Mức độ và giai đoạn tại thời điểm nhận là gì? → Bảng 2, hàng phân độ; Bảng 4, bước 4.
5. Bệnh nguyên đã đủ tiêu chuẩn chưa, còn xét nghiệm nào chờ kết quả? → Bảng 2, các tab bệnh nguyên; Bảng 5.
6. Đã loại các bệnh dễ nhầm chưa? → Bảng 3.
7. Bệnh đồng mắc và yếu tố thúc đẩy nào ảnh hưởng điều trị? → Bảng 4, bước 6–7.

## Phần 2B. Rà soát bất thường khi nhận bệnh

```matrix
layout: { head: 92, min: 640 }
note: "Đối chiếu lúc khởi phát, trước điều trị, trong điều trị, lúc nhận bệnh. Chỉ có một kết quả thì ghi: chưa đánh giá được xu hướng. Mốc giờ tính từ lúc khởi phát và lúc bắt đầu điều trị. Dấu * là ý cần kiểm chứng."
sections:
  - title: "Lâm sàng"
    columns:
      - { id: dd, label: "Đang đỡ" }
      - { id: bt, label: "Bất thường cần bắt" }
      - { id: nd, label: "Nghĩ đến" }
    rows:
      - name: "Sinh hiệu, nước tiểu"
        cells:
          dd:
            - "Hết sốt, huyết động ổn định"
            - "Lượng nước tiểu tăng, màu nhạt dần"
          bt:
            - "Tụt huyết áp: hồi sức, tìm xuất huyết và nhiễm khuẩn ngay*"
            - "Thiểu niệu: ngưng lợi tiểu, thuốc độc thận, đo creatinin ngay"
          nd:
            - "Bệnh: choáng nhiễm khuẩn, xuất huyết tiêu hóa, hội chứng gan thận"
            - "Điều trị: lợi tiểu quá mức, tháo báng không bù albumin, thuốc độc thận"
      - name: "Triệu chứng chính"
        cells:
          dd:
            - "Bớt mệt, ăn được, bớt vàng da, bớt đau hạ sườn phải"
          bt:
            - "Lú lẫn, ngủ gà, đảo giấc: hội chẩn hồi sức và gan mật ngay*"
            - "Nôn ra máu, tiêu phân đen: xử trí cấp cứu xuất huyết"
            - "Vàng da tăng dần"
          nd:
            - "Bệnh: suy gan cấp, bệnh não gan, vỡ dãn tĩnh mạch"
            - "Điều trị: thuốc an thần, lợi tiểu quá liều, thuốc độc gan"
      - name: "Dấu khám"
        cells:
          dd:
            - "Gan bớt đau; báng, phù giảm"
          bt:
            - "Dấu run vẫy: đánh giá bệnh não gan ngay"
            - "Bụng đau, báng tăng: chọc dịch báng ngay"
            - "Gan teo nhanh: đánh giá suy gan tối cấp*"
          nd:
            - "Bệnh: viêm phúc mạc nhiễm khuẩn nguyên phát, mất bù"
            - "Điều trị: ăn nhiều muối, lợi tiểu chưa đủ"
      - name: "Ống thông, dẫn lưu"
        cells:
          dd:
            - "Vị trí chọc khô, không còn cần ống thông"
          bt:
            - "Rỉ máu, bầm máu lan tại nơi chọc: kiểm tra đông máu ngay*"
            - "Đau bụng, tụt huyết áp sau sinh thiết hoặc chọc dò: siêu âm khẩn*"
          nd:
            - "Bệnh: rối loạn đông máu do suy gan"
            - "Điều trị: xuất huyết, viêm phúc mạc mật sau thủ thuật"
      - name: "Hô hấp, cơ quan khác"
        cells:
          dd:
            - "Không khó thở, không sốt, không xuất huyết mới"
          bt:
            - "Khó thở, giảm oxy máu: thở oxy, X-quang ngực ngay*"
            - "Sốt mới, đau khi tiểu, viêm da: cấy bệnh phẩm trước kháng sinh*"
          nd:
            - "Bệnh: tràn dịch màng phổi do gan, viêm phổi, nhiễm khuẩn khác"
            - "Điều trị: quá tải thể tích do truyền albumin, terlipressin"
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: dd, label: "Đang đỡ" }
      - { id: bt, label: "Bất thường cần bắt" }
      - { id: nd, label: "Nghĩ đến" }
    rows:
      - name: "Hồng cầu"
        cells:
          dd:
            - "Hemoglobin ổn định qua các lần đo"
          bt:
            - "Hemoglobin giảm nhanh: tìm xuất huyết, tán huyết ngay"
          nd:
            - "Bệnh: xuất huyết tiêu hóa, tán huyết"
            - "Điều trị: xuất huyết sau thủ thuật"
      - name: "Bạch cầu"
        cells:
          dd:
            - "Về dần bình thường"
          bt:
            - "Tăng hoặc giảm mới: tầm soát nhiễm khuẩn, chọc dịch báng nếu có"
          nd:
            - "Bệnh: viêm phúc mạc, nhiễm khuẩn huyết"
            - "Điều trị: nhiễm khuẩn liên quan thủ thuật, thuốc ức chế miễn dịch*"
      - name: "Tiểu cầu"
        cells:
          dd:
            - "Ổn định hoặc tăng lại"
          bt:
            - "Giảm tiến triển"
          nd:
            - "Bệnh: tăng áp cửa, đông máu nội mạch lan tỏa*"
            - "Điều trị: thuốc gây giảm tiểu cầu*"
  - title: "Đánh giá chức năng gan"
    columns:
      - { id: dd, label: "Đang đỡ" }
      - { id: bt, label: "Bất thường cần bắt" }
      - { id: nd, label: "Nghĩ đến" }
    rows:
      - name: "ALT, AST"
        cells:
          dd:
            - "Giảm dần, kèm bilirubin và INR không xấu đi"
          bt:
            - "Men giảm nhanh mà INR, bilirubin tăng: hội chẩn gan mật khẩn*"
            - "Tăng trở lại sau khi đã giảm"
          nd:
            - "Bệnh: hoại tử lan rộng, bùng phát, bội nhiễm virus"
            - "Điều trị: độc tính thuốc, ngừng thuốc kháng virus*"
      - name: "Bilirubin"
        cells:
          dd:
            - "Giảm dần, có thể chậm hơn men"
          bt:
            - "Tăng tiếp kèm sốt, đau: siêu âm đường mật khẩn"
          nd:
            - "Bệnh: suy gan, tắc mật, nhiễm khuẩn, tán huyết"
            - "Điều trị: ứ mật do thuốc"
      - name: "ALP, GGT"
        cells:
          dd:
            - "Giảm chậm; ALP có thể còn cao trên 1 tuần"
          bt:
            - "Tăng mới hoặc tăng nhanh"
          nd:
            - "Bệnh: tắc mật, thâm nhiễm gan"
            - "Điều trị: ứ mật do thuốc"
      - name: "Albumin"
        cells:
          dd:
            - "Ổn định; cải thiện chậm"
          bt:
            - "Giảm tiến triển"
          nd:
            - "Bệnh: tiến triển xơ gan, suy dinh dưỡng"
            - "Điều trị: tháo báng không bù đủ"
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: dd, label: "Đang đỡ" }
      - { id: bt, label: "Bất thường cần bắt" }
      - { id: nd, label: "Nghĩ đến" }
    rows:
      - name: "Creatinin"
        cells:
          dd:
            - "Ổn định hoặc giảm về mức nền"
          bt:
            - "Tổn thương thận cấp: ngưng lợi tiểu, chẹn beta, NSAID; bù albumin"
          nd:
            - "Bệnh: hội chứng gan thận, nhiễm khuẩn, xuất huyết"
            - "Điều trị: lợi tiểu, thuốc độc thận, cản quang"
      - name: "Natri, kali"
        cells:
          dd:
            - "Trong giới hạn an toàn, ổn định"
          bt:
            - "Natri dưới 125, kali dưới 3 hoặc trên 6 mmol/L: ngưng lợi tiểu ngay"
          nd:
            - "Bệnh: hạ natri do pha loãng"
            - "Điều trị: spironolactone, furosemide, hạn chế muối quá mức"
  - title: "Hình ảnh học"
    columns:
      - { id: dd, label: "Đang đỡ" }
      - { id: bt, label: "Bất thường cần bắt" }
      - { id: nd, label: "Nghĩ đến" }
    rows:
      - name: "Siêu âm bụng, Doppler"
        cells:
          dd:
            - "Dịch ổ bụng giảm, không tổn thương mới"
          bt:
            - "Đường mật dãn kèm sốt: hội chẩn giải áp khẩn*"
            - "Huyết khối mạch gan, nốt mới, dịch tăng"
          nd:
            - "Bệnh: tắc mật, huyết khối, ung thư gan"
            - "Điều trị: tụ máu, dịch mật sau thủ thuật"
      - name: "Đo độ đàn hồi gan"
        cells:
          dd:
            - "Không tăng so với lần đo trước"
          bt:
            - "Tăng giai đoạn xơ hóa"
          nd:
            - "Bệnh: tiến triển do chưa kiểm soát nguyên nhân"
  - title: "Xét nghiệm"
    columns:
      - { id: dd, label: "Đang đỡ" }
      - { id: bt, label: "Bất thường cần bắt" }
      - { id: nd, label: "Nghĩ đến" }
    rows:
      - name: "PT/INR"
        cells:
          dd:
            - "INR giảm dần về bình thường"
          bt:
            - "INR từ 1,5 hoặc tăng dần: theo dõi tri giác, liên hệ trung tâm ghép gan*"
          nd:
            - "Bệnh: suy gan tiến triển"
            - "Điều trị: kháng đông, thiếu vitamin K do kháng sinh*"
      - name: "Dịch báng"
        cells:
          dd:
            - "Bạch cầu đa nhân trung tính giảm từ 25% trở lên sau 48 giờ kháng sinh"
          bt:
            - "Trên 250/mm³: kháng sinh tĩnh mạch ngay"
            - "Giảm dưới 25% sau 48 giờ: đánh giá không đáp ứng, đổi kháng sinh*"
          nd:
            - "Bệnh: viêm phúc mạc nhiễm khuẩn nguyên phát, vi khuẩn kháng thuốc"
      - name: "Dấu ấn virus"
        cells:
          dd:
            - "Tải lượng giảm; chuyển đảo huyết thanh"
          bt:
            - "Tải lượng tăng trở lại: kiểm tra tuân thủ, kháng thuốc"
          nd:
            - "Bệnh: bùng phát, bội nhiễm"
            - "Điều trị: kháng thuốc, bỏ thuốc; ức chế miễn dịch làm virus B tăng sinh"
      - name: "Đường huyết"
        cells:
          dd:
            - "Ổn định"
          bt:
            - "Hạ đường huyết: bù glucose ngay, nghĩ suy gan*"
          nd:
            - "Bệnh: suy gan nặng"
            - "Điều trị: nhịn ăn kéo dài; tăng đường huyết do corticoid*"
      - name: "AFP"
        cells:
          dd:
            - "Không tăng theo thời gian"
          bt:
            - "Tăng dần"
          nd:
            - "Bệnh: ung thư tế bào gan"
```

## Phần 2C. Không đỡ và rà phác đồ

Theo dõi bằng phương tiện nào: xem vai trò «Theo dõi» ở Bảng 5.

```matrix
note: "ĐT, Bài 10: bài Xơ gan của sách Tiếp cận điều trị. Liều trong bài này áp dụng cho bối cảnh xơ gan. Dấu * là ý ngoài tài liệu, cần kiểm chứng."
sections:
  - title: "Vì sao không đỡ"
    columns:
      - { id: goi, label: "Gợi ý" }
      - { id: viec, label: "Việc cần làm" }
    rows:
      - name: "Sai chẩn đoán"
        cells:
          goi:
            - "Men, bilirubin không theo diễn tiến dự kiến"
            - "ALP tăng ưu thế, đường mật dãn"
          viec:
            - "Rà lại Bảng 3, siêu âm đường mật"
            - "Tìm tự miễn, Wilson; cân nhắc sinh thiết gan"
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          goi:
            - "Còn uống rượu, còn dùng thuốc hoặc thảo dược nghi ngờ"
            - "Tải lượng virus còn cao"
          viec:
            - "Hỏi lại người bệnh và thân nhân, kiểm toa và sản phẩm tự mua"
            - "Kiểm tuân thủ, kháng thuốc, đồng nhiễm"
      - name: "Biến chứng mới"
        cells:
          goi:
            - "Tri giác, thận, đông máu xấu đi không giải thích được"
          viec:
            - "Tầm soát viêm phúc mạc và nhiễm khuẩn cơ quan khác, xuất huyết"
      - name: "Điều trị chưa đủ"
        cells:
          goi:
            - "Báng không giảm, đi tiêu chưa đạt, men còn cao"
          viec:
            - "Đối chiếu liều, đường dùng, thời gian, chế độ ăn"
  - title: "Rà phác đồ"
    columns:
      - { id: can, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          can:
            - "Đã điều trị đúng bệnh nguyên chưa (ĐT, Bài 10)"
          sua:
            - "Còn uống rượu: ngưng rượu, chuyển hỗ trợ cai*"
            - "Nghi do thuốc: ngưng thuốc nghi ngờ*"
            - "Virus B, C đủ chỉ định chưa điều trị: bắt đầu kháng virus, hội chẩn chuyên khoa chọn thuốc"
            - "Tự miễn đã xác định: bắt đầu ức chế miễn dịch; phác đồ chưa nêu"
      - name: "Thuốc chính"
        cells:
          can:
            - "Thuốc kháng virus, ức chế miễn dịch, thuốc điều trị biến chứng"
            - "Bệnh não gan: lactulose 25 mL mỗi 1–2 giờ, đích 2–3 lần phân lỏng/ngày (ĐT, Bài 10)"
          sua:
            - "Não gan từ độ 2 chưa đạt số lần đi tiêu: tăng hoặc chỉnh liều lactulose"
            - "Đi tiêu quá 3 lần/ngày: giảm liều lactulose"
            - "Não gan tái phát: thêm rifaximin 550 mg ngày 2 lần"
            - "Paracetamol quá liều chưa giải độc: bắt đầu N-acetylcystein ngay*"
            - "Wilson, ứ sắt: hội chẩn chuyên khoa; phác đồ chưa nêu"
      - name: "Dịch, hỗ trợ cơ quan"
        cells:
          can:
            - "Cân nặng, dịch vào ra, muối 80–120 mmol natri/ngày"
            - "Albumin sau tháo báng và khi viêm phúc mạc (ĐT, Bài 10)"
          sua:
            - "Giảm cân trên 0,5 kg/ngày (không phù) hoặc trên 1 kg/ngày (có phù): giảm lợi tiểu"
            - "Tháo báng trên 5 L: bù albumin 8 g cho mỗi lít"
            - "Viêm phúc mạc: albumin 1,5 g/kg lúc chẩn đoán, 1 g/kg ngày thứ 3"
            - "Hội chứng gan thận: ngưng lợi tiểu, bù albumin, thêm terlipressin, theo dõi quá tải và tim"
      - name: "Thuốc nền, tương tác"
        cells:
          can:
            - "Paracetamol, NSAID, an thần, thuốc độc gan và thận, ức chế bơm proton"
          sua:
            - "Xơ gan dùng paracetamol trên 2 g/ngày: giảm về không quá 2 g/ngày"
            - "Có tổn thương thận: ngưng NSAID, thuốc độc thận"
            - "Ức chế bơm proton không rõ chỉ định: ngưng"
            - "Dùng ức chế miễn dịch mà HBsAg dương: hội chẩn, thêm kháng virus B*"
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          can:
            - "Chọc dịch báng, nội soi tầm soát dãn tĩnh mạch, sinh thiết, dẫn lưu đường mật"
          sua:
            - "Báng độ 2–3 mới chưa chọc: chọc và xét nghiệm dịch"
            - "Báng kháng trị: chọc tháo lượng lớn, hội chẩn TIPS và ghép gan"
            - "Nghi xơ gan chưa nội soi: nội soi tiêu hóa trên"
      - name: "Mốc, người quyết định"
        cells:
          can:
            - "Giờ khởi phát, giờ bắt đầu thuốc, giờ đánh giá lại; bác sĩ chịu trách nhiệm"
          sua:
            - "Kháng sinh viêm phúc mạc đủ 48 giờ: chọc lại, đổi kháng sinh nếu không đáp ứng"
            - "Suy gan cấp hoặc mất bù nặng: hội chẩn hồi sức, ghép gan ngay*"
            - "Viêm gan mạn, xơ gan quá 6 tháng chưa tầm soát: làm siêu âm và AFP"
```

## Phần 2D. Ngoài bảng

- **Nguồn:** Tiếp cận chẩn đoán (Bài 10, 11, 12); Tiếp cận điều trị, Bài 10 (Xơ gan). Mình không tìm thấy bài điều trị riêng cho viêm gan trong sách điều trị.
- **Còn «chưa nêu»:** phác đồ kháng virus, ức chế miễn dịch, Wilson, ứ sắt, viêm gan do rượu, suy gan cấp.
- **Cần kiểm chứng:** các mục `*`, nhất là ngưỡng INR 1,5, N-acetylcystein, ghép gan và các xử trí cấp ở Phần 2B.
- **Nguồn chưa thống nhất:** sách điều trị nêu truyền albumin và terlipressin theo các khoảng liều riêng cho hội chứng gan thận. Hãy đối chiếu bài gốc trước khi áp dụng liều.
- **Đo độ đàn hồi gan:** khi đang viêm cấp, chỉ số có thể cao hơn mức xơ hóa thật.*
