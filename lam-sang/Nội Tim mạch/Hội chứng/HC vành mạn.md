## Chẩn đoán & Phân thể

```matrix
title: "Hội chứng mạch vành mạn: phân thể và tiêu chuẩn chẩn đoán"
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }
tabs:
  - label: "Cơ chế thiếu máu"
    sub: "tắc nghẽn, vi mạch, co thắt"
    default: true
    caption: "Trước khi phân thể phải loại trừ hội chứng mạch vành cấp: đau lúc nghỉ kéo dài (thường > 20 phút), đau mới xuất hiện (ít nhất CCS III) hoặc tăng dần; dùng troponin, ưu tiên loại độ nhạy cao. Nền chung: ECG 12 chuyển đạo, siêu âm tim, công thức máu, creatinine, lipid máu, HbA1c và đường huyết đói. CCS (Hội Tim mạch Canada): I đau khi gắng sức nhiều; II gắng sức trung bình; III gắng sức nhẹ; IV khi nghỉ. CCTA: chụp cắt lớp vi tính động mạch vành. CAG: chụp động mạch vành xâm lấn."
    columns:
      - { id: tac-nghen, label: "Hẹp tắc nghẽn", sub: "động mạch vành thượng tâm mạc", dot: amber, highlight: true }
      - { id: vi-mach, label: "Vi mạch", sub: "đau thắt ngực do vi mạch", dot: blue }
      - { id: co-that, label: "Co thắt mạch vành", sub: "Prinzmetal", dot: amber }
    rows:
      - name: "Đặc điểm lâm sàng phân biệt"
        group: "Định hướng lâm sàng"
        cells:
          tac-nghen:
            - { k: LS, t: "Đau thắt ngực và/hoặc khó thở khi gắng sức, giảm khi nghỉ hoặc dùng nitrate; thường < 20 phút" }
            - { k: LS, t: "Khả năng mắc tăng khi lớn tuổi, nam giới, có yếu tố nguy cơ tim mạch" }
          vi-mach:
            - { k: LS, t: "Đau thắt ngực khi gắng sức" }
            - { k: LS, t: "Triệu chứng đơn thuần không phân biệt được với hẹp tắc nghẽn*" }
          co-that:
            - { k: LS, t: "Đau khi nghỉ, khả năng gắng sức bình thường; theo chu kỳ, nhiều cơn về đêm và sáng sớm" }
            - { k: LS, t: "Trẻ, ít yếu tố nguy cơ ngoại trừ hút thuốc lá; cũng nghĩ đến khi đã đặt stent mà còn đau dai dẳng" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          tac-nghen:
            - { k: CLS, t: "Hẹp ≥ 50% đường kính lòng mạch là đáng kể; thường gây triệu chứng khi ≥ 70%" }
            - { k: CLS, t: "Hẹp 50–90% trên CCTA hoặc CAG: cần đánh giá thêm chức năng (thiếu máu cục bộ, FFR)" }
            - { k: CLS, t: "Hẹp > 90%: không bắt buộc thăm dò chức năng thêm" }
          vi-mach:
            - { t: "Bộ ba điển hình: đau thắt ngực gắng sức; thiếu máu cơ tim trên thăm dò không xâm lấn; không hẹp hoặc hẹp nhẹ đến trung bình" }
            - { k: CLS, t: "Đánh giá vi mạch: dự trữ lưu lượng mạch vành, kháng lực vi tuần hoàn tối thiểu, chức năng nội mô" }
            - { k: CLS, t: "Ngưỡng bất thường: CFR < 2,0 hoặc IMR ≥ 25*" }
          co-that:
            - { k: CLS, t: "ST chênh lên hoặc chênh xuống thoáng qua trong cơn (thường lúc nghỉ) trên ECG hoặc Holter" }
            - { k: CLS, t: "CCTA hoặc CAG để loại trừ hẹp cố định" }
            - { k: CLS, t: "Nghiệm pháp kích thích khi CAG: tiêm acetylcholine hoặc ergonovine vào động mạch vành" }
      - name: "Phân độ và phân tầng nguy cơ"
        group: "Chẩn đoán xác định"
        cells:
          tac-nghen:
            - { k: CLS, t: "Nguy cơ cao theo chức năng: SPECT/PET thiếu máu > 10% thất trái; siêu âm gắng sức ≥ 3/16 vùng; cộng hưởng từ giảm tưới máu ≥ 2/16 vùng hoặc ≥ 3 vùng rối loạn khi dùng dobutamine; ECG gắng sức tử vong > 3%/năm (thang Duke)" }
            - { k: CLS, t: "Nguy cơ cao theo giải phẫu và xâm lấn: ba nhánh hẹp đoạn gần, thân chung, đoạn gần liên thất trước; FFR ≤ 0,8 hoặc iwFR ≤ 0,89" }
          vi-mach: "chưa nêu"
          co-that: "chưa nêu"
      - name: "Bệnh nguyên thường gặp"
        group: "Bệnh nguyên và phân biệt"
        cells:
          tac-nghen:
            - { t: "Mảng xơ vữa động mạch vành ổn định" }
            - { t: "[bổ sung từ Bệnh học]" }
          vi-mach:
            - { t: "Rối loạn dẫn truyền vi tuần hoàn; rối loạn điều hòa tiểu động mạch" }
            - { t: "[bổ sung từ Bệnh học]" }
          co-that:
            - { t: "Co thắt động mạch vành; liên quan hút thuốc lá" }
            - { t: "Cocaine*" }
            - { t: "[bổ sung từ Bệnh học]" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          tac-nghen:
            - { k: CLS, t: "ECG gắng sức (độ nhạy 45–50%): nữ hay dương tính giả, cao tuổi hay âm tính giả; khó đọc ST khi block nhánh trái, Wolff-Parkinson-White, máy tạo nhịp, dùng digitalis, ST chênh xuống ≥ 0,1 mV lúc nghỉ" }
            - { k: CLS, t: "CCTA kém tin cậy khi vôi hóa lan tỏa, nhịp không đều, béo phì nặng, không nín thở được" }
          vi-mach:
            - { t: "Dễ bị quy là đau không do tim vì động mạch vành không hẹp đáng kể*" }
            - { t: "Cần loại trừ thiếu máu, bệnh van tim, bệnh cơ tim phì đại, rối loạn nhịp" }
          co-that:
            - { t: "Đau lúc nghỉ dễ trùng đau thắt ngực không ổn định: loại trừ hội chứng mạch vành cấp trước" }
            - { t: "Co thắt thực quản cũng giảm đau với nitroglycerin (TCVĐ)" }
  - label: "Bệnh cảnh phát hiện"
    sub: "đau, suy tim, không triệu chứng"
    caption: "Đau thắt ngực điển hình khi đủ ba đặc điểm: sau xương ức với tính chất và thời gian điển hình; khởi phát do gắng sức hoặc xúc cảm; giảm khi nghỉ hoặc dùng nitrate trong vài phút. Không điển hình: có hai đặc điểm. Không phải đau thắt ngực: có một hoặc không có. Đích chung của ba cột là xác định bệnh động mạch vành."
    columns:
      - { id: dau, label: "Đau thắt ngực hoặc khó thở", dot: blue, highlight: true }
      - { id: suy-tim, label: "Suy tim mới", sub: "hoặc rối loạn chức năng thất trái", dot: amber }
      - { id: khong, label: "Không triệu chứng", sub: "thầm lặng, tầm soát", dot: blue }
    rows:
      - name: "Triệu chứng chỉ điểm"
        group: "Định hướng lâm sàng"
        cells:
          dau:
            - { k: LS, t: "Đau thắt ngực gắng sức, điển hình hoặc không điển hình" }
            - { k: LS, t: "Tương đương đau ngực: khó thở, tức nặng ngực, cứng hàm khi gắng sức" }
          suy-tim:
            - { k: LS, t: "Triệu chứng suy tim hoặc rối loạn chức năng thất trái mới, nghi do bệnh động mạch vành" }
          khong:
            - { k: LS, t: "Thiếu máu cục bộ cơ tim thầm lặng hoặc phát hiện khi tầm soát" }
            - { k: LS, t: "Chú ý: đái tháo đường, tiền sử gia đình; phi công, tài xế, vận động viên chuyên nghiệp" }
      - name: "Cận lâm sàng ban đầu"
        group: "Chẩn đoán xác định"
        cells:
          dau:
            - { k: CLS, t: "ECG lúc nghỉ, siêu âm tim, xét nghiệm cơ bản" }
          suy-tim:
            - { k: CLS, t: "BNP hoặc NT-proBNP, siêu âm tim (Bài 3)" }
            - { k: CLS, t: "Rối loạn chức năng thất trái gợi ý bệnh mạch vành: cân nhắc ưu tiên CAG" }
          khong:
            - { k: CLS, t: "Holter ECG" }
            - { k: CLS, t: "Nguy cơ tim mạch cao: cân nhắc hình ảnh chức năng hoặc CCTA" }
      - name: "Tiêu chuẩn chẩn đoán và giá trị ngưỡng"
        group: "Chẩn đoán xác định"
        cells:
          dau:
            - { t: "Xác suất tiền nghiệm > 15%: chọn thăm dò không xâm lấn" }
            - { t: "5–15%: cân nhắc sau khi xét thêm yếu tố nguy cơ, ECG, vôi hóa mạch vành" }
            - { t: "< 5%: chỉ thăm dò khi có lý do bắt buộc (ví dụ trước phẫu thuật)" }
          suy-tim:
            - { k: CLS, t: "Phân suất tống máu ≤ 40%: giảm; 41–49%: giảm nhẹ; ≥ 50%: bảo tồn (Bài 3)" }
            - { k: CLS, t: "Ngoài bối cảnh cấp: NT-proBNP < 125 pg/mL hoặc BNP < 35 pg/mL thì ít khả năng suy tim (Bài 3)" }
          khong:
            - { k: CLS, t: "Holter phát hiện khoảng 70% cơn thiếu máu cơ tim thoáng qua không đau" }
            - { k: CLS, t: "Bài không nêu ngưỡng xác định trên Holter" }
      - name: "Yếu tố gây nhiễu chẩn đoán"
        group: "Bệnh nguyên và phân biệt"
        cells:
          dau:
            - { k: LS, t: "Đau < 1 phút: tìm nguyên nhân khác" }
            - { k: LS, t: "Hiện tượng «hâm nóng»: đau giảm khi lặp lại gắng sức cùng cường độ" }
          suy-tim:
            - { k: CLS, t: "Natriuretic peptide tăng do tuổi cao, suy thận, rung nhĩ; có thể thấp giả ở người béo phì (TCVĐ)" }
            - { t: "Suy tim có thể do nhiều nguyên nhân phối hợp: tăng huyết áp, bệnh van tim, bệnh cơ tim" }
          khong:
            - { k: CLS, t: "Thay đổi ST trên Holter (hay gặp ở nữ) không tương quan với nghiệm pháp gắng sức" }
            - { k: CLS, t: "ST chênh xuống trong cơn nhịp nhanh trên thất không phải bằng chứng bệnh mạch vành" }
```

