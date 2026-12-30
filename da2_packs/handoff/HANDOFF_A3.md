STATUS: DONE | TASK: A3 | FILES: Ch3_fragment.docx; Ch3_bang_nguon.txt

## Đã làm
- Viết lại mục 3.2–3.4 (đủ 7 ý) thành fragment riêng; không sửa báo cáo chính; không chạy notebook.

## Số liệu chính
- [TỪ FILE cleaning_log.csv] 1.067.371 → 776.325 dòng. [TỪ FILE CORE.md] 36.579 HĐ, 5.849 KH, 4.618 mã; df_mba 765.827; df_mba_all 991.854 / 39.489; chồng lấn 1.088 HĐ.
- [ĐÃ CHẠY df_clustering.csv] thống kê mô tả, tương quan, IQR, ReturnValue 452.713,68 (2,70% Monetary). ReturnRate = min(ReturnValue/Monetary, 1); 3 KH bị chặn.
- [ĐÃ CHẠY removed_reversed_invoices.csv] 13/130 HĐ ≥ 500 GBP: 173 dòng, 259.053,72/268.956,74 GBP (96,3%).
- [TỪ FILE báo cáo cũ] 34.335 dòng trùng trên dữ liệu ghép.

## Sửa môi trường hoặc code
- Không.

## Cần người dùng làm / kiểm
- [CẦN XÁC MINH] Thẻ A3 ghi "556444 giá 649,50 sửa thành 4,95", nhưng cleaning_log/removed_price_errors cho thấy dòng bị LOẠI, trung vị 5,95; không file nào có 4,95. Bản thảo viết theo CSV.
- Chạy lại notebook 03 trên dữ liệu v2: EDA cũ khác bộ mới (vd. 776.606 dòng; Monetary TB 2.916,75 so với 2.866,94). Số theo năm, quốc gia, giỏ hàng, top sản phẩm chưa chạy lại nên không đưa vào.
- Điền 3 chỗ tô vàng (hình EDA, danh sách đầy đủ mã không phải sản phẩm). Chưa có số giá trị thiếu trên dữ liệu gốc (chỉ có trong ảnh cũ).
- Mục 3.3.7 (đối chiếu bản cũ): cân nhắc bỏ ở bản nộp cuối.

## Đầu vào cho task sau (ghép báo cáo / Ch5)
- Ghép Ch3_fragment.docx thay mục 3.2–3.4; đánh lại số Bảng 3-x, số hình và danh mục.
- Bảng 5-5 "Hàng trả / Monetary": cần xác định cách gộp theo cụm (tỷ số tổng hay trung bình ReturnRate) và ghi rõ trong chú thích.
