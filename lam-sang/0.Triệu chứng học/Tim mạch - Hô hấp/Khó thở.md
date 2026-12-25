## Các nguyên nhân gây Khó thở

```matrix
 title: "Rà soát các nguyên nhân Khó thở cấp và mạn: cơ quan × cơ chế"
courseLabels: { a: "Hay biểu hiện cấp", c: "Hay biểu hiện mạn", n: "Nguồn chưa nói rõ" }
legend: [a, c, n]
cellStyle: fill
tabs:
  - label: "Đường dẫn khí"
    sub: "tắc nghẽn"
    default: true
    columns:
      - { id: long, label: "Trong lòng" }
      - { id: viem, label: "Viêm, dị ứng, nhiễm trùng" }
      - { id: u, label: "U, khối" }
      - { id: ep, label: "Chèn ép từ ngoài" }
      - { id: cn, label: "Cấu trúc, chức năng" }
    rows:
      - name: "Hầu, thanh quản"
        sub: "ngoài lồng ngực"
        cells:
          long:
            - { c: a, t: "Dị vật đường thở" }
            - { c: n, t: "Hội chứng nhỏ mũi sau" }
          viem:
            - { c: a, t: "Phản ứng phản vệ" }
            - { c: n, t: "Phù mạch" }
            - { c: n, t: "Phù thanh quản" }
            - { c: n, t: "Viêm thanh thiệt, viêm trên nắp thanh môn" }
            - { c: n, t: "Viêm thanh quản" }
            - { c: n, t: "Bạch hầu thanh quản" }
            - { c: n, t: "Ho gà" }
            - { c: n, t: "Áp xe sau hầu" }
            - { c: n, t: "Klebsiella rhoscleroma" }
            - { c: n, t: "Viêm khớp cricoarytenoid" }
            - { c: n, t: "Viêm đa khớp tái phát (nguồn ghi; có lẽ là viêm đa sụn tái phát)*" }
            - { c: n, t: "U hạt Wegener" }
          u:
            - { c: c, t: "U thanh quản" }
            - { c: n, t: "Khối u đường thở lành tính, bệnh ác tính" }
            - { c: n, t: "Polyp, u mạch máu" }
            - { c: n, t: "U hạt sau nội soi" }
            - { c: n, t: "Amiđan phì đại" }
            - { c: n, t: "Phình thanh quản" }
            - { c: n, t: "Tụ máu dây thanh" }
          ep:
            - { c: c, t: "Bướu giáp" }
            - { c: c, t: "U vùng cổ chèn ép đường thở" }
          cn:
            - { c: c, t: "Liệt dây thanh" }
            - { c: c, t: "Rối loạn chức năng dây thanh" }
            - { c: n, t: "Vận động dây thanh nghịch thường" }
            - { c: n, t: "Sụn phễu chuyển động bất thường" }
            - { c: n, t: "Vận động mô mềm trên thanh môn" }
            - { c: n, t: "Màng thanh quản" }
            - { c: n, t: "Béo phì" }
      - name: "Khí quản, phế quản lớn"
        sub: "> 2 mm, trong lồng ngực"
        cells:
          long:
            - { c: a, t: "Dị vật đường thở" }
          viem:
            - { c: a, t: "Viêm phế quản" }
            - { c: n, t: "Viêm khí quản vi trùng" }
            - { c: n, t: "Viêm khí quản Herpes" }
            - { c: n, t: "Lao phế quản" }
          u:
            - { c: c, t: "U phổi gây chèn ép hoặc tắc nghẽn đường dẫn khí" }
            - { c: n, t: "U đường thở lành tính" }
            - { c: n, t: "Bệnh ác tính" }
          ep:
            - { c: n, t: "Bướu cổ xâm lấn" }
            - { c: n, t: "Vòng ĐM chủ bên phải" }
            - { c: n, t: "Mạch máu lớn, dị dạng mạch máu" }
            - { c: n, t: "Bệnh hạch bạch huyết, nang, khối u" }
            - { c: n, t: "Thực quản giãn" }
          cn:
            - { c: n, t: "Hẹp khí quản" }
            - { c: n, t: "Nhuyễn khí quản mắc phải" }
            - { c: n, t: "Hẹp khí đạo do vòng niêm mạc mỏng" }
      - name: "Đường dẫn khí nhỏ"
        sub: "< 2 mm"
        cells:
          long:
            - { c: n, t: "Hít sặc" }
          viem:
            - { c: a, t: "Hen, đợt cấp" }
            - { c: c, t: "Hen" }
            - { c: a, t: "COPD, đợt cấp" }
            - { c: c, t: "COPD, khí phế thủng" }
            - { c: a, t: "Giãn phế quản, đợt cấp" }
            - { c: c, t: "Giãn phế quản" }
            - { c: n, t: "Viêm tiểu phế quản" }
          u:
            - { c: n, t: "Ung thư" }
            - { c: n, t: "Ung thư biểu mô bạch mạch" }
          ep: "chưa nêu"
          cn:
            - { c: c, t: "Bẫy khí ở phổi" }
            - { c: n, t: "Xơ nang" }

  - label: "Phổi"
    sub: "nhu mô, mạch máu"
    caption: "Khám tim phổi không thấy bất thường không loại trừ viêm phổi hay suy tim mất bù (N1)."
    sections:
      - title: "1. Nhu mô, phế nang"
        columns:
          - { id: nt, label: "Nhiễm trùng" }
          - { id: kdn, label: "Viêm không nhiễm, mô kẽ" }
          - { id: dich, label: "Phù, dịch, máu" }
          - { id: u, label: "U, khối" }
        rows:
          - name: "Nhu mô phổi"
            cells:
              nt:
                - { c: a, t: "Viêm phổi" }
                - { c: a, t: "Cúm, COVID-19, SARS" }
                - { c: n, t: "Viêm phổi hít" }
                - { c: n, t: "Viêm phổi Pneumocystis jiroveci" }
                - { c: n, t: "Lao phổi" }
              kdn:
                - { c: c, t: "Bệnh phổi mô kẽ, xơ phổi" }
                - { c: a, t: "ARDS do chất gây nghiện đường hít" }
                - { c: a, t: "Tổn thương phổi cấp do thuốc phiện" }
                - { c: n, t: "Viêm phổi quá mẫn" }
                - { c: n, t: "Lymphangioleiomyomatosis" }
              dich:
                - { c: a, t: "Phù phổi cấp" }
                - { c: a, t: "Ho ra máu nặng (suy hô hấp do ngập máu đường thở)" }
                - { c: n, t: "Dập phổi sau chấn thương" }
              u: "chưa nêu u nhu mô riêng (U phổi: xem nhóm đường dẫn khí)"
      - title: "2. Mạch máu phổi"
        columns:
          - { id: tac, label: "Tắc" }
          - { id: ap, label: "Tăng áp, shunt" }
          - { id: viem, label: "Viêm" }
        rows:
          - name: "Tuần hoàn phổi"
            cells:
              tac:
                - { c: a, t: "Thuyên tắc phổi cấp" }
                - { c: c, t: "Thuyên tắc phổi mạn" }
                - { c: a, t: "Thuyên tắc mỡ (gãy xương dài)" }
                - { c: a, t: "Thuyên tắc ối (chuyển dạ)" }
              ap:
                - { c: c, t: "Tăng áp phổi" }
                - { c: c, t: "Shunt phải-trái trong phổi" }
              viem: "chưa nêu"

  - label: "Bơm hô hấp"
    sub: "màng phổi, thành ngực, thần kinh-cơ"
    sections:
      - title: "1. Màng phổi"
        columns:
          - { id: khi, label: "Tràn khí" }
          - { id: dich, label: "Tràn dịch" }
          - { id: viem, label: "Viêm" }
          - { id: u, label: "U" }
        rows:
          - name: "Màng phổi"
            cells:
              khi:
                - { c: a, t: "TKMP tự phát, chấn thương, thủ thuật; TKMP áp lực" }
                - { c: c, t: "Tràn khí màng phổi" }
              dich:
                - { c: c, t: "Tràn dịch màng phổi" }
                - { c: n, t: "Mủ màng phổi" }
                - { c: n, t: "Tràn máu màng phổi" }
              viem:
                - { c: n, t: "Viêm màng phổi (lupus, viêm phổi)" }
              u:
                - { c: n, t: "Mesothelioma" }
                - { c: n, t: "Ung thư di căn màng phổi" }
      - title: "2. Nguyên nhân tràn dịch màng phổi (N2 Bảng 7.3)"
        columns:
          - { id: tham, label: "Dịch thấm" }
          - { id: tiet, label: "Dịch tiết" }
        rows:
          - name: "Tràn dịch màng phổi"
            cells:
              tham:
                - { c: n, t: "Suy tim" }
                - { c: n, t: "Xơ gan báng bụng" }
                - { c: n, t: "Hội chứng thận hư" }
                - { c: n, t: "Thẩm phân phúc mạc" }
                - { c: n, t: "Tràn nước tiểu màng phổi" }
                - { c: n, t: "Phù niêm" }
                - { c: n, t: "Xẹp phổi (cấp)" }
                - { c: n, t: "Viêm màng ngoài tim co thắt" }
                - { c: n, t: "Tắc tĩnh mạch chủ trên" }
                - { c: n, t: "Thuyên tắc phổi" }
                - { c: n, t: "Phổi nhớt (nguồn ghi; có lẽ là phổi nhốt)*" }
              tiet:
                - { c: n, t: "Viêm phổi (cận viêm)" }
                - { c: n, t: "Ung thư" }
                - { c: n, t: "Thuyên tắc phổi" }
                - { c: n, t: "Nhiễm khuẩn (mủ màng phổi)" }
                - { c: n, t: "Lao" }
                - { c: n, t: "Bệnh mô liên kết" }
                - { c: n, t: "Virus, nấm, rickettsia, ký sinh trùng" }
                - { c: n, t: "Asbestos" }
                - { c: n, t: "Hội chứng Meigs" }
                - { c: n, t: "Bệnh lý tụy" }
                - { c: n, t: "Vỡ thực quản" }
                - { c: n, t: "Tăng urê máu" }
                - { c: n, t: "Xẹp phổi mạn tính" }
                - { c: n, t: "Phổi nhớt (nguồn ghi; có lẽ là phổi nhốt)*" }
                - { c: n, t: "Tràn dịch dưỡng trấp" }
                - { c: n, t: "Sarcoidosis" }
                - { c: n, t: "Phản ứng thuốc" }
                - { c: n, t: "Hội chứng tổn thương sau nhồi máu cơ tim" }
      - title: "3. Thành ngực, thành bụng"
        columns:
          - { id: xuong, label: "Khung xương" }
          - { id: han, label: "Chèn ép, hạn chế" }
          - { id: ct, label: "Chấn thương" }
        rows:
          - name: "Thành ngực, thành bụng"
            cells:
              xuong:
                - { c: c, t: "Gù vẹo cột sống" }
              han:
                - { c: c, t: "Liệt cơ hoành" }
                - { c: c, t: "Béo phì nhiều" }
                - { c: c, t: "Có thai lớn" }
                - { c: c, t: "Báng bụng" }
                - { c: c, t: "Thoát vị thành bụng" }
                - { c: c, t: "Tăng áp lực ổ bụng" }
              ct:
                - { c: n, t: "Chấn thương cổ, ngực, bụng (khó thở có thể xuất hiện sau ngày chấn thương)" }
      - title: "4. Thần kinh, cơ"
        columns:
          - { id: tk, label: "Thần kinh" }
          - { id: tkc, label: "Thần kinh-cơ" }
          - { id: co, label: "Cơ" }
        rows:
          - name: "Thần kinh, cơ hô hấp"
            cells:
              tk:
                - { c: c, t: "Xơ hóa cột bên teo cơ" }
                - { c: c, t: "Rối loạn hoặc liệt dây thần kinh hoành" }
                - { c: n, t: "Guillain-Barré" }
              tkc:
                - { c: n, t: "Nhược cơ" }
              co:
                - { c: c, t: "Khiếm khuyết men glycolytic (McArdle)" }
                - { c: c, t: "Bệnh lý ti thể" }
                - { c: c, t: "Viêm đa cơ" }
                - { c: c, t: "Viêm da cơ" }

  - label: "Tim"
    sub: "gồm màng ngoài tim"
    caption: "Người lớn tuổi: hội chứng vành cấp có thể chỉ biểu hiện bằng khó thở. ECG và men tim bình thường không loại trừ bệnh tim (N1)."
    sections:
      - title: "1. Tim"
        columns:
          - { id: tmcb, label: "Thiếu máu cục bộ" }
          - { id: co, label: "Cơ tim, suy tim" }
          - { id: van, label: "Van, vách tim" }
          - { id: nhip, label: "Nhịp" }
          - { id: khac, label: "Khác" }
        rows:
          - name: "Tim"
            cells:
              tmcb:
                - { c: a, t: "Hội chứng vành cấp" }
                - { c: c, t: "Bệnh mạch vành" }
              co:
                - { c: a, t: "Suy tim cấp mất bù, gồm hen tim" }
                - { c: c, t: "Suy tim" }
                - { c: c, t: "Bệnh cơ tim hạn chế" }
              van:
                - { c: c, t: "Bệnh lý van tim" }
                - { c: c, t: "Shunt trong tim" }
              nhip:
                - { c: c, t: "Rối loạn nhịp" }
              khac:
                - { c: c, t: "Suy mòn thể lực" }
      - title: "2. Màng ngoài tim"
        columns:
          - { id: viem, label: "Viêm, co thắt" }
          - { id: dich, label: "Tràn dịch" }
        rows:
          - name: "Màng ngoài tim"
            cells:
              viem:
                - { c: c, t: "Viêm màng ngoài tim co thắt" }
              dich:
                - { c: c, t: "Tràn dịch màng ngoài tim" }
                - { c: a, t: "Chèn ép tim cấp (chấn thương, ác tính, urê huyết cao, nhiễm trùng)" }

  - label: "Ngoài tim phổi"
    sub: "máu, độc chất, tâm lý"
    caption: "Bệnh nhân ứ CO2 có thể yên lặng nên dễ bị bỏ sót (N1)."
    columns:
      - { id: mau, label: "Máu" }
      - { id: doc, label: "Độc chất" }
      - { id: ch, label: "Chuyển hóa, toàn thân" }
      - { id: tw, label: "Trung tâm hô hấp" }
      - { id: tl, label: "Tâm lý" }
    rows:
      - name: "Toàn thân"
        cells:
          mau:
            - { c: a, t: "Thiếu máu cấp nặng (xuất huyết, tán huyết)" }
            - { c: c, t: "Thiếu máu mạn" }
          doc:
            - { c: c, t: "Bệnh do độc chất (N1 Bảng 4, không nêu tên)" }
            - { c: n, t: "Ngộ độc CO" }
            - { c: n, t: "Quá liều salicylate" }
            - { c: n, t: "Ngộ độc phospho hữu cơ" }
          ch:
            - { c: c, t: "Bệnh lý chuyển hóa" }
            - { c: c, t: "Bệnh lý toàn thân" }
          tw: "chưa nêu bệnh cụ thể (N1 chỉ nêu cơ chế)"
          tl:
            - { c: n, t: "Khó thở do tâm lý (chẩn đoán sau cùng, hay gặp ở người dưới 40 tuổi không bệnh nền)" }
            - { c: n, t: "Giả hen, thở rít tâm lý, khò khè thanh quản cảm xúc" }
```

### Phân biệt các nguyên nhân Khó thở theo hệ cơ quan