### Ghi chú

**Nguồn:** Bài 5 (Bảng 5.2–5.8, Hình 5.1, theo ESC 2019). Bổ sung từ Bài 3, Bài 4 và Tiếp cận các vấn đề Nội khoa thường gặp (TCVĐ).

**Điểm cần đối chiếu trong tài liệu**

- Phân suất tống máu giảm: Bài 5 ghi < 40%, Bài 3 ghi ≤ 40%. Bảng dùng ngưỡng của Bài 3 vì đó là bài chuyên về suy tim.
- Bảng 5.7 ghi «dạng dốc đặc hiệu hơn dạng đi ngang hoặc đi lên», nhiều khả năng in thiếu chữ «xuống».
- Bài 5 dẫn khuyến cáo AHA/ACC 2021 không nên dùng «đau ngực không điển hình». Bảng vẫn giữ phân loại này vì bảng xác suất tiền nghiệm dựa trên nó.
- FFR ≤ 0,8 và iwFR ≤ 0,89 được Bảng 5.8 xếp là nguy cơ cao. Thực hành còn dùng làm ngưỡng hẹp có ý nghĩa huyết động*.

**Cần kiểm chứng**

- Cơ chế, vi mạch: không phân biệt được bằng triệu chứng; CFR, IMR; dễ bị quy là đau không do tim.
- Cơ chế, co thắt: vai trò của cocaine.

