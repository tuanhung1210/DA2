STATUS: DONE | TASK: C2 | FILES: RESULTS_C2.zip; HANDOFF_C2.md

## Đã làm
- Chạy notebook 06 (ô 2–19) ở DA2_CUT=2010-06-01, DA2_FUT_END=2010-12-01, output riêng out_alt; k và bộ biến giữ nguyên. Không ô nào lỗi.
- Đổi hậu tố `_alt` cho mọi CSV trong Data/ và Tables/; hình trong Figures/ giữ nguyên tên.

## Số liệu / kết quả chính
[ĐÃ CHẠY] Quy mô cụm ở bản chụp (log ô 6): C1 322; C2 746; C3 517; C4 1098. Không có cụm rỗng.
[ĐÃ CHẠY] Khách được đánh giá: 1.928 (C1 312; C2 626; C3 376; C4 614) (01_backtest_by_cluster_alt.csv).
[ĐÃ CHẠY] Số luật trước mốc (log ô 6): toàn cục 766; C1 1209; C2 749; C3 9; C4 12. C3, C4 rất ít luật; không hạ ngưỡng.

### Bảng R0–R6, xếp luật theo confidence (cách chính) [ĐÃ CHẠY] 01_backtest_confidence_alt.csv
| Cách gợi ý | Hit@3 | Hit@5 | Hit@10 | Precision@5 | Hit@5 CI thấp | Hit@5 CI cao | Chênh Hit@5 so với R2 (điểm %) | CI thấp (điểm %) | CI cao (điểm %) | Chênh Hit@5 so với R0 (điểm %) | R0: CI thấp | R0: CI cao | % khách có gợi ý từ luật |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R0 Phổ biến toàn cục | 0.235 | 0.313 | 0.469 | 0.083 | 0.292 | 0.335 | -14.11 | -16.39 | -11.72 | 0.00 | 0.00 | 0.00 | 0.00 |
| R1 Phổ biến theo cụm | 0.246 | 0.336 | 0.476 | 0.089 | 0.315 | 0.357 | -11.83 | -14.21 | -9.39 | 2.28 | 0.78 | 3.63 | 0.00 |
| R2 Luật toàn cục | 0.364 | 0.454 | 0.572 | 0.147 | 0.434 | 0.476 | 0.00 | 0.00 | 0.00 | 14.11 | 11.72 | 16.39 | 92.17 |
| R3 Luật riêng từng cụm | 0.308 | 0.390 | 0.526 | 0.120 | 0.369 | 0.412 | -6.43 | -8.46 | -4.51 | 7.68 | 5.86 | 9.60 | 65.40 |
| R4 Luật toàn cục + luật cụm | 0.368 | 0.450 | 0.568 | 0.149 | 0.429 | 0.471 | -0.41 | -1.35 | 0.57 | 13.69 | 11.20 | 16.03 | 92.48 |
| R5 Luật toàn cục + dự phòng theo cụm | 0.368 | 0.460 | 0.580 | 0.148 | 0.440 | 0.481 | 0.52 | 0.10 | 0.99 | 14.63 | 12.19 | 16.91 | 92.17 |
| R6 Như R5, chỉ luật khác loại | 0.285 | 0.366 | 0.488 | 0.107 | 0.344 | 0.388 | -8.87 | -11.15 | -6.53 | 5.24 | 3.11 | 7.42 | 79.05 |

### Độ nhạy: xếp luật theo lift [ĐÃ CHẠY] 01_backtest_lift_alt.csv
| Cách gợi ý | Hit@5 | Chênh Hit@5 so với R2 (điểm %) |
|---|---|---|
| R0 Phổ biến toàn cục | 0.313 | -8.20 |
| R1 Phổ biến theo cụm | 0.336 | -5.91 |
| R2 Luật toàn cục | 0.395 | 0.00 |
| R3 Luật riêng từng cụm | 0.364 | -3.16 |
| R4 Luật toàn cục + luật cụm | 0.393 | -0.26 |
| R5 Luật toàn cục + dự phòng theo cụm | 0.400 | 0.52 |
| R6 Như R5, chỉ luật khác loại | 0.349 | -4.67 |

### Đọc kết quả (mốc phụ, confidence)
- R5 hơn R2 0,52 điểm % Hit@5 (CI95 0,10 đến 0,99): chênh rất nhỏ. R5 chỉ khác R2 ở phần dự phòng theo cụm, chưa đủ để nói phân cụm cải thiện nhiều.
- R4 so với R2: -0,41 (CI95 -1,35 đến 0,57), chưa thấy khác biệt. R3 kém R2 6,43 điểm %.
- R1 hơn R0 2,28 điểm % (CI95 0,78 đến 3,63).
- So với mốc chính: chưa so sánh (chưa có RESULTS_C1).

## Sửa môi trường hoặc code
- Không sửa code notebook hay script.
- File upload bị thêm tiền tố 8 ký tự nên setup.sh không nhận. Đã tạo symlink tên gốc ở /home/claude/uploads_named và chạy `DA2_UPLOADS=/home/claude/uploads_named bash setup.sh`.
- Data.zip không khớp mẫu DATA_*.zip: symlink thành DATA_C0.zip trong thư mục trên. Task sau nên đặt tên DATA_*.zip.

## Cần người dùng làm gì tiếp
- R6 ở mốc phụ: còn 192 cặp "khác dòng" chưa rà soát tay, đang dùng heuristic (log ô 7; danh sách: family_override_TEMPLATE_snapshot_alt.csv). Coi R6 là tạm thời.
- Các file strategy/priority/recommendations và hình CS2 ở out_alt do ô sau sinh ra, KHÔNG dùng (theo thẻ C2). Log "luật toàn cục 697" ở ô 11 là phần toàn kỳ, không phải mốc phụ.

## Đầu vào mà task sau cần từ task này
- RESULTS_C2.zip (Data/backtest_results_alt.csv, Tables/01_backtest_*_alt.csv, Figures/CS1_backtest.png).
