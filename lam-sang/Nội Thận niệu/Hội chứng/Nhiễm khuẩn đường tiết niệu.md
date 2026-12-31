### Bảng 1. Xác định hội chứng và mức độ khẩn

```matrix
title: "Bảng 1. Xác định hội chứng nhiễm khuẩn đường tiết niệu (NKĐTN) và mức độ khẩn"
note: "NKĐTN có triệu chứng: cần ít nhất 2 trong 3 (triệu chứng, tiểu bạch cầu, vi khuẩn niệu). Không áp dụng cho tiểu vi khuẩn không triệu chứng. Dấu * là ý cần kiểm chứng."
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
layout: { head: 120, min: 620 }
sections:
  - title: "A. Tiêu chuẩn xác định và phân biệt ban đầu"
    columns:
      - { id: nd, label: "Nội dung" }
      - { id: ly, label: "Lưu ý khi diễn giải" }
    rows:
      - name: "Triệu chứng"
        cells:
          nd:
            - { k: LS, t: "Hội chứng niệu đạo cấp: tiểu gắt buốt, lắt nhắt, tiểu gấp" }
            - { k: LS, t: "Sốt, ớn lạnh, đau hông lưng hoặc hạ vị, tiểu đục, tiểu máu" }
          ly:
            - { t: "Hội chứng niệu đạo cấp gặp ở hơn 90% NKĐTN cấp" }
            - { t: "30–50% người có hội chứng này không bị NKĐTN" }
      - name: "Tiểu bạch cầu"
        cells:
          nd:
            - { k: CLS, t: "Leukocyte esterase dương tính" }
            - { k: CLS, t: "Soi: từ 10 bạch cầu/mm³" }
          ly:
            - { t: "Tiểu bạch cầu không đồng nghĩa với nhiễm khuẩn" }
      - name: "Vi khuẩn niệu"
        cells:
          nd:
            - { k: CLS, t: "Nitrite dương tính" }
            - { k: CLS, t: "Cấy nước tiểu đạt ngưỡng (xem Bảng 4B)" }
          ly:
            - { t: "Nitrite chỉ dương với Enterobacteriaceae; tiểu nhiều lần dễ âm tính" }
            - { t: "Cấy trước khi dùng kháng sinh" }
      - name: "Dấu hiệu có giá trị chẩn đoán cao"
        sub: "phụ nữ"
        cells:
          nd:
            - { k: LS, t: "Ít nhất 1 triệu chứng (tiểu gắt, lắt nhắt, tiểu máu, đau lưng), không yếu tố phức tạp: xác suất 50%" }
            - { k: LS, t: "Không huyết trắng, không yếu tố phức tạp, có yếu tố nguy cơ: 90%" }
            - { k: LS, t: "Tiểu gắt và tiểu nhiều lần, không huyết trắng: 96%" }
          ly:
            - { t: "Không áp dụng cho trẻ em, thai phụ, nam giới, NKĐTN phức tạp" }
      - name: "Phân biệt ban đầu"
        cells:
          nd:
            - { k: LS, t: "Viêm âm đạo, viêm niệu đạo lây qua đường tình dục" }
            - { k: LS, t: "Viêm tuyến tiền liệt" }
          ly:
            - { t: "Có huyết trắng âm đạo làm giảm khả năng NKĐTN" }
  - title: "B. Tình trạng đe dọa tính mạng hoặc cần xử trí gấp"
    columns:
      - { id: nhan, label: "Nhận diện" }
      - { id: huong, label: "Định hướng tiếp theo" }
    rows:
      - name: "Nhiễm khuẩn huyết, choáng nhiễm khuẩn"
        cells:
          nhan:
            - { k: LS, t: "Sốt, lạnh run, thở nhanh, rối loạn tri giác, tụt huyết áp" }
            - { k: LS, t: "Nguy cơ: sau thủ thuật đường niệu, áp-xe thận, tắc nghẽn, suy giảm miễn dịch" }
          huong:
            - { k: CLS, t: "Cấy máu và cấy nước tiểu trước kháng sinh" }
            - { k: CLS, t: "Công thức máu, creatinin" }
            - { k: CLS, t: "Lactate máu*" }
      - name: "Nhiễm khuẩn trên đường niệu tắc nghẽn"
        cells:
          nhan:
            - { k: LS, t: "Sốt kèm đau hông lưng hoặc cơn đau quặn thận" }
            - { k: CLS, t: "Sỏi, thận ứ nước" }
          huong:
            - { k: CLS, t: "Siêu âm hoặc CT scan" }
            - { t: "Hội chẩn tiết niệu để giải áp khẩn*" }
      - name: "Áp-xe thận, quanh thận"
        cells:
          nhan:
            - { k: LS, t: "Viêm đài bể thận không đáp ứng sau 72 giờ kháng sinh thích hợp" }
            - { k: LS, t: "Rung thận dương; chạm thận dương khoảng 40%" }
          huong:
            - { k: CLS, t: "Siêu âm, CT scan bụng" }
      - name: "Nhiễm khuẩn sinh hơi"
        sub: "đài bể thận, bàng quang"
        cells:
          nhan:
            - { k: LS, t: "Hầu như chỉ ở người đái tháo đường" }
            - { k: LS, t: "Thể thận: giống viêm đài bể thận nặng, không đáp ứng" }
          huong:
            - { k: CLS, t: "Siêu âm, CT scan tìm hơi; cấy máu" }
      - name: "Hoại tử gai thận"
        cells:
          nhan:
            - { k: LS, t: "Đái tháo đường, viêm thận kẽ mạn, hồng cầu hình liềm, ghép thận" }
            - { k: LS, t: "Giống viêm đài bể thận không đáp ứng, diễn tiến tổn thương thận cấp" }
          huong:
            - { k: CLS, t: "Siêu âm, chụp đài bể thận ngược dòng có cản quang" }
      - name: "Viêm tuyến tiền liệt cấp"
        cells:
          nhan:
            - { k: LS, t: "Sốt cao, đau tức gần hậu môn, tuyến tiền liệt sưng nóng đau" }
          huong:
            - { k: CLS, t: "Cấy nước tiểu, cấy máu" }
            - { t: "Hạn chế khám tuyến tiền liệt vì có thể đẩy vi khuẩn vào máu" }
  - title: "C. Các trục phân loại"
    columns:
      - { id: nhom, label: "Các nhóm" }
      - { id: cc, label: "Căn cứ phân định" }
    rows:
      - name: "Triệu chứng"
        cells:
          nhom:
            - { t: "Có triệu chứng / không triệu chứng" }
          cc:
            - { t: "Bệnh sử, khám, cấy nước tiểu" }
      - name: "Vị trí"
        cells:
          nhom:
            - { t: "Đường tiểu dưới / đường tiểu trên / tuyến tiền liệt" }
          cc:
            - { t: "Sốt, đau hông lưng, thăm trực tràng" }
      - name: "Mức độ phức tạp"
        cells:
          nhom:
            - { t: "Đơn giản / phức tạp" }
          cc:
            - { t: "Giới, cơ địa, bất thường đường niệu" }
      - name: "Diễn tiến"
        cells:
          nhom:
            - { t: "Cấp / mạn" }
          cc:
            - { t: "Cách khởi phát, tiền căn" }
      - name: "Lặp lại"
        cells:
          nhom:
            - { t: "Tái phát / tái nhiễm" }
          cc:
            - { t: "So sánh chủng vi khuẩn với lần trước" }
```

### Bảng 2. Phân thể và tiêu chuẩn chẩn đoán