**Không lập cột:** bệnh cảnh ≤ 1 năm và > 1 năm sau hội chứng mạch vành cấp hoặc tái thông, vì bài chỉ liệt kê, không nêu tiêu chuẩn riêng.


## ĐẠI CƯƠNG & 6 BỆNH CẢNH LÂM SÀNG CỦA CCS

**Hội chứng mạch vành mạn** thể hiện tình trạng ổn định tương đối của mảng xơ vữa động mạch vành khi không có sự nứt vỡ đột ngột hoặc sau giai đoạn cấp. Mảng xơ vữa tiến triển từ từ gây hẹp cố định lòng động mạch vành (thường `≥ 50%` đường kính).

Theo khuyến cáo ESC 2019, tiếp cận chẩn đoán CCS bao gồm **6 bệnh cảnh lâm sàng**:

1. Người bệnh nghi ngờ mắc bệnh động mạch vành có **triệu chứng đau thắt ngực ổn định và/hoặc khó thở**.
2. Người bệnh **mới khởi phát suy tim hoặc rối loạn chức năng thất trái** nghi ngờ do bệnh động mạch vành.
3. Người bệnh **không triệu chứng hoặc có triệu chứng ổn định `< 1` năm** sau hội chứng mạch vành cấp hoặc sau tái thông mạch vành.
4. Người bệnh **không triệu chứng hoặc có triệu chứng `> 1` năm** sau chẩn đoán ban đầu hoặc sau tái thông mạch vành.
5. Người bệnh đau thắt ngực và nghi ngờ do **bệnh lý vi mạch hoặc co thắt động mạch vành**.
6. Người bệnh **không triệu chứng** được phát hiện bệnh động mạch vành qua tầm soát.