```matrix
filters: [display]
columnStyle: box
layout: { head: 78, min: 900 }
columns:
  - { id: dk, label: "Tắc nghẽn đường dẫn khí", sub: "Hen, COPD, Giãn phế quãn và dị vật" }
  - { id: pho, label: "Phổi", sub: "nhu mô, mạch máu" }
  - { id: bom, label: "Bơm hô hấp", sub: "màng phổi, thành ngực, thần kinh-cơ" }
  - { id: tim, label: "Tim mạch", sub: "Tim, màng ngoài tim" }
  - { id: ngoai, label: "Ngoài tim phổi", sub: "máu, độc chất, tâm lý" }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      dk:
        - { k: LS, t: "Khò khè, rít thanh quản, ran rít, ran ngáy, ứ khí: đủ kết luận CÓ tắc nghẽn (chưa nói nguyên nhân)" }
        - { k: LS, t: "Phối hợp 3–4 triệu chứng tắc nghẽn: tăng odd 60–200 lần" }
        - { k: CLS, t: "Hô hấp ký: FEV1/FVC < 0,7 hoặc < LLN" }
        - { k: CLS, t: "COPD: FEV1/FVC < 0,7 sau giãn PQ + triệu chứng + phơi nhiễm" }
        - { k: CLS, t: "Hen: triệu chứng phù hợp + luồng khí dao động (giãn PQ: FEV1 tăng > 12% và 200 mL; PEF dao động > 10%; thách thức PQ: FEV1 giảm > 20%)" }
        - { k: CLS, t: "CT lát mỏng tái tạo khí đạo: vị trí, mức độ, độ dài đoạn hẹp" }
        - { k: CLS, t: "Nội soi phế quản: thấy dị vật, lao hoặc ung thư phế quản; sinh thiết" }
      pho:
        - { k: LS, t: "Không có yếu tố chắc chắn: không triệu chứng đơn độc nào xác định hay loại trừ viêm phổi" }
        - { k: CLS, t: "Viêm phổi: lâm sàng phù hợp + thâm nhiễm mới trên X quang ngực thì xác nhận (độ nhạy X quang 75%)" }
        - { k: CLS, t: "Thuyên tắc phổi: CTPA dương tính khi xác suất lâm sàng trung bình hoặc cao thì chấp nhận chẩn đoán; đặc hiệu 96%*" }
        - { k: CLS, t: "Cấy, AFB, PCR, huyết thanh: xác định tác nhân, không xác định có viêm phổi" }
      bom:
        - { k: LS, t: "Không có yếu tố chắc chắn: hội chứng 3 giảm không đặc hiệu (cơ hoành nâng cao, xẹp thùy, u lớn, dày màng phổi cũng gây ra)" }
        - { k: CLS, t: "Siêu âm: khoảng echo trống giữa hai lá màng phổi, tốt hơn X quang" }
        - { k: CLS, t: "X quang: mờ góc sườn hoành (cần 200–300 mL ở phim thẳng); TKMP thấy khí khi đủ nhiều" }
        - { k: CLS, t: "Báng bụng: siêu âm là tiêu chuẩn vàng (thấy được khoảng 100 mL)" }
        - { k: CLS, t: "Chọc dịch: tiêu chuẩn Light phân dịch tiết / thấm (đúng 93–96%)" }
        - { k: CLS, t: "Triglycerid dịch > 110 mg/dL: dưỡng trấp; cholesterol dịch > 200 mg/dL (TG thấp): giả dưỡng trấp; Hct dịch / Hct máu > 0,5: tràn máu" }
        - { k: CLS, t: "Nghi ác tính: sinh thiết màng phổi (hướng dẫn siêu âm, CT) hoặc nội soi màng phổi" }
        - { k: CLS, t: "Thần kinh-cơ, thành ngực: chưa có trong nguồn, cần bổ sung*" }
      tim:
        - { k: LS, t: "Framingham: ≥ 2 tiêu chuẩn chính, hoặc 1 chính + 2 phụ (không quy cho bệnh khác); dùng trong nghiên cứu" }
        - { k: LS, t: "Đủ: hội chứng suy tim + bệnh gây suy tim + CLS ủng hộ (siêu âm, BNP) + đáp ứng điều trị (Task Force 1995)" }
        - { k: CLS, t: "Siêu âm tim: triệu chứng + tổn thương cấu trúc hoặc rối loạn chức năng tim lúc nghỉ thì xác định suy tim; phân loại LVEF < 40%, 40–49%, ≥ 50%" }
        - { k: CLS, t: "EF ≥ 40%: BNP > 35 hoặc NT-proBNP > 125 pg/mL + lớn thất hoặc nhĩ trái hoặc RL chức năng tâm trương" }
        - { k: CLS, t: "Hội chứng vành cấp: men tim có động học + ECG đo lặp lại đến khi xác định hoặc loại trừ" }
        - { k: CLS, t: "Chèn ép tim: siêu âm thấy dịch màng ngoài tim, đè sụp thất phải thì tâm trương" }
        - { k: CLS, t: "Bệnh van tim, rối loạn vận động vùng: siêu âm tim 2D + Doppler" }
      ngoai:
        - { k: LS, t: "Không có yếu tố chắc chắn" }
        - { k: CLS, t: "Hb, Hct: đánh giá mức độ và diễn tiến thiếu máu (chưa chứng minh là nguyên nhân khó thở)" }
        - { k: CLS, t: "CO, salicylate, phospho hữu cơ: chưa có trong nguồn, cần bổ sung*" }
        - { k: CLS, t: "Tâm lý: không có xét nghiệm khẳng định; chẩn đoán sau cùng khi đã loại trừ tổn thương thực thể" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      dk:
        - { k: LS, t: "Ngoài lồng ngực: khó thở hít vào, rít thanh quản đơn âm thì hít vào, nghe rõ ở cổ; ngồi ngửa đầu ra sau" }
        - { k: LS, t: "Trong lồng ngực (> 2 mm): khò khè liên tục hai thì, nghe rõ ở cổ, trước ngực, khoảng liên bả" }
        - { k: LS, t: "Đường dẫn khí nhỏ (< 2 mm): ran ngáy, ran rít thì thở ra lan tỏa hai phế trường; tư thế ba chân, thở chúm môi" }
        - { k: LS, t: "Khò khè đa âm: hẹp nhiều chỗ lớn hoặc không cố định; đơn âm nhiều nơi: hen; một vùng cố định: dị vật, u nội phế quản" }
        - { k: LS, t: "Thở ra > 6 giây (nhạy) hoặc > 9 giây (đặc hiệu); thở ra dài gấp 2–3 lần hít vào: khó thở ra" }
        - { k: LS, t: "COPD: dấu Hoover (nhạy 58%, đặc hiệu 86%), thở chúm môi, mất diện đục tim, gõ vang; thường chỉ rõ khi FEV1 < 50%" }
        - { k: LS, t: "Hen: nhiều triệu chứng, nặng về đêm và sáng sớm; khởi phát do virus, gắng sức, dị nguyên, thời tiết, khói, mùi nặng" }
        - { k: LS, t: "Hen nặng: co kéo cơ phụ, nói ngắt quãng, vã mồ hôi; mệt, xanh tím, lơ mơ: báo động ngưng thở" }
        - { k: LS, t: "Phản vệ: phát ban, phù mặt, sưng họng, thở rít, tụt HA, xuất hiện vài phút đến vài giờ sau thức ăn, côn trùng, thuốc" }
        - { k: LS, t: "Dị vật: hay ở trẻ em và người trên 75 tuổi; hội chứng xâm nhập, ngạt thở, sốt-ho-đàm như nhiễm trùng, hoặc không triệu chứng" }
        - { k: CLS, t: "Hô hấp ký: COPD tắc nghẽn trường diễn, không đáp ứng giãn PQ; hen ít nhất một lần tắc nghẽn, đáp ứng giãn PQ" }
        - { k: CLS, t: "Đường cong lưu lượng–thể tích: tắc nghẽn trong hay ngoài lồng ngực; thay đổi hay cố định" }
        - { k: CLS, t: "DLCO: hen bình thường hoặc tăng; viêm PQ mạn bình thường; khí phế thũng giảm" }
        - { k: CLS, t: "P(A-a)O2 bình thường: nghĩ đường hô hấp trên; P(A-a)O2 tăng hoặc DLCO giảm: đường dẫn khí nhỏ hoặc nhu mô" }
        - { k: CLS, t: "X quang: thường không xác định tắc nghẽn; có thể thấy khối ép khí phế quản, phế trường tăng sáng, dị vật cản quang, giãn PQ (đường ray, chùm nho)" }
        - { k: CLS, t: "CT: hình mosaic gợi viêm tiểu phế quản tắc nghẽn, viêm phổi quá mẫn" }
      pho:
        - { k: LS, t: "Viêm phổi: ho 90%, khạc đàm 66%, khó thở 66%, đau ngực kiểu màng phổi 50%, ho ra máu 15%; sốt 39–40°C, lạnh run" }
        - { k: LS, t: "Khám: thở nhanh, giảm âm phế bào, gõ đục, ran nổ, tiếng thổi ống, dê kêu, cọ màng phổi; LR+ cao nhất: âm phế quản 3,5, rối loạn tri giác 3,4" }
        - { k: LS, t: "Người già: triệu chứng không rõ, chỉ rối loạn tri giác, mệt, ăn kém" }
        - { k: LS, t: "Thuyên tắc phổi: khó thở lúc nghỉ, nhịp nhanh; có thể không có yếu tố nguy cơ; Well cổ điển > 6 cao, 2–6 trung bình, < 2 thấp" }
        - { k: LS, t: "SpO2 giảm nhiều khi vận động: viêm phổi Pneumocystis jiroveci (HIV)" }
        - { k: LS, t: "ARDS, tổn thương phổi cấp: sau hít chất gây nghiện, thuốc phiện" }
        - { k: CLS, t: "Viêm phổi: BC tăng, neutrophil ưu thế (có thể bình thường: virus, người già, suy giảm miễn dịch); CRP, PCT tăng; ATS 2019 không dùng PCT để quyết định kháng sinh" }
        - { k: CLS, t: "Giảm lympho: cúm, SARS-CoV-2; LDH, ferritin, CRP, D-dimer tăng: COVID-19 nặng; hạ natri: Legionella" }
        - { k: CLS, t: "X quang: đông đặc, khí phế quản, kính mờ; hang, nhiều thùy, tràn dịch màng phổi là dấu nặng; lao hay thùy trên và giữa, lan tỏa hoặc thùy dưới ở đái tháo đường, suy giảm miễn dịch" }
        - { k: CLS, t: "CT ngực nhạy hơn X quang; COVID-19: CT thấy trước X quang" }
        - { k: CLS, t: "Siêu âm phổi: độ nhạy 60–90%, độ chuyên 90%" }
      bom:
        - { k: LS, t: "TDMP: khó thở, đau ngực kiểu màng phổi (tăng khi thở sâu, ho, hắt hơi), ho khan; lượng ít có thể không triệu chứng" }
        - { k: LS, t: "Dịch ≥ 500 mL: gõ đục, giảm rung thanh, giảm rì rào; > 1.000 mL: khoang liên sườn phồng, dê kêu; cọ màng phổi: nhạy 5%, đặc hiệu 99%" }
        - { k: LS, t: "Gợi nguyên nhân: phù, khó thở tư thế (suy tim); bó bột (thuyên tắc); đóng tàu (asbestos); đàm mủ (cận viêm); mồ hôi đêm (lymphoma, lao, mesothelioma); nong thực quản (vỡ thực quản)" }
        - { k: LS, t: "TKMP: đột ngột khó thở + đau ngực kiểu màng phổi; người trẻ khoảng 20 tuổi; hút thuốc, Marfan; chấn thương, đặt catheter TM trung tâm; có thể thành áp lực" }
        - { k: LS, t: "Thành ngực, bụng: khó thở tăng dần (gù vẹo, béo phì, thai lớn, báng bụng); báng bụng: vùng đục di chuyển, sóng vỗ khi > 1.500 mL" }
        - { k: LS, t: "Thần kinh-cơ: phải gắng sức gần tối đa để hít vào (nhược cơ, Guillain-Barré)" }
        - { k: CLS, t: "X quang: dạng lớp, kén, dưới phổi; phim nằm: nửa phổi mờ hơn (≥ 200 mL); lượng rất nhiều: trung thất bị đẩy sang đối bên" }
        - { k: CLS, t: "Siêu âm: dịch thấm tự do, không vách; dịch tiết có hồi âm, vách hóa; dày màng phổi, nốt cơ hoành gợi ung thư" }
        - { k: CLS, t: "Dịch: tế bào > 1.000/mL: tiết; neutrophil ưu thế: cấp; lympho ưu thế: ung thư, lao; eosinophil ≥ 10%: máu, khí, ác tính" }
        - { k: CLS, t: "Glucose dịch < 60 mg/dL hoặc dịch/huyết thanh < 0,5: cận viêm, mủ, vỡ thực quản, thấp, lao, ung thư; pH dịch giảm: nhiễm trùng màng phổi" }
        - { k: CLS, t: "ADA > 40 U/L + dịch tiết + lympho: khả năng cao lao; NT-proBNP dịch > 1.500 pg/mL: dịch thấm do suy tim" }
        - { k: CLS, t: "15–20% suy tim, xơ gan (nhất là sau lợi tiểu) thỏa Light dịch tiết; chênh protein huyết thanh–dịch > 3,1 g/dL hoặc albumin > 1,2 g/dL thì xếp dịch thấm" }
      tim:
        - { k: LS, t: "Khó thở suy tim: gắng sức → nằm (giảm khi ngồi hoặc kê gối; ho đêm hay bị bỏ sót) → kịch phát về đêm (1–3 giờ sau ngủ, ho khò khè kéo dài dù ngồi dậy) → Cheyne-Stokes → phù phổi cấp (bọt hồng)" }
        - { k: LS, t: "Mô tả: «đói không khí» (suy tim sung huyết, thuyên tắc phổi, hen); căng ngực, co thắt (hen, suy tim sung huyết)" }
        - { k: LS, t: "LR+: T3 11; phản hồi bụng–cảnh 6,4; mỏm lệch 5,8; tiền sử suy tim 5,8; nhịp > 100 5,5; TM cảnh nổi 5,1" }
        - { k: LS, t: "Suy tim thường gặp trên 65 tuổi; thiếu máu cục bộ, rối loạn nhịp là yếu tố thúc đẩy mất bù" }
        - { k: LS, t: "Người lớn tuổi: hội chứng vành cấp đôi khi chỉ có khó thở" }
        - { k: LS, t: "Chèn ép tim cấp: tụt HA, TM cảnh nổi, tim mờ (có khi không đủ), mạch nghịch; sau chấn thương, ác tính, urê huyết cao, nhiễm trùng" }
        - { k: CLS, t: "X quang suy tim: bóng tim to, sung huyết, Kerley B, tràn dịch màng phổi; 20% suy tim mất bù cấp không thấy, siêu âm phổi nhạy hơn" }
        - { k: CLS, t: "BNP > 500 pg/mL: rất gợi ý suy tim (giá trị tiên đoán dương > 90%); 100–500: không phân biệt được" }
        - { k: CLS, t: "BNP cũng tăng ở thuyên tắc phổi, quá tải dịch, bệnh nặng, dãn thất phải; tăng theo tuổi, suy thận; thấp giả tạo ở béo phì" }
        - { k: CLS, t: "ECG đổi ST: bằng chứng mạnh bệnh tim thiếu máu cục bộ; chèn ép tim: nhịp nhanh xoang, điện thế thấp, so le điện thế; X quang bóng tim to" }
        - { k: CLS, t: "Men tim cũng tăng ở thuyên tắc phổi, nhiễm trùng huyết, viêm màng ngoài tim, viêm cơ tim, suy thận" }
      ngoai:
        - { k: LS, t: "Thiếu máu cấp nặng: bối cảnh mất máu (chấn thương, xuất huyết) hoặc truyền máu; hội chứng thiếu máu nổi bật; theo dõi tri giác, mạch, HA, nước tiểu" }
        - { k: LS, t: "Rối loạn tri giác kèm khó thở: quá liều salicylate (có thể kèm sốt), ngộ độc CO" }
        - { k: LS, t: "Xanh tái khi giảm oxy nặng hoặc có methemoglobin" }
        - { k: LS, t: "Trung tâm hô hấp: «đói không khí», thôi thúc phải thở" }
        - { k: LS, t: "Tâm lý: chẩn đoán sau cùng; hay gặp ở người dưới 40 tuổi không bệnh nền; giả hen, thở rít tâm lý, khò khè thanh quản cảm xúc" }
        - { k: CLS, t: "Hb, Hct: theo dõi thường xuyên mức độ và diễn tiến thiếu máu" }
        - { k: CLS, t: "SpO2 có thể sai khi hạ thân nhiệt, choáng, ngộ độc CO, methemoglobin" }
        - { k: CLS, t: "Khí máu: tìm giảm oxy nặng hoặc tăng CO2 (gây rối loạn tri giác)" }
        - { k: CLS, t: "Hình ảnh học: không áp dụng*" }
  - name: "Loại trừ"
    dot: red
    cells:
      dk:
        - { k: LS, t: "Không có yếu tố chắc chắn: khám bình thường không loại trừ COPD nhẹ (dấu thực thể thường chỉ rõ khi FEV1 < 50%)" }
        - { k: CLS, t: "FEV1/FVC sau giãn PQ ≥ 0,7: không đủ tiêu chuẩn COPD*" }
        - { k: CLS, t: "Bẫy: hô hấp ký không tắc nghẽn không loại trừ hen (có thể cần test thách thức PQ)" }
        - { k: CLS, t: "Bẫy: X quang ngực bình thường không loại trừ hen, COPD nhẹ–vừa" }
      pho:
        - { k: LS, t: "Không có yếu tố chắc chắn: không ran, khám phổi bình thường không loại trừ viêm phổi" }
        - { k: CLS, t: "Thuyên tắc phổi: nguy cơ lâm sàng thấp (Well, PERC) + D-dimer âm tính thì loại trừ; không dùng khi nguy cơ trung bình hoặc cao" }
        - { k: CLS, t: "CTPA bình thường khi xác suất lâm sàng thấp hoặc trung bình: loại trừ thuyên tắc phổi*" }
        - { k: CLS, t: "X quang ngực gần bình thường: N2 Bài 8 nói giúp loại trừ viêm phổi, lao, u phổi; N2 Bài 9 nói độ nhạy chỉ 75%, có thể bình thường lúc sớm: không chắc" }
      bom:
        - { k: LS, t: "Không có yếu tố chắc chắn: dịch 250–300 mL khó phát hiện bằng khám; lượng ít hai bên càng khó" }
        - { k: CLS, t: "Không thỏa tiêu chuẩn Light nào: loại trừ dịch tiết (nhạy 99,5%); bẫy: 1–10% tràn dịch ác tính vẫn ra dịch thấm" }
        - { k: CLS, t: "Bẫy: X quang thẳng cần ≥ 200–300 mL mới mờ góc sườn hoành; bình thường chưa loại trừ lượng ít" }
        - { k: CLS, t: "Thần kinh-cơ, thành ngực: chưa có trong nguồn, cần bổ sung*" }
      tim:
        - { k: LS, t: "Không có yếu tố chắc chắn: khám tim phổi bình thường không loại trừ suy tim mất bù; chèn ép tim đôi khi không có đủ tụt HA, TM cảnh nổi, tim mờ" }
        - { k: CLS, t: "BNP/NT-proBNP bình thường ở người chưa điều trị: loại trừ suy tim (BNP < 100 pg/mL: giá trị tiên đoán âm > 90%; Bảng 6 dùng ngưỡng 35 và 125 pg/mL)" }
        - { k: CLS, t: "Men tim bình thường qua nhiều lần đo: giúp loại trừ nhồi máu cơ tim cấp" }
        - { k: CLS, t: "Bẫy: ECG ban đầu bình thường (20% NMCT), men tim lần đầu bình thường, X quang bình thường (20% suy tim mất bù) đều không loại trừ" }
        - { k: CLS, t: "Bẫy: BNP thấp giả tạo ở béo phì và sau điều trị" }
      ngoai:
        - { k: LS, t: "Không có yếu tố chắc chắn" }
        - { k: CLS, t: "Hb, Hct bình thường: ít nghĩ thiếu máu là nguyên nhân*" }
        - { k: CLS, t: "Bẫy: SpO2 bình thường không loại trừ ngộ độc CO hay methemoglobin" }
note: "Dấu * là chưa có trong hai sách (suy từ cơ chế hoặc lấy nguồn ngoài), cần kiểm chứng."
```