```matrix
title: "Bảng 2. Phân thể NKĐTN"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
tabs:
  - label: "Vị trí"
    sub: "quyết định mức độ khẩn"
    default: true
    layout: { head: 110, min: 820 }
    caption: "Thể có triệu chứng: ít nhất 2 trong 3 thành phần. Ngưỡng cấy tính bằng khúm vi khuẩn/mL, mẫu giữa dòng, chưa dùng kháng sinh."
    columns:
      - { id: nd, label: "Viêm niệu đạo cấp", dot: blue }
      - { id: bq, label: "Viêm bàng quang cấp", dot: blue }
      - { id: dbt, label: "Viêm đài bể thận cấp", dot: red, highlight: true }
      - { id: ttl, label: "Viêm tuyến tiền liệt cấp", dot: red }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          nd:
            - { k: LS, t: "Hội chứng niệu đạo cấp" }
            - { k: LS, t: "Tiểu đục đầu dòng" }
          bq:
            - { k: LS, t: "Hội chứng niệu đạo cấp kèm đau hạ vị" }
            - { k: LS, t: "Tiểu máu cuối dòng, tiểu đục" }
          dbt:
            - { k: LS, t: "Đột ngột sốt 39–40°C, lạnh run" }
            - { k: LS, t: "Đau góc sườn lưng, lan theo niệu quản đến bẹn đùi" }
          ttl:
            - { k: LS, t: "Đột ngột sốt cao, lạnh run" }
            - { k: LS, t: "Đau thắt lưng thấp, tức gần hậu môn, hội chứng niệu đạo cấp" }
      - name: "Dấu hiệu cảnh báo"
        group: "Định hướng lâm sàng"
        cells:
          nd: "chưa nêu"
          bq:
            - { k: LS, t: "Có sốt hoặc đau hông lưng: tìm nhiễm khuẩn đường tiểu trên" }
          dbt:
            - { k: LS, t: "Không đáp ứng sau 72 giờ: tìm biến chứng" }
            - { k: LS, t: "Rối loạn tri giác, thở nhanh, tụt huyết áp" }
          ttl:
            - { k: LS, t: "Dấu hiệu nhiễm khuẩn huyết" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          nd:
            - { k: LS, t: "Herpes simplex: loét gần lỗ niệu đạo" }
          bq:
            - { k: LS, t: "Thường không sốt, không đau hông lưng" }
          dbt:
            - { k: LS, t: "Đau hố thắt lưng khi khám" }
            - { k: LS, t: "Hội chứng niệu đạo cấp có thể đi trước vài ngày" }
          ttl:
            - { k: LS, t: "Thăm trực tràng: tuyến to, nóng, rất đau" }
            - { k: LS, t: "Có thể chỉ sốt, không triệu chứng đường tiểu" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          nd:
            - { k: CLS, t: "Tổng phân tích nước tiểu" }
            - { k: CLS, t: "Xét nghiệm tác nhân lây qua đường tình dục*" }
          bq:
            - { k: CLS, t: "Tổng phân tích nước tiểu" }
          dbt:
            - { k: CLS, t: "Tổng phân tích nước tiểu, cấy nước tiểu, cấy máu" }
            - { k: CLS, t: "Công thức máu, creatinin" }
          ttl:
            - { k: CLS, t: "Tổng phân tích nước tiểu, cấy nước tiểu" }
            - { k: CLS, t: "Công thức máu, cấy máu nếu sốt" }
      - name: "Ngưỡng cấy"
        group: "Chẩn đoán xác định"
        cells:
          nd: "chưa nêu"
          bq:
            - { k: CLS, t: "Nữ, không phức tạp: từ 10³" }
            - { k: CLS, t: "Nam có triệu chứng: từ 10³" }
          dbt:
            - { k: CLS, t: "Nữ, không phức tạp: từ 10⁴" }
            - { k: CLS, t: "Nam có triệu chứng: từ 10³" }
          ttl:
            - { k: CLS, t: "Nam có triệu chứng: từ 10³" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          nd:
            - { t: "Chlamydia trachomatis, Neisseria gonorrhoeae, Herpes simplex" }
            - { t: "[bổ sung từ Bệnh học]" }
          bq:
            - { t: "E. coli 75–90%, S. saprophyticus 5–15% (số liệu Mỹ, thể không phức tạp)" }
            - { t: "[bổ sung từ Bệnh học]" }
          dbt:
            - { t: "E. coli ưu thế, phổ tương tự viêm bàng quang" }
            - { t: "[bổ sung từ Bệnh học]" }
          ttl:
            - { t: "Vi khuẩn" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          nd:
            - { t: "Viêm âm đạo có triệu chứng tương tự" }
          bq:
            - { t: "Viêm âm đạo, viêm niệu đạo" }
            - { t: "Nitrite âm tính không loại trừ" }
          dbt:
            - { t: "Người già, đái tháo đường, nghiện rượu, suy dinh dưỡng, ghép thận: không điển hình, diễn tiến nặng" }
            - { t: "Đã dùng kháng sinh hoặc tắc nghẽn hoàn toàn: cấy có thể âm tính*" }
          ttl:
            - { t: "Chỉ sốt đơn độc nên dễ bỏ sót" }
  - label: "Phức tạp"
    sub: "quyết định cấy và hình ảnh học"
    layout: { head: 110, min: 560 }
    caption: "Cả hai thể: ít nhất 2 trong 3 thành phần. Hầu hết NKĐTN ở nam giới được xem là phức tạp."
    columns:
      - { id: dg, label: "Đơn giản", dot: blue }
      - { id: pt, label: "Phức tạp", dot: amber, highlight: true }
    rows:
      - name: "Đặc điểm phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          dg:
            - { k: LS, t: "Viêm niệu đạo, bàng quang cấp ở phụ nữ" }
            - { k: LS, t: "Không có yếu tố phức tạp nào" }
          pt:
            - { k: LS, t: "Cơ địa (ít nhất 1): thai, cao tuổi có bệnh phối hợp, đái tháo đường, ức chế miễn dịch, suy thận, ghép thận" }
            - { k: LS, t: "Đường niệu (ít nhất 1): tắc nghẽn, bất thường giải phẫu, rối loạn chức năng bàng quang, ngoại vật, thủ thuật gần đây" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          dg:
            - { k: CLS, t: "Nitrite hoặc leukocyte esterase dương đủ xác định viêm bàng quang khi xác suất tiền nghiệm cao" }
            - { k: CLS, t: "Lần đầu: có thể không cần cấy" }
          pt:
            - { k: CLS, t: "Cấy nước tiểu trước kháng sinh" }
            - { k: CLS, t: "Hình ảnh học đường niệu" }
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          dg:
            - { t: "E. coli, S. saprophyticus" }
            - { t: "[bổ sung từ Bệnh học]" }
          pt:
            - { t: "E. coli vẫn đứng đầu; Klebsiella, Proteus, Pseudomonas, Enterococcus, S. aureus, nấm" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          dg:
            - { t: "Hội chứng niệu đạo cấp không do NKĐTN" }
          pt:
            - { t: "Triệu chứng nghèo nàn: đái tháo đường, thông tiểu, người già" }
            - { t: "Có thể nhiễm nhiều hơn 1 loại vi khuẩn, nhất là khi có thông tiểu" }
  - label: "Triệu chứng"
    sub: "tiểu vi khuẩn không triệu chứng"
    layout: { head: 110, min: 560 }
    columns:
      - { id: co, label: "Có triệu chứng", dot: amber }
      - { id: ko, label: "Không triệu chứng", dot: blue, highlight: true }
    rows:
      - name: "Đặc điểm phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          co:
            - { k: LS, t: "Triệu chứng đường tiểu và/hoặc sốt, đau hông lưng" }
          ko:
            - { k: LS, t: "Không triệu chứng khu trú hay toàn thân" }
            - { k: LS, t: "Thường gặp: thai phụ, người già, đái tháo đường, thông tiểu lưu, sỏi thận" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          co:
            - { k: CLS, t: "Tổng phân tích nước tiểu, cấy khi có chỉ định" }
          ko:
            - { k: CLS, t: "Cấy nước tiểu; tầm soát bắt buộc ở thai phụ" }
      - name: "Tiêu chuẩn chẩn đoán"
        group: "Chẩn đoán xác định"
        cells:
          co:
            - { t: "Ít nhất 2 trong 3 thành phần" }
            - { k: CLS, t: "Ngưỡng cấy 10²–10⁴ tùy thể và cách lấy mẫu" }
          ko:
            - { k: CLS, t: "Nữ: 2 mẫu liên tiếp cách 24 giờ, cùng vi khuẩn, mỗi mẫu từ 10⁵ (Bài 14, 15)" }
            - { k: CLS, t: "Nam: 1 mẫu từ 10⁵ (Bài 14)" }
            - { k: CLS, t: "Thông tiểu lưu: từ 10⁵" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          co:
            - { t: "Hội chứng niệu đạo cấp không do NKĐTN" }
          ko:
            - { t: "Mẫu bị dây nhiễm cho dương tính giả" }
            - { t: "Thai phụ: tổng phân tích nước tiểu âm tính không loại trừ" }
  - label: "Thể mạn"
    sub: "đài bể thận, tuyến tiền liệt"
    layout: { head: 110, min: 560 }
    caption: "Giáo trình chưa nêu ngưỡng cấy và tác nhân riêng cho hai thể này. [bổ sung từ Bệnh học]"
    columns:
      - { id: dbtm, label: "Viêm đài bể thận mạn", dot: amber }
      - { id: ttlm, label: "Viêm tuyến tiền liệt mạn", dot: blue }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          dbtm:
            - { k: LS, t: "Gầy mòn, da sạm" }
            - { k: LS, t: "Tiểu nhiều, tiểu đêm" }
          ttlm:
            - { k: LS, t: "NKĐTN tái phát thường xuyên" }
            - { k: LS, t: "Đau gần hậu môn, tiểu đêm" }
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          dbtm:
            - { k: LS, t: "Tiến triển đến suy thận mạn" }
          ttlm:
            - { k: LS, t: "Thường không sốt; khám tuyến không đặc hiệu" }
            - { k: LS, t: "Hay kèm xơ hóa, hẹp niệu đạo" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          dbtm:
            - { k: CLS, t: "Chức năng thận" }
            - { k: CLS, t: "Hình ảnh sẹo vỏ thận, thận teo (Bài 18)" }
          ttlm:
            - { k: CLS, t: "Cấy nước tiểu qua nghiệm pháp xoa tuyến tiền liệt" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          dbtm:
            - { t: "Khó phân biệt với bệnh thận kẽ mạn không do nhiễm khuẩn (lạm dụng giảm đau, tăng acid uric)" }
          ttlm:
            - { t: "Dễ bị xem là viêm bàng quang tái đi tái lại*" }
  - label: "Lặp lại"
    sub: "tái phát và tái nhiễm"
    layout: { head: 110, min: 560 }
    columns:
      - { id: tp, label: "Tái phát (relapse)", dot: amber, highlight: true }
      - { id: tn, label: "Tái nhiễm (reinfection)", dot: blue }
    rows:
      - name: "Đặc điểm phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          tp:
            - { t: "Vi khuẩn cũ vẫn tồn tại dù đã điều trị" }
            - { k: LS, t: "Lặp lại trong vòng 2 tuần thường là tái phát" }
          tn:
            - { t: "Vi khuẩn xâm nhập lại, thường từ quần thể quanh niệu đạo" }
      - name: "Tiêu chuẩn chẩn đoán"
        group: "Chẩn đoán xác định"
        cells:
          tp:
            - { k: CLS, t: "Cấy ra cùng chủng với lần trước" }
          tn:
            - { k: CLS, t: "Điển hình là chủng khác" }
            - { k: CLS, t: "Cùng chủng vẫn có thể là tái nhiễm" }
      - name: "Bệnh nguyên, yếu tố thuận lợi"
        group: "Bệnh nguyên và phân biệt"
        cells:
          tp:
            - { t: "Đề kháng kháng sinh" }
            - { t: "Ổ tồn lưu như sỏi, viêm tuyến tiền liệt mạn*" }
          tn:
            - { t: "Quan hệ tình dục thường xuyên, bạn tình mới, thuốc diệt tinh trùng" }
            - { t: "Mãn kinh: sa bàng quang, tiểu không kiểm soát, nước tiểu tồn lưu" }
```

