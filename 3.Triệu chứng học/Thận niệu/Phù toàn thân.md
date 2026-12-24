## Nguyên nhân gây phù

```matrix
title: "Phù: bản đồ nguyên nhân"
cellStyle: fill
legend: [a, c, n]
courseLabels: { a: "Cấp (gồm cấp cứu)", c: "Mạn", n: "Chưa rõ" }
note: "Phù toàn thân ngoài 4 nhóm (theo sách): nhiễm trùng huyết, SIRS, interleukin 2 (tăng tính thấm); suy giáp; cường vỏ thượng thận ngoại sinh; thai kỳ; estrogen; thuốc dãn mạch, chẹn kênh calci; phù vô căn; phù miền nhiệt đới."
tabs:
  - label: "Tim"
    sub: "tăng Pc, giữ muối nước"
    default: true
    caption: "Suy tim: giảm đổ đầy động mạch gây hoạt hóa RAA và giao cảm, đồng thời ứ máu tĩnh mạch."
    layout: { min: 640 }
    sections:
      - title: "1. Nguyên nhân tại tim"
        columns:
          - { id: ct, label: "Thiếu máu / cấu trúc" }
          - { id: viem, label: "Viêm / nhiễm / miễn dịch" }
          - { id: tn, label: "Thâm nhiễm / dự trữ / u" }
          - { id: doc, label: "Thuốc / độc chất / xạ" }
        rows:
          - name: "Cơ tim"
            cells:
              ct:
                - { c: n, t: "Bệnh cơ tim giãn nở, phì đại, hạn chế" }
                - { c: n, t: "Bệnh cơ tim loạn nhịp thất phải, chu sản, Takotsubo" }
                - { c: n, t: "Bệnh thần kinh cơ: loạn dưỡng cơ, mất điều hòa Friedreich" }
              viem:
                - { c: n, t: "Viêm cơ tim virus, HIV, Chagas, Lyme" }
                - { c: n, t: "Bệnh tự miễn" }
              tn:
                - { c: n, t: "Amyloid, sarcoidosis, u" }
                - { c: n, t: "Hemochromatosis, Fabry, dự trữ glycogen" }
              doc:
                - { c: n, t: "Anthracycline, trastuzumab, ức chế VEGF" }
                - { c: n, t: "Ức chế điểm kiểm soát miễn dịch, proteasome, RAF + MEK" }
                - { c: n, t: "Rượu, cocain, sắt, đồng" }
          - name: "Mạch vành"
            cells:
              ct:
                - { c: a, t: "Hội chứng vành cấp, NMCT cấp" }
                - { c: c, t: "Hội chứng mạch vành mạn" }
              viem: []
              tn: []
              doc: []
          - name: "Van, vách, bẩm sinh"
            cells:
              ct:
                - { c: n, t: "Bệnh van tim tiên phát, hở van chức năng" }
                - { c: n, t: "Tim bẩm sinh: shunt, Ebstein, Fallot, chuyển vị đại động mạch" }
              viem:
                - { c: n, t: "Bệnh tim hậu thấp" }
              tn: []
              doc: []
          - name: "Màng ngoài tim"
            cells:
              ct:
                - { c: a, t: "Chèn ép tim cấp" }
                - { c: c, t: "Viêm màng ngoài tim co thắt, vôi hóa" }
              viem: "chưa nêu"
              tn:
                - { c: n, t: "Thâm nhiễm" }
              doc: "chưa nêu"
          - name: "Nội mạc cơ tim"
            cells:
              ct: []
              viem:
                - { c: n, t: "Xơ hóa cơ tim / tăng bạch cầu ái toan" }
              tn:
                - { c: n, t: "Carcinoid" }
              doc:
                - { c: n, t: "Xạ trị" }
          - name: "Nhịp"
            cells:
              ct:
                - { c: n, t: "Nhịp nhanh nhĩ, nhịp nhanh thất" }
              viem: []
              tn: []
              doc: []
      - title: "2. Ngoài tim gây suy tim"
        columns:
          - { id: tai, label: "Tăng gánh" }
          - { id: cao, label: "Cung lượng cao" }
          - { id: nt, label: "Nội tiết / dinh dưỡng" }
        rows:
          - name: "Mạch hệ thống, toàn thân"
            cells:
              tai:
                - { c: n, t: "Tăng huyết áp" }
                - { c: a, t: "Tăng huyết áp ác tính" }
              cao:
                - { c: n, t: "Thiếu máu nặng" }
                - { c: n, t: "Rò động tĩnh mạch" }
                - { c: n, t: "Bệnh Paget" }
              nt:
                - { c: n, t: "Nhiễm độc giáp" }
                - { c: n, t: "Beriberi, thiếu selen" }
          - name: "Phổi (suy tim phải)"
            cells:
              tai:
                - { c: a, t: "Thuyên tắc phổi" }
                - { c: c, t: "Tâm phế mạn" }
              cao: []
              nt: []
  - label: "Thận"
    sub: "giữ muối nước, giảm Πp"
    caption: "Suy thận: ứ muối nước nguyên phát tại thận. Hội chứng thận hư: tiểu protein nhiều làm giảm albumin máu, giảm áp lực keo."
    layout: { min: 640 }
    sections:
      - title: "1. Cầu thận"
        columns:
          - { id: np, label: "Nguyên phát" }
          - { id: nhiem, label: "Nhiễm trùng / hệ thống" }
          - { id: khac, label: "Thuốc / u / chuyển hóa" }
        rows:
          - name: "Hội chứng thận hư"
            cells:
              np:
                - { c: a, t: "Sang thương tối thiểu" }
                - { c: c, t: "Xơ chai cầu thận khu trú từng vùng" }
                - { c: c, t: "Bệnh cầu thận màng" }
                - { c: n, t: "Tăng sinh màng, tăng sinh gian mạch" }
                - { c: n, t: "Tơ huyết và dạng miễn dịch, liềm" }
              nhiem:
                - { c: n, t: "Viêm gan B, C, HIV, CMV, EBV, Herpes zoster" }
                - { c: n, t: "Liên cầu, viêm nội tâm mạc, giang mai, lao, phong" }
                - { c: n, t: "Sốt rét, ký sinh trùng khác" }
                - { c: n, t: "Lupus, viêm mạch, viêm khớp dạng thấp, Henoch-Schönlein" }
              khac:
                - { c: n, t: "NSAIDs, muối vàng, penicillamin, lithium, interferon" }
                - { c: n, t: "Ung thư đặc, lymphoma, đa u tủy" }
                - { c: n, t: "Đái tháo đường, amyloidosis, hội chứng Alport" }
                - { c: n, t: "Tiền sản giật, dị ứng, ong đốt, rắn cắn" }
          - name: "Viêm cầu thận"
            cells:
              np:
                - { c: n, t: "Bệnh thận IgA, màng đáy mỏng" }
                - { c: n, t: "Tăng sinh màng, tăng sinh gian mạch" }
                - { c: c, t: "Viêm cầu thận mạn" }
              nhiem:
                - { c: a, t: "Viêm cầu thận cấp hậu nhiễm liên cầu" }
                - { c: n, t: "Viêm nội tâm mạc, virus viêm gan B, C" }
                - { c: n, t: "Lupus, Henoch-Schönlein, Goodpasture" }
                - { c: a, t: "Viêm cầu thận tiến triển nhanh" }
              khac:
                - { c: n, t: "Xạ trị, chủng ngừa" }
      - title: "2. Suy thận và giữ muối do thận"
        columns:
          - { id: viem, label: "Viêm / nhiễm" }
          - { id: mau, label: "Thiếu máu / độc chất / thuốc" }
          - { id: tac, label: "Tắc / u / cấu trúc / chuyển hóa" }
        rows:
          - name: "Ống thận, mô kẽ"
            cells:
              viem:
                - { c: a, t: "Viêm thận kẽ cấp do nhiễm trùng, dị ứng" }
              mau:
                - { c: a, t: "Hoại tử ống thận cấp: thiếu máu, độc chất" }
              tac:
                - { c: c, t: "Bệnh ống thận mô kẽ mạn" }
          - name: "Mạch máu thận"
            cells:
              viem:
                - { c: n, t: "Viêm mạch máu" }
              mau:
                - { c: n, t: "Tăng huyết áp, bệnh vi mạch thận" }
              tac:
                - { c: n, t: "Huyết khối, hẹp động mạch hoặc tĩnh mạch" }
          - name: "Đường niệu"
            cells:
              viem: "chưa nêu"
              mau: []
              tac:
                - { c: n, t: "Tắc nghẽn: sỏi, u, phì đại tuyến tiền liệt" }
          - name: "Toàn bộ thận"
            cells:
              viem: []
              mau:
                - { c: n, t: "Giữ muối: corticoid, NSAIDs, cyclosporine" }
              tac:
                - { c: c, t: "Bệnh thận mạn do đái tháo đường" }
                - { c: n, t: "Bệnh nang thận" }
                - { c: c, t: "Thải ghép mạn" }
  - label: "Gan"
    sub: "tăng áp cửa, giảm Πp"
    caption: "Xơ gan: tắc đường ra tĩnh mạch gan, giảm albumin, dãn mạch ngoại biên gây giữ muối nước. Báng bụng xuất hiện trước, phù toàn thân ở giai đoạn trễ. Chấm mạn ở đây theo xơ gan."
    layout: { min: 600 }
    sections:
      - title: "1. Nhu mô gan (xơ gan)"
        columns:
          - { id: nhiem, label: "Nhiễm trùng" }
          - { id: doc, label: "Rượu / thuốc / miễn dịch" }
          - { id: ch, label: "Chuyển hóa / thâm nhiễm" }
        rows:
          - name: "Tế bào gan"
            cells:
              nhiem:
                - { c: c, t: "Viêm gan B, B ± D, C" }
                - { c: c, t: "Giang mai sơ sinh, sốt rét, sán máng" }
                - { c: c, t: "Brucellosis, lao" }
              doc:
                - { c: c, t: "Rượu" }
                - { c: c, t: "Methotrexate, amiodarone" }
                - { c: c, t: "Viêm gan tự miễn" }
              ch:
                - { c: c, t: "Viêm gan thoái hóa mỡ không do rượu" }
                - { c: c, t: "Ứ sắt, Wilson, thiếu α1-antitrypsin" }
                - { c: c, t: "Glycogenosis IV, galactose máu, tyrosinosis" }
                - { c: c, t: "Sarcoidosis; xơ gan không rõ nguyên nhân" }
      - title: "2. Đường mật, mạch máu, đường ra"
        columns:
          - { id: viem, label: "Ứ mật / viêm" }
          - { id: tac, label: "Tắc / cản máu ra" }
        rows:
          - name: "Đường mật"
            cells:
              viem:
                - { c: c, t: "Xơ gan ứ mật nguyên phát, thứ phát" }
                - { c: c, t: "Viêm đường mật xơ hóa nguyên phát" }
              tac: "chưa nêu"
          - name: "Tĩnh mạch gan"
            cells:
              viem: []
              tac:
                - { c: n, t: "Hội chứng Budd-Chiari, bệnh tắc nghẽn tĩnh mạch" }
          - name: "Tim sau gan"
            cells:
              viem: []
              tac:
                - { c: n, t: "Suy tim phải" }
                - { c: c, t: "Viêm màng ngoài tim co thắt" }
  - label: "Suy dinh dưỡng"
    sub: "giảm Πp"
    caption: "Gồm cả giảm albumin khác (mất protein). Sách phù ghi 'hội chứng kém hấp thu'; các bệnh ruột, tụy cụ thể lấy từ bài Tiêu chảy."
    layout: { min: 600 }
    columns:
      - { id: viem, label: "Viêm / nhiễm" }
      - { id: u, label: "U" }
      - { id: khac, label: "Thiếu hụt / phẫu thuật / khác" }
    rows:
      - name: "Ăn vào, toàn thân"
        cells:
          viem:
            - { c: c, t: "Nhiễm trùng mạn" }
          u:
            - { c: n, t: "Ung thư" }
          khac:
            - { c: c, t: "Thiếu protein nặng kéo dài, ăn uống kém" }
            - { c: n, t: "Beriberi (thiếu B1) làm phù nặng thêm" }
            - { c: a, t: "Phù sau nuôi ăn trở lại" }
      - name: "Ruột"
        cells:
          viem:
            - { c: n, t: "Crohn, bệnh tạo keo" }
            - { c: c, t: "Giardia mạn" }
            - { c: c, t: "Tiêu chảy kéo dài" }
          u:
            - { c: n, t: "Lymphoma ruột" }
          khac:
            - { c: n, t: "Cắt đoạn ruột" }
            - { c: n, t: "Sprue, thiếu disaccharidase" }
            - { c: n, t: "Amyloidosis, giảm gammaglobulin huyết" }
            - { c: n, t: "Bệnh ruột mất protein" }
      - name: "Tụy"
        cells:
          viem: "chưa nêu"
          u: "chưa nêu"
          khac:
            - { c: n, t: "Suy tụy" }
      - name: "Da, đường rò"
        cells:
          viem: []
          u: []
          khac:
            - { c: n, t: "Mất protein do bỏng, rò" }
  - label: "Khu trú"
    sub: "cơ chế tại chỗ"
    caption: "Bẫy: nguyên nhân toàn thân vẫn có thể kèm phù khu trú. Tắc tĩnh mạch hoặc bạch huyết vùng chậu gây phù 2 chân, dễ lầm với phù toàn thân."
    layout: { min: 600 }
    sections:
      - title: "1. Tĩnh mạch và bạch huyết"
        columns:
          - { id: viem, label: "Viêm / nhiễm" }
          - { id: tac, label: "Tắc / chèn ép" }
          - { id: suy, label: "Suy / giảm dẫn lưu" }
        rows:
          - name: "Tĩnh mạch chi"
            cells:
              viem:
                - { c: a, t: "Viêm tắc tĩnh mạch huyết khối" }
              tac:
                - { c: a, t: "Huyết khối: hậu phẫu, ngồi lâu, bất động" }
                - { c: c, t: "Chèn ép: u ác tính, quần áo bó" }
              suy:
                - { c: c, t: "Suy van tĩnh mạch" }
                - { c: c, t: "Mất trương lực: nằm lâu, lười vận động" }
                - { c: a, t: "Thuốc mới dùng: chẹn kênh calci" }
                - { c: n, t: "Thuốc: ức chế men chuyển" }
          - name: "Tĩnh mạch chủ trên"
            cells:
              viem: []
              tac:
                - { c: c, t: "Tắc: phù áo khoác" }
              suy: []
          - name: "Tĩnh mạch chủ dưới, cửa"
            cells:
              viem:
                - { c: c, t: "Sán máng" }
              tac:
                - { c: n, t: "Huyết khối, chèn ép, thai kỳ" }
                - { c: c, t: "Xơ gan, tắc tĩnh mạch cửa" }
              suy: []
          - name: "Bạch huyết"
            cells:
              viem:
                - { c: c, t: "Viêm bạch mạch mạn" }
                - { c: c, t: "Giun chỉ" }
              tac:
                - { c: c, t: "Chèn ép do bệnh ác tính" }
              suy:
                - { c: c, t: "Nạo hạch khi phẫu thuật ung thư" }
                - { c: c, t: "Liệt nửa người (cả tĩnh mạch)" }
      - title: "2. Da, mô mềm, khớp"
        columns:
          - { id: viem, label: "Viêm / nhiễm" }
          - { id: du, label: "Dị ứng / chuyển hóa" }
          - { id: ton, label: "Tổn thương" }
        rows:
          - name: "Da, mô dưới da"
            cells:
              viem:
                - { c: a, t: "Viêm mô tế bào, nhiễm trùng" }
              du:
                - { c: a, t: "Phù mạch, dị ứng" }
              ton:
                - { c: n, t: "Bỏng, chất ăn mòn" }
                - { c: n, t: "Rắn, ong, nhện cắn" }
          - name: "Khớp"
            cells:
              viem: []
              du:
                - { c: n, t: "Gout" }
              ton: []
          - name: "Khoang cơ"
            cells:
              viem: []
              du: []
              ton:
                - { c: a, t: "Chèn ép khoang sau chấn thương" }
```

