## Tiếp cận

Đây là Khối 2 (mặc định theo instruction), đã đối chiếu giáo trình với **Định nghĩa toàn cầu NMCT lần V (2026)**, bản thay cho lần IV trong sách.

```matrix
title: "Hội chứng vành cấp: Khối 2 — Định danh & phân thể"
note: "Đỏ = cấp cứu tối khẩn; vàng = cần phân tầng và loại trừ; xanh = ít tối cấp hơn. Dấu * = ngoài giáo trình, cần kiểm chứng; [chờ bệnh học] = khe cắm sẽ đắp sau."
cellStyle: fill
layout: { head: 112, min: 760 }
tabs:
  - label: "3 thể lâm sàng"
    sub: "ECG và troponin"
    default: true
    caption: "ECG tách ST chênh lên khỏi không ST chênh lên; động học troponin tách NMCT không ST chênh lên khỏi đau thắt ngực không ổn định."
    layout: { min: 760 }
    columns:
      - { id: stemi, label: "NMCT ST chênh lên", sub: "tái tưới máu sớm", dot: red, highlight: true }
      - { id: nstemi, label: "NMCT không ST chênh", sub: "troponin động học", dot: amber }
      - { id: uap, label: "ĐTN không ổn định", sub: "troponin không động học", dot: amber }
    rows:
      - name: "Triệu chứng cửa ngõ (móc Y3)"
        group: "Cổng vào & Định hướng"
        cells:
          stemi:
            - { k: LS, t: "Đau thắt ngực kiểu mạch vành lúc nghỉ, thường > 20 phút" }
            - { k: LS, t: "Hoặc khó thở, ngất, ngưng tim" }
          nstemi:
            - { k: LS, t: "Đau lúc nghỉ, kéo dài, có thể kèm vã mồ hôi, buồn nôn" }
          uap:
            - { k: LS, t: "Đau lúc nghỉ > 20 phút, mới khởi phát (CCS ≥ III) hoặc tăng dần" }
      - name: "Dấu nguy kịch / báo động đỏ"
        group: "Cổng vào & Định hướng"
        cells:
          stemi:
            - { k: LS, t: "Bản thân thể này là cấp cứu: không chờ troponin để tái tưới máu*" }
            - { k: LS, t: "Choáng tim, phù phổi cấp, loạn nhịp nguy hiểm, biến chứng cơ học" }
          nstemi:
            - { k: LS, t: "Nguy cơ rất cao, can thiệp < 2 giờ: choáng, đau kháng trị, suy tim cấp" }
            - { k: LS, t: "Loạn nhịp đe dọa tính mạng, ngưng tim, biến chứng cơ học" }
            - { k: CLS, t: "ST-T thay đổi động tái diễn, nhất là ST chênh lên thoáng qua*" }
          uap:
            - { k: LS, t: "Có bất kỳ dấu nguy cơ rất cao nào thì xử trí như cột NSTEMI" }
      - name: "Đặc điểm lâm sàng phân thể"
        group: "Cổng vào & Định hướng"
        cells:
          stemi:
            - { k: LS, t: "Không tách chắc được bằng lâm sàng, phải dựa vào ECG" }
          nstemi:
            - { k: LS, t: "Không tách chắc được với ĐTN không ổn định bằng lâm sàng" }
          uap:
            - { k: LS, t: "Không tách chắc được với NSTEMI bằng lâm sàng" }
      - name: "CLS bước đầu (cửa ngõ)"
        group: "CLS định danh"
        cells:
          stemi:
            - { k: CLS, t: "ECG 12 chuyển đạo trong 10 phút" }
            - { k: CLS, t: "Thêm V3R, V4R khi NMCT vùng dưới; V7–V9 khi nghi thành sau" }
          nstemi:
            - { k: CLS, t: "ECG đo lặp lại khi còn đau" }
            - { k: CLS, t: "hs-cTn lúc 0 giờ và 1 hoặc 2 giờ" }
          uap:
            - { k: CLS, t: "ECG bình thường hoặc ST chênh xuống, T đảo" }
            - { k: CLS, t: "hs-cTn lặp lại để loại NMCT" }
      - name: "Ngưỡng CLS định danh / Tiêu chuẩn"
        group: "CLS định danh"
        cells:
          stemi:
            - { k: CLS, t: "ST chênh lên mới tại điểm J, ≥ 2 chuyển đạo liên tiếp: ≥ 1 mm (trừ V2–V3)" }
            - { k: CLS, t: "V2–V3: nam ≥ 40 tuổi ≥ 2 mm; nam < 40 tuổi ≥ 2,5 mm; nữ ≥ 1,5 mm" }
            - { k: CLS, t: "Hình ảnh gợi ý tắc cấp: de Winter; ST chênh xuống rõ hoặc T tối cấp ở V1–V2*" }
          nstemi:
            - { k: CLS, t: "cTn tăng và/hoặc giảm, ≥ 1 trị số > bách phân vị 99 theo giới*, kèm bằng chứng thiếu máu cục bộ" }
            - { k: CLS, t: "hs-cTnT Elecsys 0h/1h: loại trừ < 5 ng/L, hoặc < 12 và Δ < 3; xác nhận ≥ 52 hoặc Δ ≥ 5" }
          uap:
            - { k: CLS, t: "Không có ST chênh lên" }
            - { k: CLS, t: "cTn không có động học đạt tiêu chuẩn tổn thương cơ tim cấp" }
      - name: "Thang điểm / Phân tầng nặng"
        group: "CLS định danh"
        cells:
          stemi:
            - { k: LS, t: "Giờ khởi phát đau (trong ngày đầu ghi rõ giờ thứ mấy)" }
            - { k: LS, t: "Killip I–IV" }
            - { k: CLS, t: "Định vị vùng nhồi máu trên ECG" }
          nstemi:
            - { k: CLS, t: "GRACE > 140 hoặc NSTEMI xác định: nguy cơ cao, can thiệp < 24 giờ" }
            - { k: CLS, t: "TIMI 0–7 điểm" }
          uap:
            - { k: CLS, t: "GRACE, TIMI (0–2 thấp; 3–4 trung bình; 5–7 cao)" }
      - name: "Bệnh nguyên gợi ý (→ Bệnh học)"
        group: "Nối tầng & Bẫy"
        cells:
          stemi: "Huyết khối trên mảng xơ vữa, bóc tách mạch vành tự phát, thuyên tắc, co thắt [chờ bệnh học]"
          nstemi: "Huyết khối gây tắc không hoàn toàn, MINOCA, co thắt, bóc tách [chờ bệnh học]"
          uap: "Mảng xơ vữa mất ổn định, co thắt mạch vành [chờ bệnh học]"
      - name: "Bẫy chồng lấp & Loại trừ bắt buộc"
        group: "Nối tầng & Bẫy"
        cells:
          stemi:
            - { k: CLS, t: "Viêm màng ngoài tim: ST chênh lan tỏa, PR chênh xuống" }
            - { k: CLS, t: "Block nhánh trái che dấu hiệu: dùng tiêu chuẩn Sgarbossa" }
            - { k: LS, t: "Bóc tách động mạch chủ có thể gây ST chênh: loại trước khi dùng thuốc chống huyết khối*" }
          nstemi:
            - { k: CLS, t: "cTn tăng còn gặp ở thuyên tắc phổi, viêm cơ tim, suy thận, nhiễm trùng huyết" }
            - { k: LS, t: "Người già, đái tháo đường có thể chỉ khó thở" }
            - { k: CLS, t: "Wellens: T hai pha hoặc đảo sâu V2–V3 lúc hết đau*" }
          uap:
            - { k: CLS, t: "Một lần troponin hoặc ECG bình thường không loại trừ, nhất là khi mới đau" }
            - { k: LS, t: "Tìm nguyên nhân đau ngực khác trước khi đóng chẩn đoán" }
  - label: "Phân loại NMCT 2026"
    sub: "theo bối cảnh xảy ra"
    caption: "Troponin tăng đơn độc chỉ là tổn thương cơ tim; NMCT cần thêm bằng chứng thiếu máu cục bộ."
    layout: { min: 860 }
    columns:
      - { id: primary, label: "NMCT nguyên phát", sub: "bệnh lý vành cấp", dot: red, highlight: true }
      - { id: secondary, label: "NMCT thứ phát", sub: "mất cân bằng cung cầu", dot: amber }
      - { id: procedure, label: "NMCT do thủ thuật", sub: "PCI, phẫu thuật tim", dot: blue }
      - { id: injury, label: "Tổn thương không NMCT", sub: "chỉ có troponin", dot: amber }
    rows:
      - name: "Triệu chứng cửa ngõ (móc Y3)"
        group: "Cổng vào & Định hướng"
        cells:
          primary:
            - { k: LS, t: "Đau ngực hoặc tương đương, khởi phát tự nhiên*" }
          secondary:
            - { k: LS, t: "Triệu chứng của bệnh cấp khác, có hoặc không đau ngực*" }
          procedure:
            - { k: LS, t: "Xảy ra quanh PCI hoặc phẫu thuật tim*" }
          injury:
            - { k: LS, t: "Thường phát hiện qua xét nghiệm, bệnh cảnh đa dạng*" }
      - name: "Dấu nguy kịch / báo động đỏ"
        group: "Cổng vào & Định hướng"
        cells:
          primary:
            - { k: LS, t: "Dấu nguy cơ rất cao như tab 1" }
          secondary:
            - { k: LS, t: "Tụt huyết áp, giảm oxy máu, loạn nhịp nhanh, thiếu máu nặng*" }
          procedure:
            - { k: LS, t: "Đau ngực mới, rối loạn huyết động sau thủ thuật*" }
          injury:
            - { k: LS, t: "Độ nặng tùy bệnh nền*" }
      - name: "Đặc điểm lâm sàng phân thể"
        group: "Cổng vào & Định hướng"
        cells:
          primary:
            - { k: LS, t: "Không cần một bệnh cấp khác để giải thích*" }
          secondary:
            - { k: LS, t: "Có tác nhân cấp làm lệch cung cầu oxy*" }
          procedure:
            - { k: LS, t: "Liên quan thời gian với thủ thuật*" }
          injury:
            - { k: LS, t: "Không có bằng chứng thiếu máu cục bộ*" }
      - name: "CLS bước đầu (cửa ngõ)"
        group: "CLS định danh"
        cells:
          primary:
            - { k: CLS, t: "ECG, hs-cTn động học" }
            - { k: CLS, t: "Chụp mạch vành và khảo sát bổ sung tìm cơ chế*" }
          secondary:
            - { k: CLS, t: "Tìm tác nhân: Hb, SpO2, ECG nhịp nhanh*" }
            - { k: CLS, t: "Siêu âm tim, đánh giá mạch vành*" }
          procedure:
            - { k: CLS, t: "cTn trước và sau thủ thuật*" }
          injury:
            - { k: CLS, t: "cTn lặp lại để tách cấp và mạn*" }
      - name: "Ngưỡng CLS định danh / Tiêu chuẩn"
        group: "CLS định danh"
        cells:
          primary:
            - { k: CLS, t: "Tổn thương cơ tim cấp + bằng chứng thiếu máu do bệnh lý vành cấp*" }
          secondary:
            - { k: CLS, t: "Mất cân bằng cung cầu do bệnh cấp khác, KÈM bệnh vành tắc nghẽn không có tổn thương cấp và/hoặc rối loạn vận động vùng mới, mất cơ tim sống*" }
          procedure: "chưa nêu"
          injury:
            - { k: CLS, t: "Cấp: cTn tăng và/hoặc giảm, ≥ 1 trị số > bách phân vị 99 theo giới*" }
            - { k: CLS, t: "Mạn: cTn tăng kéo dài, không động học đáng kể*" }
      - name: "Thang điểm / Phân tầng nặng"
        group: "CLS định danh"
        cells:
          primary:
            - { k: CLS, t: "GRACE, TIMI, Killip theo thể ở tab 1" }
          secondary: "chưa nêu"
          procedure: "chưa nêu"
          injury: "—"
      - name: "Bệnh nguyên gợi ý (→ Bệnh học)"
        group: "Nối tầng & Bẫy"
        cells:
          primary: "Xơ vữa huyết khối, bóc tách tự phát, co thắt, thuyên tắc vành; tái hẹp, huyết khối stent, hỏng cầu nối > 30 ngày* [chờ bệnh học]"
          secondary: "Thiếu máu nặng, loạn nhịp nhanh, tụt huyết áp, giảm oxy máu [chờ bệnh học]"
          procedure: "Biến chứng của can thiệp hoặc phẫu thuật tim [chờ bệnh học]"
          injury: "Suy tim, viêm cơ tim, suy thận, thuyên tắc phổi, nhiễm trùng huyết [chờ bệnh học]"
      - name: "Bẫy chồng lấp & Loại trừ bắt buộc"
        group: "Nối tầng & Bẫy"
        cells:
          primary:
            - { k: CLS, t: "Mạch vành không tắc nghẽn không loại trừ NMCT (MINOCA)" }
          secondary:
            - { k: LS, t: "Có tác nhân cấp vẫn có thể đồng thời có bệnh lý vành cấp*" }
          procedure:
            - { k: CLS, t: "cTn tăng sau thủ thuật đơn thuần chưa đủ gọi NMCT*" }
          injury:
            - { k: CLS, t: "Suy thận làm cTn cao nền: nhìn động học, không nhìn một trị số" }
```

