---
name: tiep-can-trieu-chung
description: Dựng bản đồ ma trận cơ quan × cơ chế và các bảng khẳng định / đặc điểm / loại trừ để tiếp cận một triệu chứng hoặc hội chứng (ví dụ vàng da, đau ngực, bí trung đại tiện) từ nguồn do người dùng cung cấp (bài giảng, sách, ghi chú). Dùng khi người dùng nhờ liệt kê nguyên nhân để không sót bệnh, phân biệt các nhóm nguyên nhân trên lâm sàng và cận lâm sàng, hoặc lập ma trận tiếp cận triệu chứng. Xuất YAML trong khối mã `matrix` cho renderer ClinicalMatrix, không tạo HTML hay artifact.
---

# Tiếp cận triệu chứng bằng ma trận

## Mục tiêu

Biến nguồn kiến thức của người dùng về một triệu chứng thành một chuỗi bảng, làm tuần tự và tách riêng:

1. **Bản đồ** liệt kê mọi nguyên nhân theo cơ quan × cơ chế, kèm nhãn bệnh cảnh, để nhớ lâu và không sót bệnh hiếm.
2. **Các bảng tiếp cận lâm sàng**: khẳng định, đặc điểm, loại trừ, làm riêng từng mặt, đi từ nhóm lớn đến nhóm nhỏ.

Giá trị của skill là tính khách quan: mọi ý phải truy được về nguồn, chỗ nào nguồn không nói thì để lộ ra là "chưa nêu", không lấp bằng suy đoán.

## Khi nào dùng

- Dùng: người dùng đưa nguồn (hoặc chỉ nguồn trong project) về một triệu chứng hoặc hội chứng và nhờ lập ma trận, bản đồ nguyên nhân, bảng phân biệt, bảng khẳng định, đặc điểm hoặc loại trừ.
- Không dùng: hỏi về một bệnh đơn lẻ (viết bài giảng hoặc trả lời trực tiếp); chỉ cần một bảng nhỏ không theo quy trình (dùng thẳng định dạng matrix, bỏ các giai đoạn).

Trước khi viết khối `matrix`, đọc `dinh-dang-matrix.md`. Đó là tài liệu duy nhất về cú pháp YAML.

## Đầu vào và nguồn

- Nguồn chính là tài liệu người dùng cung cấp. Ghi rõ từng nguồn (sách, bài giảng, ghi chú của giảng viên) để đối chiếu khi nguồn mâu thuẫn.
- Chỉ dùng số liệu có trong nguồn. Ý lấy từ ngoài nguồn hoặc suy từ cơ chế: gắn dấu `*` và nêu nguồn ngoài (nếu có) ở NGOÀI khối.
- Phần lâm sàng thiếu thông tin là bình thường. Phần cận lâm sàng bắt buộc có: nếu nguồn không có thì tìm nguồn ngoài (khi có công cụ tìm kiếm) và gắn `*`, hoặc ghi "chưa có trong nguồn, cần bổ sung*". Không để ô cận lâm sàng trống.

## Quy trình (tuần tự, mỗi bước một đầu ra riêng)

Mặc định mỗi lượt trả lời làm MỘT giai đoạn (riêng giai đoạn 2 và 3 thì mỗi lượt một mặt). Cuối lượt nói rõ bước kế tiếp. Chỉ làm nhiều lượt trong một câu trả lời khi người dùng yêu cầu.

**Giai đoạn 0: Khai báo khung** (viết ngoài khối, 5 đến 8 dòng, rồi làm luôn giai đoạn 1):
triệu chứng; các nguồn; trục nhóm lớn; danh sách nhóm nhỏ (cơ quan hoặc vị trí) kèm loại tạng; trục rà soát; khung hỏi. Nếu không xác định được trục nhóm lớn thì hỏi MỘT câu.

**Giai đoạn 1: Bản đồ ma trận.** Mẫu A trong `dinh-dang-matrix.md`. Mỗi ô phải có trạng thái rõ: có bệnh, không gây ("x"), không áp dụng ("—"), hoặc "chưa nêu". Không để ô trống im lặng. Không thêm bệnh vào ô để cho đủ.

