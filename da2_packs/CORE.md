# CORE — Đồ án 2 (đọc file này + thẻ nhiệm vụ của bạn, KHÔNG đọc gì khác trừ khi thẻ chỉ định)

## Dự án
- Sinh viên Đoàn Tuấn Hùng (MSSV 20237440), ngành Hệ thống thông tin quản lý, ĐH Bách khoa Hà Nội, GVHD ThS. Lê Quang Hòa.
- Đề tài (đã chốt): "Kết hợp phân tích giỏ hàng và phân cụm khách hàng nhằm khám phá hành vi mua sắm và đề xuất chiến lược bán chéo sản phẩm trong lĩnh vực bán lẻ trực tuyến". Dữ liệu: UCI Online Retail II (2 sheet, 1.067.371 dòng gốc).
- Logic: phân cụm KH = "ai mua thế nào"; MBA = "sản phẩm nào đi cùng nhau"; kết hợp để đề xuất bán chéo theo cụm.
- Hiện tại đang sửa báo cáo tiến độ 2 theo nhận xét của thầy (10/12/2026). Báo cáo: `20237440_Bao_cao_tien_do_DA2.docx`.

## Quy tắc (áp dụng cho mọi task)
1. Không bịa số liệu, kết quả chạy, nguồn, DOI, số trang. Chưa chạy thì ghi "chưa chạy". Gắn nhãn [ĐÃ CHẠY] / [TỪ FILE] / [ĐỀ XUẤT] / [CẦN XÁC MINH].
2. Không overclaim: luật kết hợp ≠ nhân quả; chưa A/B test thì chỉ nói "đề xuất dựa trên dữ liệu quan sát", không nói "tăng doanh thu".
3. Không đổi cách trình bày output của notebook (tên file, tên cột, thứ tự cột, tên bảng/hình). Chỉ sửa code tối thiểu khi lỗi môi trường và ghi vào handoff.
4. Văn bản báo cáo: tiếng Việt, trang trọng; thuật ngữ chuyên ngành giữ tiếng Anh kèm giải thích ngắn; không câu ghi chú nháp ("cần xác nhận"...). Số liệu chỉ lấy từ file/bảng có bằng chứng.
5. Seed cố định 42. Công nghệ: Python, pandas, NumPy, scikit-learn, mlxtend, Matplotlib/Seaborn, Power BI Desktop. Không thêm công nghệ khác.

## Dữ liệu đã xác minh (bản làm sạch hiện hành, notebook 02 v2)
- df_clean: 776.325 dòng × 9 cột; 36.579 hóa đơn; 5.849 khách; 4.618 StockCode; 41 quốc gia (xem `cleaning_log.csv` cho từng bước). Sales = Quantity × Price (GBP).
- So với bản cũ trong Chương 3 (776.606 / 36.604 / 5.852 / 4.623): bản mới loại thêm 2 dòng nhập sai giá (556444, 556446), 13 hóa đơn bị hủy toàn bộ trị giá ≥ 500 GBP (gồm 541431, 581483), và 4 mã không phải sản phẩm (TEST001, TEST002, PADS, 23444) làm mất thêm 10 hóa đơn; mất 3 khách (12607, 14213, 14557, mỗi người 1 hóa đơn). Chương 3 trong báo cáo CHƯA cập nhật (vẫn là số cũ).
- Chồng lấn 2 sheet: 1.088 hóa đơn (01–09/12/2010, 22.523 dòng) có ở cả hai sheet, đã loại phần trùng.
- Monetary = doanh thu GỘP (chưa trừ hàng trả). `ReturnValue` = tổng |Quantity×Price| của các dòng hóa đơn hủy của khách (trừ các cặp khách–sản phẩm thuộc đơn mua đã loại); chỉ dùng để mô tả, không dùng để phân cụm.
- df_mba: 765.827 dòng (Invoice, StockCode), 36.579 hóa đơn. df_mba_all: 991.854 dòng, 39.489 hóa đơn (thêm 2.910 hóa đơn của khách thiếu Customer ID; chỉ dùng cho phân tích độ nhạy).
- df_clustering: 5.849 × 10 (Recency, Frequency, Monetary, TotalQuantity, UniqueProducts, AvgBasketValue, + ReturnValue/NetMonetary...). Ngày tham chiếu 2011-12-10.

## Kết quả hiện có (bản chạy trước, mốc 01/12/2010) [TỪ FILE]
- 4 cụm (K-Means, k=4, R/F/M log1p + StandardScaler): C1 Trung thành giá trị cao 1.110 KH; C2 Có nguy cơ rời bỏ 1.470; C3 Đang hoạt động giá trị trung bình-thấp 1.217; C4 Ngủ đông/mua ít 2.052.
- Kiểm chứng tương lai (12 tháng sau 01/12/2010, trong snapshot): tỷ lệ mua lại C1–C4 = 95,7% / 73,5% / 66,0% / 39,6%; C1 chiếm 66,7% doanh thu tương lai.
- MBA toàn cục (FP-Growth): 697 luật, trong đó 62 luật "khác loại" (cờ same_family=False, tính bằng heuristic có sai sót — ví dụ BAKING SET → BAKING SET lọt qua). MBA theo cụm: 2.021 luật.
- Backtest gợi ý R0–R6 (chi tiết trong notebook 06): R0 phổ biến toàn cục; R1 phổ biến theo cụm; R2 luật toàn cục; R3 luật theo cụm; R4 luật toàn cục + cụm; R5 luật toàn cục + dự phòng phổ biến theo cụm; R6 như R5 nhưng chỉ luật khác loại. SỐ CŨ SẼ ĐỔI sau khi sửa (không trích số backtest cũ vào văn bản).