## Tiếp cận từng nhóm nguyên nhân

### Nhu mô và mạch máu phổi

```matrix
title: "Bệnh nhu mô và mạch máu phổi"
filters: [display]
columnStyle: box
layout: { head: 78, min: 1150 }
courseLabels: { a: "Cấp tính", c: "Mạn tính", n: "Chưa rõ cấp hay mạn" }
legend: [a, c, n]
columns:
  - { id: vp, label: "Viêm phổi cộng đồng", sub: "Cấp tính" }
  - { id: ntdb, label: "Nhiễm trùng đặc biệt", sub: "cúm, COVID-19, Pneumocystis, lao, hít" }
  - { id: tep, label: "Thuyên tắc phổi", sub: "cấp (nhiều thông tin), mạn (chỉ nêu tên)" }
  - { id: phu, label: "Phù phổi cấp, ARDS", sub: "Cấp tính" }
  - { id: man, label: "Phổi mô kẽ, tăng áp phổi, shunt", sub: "Mạn tính" }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      vp:
        - { k: CLS, c: a, t: "Lâm sàng phù hợp + thâm nhiễm mới trên X quang ngực: xác nhận viêm phổi (tiêu chuẩn vàng ở tuyến chăm sóc ban đầu; độ nhạy 75%)" }
        - { k: CLS, c: a, t: "CT ngực xác nhận tổn thương nhu mô phổi cấp khi lâm sàng gợi ý mà X quang không rõ" }
        - { k: CLS, c: a, t: "Siêu âm phổi: độ nhạy 60–90%, độ chuyên 90%" }
        - { k: CLS, t: "Cấy, nhuộm, huyết thanh: xác định tác nhân, không xác định có viêm phổi hay không" }
      ntdb:
        - { k: CLS, t: "Chưa nêu tiêu chuẩn xác định riêng cho cúm, COVID-19, Pneumocystis, lao, viêm phổi hít" }
      tep:
        - { k: CLS, c: a, t: "CTPA dương tính khi xác suất lâm sàng trung bình hoặc cao: chấp nhận chẩn đoán; đặc hiệu 96%*" }
        - { k: CLS, c: c, t: "Thuyên tắc phổi mạn: chưa nêu tiêu chuẩn" }
      phu:
        - { k: CLS, c: a, t: "Chưa có tiêu chuẩn riêng cho phù phổi cấp và ARDS; phù phổi cấp do tim thì dùng tiêu chuẩn suy tim (xem nhóm Tim)*" }
      man:
        - { k: CLS, c: c, t: "Chưa nêu tiêu chuẩn xác định trong nguồn" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      vp:
        - { k: LS, c: a, t: "Bệnh cấp tính (nhiễm khuẩn hô hấp dưới cấp: xuất hiện ≤ 21 ngày): ho + ≥ 1 dấu khu trú lồng ngực mới, sốt hoặc khó thở / thở nhanh" }
        - { k: LS, t: "Sốt (có thể 39–40°C), lạnh run, đổ mồ hôi; ho có đàm hoặc không (nhầy, đục, lẫn máu); khó thở; đau ngực kiểu màng phổi khi lan đến màng phổi" }
        - { k: LS, t: "Tần suất: ho 90%, khạc đàm 66%, khó thở 66%, đau ngực kiểu màng phổi 50%, ho ra máu 15%" }
        - { k: LS, t: "Ngoài phổi: 20% buồn nôn, nôn, tiêu chảy; mệt, đau đầu, đau cơ, đau khớp; nổi ban" }
        - { k: LS, t: "Khám: thở nhanh, co kéo cơ phụ, giảm âm phế bào, gõ đục, ran nổ cuối thì hít vào, tiếng thổi ống, dê kêu, cọ màng phổi; nặng: sốc nhiễm khuẩn, suy đa cơ quan" }
        - { k: LS, t: "LR+: âm phế quản 3,5; rối loạn tri giác 3,4; giảm âm phế bào 2,3; gõ đục 2,2; suy giảm miễn dịch 2,2; sốt 1,7. Không triệu chứng đơn độc nào xác định hay loại trừ" }
        - { k: LS, t: "Người già: triệu chứng không rõ, có thể chỉ rối loạn tri giác nặng thêm, mệt, kém ăn" }
        - { k: LS, t: "Khác viêm phế quản cấp: viêm phế quản thường không sốt cao, không lạnh run, không đàm xanh, không đau ngực kiểu màng phổi, không thở nhanh, không ran nổ; X quang không tổn thương nhu mô" }
        - { k: LS, t: "Sốt cao + đau ngực kiểu màng phổi + đàm mủ xanh vàng gợi vi khuẩn điển hình; dịch tễ gợi virus, nấm" }
        - { k: LS, t: "Tác nhân: S. pneumoniae hàng đầu; nghiện rượu (S. pneumoniae, kỵ khí miệng, K. pneumoniae, Acinetobacter); COPD hoặc hút thuốc (H. influenzae, P. aeruginosa, Legionella, M. catarrhalis); giãn PQ (P. aeruginosa, B. cepacia, S. aureus)" }
        - { k: LS, t: "Độ nặng: CURB-65 (0–1 ngoại trú, 2 nội phổi, ≥ 3 săn sóc tích cực; tử vong 30 ngày 0,7 / 2,1 / 9,2 / 14,5 / 40 / 57% theo 0–5 điểm); PSI (nhóm I–III ngoại trú, IV–V nội trú)" }
        - { k: LS, t: "Cần hồi sức: ATS/IDSA (1 tiêu chuẩn chính: thở máy xâm lấn hoặc sốc cần vận mạch; hoặc ≥ 3 tiêu chuẩn phụ); SMART-COP 0–2 thấp, 3–4 trung bình, 5–6 cao, ≥ 7 rất cao" }
        - { k: LS, t: "Biến chứng: suy hô hấp; tràn dịch cận viêm hoặc mủ màng phổi (chọc trong 24 giờ); nhiễm khuẩn huyết, sốc; áp xe phổi (> 2 tuần + đàm tăng đột ngột); viêm não–màng não" }
        - { k: LS, t: "Nếu chỉ có tổn thương mới trên X quang mà lâm sàng nghèo, phân biệt: phù phổi cấp, nhồi máu phổi, xuất huyết phổi, ung thư phổi, xẹp phổi, viêm phổi do tia xạ, viêm mạch máu phổi, viêm phổi tăng eosinophil, viêm phổi tổ chức hóa" }
        - { k: CLS, t: "BC tăng, neutrophil ưu thế; người già, suy giảm miễn dịch có thể không tăng; viêm phổi virus có thể bình thường" }
        - { k: CLS, t: "Lympho tăng: Chlamydia, Coxiella, Mycoplasma; hạ natri (ADH không thích hợp): Legionella; có thể tăng urea, men gan, ALP, bilirubin, giảm phosphat" }
        - { k: CLS, t: "CRP, PCT tăng nhất là vi khuẩn, dùng theo dõi; ATS 2019 không dùng PCT quyết định kháng sinh (chưa có điểm cắt)" }
        - { k: CLS, t: "Khí máu: giảm oxy rõ, nặng hơn viêm phế quản; cần FiO2 35% để SpO2 > 90% hoặc PaO2 60 mmHg, hay PCO2 > 50 mmHg: giảm oxy nặng" }
        - { k: CLS, t: "X quang: đông đặc có khí phế quản, kính mờ; dấu nặng: hang, nhiều thùy, tràn dịch màng phổi; đáp ứng trên X quang chậm hơn lâm sàng" }
        - { k: CLS, t: "Độ nhạy X quang giảm: khí phế thũng, bóng khí, béo phì, giai đoạn sớm, mất nước nặng, giảm BC hạt; không xác định nguyên nhân (hang có thể do S. aureus, Klebsiella, hít, S. pneumoniae typ 3)" }
        - { k: CLS, t: "CT ngực: nhạy hơn, liều xạ cao; chỉ định khi X quang không rõ, theo dõi đáp ứng, tìm biến chứng, chẩn đoán phân biệt" }
      ntdb:
        - { k: LS, c: a, t: "Cúm: bệnh cấp tính, thường sốt + đau đầu, đau cơ, ho, đau họng trong mùa dịch; giống nhiễm virus hô hấp trên nhưng nặng hơn, có thể ho đàm mủ" }
        - { k: LS, c: a, t: "COVID-19: ho, sốt, khó thở, ít triệu chứng hô hấp trên; có thể nôn, tiêu chảy, mất mùi, mất vị; yếu tố dịch tễ rất quan trọng" }
        - { k: LS, c: n, t: "Pneumocystis jiroveci: SpO2 giảm nhiều khi vận động; ghi SpO2 trước và sau vận động ở người nghi hoặc đã nhiễm HIV" }
        - { k: LS, c: n, t: "Lao phổi: bệnh sử mạn ở nơi tần suất lao cao gợi ý; ho ra máu; sốt về chiều + chán ăn + sụt cân + đổ mồ hôi trộm + suy sụp tổng trạng (N1 Bài 12)" }
        - { k: LS, c: n, t: "Viêm phổi hít: tác nhân thường là vi khuẩn Gram âm đường ruột và kỵ khí miệng" }
        - { k: CLS, c: a, t: "Cúm, SARS-CoV-2, SARS: giảm lympho; COVID-19: LDH, ferritin, CRP, D-dimer tăng (không đặc hiệu, tiên lượng nặng); viêm phổi virus có thể BC bình thường" }
        - { k: CLS, c: a, t: "COVID-19: CT ngực thấy tổn thương sớm hơn X quang" }
        - { k: CLS, c: n, t: "Lao: X quang hay tổn thương thùy trên và thùy giữa; lan tỏa hoặc thùy dưới ở đái tháo đường, suy giảm miễn dịch; AFB đờm, PCR lao, cấy tìm vi trùng lao chỉ định khi nghi ngờ (N2 Bài 6)" }
      tep:
        - { k: LS, c: a, t: "Nghĩ đến ở mọi người khó thở; biểu hiện đa dạng; thường gặp khó thở lúc nghỉ và nhịp tim nhanh; có thể chưa thấy yếu tố nguy cơ lúc chẩn đoán" }
        - { k: LS, c: a, t: "Yếu tố nguy cơ: ung thư, bất động, nằm lâu, hậu phẫu, bó bột; tiền căn huyết khối tĩnh mạch sâu hoặc thuyên tắc phổi" }
        - { k: LS, c: a, t: "Đau ngực kiểu màng phổi khởi phát đột ngột, thường một bên (có thể đè ép nếu diện rộng); ho ra máu, vã mồ hôi (N1 Bài 1)" }
        - { k: LS, c: a, t: "Khám: thở nhanh nông, nhịp nhanh, tím, tụt HA; phù một chân gợi huyết khối tĩnh mạch; ngất, tiền ngất; cọ màng phổi; mạch nghịch ở thể nặng" }
        - { k: LS, c: a, t: "Well cổ điển: dấu DVT 3; PE là chẩn đoán khả dĩ nhất 3; nhịp > 100, bất động > 3 ngày hoặc phẫu thuật trong 4 tuần, tiền căn DVT hoặc PE: mỗi mục 1,5; ho ra máu, ác tính: mỗi mục 1. > 6 cao; 2–6 trung bình; < 2 thấp" }
        - { k: LS, c: a, t: "Well cải tiến: > 4 có khả năng, ≤ 4 ít khả năng" }
        - { k: LS, c: a, t: "Thể khác: thuyên tắc mỡ (gãy xương dài), thuyên tắc ối (chuyển dạ); PE chiếm 25% đợt cấp COPD, nghĩ khi không đáp ứng điều trị chuẩn" }
        - { k: LS, c: c, t: "Thuyên tắc phổi mạn tính: nguồn chỉ liệt kê trong nguyên nhân khó thở mạn (N1 Bảng 4), chưa nêu đặc điểm" }
        - { k: CLS, c: a, t: "D-dimer tăng gợi ý; dùng theo Well hoặc PERC; không dùng khi nguy cơ trung bình hoặc cao; cũng tăng ở bệnh ác tính, lớn tuổi, mới phẫu thuật" }
        - { k: CLS, c: a, t: "ECG: nhịp nhanh xoang; có thể trục lệch phải, S ở DI, Q và T ở DIII. X quang: dấu Hampton, Westermark (N1 Bài 1)" }
        - { k: CLS, c: a, t: "Men tim, BNP có thể tăng; siêu âm tim: rối loạn vận động thành tim gợi ý; siêu âm mạch máu chi dưới tìm huyết khối tĩnh mạch sâu" }
        - { k: CLS, c: a, t: "Nguy cơ trung bình hoặc cao: CT mạch máu phổi cản quang độ phân giải cao (lưu ý bệnh thận do cản quang, dị ứng, tia xạ); xạ hình thông khí–tưới máu là xét nghiệm thay thế khi CT bình thường (theo nguồn)" }
      phu:
        - { k: LS, c: a, t: "Phù phổi cấp: dịch thấm vào phế nang do tăng áp lực thủy tĩnh mao quản cấp (suy chức năng tim hoặc tăng thể tích lòng mạch); ho hoặc khó thở tăng dần; nặng nhất: khó thở rất nặng kèm khạc bọt hồng; không xử trí nhanh sẽ tử vong" }
        - { k: LS, c: a, t: "Ran nổ hoặc ran ẩm lan tỏa khắp phế trường: dấu hiệu cần xử trí khẩn cấp; ran gợi dịch trong phế nang (suy tim mất bù, viêm phổi)" }
        - { k: LS, c: a, t: "Có thể là biến chứng của suy tim mất bù hoặc nhồi máu cơ tim (suy thất trái, biến chứng cơ học)" }
        - { k: LS, c: a, t: "ARDS, tổn thương phổi cấp: nguồn chỉ nêu yếu tố nguy cơ là chất gây nghiện đường hít (ARDS) và thuốc phiện (tổn thương phổi cấp)" }
        - { k: CLS, c: a, t: "X quang: bóng tim to, sung huyết mạch máu phổi, tái phân bố tuần hoàn phổi, Kerley B, tràn dịch màng phổi; 20% suy tim mất bù cấp không thấy; siêu âm phổi nhạy hơn" }
        - { k: CLS, c: a, t: "BNP > 500 pg/mL rất gợi ý suy tim (giá trị tiên đoán dương > 90%); 100–500 pg/mL không phân biệt được; cũng tăng ở thuyên tắc phổi, quá tải dịch, bệnh nặng" }
      man:
        - { k: LS, c: c, t: "Bệnh phổi mô kẽ, tăng áp phổi, shunt phải-trái trong phổi: nguồn chỉ liệt kê trong nguyên nhân khó thở mạn (N1 Bảng 4)" }
        - { k: LS, c: c, t: "Xơ phổi: «đói không khí»; không hít sâu được; phổi giảm độ đàn hồi nên phải gắng sức hơn để đưa khí vào phế nang; có thể có ran, không có ran không loại trừ" }
        - { k: LS, c: c, t: "Tăng áp phổi: nguồn không mô tả riêng; có thể thấy dấu suy tim phải; đau ngực kiểu đè ép khi gắng sức kèm khó thở (N1 Bài 1)" }
        - { k: LS, c: c, t: "Ngón tay dùi trống gặp ở bệnh gây giảm oxy mạn" }
        - { k: CLS, c: c, t: "Gợi ý suy bơm hoặc bất thường trao đổi khí: đo chức năng hô hấp; DLCO giảm thì xem xét CT (mạch máu) để đánh giá bệnh phổi mô kẽ và thuyên tắc phổi; chưa chắc chắn thì làm nghiệm pháp gắng sức tim phổi" }
        - { k: CLS, c: c, t: "DLCO giảm hoặc P(A-a)O2 tăng: hướng bệnh đường dẫn khí nhỏ hoặc nhu mô; CT hình mosaic gợi viêm tiểu PQ tắc nghẽn, thường gặp là viêm phổi quá mẫn" }
        - { k: CLS, c: c, t: "Tăng áp phổi: siêu âm tim đánh giá áp lực động mạch phổi; BNP tăng ở dãn thất phải (tâm phế mạn, tăng áp phổi)" }
  - name: "Loại trừ"
    dot: red
    cells:
      vp:
        - { k: CLS, c: a, t: "Không có xét nghiệm loại trừ chắc chắn" }
        - { k: CLS, c: a, t: "Bẫy: X quang bình thường lúc sớm hoặc ở cơ địa khó đọc (khí phế thũng, bóng khí, béo phì, mất nước, giảm BC hạt) và BC bình thường không loại trừ; N2 Bài 8 viết X quang gần bình thường giúp loại trừ viêm phổi nhưng Bài 9 ghi độ nhạy chỉ 75%: không chắc" }
      ntdb:
        - { k: CLS, t: "Không có xét nghiệm loại trừ chắc chắn" }
      tep:
        - { k: CLS, c: a, t: "Nguy cơ lâm sàng thấp (Well, PERC) + D-dimer âm tính: loại trừ thuyên tắc phổi" }
        - { k: CLS, c: a, t: "CTPA bình thường khi xác suất lâm sàng thấp hoặc trung bình: bác bỏ chẩn đoán*" }
        - { k: CLS, t: "Bẫy: D-dimer không dùng khi nguy cơ trung bình hoặc cao; X quang ngực bình thường không loại trừ" }
      phu:
        - { k: CLS, c: a, t: "BNP < 100 pg/mL (giá trị tiên đoán âm > 90%), hoặc BNP, NT-proBNP bình thường ở người chưa điều trị: loại trừ suy tim, nên ít nghĩ phù phổi cấp do tim*" }
        - { k: CLS, t: "Bẫy: X quang bình thường ở 20% suy tim mất bù cấp; BNP thấp giả tạo ở béo phì và sau điều trị" }
      man:
        - { k: CLS, c: c, t: "Không có xét nghiệm loại trừ chắc chắn" }
note: "Dấu * là chưa có trong hai sách (nguồn ngoài hoặc suy từ tiêu chuẩn), cần kiểm chứng."
```

