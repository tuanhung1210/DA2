# GÓI LÀM VIỆC ĐA TÀI KHOẢN — ĐỒ ÁN 2

## Cách dùng một chat mới (3 bước, ~1 phút)
1. Mở chat ở tài khoản trống. Upload: `KIT_<ID>.zip` + các file dữ liệu trong bảng "Upload" bên dưới (+ `RESULTS_*.zip`, `HANDOFF_*.md` của task trước nếu bảng yêu cầu).
2. Dán nội dung `PROMPT_KHOI_DONG.md`, thay `{ID}` bằng mã task (ví dụ A2).
3. Khi chat xong (hoặc sắp hết quota): tải về `HANDOFF_<ID>.md` và `RESULTS_<ID>.zip` / file kết quả. Đó là "đầu vào" cho tài khoản kế tiếp.

AI chỉ đọc: prompt → CORE.md (bối cảnh gọn) → thẻ nhiệm vụ `<ID>.md`. Không phải đọc lại báo cáo hay notebook, không phải kiểm tra file upload (preflight.py làm một lệnh duy nhất, in ra vài dòng). Mỗi bước lớn đều lưu file + cập nhật HANDOFF ngay, nên nếu hết quota giữa chừng bạn vẫn có kết quả dở dang; chat sau upload `HANDOFF_<ID>.md` (STATUS: PARTIAL) cùng kit đó thì tiếp tục đúng chỗ.

## Đã làm sẵn trong chat này (bạn khỏi chạy lại)
- A0: xác minh file đã upload, vá 4 notebook, dựng công cụ (HANDOFF_A0.md).
- A1: chạy xong, cho ra `family_override_TEMPLATE.csv` (62 luật → 44 cặp) và bảng độ nhạy df_mba_all (HANDOFF_A1.md, RESULTS_A1.zip).
- B1: đã đề xuất nhãn cho 44 cặp. **Việc của bạn:** mở `family_override_REVIEW.csv`, sửa cột label chỗ không đồng ý (ưu tiên dòng confidence = thấp, nằm đầu file), chép 3 cột vào `family_override.csv`. Đây là phần cần phán đoán của bạn, AI chỉ đề xuất.

## Thứ tự và độ song song (8 tài khoản)
| Đợt | Task (làm cùng lúc được) | Cần xong trước |
|---|---|---|
| 1 | **A2** (mốc phụ, notebook 04), **A3** (Ch3), **A4** (Ch2 + tham khảo), **A5** (tách Ch4/Ch5) | không |
| 1 (bạn) | Duyệt `family_override.csv` | — |
| 2 | **C0** (chạy lại 05 với bảng ghi đè) | bạn duyệt xong |
| 3 | **C1** (06 mốc chính) và **C2** (06 mốc phụ) song song | C0 |
| 4 | **D1** (điền số Ch5), **D2** (5.5 + Ch6) song song | D1: A2, A5, C0, C1, C2. D2: A5, C0, C1 |
| 5 | **D3** (Ch7, Tóm tắt, Phụ lục, câu hỏi bảo vệ) | D1, D2 |
| 6 | **E1** (ghép, định dạng, chính tả, đối chiếu) | A3, A4, A5, D1, D2, D3 |
Dùng `python build_progress.py` (trong thư mục có các HANDOFF_*.md) để in bảng tiến độ và task nào làm được ngay.

## Upload cho từng task (ngoài KIT_<ID>.zip)
Dữ liệu gốc bạn đã có: df_clean, df_mba, df_cluster_labels, product_lookup, cluster_profile, cluster_predictive_validity, cluster_product_affinity (đừng upload mba_rules_*.csv cũ; dùng bản trong RESULTS_C0.zip). File mới nằm trong `data_new/`. Báo cáo: `20237440_Bao_cao_tien_do_DA2.docx`, nhận xét: `NhanXet_BCTienDo2_DA2_20237440.docx`.
| Task | Upload thêm |
|---|---|
| A2 | df_clean.csv, df_mba.csv, **df_clustering.csv** (data_new) |
| A3 | báo cáo docx, nhận xét docx, cleaning_log.csv, removed_price_errors.csv, removed_reversed_invoices.csv, df_clustering.csv (data_new) |
| A4 | báo cáo docx, nhận xét docx |
| A5 | báo cáo docx, nhận xét docx |
| C0 | df_clean.csv, df_mba.csv, **df_mba_all.csv** (data_new), df_cluster_labels.csv, product_lookup.csv, **family_override.csv (đã duyệt)** |
| C1, C2 | df_clean.csv, df_mba.csv, df_cluster_labels.csv, product_lookup.csv, cluster_profile.csv, cluster_predictive_validity.csv, cluster_product_affinity.csv, family_override.csv, **RESULTS_C0.zip** |
| D1 | Bao_cao_v2_khung.docx (từ A5), RESULTS_C0/C1/C2/A2.zip, HANDOFF_A5/C1/C2/A2.md |
| D2 | Bao_cao_v2_khung.docx, family_override.csv, product_lookup.csv, RESULTS_C0.zip, RESULTS_C1.zip, HANDOFF_A5/C0/C1.md |
| D3 | Bao_cao_v2_khung.docx, nhận xét docx, HANDOFF_D1/D2/C1/C0/A2.md (+ family_override.csv nếu có) |
| E1 | Bao_cao_v2_khung.docx, Ch2/Ch3/Ch5/Ch6/Ch7_front_back_fragment.docx, References_fragment.docx, nhận xét docx, HANDOFF_A5.md, HANDOFF_D1.md |
File dữ liệu lớn (df_clean.csv ~75 MB): có thể nén thành `DATA_x.zip` (setup.sh tự giải nén `DATA_*.zip`). Nếu trình duyệt thêm hậu tố "(1)" vào tên file, preflight sẽ báo; đổi tên lại.

## Thiết kế để các tài khoản độc lập
- Mỗi task chỉ phụ thuộc vào file cụ thể (bảng trên). Task viết báo cáo xuất **fragment .docx riêng** (Ch2, Ch3, Ch5, Ch6, Ch7…) thay vì cùng sửa một file → không đè nhau; chỉ A5 sửa cấu trúc file chính và E1 ghép cuối.
- Notebook giữ nguyên cách trình bày output (tên file, cột, bảng, hình). Chỗ thay đổi duy nhất: các tham số môi trường (DA2_*), cờ same_family đọc từ `family_override.csv`, và đơn vị phổ biến (đếm khách).
- Kết quả chuyển tiếp là `RESULTS_<ID>.zip` (thư mục Data/Tables/Figures) + `HANDOFF_<ID>.md` (số chính, sửa môi trường, việc dở). C2 thêm hậu tố `_alt` vào tên file để không đè C1.

## Giới hạn cần biết
- Đã chạy thử trong sandbox: notebook 02, 05 (ô 2–13 và 28), bộ công cụ. CHƯA chạy thử: notebook 04, phần còn lại của 05, notebook 06. Task A2/C0/C1/C2 có thể gặp lỗi môi trường; thẻ đã dặn sửa tối thiểu và ghi vào handoff để tài khoản sau khỏi gặp lại.
- Task docx (A3, A4, A5, D1, D2, D3, E1) là phần nặng và rủi ro nhất với quota miễn phí; thẻ đã chia nhỏ và yêu cầu lưu từng phần. Tài liệu tham khảo (A4) chỉ là danh sách cần bạn tự kiểm chứng nguồn.
- Nhãn luật 44 cặp (B1) và nội dung đề xuất bán chéo (D2) là đề xuất của AI, cần bạn duyệt.