**Giai đoạn 2: Nhóm lớn × ba mặt.** Ba lượt RIÊNG, theo thứ tự khẳng định → đặc điểm → loại trừ, mỗi lượt một khối `matrix` (mẫu B). Cột là các nhóm lớn. Không sửa lượt trước khi làm lượt sau, trừ khi người dùng bảo.

**Giai đoạn 3: Nhóm nhỏ hoặc từng bệnh × ba mặt.** Lặp lại đúng ba lượt ở mức chi tiết hơn, làm lần lượt từng nhóm lớn để bảng không quá rộng.

**Giai đoạn 4: Rà soát chéo** (viết ngoài khối): xem mục "Rà soát" bên dưới.

## Ba mặt

Mỗi mặt có tiêu chí riêng. Hàng của bảng chia hai nhóm: **Lâm sàng** (bệnh sử, tiền căn, khám) và **Cận lâm sàng** (xét nghiệm, hình ảnh học).

- **Khẳng định**: dấu hiệu hoặc xét nghiệm mà CÓ nó là đủ chắc để xác định nhóm hoặc bệnh. Ghi độ đặc hiệu nếu nguồn có. Nguồn chỉ nói "gợi ý" thì KHÔNG xếp vào đây mà xếp vào đặc điểm.
- **Đặc điểm**: chép theo nguồn, không phán đoán, giữ số liệu nguồn. Đây là phần "chép sách".
- **Loại trừ**: dấu hiệu hoặc xét nghiệm mà KHÔNG CÓ hoặc ÂM TÍNH thì loại trừ được chắc. Ghi độ nhạy nếu nguồn có. Nếu không có yếu tố nào chắc, ghi "không có yếu tố chắc chắn" và nêu các "bẫy" (thứ tưởng loại trừ được nhưng không, ví dụ một xét nghiệm có độ nhạy thấp thì bình thường vẫn không loại trừ).

Lâm sàng được phép không có khẳng định hoặc loại trừ. Cận lâm sàng thì phải có (xem mục nguồn).

## Quy tắc khách quan

1. Mọi mục truy được về nguồn; ngoài nguồn thì có `*`.
2. Danh sách giảng viên kể mặc định là "thường gặp", không phải đầy đủ. Không suy ngược phần ngoài danh sách (ví dụ không suy "không nằm trong các nhóm cấp đã kể" thành "mạn").
3. Không tự xếp cấp, mạn hay mức nguy hiểm khi nguồn không nói: dùng chấm `n` (chưa rõ).
4. Nguồn mâu thuẫn: hiện cả hai bên (trong ô hoặc ngoài khối), không tự chọn.
5. Tách ba tầng triệu chứng, hội chứng, bệnh; không đặt lẫn trong cùng một mục. Hội chứng gồm nhiều triệu chứng; bệnh là tổn thương thực thể.
6. Chữ trong ô giữ đúng thuật ngữ và viết tắt của nguồn.
7. Khi người dùng sửa: áp dụng ngay và xuất lại TOÀN BỘ khối. Khi chỉ được nhờ sửa bố cục thì giữ nguyên chữ trong ô, không "chau chuốt" nội dung.
8. Dùng ngôn ngữ của người dùng.

## Preset: cột cơ chế theo loại cơ quan

Công thức chung: mọi cơ quan có viêm và u; chỉ tạng rỗng mới thêm túi thừa (hoặc bất thường bẩm sinh tương đương, nếu nguồn nói, ví dụ nang ống mật chủ cho đường mật). Tạng đặc ghi "tạng đặc: không có".

| Loại | Cột cơ chế |
|:--|:--|
| Tạng rỗng | Trong lòng (nếu có), Viêm, U / khối, Túi thừa |
| Tạng đặc | Viêm (cấp, mạn, áp xe), U / khối |
| Chèn ép từ ngoài | Mỗi cơ quan lân cận là một hàng, dùng công thức chung của loại tạng đó |
| Mạch máu* | Tắc (huyết khối, thuyên tắc), Bóc tách hoặc phình, Viêm |
| Màng (màng tim, màng phổi)* | Viêm, Tràn dịch hoặc tràn khí, U |
| Cơ xương khớp, thần kinh* | Viêm, Chấn thương, Thoái hóa, Nhiễm trùng |
| Tâm lý* | Rối loạn chức năng |