### Bảng 3. Chẩn đoán phân biệt

```matrix
title: "3.1. Viêm đài bể thận cấp và viêm bàng quang cấp"
note: "Hội chứng niệu đạo cấp gặp ở cả hai, không dùng để phân biệt. Dấu * là ý cần kiểm chứng."
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: a, label: "Viêm đài bể thận cấp", dot: red }
  - { id: b, label: "Viêm bàng quang cấp", dot: blue }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      a:
        - { k: LS, t: "Sốt kèm đau góc sườn lưng" }
        - { k: CLS, t: "Tiểu bạch cầu và cấy đạt ngưỡng (nữ từ 10⁴, nam từ 10³)" }
      b:
        - { k: LS, t: "Hội chứng niệu đạo cấp" }
        - { k: CLS, t: "Tiểu bạch cầu và cấy từ 10³" }
  - name: "Đặc điểm gợi ý"
    cells:
      a:
        - { k: LS, t: "Sốt 39–40°C, lạnh run, đau lan xuống bẹn đùi" }
        - { k: CLS, t: "Bạch cầu máu tăng, ưu thế đa nhân trung tính" }
        - { k: CLS, t: "Trụ bạch cầu*" }
      b:
        - { k: LS, t: "Đau hạ vị, tiểu máu cuối dòng" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      a:
        - { t: "Không có dấu hiệu loại trừ tuyệt đối; người già, đái tháo đường, ghép thận có thể không điển hình" }
      b:
        - { k: LS, t: "Có sốt, đau hông lưng hoặc hội chứng viêm thì không còn phù hợp viêm bàng quang đơn thuần" }
```

```matrix
title: "3.2. Viêm bàng quang cấp và viêm niệu đạo, âm đạo"
note: "Quan hệ tình dục là yếu tố thuận lợi của cả hai, không dùng để phân biệt. Dấu * là ý cần kiểm chứng."
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: a, label: "Viêm bàng quang cấp", dot: blue }
  - { id: b, label: "Viêm niệu đạo, âm đạo", dot: amber }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      a:
        - { k: CLS, t: "Cấy nước tiểu giữa dòng từ 10³" }
      b:
        - { k: CLS, t: "Tìm được tác nhân trong dịch niệu đạo, âm đạo (nhuộm, cấy, PCR)*" }
  - name: "Đặc điểm gợi ý"
    cells:
      a:
        - { k: LS, t: "Đau trên xương mu, tiểu máu cuối dòng" }
      b:
        - { k: LS, t: "Tiểu đục đầu dòng, loét gần lỗ niệu đạo" }
        - { k: LS, t: "Huyết trắng âm đạo" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      a:
        - { t: "Huyết trắng làm giảm khả năng nhưng không loại trừ" }
      b: "chưa nêu"
```

