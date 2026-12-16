---
name: matrix
description: Lập ma trận kiến thức (bảng nhiều hàng x nhiều cột, có thể có bộ lọc, tab, nhóm hàng, chấm màu cấp/mạn) dưới dạng một khối YAML ```matrix để dán vào ghi chú Markdown của website. Dùng khi người dùng nhờ "lập bảng", "ma trận", "so sánh nhiều thứ cùng lúc" theo bất kỳ chủ đề nào (y khoa, dược, sinh học, luật, kỹ thuật...). Không tạo HTML, artifact hay JavaScript.
---

# Skill: ma trận kiến thức dạng YAML

Ma trận giúp nhìn nhiều vấn đề cùng lúc: **mỗi hàng là một đối tượng, mỗi cột là một khía cạnh**, mỗi ô chứa vài ý ngắn. Website sẽ tự vẽ giao diện, bạn chỉ cung cấp dữ liệu.

Tài liệu này dành cho **cả AI lẫn người tự gõ tay**. AI đọc phần 1 đến 3 để biết cách trả lời, phần 4 để chọn tùy chọn. Người gõ tay có thể bỏ qua phần 1 và đi thẳng tới phần 5 (khung mẫu) và phần 6 (bảng tra).

---

## 1. Cách trả lời (dành cho AI)

- Trả về **MỘT khối mã markdown có ngôn ngữ `matrix`**, nội dung là YAML. Không tạo HTML, artifact hay JavaScript.
- Không viết giải thích bên trong khối. Nếu cần ghi chú cho người đọc, đặt **ngoài** khối.
- **Chỉ dùng tùy chọn nào thật sự cần.** Không tự bật bộ lọc, không tự thêm tab hay nhóm khi người dùng không yêu cầu và dữ liệu không đòi hỏi. Mặc định là bảng đơn giản nhất.
- Giữ nguyên số liệu, thuật ngữ, tên viết tắt như trong nguồn. Không bịa số liệu. Ý nào chưa chắc hoặc suy luận thì kết thúc bằng dấu `*`.
- Mỗi mục trong ô là **một ý ngắn**, một dòng. Ý dài thì tách thành nhiều mục.
- Một ghi chú có thể chứa **nhiều khối `matrix`** xen với văn bản. Mỗi khối độc lập, có bộ lọc và chú giải riêng.

## 2. Quy tắc YAML (bắt buộc, lỗi ở đây làm cả khối không hiện)

1. **Mọi chuỗi văn bản đặt trong dấu nháy kép** `"..."`. Văn bản có dấu `:` hoặc `#` mà không có nháy sẽ làm YAML hỏng.
2. Trong chuỗi, **đừng dùng dấu nháy kép thẳng** `"`. Dùng “ ” hoặc escape `\"`.
3. Thụt lề bằng **2 dấu cách**, không dùng tab.
4. `id` của cột: chữ thường không dấu, số, gạch ngang; **duy nhất**; không đặt là `true`, `false`, `null`, `yes`, `no`.
5. Khóa trong `cells` **phải trùng `id` của cột**. Gõ sai id thì ô đó mất.
6. Mỗi mục viết trên **một dòng** dạng flow: `- { k: LS, t: "..." }`.
7. Dấu `—` (gạch dài) cũng phải đặt trong nháy: `"—"`.

## 3. Cấu trúc tổng quát

```
khối matrix
├─ (tùy chọn chung: filters, layout, legend, intro, ...)
├─ tabs:  (tùy chọn)  ─ mỗi tab có columns + rows, hoặc sections
│    └─ sections: (tùy chọn) ─ mỗi section có title + columns + rows
└─ hoặc columns + rows trực tiếp (bảng đơn)
        └─ rows ─ cells ─ items
```

Ba cách chia nội dung, chọn **một** cho mỗi khối:

