STATUS: DONE | TASK: C0 | FILES: RESULTS_C0.zip; HANDOFF_C0.md; C0_cap_cheo_cum_chua_ra_soat.csv

## Đã làm
- Chạy toàn bộ 05_MBA_v2.ipynb (ô 2-28) với family_override.csv (44 cặp), dữ liệu đủ (không DA2_LIGHT).
- df_clean, df_mba, df_cluster_labels, product_lookup lấy từ Data.zip (người dùng cho phép).

## Số liệu / kết quả chính
- [ĐÃ CHẠY] (ô 9) "Bảng ghi đè same_family: 44 cặp". (ô 12) Luật toàn cục 697 = đúng kỳ vọng; lift_lcb>1: 697.
- [ĐÃ CHẠY] (mba_rules_global/by_cluster.csv; "trước" = cùng heuristic, bỏ override):
| Phạm vi | Tổng luật | Khác loại trước | Khác loại sau |
|---|---|---|---|
| Toàn cục | 697 | 62 | 47 |
| Theo cụm (tổng) | 2021 | 255 | 225 |
| C1 | 1189 | 124 | 107 |
| C2 | 430 | 70 | 63 |
| C3 | 294 | 36 | 34 |
| C4 | 108 | 25 | 21 |
- Override không đổi tập luật (tổng trước = sau), chỉ đổi cờ; không có luật nào đổi từ cùng loại sang khác loại.
- [ĐÃ CHẠY] Luật khác loại đặc trưng cụm: C1 0, C2 0, C3 4, C4 5 (07_cluster_specific_rules / mba_rules_by_cluster).
- [ĐÃ CHẠY] cross_sell_candidates.csv: 271 dòng (toàn cục 47, C1 106, C2 63, C3 34, C4 21).
- [ĐÃ CHẠY] Ổn định theo thời gian (05_temporal_validation.csv): 811 luật; 100% lift GĐ2>1; Spearman 0,907.
- [ĐÃ CHẠY] Kiểm tra số đếm luật khớp trực tiếp với giao dịch: đạt.

### 04_global_top100 - top 10 theo thứ tự file (cả 10 đều same_family=True) [ĐÃ CHẠY]
| # | Luật | n_AB | conf | lift |
|---|---|---|---|---|
| 1 | 22746 POPPY'S PLAYHOUSE LIVINGROOM  ->  22745 POPPY'S PLAYHOUSE BEDROOM | 382 | 0.830 | 54.63 |
| 2 | 22745 POPPY'S PLAYHOUSE BEDROOM  ->  22746 POPPY'S PLAYHOUSE LIVINGROOM | 382 | 0.687 | 54.63 |
| 3 | 22748 POPPY'S PLAYHOUSE KITCHEN  ->  22746 POPPY'S PLAYHOUSE LIVINGROOM | 408 | 0.662 | 52.67 |
| 4 | 22746 POPPY'S PLAYHOUSE LIVINGROOM  ->  22748 POPPY'S PLAYHOUSE KITCHEN | 408 | 0.887 | 52.67 |
| 5 | 22745 POPPY'S PLAYHOUSE BEDROOM  ->  22748 POPPY'S PLAYHOUSE KITCHEN | 472 | 0.849 | 50.41 |
| 6 | 22748 POPPY'S PLAYHOUSE KITCHEN  ->  22745 POPPY'S PLAYHOUSE BEDROOM | 472 | 0.766 | 50.41 |
| 7 | 21240 BLUE  SPOTTY CUP  ->  21239 PINK  SPOTTY CUP | 388 | 0.683 | 45.35 |
| 8 | 21239 PINK  SPOTTY CUP  ->  21240 BLUE  SPOTTY CUP | 388 | 0.704 | 45.35 |
| 9 | 21899 KEY FOB , GARAGE DESIGN  ->  21900 KEY FOB , SHED | 409 | 0.782 | 43.74 |
| 10 | 21900 KEY FOB , SHED  ->  21899 KEY FOB , GARAGE DESIGN | 409 | 0.625 | 43.74 |

### Độ nhạy df_mba_all (08_sensitivity_df_mba_all.csv) [ĐÃ CHẠY]
- Hóa đơn 36.579 -> 39.489; luật 697 -> 1.323; chung 695; chỉ bản có ID 2; chỉ bản gồm vãng lai 628.
- Jaccard tập luật 0,525; Spearman lift trên luật chung 0,993.

## Thời gian mỗi đoạn (gồm nạp/lưu state) [ĐÃ CHẠY]
- ô 2-9: 68 s (s1) | ô 12-19: 68 s (s2) | ô 21: 90 s (s3) | ô 24-28: 112 s (s4). Tổng khoảng 340 s.

## Sửa môi trường hoặc code
- Không sửa code. Sau khi chạy, chuyển file từ out/Tables, out/Figures vào Tables/MBA, Figures/MBA (run_nb.py ghi phẳng do đặt DA2_TAB/DA2_FIG).

## Cần người dùng làm gì tiếp
- QUAN TRỌNG: override chỉ phủ hết cặp của 47 luật khác loại TOÀN CỤC. Theo cụm còn 82 cặp chưa rà soát (nằm trong 118/225 luật khác loại) đang theo heuristic; có cặp giống biến thể cùng dòng (vd SET OF 3 WOODEN ... DECORATION 23263-23266).
- Trước khi dùng gợi ý theo cụm cho báo cáo: điền cột label trong C0_cap_cheo_cum_chua_ra_soat.csv, nối (code_a, code_b, label) vào family_override.csv, chạy lại C0.

## Đầu vào mà task sau cần
- RESULTS_C0.zip (Data/, Tables/MBA/, Figures/MBA/).