```matrix
title: "3.3. NKĐTN do vi khuẩn thường và lao đường niệu"
note: "Dấu * là ý cần kiểm chứng."
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: a, label: "Vi khuẩn thường", dot: blue }
  - { id: b, label: "Lao đường niệu", dot: amber }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      a:
        - { k: CLS, t: "Cấy thường đạt ngưỡng" }
      b:
        - { k: CLS, t: "Soi Ziehl-Neelsen, cấy Loewenstein hoặc PCR lao nước tiểu dương tính" }
  - name: "Đặc điểm gợi ý"
    cells:
      a:
        - { k: LS, t: "Khởi phát cấp" }
        - { k: CLS, t: "Nitrite dương tính" }
      b:
        - { k: CLS, t: "Tiểu bạch cầu vô khuẩn" }
        - { k: LS, t: "Gầy sút, gia đình có người mắc lao, tổn thương mào tinh (TCVĐ)" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      a:
        - { k: CLS, t: "Cấy âm khi chưa dùng kháng sinh: tìm nguyên nhân khác*" }
      b:
        - { k: CLS, t: "Một mẫu soi âm không loại trừ*" }
```

```matrix
title: "3.4. Viêm đài bể thận cấp và viêm ống thận mô kẽ cấp do thuốc"
note: "Sốt, đau hông lưng, tiểu bạch cầu, trụ bạch cầu có thể gặp ở cả hai. Dấu * là ý cần kiểm chứng."
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: a, label: "Viêm đài bể thận cấp", dot: red }
  - { id: b, label: "Viêm ống thận mô kẽ cấp", dot: amber }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      a:
        - { k: CLS, t: "Cấy nước tiểu hoặc cấy máu dương, phù hợp lâm sàng" }
      b:
        - { k: CLS, t: "Sinh thiết thận" }
  - name: "Đặc điểm gợi ý"
    cells:
      a:
        - { k: LS, t: "Hội chứng niệu đạo cấp, rung thận dương" }
      b:
        - { k: LS, t: "Dùng kháng sinh, kháng viêm không steroid, ức chế bơm proton; phát ban, đau khớp" }
        - { k: CLS, t: "Tăng bạch cầu ái toan máu, niệu; cấy vô khuẩn" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      a:
        - { k: CLS, t: "Cấy âm khi chưa dùng kháng sinh làm giảm nhiều khả năng*" }
      b:
        - { t: "Thiếu tam chứng sốt, phát ban, tăng ái toan không loại trừ (chỉ khoảng 30% có đủ)" }
```

### Bảng 4. Trình tự chẩn đoán và kết luận

```matrix
title: "Bảng 4. Trình tự chẩn đoán NKĐTN"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
layout: { head: 120, min: 720 }
note: "Mẫu câu: NKĐTN [trên/dưới] [cấp/mạn], [đơn giản/phức tạp], [lần đầu/tái phát/tái nhiễm], thể [...], nghĩ do [tác nhân], biến chứng [...], yếu tố thuận lợi [...], trên nền [bệnh đồng mắc]. Dấu * là ý cần kiểm chứng."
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
            - { k: LS, t: "Hỏi và khám" }
            - { k: CLS, t: "Tổng phân tích nước tiểu, cấy" }
          cc:
            - { t: "Ít nhất 2 trong 3; thể không triệu chứng dùng tiêu chuẩn cấy riêng" }
          ghi:
            - { t: "NKĐTN hoặc tiểu vi khuẩn không triệu chứng" }
      - name: "2. Diễn tiến"
        cells:
          pt:
            - { k: LS, t: "Khởi phát, tiền căn NKĐTN, kết quả cấy cũ" }
          cc:
            - { t: "Cùng hay khác chủng, khoảng cách giữa hai đợt" }
          ghi:
            - { t: "Cấp/mạn; tái phát/tái nhiễm" }
      - name: "3. Phân thể"
        cells:
          pt:
            - { k: LS, t: "Sốt, đau hông lưng, thăm trực tràng, giới, cơ địa" }
          cc:
            - { t: "Vị trí và yếu tố phức tạp" }
          ghi:
            - { t: "Thể theo vị trí; đơn giản hay phức tạp" }
      - name: "4. Mức độ, biến chứng"
        cells:
          pt:
            - { k: LS, t: "Sinh hiệu, tri giác, đáp ứng sau 72 giờ" }
            - { k: CLS, t: "Cấy máu, creatinin, siêu âm, CT" }
          cc:
            - { t: "Nhiễm khuẩn huyết, áp-xe, hoại tử gai thận, nhiễm khuẩn sinh hơi" }
          ghi:
            - { t: "Biến chứng cụ thể" }
      - name: "5. Bệnh nguyên"
        cells:
          pt:
            - { k: CLS, t: "Cấy và kháng sinh đồ" }
          cc:
            - { t: "Chủng phân lập, số lượng, cách lấy mẫu" }
          ghi:
            - { t: "Tác nhân, kiểu đề kháng" }
      - name: "6. Yếu tố thúc đẩy"
        cells:
          pt:
            - { k: LS, t: "Quan hệ tình dục, thuốc diệt tinh trùng, thủ thuật, thông tiểu" }
            - { k: CLS, t: "Hình ảnh học đường niệu" }
          cc:
            - { t: "Tắc nghẽn, bất thường giải phẫu, tồn lưu nước tiểu" }
          ghi:
            - { t: "Yếu tố thuận lợi cụ thể" }
      - name: "7. Bệnh đồng mắc"
        cells:
          pt:
            - { k: LS, t: "Tiền căn, thuốc đang dùng" }
            - { k: CLS, t: "Đường huyết, chức năng thận" }
          cc:
            - { t: "Đái tháo đường, suy thận, ghép thận, ức chế miễn dịch, thai" }
          ghi:
            - { t: "Bệnh nền, tuổi thai nếu có" }
  - title: "B. Cận lâm sàng theo hướng bệnh nguyên"
    columns:
      - { id: cls, label: "Cận lâm sàng" }
      - { id: kq, label: "Ngưỡng và lưu ý (khúm vi khuẩn/mL)" }
    rows:
      - name: "Lấy nước tiểu giữa dòng"
        group: "Cấy nước tiểu"
        cells:
          cls:
            - { k: CLS, t: "Cấy, kháng sinh đồ; chuyển ngay hoặc giữ ở 4°C" }
          kq:
            - { k: CLS, t: "Không triệu chứng: từ 10⁵" }
            - { k: CLS, t: "Nữ không phức tạp: bàng quang từ 10³, đài bể thận từ 10⁴" }
            - { k: CLS, t: "Nam có triệu chứng: từ 10³" }
      - name: "Qua thông tiểu"
        group: "Cấy nước tiểu"
        cells:
          cls:
            - { k: CLS, t: "Thông lưu ngắn hạn: hút ở cổng lấy mẫu" }
            - { k: CLS, t: "Thông lưu dài hạn: thay thông mới rồi lấy" }
          kq:
            - { k: CLS, t: "Thông không lưu: từ 10²" }
            - { k: CLS, t: "Thông lưu: có triệu chứng từ 10², không triệu chứng từ 10⁵" }
      - name: "Chọc hút trên xương mu, qua da"
        group: "Cấy nước tiểu"
        cells:
          cls:
            - { k: CLS, t: "Mẫu vô trùng" }
          kq:
            - { k: CLS, t: "Mọc vi khuẩn với số lượng bất kỳ" }
      - name: "Bất thường đường niệu"
        group: "Tìm yếu tố và biến chứng"
        cells:
          cls:
            - { k: CLS, t: "Siêu âm, KUB, chụp hệ niệu cản quang, CT scan" }
          kq:
            - { t: "Chỉ định: nam bị lần đầu, phức tạp hoặc nhiễm khuẩn huyết, nghi sỏi/tắc nghẽn" }
            - { t: "Tiểu máu sau NKĐTN, không đáp ứng kháng sinh, tái phát" }
      - name: "Lan toàn thân, chức năng thận"
        group: "Tìm yếu tố và biến chứng"
        cells:
          cls:
            - { k: CLS, t: "Cấy máu, công thức máu, creatinin" }
          kq:
            - { t: "Cấy máu khi sốt, ớn lạnh" }
            - { t: "Creatinin cho mọi người bệnh nhập viện để chỉnh liều" }
      - name: "Lao đường niệu"
        group: "Tác nhân đặc biệt"
        cells:
          cls:
            - { k: CLS, t: "Ziehl-Neelsen, cấy Loewenstein, PCR lao" }
          kq:
            - { t: "Nghĩ đến khi tiểu bạch cầu vô khuẩn" }
      - name: "Tuyến tiền liệt mạn"
        group: "Tác nhân đặc biệt"
        cells:
          cls:
            - { k: CLS, t: "Cấy nước tiểu sau xoa tuyến tiền liệt" }
          kq: "chưa nêu"
```