| Cách | Khi nào dùng | Người đọc thấy |
|---|---|---|
| Bảng đơn (`columns` + `rows`) | Một bộ cột duy nhất | Một bảng |
| `sections` | Các nhóm hàng **khác bộ cột**, cần nhìn cùng lúc | Nhiều bảng xếp dọc, mỗi bảng có tiêu đề, dùng chung thanh cuộn ngang |
| `tabs` | Các ma trận **song song, ngang hàng**, mỗi lúc chỉ cần xem một | Các ô bấm để chuyển |
| Nhiều khối `matrix` trong ghi chú | Các ma trận độc lập, cần văn bản xen giữa hoặc bộ lọc riêng | Nhiều ma trận tách biệt |

`sections` có thể nằm trong từng tab (tab có sections thì bỏ qua `columns`/`rows` của chính tab đó).

---

## 4. Hướng dẫn chọn tùy chọn (dành cho AI, người cũng nên đọc)

Đi từ trên xuống, mỗi câu hỏi "có" thì bật tùy chọn tương ứng.

| Câu hỏi | Nếu có thì | Chi tiết |
|---|---|---|
| Các mục trong ô thuộc **hai loại** (vd lâm sàng và cận lâm sàng, ưu điểm và nhược điểm, điều luật và án lệ)? | Gắn `k:` cho từng mục. Thêm `filters: [display]` nếu người đọc cần lọc theo loại | Có từ 2 loại `k` khác nhau thì nhãn tag nhỏ tự hiện trước mỗi mục |
| Hàng thuộc **nhóm** (theo cơ chế, hệ cơ quan, vị trí...) và người đọc muốn xem riêng từng nhóm? | Gắn `group:` cho hàng, thêm `groupLabel`, `filters: [group]` | Hàng cùng nhóm phải đứng liền nhau |
| Hàng hoặc mục có tính chất **cấp / mạn** (hoặc hai trạng thái tương tự)? | Hàng có `course:` (hiện chữ dưới tên hàng) hoặc mục có `c:` (hiện chấm màu đầu dòng) | Chú giải tự có |
| Cần lọc theo cấp / mạn? | `filters: [course]` | Hiếm khi cần, chỉ bật khi được yêu cầu |
| Cần **phân biệt ý chưa kiểm chứng**? | Kết thúc ý bằng `*` | Tự hiện dấu `*` cam và dòng chú thích |
| Cột cần **tiêu đề khối có dòng phụ** (kiểu tổng quan)? | `columnStyle: box`, thêm `sub:` cho cột, `highlight: true` để nhấn cột | `highlight` chỉ thấy rõ khi `columnStyle: box` |
| Ô chỉ có chữ ngắn, không cần viền? | `cellStyle: fill` | Mặc định `outline` có viền |
| Cần vài ô **giới thiệu / điều hướng** phía trên? | `intro:` | Là ô tĩnh, không bấm được |
| Cần **đoạn giải thích** dưới bảng? | `caption:` (theo tab hoặc ở đầu khối) | |
| Ô cần ghi "không có / chưa nêu / không áp dụng"? | Viết chuỗi thay cho danh sách: `cot: "chưa nêu"` | Ô gạch nét đứt |
| Nội dung dài, cột nhiều? | Chỉnh `layout: { head, min }` | Hẹp hơn `min` thì người đọc vuốt ngang |

Nguyên tắc: **ít nhất có thể**. Nếu không chắc có cần bộ lọc hay tab không, đừng thêm.

---

## 5. Khung mẫu để copy (người tự gõ)

Xóa dòng nào không dùng. Dòng có dấu `#` là chú thích, không cần chép.

