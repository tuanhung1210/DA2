STATUS: DONE | TASK: A1 | FILES: RESULTS_A1.zip (Data/family_override_TEMPLATE.csv, Data/mba_rules_global_all.csv, Tables/08_sensitivity_df_mba_all.csv)
## Đã làm (chạy trong chat thiết kế; KHÔNG cần chạy lại A1)
- Chạy 05_MBA_v2 ô 2–13 và ô 28 trên dữ liệu thật [ĐÃ CHẠY]. Luật toàn cục: 697 luật, KHỚP tập luật (A,B) của mba_rules_global.csv cũ; số luật cờ same_family=False = 62 [ĐÃ CHẠY].
- 62 luật khác loại gộp hai chiều thành 44 cặp sản phẩm không thứ tự → family_override_TEMPLATE.csv [ĐÃ CHẠY]. Ví dụ cặp BAKING SET 9 PIECE RETROSPOT ↔ BAKING SET SPACEBOY DESIGN có trong 44 cặp (heuristic bỏ sót).
## Số liệu: độ nhạy df_mba_all [ĐÃ CHẠY, 08_sensitivity_df_mba_all.csv]
- Hóa đơn: 36.579 (khách có ID) → 39.489 (gồm khách vãng lai). Luật: 697 → 1.323; luật chung 695; chỉ có ở bản có ID: 2; chỉ có ở bản gồm vãng lai: 628; Jaccard tập luật 0,525; Spearman của lift trên luật chung 0,993. Chưa phân tích nguyên nhân tăng số luật (chưa chạy).
## Thời gian: ô 2–13 mất 76 s; ô 28 mất 5 s (1 CPU). Không gặp hết RAM, không dùng DA2_LIGHT.
## Đầu vào mà task sau cần từ task này: family_override_TEMPLATE.csv (đã dùng cho B1).