### Tắc nghẽn đường hô hấp

```matrix
title: "Tắc nghẽn đường hô hấp"
filters: [display]
columnStyle: box
layout: { head: 78, min: 1100 }
columns:
  - { id: copd, label: "COPD", sub: "FEV1/FVC < 0,7 sau giãn PQ" }
  - { id: hen, label: "Hen", sub: "Giới hạn luồng khí dao động" }
  - { id: gpq, label: "Giãn phế quản", sub: "Ho, khạc đàm nhầy mủ mạn" }
  - { id: khac, label: "Nguyên nhân khác", sub: "chỉ phần đã có trong nguồn" }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      copd:
        - { k: CLS, t: "Hô hấp ký: FEV1/FVC < 0,7 sau test giãn PQ = giới hạn luồng khí dai dẳng; chẩn đoán khi kèm triệu chứng phù hợp và phơi nhiễm có ý nghĩa (người > 40 tuổi)" }
        - { k: CLS, t: "CT ngực: chỉ định khi nghi COPD để chẩn đoán xác định bệnh nền; CT định lượng chẩn đoán chính xác khí phế thũng, viêm phế quản" }
      hen:
        - { k: CLS, t: "Chẩn đoán dựa cả triệu chứng hô hấp phù hợp và giới hạn luồng khí thở ra dao động; cần ít nhất một biến số sau, càng nhiều càng có giá trị" }
        - { k: CLS, t: "Hô hấp ký: FEV1/FVC giảm (mức bình thường > 0,75–0,8 ở người lớn)" }
        - { k: CLS, t: "Test giãn PQ (+): FEV1 tăng > 12% và > 200 mL, 10–15 phút sau 200–400 µg albuterol hoặc tương đương" }
        - { k: CLS, t: "PEF dao động quá mức 2 lần/ngày trong 2 tuần: PEF trung bình hằng ngày thay đổi > 10%" }
        - { k: CLS, t: "Sau 4 tuần điều trị kháng viêm: FEV1 tăng > 12% và > 200 mL (hoặc PEF > 20%) so với ban đầu, ngoài đợt nhiễm khuẩn hô hấp" }
        - { k: CLS, t: "Test gắng sức (+): FEV1 giảm > 10% và 200 mL so với ban đầu" }
        - { k: CLS, t: "Test thách thức cây PQ (+): FEV1 giảm > 20% (methacholin, histamin chuẩn) hoặc > 15% (tăng thông khí, dung dịch ưu trương, mannitol chuẩn)" }
        - { k: CLS, t: "FEV1 thay đổi > 12% và > 200 mL giữa các lần khám, ngoài đợt nhiễm khuẩn hô hấp" }
      gpq:
        - { k: CLS, t: "CT ngực (lát mỏng, tái tạo khí đạo): chỉ định khi nghi giãn PQ để chẩn đoán xác định" }
        - { k: CLS, t: "CT ngực chẩn đoán nguyên nhân ho ra máu (giãn PQ, ung thư phổi, nhiễm khuẩn phổi) ưu việt hơn nội soi PQ" }
      khac:
        - { k: CLS, t: "Dị vật: nội soi PQ (ống cứng hoặc mềm) khi nghi ngờ, vừa chẩn đoán vừa lấy dị vật" }
        - { k: CLS, t: "Lao PQ, ung thư PQ, hẹp khí đạo do vòng niêm mạc mỏng: nội soi PQ thấy tổn thương niêm mạc, sinh thiết xác định nguyên nhân hẹp" }
        - { k: CLS, t: "CT ngực lát mỏng, tái tạo khí đạo: xác định tắc nghẽn, vị trí, mức độ nặng, độ dài đoạn hẹp" }
        - { k: CLS, t: "Phản vệ, viêm tiểu PQ: chưa có xét nghiệm khẳng định trong nguồn" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      copd:
        - { k: LS, t: "Xem xét COPD khi > 40 tuổi: khó thở dai dẳng, tiến triển, nặng lên khi gắng sức; ho mạn (điển hình > 3 tháng/năm, ≥ 2 năm liên tiếp; có thể ngắt quãng hoặc ho khan); khạc đàm mạn chủ yếu nhầy; khò khè và nhiễm khuẩn hô hấp dưới tái đi tái lại" }
        - { k: LS, t: "Yếu tố nguy cơ: hút thuốc lá (> 40 gói.năm tăng odds), khói nấu ăn, chất đốt, bụi nghề nghiệp, hơi, khói, khí, hóa chất; tiền sử gia đình COPD; nhẹ cân lúc sinh, nhiễm khuẩn hô hấp lúc nhỏ" }
        - { k: LS, t: "Dấu thực thể (odds tắc nghẽn): dấu Hoover ×5 (nhạy 58%, đặc hiệu 86%), thở chúm môi ×5, lồng ngực hình thùng ×2,5, mất diện đục tim ×16, gõ vang hai bên ×9,5, ran nổ đầu thì hít vào ×14–20" }
        - { k: LS, t: "Thở ra > 6 giây (nhạy) hoặc > 9 giây (đặc hiệu); dùng cơ bụng thì thở ra; xương đòn nâng lên > 5 mm: tắc nghẽn nặng (FEV1 < 600 mL); chiều cao thanh quản < 4 cm: odds ×5,2" }
        - { k: LS, t: "Khò khè đối xứng hai bên, ngoại vi, đa âm: odds ×4; phối hợp 3–4 triệu chứng tắc nghẽn: odds ×60–200" }
        - { k: LS, t: "Dấu thực thể kém nhạy, thường chỉ rõ khi FEV1 < 50% (khoảng 37% người COPD có ít nhất một dấu bất thường)" }
        - { k: LS, t: "Đợt cấp: triệu chứng nền (khó thở, ho, đàm) xấu đi cấp tính vượt thay đổi hàng ngày, phải đổi điều trị; thường sau nhiễm virus hoặc vi khuẩn hô hấp" }
        - { k: LS, t: "Đợt cấp theo Anthonisen: tăng khó thở + tăng lượng đàm + đàm mủ = nặng; 2/3 triệu chứng = trung bình; 1/3 + triệu chứng phụ = nhẹ. Phụ: đau họng hoặc chảy mũi 5 ngày gần đây, sốt không nguyên nhân khác, tăng khò khè, tăng ho, nhịp thở hoặc nhịp tim tăng > 20%" }
        - { k: LS, t: "Đợt cấp theo điều trị: nhẹ = chỉ SABA; trung bình = SABA + kháng sinh và/hoặc corticoid uống; nặng = nhập viện hoặc cấp cứu" }
        - { k: LS, t: "Đợt cấp nhập viện: không suy hô hấp (thở 20–30 lần/phút, không dùng cơ phụ, tri giác bình thường, PaCO2 không tăng); suy hô hấp không đe dọa tính mạng (> 30 lần/phút, dùng cơ phụ, PaCO2 tăng 50–60 mmHg); đe dọa tính mạng (đổi tri giác cấp, thiếu oxy không cải thiện hoặc cần FiO2 > 40%, PaCO2 > 60 mmHg hoặc pH ≤ 7,25)" }
        - { k: LS, t: "Đợt cấp phức tạp (nguy cơ nhiễm tác nhân kháng thuốc như Pseudomonas): > 65 tuổi, FEV1 < 50%, ≥ 4 đợt cấp/năm, bệnh tim mạch đồng mắc, thở oxy tại nhà, dùng kháng sinh trong 90 ngày trước" }
        - { k: LS, t: "Thuyên tắc phổi chiếm 25% đợt cấp COPD: nghĩ đến khi không đáp ứng điều trị chuẩn" }
        - { k: LS, t: "COPD và hút thuốc: viêm phổi thường do H. influenzae, P. aeruginosa, Legionella, S. pneumoniae, M. catarrhalis, C. pneumoniae" }
        - { k: CLS, t: "Hô hấp ký: tắc nghẽn trường diễn, không đáp ứng test giãn PQ" }
        - { k: CLS, t: "Mức nặng GOLD 1–4: FEV1 sau giãn PQ ≥ 80%, 50–79%, 30–49%, < 30% dự đoán" }
        - { k: CLS, t: "Nhóm A–D: mMRC 0–1 hoặc CAT < 10 (ít triệu chứng) so với mMRC ≥ 2 hoặc CAT ≥ 10 (nhiều); 0–1 đợt cấp không nhập viện (nguy cơ thấp) so với ≥ 2 đợt cấp hoặc ≥ 1 đợt nhập viện (nguy cơ cao)" }
        - { k: CLS, t: "DLCO giảm trong khí phế thũng, bình thường trong viêm phế quản mạn; P(A-a)O2 tăng hoặc DLCO giảm hướng bệnh đường dẫn khí nhỏ hoặc nhu mô" }
        - { k: CLS, t: "X quang: có thể thấy phế trường tăng sáng; thường không xác định được tắc nghẽn; nhiều ca nhẹ–vừa không thấy gì" }
        - { k: CLS, t: "Khí máu: giảm oxy rõ và nặng hơn viêm phế quản trong đợt cấp; có thể suy hô hấp tăng CO2" }
        - { k: CLS, t: "Đợt cấp: CRP, PCT tăng khi nhiễm khuẩn; ATS 2019 không khuyến cáo dùng PCT quyết định kháng sinh (chưa có điểm cắt)" }
        - { k: CLS, t: "Đợt cấp: so X quang cũ để ghi nhận tổn thương mới; có hình mờ phù hợp nhiễm khuẩn thì xếp là viêm phổi cộng đồng" }
      hen:
        - { k: LS, t: "Nhiều hơn một triệu chứng hô hấp (khò khè, khó thở, nặng ngực, ho); nặng về đêm hoặc sáng sớm; thay đổi theo thời gian và độ nặng" }
        - { k: LS, t: "Khởi phát do nhiễm virus, vận động, dị nguyên, thay đổi thời tiết hoặc không khí lạnh, cười, chất kích thích (khói xe, khói thuốc, mùi nặng)" }
        - { k: LS, t: "Ho nổi bật về đêm; hen dạng ho (ho, khò khè, khó thở); ho giảm khi dùng thuốc giãn PQ" }
        - { k: LS, t: "Khò khè lan tỏa hai bên: N2 mục 5.1.3 nói khò khè đơn âm nhiều tiếng gợi hen, mục 3.3.4 lại nói đa âm ở đường thở nhỏ, nguồn không thống nhất" }
        - { k: LS, t: "Cơn hen có thể phát triển trong vài phút hoặc vài giờ" }
        - { k: LS, t: "Hen nặng: co kéo cơ hô hấp phụ, nói ngắt quãng, vã mồ hôi nhiều, tri giác kích thích, kém đáp ứng điều trị tích cực; mệt nhiều, xanh tím, lơ mơ: báo động ngưng thở" }
        - { k: LS, t: "Kiểm soát (4 tuần qua): triệu chứng ban ngày > 2 lần/tuần; thức giấc đêm vì hen; thuốc cắt cơn 2 lần/tuần (theo chữ nguồn); giới hạn hoạt động. 0 = tốt, 1–2 = một phần, 3–4 = không kiểm soát" }
        - { k: LS, t: "Nguy cơ đợt cấp: triệu chứng không kiểm soát, SABA > 200 nhát/tháng, ICS không thích hợp (không kê toa, tuân trị kém, kỹ thuật hít sai), béo phì, viêm mũi xoang mạn, GERD, dị ứng thức ăn, thai kỳ, thuốc lá, dị nguyên, ô nhiễm, từng đặt NKQ hoặc nhập ICU, ≥ 1 đợt cấp nặng/12 tháng" }
        - { k: LS, t: "Nguy cơ tắc nghẽn cố định: sinh non, nhẹ cân, quá cân lúc sinh, tăng tiết đàm mạn; không dùng ICS; khói thuốc, hóa chất, bụi nghề nghiệp" }
        - { k: LS, t: "Đợt cấp: triệu chứng nặng lên so với thường ngày kèm giảm chức năng phổi (PEF, FEV1), phải đổi điều trị" }
        - { k: CLS, t: "Hô hấp ký: thường ít nhất một lần ghi nhận tắc nghẽn và đáp ứng có ý nghĩa với thuốc giãn PQ" }
        - { k: CLS, t: "Test thách thức cây PQ: chỉ định khi lâm sàng phù hợp nhưng hô hấp ký không tắc nghẽn" }
        - { k: CLS, t: "DLCO bình thường hoặc tăng" }
        - { k: CLS, t: "Nguy cơ đợt cấp qua xét nghiệm: FEV1 < 60% dự đoán, phục hồi nhiều với giãn PQ; tăng eosinophil máu, FENO tăng (hen dị ứng đang dùng ICS)" }
        - { k: CLS, t: "X quang: nhiều ca nhẹ–vừa không thấy bất thường" }
        - { k: CLS, t: "Trong cơn nặng: PEF cho biết mức co thắt PQ; tăng CO2 ít khi xuất hiện đến khi PEFR < 25% giá trị bình thường hoặc < 200 L/phút (khi không dùng thuốc ức chế hô hấp)" }
      gpq:
        - { k: LS, t: "Ho và khạc đàm ở hầu hết người bệnh; đàm nhầy, nhầy mủ, đặc, dai, thường nhiều (> 100 mL/24 giờ); để lại phân 3 lớp: bọt, nhiều nước, mủ đục" }
        - { k: LS, t: "Giãn PQ thùy trên (giãn PQ khô): ít đàm mủ nhưng hay ho ra máu; ho ra máu thường kèm đợt nhiễm khuẩn cấp (sốt, đổi tính chất ho, đàm)" }
        - { k: LS, t: "Khó thở, khò khè > 75%; đau ngực kiểu màng phổi 50%, thường trong đợt nhiễm khuẩn cấp" }
        - { k: LS, t: "Khám: ran nổ 70% (hai thì, giữa thì hít vào và thở ra, khá đặc trưng); ran rít, ran ngáy 44%; khò khè 34%; ngón tay dùi trống 3%" }
        - { k: LS, t: "Nghi ngờ khi: ho mạn; đàm nhầy mủ mỗi ngày; nhiễm khuẩn hô hấp tái đi tái lại; triệu chứng hô hấp kèm viêm khớp dạng thấp, viêm đại tràng, hoặc COPD nhiều đợt cấp và cấy có Pseudomonas ngoài đợt cấp; hen nặng kém kiểm soát; rối loạn miễn dịch; thâm nhiễm khu trú lâu dài, cải thiện chậm hoặc một phần trên X quang" }
        - { k: LS, t: "Đợt cấp: tăng đàm, tăng ho, tăng khó thở, sốt > 38°C, tăng khò khè hoặc ran, mệt lả, giảm gắng sức, giảm chức năng hô hấp, X quang đổi nghĩ nhiễm khuẩn" }
        - { k: LS, t: "Tác nhân đợt cấp: chưa nhiễm Pseudomonas: H. influenzae, S. aureus; từng nhiễm Pseudomonas: kháng thuốc cao, điển hình P. aeruginosa; bệnh cấu trúc phổi (giãn PQ): P. aeruginosa, Burkholderia cepacia, S. aureus" }
        - { k: CLS, t: "X quang ngực: đôi khi thấy hình đường ray xe lửa, chùm nho, nhẫn; có thể chỉ có thâm nhiễm khu trú lâu dài, cải thiện chậm hoặc một phần" }
        - { k: CLS, t: "Khí máu: giảm oxy rõ và nặng hơn viêm phế quản trong đợt cấp; có thể suy hô hấp tăng CO2" }
        - { k: CLS, t: "P(A-a)O2 tăng hoặc DLCO giảm: hướng bệnh đường dẫn khí nhỏ (gồm giãn PQ)" }
      khac:
        - { k: LS, t: "Vị trí tắc nghẽn: thở rít thì hít vào nghe rõ ở cổ = ngoài lồng ngực (thanh–khí quản); khò khè liên tục hai thì nghe ở cổ, trước ngực, khoảng liên bả = đường dẫn khí lớn trong lồng ngực; ran ngáy, ran rít thì thở ra lan tỏa hai phế trường = đường dẫn khí nhỏ (< 2 mm)" }
        - { k: LS, t: "Khò khè khu trú một vùng cố định: dị vật ở một nhánh PQ, u nội PQ, bất thường bẩm sinh" }
        - { k: LS, t: "Dị vật: ít gặp ở người lớn, hay ở trẻ em và người > 75 tuổi; hội chứng xâm nhập rõ, hoặc ngạt thở khi tắc hoàn toàn, hoặc sốt-ho-đàm như nhiễm trùng rồi ho mạn kéo dài, hoặc không triệu chứng" }
        - { k: LS, t: "Phản vệ: khởi phát vài phút đến vài giờ sau thức ăn, côn trùng đốt, thuốc; phát ban, phù mặt, sưng họng, phù lưỡi; thở rít, khò khè, giảm oxy; tụt HA, nhịp nhanh, ngất; đau bụng, nôn, tiêu chảy" }
        - { k: LS, t: "Viêm tiểu PQ: chủ yếu ở trẻ em (nguồn không bàn thêm)" }
        - { k: CLS, t: "X quang: thấy dị vật cản quang, khối ép khí phế quản, phế trường tăng sáng (dấu gián tiếp)" }
        - { k: CLS, t: "Đường cong lưu lượng–thể tích: phân biệt tắc nghẽn trong hay ngoài lồng ngực, thay đổi hay cố định" }
        - { k: CLS, t: "P(A-a)O2 bình thường: bằng chứng tốt cho nguyên nhân ở đường hô hấp trên ở người khò khè và suy hô hấp" }
        - { k: CLS, t: "CT: hình mosaic gợi viêm tiểu PQ tắc nghẽn (thường gặp là viêm phổi quá mẫn)" }
  - name: "Loại trừ"
    dot: red
    cells:
      copd:
        - { k: CLS, t: "FEV1/FVC sau giãn PQ ≥ 0,7: không còn giới hạn luồng khí dai dẳng, không đủ tiêu chuẩn COPD*" }
        - { k: CLS, t: "Bẫy: X quang ngực bình thường không loại trừ (nhiều ca nhẹ–vừa không thấy gì)" }
      hen:
        - { k: CLS, t: "Không có xét nghiệm loại trừ chắc chắn trong nguồn" }
        - { k: CLS, t: "Bẫy: hô hấp ký không tắc nghẽn vẫn có thể là hen (chỉ định test thách thức PQ nếu lâm sàng phù hợp)" }
        - { k: CLS, t: "Bẫy: test giãn PQ dễ dương tính hơn khi đã ngưng thuốc giãn PQ trước test (SABA ≥ 4 giờ, LABA ≥ 15 giờ)" }
        - { k: CLS, t: "Bẫy: X quang bình thường không loại trừ" }
      gpq:
        - { k: CLS, t: "Không có xét nghiệm loại trừ chắc chắn trong nguồn" }
        - { k: CLS, t: "Bẫy: X quang ngực bình thường không loại trừ; giãn PQ là nguyên nhân dễ bị bỏ lỡ trên X quang, ho ra máu tái phát mà X quang bình thường nên chụp CT ngực" }
      khac:
        - { k: CLS, t: "Dị vật, u, lao PQ, phản vệ: chưa có xét nghiệm loại trừ trong nguồn" }
        - { k: CLS, t: "X quang ngực gần bình thường: giúp loại trừ bệnh nhu mô gây khó thở (viêm phổi, lao, u phổi), hướng về tắc nghẽn hoặc thuyên tắc phổi; không loại trừ tắc nghẽn" }
note: "Dấu * là suy từ tiêu chuẩn chẩn đoán, chưa có câu nguyên văn trong hai sách, cần kiểm chứng."
```