## Nguyên nhân phù toàn thân

Phù toàn thân xuất phát từ sự mất cân bằng các lực Starling (áp lực thủy tĩnh, áp lực keo, tính thấm mao mạch, lưu thông bạch huyết) . Lâm sàng phân chia thành **4 nhóm nguyên nhân cốt lõi** :

### Nhóm bệnh lý TIM MẠCH (Suy tim toàn bộ / Suy tim phải)

- **Cơ chế sinh lý bệnh:** Tăng áp lực thủy tĩnh mao mạch hệ thống (do ứ máu ngược dòng) combined với giảm thể tích lòng mạch hiệu dụng kích thích hệ RAA và thần kinh giao cảm gây giữ muối và nước ở thận .
- **Đặc điểm lâm sàng:**
  - Phù mềm, ấn lõm, **xuất hiện đầu tiên ở vùng thấp** (cẳng chân, cổ chân), nặng hơn về chiều tối hoặc sau khi đứng lâu .
  - Kèm các triệu chứng của suy tim: Khó thở khi gắng sức, khó thở khi nằm, khó thở kịch phát về đêm, tĩnh mạch cổ nổi (`45°`), phản hồi gan - tĩnh mạch cảnh (+), gan to, tiếng `T₃` Gallop .

### Nhóm bệnh lý THẬN (Hội chứng Thận hư / Viêm cầu thận / Suy thận)

