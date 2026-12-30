# Câu hỏi chuẩn bị bảo vệ

## Câu thầy đã hỏi

**1. η² và ε² đo gì? Vì sao ε² của R, F, M không phải bằng chứng độc lập?**
η² là tỷ lệ phương sai của một biến được giải thích bởi nhãn cụm (ở đây: log doanh thu tương lai, η² = 0,282). ε² là cỡ hiệu ứng đi kèm kiểm định Kruskal–Wallis, dựa trên thứ hạng. R, F, M có ε² ≥ 0,72, nhưng cụm được tạo từ chính ba biến này nên khác biệt là hệ quả tất yếu. Bằng chứng đáng tin hơn là biến không dùng để phân cụm và hành vi 12 tháng sau mốc.

**2. Vì sao R5 chưa đủ để nói phân cụm cải thiện gợi ý?**
R5 chỉ khác R2 ở phần dự phòng; 93,6% khách đã có gợi ý từ luật toàn cục. Ở mốc chính, R5 − R2 = +0,07 điểm (KTC −0,33 đến 0,52), tức không phân biệt được với 0. Ở mốc phụ là +0,52 điểm (KTC 0,10 đến 0,99): dương nhưng nhỏ và không lặp lại ở mốc chính. Ở mốc chính, R1 cũng không hơn R0 (−0,07 điểm).

**3. Luật theo cụm không tốt hơn luật toàn cục, vậy kết hợp mang lại gì?**
Kết hợp giúp trả lời gợi ý cho ai, ưu tiên gì và tiếp cận thế nào: tệp khách mục tiêu, ái lực sản phẩm, chỉ số cơ hội và chiến lược riêng từng cụm. MBA theo cụm còn cho thấy luật đặc trưng vượt mức ngẫu nhiên ở C2, C3, C4. Đây là giá trị mô tả và lập kế hoạch; backtest không cho thấy tăng độ chính xác, hiệu quả kinh doanh cần A/B test.

## Câu có thể hỏi thêm

**4. Hopkins 0,948 có chứng minh dữ liệu có cụm không?**
Không. Hopkins chỉ cho thấy dữ liệu khác phân bố đều; một phân bố một đỉnh, mật độ không đều cũng cho giá trị cao. HDBSCAN chỉ tìm được 2–4 lõi mật độ và nhiều điểm nhiễu; đồng thuận với Ward ở mức trung bình (ARI 0,506). Vì vậy các cụm là phân đoạn kinh doanh trên phân phối liên tục.

**5. Vì sao chọn k = 4?**
Tại k = 4: Silhouette 0,366 (cực đại cục bộ sau k = 2), Davies–Bouldin 0,938 (tốt hơn k = 3 và 5), ARI giữa các seed 0,974. η² = 0,282, lên đến k = 8 cũng chỉ 0,321. k = 2 quá thô cho bán chéo. Không có k tối ưu duy nhất; hạn chế là việc chọn có dùng dữ liệu sau mốc.

**6. Vì sao luật riêng từng cụm (R3) kém hơn luật toàn cục?**
R3 đạt 0,394 so với 0,411. Một giải thích hợp lý (chưa kiểm định riêng) là chia dữ liệu làm mỗi cụm còn ít hóa đơn: trước mốc, C4 chỉ có 23 luật, C1 có 1.222. Chỉ 84,3% khách nhận gợi ý từ luật, so với 93,6% ở R2.

**7. Luật kết hợp có chứng minh bán chéo làm tăng doanh thu không?**
Không. Luật chỉ cho thấy đồng xuất hiện; backtest đo khả năng đoán sản phẩm khách sẽ mua khi chưa có can thiệp. Giá, mùa vụ, khuyến mãi có thể cùng tác động. Muốn kết luận cần A/B test với nhóm đối chứng, đo chuyển đổi, giá trị đơn và lợi nhuận.

**8. Phân tích df_mba_all cho thấy gì?**
Thêm hóa đơn thiếu mã khách, số hóa đơn tăng từ 36.579 lên 39.489, số luật từ 697 lên 1.323; 695 luật chung, Jaccard 0,525, Spearman của lift trên luật chung 0,993. Luật cũ gần như được giữ và thứ hạng lift ổn định, nhưng xuất hiện thêm 628 luật.