### Ghi chú

**Nguồn:** Bài 15 (chính, gồm Bảng 15.1), Bài 14, 17, 18 của Tiếp cận chẩn đoán bệnh Nội khoa; Bài 11 TCVĐ cho phần lao niệu.

**Điểm cần đối chiếu trong tài liệu**

- Định nghĩa «đơn giản» chỉ gồm niệu đạo và bàng quang, nhưng Bảng 15.1 có viêm đài bể thận không phức tạp. Mình chấp nhận có thể này.
- Tiểu vi khuẩn không triệu chứng: Bài 15 yêu cầu 2 mẫu và không tách giới, Bài 14 ghi nữ 2 mẫu, nam 1 mẫu. Mình chọn Bài 14.
- Thông tiểu không lưu: phần chữ ghi từ 10³, Bảng 15.1 ghi từ 10². Mình chọn bảng.
- Tiểu bạch cầu: Bài 14 ghi từ 3/QT40 (không ly tâm), Bài 15 ghi trên 5/QT40. Hai bài cùng mốc 10/mm³ nên mình dùng mốc này.
- Đái tháo đường: mục 2.3 ghi nguy cơ tăng 2–3 lần, mục 3.2.10 và câu lượng giá 5 ghi 4 lần.
- Câu lượng giá 3 chọn Staphylococcus coagulase âm cho phụ nữ trẻ sau quan hệ. Theo số liệu mục 2.4, E. coli vẫn thường gặp nhất. Khi thi nên nhớ đáp án của sách.
- Mục 3.3.2 xem Staphylococcus coagulase âm thường là dây nhiễm, nhưng S. saprophyticus thuộc nhóm này và là tác nhân thật.

**Danh mục cần kiểm chứng**

- Bảng 1B: lactate máu; giải áp khẩn khi nhiễm khuẩn trên đường niệu tắc nghẽn.
- Bảng 2, Vị trí: xét nghiệm tác nhân ở viêm niệu đạo; cấy âm tính giả ở viêm đài bể thận.
- Bảng 2, Thể mạn và Lặp lại: các mục có dấu *.
- Bảng 3: trụ bạch cầu; xét nghiệm dịch niệu đạo, âm đạo; các tiêu chuẩn loại trừ có dấu *.
- Ngoài giáo trình*: theo mình biết, hướng dẫn IDSA 2025 đã đổi cách chia. Nhiễm khuẩn khu trú ở bàng quang là không phức tạp (kể cả ở nam), còn viêm đài bể thận, NKĐTN có sốt hoặc liên quan thông tiểu là phức tạp. Mình chưa tra lại; khi thi theo giáo trình.

**Thể không lập cột:** NKĐTN do thông tiểu, ở người đái tháo đường, bàng quang thần kinh, thai phụ, người cao tuổi.

## Ý nghĩa của CLS