## Quyết định đã chốt (10–12/12/2026)
- Đơn vị "độ phổ biến" cho R0, R1 và dự phòng của R2–R6 = SỐ KHÁCH phân biệt đã mua sản phẩm (trước đây R0 đếm hóa đơn, R1 đếm khách → sai lệch đơn vị, đã vá trong notebook 06 v2).
- Giữ k=4, bộ biến R/F/M (log1p, StandardScaler), K-Means, seed 42 (chọn ở mốc 01/12/2010; KHÔNG chọn lại ở mốc phụ).
- Mốc kiểm tra độ bền phụ: DA2_CUT=2010-06-01, DA2_FUT_END=2010-12-01 (horizon 6 tháng, không chồng giai đoạn kết quả). Có thể thêm bản horizon 12 tháng (FUT_END=2011-06-01) như phụ.
- Có tạo df_mba_all (phân tích độ nhạy, không thay luật chính). Monetary giữ là doanh thu gộp.
- Cờ "cùng dòng / khác dòng" của cặp sản phẩm: bảng ghi đè `family_override.csv` (cột code_a, code_b, label ∈ {variant, complement, noise}; variant và noise = loại khỏi gợi ý bán chéo; complement = giữ). Cặp không có trong bảng dùng heuristic.

## Nhận xét của thầy cần xử lý (rút gọn; bản đầy đủ: `NhanXet_BCTienDo2_DA2_20237440.docx`, đọc chỉ khi thẻ chỉ định)
Thiếu: Lời cảm ơn, Tóm tắt, mục 5.5, Ch6, Ch7, Phụ lục, trang đề tài còn hướng dẫn biểu mẫu. Sai: trang 74 "hai" → "ba" luật C4 (Bảng 5-18); trang 76 kết luận thứ tự không đổi khi xếp theo lift là sai; lệch số Ch3/Ch4; "Hàng trả/Monetary" (Bảng 5-5) chưa định nghĩa. Cấu trúc: Ch4 chỉ phương pháp, Ch5 chỉ kết quả (giảm ~20 trang); sửa tham chiếu mục "5.2.x→5.1.x", "5.5.x→5.4.x"; số hình lệch danh mục. Phương pháp: Hopkins 0,948 không chứng minh có cụm (bỏ "xu hướng rất mạnh"); chọn k bằng dữ liệu sau 01/12/2010 rồi kiểm chứng trên chính giai đoạn đó (hạn chế); R0/R1 lệch đơn vị; rà soát thủ công 62 luật khác loại trước khi viết Ch6; thêm luật toàn cục gồm hóa đơn thiếu ID. Lý thuyết/tham khảo: thiếu Ward, GMM, HDBSCAN, Hopkins, ARI, Davies–Bouldin, Calinski–Harabasz, Kruskal–Wallis, Hit@k, bootstrap; mới 3 tài liệu (cần FP-Growth, Silhouette, HDBSCAN, ARI, cận dưới lift). Trình bày: ảnh chụp code ở Ch3 → bảng; bảng bị bóp cột (4-7, 5-3, 5-23); bỏ câu ghi chú nháp; sửa chính tả (transcation, cơ hồi, thông quacacs, donhf, laoij, háo đơn, gí trị, ởvbangr; "mỏ luật"→"khai phá luật"). Câu hỏi bảo vệ: (1) η², ε² đo gì, vì sao ε² của R,F,M không độc lập; (2) vì sao R5 chưa đủ nói phân cụm cải thiện gợi ý; (3) luật riêng cụm không hơn luật toàn cục thì kết hợp mang lại gì.

## Môi trường chạy (đã thử)
- Sandbox: 1 CPU, ~3 GB RAM, pandas 3.x. Mỗi lệnh bash chết sau 300 s, tiến trình nền bị kill → luôn chạy notebook bằng `python3 /home/claude/work/run_nb.py NB.ipynb --cells A-B --save s1` rồi `--load s1 --cells B+1-C --save s2` (dùng `--list` xem ô). Trạng thái lưu ở /home/claude/work/state/.
- Biến môi trường notebook đọc: DA2_DATA, DA2_OUT, DA2_FIG, DA2_TAB, DA2_CUT, DA2_FUT_END, DA2_LIGHT=1 (chỉ dùng nếu hết RAM; ghi vào handoff vì làm đổi bảng lưới tham số). run_nb.py đặt mặc định: dữ liệu vào /home/claude/work, ra /home/claude/work/out/{Data,Figures,Tables}.
- Đọc báo cáo theo mục: `python3 /home/claude/work/docx_peek.py FILE.docx --toc | --sec "tên hoặc số mục" | --grep "regex"` (số mục do công cụ tự tính, có thể lệch số trong Word).
- Excel gốc đọc ~110 s (nếu task cần).

## Handoff (bắt buộc)
- Viết `HANDOFF_<ID>.md` ngay sau bước đầu tiên (STATUS: PARTIAL) rồi cập nhật dần; xong thì STATUS: DONE. Mẫu: `HANDOFF_TEMPLATE.md`. Đóng gói kết quả cho task sau: `RESULTS_<ID>.zip` (xem thẻ). Sau mỗi bước lớn: lưu vào /mnt/user-data/outputs và gọi present_files.