````md
```matrix
title: "Tên ma trận"                  # tiêu đề, tùy chọn
filters: [display, group]             # bộ lọc muốn có, tùy chọn
groupLabel: "Nhóm"                    # tên bộ lọc theo group
layout: { head: 100, min: 600 }       # px: độ rộng cột đầu / độ rộng tối thiểu
columnStyle: plain                    # plain | box
cellStyle: outline                    # outline | fill
legend: [a, c]                        # ghim chú giải chấm màu, tùy chọn
caption: "Giải thích dưới bảng"       # tùy chọn
columns:
  - { id: cot-1, label: "Cột 1", sub: "dòng phụ", dot: green }
  - { id: cot-2, label: "Cột 2", dot: gray }
rows:
  - name: "Hàng 1"
    sub: "dòng phụ"
    group: "Nhóm A"
    course: a
    cells:
      cot-1:
        - { k: LS, t: "Ý thuộc loại thứ nhất" }
        - { k: CLS, t: "Ý thuộc loại thứ hai" }
      cot-2: "—"
```
````

---

## 6. Bảng tra đầy đủ

### 6.1. Tùy chọn ở đầu khối (đều không bắt buộc)

| Khóa | Giá trị | Mặc định | Tác dụng |
|---|---|---|---|
| `title` | chuỗi | không | Tiêu đề trên cùng của cả khối |
| `filters` | danh sách trong `display`, `group`, `course` | không có bộ lọc nào | Bộ lọc được phép hiện. Chỉ hiện khi dữ liệu đủ điều kiện (xem 6.6) |
| `groupLabel` | chuỗi | `Nhóm` | Nhãn của bộ lọc theo group |
| `kinds` | `{ MÃ: "Nhãn" }` | `LS: Lâm sàng`, `CLS: Cận lâm sàng` | Nhãn nút lọc cho các mã `k` |
| `courseLabels` | `{ a, c, n, x }` | Cấp / Mạn / Chưa nói rõ / Không liên quan | Chữ trong chú giải chấm màu |
| `legend` | danh sách trong `a`, `c`, `n`, `x` | tự lấy những mã có trong ma trận đang xem | Ghim chú giải, luôn hiện đủ ở mọi tab |
| `columnStyle` | `plain` hoặc `box` | `plain` | `box`: tiêu đề cột dạng khối, chữ to, có dòng phụ |
| `cellStyle` | `outline` hoặc `fill` | `outline` | `fill`: ô nền phẳng không viền |
| `layout` | `{ head: số, min: số }` (px) | `head: 96`, `min: head + số cột x 150` | `head` là độ rộng cột đầu; `min` là độ rộng tối thiểu, hẹp hơn thì cuộn ngang |
| `intro` | danh sách ô | không | Ô giới thiệu phía trên (6.2) |
| `note` | chuỗi hoặc `false` | tự hiện câu về dấu `*` nếu có | Chú thích dưới bảng. `false` tắt chú thích tự động |
| `caption` | chuỗi | không | Đoạn giải thích dưới bảng (ở đầu khối thì dùng cho bảng đơn) |
| `tabs` | danh sách tab | không | Xem 6.3 |
| `columns`, `rows` | | | Bảng đơn, xem 6.4 và 6.5 |

### 6.2. `intro`

```yaml
intro:
  - { label: "Tiêu đề ô", sub: "dòng phụ", highlight: true }
```
`sub` và `highlight` tùy chọn. Khi có `tabs`, các ô tab được xếp tiếp sau các ô `intro` trong cùng một hàng lưới.

### 6.3. `tabs` và `sections`

```yaml
tabs:
  - label: "Tên tab"             # bắt buộc khi có từ 2 tab
    sub: "dòng phụ"              # tùy chọn
    default: true                # tab mở sẵn; không ghi thì là tab đầu
    layout: { min: 520 }         # tùy chọn, thay cho min chung
    caption: "..."               # tùy chọn
    columns: [...]               # bảng đơn trong tab
    rows: [...]
    # hoặc dùng sections thay cho columns/rows:
    sections:
      - title: "Tiêu đề mục"
        columns: [...]
        rows: [...]
```
- Chỉ có 1 tab thì không hiện ô chọn tab.
- Bộ lọc người đọc đã chọn **được giữ nguyên** khi chuyển tab.
- Mỗi section có bộ cột riêng, nhưng dùng chung `head`, `min` và thanh cuộn ngang.