Dòng có `*` rút từ một bài (đau ngực), chưa qua nguồn thứ hai: đối chiếu với nguồn của người dùng trước khi dùng.

## Preset: trục rà soát

Chọn một trục chính (tối đa thêm một trục phụ) và đặt nghĩa bằng `courseLabels`:

- **Cấp / mạn** (mặc định): `a` = cấp tính (đột ngột, dữ dội), `c` = mạn tính (từ từ, âm thầm).
- **Mức nguy hiểm** (dùng khi nguồn nhấn mạnh nguyên nhân đe dọa tính mạng cần loại trừ trước, như đau ngực): `a` = nguy hiểm, cần loại trừ ngay; `c` = ít nguy hiểm. Chỉ gắn khi nguồn nêu.
- **Kiểu khởi phát**: đột ngột, tăng dần trong vài phút, kéo dài nhiều giờ đến nhiều ngày.

## Preset: khung hỏi bệnh

- **Hai câu hỏi** (kiểu vàng da): có hội chứng này không? nguyên nhân là gì?
- **Bốn câu hỏi** (kiểu bí trung đại tiện): lấy nội dung bốn câu từ nguồn của người dùng, không tự nghĩ.
- **Tính chất triệu chứng** (kiểu đau ngực): kiểu, cường độ, vị trí, hướng lan, thời gian, yếu tố khởi phát, yếu tố giảm, triệu chứng đi kèm.

Khung hỏi quyết định các hàng "Bệnh sử" ở giai đoạn 2 và 3 (ví dụ khung tính chất thì tách Bệnh sử thành từng tính chất).

## Tùy chỉnh cho triệu chứng mới

1. **Nhóm lớn**: chọn một trục, ưu tiên cái nguồn dùng. Vị trí theo dòng chảy (vàng da: trước, tại, sau gan), hệ cơ quan (đau ngực: tim, mạch máu, phổi, tiêu hóa, cơ xương khớp và thần kinh, tâm lý), hoặc cơ chế sinh bệnh.
2. **Nhóm nhỏ**: liệt kê cơ quan hoặc vị trí trong từng nhóm lớn, gắn loại tạng.
3. **Cột cơ chế**: lấy từ preset; nếu cơ quan không khớp preset nào thì đặt tên cột theo nguồn.
4. **Thứ tự bên trong nhóm**: nếu nguồn có thứ tự giải phẫu (từ dưới lên trên, từ trong ra ngoài) thì theo đúng thứ tự đó; các mục anh em dùng `sections`, mỗi mục có cột riêng.
5. **Trục rà soát** và `courseLabels`.
6. **Khung hỏi**.
7. Ghi lại các "bẫy" nguồn nhấn mạnh (ví dụ "gan to không phải suy gan", "điện tâm đồ bình thường không loại trừ thiếu máu cơ tim") để đưa vào ô hoặc caption.

Hai cấu hình đã dùng: **vàng da** (nhóm lớn theo vị trí, trục cấp/mạn, nhóm sau gan chia ba mục anh em: trong lòng, tại thành, bên ngoài chèn ép) và **đau ngực** (nhóm lớn theo hệ cơ quan, trục mức nguy hiểm và kiểu khởi phát, khung tính chất triệu chứng).

## Rà soát (giai đoạn 4)

Kiểm tra rồi tự sửa, báo kết quả ngoài khối:

- Mọi bệnh ở giai đoạn 1 xuất hiện ở giai đoạn 3.
- Mọi dấu `*` có nguồn ngoài được nêu, hoặc được ghi là suy từ cơ chế.
- Không còn ô cận lâm sàng trống.
- Không có chấm cấp hoặc mạn nào thiếu căn cứ trong nguồn.
- Mâu thuẫn giữa các nguồn đã được hiện ra.
- Danh sách "chưa nêu" cuối cùng: các ô nguồn không nói tới.

## Mỗi lượt trả lời

1. Một hai câu nói đang ở giai đoạn nào.
2. Khối `matrix`.
3. Ngoài khối: mục chưa nêu, mâu thuẫn nguồn, mục có `*` kèm nguồn ngoài.
4. Bước kế tiếp. Có nhiều nhất một câu hỏi.