---

## QUY TRÌNH 6 BƯỚC TIẾP CẬN CHẨN ĐOÁN CCS

```
[BƯỚC 1] Đánh giá triệu chứng cơ năng & Khám lâm sàng (Phân loại Đau ngực & Phân độ CCS)
    │
[BƯỚC 2] Đánh giá bệnh đồng mắc & Chất lượng cuộc sống
    │
[BƯỚC 3] Xét nghiệm cơ bản (hs-Troponin loại trừ ACS, ECG lúc nghỉ, X-quang, Siêu âm tim)
    │
[BƯỚC 4] Đánh giá Xác suất tiền nghiệm (PTP) mắc bệnh ĐMV
    │
[BƯỚC 5] Chọn lựa thăm dò chẩn đoán chuyên sâu (Hình ảnh chức năng / MSCT / DSA)
    │
[BƯỚC 6] Phân tầng nguy cơ biến cố tim mạch (Nguy cơ cao -> Cần tái thông ĐMV)
```

---

### BƯỚC 1: Đánh giá Triệu chứng Cơ năng & Thăm khám Lâm sàng

- **Khai thác 7 tính chất của cơn đau thắt ngực:**
  - **Hoàn cảnh khởi phát:** Bắt đầu khi **gắng sức** (đi bộ, leo cầu thang), xúc cảm mạnh, sau ăn no, hoặc gặp lạnh.
  - **Vị trí:** Sau xương ức hoặc vùng trước tim trái, là một vùng chứ không phải một điểm.
  - **Kiểu đau:** Đè ép, siết chặt, thắt nghẹt, nặng trĩu.
  - **Cường độ:** Nhẹ đến trung bình.
  - **Hướng lan:** Lan lên cổ, hàm dưới, vai, mặt trong cánh tay trái đến ngón 4–5.
  - **Thời gian:** Kéo dài vài phút (thường dưới `15 - 20` phút, phổ biến `3 - 5` phút). *Lưu ý: Nếu đau kéo dài `> 20` phút hoặc đau lúc nghỉ phải cảnh giác ngay Hội chứng mạch vành cấp (ACS)*.
  - **Yếu tố giảm đau:** Giảm nhanh khi nghỉ ngơi hoặc ngậm Nitroglycerin.