### Màng phổi, thành ngực và thần kinh cơ

```matrix
title: "Bệnh bơm hô hấp: màng phổi, thành ngực, thần kinh-cơ"
filters: [display]
columnStyle: box
layout: { head: 78, min: 1400 }
courseLabels: { a: "Cấp tính", c: "Mạn tính", n: "Chưa rõ cấp hay mạn" }
legend: [a, c, n]
columns:
  - { id: tdmp, label: "Tràn dịch màng phổi", sub: "có tràn dịch, dịch thấm hay tiết; N1 Bảng 4 xếp vào khó thở mạn" }
  - { id: nn, label: "Nguyên nhân tràn dịch màng phổi", sub: "cận viêm, thuyên tắc, lao, ác tính, suy tim..." }
  - { id: tkmp, label: "Tràn khí màng phổi", sub: "N1 Bảng 2 (cấp) và Bảng 4 (mạn)" }
  - { id: thanh, label: "Thành ngực, thành bụng", sub: "báng bụng, gù vẹo, béo phì, thai lớn, liệt cơ hoành" }
  - { id: tkc, label: "Thần kinh-cơ", sub: "nguồn chỉ nêu tên bệnh" }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      tdmp:
        - { k: CLS, t: "X quang ngực đứng: mờ góc sườn hoành, cần ≥ 200–300 mL (phim thẳng), ≥ 50 mL (phim nghiêng); lượng rất nhiều: mờ cả nửa lồng ngực, trung thất bị đẩy sang đối bên" }
        - { k: CLS, t: "Siêu âm: khoảng echo trống, đồng nhất giữa màng phổi thành và tạng, đổi hình dạng khi thở; tốt hơn X quang trong xác định TDMP và định lượng thể tích" }
        - { k: CLS, t: "Chọc dịch (hầu hết TDMP mới phát hiện): tiêu chuẩn Light, dịch tiết khi có ≥ 1 trong 3 (protein DMP/HT > 0,5; LDH DMP/HT > 0,6; LDH DMP > 2/3 giới hạn trên LDH HT), dịch thấm khi không có tiêu chuẩn nào; nhạy 99,5% với dịch tiết, phân biệt đúng 93–96% số ca" }
        - { k: CLS, t: "Dưỡng trấp: triglycerid dịch > 110 mg/dL (dịch trắng sữa); giả dưỡng trấp: triglycerid thấp + cholesterol dịch > 200 mg/dL" }
        - { k: CLS, t: "Tràn máu màng phổi: Hct dịch / Hct máu > 0,5" }
      nn:
        - { k: CLS, t: "Một số bệnh có thể xác định chỉ bằng phân tích dịch màng phổi (nguồn không nói bệnh nào)" }
        - { k: CLS, t: "Sinh thiết màng phổi (xuyên thành ngực, mù hoặc dưới hướng dẫn siêu âm, CT) hoặc nội soi màng phổi, nội soi lồng ngực: lấy mô khi chưa rõ nguyên nhân hoặc nghi ác tính" }
        - { k: CLS, t: "Vi sinh dịch (Gram, cấy, AFB, cấy lao): xác định nhiễm trùng khoang màng phổi, tác nhân, kháng sinh đồ" }
        - { k: CLS, t: "Mesothelin: xác định mesothelioma khi tế bào học nghi ngờ (nguồn không nêu ngưỡng)" }
        - { k: CLS, t: "Amylase dịch: xác định nguyên nhân bệnh tụy, vỡ thực quản (nguồn không nêu ngưỡng)" }
      tkmp:
        - { k: CLS, c: a, t: "X quang ngực: phát hiện TKMP; thấy được khi lượng khí đủ nhiều" }
      thanh:
        - { k: CLS, c: c, t: "Báng bụng: siêu âm bụng là tiêu chuẩn vàng, thấy được khoảng 100 mL, không xâm lấn, ít tốn kém" }
        - { k: CLS, c: c, t: "Báng bụng: chọc dò dịch khẳng định chắc chắn có báng; SAAG ≥ 1,1 g/dL = liên quan tăng áp cửa (chính xác 97%), < 1,1 g/dL = không liên quan" }
        - { k: CLS, c: c, t: "Báng bụng: CT bụng nhạy và chuyên cao nhưng tốn kém, không là hàng đầu" }
        - { k: CLS, c: c, t: "Gù vẹo cột sống, béo phì nhiều, thai lớn, thoát vị thành bụng, tăng áp lực ổ bụng, liệt cơ hoành: nguồn chưa nêu xét nghiệm khẳng định" }
      tkc: "chưa nêu trong nguồn"
  - name: "Đặc điểm"
    dot: gray
    cells:
      tdmp:
        - { k: LS, c: c, t: "N1 Bảng 4 liệt kê TDMP trong nguyên nhân khó thở mạn; N2 Bài 7 không phân cấp hay mạn riêng cho TDMP" }
        - { k: LS, t: "Có thể không triệu chứng (lượng ít, không bệnh phổi nền; TDMP lành tính do asbestos, viêm đa khớp dạng thấp); triệu chứng chính là khó thở, đau ngực, ho nhưng không đặc hiệu" }
        - { k: LS, t: "Khó thở do chèn ép phổi, giảm giãn nở lồng ngực, cơ hoành bị đè thấp; tương xứng lượng dịch nhưng chịu ảnh hưởng bệnh tim phổi đồng mắc" }
        - { k: LS, t: "Thường khó thở khi: dịch rất nhiều (cả nửa lồng ngực); nhiều (quá nửa, phổi bình thường); trung bình (1/3–1/2) + phổi bệnh; ít (< 1/3) + bệnh phổi nền nặng" }
        - { k: LS, t: "Lượng nhiều: đẩy trung thất sang đối bên, đè cơ hoành, phồng khoang liên sườn cùng bên, chèn ép phổi (trừ khi có tắc PQ gây xẹp phổi hoặc cố định trung thất)" }
        - { k: LS, t: "Đau ngực kiểu màng phổi: như dao đâm, một bên, tăng khi thở sâu, ho, hắt hơi; ép thành ngực giảm đau nhưng không phân biệt được với gãy xương sườn" }
        - { k: LS, t: "Vị trí đau: màng phổi sườn: khu trú, ấn đau, tăng nhạy cảm da; màng phổi cơ hoành (bên, trước, sau): lan ngực thấp, lưng, bụng; trung tâm cơ hoành: đau quy chiếu vai (C4)" }
        - { k: LS, t: "Đau âm ỉ, mơ hồ hơn kiểu màng phổi: gợi bệnh lý màng phổi ác tính; đau ngực (kiểu màng phổi hay không) gợi màng phổi bị ảnh hưởng, có thể dịch tiết" }
        - { k: LS, t: "Ho khan (màng phổi viêm; phổi bị ép làm thành PQ chạm nhau); tính chất ho đổi theo nguyên nhân" }
        - { k: LS, t: "Khám: 250–300 mL khó phát hiện; ~500 mL gõ đục, giảm rung thanh, giảm rì rào so với đối bên; > 1.000 mL: khoang liên sườn hết co lõm thì hít vào, hơi phồng, giảm giãn nở cùng bên, mất âm phế bào, dê kêu" }
        - { k: LS, t: "Cọ màng phổi: cuối thì hít vào–đầu thì thở ra, đau khu trú khi thở, giảm khi nín thở; hay gặp khi lượng dịch giảm (tự nhiên hoặc sau điều trị)" }
        - { k: LS, t: "Nhạy / đặc hiệu / LR+ / LR−: giảm giãn nở một bên 74/91/8,14/0,29; giảm rung thanh 82/86/5,67/0,21; gõ đục 89/81/4,82/0,13; giảm hoặc mất phế âm 88/83/5,24/0,15; cọ màng phổi 5/99/3,88/0,96" }
        - { k: LS, t: "Hội chứng 3 giảm không đặc hiệu: cơ hoành nâng cao một bên, xẹp cả thùy, u phổi lớn ngoại biên, dày màng phổi, u thành ngực cũng gây ra" }
        - { k: LS, t: "Dấu hiệu bệnh nguyên khi khám: tim to, TM cảnh nổi, phù chân (suy tim); dấu bệnh khớp, nốt dưới da (viêm đa khớp dạng thấp); đau bụng (bệnh dưới hoành); báng bụng nhiều (xơ gan, báng ngực); ngón tay dùi trống + HC Horner (ung thư phổi); hạch to (lymphoma, ung thư di căn, lao)" }
        - { k: CLS, t: "X quang: dạng lớp (song song mặt bên phổi); kén (khu trú, kể cả rãnh liên thùy); dưới phổi (đỉnh vòm hoành lệch 1/3 ngoài; bên trái: bóng hơi dạ dày cách bờ cơ hoành > 7 mm)" }
        - { k: CLS, t: "X quang nằm: nửa lồng ngực trắng hơn, vẫn thấy mạch máu phổi, cần ≥ 200 mL" }
        - { k: CLS, t: "Siêu âm: hướng dẫn chọc dò, dẫn lưu, nội soi màng phổi; tăng thành công, giảm TKMP và chọc phải tạng; dịch thấm thường tự do, không vách, không hồi âm; dịch tiết có hồi âm, vách hóa; nhạy hơn CT phát hiện vách hóa cận viêm" }
        - { k: CLS, t: "Siêu âm gợi ung thư: dày màng phổi thành và tạng, dày cơ hoành, nốt trên cơ hoành; phân biệt TDMP dưới phổi với tụ dịch dưới hoành hoặc liệt cơ hoành" }
        - { k: CLS, t: "Số tế bào: dịch tiết thường > 1.000/mL; dịch thấm thường < 1.000/mL" }
        - { k: CLS, c: a, t: "Neutrophil ưu thế: quá trình cấp tính ảnh hưởng bề mặt màng phổi (viêm phổi, thuyên tắc phổi)" }
        - { k: CLS, c: c, t: "Lympho ưu thế: quá trình mạn tính (thường gặp ung thư, lao)" }
        - { k: CLS, t: "Eosinophil ≥ 10%: gợi máu, khí trong khoang màng phổi hoặc bệnh ác tính" }
        - { k: CLS, t: "pH dịch giảm: nhiễm trùng màng phổi và các bệnh làm giảm pH (đo bằng máy khí máu); glucose dịch < 60 mg/dL hoặc DMP/HT < 0,5: cận viêm, mủ, vỡ thực quản, thấp, lao, ung thư" }
        - { k: CLS, t: "Xét nghiệm khuyến cáo cho hầu hết TDMP: pH, glucose, protein, LDH, tế bào, vi sinh; thêm cellblock nếu nghi ác tính" }
        - { k: CLS, t: "Không cần chọc nếu chẩn đoán chắc (suy tim sung huyết, lượng rất ít do viêm màng phổi virus); lâm sàng xấu đi hoặc không điển hình thì không trì hoãn" }
      nn:
        - { k: LS, c: a, t: "Cận viêm phổi, mủ màng phổi: ho đàm mủ gợi viêm phổi, nên nghi TDMP cận viêm hoặc tràn mủ; là biến chứng thường gặp của viêm phổi và là nguyên nhân viêm phổi không đáp ứng điều trị nội khoa; chọc dịch trong 24 giờ để can thiệp ngoại khoa kịp thời" }
        - { k: CLS, c: a, t: "Cận viêm, mủ: neutrophil ưu thế; pH dịch giảm; glucose dịch thấp; cấy, Gram dịch; ADA cũng có thể tăng" }
        - { k: LS, c: a, t: "Thuyên tắc phổi: khó thở mới khởi phát ở người gãy chân bó bột gợi ý; ho ra máu gợi ung thư phổi, thuyên tắc phổi hoặc lao; dịch có thể thấm hoặc tiết (N2 Bảng 7.3)" }
        - { k: LS, c: c, t: "Lao: ho ra máu, đổ mồ hôi đêm, hạch to gợi ý (cùng lymphoma, ung thư)" }
        - { k: CLS, c: c, t: "Lao: dịch tiết, lympho ưu thế, glucose có thể thấp; ADA > 40 U/L + dịch tiết + lympho ưu thế: khả năng cao lao; IFN-γ dịch tăng, giúp phân biệt lao với không lao; AFB và cấy lao" }
        - { k: CLS, t: "ADA cũng tăng trong mủ màng phổi, cận viêm, một số ung thư: ADA cao chưa đủ phân biệt lao" }
        - { k: LS, c: c, t: "Ác tính: đau ngực âm ỉ mơ hồ; công nhân đóng tàu > 20 năm, TDMP một bên: asbestos lành tính và/hoặc ung thư màng phổi nguyên phát; đổ mồ hôi đêm: lymphoma, lao, mesothelioma; ngón tay dùi trống + HC Horner: ung thư phổi" }
        - { k: CLS, c: c, t: "Ác tính: lympho hoặc eosinophil ≥ 10%; glucose dịch thấp; 1–10% ra dịch thấm theo Light; cellblock, mesothelin, sinh thiết màng phổi" }
        - { k: LS, c: n, t: "Suy tim: khó thở tư thế, kịch phát về đêm, phù ngoại vi, giảm gắng sức; xơ gan: báng bụng nhiều, báng ngực" }
        - { k: CLS, c: n, t: "Suy tim: NT-proBNP (huyết thanh hay dịch); dịch > 1.500 pg/mL gợi ý dịch thấm do suy tim" }
        - { k: LS, c: n, t: "Vỡ thực quản: sau nong thực quản, nôn ói nặng, đau thượng vị hoặc ngực thấp, hoặc chấn thương ngực nặng; glucose dịch thấp, amylase dịch (xem hàng Khẳng định)" }
        - { k: LS, c: n, t: "Khác (nguồn chỉ nêu tên): lupus, viêm đa khớp dạng thấp, suy thận mạn; thuốc: bromocriptin, dantrolen, nitrofurantoin, mitomycin, practolol, procarbazin, methotrexat, mesalamin, isotretinoin" }
      tkmp:
        - { k: LS, c: a, t: "Khó thở đột ngột + đau ngực kiểu màng phổi một bên khởi phát đột ngột; cường độ đau đạt đỉnh ngay từ đầu; suy hô hấp khởi phát đột ngột gợi thuyên tắc phổi hoặc TKMP tự phát" }
        - { k: LS, c: a, t: "Tự phát: thường người trẻ khoảng 20 tuổi; nguy cơ: hút thuốc, tiền căn gia đình, hội chứng Marfan (nam, trẻ, cao, gầy)" }
        - { k: LS, c: a, t: "Thứ phát bệnh phổi: COPD, xơ nang, lao phổi, AIDS kèm viêm phổi Pneumocystis jiroveci" }
        - { k: LS, c: a, t: "Chấn thương và đặt catheter TM trung tâm: nguyên nhân thường gặp; khó thở có thể xuất hiện sau ngày chấn thương" }
        - { k: LS, c: a, t: "TKMP đơn giản có thể thành TKMP áp lực, nguy hiểm tính mạng: nhịp nhanh, tụt HA" }
        - { k: LS, c: a, t: "Khám: âm phế bào giảm bên TKMP (rì rào giảm cũng gặp ở COPD, hen nặng, TKMP áp lực, tràn máu màng phổi)" }
        - { k: LS, c: c, t: "TKMP cũng có tên trong nguyên nhân khó thở mạn (N1 Bảng 4), nguồn chưa mô tả thêm" }
        - { k: CLS, c: a, t: "Siêu âm: đánh giá nhanh nguyên nhân nguy hiểm gồm chèn ép tim, TKMP, TDMP lượng nhiều (nguồn ghi 'siêu âm bụng'); siêu âm phổi phát hiện sớm TKMP là biến chứng viêm phổi" }
        - { k: CLS, c: a, t: "TKMP là biến chứng của chọc dò màng phổi; siêu âm hướng dẫn giảm nguy cơ này" }
      thanh:
        - { k: LS, c: c, t: "Gù vẹo cột sống, béo phì nhiều, thai lớn, thoát vị thành bụng, tăng áp lực ổ bụng, liệt cơ hoành: nguồn chỉ nêu tên trong nguyên nhân khó thở mạn (N1 Bảng 4)" }
        - { k: LS, c: c, t: "Cơ chế bơm hô hấp: cảm giác «tăng gắng sức để thở»; lồng ngực kém đàn hồi (gù vẹo) phải gắng sức hơn bình thường để đưa khí vào phổi; bệnh lý lồng ngực: không hít sâu được, không hài lòng khi hít thở, giới hạn thể tích khí lưu thông" }
        - { k: LS, t: "Tự chấm mức khó thở (thang 1–10): phụ nữ có thai thường 5, trong khi hen, COPD, suy tim mất bù thường 7" }
        - { k: LS, t: "Khó thở nằm cũng gặp ở người béo bụng, báng bụng, bệnh phổi" }
        - { k: LS, c: c, t: "Báng bụng ít: thường không triệu chứng; trung bình: bụng to, dây lưng hoặc quần áo chật, tăng cân; nhiều và nhanh: căng tức bụng, khó thở, thoát vị bẹn hoặc rốn, khó tiêu, ợ nóng (tăng áp lực ổ bụng)" }
        - { k: LS, c: c, t: "Khám báng: lượng ít gõ không phát hiện; ~2 L gõ đục vùng thấp; > 1.500 mL vùng đục di chuyển (+), sóng vỗ (+) (mỡ mạc treo có thể giả sóng vỗ: chặn bằng bờ trụ bàn tay giữa bụng); nhiều: rốn lồi, mất nếp nhăn quanh rốn, bụng bè hai bên khi nằm; < 120 mL: dấu vũng nước" }
        - { k: LS, c: c, t: "Phân độ báng (IAC): độ 1 chỉ thấy trên siêu âm; độ 2 bụng to cân đối vừa; độ 3 căng to" }
        - { k: LS, c: c, t: "Phân biệt nang buồng trứng: nghiệm pháp cây thước, thước nằm yên = báng bụng, thước chuyển động theo nhịp động mạch chủ = nang buồng trứng" }
        - { k: LS, c: c, t: "Nguyên nhân báng: tăng áp cửa (xơ gan, viêm gan rượu, suy gan cấp, tắc TM trên gan, suy tim, VMNT co thắt, chạy thận nhân tạo); giảm albumin (hội chứng thận hư, ruột mất protein, suy dinh dưỡng); bệnh màng bụng (nhiễm trùng, ác tính, thẩm phân phúc mạc, tăng bạch cầu ái toan); khác (dưỡng trấp, tụy, chấn thương niệu quản); ~5% có > 1 nguyên nhân" }
        - { k: LS, t: "Liệt cơ hoành: nguồn nhắc cơ hoành nâng cao một bên có thể gây đủ dấu hiệu giống TDMP (3 giảm)" }
        - { k: LS, t: "Chấn thương cổ, ngực, bụng: khó thở có thể không xuất hiện đúng ngày chấn thương" }
        - { k: CLS, c: c, t: "Chọc dịch báng: chẩn đoán (báng mới chưa rõ nguyên nhân, nghi viêm phúc mạc nguyên phát) và điều trị (căng tức, suy hô hấp, báng trơ); chống chỉ định tuyệt đối: DIC" }
        - { k: CLS, c: c, t: "SAAG + protein dịch: cao + cao: suy tim, VMNT co thắt, Budd-Chiari sớm; cao + thấp: xơ gan, viêm gan rượu, suy gan tối cấp, Budd-Chiari muộn; thấp + cao: lao, ung thư màng bụng, báng do tụy, viêm thanh mạc; thấp + thấp: hội chứng thận hư" }
        - { k: CLS, c: c, t: "Bạch cầu dịch: đa nhân ≥ 250/mm³ (thường > 70%): viêm phúc mạc nhiễm khuẩn nguyên phát; lympho ưu thế: lao, ung thư màng bụng" }
        - { k: CLS, c: c, t: "Dịch trắng sữa: dưỡng trấp (triglycerid > 200 mg/dL, thường > 1.000); amylase dịch > 2.000 UI/L (gấp ~6 huyết thanh): viêm tụy; dịch nâu sậm + bilirubin dịch > huyết thanh: thủng túi mật hoặc ống tiêu hóa" }
      tkc:
        - { k: LS, c: c, t: "Xơ hóa cột bên teo cơ, rối loạn hoặc liệt dây thần kinh hoành, khiếm khuyết men glycolytic (McArdle), bệnh lý ti thể, viêm đa cơ, viêm da cơ: nguồn chỉ nêu tên trong nguyên nhân khó thở mạn (N1 Bảng 4)" }
        - { k: LS, c: n, t: "Nhược cơ, Guillain-Barré: nguồn nêu làm ví dụ ở phần cơ chế, không xếp cấp hay mạn" }
        - { k: LS, t: "Cơ chế: phải gắng sức gần như tối đa để hít vào nhằm tạo đủ áp suất âm trong lồng ngực; mô tả: «tăng gắng sức để thở»" }
        - { k: LS, t: "Tự chấm mức khó thở (thang 1–10) thường khoảng 5" }
        - { k: CLS, t: "Chưa nêu xét nghiệm đặc trưng trong nguồn" }
  - name: "Loại trừ"
    dot: red
    cells:
      tdmp:
        - { k: CLS, t: "Không có xét nghiệm loại trừ chắc chắn có hay không có TDMP" }
        - { k: CLS, t: "Không thỏa tiêu chuẩn Light nào: xếp dịch thấm, ít nghĩ dịch tiết (nhạy 99,5%)" }
        - { k: CLS, t: "Bẫy: 1–10% TDMP ác tính vẫn ra dịch thấm theo Light" }
        - { k: CLS, t: "Bẫy: 15–20% suy tim, xơ gan (nhất là sau lợi tiểu) thỏa Light dịch tiết; chênh protein HT–dịch > 3,1 g/dL hoặc albumin HT–dịch > 1,2 g/dL thì xếp lại dịch thấm" }
        - { k: CLS, t: "Bẫy: X quang thẳng cần ≥ 200–300 mL mới mờ góc sườn hoành (siêu âm xác định tốt hơn X quang)" }
      nn:
        - { k: CLS, t: "Không có xét nghiệm loại trừ chắc chắn" }
        - { k: CLS, t: "Bẫy: nghi ác tính trên lâm sàng hoặc tế bào học thì vẫn cần mô học; nguồn không nêu độ nhạy tế bào học dịch màng phổi nên tế bào học âm tính chưa đủ loại trừ*" }
      tkmp:
        - { k: CLS, c: a, t: "Không có xét nghiệm loại trừ chắc chắn" }
        - { k: CLS, c: a, t: "Bẫy: nguồn chỉ nói X quang thấy TKMP khi khí đủ nhiều; X quang bình thường chưa chắc loại trừ lượng ít*" }
      thanh:
        - { k: CLS, c: c, t: "Không có xét nghiệm loại trừ chắc chắn" }
        - { k: CLS, c: c, t: "Bẫy: tế bào học dịch báng có độ nhạy 58–75% với ác tính, âm tính không loại trừ" }
        - { k: CLS, c: c, t: "Bẫy: protein dịch báng phân thấm/tiết ít giá trị lâm sàng (dùng SAAG); protein dịch < 1 g/dL: nguy cơ cao viêm phúc mạc nhiễm khuẩn nguyên phát" }
      tkc: "chưa nêu trong nguồn"
note: "Dấu * là suy từ nguồn, chưa có câu nguyên văn, cần kiểm chứng. Không tìm thêm nguồn ngoài cho bảng này theo yêu cầu."
```