### Ghi chú ngoài bảng

**Nguồn đối chiếu chính**

- *Tiếp cận chẩn đoán bệnh Nội khoa*, Bài 4: Bảng 4.2–4.11, phân độ Killip, lưu đồ 0h/1h, Sơ đồ 4.4.
- Định nghĩa lần V chia NMCT thành nguyên phát, thứ phát và liên quan thủ thuật, thay cho type 1–5.
- Tổn thương cơ tim cấp dùng bách phân vị 99 của troponin theo giới.
- Các hình ảnh ECG gợi ý tắc cấp gồm de Winter và Wellens.
- Mốc can thiệp theo ESC 2020 trong sách, bổ sung ESC 2023 theo kiến thức của mình, chưa đối chiếu toàn văn.

**Chỗ trong giáo trình cần sửa khi học**

- Bảng 4.3 ghi ST chênh xuống ≥ 0,5 **mV**; đúng phải là ≥ 0,5 **mm** (0,05 mV)*.
- Bảng 4.3 cho ST chênh lên trái chiều ≥ 5 mm là 1 điểm; tiêu chuẩn Sgarbossa gốc là **2 điểm**, ngưỡng dương tính ≥ 3*.
- Bảng phân tầng ESC 2015/2018 còn nhóm nguy cơ trung bình; ESC 2023 đã bỏ nhóm này*.