- **Phân loại đau ngực theo AHA/ACC:**
  - **Đau thắt ngực điển hình:** Thỏa mãn **3/3** đặc điểm (Đau sau xương ức + Khởi phát khi gắng sức/xúc cảm + Giảm khi nghỉ/dùng Nitrates).
  - **Đau thắt ngực không điển hình:** Chỉ thỏa mãn **2/3** đặc điểm.
  - **Đau ngực không đặc hiệu:** Thỏa mãn `≤ 1/3` đặc điểm.

- **Phân độ mức độ đau thắt ngực theo CCS (Canadian Cardiovascular Society):**
  - **CCS I:** Hoạt động thể lực bình thường không gây đau ngực; đau ngực chỉ xảy ra khi hoạt động thể lực rất mạnh/kéo dài.
  - **CCS II:** Hạn chế nhẹ hoạt động thể lực; đau thắt ngực xuất hiện khi leo `> 1` tầng cầu thang hoặc đi bộ nhanh `> 2` dãy nhà.
  - **CCS III:** Hạn chế đáng kể hoạt động thể lực; đau thắt ngực xuất hiện khi leo 1 tầng cầu thang hoặc đi bộ 1–2 dãy nhà.
  - **CCS IV:** Hoạt động thể lực nhẹ cũng gây đau ngực; đau ngực có thể xảy ra khi nghỉ.

- **Thăm khám thực thể:**
  - Đánh giá chỉ số BMI, huyết áp, dấu hiệu xơ vữa mạch máu ngoại biên (mạch cảnh, mạch đùi, chỉ số cổ chân - cánh tay ABI).
  - Tìm dấu hiệu xanthelasma (rối loạn lipid máu) hoặc tiếng tim bất thường (T3, T4, âm thổi hẹp van ĐMC đi kèm).

---

### BƯỚC 2: Đánh giá Bệnh đồng mắc & Chất lượng Cuộc sống

- Đánh giá tình trạng sức khỏe tổng thể và các bệnh lý đồng mắc (bệnh thận mạn, đái tháo đường, COPD, ung thư).
- Xác định xem bệnh nhân có đủ điều kiện để dung nạp thủ thuật tái thông mạch vành (PCI hoặc CABG) hay không.

---

### BƯỚC 3: Xét nghiệm Cơ bản & Cận lâm sàng Ban đầu

1. **Xét nghiệm sinh hóa máu:**
   - **Troponin I / T tim (ưu tiên hs-Troponin):** Bắt buộc làm để **loại trừ Hội chứng mạch vành cấp** nếu bệnh nhân có đợt đau ngực kéo dài hoặc diễn tiến bất thường.
   - **Công thức máu toàn bộ:** Đánh giá Hemoglobin (loại trừ thiếu máu làm nặng cơn đau).
   - **Chức năng thận:** Creatinine máu & eGFR.
   - **Bilan lipid máu toàn phần:** Cholesterol toàn phần, LDL-C, HDL-C, Triglyceride.
   - **Đường huyết lúc đói & HbA1c**.
2. **Điện tâm đồ (ECG 12 chuyển đạo lúc nghỉ):**
   - Tìm dấu hiệu NMCT cũ (sóng Q), biến đổi ST-T (ST chênh xuống, T âm), phì đại thất trái hay block nhánh. *Lưu ý: Khoảng 50% bệnh nhân CCS có ECG lúc nghỉ hoàn toàn bình thường*.
3. **X-quang ngực thẳng:**
   - Đánh giá bóng tim, tình trạng ứ huyết phổi và loại trừ các bệnh lý lồng ngực khác (viêm phổi, tràn khí màng phổi, bóc tách ĐMC).
4. **Siêu âm tim Doppler lúc nghỉ:**
   - Đánh giá phân suất tống máu thất trái (LVEF), phát hiện rối loạn vận động vùng và bệnh lý van tim phối hợp.