- **Cơ chế sinh lý bệnh:** Giảm áp lực keo huyết tương nghiêm trọng do mất Albumin qua nước tiểu (Hội chứng Thận hư) HOẶC tăng thể tích lòng mạch do giảm độ lọc cầu thận và ứ muối nước nguyên phát tại thận (Viêm cầu thận cấp/mạn, Suy thận) .
- **Đặc điểm lâm sàng:**
  - **Phù trắng, mềm, ấn lõm, rầm rộ**, xuất hiện rõ nhất ở **mi mắt và mặt vào buổi sáng mới ngủ dậy**, sau đó tiến triển ra toàn thân .
  - Kèm các dấu hiệu thận: Nước tiểu có bọt trắng mịn lâu tan (`> 15 - 30 phút` - đạm niệu) , tiểu máu (màu coca/xá xị) , thiểu niệu (`< 400 mL/24h`) , tăng huyết áp .

### Nhóm bệnh lý GAN (Xơ gan mất bù)

- **Cơ chế sinh lý bệnh:** Tăng áp lực thủy tĩnh tại tĩnh mạch cửa kết hợp với giảm áp lực keo do gan suy giảm tổng hợp Albumin + dãn động mạch ngoại biên kích thích RAA giữ muối nước .
- **Đặc điểm lâm sàng:**
  - **Báng bụng (cổ chướng) thường xuất hiện trước**, sau đó mới xuất hiện phù 2 cẳng chân .
  - Đi kèm dấu hiệu **Hội chứng Suy tế bào gan** (sao mạch, lòng bàn tay son, móng Terry, vàng da) và **Hội chứng Tăng áp lực tĩnh mạch cửa** (tuần hoàn bàng hệ cửa - chủ, lách to) .