**Sổ nợ `*`, "chưa nêu", `[chờ bệnh học]`**

- Cần đọc toàn văn định nghĩa lần V: tiêu chuẩn NMCT do thủ thuật, đau thắt ngực không ổn định, ngưỡng ECG đầy đủ.
- Phần lớn ô lâm sàng ở tab 2 là suy luận của mình, cần kiểm chứng.
- Ngưỡng 0h/1h phụ thuộc bộ xét nghiệm, phải dùng đúng loại của phòng xét nghiệm. Nhánh loại trừ chỉ bằng trị số rất thấp lúc 0h cần đau đã > 3 giờ*.
- Chờ bệnh học: mô học mảng xơ vữa, MINOCA, bóc tách và co thắt mạch vành.

**Thể đặc biệt không xếp cột:** NMCT thất phải, NMCT thành sau, NMCT trên nền block nhánh hoặc máy tạo nhịp, đột tử.

**Bước kế tiếp:** nên tách Khối 3 cho STEMI và viêm màng ngoài tim cấp, HCVC và bóc tách động mạch chủ, NSTEMI và thuyên tắc phổi, NMCT thứ phát và tổn thương cơ tim cấp.

## Đại cương & Sinh lý bệnh

Hội chứng mạch vành cấp (Acute Coronary Syndrome - ACS) là một tình trạng tổn thương cấp tính ở động mạch vành, gây ra do sự nứt/vỡ *mảng xơ vữa* dẫn đến sự hình thành huyết khối làm tắc nghẽn một phần hoặc toàn bộ lòng động mạch vành một cách đột ngột.

