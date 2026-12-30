# Định dạng ma trận (`matrix`)

Dùng khi skill tiep-can-trieu-chung (tiep-can-trieu-chung.skill.md) hoặc tiep-can-hoi-chung (tiep-can-hoi-chung.skill.md) hoặc nhan-benh-theo-doi (nhan-benh-theo-doi.skill.md) cần xuất bảng. Bảng được vẽ bởi renderer ClinicalMatrix từ YAML trong khối mã có ngôn ngữ `matrix`.

## Quy tắc đầu ra

1. KHÔNG tạo HTML, artifact hay JavaScript. Không dùng công cụ vẽ hình (Visualizer, Artifact) khi đang làm ma trận.
2. Mỗi bản là MỘT khối mã markdown có ngôn ngữ `matrix`, nội dung là YAML theo schema bên dưới. Mỗi giai đoạn một bản, làm tuần tự. Không gộp nhiều bản vào một khối, không gộp ba mặt khẳng định, đặc điểm, loại trừ vào cùng một khối.
3. Bên trong khối chỉ có dữ liệu. Lời giải thích, câu hỏi, danh sách mục chưa có nguồn đặt NGOÀI khối. Văn bản trong khối chỉ nằm ở các trường `title`, `caption`, `note`.
4. Chỉ bật `filters`, `intro`, `columnStyle` khi người dùng yêu cầu. `tabs`, `sections`, `group`, `legend`, `caption` dùng theo mục "Khi nào dùng cấu trúc nào".
5. Khi người dùng sửa một bản đã có, xuất lại TOÀN BỘ khối, không chỉ phần đổi. Sửa bố cục thì giữ nguyên chữ trong ô.

## Quy tắc YAML

- Mọi chuỗi đặt trong dấu nháy kép "...". Văn bản y khoa có dấu ":" nên không được bỏ nháy.
- Trong chuỗi KHÔNG dùng dấu nháy kép; dùng nháy đơn ' hoặc « ».
- Thụt lề 2 dấu cách, không dùng tab.
- Mỗi mục trong một ô viết trên một dòng: `{ c: a, t: "..." }`.
- `id` cột: chữ thường, số, gạch ngang; duy nhất trong cùng một section. Khóa trong `cells` phải khớp `id` cột của đúng section đó.
- Giữ nguyên số liệu, thuật ngữ và tên viết tắt như nguồn. Mỗi mục ngắn gọn, một ý.

## Schema

### Gốc khối (đều tùy chọn)

```
title: "..."                    # tiêu đề phía trên
note: "..."                     # chú thích dưới bảng; note: false = tắt dòng tự động "Dấu * ..."
legend: [a, c, n, x]            # ghim các mục chú giải chấm; mặc định chỉ hiện chấm có trong bảng
courseLabels: { a: "...", c: "...", n: "...", x: "..." }   # chữ trong chú giải chấm, nút lọc Bệnh cảnh và dòng cấp/mạn dưới tên hàng (riêng x chỉ ở chú giải)
kinds: { LS: "Lâm sàng", CLS: "Cận lâm sàng" }              # đổi chữ hiển thị của k
filters: [display, group, course]   # mặc định KHÔNG có bộ lọc nào
groupLabel: "..."               # tên bộ lọc group
layout: { head: 92, min: 600 }  # độ rộng cột đầu và độ rộng tối thiểu (px), vượt thì cuộn ngang
columnStyle: box                # box = tiêu đề cột dạng khối; mặc định plain
cellStyle: fill                 # fill = ô nền phẳng không viền; mặc định outline
intro:                          # các ô giới thiệu phía trên bảng
  - { label: "...", sub: "...", highlight: true }
tabs: [...]                     # nhiều bảng sau các thẻ bấm được; hoặc columns + rows (hoặc sections) ở gốc
```

### Tab (trong `tabs`)

```
- label: "Tên thẻ"
  sub: "dòng phụ của thẻ"
  default: true                 # một tab duy nhất mở sẵn
  caption: "..."                # chữ dưới bảng của riêng tab
  layout: { min: 520 }          # độ rộng tối thiểu riêng của tab
  columns: [...]  rows: [...]   # một bảng, HOẶC
  sections: [...]               # nhiều mục anh em, mỗi mục một bảng
```

### Section (trong `sections`)

```
- title: "1. Tên mục"
  columns: [...]
  rows: [...]
```

### Cột

```
- { id: ma-ngan, label: "Tên cột", sub: "dòng phụ", dot: green, highlight: true }
# sub, dot, highlight tùy chọn. dot: green | red | gray | amber | blue (hoặc #rrggbb)
```

### Hàng

