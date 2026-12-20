## Tiếp cận Lâm sàng

```matrix
 title: "Khó thở: cơ quan × cơ chế"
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

```matrix
filters: [display]
columnStyle: box
layout: { head: 78, min: 900 }
columns:
  - { id: dk, label: "Đường dẫn khí", sub: "tắc nghẽn" }
  - { id: pho, label: "Phổi", sub: "nhu mô, mạch máu" }
  - { id: bom, label: "Bơm hô hấp", sub: "màng phổi, thành ngực, thần kinh-cơ" }
  - { id: tim, label: "Tim", sub: "gồm màng ngoài tim" }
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

:::details{summary="Đại cương & Cơ chế Sinh lý bệnh"}

Khó thở là cảm giác chủ quan của bệnh nhân, có thể diễn tiến cấp tính (từ vài giờ đến vài ngày), bán cấp (vài ngày đến vài tuần) hoặc mạn tính (kéo dài trên (4 - 8) tuần).

Khó thở xảy ra khi có sự mất cân bằng giữa nhu cầu thông khí của trung tâm hô hấp và khả năng đáp ứng của hệ thống hô hấp - tuần hoàn:

- **Hệ hô hấp:** Rối loạn vận chuyển khí (khí phế quản), bơm hô hấp (cơ hô hấp, lồng ngực) hoặc bộ phận trao đổi khí (mô kẽ, phế nang).
- **Hệ tim mạch:** Suy giảm chức năng co bóp tâm thu/tâm trương, bệnh van tim, bệnh màng ngoài tim, hoặc thiếu máu cục bộ cơ tim cấp tính gây sung huyết phổi và giảm tưới máu mô.
- **Cơ chế khác:** Thiếu máu mạn tính, rối loạn chuyển hóa (toan chuyển hóa), nguyên nhân tâm lý.

:::

### Tính chất của khó thở

Hoàn cảnh & Thời gian khởi phát:

- **Khởi phát đột ngột / Cấp tính (vài phút đến vài giờ):** Gợi ý các nguyên nhân cấp cứu như Cơn hen phế quản cấp, Đợt cấp COPD, Phù phổi cấp, Thuyên tắc phổi, Tràn khí màng phổi tự phát, Hội chứng vành cấp, Chèn ép tim cấp, Dị vật đường thở hoặc Phản ứng phản vệ.
- **Khởi phát từ từ / Mạn tính (vài tuần đến vài tháng):** Bệnh phổi tắc nghẽn mạn tính (COPD), Bệnh phổi kẽ, Suy tim mạn, Thiếu máu mạn, Tràn dịch màng phổi.

Tư thế & Thời điểm xuất hiện khó thở:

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

## Các nguyên nhân Khó thở

### Nguyên nhân Khó thở Cấp tính (Cần loại trừ cấp cứu)

| Nhóm cơ quan | Nguyên nhân bệnh lý thường gặp                                                                                                                                                                                                                                                                                                                                                                                  |
| :----------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Tim mạch** | • **Hội chứng mạch vành cấp:** Nhồi máu cơ tim cấp (ở người lớn tuổi, ĐTĐ có thể biểu hiện duy nhất là khó thở).<br/>• **Suy tim cấp / Phù phổi cấp:** Quá tải thể tích tuần hoàn cấp tính.<br/>• **Chèn ép tim cấp:** Tụ dịch màng ngoài tim gây cản trở đổ đầy.<br/>• **Rối loạn nhịp tim cấp.**                                                                           |
| **Hô hấp**   | • **Co thắt phế quản:** Đợt kịch phát Hen phế quản, Đợt cấp COPD.<br/>• **Thuyên tắc phổi:** Tắc mạch máu phổi cấp tính.<br/>• **Tràn khí màng phổi tự phát / áp lực:** Giảm âm phế bào, gõ vang 1 bên.<br/>• **Nhiễm trùng hô hấp:** Viêm phổi nặng, Viêm phế quản - phế viêm.<br/>• **Tắc nghẽn đường hô hấp trên:** Dị vật đường thở, Phù thanh quản phản vệ. |

### Nguyên nhân Khó thở Mạn tính

| Nhóm cơ quan                    | Nguyên nhân bệnh lý thường gặp                                                                                        |
| :------------------------------ | :-------------------------------------------------------------------------------------------------------------------- |
| **Tim mạch**                    | Suy tim mạn tính, Bệnh van tim (Hẹp/Hở van 2 lá, van ĐMC), Bệnh cơ tim, Viêm màng ngoài tim co thắt. |
| **Hô hấp**                      | COPD, Hen phế quản mạn, Giãn phế quản, Bệnh phổi kẽ (Xơ phổi), Lao phổi cũ/xơ hóa, Ung thư phổi.   |
| **Thành ngực & Thần kinh - Cơ** | Gù quẹo cột sống, Béo phì nặng, Báng bụng lượng nhiều, Bệnh lý nhược cơ, Liệt cơ hoành.                    |
| **Bệnh toàn thân & Chuyển hóa** | Thiếu máu mạn tính nặng, Cường giáp, Toan chuyển hóa (Kussmaul), Rối loạn dạng cơ thể / Lo âu.         |

