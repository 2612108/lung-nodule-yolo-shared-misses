# Tóm tắt bài 13 cho thầy (13/12/2026)

**Tên bài:** Do Lightweight Detectors Miss the Same Lung Nodules? A Prespecified Audit of Eight YOLO Versions on Chest Computed Tomography

**Tạp chí dự kiến:** International Journal of Computer Assisted Radiology and Surgery (IJCARS, Springer, SCIE). Nộp dạng Subscription, không mất phí.

**Câu hỏi:** Trong hệ thống AI phổi, bộ phát hiện chọn vị trí nốt, sau đó mô hình phân loại mới chấm ác tính. Nốt bị bỏ sót thì không bao giờ được chấm. Bài hỏi hai điều:
- Các phiên bản YOLO liên tiếp (từ v5 đến YOLO26) có bỏ sót cùng những nốt không?
- Nốt bán đặc (kính mờ, bán đặc) có bị bỏ sót nhiều hơn không?

**Cách làm:**
- Huấn luyện 8 phiên bản YOLO nano với cùng một công thức trên 629 ca LIDC-IDRI.
- Kiểm tra trên toàn bộ thể tích CT của 179 ca LIDC-IDRI (237 nốt) và của 492 ca NLST bên ngoài (1.612 nốt).
- Đề cương, tiêu chí chính và phương pháp thống kê được ghi và commit trước khi huấn luyện.
- Mỗi phiên bản được huấn luyện thêm 3 seed.

**Kết quả chính:**
- Các phiên bản bỏ sót trùng nhau rất nhiều. Trên LIDC, Jaccard là 0,61, trong khi mức trùng ngẫu nhiên chỉ là 0,10. Có 20 nốt bị cả 8 phiên bản bỏ sót.
- Giả thuyết chính (nốt bán đặc chiếm nhiều trong nhóm bị bỏ sót chung) **không được xác nhận**. Trên LIDC, OR là 3,45. Trên NLST, ước lượng không đủ chính xác (khoảng tin cậy 0,48–4,41).
- Đổi phiên bản YOLO chỉ làm lỗi đa dạng hơn một chút so với huấn luyện lại cùng phiên bản bằng seed khác. Trên LIDC, ghép 3 seed của một phiên bản cho CPM 0,77–0,82, gần bằng ghép cả 8 phiên bản (0,823).
- Ghép 8 phiên bản tăng CPM 0,05–0,06 và giảm tỷ lệ bỏ sót ung thư từ 28,2% xuống 26,6%. Đây chỉ là giải pháp một phần.
- Nốt bị bỏ sót chung thường nhỏ hơn các nốt khác (trung vị 7,6 so với 9,2 mm trên LIDC).
- Mô hình phân loại ác tính gần như không mất AUC khi tâm nốt lệch đến 4 mm.

**Ý nghĩa:** Thay bằng YOLO mới hơn không cứu được các nốt bị bỏ sót chung. Hệ thống phát hiện + phân loại nên báo cáo độ nhạy theo loại nốt.

**Tình trạng:**
- Bài có 4.998 từ và 6 tài liệu của chính IJCARS; mọi DOI đã được kiểm tra.
- Đã qua 3 vòng phản biện thử độc lập; vòng 3 kiểm lại toàn bộ số liệu và không thấy sai lệch. Các điểm sửa được bằng phân tích và lời văn đã được sửa.
- Mã nguồn và đề cương đã công khai trên GitHub.
- Hạn chế chính được nêu rõ trong bài: chưa so với bộ phát hiện ngoài họ YOLO, và độ nhạy trên NLST thấp.