### 6.4. Cột (`columns`)

```yaml
- { id: bam-sinh, label: "Bẩm sinh", sub: "dòng phụ", dot: green, highlight: true }
```
| Khóa | Bắt buộc | Ý nghĩa |
|---|---|---|
| `id` | có | Khóa để `cells` tham chiếu |
| `label` | có | Tên cột |
| `sub` | không | Dòng phụ nhỏ (đẹp nhất với `columnStyle: box`) |
| `dot` | không | Chấm màu trước tên cột |
| `highlight` | không | Nhấn cột (chỉ thấy khi `columnStyle: box`) |

### 6.5. Hàng (`rows`) và ô (`cells`)

```yaml
- name: "Tên hàng"
  sub: "dòng phụ"
  dot: red
  course: a
  group: "Tên nhóm"
  cells:
    cot-1:
      - { k: LS, t: "Có loại" }
      - { c: c, t: "Có chấm màu" }
      - "Mục trơn, không gắn gì"
    cot-2: "chưa nêu"
```
| Khóa của hàng | Ý nghĩa |
|---|---|
| `name` | Tên hàng, bắt buộc |
| `sub` | Dòng phụ dưới tên hàng |
| `dot` | Chấm màu trước tên hàng |
| `course` | `a` hiện "Cấp", `c` hiện "Mạn", `n` hiện "Chưa rõ", kèm chấm màu, dưới tên hàng. `x` không hiện chữ |
| `group` | Gom hàng dưới một thanh tiêu đề; hàng cùng nhóm phải đứng liền nhau |
| `cells` | Khóa là `id` cột |

Một ô có ba dạng:

| Viết | Hiển thị |
|---|---|
| Danh sách mục | Ô có nội dung |
| Một chuỗi, vd `"chưa nêu"` hoặc `"—"` | Ô gạch nét đứt, chữ mờ |
| Bỏ trống hoặc `[]` | Ô thường chứa dấu `—` |

(Có thể viết `cells` dạng mảng theo thứ tự cột thay cho khóa id, nhưng nên dùng khóa id để tránh nhầm thứ tự.)

### 6.6. Một mục trong ô

| Viết | Ý nghĩa |
|---|---|
| `"Văn bản"` | Mục trơn |
| `{ t: "...", k: LS, c: a, u: true }` | Mục đầy đủ |

| Trường | Giá trị | Tác dụng |
|---|---|---|
| `t` | chuỗi, bắt buộc | Nội dung. **Kết thúc bằng `*`** = chưa có trong nguồn, cần kiểm chứng (tự hiện dấu `*` cam) |
| `k` | mã loại, vd `LS`, `CLS` hoặc mã tự đặt | Gắn loại. Có từ 2 loại khác nhau thì tag nhỏ tự hiện trước mục; thêm `filters: [display]` để lọc. Mã tự đặt thì khai báo nhãn trong `kinds` |
| `c` | `a`, `c`, `n`, `x` | Chấm màu đầu dòng |
| `u` | `true` | Đánh dấu chưa kiểm chứng (tương đương dấu `*`) |

Ý nghĩa mã `c`:

| Mã | Chấm | Ý |
|---|---|---|
| `a` | cam | cấp |
| `c` | tím | mạn |
| `n` | xám | chưa nói rõ |
| `x` | vòng rỗng, chữ mờ | không gây ra, không liên quan |

Màu `dot` của cột và hàng: `green`, `red`, `gray`, `amber`, `blue`, hoặc mã màu `#rrggbb`.

### 6.7. Bộ lọc làm gì và khi nào hiện