```matrix
title: "Bảng 5. Cận lâm sàng theo vai trò trong nhiễm khuẩn đường tiết niệu (NKĐTN)"
note: "Ngưỡng cấy tính bằng khúm vi khuẩn/mL. Dấu * là ý chưa có trong giáo trình, cần kiểm chứng."
filters: [cls]
layout: { head: 100, min: 720 }
sections:
  - title: "1. Tổng phân tích tế bào máu"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Bạch cầu"
        cells:
          y:
            - { cls: pb, t: "Vi khuẩn đã xâm nhập mô chưa? Bạch cầu tăng, ưu thế đa nhân trung tính → ủng hộ viêm đài bể thận hoặc viêm tuyến tiền liệt cấp" }
            - { cls: td, t: "Có đáp ứng điều trị không? Bạch cầu giảm dần theo thời gian → phù hợp đang cải thiện*" }
          thay: "chưa nêu"
  - title: "2. Chức năng thận và điện giải"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Creatinin, ure"
        cells:
          y:
            - { cls: td, t: "Chức năng thận hiện tại? Độ lọc cầu thận giảm → chỉnh liều kháng sinh; làm cho mọi người bệnh nhập viện" }
            - { cls: td, t: "Có tổn thương thận cấp không? Creatinin tăng → tìm tắc nghẽn, hoại tử gai thận" }
          thay: "chưa nêu"
  - title: "3. Hình ảnh học"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Siêu âm bụng"
        cells:
          y:
            - { cls: pb, t: "Có tắc nghẽn không? Sỏi, thận ứ nước, nước tiểu tồn lưu (100–150 mL gợi ý tắc đường ra bàng quang) → xếp loại phức tạp, xử trí tắc nghẽn" }
            - { cls: td, t: "Có biến chứng không? Ổ tụ dịch trong hoặc quanh thận, hơi trong thận hoặc thành bàng quang → áp-xe, nhiễm khuẩn sinh hơi" }
          thay:
            - "CT scan xác định vị trí hơi tốt hơn (Bài 23)"
      - name: "X-quang hệ niệu không sửa soạn (KUB)"
        cells:
          y:
            - { cls: pb, t: "Có sỏi hay hơi không? Bóng cản quang của sỏi, khí vùng đài bể thận → tìm yếu tố tắc nghẽn hoặc thể sinh hơi" }
          thay:
            - "Nghi nhiễm khuẩn sinh hơi: CT scan là phương tiện tốt nhất (Bài 23)"
      - name: "Chụp hệ niệu cản quang"
        cells:
          y:
            - { cls: pb, t: "Có bất thường đường niệu không? Hẹp, ứ nước, bất thường cấu trúc → xác định yếu tố phức tạp" }
          thay: "chưa nêu"
      - name: "Chụp đài bể thận ngược dòng"
        cells:
          y:
            - { cls: cd, t: "Có hoại tử gai thận không? Tổn thương gai thận trên phim → xét khi viêm đài bể thận không đáp ứng, tổn thương thận cấp" }
          thay:
            - "CT scan là phương pháp thường dùng (Bài 23)"
      - name: "CT scan bụng"
        cells:
          y:
            - { cls: cd, t: "Có áp-xe thận, quanh thận không? Ổ tụ dịch và vị trí → xác nhận biến chứng, xét dẫn lưu" }
            - { cls: cd, t: "Có nhiễm khuẩn sinh hơi không? Hơi trong hoặc quanh thận → dẫn lưu, giải quyết tắc nghẽn khẩn" }
            - { cls: cd, t: "Có hoại tử gai thận không? Đỉnh gai không đều, thuốc cản quang tràn vào nhu mô, dấu hình nhẫn → xác nhận, xét giải tắc" }
          thay: "chưa nêu"
  - title: "4. Xét nghiệm"
    columns:
      - { id: y, label: "Ý nghĩa cận lâm sàng" }
      - { id: thay, label: "Giới hạn và thay thế" }
    rows:
      - name: "Tổng phân tích nước tiểu"
        cells:
          y:
            - { cls: cd, t: "Có phải viêm bàng quang không phức tạp? Nitrite hoặc leukocyte esterase dương, xác suất tiền nghiệm cao → đủ xác định" }
            - { cls: pb, t: "Triệu chứng do nguyên nhân khác? Cả hai âm → tìm nguyên nhân khác và cấy nước tiểu" }
          thay:
            - "Nitrite chỉ dương với Enterobacteriaceae, cần đủ lượng; tiểu nhiều lần dễ âm tính"
            - "Ở thai phụ, âm tính không loại trừ vi khuẩn niệu: cần cấy"
      - name: "Soi cặn lắng nước tiểu"
        cells:
          y:
            - { cls: cd, t: "Có tiểu bạch cầu không? Từ 10 bạch cầu/mm³, hoặc từ 3/QT40 mẫu không ly tâm (Bài 14) → đạt một thành phần tiêu chuẩn" }
            - { cls: pb, t: "Tiểu bạch cầu mà cấy âm? Nghĩ lao, bệnh lây qua đường tình dục, viêm thận kẽ, sỏi, đang hoặc mới dùng kháng sinh" }
          thay:
            - "Mẫu hứng trực tiếp có thể bị dây nhiễm"
            - "Máy tự động đếm vi khuẩn kém chính xác hơn đếm hồng cầu, bạch cầu"
      - name: "Cấy nước tiểu, kháng sinh đồ"
        cells:
          y:
            - { cls: cd, t: "Vi khuẩn niệu có đạt ngưỡng không? Đối chiếu cách lấy mẫu, giới, triệu chứng (Bảng 4B) → xác định và định danh tác nhân" }
            - { cls: pb, t: "Tái phát hay tái nhiễm? Cùng chủng lần trước → nghĩ tái phát; khác chủng → tái nhiễm" }
            - { cls: td, t: "Điều trị có hiệu quả không? Tái lại trong 1–2 tuần → cấy lại, nghĩ kháng thuốc, đổi kháng sinh" }
          thay:
            - "Lấy trước kháng sinh; kết quả sau 24 giờ, định danh thêm 24 giờ"
            - "Không chuyển mẫu ngay thì giữ ở 4°C"
            - "Phụ nữ bị lần đầu, không phức tạp: có thể không cần cấy"
            - "Không lấy được giữa dòng: thông tiểu không lưu"
      - name: "Cấy nước tiểu sau xoa tuyến tiền liệt"
        cells:
          y:
            - { cls: cd, t: "Có viêm tuyến tiền liệt mạn không? Vi khuẩn mọc sau nghiệm pháp → xác định nguồn nhiễm ở tuyến tiền liệt" }
          thay:
            - "Viêm tuyến tiền liệt cấp: hạn chế thăm khám tuyến vì nguy cơ nhiễm khuẩn huyết"
      - name: "Cấy máu"
        cells:
          y:
            - { cls: td, t: "Có nhiễm khuẩn huyết không? Cấy dương ở người sốt, ớn lạnh → xác nhận biến chứng, xử trí mức nặng" }
          thay: "chưa nêu"
      - name: "Xét nghiệm tác nhân lây qua đường tình dục"
        cells:
          y:
            - { cls: pb, t: "Viêm niệu đạo hay viêm bàng quang? Tìm thấy Chlamydia, lậu cầu, Herpes simplex → hướng về viêm niệu đạo*" }
          thay: "chưa nêu"
      - name: "Xét nghiệm lao trong nước tiểu"
        cells:
          y:
            - { cls: pb, t: "Tiểu bạch cầu vô khuẩn có do lao hệ niệu không? Soi, cấy chuyên biệt hoặc PCR dương → hướng về lao*" }
          thay: "chưa nêu"
      - name: "Đường huyết"
        cells:
          y:
            - { cls: pb, t: "Có đái tháo đường không? Có → xếp loại phức tạp, chú ý thể sinh hơi và hoại tử gai thận*" }
          thay: "chưa nêu"
      - name: "Thử thai"
        cells:
          y:
            - { cls: pb, t: "Có thai không? Có → xếp loại phức tạp, tầm soát vi khuẩn niệu, tránh fluoroquinolone nếu có thể*" }
          thay: "chưa nêu"
```

### Đính chính bảng trước

- **Lao đường niệu:** mình đã ghi nguồn «TCVĐ», nhưng project không có sách đó. Giáo trình chỉ nêu lao hệ niệu gây tiểu bạch cầu vô khuẩn. Ở Bảng 4B, hãy thêm dấu * cho mục Ziehl-Neelsen, Loewenstein, PCR.
- **Đáp án lượng giá:** giáo trình không in đáp án, nên hãy bỏ các ý «đáp án của sách» ở câu 3 và câu 5.
- **Tài liệu điều trị:** mình nói bạn cần thêm là sai. Project đã có Bài 23 «Tiếp cận điều trị nhiễm trùng tiểu».

Bản thay cho Bảng 3.3:

```matrix
title: "3.3. NKĐTN do vi khuẩn thường và lao đường niệu"
note: "Dấu * là ý cần kiểm chứng."
filters: [display]
columnStyle: box
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
columns:
  - { id: a, label: "Vi khuẩn thường", dot: blue }
  - { id: b, label: "Lao đường niệu", dot: amber }
rows:
  - name: "Tiêu chuẩn khẳng định"
    cells:
      a:
        - { k: CLS, t: "Cấy thường đạt ngưỡng" }
      b:
        - { k: CLS, t: "Tìm được vi khuẩn lao trong nước tiểu (soi, cấy chuyên biệt, PCR)*" }
  - name: "Đặc điểm gợi ý"
    cells:
      a:
        - { k: LS, t: "Khởi phát cấp*" }
        - { k: CLS, t: "Nitrite dương tính" }
      b:
        - { k: CLS, t: "Tiểu bạch cầu vô khuẩn" }
        - { k: LS, t: "Gầy sút, tiền căn mắc hoặc tiếp xúc lao*" }
  - name: "Tiêu chuẩn loại trừ"
    cells:
      a:
        - { k: CLS, t: "Cấy âm khi chưa dùng kháng sinh: tìm nguyên nhân khác*" }
      b: "chưa nêu"
```

### Ghi chú

- **Nguồn:** Bài 14, 15, 17 (Tiếp cận chẩn đoán) và Bài 23 (Tiếp cận điều trị).
- **Cần đối chiếu:** với hoại tử gai thận, Bài 15 nêu siêu âm và chụp ngược dòng, còn Bài 23 nêu CT scan.
- **Cần đối chiếu:** ở viêm bàng quang không phức tạp, Bài 15 ghi *E. coli* 75–90% và *S. saprophyticus* 5–15%, Bài 23 ghi 70–95% và 5–20%.
- **Cần kiểm chứng:** các mục có dấu * ở hàng bạch cầu, tác nhân lây qua đường tình dục, lao, đường huyết và thử thai.

## Nhận bệnh và theo dõi

Mình sẽ đọc kỹ toàn bộ Bài 23 trước, rồi lập phần nhận bệnh và theo dõi.

## Phần 2. Nhận bệnh và theo dõi nhiễm khuẩn đường tiết niệu

### A. Rà soát chẩn đoán chuyển đến

