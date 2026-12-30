STATUS: DONE | TASK: D2 | FILES: Ch6_fragment.docx; HANDOFF_D2.md

## Đã làm
- Viết mục 5.5 (RQ1–RQ4, giá trị kết hợp, vì sao R5 chưa đủ, kết quả đáng chú ý, hạn chế) và Ch6 (6.1–6.5), 7 bảng.
- 6.3 ghi rõ là thiết kế đề xuất, dashboard chưa triển khai. Không sửa file khung.

## Số liệu / ví dụ dùng (nguồn)
- [TỪ FILE] family_override.csv: 44 cặp = 36 complement + 8 variant. Mọi cặp trong 47 luật toàn cục và 188 dòng priority đều là complement [ĐÃ CHẠY].
- [TỪ FILE] cross_sell_candidates.csv (C0): 47 luật toàn cục; bảng cặp ví dụ (22379/22381, 21790/21791, 21136/84879, 82494L/82486, 22423/22697, 22138/22139, 21212/21080, 22470/85123A).
- [TỪ FILE] HANDOFF_C0: 697 luật; 2.021 luật theo cụm, khác loại 225 (107/63/34/21); đặc trưng cụm khác loại 0/0/4/5; 811 luật, 100% lift>1, Spearman 0,907; df_mba_all 39.489 HĐ, 1.323 luật, chung 695, Jaccard 0,525, Spearman 0,993.
- [TỪ FILE] HANDOFF_C1 / backtest_results.csv, 01_backtest_by_cluster.csv: toàn bộ Hit@5, hiệu số và CI; 2.705 khách.
- [TỪ FILE] cross_sell_strategy_by_cluster.csv: hồ sơ cụm, tệp mục tiêu 769/791/578/552, sản phẩm ưa thích, mục tiêu/KPI. cross_sell_priority.csv: top 5 luật mỗi cụm.
- [ĐÃ CHẠY] customer_recommendations.csv: 29.245 dòng; 1.441 khách có gợi ý khác loại (223/357/365/496).
- [TỪ FILE] product_lookup.csv: tên sản phẩm. 07_cluster_specific_rules.csv: 21181→85123A, 21136↔84879 (C4).

## Sửa môi trường hoặc code
- File upload nằm ở /mnt/user-data/attachments/<phiên> với tiền tố ID; đã chép sang uploads bằng tên gốc. Không sửa code notebook.

## Cần người dùng làm gì tiếp
- Luật đặc trưng cụm chưa rà soát, KHÔNG đưa vào đề xuất: C3 cả 4 luật (22720→22138, 22111→21034, 22197→21034, 23245→22423), C4 cặp 21912↔21791.
- Đọc duyệt các đề xuất hình thức/kênh/thời điểm (định tính, [ĐỀ XUẤT]).

## Đầu vào cho task sau
- D1: mục 5.4 và 4.3.x trong khung còn số cũ, mâu thuẫn với 5.5: R1−R0 nay −0,07 (không còn "bằng chứng rõ nhất"); R2 0,4115; R5−R2 +0,07; R6 0,349; "62 luật" → 47 (4.3.4); câu R0/R1 khác đơn vị (4.3.2, mục "Bảy cách gợi ý") cần bỏ; độ phủ top 10 nay 769/791/578/552.
- E1: ghép Ch6_fragment.docx thay đoạn 5.5 và Chương 6 dàn ý; cập nhật field (F9) để đánh số mục/bảng. Bản render LibreOffice hiển thị sai số chương trong chú thích bảng, cần kiểm bằng Word.
