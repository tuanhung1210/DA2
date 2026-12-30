STATUS: DONE | TASK: A0 | FILES: df_mba_all.csv; df_clustering.csv; cleaning_log.csv; removed_price_errors.csv; removed_reversed_invoices.csv; customer_country.csv; notebooks_v2/*.ipynb; KIT_*.zip
## Đã làm (chat thiết kế, 12/12/2026)
- Đối chiếu file upload với chạy lại từ online_retail_II.xlsx bằng 02_Data_Cleaning_v2: df_clean, df_mba, product_lookup GIỐNG HỆT bản upload [ĐÃ CHẠY]. Bộ số hiện hành: 776.325 dòng, 36.579 hóa đơn, 5.849 khách, 4.618 mã.
- Giải thích lệch số Ch3 (776.606 / 36.604 / 5.852 / 4.623) với bản hiện hành: 25 hóa đơn = 13 hủy toàn bộ ≥500 GBP + 2 nhập sai giá (556444, 556446) + 10 hóa đơn chỉ chứa TEST001/TEST002/PADS/23444; mất 3 khách (12607, 14213, 14557, mỗi người 1 hóa đơn); mất 5 mã (23444, 23843, PADS, TEST001, TEST002) [ĐÃ CHẠY]. Ch3 trong báo cáo vẫn là số cũ.
- Vá notebook (bản v2, đã xóa output cũ, kiểm tra cú pháp): 02 thêm df_mba_all; 04/05/06 đọc DA2_CUT/DA2_FUT_END từ môi trường; 05/06 đọc family_override.csv (cờ same_family); 05 thêm ô xuất cặp cần rà soát + ô độ nhạy df_mba_all; 06 sửa pop_g (đếm khách) + assert đơn vị + xuất cặp snapshot.
- Dựng bộ công cụ: run_nb.py (chạy theo đoạn, lưu trạng thái), preflight.py, docx_peek.py, build_progress.py; kit zip theo task.
## Sửa môi trường / phát hiện quan trọng
- Sandbox: 1 CPU, 3 GB RAM, pandas 3.0.6: notebook 02 (đọc Excel ~110 s) và 05 ô 2–13 (76 s) + ô 28 (5 s) chạy được không sửa code. 04, 05 ô 14–27 và 06 CHƯA chạy thử trong sandbox.
- Lỗi của bộ chạy đã sửa: sau --load, hàm cũ (vd mine) giữ bản sao biến toàn cục; run_nb.py nay gắn lại hàm vào đúng không gian biến.