### Tim (màng ngoài tim)

```matrix
title: "Bệnh tim và màng ngoài tim"
filters: [display]
columnStyle: box
layout: { head: 78, min: 1600 }
courseLabels: { a: "Cấp tính", c: "Mạn tính", n: "Chưa rõ cấp hay mạn" }
legend: [a, c, n]
columns:
  - { id: st, label: "Suy tim", sub: "cấp mất bù và mạn" }
  - { id: vc, label: "Hội chứng vành cấp", sub: "Cấp tính" }
  - { id: vm, label: "Hội chứng vành mạn", sub: "Mạn tính" }
  - { id: mnt, label: "Màng ngoài tim", sub: "chèn ép cấp; tràn dịch, co thắt mạn" }
  - { id: van, label: "Van, vách, cơ tim hạn chế", sub: "Mạn tính" }
  - { id: nhip, label: "Rối loạn nhịp", sub: "N1 Bảng 4 xếp mạn" }
  - { id: mon, label: "Suy mòn thể lực", sub: "Mạn tính" }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      st:
        - { k: CLS, t: "Định nghĩa toàn cầu 2021: triệu chứng, dấu hiệu do bất thường cấu trúc, chức năng tim + tăng peptid lợi niệu natri hoặc bằng chứng khách quan sung huyết phổi, hệ thống (N2 Bài 3)" }
        - { k: CLS, t: "Task Force 1995: hội chứng suy tim + bệnh gây suy tim + siêu âm, BNP ủng hộ + đáp ứng điều trị (trừ suy tim trơ) (N2 Bài 3)" }
        - { k: CLS, t: "ESC 2021, VN 2022: NT-proBNP ≥ 125 hoặc BNP ≥ 35 pg/mL, rồi siêu âm tim bất thường = khẳng định; EF ≤ 40% giảm, 41–49% giảm nhẹ, ≥ 50% bảo tồn (N2 Sơ đồ 3.2)" }
        - { k: CLS, t: "EF bảo tồn cần bằng chứng khách quan: khối cơ thất trái ≥ 95 (nữ), ≥ 115 g/m2 (nam); bề dày tương đối > 0,42; nhĩ trái > 34 (xoang), > 40 mL/m2 (rung nhĩ); E/e' > 9; NT-proBNP > 125 (xoang), > 365 (rung nhĩ); áp lực ĐMP tâm thu > 35 mmHg; vận tốc hở ba lá > 2,8 m/s (N2 Bảng 3.5)" }
        - { k: CLS, c: a, t: "Khó thở cấp: NT-proBNP > 450 (< 50 tuổi), > 900 (50–75), > 1.800 pg/mL (> 75); nhạy 90%, đặc hiệu 84%, PPV 88% (N2 Bảng 3.8)" }
        - { k: CLS, t: "ESC 2005 (suy tim tâm thu): triệu chứng + tổn thương cấu trúc hoặc rối loạn chức năng tim lúc nghỉ; đáp ứng điều trị khi còn nghi ngờ (N1 Bảng 5)" }
      vc:
        - { k: CLS, c: a, t: "Nhồi máu cơ tim (định nghĩa toàn cầu IV): troponin tăng và/hoặc giảm, ≥ 1 trị số > bách phân vị 99 + ≥ 1: triệu chứng thiếu máu cục bộ, ECG đổi mới, sóng Q, hình ảnh mất cơ tim sống hoặc rối loạn vận động vùng mới, huyết khối mạch vành (N2 Bài 4)" }
        - { k: CLS, c: a, t: "ECG ST chênh lên ở 2 chuyển đạo liên tiếp: ≥ 0,1 mV (trừ V2, V3); V2–V3 ≥ 0,2 (nam ≥ 40 tuổi), ≥ 0,25 (nam < 40), ≥ 0,15 mV (nữ) (N2 Bảng 4.3)" }
        - { k: CLS, c: a, t: "Chụp mạch vành và buồng thất trái: xác định chắc chắn nhồi máu cơ tim cấp và ảnh hưởng lên thất trái (N2 Bài 4)" }
      vm:
        - { k: CLS, c: c, t: "Lâm sàng không loại trừ được: thăm dò chức năng không xâm lấn hoặc CT động mạch vành để xác định (N2 Bài 5)" }
        - { k: CLS, c: c, t: "Chụp mạch vành xâm lấn + FFR: khi nguy cơ cao, triệu chứng nặng không đáp ứng thuốc; FFR ≤ 0,8 là nguy cơ cao (N2 Bài 5)" }
        - { k: CLS, c: c, t: "Co thắt mạch vành: ST chênh thoáng qua trong cơn (ECG, Holter); chụp mạch loại trừ hẹp cố định (N2 Bài 5)" }
        - { k: CLS, c: c, t: "Bệnh vi mạch: thiếu máu cơ tim trên thăm dò + không hẹp hoặc hẹp nhẹ–vừa + rối loạn chức năng vi mạch (N2 Bài 5)" }
      mnt:
        - { k: CLS, c: a, t: "Chèn ép tim: siêu âm thấy dịch màng ngoài tim và đè sụp thất phải thì tâm trương" }
        - { k: CLS, c: c, t: "Tràn dịch màng ngoài tim: siêu âm tim thấy lớp dịch" }
        - { k: CLS, c: c, t: "Co thắt: CT ngực, cộng hưởng từ tim, thông tim phải và trái (xét nghiệm đặc hiệu, nguồn không nêu tiêu chuẩn) (N2 Bảng 3.11)" }
      van:
        - { k: CLS, c: c, t: "Siêu âm tim: chẩn đoán xác định bệnh van, nguyên nhân, độ nặng, biến chứng (N2 Bài 1)" }
        - { k: CLS, c: c, t: "Shunt, tim bẩm sinh: cộng hưởng từ tim; cơ tim hạn chế: cộng hưởng từ tim, xét nghiệm gen (N2 Bảng 3.11, không nêu tiêu chuẩn)" }
      nhip:
        - { k: CLS, t: "ECG 12 chuyển đạo hoặc Holter ghi được rối loạn nhịp (chưa chứng minh là nguyên nhân khó thở)*" }
        - { k: CLS, t: "Thăm dò điện sinh lý: chẩn đoán cơ chế và vị trí, kèm điều trị (N1 Bài 2)" }
      mon:
        - { k: CLS, c: c, t: "Không có xét nghiệm khẳng định trong nguồn" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      st:
        - { k: LS, c: c, t: "Thường gặp ở người khó thở > 65 tuổi; nguyên nhân hàng đầu: bệnh mạch vành, tăng huyết áp; châu Á còn có tim hậu thấp" }
        - { k: LS, c: c, t: "Khó thở gắng sức → khó thở khi nằm (giảm khi ngồi, kê cao gối; ho đêm) → Cheyne-Stokes khi tiến triển" }
        - { k: LS, c: a, t: "Kịch phát về đêm: 1–3 giờ sau ngủ, ho, khò khè kéo dài dù đã ngồi (hen tim); nặng nhất: phù phổi cấp, bọt hồng" }
        - { k: LS, c: a, t: "Yếu tố thúc đẩy CHAMPIT: hội chứng vành cấp, tăng huyết áp, rối loạn nhịp, biến chứng cơ học, thuyên tắc phổi, nhiễm trùng, chèn ép tim; thêm không tuân trị, thuốc, stress (N2 Bài 3)" }
        - { k: LS, t: "Framingham (dùng trong nghiên cứu): ≥ 2 chính, hoặc 1 chính + 2 phụ. Chính: kịch phát về đêm hoặc khó thở nằm, TM cảnh nổi, ran phổi, tim to, phù phổi cấp, T3, áp lực TM > 16 cmH2O, phản hồi gan–cảnh. Phụ: phù mắt cá, ho đêm, khó thở gắng sức, gan to, tràn dịch màng phổi, dung tích sống giảm 1/3, nhịp > 120 (N2 Bài 3)" }
        - { k: LS, t: "LR+ / LR−: T3 11/0,88; phản hồi bụng–cảnh 6,4/0,79; mỏm lệch 5,8; tiền sử suy tim 5,8/0,45; nhịp > 100 5,5; TM cảnh nổi 5,1/0,66; khó thở gắng sức 1,3/0,48 (N2 Bảng 3.4)" }
        - { k: LS, t: "Độ nặng NYHA I–IV (I không giới hạn, IV khó thở khi nghỉ); giai đoạn ACC/AHA A–D (N2 Bài 3)" }
        - { k: CLS, t: "BNP > 500 pg/mL rất gợi ý (giá trị tiên đoán dương > 90%); 100–500 không phân biệt được" }
        - { k: CLS, t: "Peptid tăng theo tuổi, suy thận, rung nhĩ, thuyên tắc phổi, COPD, nhiễm khuẩn nặng, thiếu máu; thấp giả ở béo phì, sau điều trị (N1 Bài 3; N2 Bảng 3.9)" }
        - { k: CLS, t: "ECG bất thường (rung nhĩ, sóng Q, tăng gánh thất trái, QRS rộng): tăng khả năng suy tim (N2 Bảng 3.10)" }
        - { k: CLS, c: a, t: "X quang: bóng tim to, sung huyết, tái phân bố tuần hoàn phổi, Kerley B, tràn dịch; siêu âm phổi nhạy hơn" }
      vc:
        - { k: LS, c: a, t: "Người lớn tuổi có thể chỉ khó thở, hay bị bỏ sót" }
        - { k: LS, c: a, t: "Đau ngực khi nghỉ > 20 phút, hoặc mới xuất hiện dữ dội (≥ CCS III), hoặc tăng dần; đáp ứng kém nitroglycerin; vã mồ hôi, buồn nôn (N2 Bài 4)" }
        - { k: LS, c: a, t: "Khám thường ít giúp; T4 hay gặp; T3 = nhồi máu rộng; âm thổi tâm thu mới (N2 Bài 4)" }
        - { k: LS, c: a, t: "Killip (tử vong 30 ngày): I bình thường 5,1%; II ran < 1/2 phổi, TM cảnh nổi, có thể T3 13,6%; III phù phổi cấp 32,2%; IV choáng tim 57,8% (N2 Bảng 4.5)" }
        - { k: LS, c: a, t: "Biến chứng gây khó thở: suy bơm, rối loạn nhịp, hở hai lá, thủng vách liên thất, vỡ thành tự do gây chèn ép (N2 Bài 4)" }
        - { k: CLS, c: a, t: "3 thể: ST chênh lên (troponin động học); không ST chênh lên (động học); đau thắt ngực không ổn định (không động học) (N2 Bảng 4.4)" }
        - { k: CLS, c: a, t: "Troponin phát hiện sau 2–4 giờ; thay đổi có ý nghĩa: > 20% nếu trị số đầu > bách phân vị 99, > 50% nếu ≤ bách phân vị 99, trong 3–6 giờ (N2 Bài 4)" }
        - { k: CLS, c: a, t: "Lưu đồ 0h/1h, hs-cTnT Roche: ≥ 52 ng/L* hoặc thay đổi 1 giờ ≥ 5 thì nhập CCU (N2 Bài 4)" }
        - { k: CLS, c: a, t: "Siêu âm: rối loạn vận động vùng xuất hiện rất sớm; CK-MB về bình thường sớm, giúp phát hiện tái nhồi máu (N2 Bài 4)" }
        - { k: CLS, c: a, t: "Troponin cũng tăng ở viêm cơ tim, suy thận mạn giai đoạn cuối, thuyên tắc phổi, nhiễm trùng huyết" }
      vm:
        - { k: LS, c: c, t: "Mảng xơ vữa hẹp ≥ 50% có thể gây triệu chứng, thường khi ≥ 70%: đau ngực hoặc khó thở khi gắng sức, giảm khi nghỉ (N2 Bài 5)" }
        - { k: LS, c: c, t: "Đau thắt sau xương ức, < 20 phút, giảm khi nghỉ hoặc dùng nitrat; phân độ CCS I–IV. Có người chỉ khó thở (tương đương đau ngực) hoặc thiếu máu im lặng (N2 Bài 5)" }
        - { k: LS, c: c, t: "Xác suất tiền nghiệm khi triệu chứng là khó thở (nam / nữ): 30–39 tuổi 0/3%; 40–49 12/3%; 50–59 20/9%; 60–69 27/14%; ≥ 70 32/12% (N2 Bảng 5.4)" }
        - { k: CLS, c: c, t: "ECG nghỉ: ST chênh xuống, T dẹt hoặc âm sâu, sóng Q, block nhánh trái (N2 Bài 5)" }
        - { k: CLS, c: c, t: "Nhạy / đặc hiệu: ECG gắng sức 45–50/85–90; siêu âm gắng sức thể lực 80–85/80–88; SPECT thể lực 73–92/63–87; PET thuốc giãn mạch 81–97/74–91; CT mạch vành 95–99/64–83% (N2 Bảng 5.5)" }
      mnt:
        - { k: LS, c: a, t: "Chèn ép tim: sau chấn thương, ác tính, urê huyết cao, nhiễm trùng; tụt HA, TM cảnh nổi, tim mờ (đôi khi không đủ), mạch nghịch" }
        - { k: LS, c: c, t: "Tràn dịch, co thắt: nguyên nhân khó thở mạn; co thắt có thể gây báng bụng, tràn dịch màng phổi dịch thấm" }
        - { k: CLS, c: a, t: "ECG: nhịp nhanh xoang, điện thế thấp, hiếm hơn là so le điện thế; X quang: bóng tim to" }
      van:
        - { k: LS, c: c, t: "Khó thở gắng sức, nặng dần đến kịch phát về đêm, phải ngồi; tăng khi sốt, viêm phổi, stress, giao hợp, có thai, rung nhĩ nhanh (N2 Bài 1)" }
        - { k: LS, c: c, t: "Hẹp hai lá (chủ yếu hậu thấp): T1 đanh, clac mở van, rù tâm trương ở mỏm, ho ra máu. Hở hai lá: thổi tâm thu ở mỏm lan nách (N2 Bài 1)" }
        - { k: LS, c: c, t: "Hẹp chủ: thổi tâm thu liên sườn 2 phải lan cổ, đau ngực, ngất khi gắng sức. Hở chủ: thổi tâm trương liên sườn 3 trái, hiệu áp rộng (N2 Bài 1)" }
        - { k: LS, c: a, t: "Âm thổi mới trong nhồi máu cơ tim: hở hai lá cấp, thông liên thất (biến chứng cơ học)" }
        - { k: CLS, c: c, t: "ECG: lớn nhĩ trái, rung nhĩ, phì đại thất; X quang: bóng tim to, lớn buồng tim, tăng tuần hoàn phổi (N2 Bài 1)" }
      nhip:
        - { k: LS, t: "Nhịp nhanh, chậm, không đều: phản ứng với bệnh nền, hoặc chính là bệnh gây khó thở (suy tim kèm rung nhĩ)" }
        - { k: LS, c: a, t: "Yếu tố thúc đẩy suy tim mất bù thường gặp" }
        - { k: LS, t: "Hồi hộp; ngất, tiền ngất là dấu báo động (N1 Bài 2)" }
        - { k: CLS, t: "Holter 24 giờ, có thể cần 48 giờ đến 1–2 tuần (N1 Bài 2)" }
      mon:
        - { k: LS, c: c, t: "Tĩnh tại hàng tháng, hay gặp ở bệnh tim phổi mạn; khó thở khi làm việc thường; «thở nặng nề», «cần hít thở thêm»" }
        - { k: CLS, t: "Chưa rõ chẩn đoán: nghiệm pháp gắng sức tim phổi" }
  - name: "Loại trừ"
    dot: red
    cells:
      st:
        - { k: CLS, t: "BNP < 35 hoặc NT-proBNP < 125 pg/mL (N2 Bảng 3.10)" }
        - { k: CLS, c: a, t: "Cấp cứu: BNP < 100 pg/mL, giá trị tiên đoán âm > 90% (N1 Bài 3)" }
        - { k: CLS, t: "ECG bình thường: ít khả năng suy tim, không phải loại trừ chắc (N2 Bảng 3.10)" }
        - { k: CLS, t: "Bẫy: dưới điểm cắt NT-proBNP theo tuổi chỉ có NPV 66%; 20% suy tim mất bù không thấy trên X quang; peptid thấp giả ở béo phì" }
      vc:
        - { k: CLS, c: a, t: "Men tim lặp lại nhiều lần bình thường: giúp loại trừ nhồi máu cơ tim cấp, không loại trừ đau thắt ngực không ổn định*" }
        - { k: CLS, c: a, t: "Lưu đồ 0h/1h, hs-cTnT Roche: 0h < 5, hoặc < 12 ng/L* và thay đổi 1 giờ < 3: nhóm loại trừ (lưu đồ cho đau ngực) (N2 Bài 4)" }
        - { k: CLS, c: a, t: "Bẫy: 20% NMCT có ECG ban đầu bình thường; men tim lần đầu thường bình thường" }
      vm:
        - { k: CLS, c: c, t: "CT mạch vành âm tính: nhạy 95–99%, đáng tin nhất để loại trừ hẹp tắc nghẽn*" }
        - { k: CLS, c: c, t: "Bẫy: ECG gắng sức nhạy 45–50%, ECG nghỉ khoảng 20% (N1 Bài 1): bình thường không loại trừ" }
        - { k: CLS, c: c, t: "Bẫy: không hẹp đáng kể không loại trừ bệnh vi mạch, co thắt mạch vành (N2 Bài 5)" }
      mnt:
        - { k: CLS, t: "Siêu âm tim không thấy dịch: ít nghĩ chèn ép, tràn dịch*" }
        - { k: CLS, c: c, t: "Co thắt: không có xét nghiệm loại trừ chắc chắn trong nguồn" }
      van:
        - { k: CLS, c: c, t: "Không có xét nghiệm loại trừ chắc chắn trong nguồn" }
      nhip:
        - { k: CLS, t: "Bẫy: ECG hoặc Holter 24 giờ bình thường không loại trừ rối loạn nhịp từng cơn" }
      mon:
        - { k: CLS, c: c, t: "Không có xét nghiệm loại trừ chắc chắn" }
note: "Dấu * là suy từ nguồn hoặc kiến thức ngoài hai sách (gồm đơn vị nguồn không ghi), cần kiểm chứng."
```

