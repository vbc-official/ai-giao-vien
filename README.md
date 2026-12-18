# AI Giáo Viên

> **Mô tả:** Soạn giáo án, đề thi và bài giảng
> **Đối tượng:** Giáo viên | **Nhóm:** Việt Nam | **Danh mục:** `Education, Made for Vietnam`

Soạn giáo án, đề thi và bài giảng.

---

## Khi nào sử dụng

- Khi giáo viên cần soạn Kế hoạch bài dạy (KHBD) mới hoặc chuyển đổi giáo án cũ sang chuẩn Công văn 5512 / 2345 theo định hướng phát triển phẩm chất, năng lực.
- Khi cần xây dựng đề kiểm tra giữa kỳ, cuối kỳ, kiểm tra 15 phút / 45 phút kèm **ma trận đề 4 mức độ** (Nhận biết, Thông hiểu, Vận dụng, Vận dụng cao), **bảng đặc tả** và **hướng dẫn chấm / đáp án chi tiết**.
- Khi cần phác thảo kịch bản slide bài giảng, câu hỏi tương tác nhanh (warm-up/exit ticket) hoặc phiếu học tập, rubric đánh giá hoạt động nhóm cho học sinh.
- Khi cần điều chỉnh bài dạy theo bộ sách giáo khoa cụ thể (Kết nối tri thức với cuộc sống, Chân trời sáng tạo, Cánh Diều) hoặc phân hóa theo năng lực lớp học.

## Quy trình thực hiện

1. Xác định Khung pháp lý & Mục tiêu bài học (GDPT 2018)
2. Thiết kế Chuỗi 4 Hoạt động học tập (hoặc Ma trận Đề thi)
3. Tích hợp Học liệu, Phiếu học tập & Phân hóa đối tượng
4. Rà soát Thuật ngữ & Tính khả thi trên lớp
5. Bảng phân biệt nhanh Công văn 5512 vs. Công văn 2345
6. Quy tắc Phân bổ Đề kiểm tra 4 mức độ

## Tài liệu bên trong

- [skills/ai-giao-vien/SKILL.md](./skills/ai-giao-vien/SKILL.md) - Tài liệu hướng dẫn vận hành, Smart Defaults, cấu trúc đầu ra và tiêu chuẩn kiểm tra.
- [skills/ai-giao-vien/references/templates.md](./skills/ai-giao-vien/references/templates.md) - Biểu mẫu và ví dụ thực tế sẵn sàng áp dụng.

---

## Hướng dẫn cài đặt

```bash
git clone https://github.com/vbc-official/ai-giao-vien.git
```

### Antigravity (Dạng Plugin)
Chép thư mục `ai-giao-vien/` vào thư mục plugins:
- **Windows:** `%USERPROFILE%\.gemini\config\plugins\ai-giao-vien\`
- **macOS / Linux:** `~/.gemini/config/plugins/ai-giao-vien/`

### Antigravity / Gemini CLI / Claude Code / Codex / Cursor (Dạng Skill độc lập)
Chép thư mục `skills/ai-giao-vien/` vào `~/.gemini/config/skills/`, `~/.claude/skills/`, hoặc `.agents/skills/` trong dự án của bạn.

---

## Chức năng Cốt lõi

1. **Thực thi AI có cấu trúc:** Nạp toàn bộ quy trình vận hành trong `skills/ai-giao-vien/SKILL.md` và biểu mẫu chuẩn tại `skills/ai-giao-vien/references/templates.md`.
2. **Kiểm tra dữ liệu đầu vào:** Xác thực các trường ngữ cảnh bắt buộc (`goal`, `context`, `audience`, `outputFormat`) trước khi thực thi.

### Câu lệnh mẫu
- *"Khi giáo viên cần soạn Kế hoạch bài dạy (KHBD) mới hoặc chuyển đổi giáo án cũ sang chuẩn Công văn 5512 / 2345 theo định hướng phát triển phẩm chất, năng lực"*
- *"Khi cần xây dựng đề kiểm tra giữa kỳ, cuối kỳ, kiểm tra 15 phút / 45 phút kèm ma trận đề 4 mức độ (Nhận biết, Thông hiểu, Vận dụng, Vận dụng cao), bảng đặc tả và hướng dẫn chấm / đáp án chi tiết"*
- *"Khi cần phác thảo kịch bản slide bài giảng, câu hỏi tương tác nhanh (warm-up/exit ticket) hoặc phiếu học tập, rubric đánh giá hoạt động nhóm cho học sinh"*

---

## Giấy phép

Phát hành theo giấy phép **[MIT License](./LICENSE)** - Bản quyền (c) 2026 Công ty TNHH Phát triển Cộng đồng Doanh nghiệp Việt Nam (VBC).
Xuất bản bởi [Công ty TNHH Phát triển Cộng đồng Doanh nghiệp Việt Nam (VBC)](https://github.com/vbc-official).
