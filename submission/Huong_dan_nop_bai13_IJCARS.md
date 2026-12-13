# Hướng dẫn nộp bài 13 – International Journal of Computer Assisted Radiology and Surgery (IJCARS, Springer)

Tên bài: Do Lightweight Detectors Miss the Same Lung Nodules? A Prespecified Audit of Eight YOLO Versions on Chest Computed Tomography

Loại bài: Original article. Tổng số từ (gồm tóm tắt, tài liệu tham khảo, chú thích hình, bảng): **4.999 từ** (giới hạn khuyến nghị 3.000–5.000). Tóm tắt có cấu trúc Purpose/Methods/Results/Conclusion, 296 từ (tạp chí ghi "khoảng 200–300"). 6 từ khóa. Hình thức Subscription: không mất phí nếu không chọn Open Choice.

## Các mục tải lên (thư mục Drive của bài 13)

| Mục trên hệ thống nộp bài | File | Ghi chú |
|---|---|---|
| Title page | Title_page.docx | Tên, đơn vị, email, ORCID, lời cảm ơn HCM-UTE, đóng góp tác giả |
| Manuscript (bản ẩn danh, phản biện đọc) | Manuscript_blinded.docx | Không tên tác giả; metadata tác giả đã xóa |
| Manuscript bản đầy đủ (nếu hệ thống chỉ có một ô manuscript và không ẩn danh) | Manuscript_full.docx | Có Statements and Declarations đầy đủ |
| Figure 1–6 | figures/Fig1.eps, Fig2.tif, Fig3.eps … Fig6.eps | Hình màu; EPS vector; Hình 2 là TIFF 600 dpi |
| Electronic Supplementary Material 1 | ESM_1.pdf (bản Word: ESM_1.docx) | Bảng S1–S5, Hình S1, phân tích seed, các amendment |
| Electronic Supplementary Material 2 | ESM_2.zip | Mã, đề cương, nhật ký commit có ngày giờ (đã ẩn danh) |
| Cover letter | Cover_letter.docx | Thầy Nghĩa ký là tác giả liên hệ; ghi tổng số từ |

## Thông tin điền trên hệ thống
- Tác giả 1: Quang-Tuyen Lai (ORCID 0009-0003-9898-9696). Tác giả liên hệ: Thanh-Nghia Nguyen (nghiant@hcmute.edu.vn, ORCID 0000-0001-7366-2257). Nếu anh bấm nộp, chọn thầy là "Corresponding author".
- Đơn vị: Faculty of Electrical and Electronics Engineering, Ho Chi Minh City University of Technology and Engineering (HCM-UTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam.
- Funding: không. Competing interests: không. Ethics: dữ liệu công khai, không cần IRB. Consent: không áp dụng.
- Total word count: 4,999.
- Dùng AI (Claude) đã khai trong mục Methods ("Use of large language models"), đúng quy định Springer.
- Không nộp song song ở tạp chí khác.

## Đã kiểm tra trước khi giao (13/12/2026)
- 5 công thức đánh số (Word equation), 6 hình màu (có ký hiệu/gạch chéo để in trắng đen vẫn đọc được), 3 bảng, Algorithm 1.
- 38 tài liệu tham khảo, cả 37 DOI đã kiểm tra tồn tại (30 qua Crossref, 7 bộ dữ liệu qua DataCite); Holm 1979 không có DOI. **6 bài của chính IJCARS** (tài liệu 13–18). Không có arXiv.
- Mọi con số điền tự động từ file kết quả (results/*.json), 0 chỗ trống.
- Tiếng Anh Mỹ; câu ngắn; bản ẩn danh không còn tên/email/đơn vị.
- Phản biện thử độc lập 3 vòng: vòng 1 Reject → vòng 2 Major revision → vòng 3 Major revision. Vòng 3 kiểm lại toàn bộ số liệu và không tìm thấy sai lệch nào giữa tóm tắt, bài, bảng, hình và phụ lục. Đã sửa mọi điểm sửa được bằng phân tích và lời văn (revision/mock_review_20261213_r3.md).
- Các điểm còn lại cần thí nghiệm mới, được ghi trong phần hạn chế: chưa so với bộ phát hiện ngoài họ YOLO (anh quyết định không chạy); độ nhạy trên NLST thấp vì nhiều nốt nhỏ không rõ loại.
- Bố cục: bảng và hình nối tiếp nhau, không còn trang gần trống (16 trang). Hình chỉ ghi ký hiệu (a), (b) trong hình, phần mô tả nằm ở chú thích, đúng hướng dẫn Springer.

## Mã nguồn
- Kho GitHub của bài 13 đã công khai ngày 13/12/2026 (anh đồng ý): https://github.com/2612108/lung-nodule-yolo-shared-misses. Không đưa link này vào bản ẩn danh; phản biện dùng ESM_2.zip.
