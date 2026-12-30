STATUS: DONE | TASK: C1 | FILES: RESULTS_C1.zip;HANDOFF_C1.md

## Đã làm
- preflight OK; luật lấy từ RESULTS_C0.zip (2 file CSV lẻ gửi nhầm đã bỏ).
- Chạy đủ notebook 06 (mốc 2010-12-01): ô 0-7 103 s, ô 8-12 133 s, ô 13-19 177 s; "Các kiểm tra đều đạt" [ĐÃ CHẠY].
- Tính thêm R6−R5, R3−R6, R4−R2 kèm CI từ state s3 (cùng boot_idx, 1000 lần, seed 42), không sửa notebook.

## Số liệu / kết quả chính [ĐÃ CHẠY]
Nguồn: Data/backtest_results.csv. 2.705 khách được đánh giá. Output chỉ có Precision@5.

### Xếp hạng theo confidence (chính)
| Cách | Hit@3 | Hit@5 [CI95] | Hit@10 | Precision@5 | −R0 điểm % [CI95] | −R2 điểm % [CI95] | % khách có gợi ý từ luật |
|---|---|---|---|---|---|---|---|
| R0 Phổ biến toàn cục | 0.2425 | 0.3213 [0.3035; 0.3390] | 0.4462 | 0.0881 | +0.00 [+0.00; +0.00] | -9.02 [-11.05; -7.02] | 0.0 |
| R1 Phổ biến theo cụm | 0.2418 | 0.3205 [0.3009; 0.3379] | 0.4370 | 0.0864 | -0.07 [-1.29; +1.11] | -9.09 [-11.24; -7.06] | 0.0 |
| R2 Luật toàn cục | 0.3198 | 0.4115 [0.3930; 0.4299] | 0.5449 | 0.1272 | +9.02 [+7.02; +11.05] | +0.00 [+0.00; +0.00] | 93.6 |
| R3 Luật riêng từng cụm | 0.2957 | 0.3945 [0.3763; 0.4122] | 0.5157 | 0.1207 | +7.32 [+5.40; +9.21] | -1.70 [-3.14; -0.33] | 84.3 |
| R4 Luật toàn cục + luật cụm | 0.3135 | 0.4129 [0.3948; 0.4314] | 0.5427 | 0.1287 | +9.17 [+7.06; +11.16] | +0.15 [-0.74; +1.07] | 93.9 |
| R5 Luật toàn cục + dự phòng theo cụm | 0.3176 | 0.4122 [0.3945; 0.4307] | 0.5420 | 0.1272 | +9.09 [+6.95; +11.17] | +0.07 [-0.33; +0.52] | 93.6 |
| R6 Như R5, chỉ luật khác loại | 0.2521 | 0.3490 [0.3298; 0.3671] | 0.4773 | 0.0972 | +2.77 [+1.07; +4.47] | -6.25 [-8.35; -4.33] | 84.8 |

### Xếp hạng theo lift (độ nhạy)
| Cách | Hit@3 | Hit@5 [CI95] | Hit@10 | Precision@5 | −R0 điểm % [CI95] | −R2 điểm % [CI95] | % khách có gợi ý từ luật |
|---|---|---|---|---|---|---|---|
| R0 Phổ biến toàn cục | 0.2425 | 0.3213 [0.3035; 0.3390] | 0.4462 | 0.0881 | +0.00 [+0.00; +0.00] | -5.36 [-7.50; -3.14] | 0.0 |
| R1 Phổ biến theo cụm | 0.2418 | 0.3205 [0.3009; 0.3379] | 0.4370 | 0.0864 | -0.07 [-1.29; +1.11] | -5.43 [-7.69; -3.25] | 0.0 |
| R2 Luật toàn cục | 0.2706 | 0.3749 [0.3567; 0.3919] | 0.5287 | 0.1099 | +5.36 [+3.14; +7.50] | +0.00 [+0.00; +0.00] | 93.6 |
| R3 Luật riêng từng cụm | 0.2625 | 0.3553 [0.3353; 0.3730] | 0.4976 | 0.1049 | +3.40 [+1.44; +5.36] | -1.96 [-3.44; -0.52] | 84.3 |
| R4 Luật toàn cục + luật cụm | 0.2725 | 0.3697 [0.3530; 0.3871] | 0.5209 | 0.1102 | +4.84 [+2.70; +7.02] | -0.52 [-1.44; +0.33] | 93.9 |
| R5 Luật toàn cục + dự phòng theo cụm | 0.2684 | 0.3756 [0.3579; 0.3926] | 0.5257 | 0.1099 | +5.43 [+3.22; +7.50] | +0.07 [-0.33; +0.52] | 93.6 |
| R6 Như R5, chỉ luật khác loại | 0.2403 | 0.3449 [0.3272; 0.3627] | 0.4769 | 0.0943 | +2.37 [+0.67; +4.10] | -2.99 [-5.03; -0.81] | 84.8 |