Hội chứng mạch vành cấp được phân thành 3 thể lâm sàng chính dựa trên Điện tâm đồ (ECG) và Chất chỉ điểm sinh học tim (Troponin):

1. **Nhồi máu cơ tim cấp có ST chênh lên (STEMI):** Tắc nghẽn hoàn toàn động mạch vành.
2. **Nhồi máu cơ tim cấp không ST chênh lên (NSTEMI):** Tắc nghẽn không hoàn toàn hoặc hẹp nặng dòng chảy (h.
3. **Cơn đau thắt ngực không ổn định (UA):** Thiếu máu cục bộ cơ tim cấp tính nhưng chưa gây hoại tử cơ tim nên chưa thay đổi động học men tim).

---

## Các yếu tố nguy cơ bệnh mạch vành

1. Nhóm I (Can thiệp điều trị *chắc chắn* cải thiện tiên lượng BMV): Hút thuốc lá, tăng LDL-C, THA, phì đại thất trái, các yếu tố sinh huyết khối
2. Nhóm II (Can thiệp điều trị nhiều *khả năng* cải thiện tiên lượng BMV): ĐTĐ, HDL-C thấp, béo phì, ít vận động thể lực
3. Nhóm III (Can thiệp điều trị có thể làm giảm nguy cơ BMV): Các yếu tố tâm lý xã hội, trầm cảm, lo âu, tăng triglyceride máu, tăng lipoprotein a, tăng homocystein máu, stress oxy hoá, uống rượu nhiều.
4. Nhóm IV (Yếu tố nguy cơ không thể thay đổi): Nam, tiền sử gia đình BMV sớm (nam < 55, nữ < 65), tuổi (nam > 45, nữ > 55)