### Nhóm KHÁC / DINH DƯỠNG & NỘI TIẾT

- **Suy dinh dưỡng / Bệnh ruột mất Protein:** Giảm áp lực keo huyết tương do thiếu cung cấp hoặc thất thoát đạm qua đường tiêu hóa . Phù toàn thân mềm, kèm gầy giuộc, teo cơ, chán ăn .
- **Suy giáp / Phù niêm (Myxedema):** Phù cứng, **KHÔNG ấn lõm** (do lắng đọng mucopolysaccharide ở mô kẽ), kèm sợ lạnh, da khô, tóc dễ gãy, mạch chậm .
- **Do Thuốc:** Tăng tính thấm mao mạch hoặc giữ muối nước do dùng thuốc chẹn kênh canxi (Amlodipine), Corticoid, NSAIDs, Estrogen .

---

## Các Hội Chứng / Vấn Đề Đi Kèm Cần Gộp Với "Phù Toàn Thân" Khi Đặt Vấn Đề

Trong bệnh án Nội khoa, phù toàn thân ít khi đứng đơn độc. Việc gom nhóm phù toàn thân với các triệu chứng/hội chứng đi kèm giúp xác định nguyên nhân và phát hiện biến chứng cấp tính :

### Các Hội chứng Tràn dịch Đa màng (Effusions)