```
- name: "Tên hàng"
  sub: "dòng phụ"               # tùy chọn
  dot: green                    # tùy chọn
  course: a                     # tùy chọn: a, c, n (hiện dưới tên hàng)
  group: "Tên nhóm"             # tùy chọn: các hàng cùng nhóm phải đứng liền nhau
  cells:
    ma-ngan:
      - { k: LS, t: "Dấu hiệu lâm sàng" }
      - { k: CLS, t: "Xét nghiệm hoặc hình ảnh học" }
      - { c: a, t: "Mục có chấm" }
      - "Mục không phân loại"
    cot-khac: "chưa nêu"        # chuỗi thay cho danh sách = ô gạch nét đứt có ghi chú
    cot-nua: []                 # hoặc bỏ trống = ô thường chứa dấu "—"
```

### Mục trong ô

- `t`: nội dung. Bắt buộc.
- `k`: LS (lâm sàng) hoặc CLS (cận lâm sàng).
- `c`: a, c, n, x. Hiện thành chấm màu đầu dòng. `k` và `c` dùng được cùng lúc.
- `u: true` hoặc dấu `*` cuối `t`: đánh dấu ý chưa có trong nguồn, cần kiểm chứng.

## Khi nào dùng cấu trúc nào

- `tabs`: các nhóm song song, mỗi nhóm có bộ hàng và cột riêng (ví dụ trước gan, tại gan, sau gan).
- `sections`: trong một tab, các mục ANH EM theo thứ tự, mỗi mục có bộ cột riêng. Mục con của mục này chỉ nằm trong mục đó, không dùng chung cột với mục khác.
- `group`: thanh tiêu đề gom hàng, dùng chung bộ cột.

## Mẫu bố cục

**A. Bản đồ cơ quan × cơ chế (giai đoạn 1).** `tabs` theo nhóm lớn; hàng là cơ quan hoặc vị trí; cột là cơ chế; mục có `c`; dùng `cellStyle: fill`, `legend`. Công thức chung: viêm, u; thêm túi thừa chỉ cho tạng rỗng (tạng đặc ghi "tạng đặc: không có"). Chưa nêu thì ghi "chưa nêu"; không áp dụng thì ghi "—".

**B. Ba mặt (giai đoạn 2 và 3).** Mỗi mặt (khẳng định, đặc điểm, loại trừ) một khối riêng. Cột là nhóm (nhóm lớn trước, rồi nhóm nhỏ hoặc từng bệnh). Hàng dùng `group`: "Lâm sàng" (Bệnh sử, Tiền căn, Khám) và "Cận lâm sàng" (Xét nghiệm, Hình ảnh học). Ô lâm sàng được phép ghi "không có yếu tố chắc chắn". Ô cận lâm sàng không để trống.

## Quy ước nội dung của ô

- `c`: a = hay biểu hiện cấp; c = hay biểu hiện mạn; n = nguồn chưa nói rõ; x = không gây ra hoặc không liên quan. Với triệu chứng không dùng trục cấp/mạn, đổi nghĩa bằng `courseLabels` và chỉ gắn chấm khi nguồn nêu rõ.
- KHÔNG tự xếp cấp hay mạn khi nguồn không nói: dùng `n`. Danh sách giảng viên kể mặc định là "thường gặp", không phải đầy đủ, nên không suy ngược phần ngoài danh sách.
- Dấu `*` = không có trong nguồn người dùng cung cấp (suy từ cơ chế hoặc lấy từ nguồn ngoài). Nguồn ngoài nêu rõ ở ngoài khối.
- Không đặt lẫn triệu chứng, hội chứng và bệnh trong cùng một mục.

## Ví dụ cấu trúc (chỉ minh họa định dạng)

```matrix
cellStyle: fill
legend: [a, c]
tabs:
  - label: "Nhóm A"
    sub: "mô tả ngắn"
    default: true
    sections:
      - title: "1. Mục một"
        columns:
          - { id: cot-1, label: "Cột 1" }
        rows:
          - name: "Hàng 1"
            cells:
              cot-1:
                - { c: a, t: "Mục ví dụ" }
```

```matrix
title: "Khẳng định: nhóm lớn"
cellStyle: fill
columns:
  - { id: nhom-1, label: "Nhóm 1" }
  - { id: nhom-2, label: "Nhóm 2" }
rows:
  - name: "Bệnh sử"
    group: "Lâm sàng"
    cells:
      nhom-1:
        - { t: "Mục ví dụ" }
      nhom-2: "không có yếu tố chắc chắn"
  - name: "Xét nghiệm"
    group: "Cận lâm sàng"
    cells:
      nhom-1:
        - { t: "Mục ví dụ" }
      nhom-2:
        - { t: "Mục chưa có nguồn*" }
```
