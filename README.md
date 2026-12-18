# Thiết lập hệ thống tài khoản DNNVV theo Thông tư 133/2016/TT-BTC

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Kho độc lập:** `vbc-official/tax-accounting-tt133-sme-setup` | **Giấy phép:** MIT

Thiết lập hệ thống tài khoản, sổ sách kế toán, phương pháp tính giá vốn và mẫu biểu Báo cáo tài chính dành cho doanh nghiệp nhỏ và vừa (DNNVV) theo Thông tư 133/2016/TT-BTC (và phân biệt khi nào chuyển sang TT 99/2025).

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thiết lập hệ thống tài khoản DNNVV theo Thông tư 133/2016/TT-BTC** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp nhỏ và vừa (DNNVV) mới thành lập lựa chọn áp dụng Chế độ kế toán theo Thông tư 133/2016/TT-BTC.
- Cần thiết lập danh mục tài khoản cấp 1, cấp 2 tinh gọn (gộp chi phí SXKD vào TK 154, chi phí quản lý kinh doanh TK 642) trên phần mềm kế toán.
- Đánh giá lại tiêu chí quy mô DNNVV để quyết định tiếp tục dùng TT 133/2016 hay chuyển đổi sang TT 99/2025/TT-BTC.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `tax-accounting-tt133-sme-setup` để thực hiện: Thiết lập hệ thống tài khoản DNNVV theo Thông tư 133/2016/TT-BTC."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thiết lập hệ thống tài khoản DNNVV theo Thông tư 133/2016/TT-BTC."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thiết lập hệ thống tài khoản DNNVV theo Thông tư 133/2016/TT-BTC."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Thông tư 133/2016/TT-BTC hướng dẫn Chế độ kế toán doanh nghiệp nhỏ và vừa.
- Thông tư 132/2018/TT-BTC hướng dẫn Chế độ kế toán cho doanh nghiệp siêu nhỏ (nếu doanh nghiệp thuộc quy mô siêu nhỏ).
- Luật Hỗ trợ doanh nghiệp nhỏ và vừa và Nghị định hướng dẫn xác định tiêu chí DNNVV.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Ngành nghề & quy mô DN** | Lĩnh vực (nông lâm ngư nghiệp/công nghiệp/xây dựng hay thương mại/dịch vụ), số lao động BHXH, doanh thu và nguồn vốn. |
| **Phương pháp tính giá tồn kho** | Bình quân gia quyền, Nhập trước xuất trước (FIFO) hay Thực tế đích danh; kê khai thường xuyên hay kiểm kê định kỳ. |
| **Phương pháp khấu hao TSCĐ** | Đường thẳng, số dư giảm dần có điều chỉnh hay theo số lượng/khối lượng sản phẩm. |
| **Mẫu BCTC lựa chọn** | Mẫu B01a-DNNVV (hoặc B01b-DNNVV theo tính thanh khoản giảm dần). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Ngành nghề & quy mô DN": "<Lĩnh vực (nông lâm ngư nghiệp/công nghiệp/xây dự>",
  "Phương pháp tính giá tồn kho": "<Bình quân gia quyền, Nhập trước xuất trước (FIFO>",
  "Phương pháp khấu hao TSCĐ": "<Đường thẳng, số dư giảm dần có điều chỉnh hay th>",
  "Mẫu BCTC lựa chọn": "<Mẫu B01a-DNNVV (hoặc B01b-DNNVV theo tính thanh >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác minh điều kiện áp dụng Thông tư 133/2016/TT-BTC
  - Kiểm tra doanh nghiệp đáp ứng tiêu chí DNNVV (hoặc siêu nhỏ nếu chọn TT 132/2018) và không thuộc đối tượng bắt buộc dùng TT 99/2025.
  - Lưu ý: DNNVV được phép chọn áp dụng TT 99/2025 nếu muốn, nhưng phải thông báo/áp dụng nhất quán trong năm tài chính.

### Bước 2: Thiết lập danh mục tài khoản đặc thù của TT 133
  - Sử dụng TK 154 (Chi phí SXKD dở dang) tập hợp trực tiếp chi phí NVL, nhân công, sản xuất chung (TT 133 KHÔNG dùng nhóm tài khoản 621, 622, 623, 627).
  - Sử dụng TK 642 (Chi phí quản lý kinh doanh) gồm 6421 (Chi phí bán hàng) và 6422 (Chi phí quản lý doanh nghiệp) thay cho tách riêng 641 và 642.

### Bước 3: Thiết lập chính sách hàng tồn kho, công nợ và kết chuyển
  - Cài đặt phương pháp tính giá xuất kho (thường là Bình quân gia quyền cuối kỳ) và quy trình theo dõi công nợ TK 131, TK 331 chi tiết theo từng đối tượng.
  - Thiết lập bút toán kết chuyển cuối kỳ tự động sang TK 911 -> TK 421.

### Bước 4: Cấu hình bộ Báo cáo tài chính theo Thông tư 133
  - Thiết lập đủ 4 báo cáo: Tình hình tài chính (B01a-DNNVV), Kết quả hoạt động kinh doanh (B02-DNNVV), Lưu chuyển tiền tệ (B03-DNNVV - khuyến khích lập) và Thuyết minh BCTC (B09-DNNVV).
  - Kiểm tra Bảng cân đối tài khoản (F01-DNNVV) nộp kèm hồ sơ BCTC.

### Bước 5: Thiết lập hệ thống sổ kế toán và lưu trữ chứng từ
  - Chọn hình thức ghi sổ (Nhật ký chung hoặc Chứng từ ghi sổ) và thiết lập đánh số chứng từ tự động theo tháng/năm.
  - Kiểm tra định kỳ tính khớp nối giữa sổ chi tiết và sổ cái cuối mỗi tháng.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Giá thành sản xuất (TT 133) = Dở dang đầu kỳ (TK 154) + Chi phí phát sinh trong kỳ (Nợ TK 154) - Dở dang cuối kỳ (TK 154).
- Lợi nhuận kế toán trước thuế = Doanh thu thuần (511) + Doanh thu tài chính (515) + Thu nhập khác (711) - Giá vốn (632) - Chi phí tài chính (635) - Chi phí QLKD (642) - Chi phí khác (811).
- TK 6421 = Chi phí bán hàng; TK 6422 = Chi phí quản lý doanh nghiệp.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Cài đặt nhầm phần mềm theo TT 200/TT 99 (dùng TK 641, 621, 622, 627) nhưng trên Thuyết minh BCTC lại khai báo áp dụng Thông tư 133/2016/TT-BTC.
- [!] Quên nộp Bảng cân đối tài khoản (Mẫu F01-DNNVV) kèm theo bộ BCTC khi nộp qua hệ thống thuế điện tử.
- [!] Không theo dõi chi tiết TK 154 theo từng công trình, đơn hàng hoặc mã sản phẩm dẫn đến không tính được giá thành hợp lệ khi giải trình thuế.

### Checklist đầu ra bắt buộc
- [ ] Danh mục hệ thống tài khoản chuẩn Thông tư 133/2016/TT-BTC (chi tiết tiểu khoản 154, 6421, 6422).
- [ ] Văn bản lựa chọn chế độ kế toán và chính sách kế toán áp dụng tại doanh nghiệp.
- [ ] Bộ mẫu BCTC chuẩn TT 133 (B01a-DNNVV, B02-DNNVV, B09-DNNVV, F01-DNNVV).
- [ ] Quy trình khóa sổ và kết chuyển tự động cuối tháng/cuối năm.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/tax-accounting-tt133-sme-setup.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\tax-accounting-tt133-sme-setup` (Windows) hoặc `~/.gemini/config/plugins/tax-accounting-tt133-sme-setup` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/tax-accounting-tt133-sme-setup/` vào `.agents/skills/tax-accounting-tt133-sme-setup` hoặc `.claude/skills/tax-accounting-tt133-sme-setup`.

### Cấu trúc tệp trong Repository
```text
tax-accounting-tt133-sme-setup/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/tax-accounting-tt133-sme-setup/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