- **Hội chứng 3 giảm màng phổi (Tràn dịch màng phổi):** Rung thanh giảm, gõ đục, rì rào phế nang giảm . _(Tràn dịch dịch thấm do giảm áp lực keo trong HCTH, Xơ gan hoặc tăng áp thủy tĩnh trong Suy tim)_ .
- **Hội chứng Báng bụng (Cổ chướng):** Bụng to bè, gõ đục vùng thấp, dấu vùng đục di chuyển (+), dấu sóng vỗ (+) .
- **Tràn dịch màng ngoài tim / Tam chứng Beck:** Tiếng tim mờ, tĩnh mạch cổ nổi, tụt huyết áp / HA kẹp .

### Các Hội chứng Định vị Cơ quan Nguyên nhân

- **Hội chứng Suy tim toàn bộ / Suy tim phải:** Phù 2 chân + Khó thở khi nằm/gắng sức + Tĩnh mạch cổ nổi + Gan to, đau + Tiếng `T₃` Gallop .
- **Hội chứng Thận hư (HCTH):** Phù toàn thân + Tiểu bọt lâu tan _(CLS: Protein niệu `> 3,5 g/24h`, Albumin máu `< 30 g/L`)_ .
- **Hội chứng Viêm cầu thận cấp (VCTC):** Phù mặt/chi + Tăng huyết áp + Tiểu máu đại thể (màu xá xị) + Thiểu niệu .
- **Hội chứng Suy tế bào gan (STBG):** Phù chân + Báng bụng + Sao mạch + Lòng bàn tay son + Vàng da .
- **Hội chứng Tăng áp lực Tĩnh mạch cửa (TALTMC):** Tuần hoàn bàng hệ cửa - chủ + Lách to + Báng bụng .