Ghi lại giờ khởi phát, giờ dùng liều kháng sinh đầu và đã cấy trước hay sau liều đó.

1. Có đúng là nhiễm khuẩn đường tiết niệu không? → Bảng 1A
2. Hiện có đe dọa tính mạng không? → Bảng 1B
3. Thể nào, đơn giản hay phức tạp, có triệu chứng không? → Bảng 2
4. Mức độ và biến chứng hiện tại? → Bảng 1B, Bảng 4
5. Tác nhân gì, mẫu lấy cách nào, đạt ngưỡng không? → Bảng 4B, Bảng 5
6. Còn chẩn đoán nào chưa loại? → Bảng 3
7. Có thai, đái tháo đường, suy thận, ức chế miễn dịch, sỏi hay thông tiểu không? → Bảng 4

### B. Bảng 1: Rà soát bất thường khi nhận bệnh

```matrix
title: "Bảng 1. Đánh giá tình trạng hiện tại"
note: "So sánh lúc khởi phát, trước điều trị, trong điều trị và lúc nhận. Chỉ có một kết quả thì chưa đánh giá được xu hướng. Dấu * là ý cần kiểm chứng."
layout: { head: 92, min: 640 }
sections:
  - title: "Lâm sàng"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bt, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Sinh hiệu, nước tiểu"
        cells:
          do:
            - "Sốt giảm dần rồi hết"
            - "Mạch, huyết áp ổn định dần, lượng nước tiểu cải thiện*"
          bt:
            - "Tụt huyết áp, thở nhanh, rối loạn tri giác: cấy máu, hội chẩn hồi sức khẩn*"
            - "Thiểu niệu, vô niệu: kiểm tra thông tiểu, siêu âm, hội chẩn tiết niệu khẩn*"
            - "Còn sốt sau 72 giờ kháng sinh thích hợp: tìm áp-xe, tắc nghẽn"
          nghi:
            - "Bệnh: nhiễm khuẩn huyết, áp-xe, hoại tử gai thận, tắc nghẽn"
            - "Điều trị: kháng sinh không phù hợp, sốt do thuốc*"
      - name: "Triệu chứng chính"
        cells:
          do:
            - "Tiểu gắt, lắt nhắt, gấp giảm dần"
            - "Đau hông lưng, hạ vị giảm dần"
          bt:
            - "Cơn đau quặn thận mới: siêu âm hoặc CT, hội chẩn tiết niệu khẩn*"
            - "Triệu chứng còn nguyên hoặc trở lại trong 1–2 tuần"
          nghi:
            - "Bệnh: sỏi, gai thận hoại tử rơi xuống niệu quản, ổ nhiễm ở tuyến tiền liệt"
            - "Điều trị: kháng thuốc, thời gian điều trị chưa đủ"
      - name: "Dấu khám"
        cells:
          do:
            - "Rung thận, ấn hạ vị bớt đau*"
          bt:
            - "Đề kháng góc sườn lưng, khối vùng hông: CT khẩn*"
            - "Cầu bàng quang: giải quyết bí tiểu ngay*"
            - "Tuyến tiền liệt sưng đau: không xoa, cấy máu"
          nghi:
            - "Bệnh: áp-xe, thận sinh hơi, phì đại hoặc viêm tuyến tiền liệt"
            - "Điều trị: thông tiểu bị tắc"
      - name: "Ống thông, dẫn lưu"
        cells:
          do:
            - "Dẫn lưu thông, nước tiểu trong dần*"
          bt:
            - "Tắc thông, tiểu đục, tiểu máu, sốt đơn độc: kiểm tra, thay thông, lấy mẫu qua thông mới"
          nghi:
            - "Điều trị: nhiễm khuẩn liên quan thông tiểu, vi khuẩn đa kháng trên màng sinh học"
      - name: "Hô hấp, cơ quan khác"
        cells:
          do:
            - "Tỉnh táo, ăn uống được, hết nôn*"
          bt:
            - "Thai phụ có cơn co tử cung, ra dịch: hội chẩn sản khẩn*"
            - "Mất nước, nhiễm toan ceton: xử trí ngay"
            - "Phát ban, nôn, tiêu chảy mới"
          nghi:
            - "Bệnh: nhiễm khuẩn huyết, thận sinh hơi ở người đái tháo đường"
            - "Điều trị: dị ứng thuốc, nôn do phenazopyridine, tiêu chảy do kháng sinh*"
  - title: "Tổng phân tích tế bào máu"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bt, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Bạch cầu"
        cells:
          do:
            - "Giảm dần so với trước điều trị*"
          bt:
            - "Không giảm hoặc tăng lại*"
          nghi:
            - "Bệnh: áp-xe, tắc nghẽn"
            - "Điều trị: kháng sinh không nhạy"
  - title: "Chức năng thận và điện giải"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bt, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Creatinin, ure"
        cells:
          do:
            - "Giảm dần về mức nền*"
          bt:
            - "Tăng so với trước: tìm tắc nghẽn ngay, chỉnh liều thuốc"
          nghi:
            - "Bệnh: tắc nghẽn, hoại tử gai thận, nhiễm khuẩn huyết"
            - "Điều trị: viêm thận kẽ do kháng sinh, độc thận do aminoglycosid hoặc vancomycin*"
  - title: "Hình ảnh học"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bt, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Siêu âm, CT scan"
        cells:
          do:
            - "Bớt ứ nước sau giải tắc, ổ tụ dịch nhỏ dần*"
          bt:
            - "Hơi trong hoặc quanh thận: hội chẩn tiết niệu khẩn"
            - "Ổ tụ dịch mới hoặc lớn hơn, ứ nước còn hoặc tăng"
          nghi:
            - "Bệnh: nhiễm khuẩn sinh hơi, áp-xe, sỏi, gai thận hoại tử"
            - "Điều trị: dẫn lưu hoặc stent không thông*"
  - title: "Xét nghiệm"
    columns:
      - { id: do, label: "Đang đỡ", dot: green }
      - { id: bt, label: "Bất thường cần bắt", dot: red }
      - { id: nghi, label: "Nghĩ đến" }
    rows:
      - name: "Tổng phân tích, cặn lắng"
        cells:
          do:
            - "Bạch cầu niệu giảm dần, nitrite âm trở lại*"
          bt:
            - "Tiểu bạch cầu kéo dài"
          nghi:
            - "Bệnh: ổ nhiễm còn, sỏi, lao, viêm thận kẽ"
            - "Điều trị: kháng sinh không nhạy"
      - name: "Cấy nước tiểu"
        cells:
          do:
            - "Từ dương tính chuyển sang âm tính"
          bt:
            - "Còn mọc cùng chủng"
            - "Mọc chủng khác hoặc nấm"
          nghi:
            - "Bệnh: ổ tồn lưu, tái nhiễm"
            - "Điều trị: đề kháng, bội nhiễm qua thông tiểu"
      - name: "Cấy máu"
        cells:
          do:
            - "Cấy lại âm tính*"
          bt:
            - "Cấy dương: đánh giá nhiễm khuẩn huyết ngay"
          nghi:
            - "Bệnh: nhiễm khuẩn huyết, áp-xe, nhiễm khuẩn sinh hơi"
      - name: "Đường huyết"
        cells:
          do:
            - "Dần ổn định*"
          bt:
            - "Tăng cao khó kiểm soát, có ceton: xử trí ngay*"
          nghi:
            - "Bệnh: nhiễm khuẩn chưa kiểm soát*"
            - "Điều trị: thuốc hạ đường huyết chưa phù hợp*"
```

### C. Bảng 2: Không đỡ và rà phác đồ