## Khai thác bệnh sử & Triệu chứng cơ năng

### Đau thắt ngực điển hình

Cơn đau thắt ngực điển hình của BMV theo ACC/AHA có các đặc điểm:

1. Đau ngay sau xương ức với tính chất và thời gian điển
hình: đau thắt chẹn, kiểu đè ép, xiết chặt, bỏng rát;
lan lên cổ, hàm dưới, vai, tay trái; đau < 15ph và ≥ 1ph
2. Xuất hiện khi gắng sức / xúc cảm
3. Giảm khi nghỉ hay khi dùng nitrates

Đau thắt ngực không điển hình: 2/3 tiêu chuẩn trên.
Đau thắt ngực không do tim: 0 - 1 tiêu chuẩn.

> Đau thắt ngực điển hình có thể gặp ở cả HCVC và HCVM

### Đặc điểm cơn đau ngực kiểu thiếu máu cục bộ cơ tim

Cơn đau thắt ngực trong HCVC (cơn đau thắt ngực không ổn định):

- **Vị trí:** Sau xương ức hoặc vùng trước tim.
- **Tính chất:** Đau kiểu đè ép, siết chặt, nặng trĩu, bóp nghẹt như có tảng đá đè lên ngực.
- **Hướng lan:** Lan lên cổ, hàm dưới, vai trái và chạy dọc mặt trong cánh tay trái xuống các ngón tay.
- **Hoàn cảnh xuất hiện:** Đột ngột khởi phát lúc nghỉ ngơi hoặc sau kích động tâm lý, gắng sức.

Nghi ngờ HCVC khi cơn đau ngực mang 1 trong 3 đặc điểm sau:

1. **Đau ngực lúc nghỉ:** Xuất hiện khi nghỉ ngơi và kéo dài, thường **`≥ 20 phút`**.
2. **Đau ngực mới xuất hiện:** Cơn đau mới xuất hiện trong vòng vài tuần gần đây, cường độ dữ dội từ mức **`CCS III`** trở lên.
3. **Đau ngực tăng dần:** Cơn đau thắt ngực ổn định trước đó nay xuất hiện thường xuyên hơn, kéo dài hơn, ngưỡng gắng sức thấp hơn (tăng ít nhất 1 độ CCS hoặc **`≥ CCS III`**).

Đau thắt ngực không ổn định: đau khi nghỉ, kéo dài > 30 phút, đau thắt ngực mới khởi phát và từ CCS III trở lên, tăng nặng và giới hạn hoạt động nhiều hơn

Triệu chứng kèm theo:

- **Phản ứng giao cảm:** Vã mồ hôi hột, da tái lạnh, hồi hộp, lo âu.
- **Triệu chứng hô hấp & tiêu hóa:** Khó thở, mệt lả, buồn nôn, nôn, đau thượng vị (thường gặp ở bệnh nhân lớn tuổi, đái tháo đường hoặc nhồi máu cơ tim thành dưới).

## Thăm khám thực thể

Khám thực thể giúp phân tầng nguy cơ và phát hiện các biến chứng cấp tính:

- Khám sinh hiệu: Tình trạng nhịp tim nhanh/chậm, tụt huyết áp hoặc cơn tăng huyết áp.
- Tìm dấu hiệu suy tim / sung huyết phổi: Nghe được tiếng **`T3`**, **`T4`**, ran ẩm ở hai đáy phổi.

Biến chứng cơ học

- Ám thổi tâm thu mới xuất hiện ở mỏm tim (do hở van hai lá cấp do đứt/nhồi máu cơ nhú) hoặc âm thổi dạng nan hoa ở bờ trái xương ức (do thủng vách liên thất).

### Loại trừ các chẩn đoán phân biệt nguy hiểm

- Khám bắt mạch 2 tay và đo huyết áp 2 bên để loại trừ **Bóc tách động mạch chủ ngực**.
- Tìm dấu hiệu huyết khối tĩnh mạch sâu chi dưới để loại trừ **Thuyên tắc phổi**.

---

## Cận lâm sàng

### Điện tâm đồ (ECG 12 chuyển đạo)

Bắt buộc thực hiện ngay trong vòng **`10 phút`** đầu kể từ khi bệnh nhân tiếp cận y tế. Nếu chưa khẳng định, cần đo lặp lại mỗi **`15 - 30 phút`** trong những giờ đầu.

#### Tiêu chuẩn biến đổi ST-T trong HCMVC

1. **STEMI (Đoạn ST chênh lên):**
   - ST chênh lên mới tại điểm J ở ít nhất 2 chuyển đạo liên tiếp:
     - Chuyển đạo **`V2, V3`**: **`≥ 0,2 mV`** ở nam **`≥ 40 tuổi`**; **`≥ 0,25 mV`** ở nam **`< 40 tuổi`**; **`≥ 0,15 mV`** ở nữ.
     - Các chuyển đạo khác: **`≥ 0,1 mV`** (**`≥ 1 mm`**).
   - Block nhánh trái mới xuất hiện (hoặc nghi ngờ mới xuất hiện).
   - *Lưu ý:* Nếu nghi ngờ nhồi máu thất phải hoặc thành sau, cần đo thêm các chuyển đạo **`V3R, V4R`** và **`V7, V8, V9`**.
2. **NSTEMI / UA (Không ST chênh lên):**
   - ST chênh xuống đi ngang hoặc đi xuống **`≥ 0,05 mV`** (**`≥ 0,5 mm`**) ở 2 chuyển đạo liên tiếp.
   - Sóng T đảo ngược sâu **`≥ 0,1 mV`**.
   - ECG có thể bình thường hoặc chỉ có thay đổi ST-T không đặc hiệu.

