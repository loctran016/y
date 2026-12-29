# Repo lâm sàng và ClinicalMatrix

Repo này tổ chức ghi chú lâm sàng, sách tham khảo và bệnh án; các skill giúp AI tạo hoặc đối chiếu ma trận ClinicalMatrix theo nguồn. AI là công cụ hỗ trợ đọc và sắp xếp thông tin, không thay thế đánh giá của nhân viên y tế.

## Ba thư mục dữ liệu chính

### `lam-sang/` — ghi chú lâm sàng

Đây là thư viện tra cứu theo triệu chứng, khoa, hội chứng và bệnh học. Điểm vào thường là `lam-sang/0.Triệu chứng học/`: từ triệu chứng của người bệnh, xác định hội chứng cần xem rồi lần theo tài liệu tương ứng trong khoa, ví dụ `lam-sang/Nội Tim mạch/Hội chứng/` hoặc `lam-sang/Nội Hô hấp/Bệnh học/`.

File Markdown có thể chứa các khối mã `matrix`. Đọc nội dung theo vị trí và loại ma trận, không coi mọi bảng là cùng một cấu trúc:

- Tài liệu triệu chứng học thường rà soát cơ quan × cơ chế và các mặt khẳng định, đặc điểm, loại trừ.
- Tài liệu hội chứng trình bày xác định hội chứng, phân thể, chẩn đoán phân biệt và trình tự lập luận; phiên bản skill hiện tại còn có bảng cận lâm sàng theo vai trò.
- Tài liệu nhận bệnh/theo dõi tập trung vào rà soát chẩn đoán chuyển đến, bất thường hiện tại, đáp ứng và phác đồ.

Các ma trận có cấu trúc được tạo bằng skill; ghi chú khác trong `lam-sang/` có thể không phải ClinicalMatrix. Xem file cụ thể trước khi áp dụng quy trình.

### `sach/` — nguồn tham khảo

Chứa tài liệu học tập và sách tham khảo. Khi cần tra cứu, xem `sach/chinh-quy.yaml` trước: người dùng tự liệt kê sách chính quy ở tầng (a). Tiếp theo là sách còn lại trong `sach/Lí thuyết Y khoa/` và các mục khác trong `sach/` ở tầng (b). Search mạng là tầng (c), chỉ dùng khi được người dùng yêu cầu hoặc đồng ý trước. Ghi nguồn, mục/trang nếu có và tầng đã tra.

### `benh-an/` — lưu hồ sơ ca đã ẩn định danh

Mỗi ca ở một thư mục riêng theo dạng `benh-an/<ten-hoi-chung>_<ten-BN>/`, ví dụ `benh-an/suy-tim_bn-001/`. Bên trong dùng `sources/` cho ảnh đã ẩn định danh, `source.txt` cho nội dung trích xuất/ghi chú từ ảnh và `index.md` cho tóm tắt, lập luận và nguồn đối chiếu. Có thể bắt đầu từ `benh-an/_template/`. Không lưu ca thật có họ tên, số hồ sơ, địa chỉ hoặc thông tin nhận dạng.

## Skill tạo ma trận và cách tự sửa

Các hướng dẫn đầy đủ nằm trong `skills/`; chọn đúng skill theo công việc:

| Skill | Dùng khi |
|---|---|
| `tiep-can-trieu-chung` | Lập bản đồ nguyên nhân và các bảng tiếp cận cho một triệu chứng hoặc hội chứng từ nguồn được cung cấp. |
| `tiep-can-hoi-chung` | Soạn ma trận hội chứng: phân thể, tiêu chuẩn, chẩn đoán phân biệt, trình tự chẩn đoán và cận lâm sàng theo vai trò. |
| `nhan-benh-theo-doi` | Nhận người bệnh đã được chẩn đoán/điều trị, rà soát dữ kiện hiện tại, đáp ứng, biến chứng và phác đồ; skill này nối tiếp phần hội chứng. |
| `bien-luan-benh-an-repo` | Đọc ma trận đã có trong repo, đối chiếu dữ kiện ca, lập luận và lưu bệnh án; không dùng để tạo ma trận mới. |

`skills/dinh-dang-matrix.md` là tài liệu cú pháp duy nhất cho khối `matrix`. Khi tự sửa:

1. Mở đúng file `.md` và xác định khối `matrix` cần sửa.
2. Đối chiếu với nguồn gốc; không thêm kiến thức không có trong nguồn mà không đánh dấu `*` và nêu nguồn.
3. Giữ đúng YAML: chuỗi trong ngoặc kép, thụt lề 2 dấu cách, `id` cột duy nhất trong section và khóa `cells` phải khớp `id`.
4. Khi sửa một ma trận, xuất lại toàn bộ khối thay vì chỉ dán phần thay đổi. Không dùng HTML, artifact hoặc JavaScript.
5. Ghi nguồn và để `chưa nêu` khi tài liệu không cung cấp dữ kiện; không biến sự im lặng của nguồn thành kết luận.

## Dùng Claude để tạo ma trận

Claude Projects cho phép đưa tài liệu vào phần knowledge và đặt project instructions dùng chung cho các cuộc trò chuyện trong project. Theo [Claude Help Center](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects), tài khoản miễn phí hiện có thể tạo tối đa 5 project; tài liệu được tải lên project dùng làm ngữ cảnh cho các chat trong project. Hạn mức và giao diện có thể thay đổi, nên kiểm tra hướng dẫn chính thức khi thiết lập.

Gợi ý cấu hình gọn cho tài khoản miễn phí:

1. Tạo một project, ví dụ **ClinicalMatrix — repo y**. Dùng một project chung để dành chỗ cho tối đa 5 project; không tạo project cho từng ca.
2. Trong **Set project instructions**, ghi ngắn: trả lời bằng tiếng Việt; chọn skill đúng phạm vi; chỉ dùng tài liệu đã tải lên/được chỉ định; dẫn đường dẫn nguồn; phân biệt `đã có`, `còn thiếu`, `mâu thuẫn`, `chưa nêu`; không tự search mạng; không bịa số liệu; tuân thủ cú pháp ma trận.
3. Tải vào knowledge các tài liệu hướng dẫn cốt lõi: `skills/dinh-dang-matrix.md` và các skill cần dùng. Với từng yêu cầu, thêm đúng file nguồn/ma trận liên quan từ `lam-sang/` hoặc sách được phép tra; không tải toàn bộ thư viện sách vào mọi cuộc chat.
4. Tạo chat mới trong project cho từng chủ đề hoặc ca. Claude không tự nhìn thấy thư mục repo cục bộ và ngữ cảnh chat riêng không được tự động chia sẻ sang chat khác; hãy tải tài liệu cần dùng vào project hoặc gửi kèm trong chat.
5. Khi skill trong repo được chỉnh sửa, tải lại phiên bản mới vào project và bỏ bản cũ để tránh Claude dùng nhầm hướng dẫn. Kiểm tra ma trận trả về theo file nguồn và `dinh-dang-matrix.md`.

Ví dụ yêu cầu tạo ma trận:

> Dùng skill `tiep-can-hoi-chung`. Chỉ dựa trên tài liệu tôi đã đính kèm; trước tiên nêu nguồn và phạm vi. Tạo đúng phần tôi yêu cầu, xuất toàn bộ YAML trong khối `matrix`, giữ nguyên dữ kiện và đánh dấu `chưa nêu` hoặc `*` theo hướng dẫn. Không tự tìm web.

Không dán dữ liệu người bệnh có định danh vào Claude hay dịch vụ AI khác. Với ca thật, xóa họ tên, số hồ sơ, địa chỉ và thông tin nhận dạng trước; tuân thủ quy định bảo mật của cơ sở.

## Dùng DeepSeek Harness để xử lý bệnh án

Dùng DeepSeek Harness (DSH) cho luồng đọc ảnh nguồn, trích xuất dữ kiện và đối chiếu bệnh án với ma trận trong repo. Chia việc thành các bước: trích dữ kiện từ ảnh → xác nhận chỗ OCR không rõ → chọn ma trận phù hợp → đối chiếu trạng thái → lập luận và ghi nguồn → lưu `index.md`. Không để AI tự lấp dữ kiện còn thiếu.

Plugin có thể hỗ trợ một phần công việc, nhưng không xác nhận tính đúng y khoa:

- **`dsh-image-vision`**: hỗ trợ đọc ảnh/OCR khi mô hình chính không nhận ảnh. Kiểm tra cấu hình provider và luồng dữ liệu trước khi bật. Plugin có thể chuyển ảnh tới dịch vụ vision bên ngoài; không dùng với ảnh bệnh án có định danh, và không gửi ảnh ca thật ra ngoài nếu chưa được phép rõ ràng.
- **`context-guardian`**: hỗ trợ quản lý/thu gọn ngữ cảnh dài. Đọc kỹ chế độ hoạt động, dữ liệu lưu trữ và tương thích phiên bản trước khi cài; bản tóm tắt vẫn cần được đối chiếu với nguồn gốc.
- **`endless-context-manager`**: chỉ bật cho ca hoặc phiên làm việc dài cần quản lý ngữ cảnh; không cần thiết cho ca ngắn.
- **Plugin 4.1 Pro**: chỉ là tùy chọn nếu đã đánh giá thấy mô hình thường suy diễn. Xác nhận đúng tên, nguồn và phiên bản trong DSH marketplace trước khi cài. Đặt thử nghiệm **TODO: so sánh cùng một tác vụ đã ẩn định danh khi bật và tắt plugin**, chấm theo độ bám nguồn, phần suy đoán, khả năng giữ mâu thuẫn và tính nhất quán; không mặc định plugin làm giảm bịa đặt.

Ưu tiên plugin có nguồn, hướng dẫn và quyền truy cập rõ ràng. Kiểm tra quyền đọc file, truy cập mạng, nơi lưu ảnh/ghi chú, API/provider ngoài và chính sách lưu dữ liệu. Cài plugin không đồng nghĩa dữ liệu được xử lý hoàn toàn cục bộ. Nếu chưa xác nhận được các điểm này, xử lý ca đã ẩn định danh hoặc không gửi dữ liệu bệnh án vào công cụ.

## Công cụ trong repo

- `scripts/list_files.py <thư_mục>`: liệt kê file Markdown cùng tiêu đề, metadata và số khối `matrix`; thêm `--json` để xuất JSON.
- `scripts/md_to_docx_pdf.py <file.md|thư_mục>`: tạo DOCX/PDF kế bên Markdown bằng `mdmint` hoặc `pandoc`; không ghi đè file có sẵn trừ khi dùng `--overwrite`.

## Tài liệu tham khảo về công cụ

- [Claude: tạo và quản lý Projects](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)
- [DSH image vision](https://github.com/VeryInt/dsh-image-vision)
- [Context Guardian cho DSH](https://dsh-plugin.org/plugins/luminarisoftwares/context-guardian)
- [Endless plugins cho DSH](https://github.com/endless-frontic/endless-plugins)
- [DSH v4.1 Pro](https://dsh-plugin.org/plugins/chengzhousama/dsh-v41-pro)
