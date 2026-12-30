STATUS: DONE | TASK: A2 | FILES: RESULTS_A2.zip; Data/alt_cut_validity.csv; Data/alt_cut_eta2.csv; HANDOFF_A2.md

## Đã làm (≤ 8 dòng)
- Chạy ô 2-4 và 26 của 04_Phan_cum_khach_hang_v2.ipynb ở 3 mốc: chính (2010-12-01 → 2011-12-01), phụ 6 tháng (2010-06-01 → 2010-12-01), phụ 12 tháng (2010-06-01 → 2011-06-01).
- Giữ k=4, R/F/M log1p + StandardScaler, K-Means n_init=50, seed 42; không chọn lại k. K-Means fit lại trên bản chụp từng mốc; cụm đánh số theo Monetary trung vị giảm dần.
- alt_cut_validity.csv = bản phụ 6 tháng. alt_cut_eta2.csv có 2 dòng: 6 tháng (chính của phần phụ) và 12 tháng (CHỒNG giai đoạn kết quả mốc chính).

## Số liệu / kết quả chính (mốc chính: [ĐÃ CHẠY] lại trên df_clean.csv hiện hành; mốc phụ: [ĐÃ CHẠY], alt_cut_validity.csv, alt_cut_eta2.csv)
| Cụm | n chính | n phụ 6T | retained_pct chính | retained_pct phụ 6T | pct_future_revenue chính | pct_future_revenue phụ 6T |
|---|---|---|---|---|---|---|
| C1 | 723 | 322 | 95,7 | 96,9 | 66,7 | 53,4 |
| C2 | 1.183 | 746 | 73,5 | 83,9 | 20,3 | 26,3 |
| C3 | 830 | 517 | 66,0 | 72,7 | 7,6 | 9,2 |
| C4 | 1.501 | 1.098 | 39,6 | 55,9 | 5,3 | 11,1 |

- η² (log doanh thu tương lai): chính 0,282 (n=4.237); phụ 6T 0,206 (n=2.683); phụ 12T 0,215 (n=2.683).
- Phụ 12T [ĐÃ CHẠY]: retained_pct C1..C4 = 97,8 / 88,9 / 80,3 / 64,4; pct_future_revenue = 54,4 / 26,6 / 8,7 / 10,3.

## Nhận định
- Cùng chiều: thứ tự tỷ lệ mua lại C1 > C2 > C3 > C4 giữ nguyên ở cả hai mốc phụ; doanh thu tương lai trung bình mỗi khách cũng giữ thứ tự này; C1 vẫn chiếm phần doanh thu lớn nhất.
- Khác chiều: tỷ trọng doanh thu tương lai của C4 cao hơn C3 ở mốc phụ (11,1% so với 9,2%) do C4 đông khách hơn khoảng 2,1 lần; mức tập trung ở C1 thấp hơn mốc chính.
- η² mốc phụ thấp hơn; lịch sử ngắn hơn (6 tháng so với 12 tháng) nên chỉ so thứ hạng và hướng, không so số tuyệt đối.
- Cỡ mẫu: cụm nhỏ nhất là C1 mốc phụ (322 khách), không có cụm quá nhỏ.
- Giới hạn: đây là kiểm tra độ bền theo thời gian trên cùng tập dữ liệu, không phải kiểm định độc lập; không chứng minh k=4 là tối ưu.

## Sửa môi trường hoặc code
- Không sửa file notebook. Khi chạy dùng --sub ở ô 26: (1) FEATURES → FEATURE_SETS[FEATURE_SET] (vì bỏ ô 17); (2) thay assert đơn điệu bằng print (cả 3 mốc đều True).
- setup.sh chỉ giải nén zip dữ liệu tên DATA_*.zip: Data.zip được đổi thành DATA_A2.zip. Ở phiên này file tải lên nằm trong /mnt/user-data/attachments/, đã chép sang uploads.
- Hình/bảng phụ của ô 26 (tên trùng mốc chính) không đưa vào RESULTS_A2.zip.

## Việc còn dở
- Không.

## Cần người dùng làm gì tiếp
- Kiểm cách diễn giải điểm C4 > C3 về tỷ trọng doanh thu trước khi đưa vào báo cáo.

## Đầu vào mà task sau cần từ task này
- RESULTS_A2.zip và HANDOFF_A2.md.