```matrix
title: "Bảng 2. Không đỡ và rà phác đồ"
note: "Liều xem Bảng 23.5–23.7 (Bài 23). Theo dõi bằng gì xem vai trò theo dõi ở Bảng 5. Dấu * là ý cần kiểm chứng."
layout: { head: 92, min: 640 }
sections:
  - title: "1. Vì sao không đỡ"
    columns:
      - { id: goi, label: "Gợi ý" }
      - { id: viec, label: "Việc cần làm" }
    rows:
      - name: "Sai chẩn đoán"
        cells:
          goi:
            - "Cấy âm, tiểu bạch cầu vô khuẩn, huyết trắng"
            - "Đau không kèm bằng chứng nhiễm khuẩn đường tiểu"
          viec:
            - "Xét lao, bệnh lây qua đường tình dục, viêm thận kẽ (Bảng 3)"
            - "Xét viêm túi mật, cơn đau quặn thận, viêm vùng chậu"
      - name: "Nguyên nhân chưa giải quyết"
        cells:
          goi:
            - "Sỏi, ứ nước, thông tiểu còn lưu, bất thường đường niệu"
          viec:
            - "Hình ảnh học, hội chẩn tiết niệu"
      - name: "Biến chứng mới"
        cells:
          goi:
            - "Còn sốt sau 72 giờ, creatinin tăng, huyết động xấu đi"
          viec:
            - "CT scan, cấy máu, cấy lại nước tiểu"
      - name: "Điều trị chưa đủ"
        cells:
          goi:
            - "Thuốc không nhạy hoặc không đạt nồng độ, liều sai, dùng chưa đủ ngày, bỏ thuốc"
          viec:
            - "Đối chiếu kháng sinh đồ, chức năng thận, việc uống thuốc"
  - title: "2. Rà phác đồ"
    columns:
      - { id: kiem, label: "Cần kiểm" }
      - { id: sua, label: "Phải sửa khi" }
    rows:
      - name: "Kiểm soát nguyên nhân"
        cells:
          kiem:
            - "Tắc nghẽn, ổ mủ, hơi, thông tiểu"
          sua:
            - "Tắc nghẽn kèm nhiễm khuẩn: hội chẩn tiết niệu giải áp khẩn*"
            - "Áp-xe vỏ thận chậm đáp ứng: dẫn lưu"
            - "Thận sinh hơi: kháng sinh phổ rộng tĩnh mạch, dẫn lưu qua da, giải tắc; không đáp ứng: hội chẩn cắt thận"
            - "Gai thận hoại tử gây tắc: nội soi niệu quản đặt stent hoặc lấy gai thận"
      - name: "Thuốc chính"
        sub: "chọn thuốc"
        cells:
          kiem:
            - "Kháng sinh, kết quả cấy và kháng sinh đồ, thai kỳ"
          sua:
            - "Tác nhân không nhạy: đổi theo kháng sinh đồ"
            - "Viêm đài bể thận dùng nitrofurantoin hoặc fosfomycin: thay thuốc khác"
            - "NKĐTN phức tạp dùng moxifloxacin: thay thuốc khác"
            - "Enterobacteriaceae sinh ESBL trong viêm đài bể thận: chuyển carbapenem"
            - "Có Pseudomonas đang dùng ertapenem: thay thuốc"
            - "Gram gợi ý enterococci: ampicillin kèm gentamicin, ampicillin-sulbactam hoặc piperacillin-tazobactam"
            - "Nghi hoặc xác định MRSA: thêm vancomycin"
            - "Thai phụ dùng fluoroquinolone: thay thuốc; TMP-SMX ở tam cá nguyệt 1: ngưng, thay"
      - name: "Thuốc chính"
        sub: "đường dùng, thời gian"
        cells:
          kiem:
            - "Ngày dùng thứ mấy, đường dùng, đáp ứng"
          sua:
            - "Viêm đài bể thận ổn sau 24–48 giờ: chuyển sang uống; còn sốt cao, đau nặng, nôn: tiếp tục tiêm"
            - "Viêm đài bể thận không phức tạp đáp ứng nhanh: có thể 1 tuần; dùng beta-lactam: đủ 14 ngày"
            - "Phức tạp: 7–10 ngày; chậm đáp ứng: kéo dài 10–14 ngày"
            - "Viêm bàng quang tái lại trong 1–2 tuần: cấy và đổi kháng sinh"
            - "Còn cùng tác nhân, còn triệu chứng: đổi kháng sinh khác, dùng 10–14 ngày"
            - "Nam tái phát sớm: fluoroquinolone hoặc TMP-SMX 4–6 tuần theo kháng sinh đồ"
      - name: "Thuốc chính"
        sub: "không triệu chứng"
        cells:
          kiem:
            - "Lý do đang dùng kháng sinh"
          sua:
            - "Thai phụ có vi khuẩn niệu không triệu chứng chưa điều trị: điều trị theo kết quả cấy"
            - "Người đặt thông, không triệu chứng, không có chỉ định khác: ngưng kháng sinh*"
      - name: "Dịch, hỗ trợ cơ quan"
        cells:
          kiem:
            - "Khả năng uống, huyết động, chức năng thận, đường huyết"
          sua:
            - "Không uống được thuốc hoặc nước: nhập viện, chuyển đường tiêm"
            - "Nhiễm khuẩn huyết, triệu chứng đe dọa tính mạng: nhập viện, hồi sức"
            - "Suy giảm chức năng thận: chỉnh liều kháng sinh"
      - name: "Thuốc nền, tương tác"
        cells:
          kiem:
            - "Thuốc hạ đường huyết, ức chế miễn dịch, thuốc độc thận, thuốc kháng acid"
          sua:
            - "Đang dùng ức chế SGLT-2: tạm ngưng, đổi thuốc kiểm soát đường huyết*"
            - "Uống fluoroquinolone cùng thuốc chứa magnesi, nhôm: tách giờ uống*"
            - "Tái phát kèm dùng thuốc diệt tinh trùng: ngưng thuốc này"
      - name: "Thủ thuật đã làm, còn chờ"
        cells:
          kiem:
            - "Thông tiểu, dẫn lưu, stent, hình ảnh học chưa làm"
          sua:
            - "Thông lưu dài hạn có nhiễm khuẩn: thay thông mới rồi cấy"
            - "Hết chỉ định lưu thông: rút*"
      - name: "Mốc, người quyết định"
        cells:
          kiem:
            - "Mốc 24–48 giờ, 72 giờ, ngày ngưng thuốc"
          sua:
            - "Đến 72 giờ chưa đáp ứng: hội chẩn, làm hình ảnh học"
            - "Chưa ghi ngày ngưng hoặc người theo dõi cấy: ghi rõ khi nhận*"
```

### D. Ngoài bảng

- **Nguồn:** Bài 23 (Tiếp cận điều trị), Bài 14 và 15 (Tiếp cận chẩn đoán).
- **Vancomycin, cần cẩn trọng:** phần chữ Bài 23 nói đa số ca phức tạp nặng nên dùng vancomycin đầu tay, còn chú thích Bảng 23.6 chỉ khuyến cáo khi nghi hoặc xác định MRSA. Mình chọn theo chú thích. Vancomycin không phủ Gram âm, nên không dùng đơn độc theo kinh nghiệm*.
- **Chỗ còn thiếu:** đoạn về thông tiểu trong bản Bài 23 bị bắt đầu giữa câu, có thể do mất trang khi chuyển file. Bạn nên đối chiếu sách giấy.
- **Chưa đủ nguồn:** tương tác thuốc và tiêu chuẩn khỏi bệnh hầu như không được nêu, nên các mục ngoài sách đã đánh dấu *.