| Bộ lọc | Nút | Điều kiện hiện | Tác dụng |
|---|---|---|---|
| `display` | Cả hai / mỗi loại `k` | có từ 2 loại `k` khác nhau | Chỉ giữ mục đúng loại; ô hết mục thì hiện `—` |
| `group` | Tất cả / từng nhóm | có từ 2 `group` khác nhau | Chỉ giữ hàng thuộc nhóm |
| `course` | Tất cả / Cấp / Mạn | luôn hiện khi được liệt kê | Làm **mờ** mục không đúng cấp / mạn (mục không có `c` thì lấy `course` của hàng) |

Ghi `filters` mà dữ liệu không đủ điều kiện thì bộ lọc đó đơn giản không hiện, không gây lỗi.

### 6.8. Hành vi tự động cần biết

- **Chú giải chấm màu** tự có khi có `course` hoặc `c`. Ghim cố định bằng `legend`.
- **Dòng chú thích dấu `*`** tự có khi có mục kết thúc bằng `*`. Muốn dùng câu của mình thì ghi `note: "..."`; muốn tắt thì `note: false` (thường khi `caption` đã giải thích).
- **Cuộn ngang:** ma trận luôn giữ hình dạng bảng, hẹp hơn `layout.min` thì người đọc vuốt ngang, thanh cuộn được ẩn. Cột cuối bị cắt là bình thường. Nếu thấy chật, tăng `min`.
- **Lỗi cú pháp** chỉ làm khung báo lỗi vàng hiện ở đúng khối đó, không làm hỏng cả ghi chú.

---

## 7. Ví dụ (nội dung chỉ để minh họa định dạng, không phải khuyến cáo)

### A. Bảng đơn giản nhất, không tùy chọn nào

````md
```matrix
columns:
  - { id: co-che, label: "Cơ chế" }
  - { id: chi-dinh, label: "Chỉ định điển hình" }
  - { id: tac-dung-phu, label: "Tác dụng phụ hay gặp" }
rows:
  - name: "Ức chế men chuyển"
    cells:
      co-che:
        - "Ức chế chuyển angiotensin I thành II"
      chi-dinh:
        - "Suy tim"
        - "Bệnh thận đái tháo đường có đạm niệu"
      tac-dung-phu:
        - "Ho khan"
        - "Tăng kali máu"
  - name: "Chẹn kênh canxi (dihydropyridine)"
    cells:
      co-che:
        - "Giãn mạch ngoại biên"
      chi-dinh:
        - "Tăng huyết áp tâm thu đơn độc ở người lớn tuổi"
      tac-dung-phu:
        - "Phù cổ chân"
        - "Đỏ bừng mặt"
```
````

### B. Hai loại mục + nhóm hàng + cấp / mạn + bộ lọc

````md
```matrix
filters: [display, group]
groupLabel: "Hệ cơ quan"
layout: { head: 116, min: 560 }
columns:
  - { id: khang-dinh, label: "Khẳng định", dot: green }
  - { id: goi-y, label: "Gợi ý", dot: gray }
rows:
  - name: "Bóc tách động mạch chủ"
    course: a
    group: "Tim mạch"
    cells:
      khang-dinh:
        - { k: CLS, t: "CT mạch máu thấy mạc bóc tách" }
      goi-y:
        - { k: LS, t: "Đau xé dữ dội lan ra lưng" }
        - { k: LS, t: "Huyết áp hai tay chênh lệch*" }
  - name: "Thuyên tắc phổi"
    course: a
    group: "Hô hấp"
    cells:
      khang-dinh:
        - { k: CLS, t: "CT mạch máu phổi thấy huyết khối" }
      goi-y:
        - { k: LS, t: "Khó thở đột ngột" }
        - { k: CLS, t: "D-dimer tăng (độ đặc hiệu thấp)" }
```
````

### C. Tab (hai ma trận song song, bộ cột khác nhau)

