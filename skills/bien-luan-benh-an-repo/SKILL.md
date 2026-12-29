---
name: bien-luan-benh-an-repo
description: "Biện luận bệnh án bằng cách đối chiếu dữ kiện ca với các ma trận đã có trong repo. Dùng khi người dùng yêu cầu «biện luận bệnh án», «tiếp cận ca này», «đọc triệu chứng rồi trỏ qua khoa», «dùng repo lam-sang để lập luận» hoặc «lưu bệnh án vào benh_an». Không dùng để soạn ma trận mới từ giáo trình và không dùng cho ca chỉ có triệu chứng đơn lẻ chưa thành ca bệnh."
---

# Biện luận bệnh án từ ma trận trong repo

## Phạm vi và quyền truy cập

- `lam-sang/`: chỉ đọc; chứa tài liệu triệu chứng học, hội chứng, bệnh học và nhận bệnh/theo dõi.
- `sach/`: chỉ đọc, ngoại trừ được tạo/cập nhật riêng file cấu hình `sach/chinh-quy.yaml`. Không sửa nội dung sách.
- `benh-an/`: lưu ca bệnh, ảnh nguồn và tài liệu đã biện luận.
- Chỉ ghi vào `benh-an/`, `skills/`, `scripts/` và file cấu hình `sach/chinh-quy.yaml`.

## Nguồn gốc và cách diễn giải ma trận

Ma trận trong `lam-sang/` được tạo bởi các skill hiện có, không phải tài liệu tự viết tay:

- `lam-sang/0.Triệu chứng học/`: do `tiep-can-trieu-chung` tạo; thường là bản đồ cơ quan × cơ chế và các bảng khẳng định, đặc điểm, loại trừ.
- `lam-sang/<khoa>/Hội chứng/`: do `tiep-can-hoi-chung` tạo; gồm Bảng 1 xác định hội chứng và mức độ khẩn, Bảng 2 phân thể và tiêu chuẩn chẩn đoán, Bảng 3 chẩn đoán phân biệt, Bảng 4 trình tự chẩn đoán và kết luận.
- `lam-sang/<khoa>/Bệnh học/` hoặc tài liệu nhận bệnh/theo dõi: do `nhan-benh-theo-doi` tạo; ma trận có bốn tab về chẩn đoán, đáp ứng, biến chứng và phác đồ.

Xác định loại tài liệu theo vị trí và nội dung trước khi diễn giải; không áp dụng cấu trúc của loại này cho loại khác. Khi xuất bảng ClinicalMatrix, tuân thủ `skills/dinh-dang-matrix.md`.

## Phân tầng tra cứu sách

Chỉ tra sách khi ma trận không có nội dung cần giải thích về cơ chế, tiêu chuẩn, ngưỡng hoặc vấn đề y khoa khác. Thực hiện đúng thứ tự:

1. **(a) Sách chính quy:** đọc `sach/chinh-quy.yaml` trước, rồi chỉ tra các đường dẫn được liệt kê trong `chinh_quy`. Nếu file không tồn tại hoặc danh sách rỗng, ghi rõ **«chưa cấu hình sách chính quy»** rồi chuyển xuống (b).
2. **(b) Sách khác:** tra các sách còn lại trong `sach/Lí thuyết Y khoa/` chưa thuộc danh sách chính quy, sau đó các sách khác trong `sach/`.
3. **(c) Search mạng:** chỉ khi người dùng yêu cầu rõ hoặc đã được hỏi và đồng ý. Mở nguồn thực tế, ghi rõ đường dẫn đã mở được; không tự ghép URL.

Mỗi lần tra cứu phải ghi nguồn gồm đường dẫn file hoặc link thực tế, mục/trang nếu có, và tầng (a), (b) hoặc (c).

## Quy trình biện luận