---

## Chỉ định Cận lâm sàng & Quy trình Chẩn đoán

### Các Cận lâm sàng Bắt buộc Ban đầu

- **X-quang ngực thẳng (PA):** Bắt buộc thực hiện ở hầu hết bệnh nhân khó thở Giúp đánh giá kích thước bóng tim, dấu hiệu ứ huyết phổi, thâm nhiễm phế nang (viêm phổi), tràn dịch/tràn khí màng phổi, ứ khí phế thũng.
- **Điện tâm đồ (ECG 12 chuyển đạo):** Bắt buộc Tầm soát thiếu máu cục bộ cơ tim (ST-T biến đổi), phì đại các buồng tim, rối loạn nhịp (Rung nhĩ), dấu hiệu căng giãn thất phải ((S_I Q_{III T_{III) trong thuyên tắc phổi).
- **Khí máu động mạch (ABG) / (SpO_2):** Đánh giá mức độ suy hô hấp, giảm (PaO_2), tăng (PaCO_2) (ứ trệ thông khí) và trạng thái toan-kiềm.

### Các Cận lâm sàng Chuyên sâu theo Định hướng Lâm sàng

- **Chỉ dấu sinh học Tim mạch:**
  - **(BNP) / (NT-proBNP):** Tiêu chuẩn vàng phân biệt khó thở do tim vs. khó thở không do tim. ((BNP < 100 pg/mL) có giá trị tiên đoán âm (> 90%) để loại trừ suy tim cấp).
  - **hs-Troponin (T hoặc I):** Tầm soát Hội chứng vành cấp hoặc tổn thương cơ tim.
  - **D-Dimer:** Tầm soát thuyên tắc phổi ở bệnh nhân có nguy cơ lâm sàng thấp/trung bình (thang điểm Well).
- **Siêu âm tim Doppler:** Đánh giá phân suất tống máu thất trái ((EF)), chức năng thất phải, bệnh van tim, áp lực động mạch phổi ((PAPs)), tràn dịch màng ngoài tim.
- **Hô hấp ký & Test giãn phế quản:** Đánh giá hội chứng tắc nghẽn ((FEV_1/FVC < 0{,7)), đo độ phục hồi phế quản trong Hen và COPD (thực hiện khi bệnh nhân đã qua đợt cấp ổn định).
- **CT-scan ngực (hoặc CT cắt lớp vi tính động mạch phổi - CTA):** Xác định thuyên tắc phổi, bệnh phổi kẽ, giãn phế quản hoặc khối u hô hấp.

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
  • Khó nói trọn câu, vã mồ hôi, tím tái   [ KHAI THÁC BỆNH SỬ & TIỀN CĂN ] [cite: 98]
            |                                  • Thời gian, tư thế, tính chất [cite: 98]
            v                                  • Triệu chứng kèm theo (Đau ngực, ho, sốt) [cite: 99]
  [ XỬ TRÍ CẤP CỨU KHẨN ]                      • Tiền căn: Hen, COPD, Mạch vành, ĐTĐ
  • Thở O2 / Thông khí nhân tạo [cite: 2, 100]               |
  • Bốc tách & Thiết lập đường truyền                       v
            |                                  [ KHÁM THỰC THỂ CƠ QUAN ] [cite: 98]
            +-----------------------+----------• Phổi: Ran nổ, ran ẩm, khò khè, rì rào PB
                                    |          • Tim: T3 Gallop, âm thổi, TMC nổi
                                    v          • Chi: Phù 2 chân / Sưng đau 1 bên
                  [ CẬN LÂM SÀNG DIỆN RỘNG HÀNG ĐẦU ]            |
                  • X-quang ngực thẳng                  v
                  • ECG 12 chuyển đạo       [ NGUYÊN NHÂN ĐỊNH HƯỚNG ]
                  • Khí máu động mạch / SpO2 [cite: 102]          |
                                    |                             |
          +-------------------------+-----------------------------+
          |                         |                             |
          v                         v                             v
[ HƯỚNG TIM MẠCH ]        [ HƯỚNG HÔ HẤP ]            [ NGUYÊN NHÂN KHÁC ]
• BNP / NT-proBNP [cite: 102]    • Hô hấp ký (khi ổn) [cite: 32]   • CTM, Ion đồ, Chức năng thận
• hs-Troponin [cite: 102]        • CT-scan ngực / CTA [cite: 28]   • Chức năng tuyến giáp [cite: 98]
• Siêu âm tim Doppler   • D-Dimer (Thuyên tắc) [cite: 102] • Khí máu động mạch [cite: 102]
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

3~~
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