### Chất chỉ điểm sinh học tim (Cardiac Biomarkers)

#### Tiêu chuẩn vàng Troponin (cTn)

- Định lượng **Troponin I (cTnI)** hoặc **Troponin T (cTnT)**, ưu tiên sử dụng các xét nghiệm **Troponin siêu nhạy (hs-cTnI / hs-cTnT)**.
- **Tiêu chuẩn chẩn đoán tổn thương cơ tim cấp:** Có sự **tăng và/hoặc giảm động học** của Troponin với ít nhất một giá trị vượt bách phân vị thứ 99 của giới hạn trên bình thường (**`> URL 99th`**).

#### Phác đồ động học Troponin siêu nhạy (hs-cTn)

- Áp dụng phác đồ **`0h/1h`** hoặc **`0h/2h`** (hoặc **`0h/3h`**) theo khuyến cáo ESC/AHA để chẩn đoán xác định nhanh hoặc loại trừ NSTEMI:
  - **Loại trừ nhanh (Rule-out):** Mẫu hs-cTn lúc **`0h`** rất thấp hoặc không có sự thay đổi delta **`Δ`** sau **`1h/2h`**.
  - **Chẩn đoán xác định (Rule-in):** Mẫu hs-cTn lúc **`0h`** cao rõ rệt hoặc có sự gia tăng biến động delta **`Δ`** đáng kể sau **`1h/2h`**.

### Các cận lâm sàng chẩn đoán hình ảnh & hỗ trợ

#### Siêu âm tim tại giường

- Giúp phát hiện rối loạn vận động vùng (giảm động, vô động, nghịch động) ủng hộ chẩn đoán thiếu máu cục bộ cơ tim.
- Đánh giá chức năng tâm thu thất trái (**`EF`**) và tầm soát các biến chứng cơ học (hở van 2 lá cấp, thủng vách liên thất, tràn dịch màng ngoài tim/chèn ép tim).

#### Chụp động mạch vành qua da (DSA)

- Tiêu chuẩn vàng để xác định vị trí, mức độ hẹp/tắc động mạch vành và tiến hành can thiệp tái thông mạch vành cấp cứu.

---

## Phân thể lâm sàng Hội chứng vành cấp

Dựa vào sự kết hợp giữa **Lâm sàng + ECG + Troponin**, phân biệt 3 thể bệnh chính:

| Thể lâm sàng                             | Cơn đau ngực cấp                | Điện tâm đồ (ECG)                                              | Động học Troponin                             |
| :--------------------------------------- | :------------------------------ | :------------------------------------------------------------- | :-------------------------------------------- |
| **STEMI**                                | Điển hình kiểu thiếu máu cục bộ | **ST chênh lên mới** (hoặc Block nhánh trái mới)               | **DƯƠNG TÍNH** (Có động học tăng/giảm)        |
| **NSTEMI**                               | Điển hình kiểu thiếu máu cục bộ | **Không ST chênh lên** (ST chênh xuống, T âm hoặc bình thường) | **DƯƠNG TÍNH** (Có động học tăng/giảm)        |
| **Cơn đau thắt ngực không ổn định (UA)** | Điển hình kiểu thiếu máu cục bộ | **Không ST chênh lên** (ST chênh xuống, T âm hoặc bình thường) | **ÂM TÍNH** (Hoặc không có động học biến đổi) |

---

## Tiếp cận chẩn đoán

### Xác định BN có bị HCVC hay không?

Bệnh sử giúp đến HCVC khi (đặc điểm của đau thắt ngực không ổn định):

- Đau ngực lúc nghỉ tĩnh và kéo dài, thường là trên 20 phút.
- Đau ngực mới xuất hiện, trước đây không có đau ngực mà đau ngực mới xuất hiện với cường độ dữ dội, ít nhất là CCS III.
- Đau ngực tăng dần, trước đây được chẩn đoán là cơn đau thắt ngực ổn định, giờ cơn đau xuất hiện thường hơn, dài hơn, ngưỡng gắng sức xuất hiện thấp hơn (ít nhất là tăng 1 độ theo phân độ CCS hoặc ít nhất là CCS III).