1. **Nhận bệnh qua triệu chứng:** tìm tài liệu phù hợp trong `lam-sang/0.Triệu chứng học/`; xác định hội chứng và khoa liên quan. Đây là ma trận do `tiep-can-trieu-chung` tạo.
2. **Trỏ qua khoa:** liệt kê tài liệu trong khoa liên quan, có thể dùng `scripts/list_files.py`; chọn tài liệu hội chứng hoặc bệnh phù hợp, rồi đọc ma trận. Ma trận có thể do `tiep-can-hoi-chung` hoặc `nhan-benh-theo-doi` tạo.
3. **Đối chiếu dữ kiện:** so từng mục trong ma trận với thông tin người dùng cung cấp và đánh dấu `đã có`, `còn thiếu`, `mâu thuẫn` hoặc `chưa nêu`. Không biến dữ kiện chưa nêu thành kết luận. Nếu cần giải thích cơ chế, tiêu chuẩn hay ngưỡng, tra `sach/` theo thứ tự (a) → (b) → (c), tuân thủ điều kiện đồng ý search mạng và ghi nguồn.
4. **Lập luận:** triển khai theo mạch hội chứng → phân thể → mức độ → bệnh nguyên → yếu tố thúc đẩy → bệnh đồng mắc. Mỗi kết luận phải dẫn tới tài liệu ma trận hoặc nguồn sách đã tra.
5. **Lưu bệnh án:** tạo `benh-an/<ten_hoi_chung>_<ten_BN>/` với `sources/`, `source.txt` và `index.md`. Slug hóa không dấu, chữ thường, gạch ngang, ví dụ `suy-tim_bn-001`.
6. **Xuất tài liệu:** chạy `scripts/md_to_docx_pdf.py` trên `index.md` để tạo `index.docx` và `index.pdf` kế bên.

## An toàn và trung thực

- Chỉ đọc `lam-sang/` và `sach/`; chỉ ghi trong `benh-an/`, `skills/`, `scripts/` và `sach/chinh-quy.yaml`.
- Không bịa thêm mục không có trong ma trận hoặc sách. Nội dung cần bổ sung ngoài các nguồn đó phải gắn `*` và nêu nguồn ngoài rõ ràng.
- Không tự động search mạng: chỉ tìm khi người dùng yêu cầu hoặc đã đồng ý sau khi được hỏi.
- Với ca thật, nhắc người dùng xóa họ tên, số hồ sơ và địa chỉ trước khi dán. Không gửi dữ liệu bệnh án ra ngoài máy, trừ trường hợp người dùng yêu cầu search mạng và đã ẩn định danh.
- Không dùng HTML, artifact hoặc JavaScript cho bảng ClinicalMatrix; tuân thủ `skills/dinh-dang-matrix.md`.

## Đầu ra

- Tóm tắt ca trong 1–3 dòng.
- Bảng đối chiếu: dùng khối mã `matrix` nếu người dùng yêu cầu bảng ClinicalMatrix; nếu không, dùng bảng Markdown thông thường.
- Tách riêng mục còn thiếu, mâu thuẫn, chưa nêu và các nội dung có dấu `*`.
- Nêu đường dẫn thư mục bệnh án cùng đường dẫn `index.docx`/`index.pdf` nếu đã tạo.
- Nêu bước tiếp theo cần thiết; chỉ hỏi tối đa một câu làm rõ.

## Kết hợp với các skill khác

Skill này chỉ đọc, phân loại và đối chiếu dữ kiện với tài liệu đã có; không tạo ma trận mới. Khi cần tạo ma trận mới từ nguồn, dùng `tiep-can-trieu-chung` cho triệu chứng hoặc `tiep-can-hoi-chung` cho hội chứng. Khi ca thuộc diện nhận bệnh hoặc theo dõi tiếp, kết hợp khung bốn tab của `nhan-benh-theo-doi`.

## Tự kiểm trước khi trả lời

- Mỗi kết luận đã dẫn nguồn cụ thể chưa?
- Có suy đoán nào chưa được ma trận hoặc sách hỗ trợ không?
- Có vô tình thay `chưa nêu` bằng một kết luận không?
- Ngưỡng đã kèm đủ đơn vị và bối cảnh áp dụng chưa?
- Có thông tin định danh nào cần bỏ không?
- Có tự động search mạng khi chưa được phép không?