### Hiệu số Hit@5 (điểm %, CI95)
| Hiệu | confidence | lift |
|---|---|---|
| R1−R0 | −0,07 [−1,29; +1,11] | −0,07 [−1,29; +1,11] |
| R5−R2 | +0,07 [−0,33; +0,52] | +0,07 [−0,33; +0,52] |
| R6−R5 (tính thêm) | −6,32 [−8,32; −4,55] | −3,07 [−5,07; −0,96] |
| R4−R2 | +0,15 [−0,74; +1,07] | −0,52 [−1,44; +0,33] |
| R3−R6 (tính thêm) | +4,55 [+2,44; +6,54] | +1,04 [−0,96; +3,07] |

- R2/R4 đổi chỗ khi xếp theo lift (confidence: R4 > R2; lift: R2 > R4); CI của hiệu chứa 0 ở cả hai.
- R3 và R6 không bằng nhau.

### Hit@5 theo cụm, confidence (Tables/CrossSell/01_backtest_by_cluster.csv)
| Cụm | n | R0 | R1 | R2 | R3 | R4 | R5 | R6 |
|---|---|---|---|---|---|---|---|---|
| C1 | 692 | 0.3483 | 0.3598 | 0.4928 | 0.4913 | 0.4971 | 0.4942 | 0.4234 |
| C2 | 870 | 0.3287 | 0.3264 | 0.4057 | 0.3943 | 0.4080 | 0.4057 | 0.3414 |
| C3 | 548 | 0.3047 | 0.3011 | 0.4033 | 0.3796 | 0.3996 | 0.4033 | 0.3230 |
| C4 | 595 | 0.2941 | 0.2840 | 0.3328 | 0.2958 | 0.3345 | 0.3345 | 0.2975 |

### Đầu ra khác
- Luật trước mốc: toàn cục 811; theo cụm C1 1.222, C2 984, C3 202, C4 23. Quy mô cụm bản chụp 723/1.183/830/1.501.
- cross_sell_priority.csv: 188 dòng; ứng viên khác loại 47 luật.
- customer_recommendations.csv: 29.245 dòng, 5.849 khách: cùng loại 20.777; phổ biến theo cụm 6.789; khác loại 1.679.
- Bảng ghi đè: 44 cặp. family_override_TEMPLATE_snapshot.csv: 114 cặp khác dòng trước mốc CHƯA duyệt (dùng heuristic, ảnh hưởng tới R6 và cờ khác loại trong backtest).

## Sửa môi trường hoặc code
- Không sửa code. Tên upload có tiền tố ID nên phải đổi về tên gốc; Data.zip phải giải nén tay (setup.sh chỉ nhận DATA_*.zip).
- run_nb.py đặt DA2_TAB/DA2_FIG phẳng; đã chuyển bảng, hình vào Tables/CrossSell và Figures/CrossSell đúng như thẻ.
- Ô markdown nhận xét trong notebook còn số của bản chạy cũ (ví dụ R6 = 0,356; kết quả mới 0,349): KHÔNG trích từ đó.

## Cần người dùng làm gì tiếp
- Kiểm chữ đề xuất trong cross_sell_strategy_by_cluster.csv (viết sẵn trong notebook, là [ĐỀ XUẤT], chưa A/B test).

## Đầu vào mà task sau cần
- RESULTS_C1.zip (D1: backtest_results.csv; D2: cross_sell_priority.csv, customer_recommendations.csv) và HANDOFF_C1.md. D2 cần thêm cross_sell_candidates.csv từ RESULTS_C0.zip.
