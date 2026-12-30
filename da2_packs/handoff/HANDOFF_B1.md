STATUS: DONE | TASK: B1 | FILES: family_override.csv; family_override_REVIEW.csv
## LƯU Ý QUAN TRỌNG: `family_override.csv` là ĐỀ XUẤT CHƯA DUYỆT
Người dùng cần mở family_override_REVIEW.csv, sửa cột label ở các dòng không đồng ý (ưu tiên các dòng confidence = thấp, nằm đầu file), rồi chép lại ba cột code_a, code_b, label vào family_override.csv trước khi chạy C0. label ∈ {variant, complement, noise}.
## Thống kê đề xuất (44 cặp) [ĐỀ XUẤT]
- complement 36, variant 8, noise 0. Độ tin cậy: cao 8, vừa 22, thấp 14.
- 14 dòng thấp gồm: (a) 11 cặp "túi cỡ khác nhau" (LUNCH BAG ↔ JUMBO BAG/JUMBO STORAGE BAG): có thể là thay thế hơn bổ trợ → cân nhắc đổi sang variant; (b) 3 cặp 85123A ↔ biển kim loại/đồ trang trí: lift có thể chịu ảnh hưởng của việc 85123A là mã bán chạy nhất.
- Cặp 85123A (WHITE HANGING HEART T-LIGHT HOLDER) xuất hiện trong nhiều dòng; xem xét cùng nhau.
## Cho task tiếp theo: C0 cần family_override.csv ĐÃ DUYỆT.