````md
```matrix
layout: { head: 96, min: 520 }
cellStyle: fill
tabs:
  - label: "Hồng cầu nhỏ"
    sub: "Thiếu sắt, thalassemia"
    default: true
    caption: "Ferritin là xét nghiệm phân biệt nhanh nhất. Dấu * là chưa kiểm chứng."
    columns:
      - { id: cls, label: "Cận lâm sàng" }
      - { id: ls, label: "Gợi ý lâm sàng" }
    rows:
      - name: "Thiếu sắt"
        cells:
          cls:
            - "Ferritin giảm"
            - "Sắt huyết thanh giảm"
          ls: "chưa nêu"
      - name: "Thalassemia"
        cells:
          cls:
            - "Ferritin bình thường hoặc tăng"
            - "Điện di Hb bất thường*"
          ls:
            - "Tiền sử gia đình"
  - label: "Hồng cầu to"
    sub: "Thiếu B12, thiếu folate"
    columns:
      - { id: cls, label: "Cận lâm sàng" }
      - { id: ls, label: "Lâm sàng" }
      - { id: luu-y, label: "Lưu ý" }
    rows:
      - name: "Thiếu vitamin B12"
        cells:
          cls:
            - "Vitamin B12 giảm"
          ls:
            - "Tê bì, rối loạn thần kinh"
          luu-y:
            - "Bù folate đơn thuần có thể che lấp triệu chứng thần kinh"
```
````

### D. Sections (nhiều bảng xếp dọc, mỗi bảng một bộ cột)

````md
```matrix
layout: { head: 100, min: 520 }
cellStyle: fill
sections:
  - title: "1. Theo vị trí đau"
    columns:
      - { id: goi-y, label: "Gợi ý" }
    rows:
      - name: "Hố chậu phải"
        cells:
          goi-y:
            - { c: a, t: "Viêm ruột thừa" }
            - { c: c, t: "Bệnh Crohn" }
  - title: "2. Theo cơ chế"
    columns:
      - { id: tac, label: "Tắc" }
      - { id: viem, label: "Viêm" }
    rows:
      - name: "Ruột non"
        cells:
          tac:
            - { c: a, t: "Tắc ruột do dính" }
          viem: "—"
```
````

---

## 8. Kiểm tra trước khi gửi (AI và người)

- [ ] Khối mở bằng ` ```matrix ` và đóng bằng ` ``` `.
- [ ] Mọi chuỗi trong nháy kép; không có dấu `"` thẳng bên trong chuỗi.
- [ ] Thụt lề đúng 2 dấu cách, không có tab.
- [ ] Mọi khóa trong `cells` đều khớp một `id` cột; `id` không trùng nhau.
- [ ] Hàng cùng `group` đứng liền nhau.
- [ ] Mỗi tab có `label` (khi có từ 2 tab); chỉ một tab có `default: true`.
- [ ] Chỉ bật `filters` khi người dùng cần, và dữ liệu có đủ `k` hoặc `group` để lọc.
- [ ] Số liệu, thuật ngữ đúng nguồn; ý suy luận có dấu `*`.
- [ ] Không có HTML, không có JavaScript.

## 9. Lỗi thường gặp

| Triệu chứng | Nguyên nhân thường gặp |
|---|---|
| Khung báo lỗi vàng "Không đọc được ma trận" | YAML sai: thiếu nháy kép quanh chuỗi có dấu `:`, thụt lề sai, dùng tab |
| Báo "Thiếu `columns`" hoặc "Thiếu `rows`" | Quên khai báo, hoặc thụt lề làm `rows` lọt vào trong `columns` |
| Một ô trống `—` dù đã nhập | Khóa trong `cells` gõ sai `id` cột |
| Không thấy bộ lọc | Chưa ghi `filters`, hoặc dữ liệu chỉ có một loại `k` / một nhóm |
| `highlight: true` không thấy gì | Cần `columnStyle: box` |
| Cột cuối bị cắt | Bình thường, người đọc vuốt ngang; hoặc tăng `layout.min` |
| Hai thanh nhóm tách rời nhau | Hàng cùng `group` không đứng liền nhau |