---

### BƯỚC 4: Đánh giá Xác suất Tiền nghiệm (PTP) mắc bệnh ĐMV

- **Xác suất tiền nghiệm (Pre-test Probability - PTP):** Đánh giá dựa trên Tuổi, Giới tính và Tính chất đau ngực:
  - **PTP `> 15%:`** Ưu tiên lựa chọn các thăm dò chẩn đoán không xâm lấn phù hợp.
  - **PTP `5 - 15%:`** Cân nhắc thăm dò không xâm lấn sau khi đánh giá thêm các yếu tố nguy cơ tim mạch.
  - **PTP `< 5%:`** Khả năng mắc bệnh thấp, không khuyến cáo thăm dò thêm trừ khi có lý do đặc biệt.

---

### BƯỚC 5: Chọn lựa Thăm dò Chẩn đoán Chuyên sâu

Dựa vào PTP, đặc điểm bệnh nhân và điều kiện cơ sở y tế để chọn 1 trong 3 nhóm thăm dò:

1. **Thăm dò chẩn đoán hình ảnh chức năng không xâm lấn (Non-invasive Functional Imaging):**
   - *Phương pháp:* Siêu âm tim gắng sức (thể lực hoặc Dobutamine), Xạ hình tưới máu cơ tim (SPECT/PET gắng sức), Cộng hưởng từ tim gắng sức (CMR).
   - *Ưu tiên:* Bệnh nhân có PTP cao, cần đánh giá vùng thiếu máu cơ tim hoặc khả năng sống còn của cơ tim.
2. **Chụp cắt lớp vi tính động mạch vành (MSCT ĐMV):**
   - *Ưu tiên:* Bệnh nhân có PTP từ thấp đến trung bình, chất lượng hình ảnh dự kiến tốt, cần thông tin chi tiết về giải phẫu mảng xơ vữa.
3. **Chụp động mạch vành qua da (DSA / Invasive Coronary Angiography):**
   - *Chỉ định:* Bệnh nhân được phân tầng nguy cơ cao trên thăm dò không xâm lấn, triệu chứng nặng không đáp ứng điều trị nội khoa tối ưu, hoặc suy tim/rối loạn chức năng thất trái nghi do BMV.

---

### BƯỚC 6: Phân tầng Nguy cơ Biến cố Tim mạch

Nhằm phát hiện nhóm bệnh nhân **nguy cơ cao** (tỷ lệ tử vong tim mạch `> 3%/năm`) có lợi ích rõ rệt từ chiến lược tái thông mạch vành qua da (PCI) hoặc phẫu thuật bắc cầu (CABG):

- **Siêu âm tim gắng sức:** Rối loạn vận động `≥ 3/16` vùng cơ tim.
- **SPECT/PET:** Diện tích thiếu máu cơ tim `> 10%` thất trái.
- **CMR gắng sức:** Giảm tưới máu `≥ 2/16` vùng hoặc `≥ 3` vùng rối loạn chức năng.
- **MSCT / DSA:** Bệnh thân chung ĐMV trái hoặc bệnh 3 nhánh ĐMV có hẹp đoạn gần động mạch liên thất trước (LAD).
- **Đo sinh lý dòng chảy xâm lấn:** Chỉ số FFR `≤ 0,80` hoặc iwFR `≤ 0,89`.

---

## MỘT SỐ BỆNH CẢNH LÂM SÀNG ĐẶC BIỆT

- **Đau thắt ngực do vi mạch (Microvascular Angina):** Đau ngực khi gắng sức nhưng chụp MSCT/DSA không thấy hẹp ĐMV thượng mạc (do rối loạn chức năng vi tuần hoàn).
- **Đau thắt ngực do co thắt (Prinzmetal Angina):** Đau ngực xuất hiện lúc nghỉ (thường về đêm/sáng sớm), ECG lúc đau có ST chênh lên thoáng qua.
- **Thiếu máu cục bộ cơ tim thầm lặng:** Hoàn toàn không đau ngực, gặp ở người đái tháo đường/lớn tuổi, phát hiện qua Holter ECG hoặc tầm soát.