### Các Vấn đề / Biến chứng Cấp tính & Toàn thân

- **Hội chứng Suy hô hấp cấp / Phù phổi cấp:** `SpO₂ < 90%` , khó thở dữ dội, thở nhanh `> 30 lần/phút`, khạc bọt hồng, ran ẩm dâng cao 2 phế trường .
- **Cơn Tăng Huyết Áp (Cấp cứu / Khẩn cấp):** Huyết áp `≥ 180/120 mmHg` _(Thường đi kèm tổn thương thận cấp/mạn hoặc Viêm cầu thận)_ .
- **Tổn thương thận cấp (AKI) / Thiểu niệu - Vô niệu:** Thể tích nước tiểu `< 400 mL/24h` (thiểu niệu) hoặc `< 100 mL/24h` (vô niệu) .
- **Hội chứng Suy kiệt / Dinh dưỡng / Cận ung:** BMI `< 18,5 kg/m²`, sụt cân không chủ ý, teo cơ .

---

💡 **Mẫu Đặt Vấn Đề minh họa khi thi:**

> - **Vấn đề 1:** Phù toàn thân mức độ nhiều + Hội chứng 3 giảm màng phổi 2 bên .
> - **Vấn đề 2:** Hội chứng Thận hư (Phù toàn thân + Tiểu bọt lâu tan) .
> - **Vấn đề 3:** Cơn Tăng huyết áp khẩn cấp (`HA = 190/100 mmHg`) .
> - **Vấn đề 4:** Thiểu niệu cấp (`V_nước tiểu = 300 mL/24h`) .