TCTT thường ít trong khi TCCN thường rất phong phú. Khám thực thể chủ yếu để loại trừ các chẩn đoán khác và tìm các biến chứng cơ học của NMCT:

- Rối loạn nhịp
- T3: có nhồi máu rộng và tổn thương cơ tim lan tỏa
Xác định khi ST ↗ thỏa tiêu chuẩn ở ít nhất hai
- Âm thổi tâm thu: hở van hai lá cấp / dãn thất trái / thông liên thất cấp chuyển đạo liên tiếp, có ST ↘ ở chuyển đạo soi
- Tiếng cọ màng ngoài tim: chèn ép tim cấp

Đặc điểm CLS: (chỉ với LS không thể phân biệt đau thắt ngực k ổn định và NMCT)

- ECG: ST chênh lên, ST chênh xuống, sóng T thiếu máu cơ tim, Q hoại tử, block nhánh trái, lớn thất…
- Men tim: Troponin I, T hoặc CK-MB tăng thỏa tiêu chuẩn chẩn đoán NMCT
- Siêu âm tim: rối loạn vận động vùng, hở van 2 lá, thủng vách liên thất…
- Chụp mạch vành và buồng thất trái có cản quang: xác định chính xác ĐMV bị tắc

### 3 thể lâm sàng HCVC

NMCT cấp (không) ST chênh lên

Đau thắt ngực không ổn định:

### Phân độ Killip (Áp dụng trong Nhồi máu cơ tim cấp) trong STEMI

Giúp đánh giá mức độ suy bơm thất trái tại giường và tiên lượng tử vong:

- **Killip I:** Lâm sàng bình thường, không có dấu hiệu suy tim.
- **Killip II:** Có suy tim nhẹ–vừa (ran ẩm **`< 1/2`** phế trường, có tiếng **`T3`** Gallop hoặc tĩnh mạch cổ nổi).
- **Killip III:** Phù phổi cấp (ran ẩm nổ dâng cao **`> 1/2`** phế trường).
- **Killip IV:** Choáng tim (Tụt huyết áp **`HATT < 90 mmHg`**, biểu hiện giảm tưới máu mô ngoại biên).

### Phân tầng nguy cơ trong NSTEMI / UA

Sử dụng các bảng điểm chuẩn hóa (TIMI, GRACE) để lựa chọn chiến lược điều trị can thiệp mạch vành:

- **Group Nguy cơ rất cao (Can thiệp khẩn cấp `< 2 giờ`):** Rối loạn huyết động/choáng tim, đau ngực tái phát kháng trị, rối loạn nhịp nguy hiểm, biến chứng cơ học, suy tim cấp.
- **Group Nguy cơ cao (Can thiệp sớm `< 24 giờ`):** Chẩn đoán xác định NSTEMI dựa vào Troponin, thay đổi ST-T động học, điểm GRACE **`> 140`**.
- **Group Nguy cơ thấp (Can thiệp chọn lọc):** Không thuộc các tiêu chuẩn nguy cơ trên.

### Chẩn đoán biến chứng

Biến chứng cấp:

- Rối loạn nhịp: nhịp nhanh, nhịp chậm, ngoại tâm thu, rối loạn dẫn truyền, rung nhĩ, rung thất…
- Suy bơm: phù phổi cấp, suy tim cấp, choáng (SHH, tụt HA)…
- Cơ học: thủng vách liên thất, vỡ thành tự do, hở 2 lá cấp,  chèn ép tim cấp
- Viêm màng ngoài tim, huyết khối, thuyên tắc, NMCT tái phát

Biến chứng muộn:

- Phình vách thất: ST ↗ sau 1 tháng NMCT
- RL nhịp nhanh thất, EF giảm
- Hội chứng Dressler: BC tăng, tràn dịch màng ngoài tim
- HC vai – bàn tay: viêm kèm xơ hóa quanh khớp bên T
