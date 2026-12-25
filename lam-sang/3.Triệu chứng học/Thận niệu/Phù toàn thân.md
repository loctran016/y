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

## Phân biệt

**Giai đoạn 2** so sánh các nhóm lớn theo khẳng định, đặc điểm và loại trừ, đã bật bộ lọc LS / CLS.

```matrix
title: "Phù: khẳng định, đặc điểm, loại trừ"
cellStyle: fill
filters: [display]
tabs:
  - label: "Toàn thân / khu trú"
    sub: "câu hỏi đầu tiên"
    default: true
    layout: { head: 80, min: 560 }
    columns:
      - { id: tt, label: "Toàn thân", sub: "cấp hoặc mạn", dot: gray }
      - { id: kt, label: "Khu trú", sub: "cấp hoặc mạn", dot: gray }
    rows:
      - name: "Khẳng định"
        cells:
          tt:
            - { k: LS, t: "Phù ở 2 nơi, đối xứng qua cơ hoành và trục dọc cột sống" }
            - { k: CLS, t: "Sách chưa nêu xét nghiệm khẳng định" }
          kt:
            - { k: LS, t: "Không có yếu tố chắc chắn cho nguyên nhân" }
            - { k: CLS, t: "Siêu âm tĩnh mạch: huyết khối (Se 95%, Sp 96%)" }
            - { k: CLS, t: "Siêu âm Duplex: suy tĩnh mạch mạn" }
      - name: "Đặc điểm"
        cells:
          tt:
            - { k: LS, t: "Mặt, tay chân, có thể tràn dịch đa màng" }
            - { k: LS, t: "Tăng cân; tích 3-4 kg dịch mới thấy phù" }
            - { k: CLS, t: "Albumin máu: xét nghiệm đầu tiên để phân nhóm" }
            - { k: CLS, t: "Tổng phân tích nước tiểu" }
          kt:
            - { k: LS, t: "1 chân, 1 hoặc 2 tay: tắc tĩnh mạch, bạch huyết" }
            - { k: LS, t: "Đỏ, nóng, đau, thường ấn không lõm: viêm" }
            - { k: LS, t: "Tăng sắc tố, loét, teo da; giảm khi kê cao chi: suy tĩnh mạch" }
            - { k: LS, t: "Ấn lõm lúc sớm, cứng về sau: tắc bạch huyết" }
            - { k: LS, t: "Tĩnh mạch bàng hệ vùng phù: tắc tĩnh mạch" }
            - { k: CLS, t: "Chụp mạch bạch huyết, MRI" }
      - name: "Loại trừ"
        cells:
          tt:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: LS, t: "Bẫy: béo phì, phù nhẹ mới, dịch ít trong khoang rất khó thấy" }
            - { k: CLS, t: "Sách chưa nêu xét nghiệm loại trừ" }
          kt:
            - { k: LS, t: "Không thấy giãn tĩnh mạch nông vẫn chưa loại trừ tắc tĩnh mạch" }
            - { k: LS, t: "Phù 2 chân vẫn có thể khu trú (tắc vùng chậu)" }
            - { k: CLS, t: "Sách chưa nêu siêu âm âm tính loại trừ được chắc" }
  - label: "4 nhóm toàn thân"
    sub: "tim, thận, gan, SDD"
    caption: "Hàng khẳng định chỉ xác định có bệnh nền, chưa chắc phù do bệnh đó vì có thể phối hợp nhiều cơ chế."
    layout: { head: 80, min: 820 }
    columns:
      - { id: tim, label: "Tim", sub: "cấp hoặc mạn", dot: gray }
      - { id: than, label: "Thận", sub: "cấp hoặc mạn", dot: gray }
      - { id: gan, label: "Gan (xơ gan)", sub: "mạn", dot: amber }
      - { id: sdd, label: "Suy dinh dưỡng", sub: "mạn", dot: amber }
    rows:
      - name: "Khẳng định"
        cells:
          tim:
            - { k: LS, t: "Framingham: 2 tiêu chuẩn chính, hoặc 1 chính + 2 phụ" }
            - { k: LS, t: "Gallop T3 (LR+ 11)" }
            - { k: CLS, t: "Siêu âm tim: bất thường cấu trúc, chức năng kèm hội chứng suy tim" }
            - { k: CLS, t: "Khó thở cấp: BNP > 500 pg/mL (PPV > 90%)" }
          than:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Hội chứng thận hư: đạm niệu ≥ 3,5 g/24 giờ, albumin < 30 g/L" }
            - { k: CLS, t: "Viêm cầu thận: trụ hồng cầu (tiểu máu từ cầu thận)" }
            - { k: CLS, t: "Suy thận cấp: creatinin tăng ≥ 0,3 mg/dL trong 48 giờ hoặc ≥ 1,5 lần trong 7 ngày" }
            - { k: CLS, t: "Bệnh thận mạn: bất thường cấu trúc, chức năng > 3 tháng" }
          gan:
            - { k: LS, t: "Suy tế bào gan + tăng áp cửa (phối hợp cận lâm sàng, hình ảnh)" }
            - { k: CLS, t: "Sinh thiết gan: tiêu chuẩn vàng" }
            - { k: CLS, t: "Fibroscan xơ gan F4 (Se 87%, Sp 91%)" }
          sdd:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: CLS, t: "Sách chưa nêu xét nghiệm khẳng định" }
      - name: "Đặc điểm"
        cells:
          tim:
            - { k: LS, t: "Phù chân, tăng buổi chiều, giảm qua đêm; nằm lâu thì ở vùng cùng cụt" }
            - { k: LS, t: "Mềm, đối xứng, tiến triển từ từ" }
            - { k: LS, t: "Khó thở gắng sức, khi nằm, kịch phát về đêm; tiểu đêm" }
            - { k: LS, t: "Tĩnh mạch cổ nổi, gan to, tim to, ran đáy phổi" }
            - { k: CLS, t: "NT-proBNP tăng" }
            - { k: CLS, t: "X quang: bóng tim to, sung huyết phổi, Kerley B" }
            - { k: CLS, t: "Tăng ure/creatinin, acid uric; hạ natri; men gan tăng" }
          than:
            - { k: LS, t: "Mi mắt, mặt, mô mềm; nặng buổi sáng" }
            - { k: LS, t: "Thận hư: phù nhiều, nhanh, đột ngột, tiểu bọt" }
            - { k: LS, t: "Viêm cầu thận cấp: tiểu máu, tăng huyết áp, tiểu ít" }
            - { k: LS, t: "Suy thận: phù tái diễn, mùi ure, triệu chứng ure huyết cao" }
            - { k: CLS, t: "Albumin niệu, giảm albumin máu" }
            - { k: CLS, t: "Tăng ure, creatinin, kali, phosphat; giảm calci; toan; thiếu máu" }
            - { k: CLS, t: "Suy thận cấp: X quang sung huyết phổi, thường tim không to" }
          gan:
            - { k: LS, t: "Báng bụng trước, phù toàn thân ở giai đoạn trễ" }
            - { k: LS, t: "Phù từ từ, mô lỏng lẻo, nơi thấp" }
            - { k: LS, t: "Vàng da, sao mạch, lòng bàn tay son, vú to" }
            - { k: LS, t: "Tĩnh mạch cổ bình thường hoặc thấp; huyết áp thấp hơn tim, thận" }
            - { k: LS, t: "Tiền căn rượu, bệnh gan" }
            - { k: CLS, t: "Giảm albumin, cholesterol; TQ kéo dài; tăng men gan" }
            - { k: CLS, t: "SAAG ≥ 1,1 g/dL (tăng áp cửa)" }
            - { k: CLS, t: "Hạ kali, kiềm hô hấp, hồng cầu to" }
          sdd:
            - { k: LS, t: "Từ từ, mu bàn tay, bàn chân, mi mắt" }
            - { k: LS, t: "Teo cơ, thiếu máu" }
            - { k: LS, t: "Ăn kém, cắt ruột, ung thư, tiêu chảy kéo dài, kém hấp thu" }
            - { k: CLS, t: "Giảm protein, albumin máu" }
            - { k: CLS, t: "Nước tiểu không có protein" }
            - { k: CLS, t: "Giảm kali và ion khác, thiếu máu" }
      - name: "Loại trừ"
        cells:
          tim:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: LS, t: "Bẫy: suy tim mạn thường không ran; không T3 vẫn chưa loại trừ (LR- 0,88)" }
            - { k: CLS, t: "Không cấp: BNP < 35, NT-proBNP < 125 pg/mL: ít khả năng suy tim" }
            - { k: CLS, t: "Khó thở cấp: BNP < 100 pg/mL (NPV > 90%)" }
            - { k: CLS, t: "Bẫy: BNP thấp giả ở béo phì, có thể bình thường sau điều trị" }
          than:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: LS, t: "Bẫy: không thiểu niệu vẫn có thể suy thận cấp" }
            - { k: CLS, t: "Đạm niệu dưới ngưỡng: không đủ tiêu chuẩn thận hư, chưa loại trừ bệnh thận khác" }
          gan:
            - { k: LS, t: "Không có yếu tố chắc chắn" }
            - { k: LS, t: "Bẫy: xơ gan giai đoạn đầu có thể không triệu chứng" }
            - { k: CLS, t: "Bẫy: AST, ALT không tăng vẫn chưa loại trừ xơ gan" }
          sdd:
            - { k: LS, t: "Bẫy: ăn nhiều vẫn có thể suy dinh dưỡng sau cắt ruột" }
            - { k: CLS, t: "Albumin ≥ 25 g/L: lưu đồ không xếp vào nhánh suy dinh dưỡng nặng" }
```

**Chỗ sách còn thiếu hoặc lệch nhau**

- Chưa có xét nghiệm khẳng định cho phù do suy dinh dưỡng, và chưa có tiêu chuẩn loại trừ chắc cho thận, gan.
- Ngưỡng albumin mỗi nơi một khác (25, 30, 35 g/L), nên đừng dùng riêng con số 25 g/L ở ô loại trừ suy dinh dưỡng để quyết định.

**Bước tiếp theo** là giai đoạn 3, tách từng nhóm thành nhóm nhỏ hoặc từng bệnh, mỗi lượt một nhóm. Mình đề nghị bắt đầu từ **tim**.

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