### Ngoài Tim - Phổi

```matrix
title: "Khó thở ngoài tim phổi"
filters: [display]
columnStyle: box
layout: { head: 78, min: 1000 }
courseLabels: { a: "Cấp tính", c: "Mạn tính", n: "Chưa rõ cấp hay mạn" }
legend: [a, c, n]
columns:
  - { id: mau, label: "Thiếu máu", sub: "cấp và mạn" }
  - { id: doc, label: "Độc chất", sub: "CO, salicylate, phospho hữu cơ, methemoglobin" }
  - { id: tl, label: "Tâm lý", sub: "chẩn đoán sau cùng" }
  - { id: ch, label: "Chuyển hóa, toàn thân, trung tâm hô hấp", sub: "nguồn ít thông tin" }
rows:
  - name: "Khẳng định"
    dot: green
    cells:
      mau:
        - { k: CLS, t: "Công thức máu: Hb, Hct giảm xác định có thiếu máu và mức độ; chưa chứng minh là nguyên nhân khó thở" }
      doc:
        - { k: CLS, t: "Chưa có xét nghiệm khẳng định trong nguồn" }
      tl:
        - { k: CLS, t: "Không có xét nghiệm khẳng định; chẩn đoán sau khi đã loại trừ tổn thương thực thể" }
      ch:
        - { k: CLS, t: "Chưa có xét nghiệm khẳng định trong nguồn" }
  - name: "Đặc điểm"
    dot: gray
    cells:
      mau:
        - { k: LS, c: a, t: "Do xuất huyết hoặc tán huyết; bối cảnh mất máu, truyền máu; hội chứng thiếu máu nổi bật; theo dõi tri giác, mạch, HA, nước tiểu, tưới máu mô" }
        - { k: LS, c: a, t: "Mất máu cấp, nhịp thở theo độ: I (< 15%) bình thường; II (15–30%) tăng nhẹ; III (30–40%) 30–40; IV (> 40%) > 35 lần/phút (N1 Bài 7)" }
        - { k: LS, c: a, t: "Tán huyết cấp: vàng da nhanh trong vài giờ + niêm nhợt, chóng mặt, ngất + nước tiểu xá xị (N1 Bài 8)" }
        - { k: LS, c: c, t: "Thiếu máu mạn: N1 Bảng 4 chỉ liệt kê trong khó thở mạn" }
        - { k: LS, t: "Thiếu máu làm tăng cung lượng tim; cơ chế gây khó thở chưa rõ; thiếu máu nặng có thể gây suy tim cung lượng cao" }
        - { k: CLS, c: a, t: "Theo dõi Hct, Hb thường xuyên để đánh giá mức độ và diễn tiến" }
        - { k: CLS, t: "Gợi ý cung lượng tim cao: xét nghiệm Hct, chức năng tuyến giáp" }
      doc:
        - { k: LS, c: n, t: "Salicylate: rối loạn tri giác; quá liều aspirin đôi khi sốt kèm khó thở" }
        - { k: LS, c: n, t: "CO: rối loạn tri giác" }
        - { k: LS, c: n, t: "Methemoglobin: có thể gây xanh tái" }
        - { k: LS, c: n, t: "Phospho hữu cơ: chỉ được liệt kê trong nhóm gây khò khè (N2 Bảng 8.2)" }
        - { k: LS, c: c, t: "Bệnh do độc chất: N1 Bảng 4 chỉ liệt kê trong khó thở mạn" }
        - { k: CLS, t: "SpO2 có thể không đúng khi ngộ độc CO, có methemoglobin" }
      tl:
        - { k: LS, t: "Người < 40 tuổi, không tiền căn bệnh lý: khó thở do tâm lý chiếm tỷ lệ không nhỏ" }
        - { k: LS, t: "Rối loạn hoảng sợ: hay gặp nữ < 40 tuổi, lo lắng, tiền căn trầm cảm; ê ẩm vùng mỏm tim hàng giờ, nhói 1–2 giây; khó thở, thở nhanh, hồi hộp, chóng mặt, tê đầu chi (N1 Bài 1)" }
        - { k: LS, t: "Thở rít tâm lý, giả hen, khò khè thanh quản cảm xúc (N2 Bảng 8.2)" }
        - { k: LS, t: "Bẫy: 67% người đã biết nhịp nhanh kịch phát trên thất thỏa tiêu chuẩn rối loạn hoảng loạn; có chẩn đoán tâm lý vẫn có thể có bệnh khác (N1 Bài 2)" }
        - { k: CLS, t: "Tăng thông khí có thể gây ST-T bất thường không đặc hiệu (N1 Bài 1)" }
      ch:
        - { k: LS, c: c, t: "Bệnh lý chuyển hóa, toàn thân: N1 Bảng 4 chỉ liệt kê trong khó thở mạn" }
        - { k: LS, t: "Kích thích trung tâm hô hấp ở thân não làm tăng thông khí: «đói không khí», «thôi thúc phải thở»" }
        - { k: LS, c: a, t: "Kiểu thở Kussmaul: urê huyết cao trong hoại tử ống thận cấp, toan lactic khi nhiễm trùng nặng (N1 Bài 10)" }
        - { k: CLS, t: "Rối loạn toan kiềm: khí máu tĩnh mạch hoặc bicarbonate huyết thanh; PaCO2 có thể thấp do tăng thông khí" }
  - name: "Loại trừ"
    dot: red
    cells:
      mau:
        - { k: CLS, c: a, t: "Bẫy: những giờ đầu mất máu cấp, sinh hiệu phản ánh mức mất máu đúng hơn Hct; Hct bình thường chưa loại trừ (N1 Bài 7)" }
        - { k: CLS, c: c, t: "Hb, Hct bình thường (ngoài giai đoạn đầu mất máu): ít nghĩ thiếu máu là nguyên nhân*" }
      doc:
        - { k: CLS, t: "Không có xét nghiệm loại trừ trong nguồn" }
        - { k: CLS, t: "Bẫy: SpO2 bình thường không loại trừ ngộ độc CO, methemoglobin*" }
      tl:
        - { k: CLS, t: "Không có xét nghiệm loại trừ chắc chắn" }
      ch:
        - { k: CLS, t: "Không có xét nghiệm loại trừ chắc chắn" }
note: "Dấu * là suy từ nguồn, chưa có câu nguyên văn, cần kiểm chứng."
```

## Bệnh sử

### Tính chất của khó thở

Tính chất khó thở trong suy tim mạn:

