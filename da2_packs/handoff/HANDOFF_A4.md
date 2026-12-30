STATUS: DONE | TASK: A4 | FILES: Ch2_fragment.docx ; References_fragment.docx

## Đã làm
- Viết phần bổ sung Chương 2 (lift_lcb, Ward, GMM, HDBSCAN, Hopkins, DB, CH, ARI, Kruskal–Wallis/ε²/η², Hit@k, Precision@k, bootstrap) và 14 tài liệu [4]–[17]. Silhouette đã có sẵn, không viết lại.

## Vị trí chèn (E1) — số mục để Word tự đánh (xem riêng fragment sẽ lệch số)
- "Cận dưới khoảng tin cậy của Lift" (H4): sau 2.2.2.3 Lift.
- Ward, GMM, HDBSCAN, Hopkins (H3): sau 2.3.3 K-Means, trước "Các đặc trưng dùng để phân cụm".
- DB, CH, ARI, Kruskal–Wallis (bullet đậm, numId 17): trong 2.3.5, sau khối Silhouette, trước "Cluster Profiling". Kiểm tra chữ cái đầu mục sau khi ghép.
- "Phương pháp đánh giá gợi ý sản phẩm" (H2): sau 2.4, trước "Công nghệ sử dụng".
- References: nối sau [3]. Xóa nhãn [CẦN KIỂM CHỨNG] sau khi sinh viên đối chiếu.
- Thêm trích dẫn vào đoạn có sẵn: K-Means [4]; FP-Growth [9]; Silhouette [10]; RFM (2.3.4) [17].
- Ch4 (~trang đánh giá xu hướng phân cụm) và Ch5: bỏ "xu hướng phân cụm rất mạnh".

## Số liệu / công thức
- lift_lcb, SE, hệ số 1,96: [TỪ FILE] báo cáo mục 4.2.4; suy lại bằng phương pháp delta thấy khớp. Chưa đối chiếu 05_MBA_v2.ipynb (không có trong KIT_A4).
- ε² = H/(N−1): [ĐÃ CHẠY] tính lại khớp 4 dòng Bảng 4-11 (20237440_Bao_cao_tien_do_DA2.docx, N=5.849); (H−k+1)/(N−k) cũng chỉ lệch ở ItemsPerInvoice (0,105 so với 0,106).
- η² = SS_B/SS_T: theo diễn đạt "tỷ lệ phương sai" trong báo cáo, không dùng η² tính từ H. [CẦN XÁC MINH] với notebook 04.
- Hopkins (không lấy lũy thừa khoảng cách), Precision@k (mẫu số k): [CẦN XÁC MINH] với notebook 04/06.

## Nguồn tham khảo
- Đã thấy qua web_search (tên/năm/nơi xuất bản): [5] unpaywall/eprints UCM; [7] link.springer.com; [8] unpaywall, yadda; [9] courses.cs.duke.edu; [10] MaRDI; [11] wcd.copernicus.org; [12] aiche.org; [13] danh mục trong bài Campello (Springer); [14] webspace.ship.edu (JSTOR).
- Chưa tra: [4], [6], [15], [16], [17].

## Sửa môi trường hoặc code
- Không. (pandoc tạo công thức; build.py sắp lại thứ tự phần tử OMML.)
