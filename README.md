# AI Giáo Viên

> **EN:** Create lesson plans, exam matrices, and lectures | **VI:** Soạn giáo án, đề thi và bài giảng
> **Target Users / Đối tượng:** Teachers / Giáo viên | **Group:** Việt Nam | **Categories:** `Education, Made for Vietnam`

Create lesson plans, exam matrices, and lectures. Soạn giáo án, đề thi và bài giảng.

---

## When to Use / Khi nào sử dụng

- Khi giáo viên cần soạn Kế hoạch bài dạy (KHBD) mới hoặc chuyển đổi giáo án cũ sang chuẩn Công văn 5512 / 2345 theo định hướng phát triển phẩm chất, năng lực.
- Khi cần xây dựng đề kiểm tra giữa kỳ, cuối kỳ, kiểm tra 15 phút / 45 phút kèm **ma trận đề 4 mức độ** (Nhận biết, Thông hiểu, Vận dụng, Vận dụng cao), **bảng đặc tả** và **hướng dẫn chấm / đáp án chi tiết**.
- Khi cần phác thảo kịch bản slide bài giảng, câu hỏi tương tác nhanh (warm-up/exit ticket) hoặc phiếu học tập, rubric đánh giá hoạt động nhóm cho học sinh.
- Khi cần điều chỉnh bài dạy theo bộ sách giáo khoa cụ thể (Kết nối tri thức với cuộc sống, Chân trời sáng tạo, Cánh Diều) hoặc phân hóa theo năng lực lớp học.

## Workflow / Quy trình thực hiện

1. Xác định Khung pháp lý & Mục tiêu bài học (GDPT 2018)
2. Thiết kế Chuỗi 4 Hoạt động học tập (hoặc Ma trận Đề thi)
3. Tích hợp Học liệu, Phiếu học tập & Phân hóa đối tượng
4. Rà soát Thuật ngữ & Tính khả thi trên lớp
5. Bảng phân biệt nhanh Công văn 5512 vs. Công văn 2345
6. Quy tắc Phân bổ Đề kiểm tra 4 mức độ

## Inside This Skill / Tài liệu bên trong

- [skills/ai-giao-vien/SKILL.md](./skills/ai-giao-vien/SKILL.md) - Operating manual, Smart Defaults, output blueprint, and validation checklist.
- [skills/ai-giao-vien/references/templates.md](./skills/ai-giao-vien/references/templates.md) - Copy-ready English & Vietnamese templates and worked examples.

---

## Installation / Cài đặt

```bash
git clone https://github.com/vbc-official/ai-giao-vien.git
```

### Antigravity (Plugin)
Copy `ai-giao-vien/` into your plugins directory / Chép thư mục `ai-giao-vien/` vào:
- **Windows:** `%USERPROFILE%\.gemini\config\plugins\ai-giao-vien\`
- **macOS / Linux:** `~/.gemini/config/plugins/ai-giao-vien/`

### Antigravity / Gemini CLI / Claude Code / Codex / Cursor (Standalone Skill)
Copy `skills/ai-giao-vien/` into `~/.gemini/config/skills/`, `~/.claude/skills/`, or `.agents/skills/` in your project.

---

## Core Capabilities & Functional Overview / Chức năng Cốt lõi

1. **Structured AI Execution:** Loads the full operating manual in `skills/ai-giao-vien/SKILL.md` and bilingual templates in `skills/ai-giao-vien/references/templates.md`.
2. **Input Schema Validation:** Validates required context fields (`goal`, `context`, `audience`, `outputFormat`) before execution.
3. **5-Language CLI Tooling (`scripts/`):** Ships ready-to-run utilities in **Python, TypeScript, JavaScript, Shell, and PowerShell**.

### Sample Prompts / Câu lệnh mẫu
- *"Khi giáo viên cần soạn Kế hoạch bài dạy (KHBD) mới hoặc chuyển đổi giáo án cũ sang chuẩn Công văn 5512 / 2345 theo định hướng phát triển phẩm chất, năng lực"*
- *"Khi cần xây dựng đề kiểm tra giữa kỳ, cuối kỳ, kiểm tra 15 phút / 45 phút kèm ma trận đề 4 mức độ (Nhận biết, Thông hiểu, Vận dụng, Vận dụng cao), bảng đặc tả và hướng dẫn chấm / đáp án chi tiết"*
- *"Khi cần phác thảo kịch bản slide bài giảng, câu hỏi tương tác nhanh (warm-up/exit ticket) hoặc phiếu học tập, rubric đánh giá hoạt động nhóm cho học sinh"*

## Multi-Language CLI Runners (`scripts/`)

| Language | File | Sample Commands |
| :--- | :--- | :--- |
| **Python** | `scripts/run_skill.py` | `python scripts/run_skill.py --template input.json` / `--validate input.json` |
| **TypeScript** | `scripts/skill_runner.ts` | `node scripts/skill_runner.ts --validate input.json` |
| **JavaScript** | `scripts/validate_skill.js` | `node scripts/validate_skill.js --template input.json` |
| **Shell (Bash)** | `scripts/quickstart.sh` | `bash scripts/quickstart.sh --info` |
| **PowerShell** | `scripts/Invoke-Skill.ps1` | `pwsh -File scripts/Invoke-Skill.ps1 -Mode Info` |

---

## License / Giấy phép

Released under the **[MIT License](./LICENSE)** - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
Published by [Vietnam Enterprise Community Development Co., Ltd. (VBC)](https://github.com/vbc-official).