- **Khó thở khi nằm (Orthopnea):** Bệnh nhân xuất hiện hoặc tăng khó thở khi nằm phẳng, giảm khi ngồi dậy hoặc kê cao đầu. Là dấu hiệu đặc trưng của [Suy tim](../Tim%20mạch/Suy%20tim.md) sung huyết (do tái phân bố dịch từ ngoại biên về tuần hoàn trung tâm), nhưng cũng có thể gặp ở bệnh nhân béo phì, báng bụng lượng nhiều, hoặc bệnh phổi nặng.
- **Khó thở kịch phát về đêm (Paroxysmal Nocturnal Dyspnea - PND):** Bệnh nhân đang ngủ ((1 - 3) giờ sau khi ngủ) phải đột ngột bật dậy để hít thở. Đây là dấu hiệu rất đặc hiệu cho [Suy tim](../Tim%20mạch/Suy%20tim.md).
- **Khó thở khi gắng sức:** Xuất hiện ở giai đoạn sớm của suy tim hoặc bệnh phổi mạn tính, tiến triển tăng dần.

Cảm giác khó thở:

- _"Căng ngực" / "Co thắt":_ Co thắt phế quản (Hen, COPD), phù mô kẽ.
- _"Tăng công thở" / "Gắng sức hít thở":_ COPD, bệnh thần kinh - cơ, giới hạn lồng ngực.
- _"Đói không khí" / "Phải hít thở sâu":_ Tăng xung động hô hấp (Suy tim sung huyết, Thuyên tắc phổi, Hen).
- _"Thở nặng nề" / "Mệt lả":_ Bệnh nhân suy mòn, ít vận động, bệnh tim/phổi đi kèm.

### Mức độ khó thở

Thang điểm khó thở mMRC (modified Medical Research Council)

- mMRC 0: Chỉ khó thở khi hoạt động thể lực mạnh.
- mMRC 1: Khó thở khi đi vội trên đường bằng hoặc đi lên dốc nhẹ.
- **mMRC 2:** Đi chậm hơn người cùng tuổi vì khó thở, hoặc phải dừng lại để thở khi đi bộ trên đường bằng.
- mMRC 3: Phải dừng lại để thở sau khi đi bộ khoảng 100 mét (hoặc sau vài phút) trên đường bằng.
- mMRC 4: Quá khó thở không thể rời khỏi nhà, hoặc khó thở ngay cả khi mặc/thay quần áo.

### Triệu chứng kèm theo

- **Đau ngực:** Gợi ý Hội chứng vành cấp, Thuyên tắc phổi, Tràn khí màng phổi, Viêm phổi/màng phổi.
- **Vã mồ hôi, hồi hộp:** Phản ứng giao cảm rầm rộ (Hội chứng vành cấp, Phù phổi cấp, Rối loạn nhịp).
- **Ho & Khạc đờm:** Đờm mủ (Viêm phổi, đợt cấp COPD/Hen), đờm bọt hồng (Phù phổi cấp).
- **Khò khè, nặng ngực** (hen)
- **Sốt, lạnh run:** Nhiễm trùng hô hấp (Viêm phổi, viêm phế quản).
- **Ho ra máu:** Thuyên tắc phổi, Lao phổi, Ung thư phổi, Hẹp van hai lá.
- Chảy mũi, nghẹt mũi (nhiễm siêu vi thúc đẩy đợt cấp hen và COPD)

### Tiền căn

**Bản thân:** Tiền căn Hen, COPD, Bệnh mạch vành, Tăng huyết áp, Đái tháo đường, Suy thận, Thuyên tắc huyết khối tĩnh mạch sâu (DVT). Tiền căn nghiện thuốc lá (tính theo gói-năm).

**Dùng thuốc:** Thói quen tuân thủ điều trị suy tim, thuốc làm kích phát cơn hen (Aspirin, NSAIDs, Chẹn Beta).

---

## Thăm khám Thực thể

### Suy Hô hấp Cấp

- Nhịp thở (> 30 lần/phút) hoặc (< 10 lần/phút).
- Mạch (> 120 lần/phút) hoặc nhịp chậm bất thường.
- Chỉ số (SpO_2 < 90%) (khí trời).
- Co kéo cơ hô hấp phụ (cơ ức đòn chũm, cơ liên sườn), thở rên, thở rút lõm lồng ngực.
- Vã mồ hôi, xanh tím niêm mạc, đầu chi.
- Rối loạn tri giác (bứt rứt, lơ mơ, hôn mê - dấu hiệu ứ (CO_2) nặng hoặc thiếu (O_2) máu).
- Khó nói chuyện (không nói được trọn câu).

### Khám Cơ quan

**Khám Phổi:**

- Tắc nghẽn đường HH dưới:
  - _Thở rít (Stridor):_ - Tắc nghẽn đường dẫn khí lớn ngoài/trong lồng ngực (dị vật, phù thanh quản).
  - _Khò khè, ran rít, ran ngáy:_ Co thắt phế quản (Hen, COPD, "Hen tim").
- Ran nổ, ran ẩm khu trú:_ Viêm phổi thùy, áp xe phổi.
- _Ran nổ/ran ẩm rải rác 2 đáy phổi (dâng lên cao):_ Suy tim sung huyết, Phù phổi cấp, Bệnh phổi kẽ.
- _Rì rào phế nang giảm đều hoặc mất 1 bên:_ Tràn dịch màng phổi, Tràn khí màng phổi, Xẹp phổi

**Khám Tim mạch:** - Mỏm tim lệch ngoài (Tim to). - Tiếng tim bất thường: Tiếng Ngựa phi **Gallop T3** (chỉ điểm suy tim cấp/mất bù), âm thổi van tim. - Tĩnh mạch cảnh nổi ((45^circ)), Phản hồi gan - tĩnh mạch cảnh (+). - Mạch nghịch (Pulsus paradoxus): Hen nặng, Chèn ép tim cấp

**Khám Toàn thân & Ngoại biên:** - Phù mềm đối xứng 2 cẳng chân (Suy tim, Hội chứng thận hư, Xơ gan). - Sưng đau chi dưới 1 bên (Gợi ý Huyết khối tĩnh mạch sâu (rightarrow) Thuyên tắc phổi). - Ngón tay dùi trống (Bệnh phổi mạn tính, Bệnh tim bẩm sinh tím, Ung thư phổi).

---

## Sơ đồ Thuật toán Tiếp cận Bệnh nhân Khó thở (YDS / Harrison)

```
                         [ BỆNH NHÂN KHÓ THỞ ]
                                    |
            +-----------------------+-----------------------+
            |                                               |
  [ CÓ DẤU HIỆU NGUY HIỂM / SUY HÔ HẤP ]       [ KHÔNG DẤU HIỆU NGUY HIỂM ]
  • Nhịp thở > 30 l/p, SpO2 < 90%               |
  • Co kéo cơ hô hấp phụ, bứt rứt/lơ mơ          v
  • Khó nói trọn câu, vã mồ hôi, tím tái   [ KHAI THÁC BỆNH SỬ & TIỀN CĂN ]
            |                                  • Thời gian, tư thế, tính chất
            v                                  • Triệu chứng kèm theo (Đau ngực, ho, sốt)
  [ XỬ TRÍ CẤP CỨU KHẨN ]                      • Tiền căn: Hen, COPD, Mạch vành, ĐTĐ
  • Thở O2 / Thông khí nhân tạo               |
  • Bốc tách & Thiết lập đường truyền                       v
            |                                  [ KHÁM THỰC THỂ CƠ QUAN ]
            +-----------------------+----------• Phổi: Ran nổ, ran ẩm, khò khè, rì rào PB
                                    |          • Tim: T3 Gallop, âm thổi, TMC nổi
                                    v          • Chi: Phù 2 chân / Sưng đau 1 bên
                  [ CẬN LÂM SÀNG DIỆN RỘNG HÀNG ĐẦU ]            |
                  • X-quang ngực thẳng                  v
                  • ECG 12 chuyển đạo       [ NGUYÊN NHÂN ĐỊNH HƯỚNG ]
                  • Khí máu động mạch / SpO2          |
                                    |                             |
          +-------------------------+-----------------------------+
          |                         |                             |
          v                         v                             v
[ HƯỚNG TIM MẠCH ]        [ HƯỚNG HÔ HẤP ]            [ NGUYÊN NHÂN KHÁC ]
• BNP / NT-proBNP    • Hô hấp ký (khi ổn)   • CTM, Ion đồ, Chức năng thận
• hs-Troponin        • CT-scan ngực / CTA   • Chức năng tuyến giáp
• Siêu âm tim Doppler   • D-Dimer (Thuyên tắc) • Khí máu động mạch
```

## Khó thở do Tim

### HC suy tim - Khó thở mạn

Khó thở khi gắng sức (Dyspnea on Exertion) thường xuất hiện ở _giai đoạn sớm nhất của HC suy tim_, Diễn tiến thành khó thở khi nằm đầu thấp (Orthopnea) khó thở kịch phát về đêm (Paroxysmal Nocturnal Dyspnea - PND)

Cơn Phù phổi cấp do tim:

- Khởi phát cấp tính dữ dội, tiến triển cực kỳ nhanh (thường về đêm hoặc sau khi gắng sức/xúc động).
- Thở nhanh đói khí, ngạt thở ("chết đuối trên cạn"), vật vã, vã mồ hôi hột, **ho khạc đờm bọt hồng**, nghe phổi có ran ẩm dâng nhanh từ 2 đáy lên đỉnh phổi.
- Chỉ điểm tình trạng **suy thất trái cấp / quá tải thể tích lòng phế nang mức độ nghiêm trọng**.

:::details{summary="Xác định khó thở khi nằm thông qua thăm khám"}
Khi HBS, phần lớn bệnh nhân đều cảm thấy khó thở giảm khi ngồi và tăng khi nằm, vì vậy để xác định **Khó thở khi nằm** gợi ý suy tim, cần quan sát:

- Khám thực thể ghi nhận bệnh nhân thở gắng sức, co kéo cơ hô hấp phụ khi nằm
- Bệnh nhân xuất hiện hoặc tăng triệu chứng khó thở nhanh chóng (với cảm giác ngộp thở, ho, tức ngực) trong vòng vài phút khi chuyển sang tư thế nằm phẳng, và giảm rõ rệt khi ngồi dậy hoặc nâng cao đầu/ngực.
- Bệnh nhân hoàn toàn không thể nằm phẳng trên giường, bắt buộc phải chọn tư thế ngồi buông thõng hai chân hoặc kê 2–3 gối cao (ngủ ngồi) mới có thể thở được/mới ngủ được.

:::

### Chèn ép tim cấp / Viêm màng ngoài tim / Viêm cơ tim - Khó thở cấp / mạn

Khó thở cấp tính diễn tiến nhanh, giảm hơn khi ngồi cúi người ra phía trước.

- **Triệu chứng kèm theo:** Tam chứng Beck (tụt huyết áp, tĩnh mạch cổ nổi, tiếng tim mờ), mạch nghịch, đau ngực sau xương ức tăng lên khi nằm ngửa và khi hít sâu, tiếng cọ màng ngoài tim.

### HCVC - khó thở cấp

Khó thở cấp tính xuất hiện đột ngột (ở người già hoặc bệnh nhân đái tháo đường, khó thở có thể là triệu chứng duy nhất tương đương với đau ngực).

**Triệu chứng kèm theo:** Đau ngực kiểu đè ép, siết chặt, nặng trĩu sau xương ức lan lên hàm hoặc tay trái, vã mồ hôi hột, hồi hộp, buồn nôn, nôn, nhịp tim nhanh hoặc tụt huyết áp.

## Khó thở do hô hấp

Rà soát cấu trúc từ ngoài -> trong: màng phổi, nhu mô phổi, đường dẫn khí và mạch máu phổi

### Màng phổi

**Tràn dịch MP**:

**Tràn khí màng phổi:** Khó thở khởi phát đột ngột, dữ dội, kèm theo

- Đau ngực kiểu màng phổi đột ngột một bên kèm khó thở.
- Tiền căn _chấn thương và đặt catheter_ tĩnh mạch trung tâm
- Nghe phổi có rì rào phế nang giảm hoặc mất hẳn bên tổn thương, gõ vang trống, rung thanh giảm (Tam chứng Galliard).

### Nhu mô phổi

**Bệnh phổi kẽ / Xơ phổi:**

- Khó thở mạn tính tiến triển từ từ, tăng lên khi gắng sức.
- **Triệu chứng kèm theo:** Ho khan dai dẳng, ngón tay dùi trống, nghe phổi có **ran nổ khô rải rác hai đáy phổi** ở cuối thì hít vào (tiếng bóc băng dính - velcro rales).

**Viêm phổi mắc phải cộng đồng (CAP):**

- Khó thở cấp tính diễn tiến trong vài giờ đến vài ngày.
- **Triệu chứng kèm theo:** Sốt cao, lạnh run, vã mồ hôi, ho khạc đàm mủ (vàng, xanh) hoặc đàm gỉ sắt, đau ngực kiểu màng phổi (đau nhói tăng khi hít sâu hoặc ho), nghe phổi có ran nổ khu trú hoặc hội chứng đông đặc.

### Đường dẫn khí

Thường gặp: [Tắc nghẽn đường HH dưới](../Hô%20hấp/Tắc%20nghẽn%20đường%20HH%20dưới.md), diễn tiến thành HC ứ khí phế nang

**Hen phế quản (Đợt cấp hen phế quản):** Khó thở kịch phát từng cơn, chủ yếu **thì thở ra**, thở khò khè, hay xuất hiện hoặc nặng lên về đêm muộn và sáng sớm hoặc sau khi tiếp xúc dị nguyên, không khí lạnh, gắng sức. Giảm dần và hết sau khi sử dụng thuốc dãn phế quản

**Phổi tắc nghẽn mãn tính (COPD - Đợt cấp COPD):**

- Khó thở mạn tính, dai dẳng, <u>tiến triển nặng dần</u>; Ho khạc đàm mạn tính.
- VPQ mạn: ho khạc đàm buổi sáng sau thức, đàm nhầy trong dính.
- KPT: lồng ngực hình thùng, KLS dãn rộng, kém di động theo nhịp thở, thì thở ra kéo dài.
Khám thấy ran rít ngáy, RT giảm, RRPN giảm, gõ vang.
- Khò khè tái đi tái lại, thở chúm môi, lồng ngực hình thùng, dấu Hoover (thành ngực di động nghịch thường).
- Trong đợt cấp: khó thở tăng vọt cấp tính kèm kéo dài thì thở ra; đàm chuyển thành đàm mủ vàng/xanh.

**Giãn phế quản:**

- Khó thở mạn tính hoặc gia tăng trong đợt bội nhiễm.
- **Triệu chứng kèm theo:** Ho khạc đàm mủ mạn tính kéo dài (đàm lượng nhiều nhầy mủ), ho ra máu tái đi tái lại, nhiễm trùng hô hấp tái phát, ngón tay dùi trống, nghe phổi có ran ẩm, ran nổ cố định tại vùng tổn thương.

**Dị vật đường thở**

- Thường gặp ở trẻ em và người già trên 75 tuổi.
- Hội chứng xâm nhập

### Mạch máu phổi

**Thuyên tắc phổi cấp:**

- Các yếu tố nguy cơ: rối loạn đông máu, thuốc kháng đông, nằm bất động, hậu phẫu, gãy xương.
- Khó thở đột ngột không giải thích được, xuất hiện ngay cả khi ngồi nghỉ.
- **Triệu chứng kèm theo:** Đau ngực kiểu màng phổi đột ngột (hoặc đau đè ép sau xương ức đối với thuyên tắc lớn), ho khan hoặc ho ra máu tươi, hồi hộp, thở nhanh, nhịp tim nhanh, vã mồ hôi, ngất/tiền ngất, sưng đau một bên cẳng chân (dấu hiệu huyết khối tĩnh mạch sâu chi dưới).

## SƠ ĐỒ LƯU ĐỒ TƯ DUY XỬ TRÍ LÂM SÀNG TẠI GIƯỜNG

```
                             BỆNH NHÂN KHÓ THỞ CẤP
                                       │
                                       ▼
                   [ĐÁNH GIÁ DẤU HIỆU NGUY HIỂM & KHÁM PHỔI/TIM]
                                       │
       ┌───────────────────────────────┴───────────────────────────────┐
       ▼                                                               ▼
HƯỚNG BỆNH LÝ TIM MẠCH                                       HƯỚNG BỆNH LÝ HÔ HẤP
(Khó thở nằm, phù chân, TM cổ nổi, T3)                       (Ho đàm, sốt, khò khè, đau ngực MP)
       │                                                               │
       ├─ BNP/NT-proBNP tăng rất cao ➔ SUY TIM CẤP                     ├─ Ran rít/ngáy, đáp ứng dãn PQ ➔ HEN PHẾ QUẢN
       ├─ ECG ST-T đổi, Troponin (+) ➔ HỘI CHỨNG VÀNH CẤP              ├─ Khó thở mạn, thuốc lá, FEV1/FVC < 0,7 ➔ COPD
       ├─ Tam chứng Beck, SÂT đè sụp buồng tim ➔ CHÈN ÉP TIM           ├─ Sốt cao, X-quang thâm nhiễm ➔ VIÊM PHỔI
       └─ Âm thổi thực thể tại tim ➔ BỆNH VAN TIM                      ├─ Tam chứng Galliard, X-quang trống ➔ TRÀN KHÍ MP
                                                                       └─ Khó thở đột ngột, D-dimer/CTA (+) ➔ THUYÊN TẮC PHỔI
```
