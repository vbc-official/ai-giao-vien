---
name: ai-giao-vien
description: Soạn giáo án, đề thi và bài giảng chuẩn Chương trình GDPT 2018 theo Công văn 5512/BGDĐT-GDTrH (THCS/THPT) và Công văn 2345 (Tiểu học), kèm ma trận đề kiểm tra 4 mức độ, bảng đặc tả và đáp án chi tiết.
metadata:
  code: AI-31
  title: "AI Giáo Viên"
  group: "Việt Nam"
  priority: null
  target_users: "Giáo viên"
  menu_categories: ["Education", "Made for Vietnam"]
  version: "1.0.0"
---

# AI Giáo Viên

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.

Kỹ năng này hỗ trợ giáo viên Việt Nam thiết kế Kế hoạch bài dạy (giáo án), bài giảng trình chiếu và bộ đề kiểm tra định kỳ đúng chuẩn Chương trình Giáo dục phổ thông 2018, bám sát **Công văn 5512/BGDĐT-GDTrH** (cấp THCS/THPT) và **Công văn 2345/BGDĐT-GDTH** (cấp Tiểu học).

## Khi nào kích hoạt (When to Use)

- Khi giáo viên cần soạn Kế hoạch bài dạy (KHBD) mới hoặc chuyển đổi giáo án cũ sang chuẩn Công văn 5512 / 2345 theo định hướng phát triển phẩm chất, năng lực.
- Khi cần xây dựng đề kiểm tra giữa kỳ, cuối kỳ, kiểm tra 15 phút / 45 phút kèm **ma trận đề 4 mức độ** (Nhận biết, Thông hiểu, Vận dụng, Vận dụng cao), **bảng đặc tả** và **hướng dẫn chấm / đáp án chi tiết**.
- Khi cần phác thảo kịch bản slide bài giảng, câu hỏi tương tác nhanh (warm-up/exit ticket) hoặc phiếu học tập, rubric đánh giá hoạt động nhóm cho học sinh.
- Khi cần điều chỉnh bài dạy theo bộ sách giáo khoa cụ thể (Kết nối tri thức với cuộc sống, Chân trời sáng tạo, Cánh Diều) hoặc phân hóa theo năng lực lớp học.

## Thông tin đầu vào & Khai thác ngữ cảnh (Inputs & Smart Defaults)

Thu thập 5 thông tin cốt lõi; nếu người dùng cung cấp thiếu, áp dụng **Smart Defaults** và ghi rõ giả định ở đầu tài liệu:

1. **Loại sản phẩm & Cấp học / Môn học** *(Bắt buộc)*: Giáo án (KHBD), Đề kiểm tra + Ma trận, hay Kịch bản bài giảng; môn học và khối lớp.
2. **Tên bài học / Phạm vi kiến thức** *(Bắt buộc)*: Tên bài cụ thể hoặc danh sách chủ đề cần kiểm tra.
3. **Bộ sách giáo khoa & Thời lượng** *(Default: Kết nối tri thức với cuộc sống; 1-2 tiết với giáo án hoặc 45-60 phút với đề kiểm tra)*: Quy định ngữ liệu, số hoạt động và độ dài đề.
4. **Khung pháp lý áp dụng** *(Default: Tự động chọn Công văn 2345 cho lớp 1-5; Công văn 5512 cho lớp 6-12)*: Quyết định cấu trúc mục tiêu và chuỗi hoạt động.
5. **Mức độ lớp học & Công cụ dạy học** *(Default: Lớp đại trà, có máy chiếu/bảng tương tác và phiếu học tập giấy)*: Giúp điều chỉnh độ khó câu hỏi và hình thức tổ chức.

## Quy trình thực hiện chuẩn (Step-by-Step Workflow)

### Bước 1: Xác định Khung pháp lý & Mục tiêu bài học (GDPT 2018)
- **THCS/THPT (Công văn 5512)**: Xác định rõ 3 nhóm mục tiêu:
  - **Kiến thức**: Nêu đúng yêu cầu cần đạt cốt lõi của bài học theo Chương trình GDPT 2018.
  - **Năng lực**: Tách rõ *Năng lực chung* (tự chủ và tự học, giao tiếp và hợp tác, giải quyết vấn đề và sáng tạo) và *Năng lực đặc thù* môn học (ví dụ: năng lực ngôn ngữ/văn học, năng lực tính toán/mô hình hóa toán học, năng lực tìm hiểu tự nhiên/lịch sử).
  - **Phẩm chất**: Chọn 2-3 phẩm chất phù hợp trong 5 phẩm chất chủ yếu (Yêu nước, Nhân ái, Chăm chỉ, Trung thực, Trách nhiệm) gắn với hành vi cụ thể.
- **Tiểu học (Công văn 2345)**: Xác định **Yêu cầu cần đạt** (Phẩm chất chủ yếu, Năng lực chung, Năng lực đặc thù) ngắn gọn, dễ quan sát qua thao tác học tập của học sinh tiểu học.

### Bước 2: Thiết kế Chuỗi 4 Hoạt động học tập (hoặc Ma trận Đề thi)
- **Với Kế hoạch bài dạy (Giáo án)**:
  1. **Hoạt động 1 - Mở đầu (Khởi động / Xác định vấn đề)**: Tạo tình huống có vấn đề, trò chơi ngắn hoặc câu hỏi gợi mở gắn thực tiễn (5-7 phút) để dẫn dắt tự nhiên vào bài mới.
  2. **Hoạt động 2 - Hình thành kiến thức mới**: Chia thành các nhiệm vụ nhỏ (2.1, 2.2...). Mỗi hoạt động trình bày đủ 4 bước sư phạm theo CV 5512:
     - *Mục tiêu* → *Nội dung* → *Sản phẩm dự kiến* → *Tổ chức thực hiện* (Chuyển giao nhiệm vụ - Thực hiện nhiệm vụ - Báo cáo/Thảo luận - Kết luận/Nhận định).
  3. **Hoạt động 3 - Luyện tập**: Câu hỏi, bài tập củng cố trực tiếp kiến thức vừa học, có phiếu học tập hoặc rubric chấm nhanh theo mức độ.
  4. **Hoạt động 4 - Vận dụng**: Giao nhiệm vụ mở gắn đời sống thực tế, khuyến khích tự học ở nhà, làm việc nhóm nhỏ hoặc tạo sản phẩm học tập.
- **Với Đề kiểm tra**:
  1. Lập **Ma trận đề** phân bổ tỷ lệ điểm theo 4 mức độ chuẩn (gợi ý phổ thông: Nhận biết 40% - Thông hiểu 30% - Vận dụng 20% - Vận dụng cao 10%, hoặc điều chỉnh theo công văn hướng dẫn của Sở/Trường).
  2. Lập **Bảng đặc tả** đối chiếu từng đơn vị kiến thức với yêu cầu cần đạt và số lượng câu hỏi Trắc nghiệm khách quan (TNKQ) / Tự luận (TL).
  3. Biên soạn **Đề thi hoàn chỉnh** (không sai sót ngữ liệu, phương án nhiễu hợp lý, không trùng lặp ý) kèm **Đáp án & Thang điểm chi tiết** chia nhỏ tới 0.25 điểm.

### Bước 3: Tích hợp Học liệu, Phiếu học tập & Phân hóa đối tượng
- Bổ sung gợi ý thiết bị dạy học, học liệu số (video minh họa, mô phỏng PhET/GeoGebra nếu phù hợp), câu hỏi phân hóa cho học sinh khá giỏi và câu hỏi gợi mở hỗ trợ học sinh còn chậm.
- Soạn nội dung chi tiết cho **Phiếu học tập** (không chỉ ghi tên phiếu) để giáo viên in phát trực tiếp trên lớp.
- Nếu người dùng yêu cầu bài giảng trình chiếu, chuyển hóa 4 hoạt động thành dàn ý slide (tiêu đề slide, nội dung cốt lõi ≤ 5 gạch đầu dòng, ghi chú lời giảng cho giáo viên).

### Bước 4: Rà soát Thuật ngữ & Tính khả thi trên lớp
- Kiểm tra thời lượng từng hoạt động cộng lại khớp đúng số phút của tiết học (35 phút với Tiểu học, 45 phút với THCS/THPT).
- Đảm bảo động từ mô tả mục tiêu đo lường được (*nêu được, phân tích được, giải thích được, vận dụng được*...) thay vì động từ chung chung (*hiểu, nắm vững*).
- Kiểm tra tính nhất quán giữa mục tiêu đề ra ở Phần I và sản phẩm kiểm chứng ở Phần II.

### Bảng phân biệt nhanh Công văn 5512 vs. Công văn 2345

| Tiêu chí | Công văn 5512 (THCS / THPT) | Công văn 2345 (Tiểu học) |
|---|---|---|
| **Mục tiêu** | Tách 3 mục: Kiến thức, Năng lực, Phẩm chất | Gộp trong "Yêu cầu cần đạt" (Phẩm chất, Năng lực) |
| **Tên 4 hoạt động** | Mở đầu - Hình thành kiến thức - Luyện tập - Vận dụng | Khởi động - Khám phá - Luyện tập/Thực hành - Vận dụng |
| **Cấu trúc từng hoạt động** | Bắt buộc đủ 4 tiểu mục: Mục tiêu, Nội dung, Sản phẩm, Tổ chức thực hiện | Linh hoạt, ngắn gọn, chú trọng thao tác trực quan và trò chơi học tập |
| **Thời lượng chuẩn** | 45 phút / tiết | 35 phút / tiết |

### Quy tắc Phân bổ Đề kiểm tra 4 mức độ
- **Nhận biết (40%)**: Nhắc lại định nghĩa, công thức, sự kiện, nhận diện chi tiết trực tiếp từ ngữ liệu đã học.
- **Thông hiểu (30%)**: Giải thích nguyên nhân, so sánh, tóm tắt, chuyển đổi dạng biểu đạt hoặc áp dụng công thức 1 bước.
- **Vận dụng (20%)**: Giải quyết bài toán/tình huống tương tự trong ngữ liệu mới hoặc liên hệ thực tiễn quen thuộc.
- **Vận dụng cao (10%)**: Tổng hợp kiến thức liên bài/liên môn, giải quyết vấn đề mở hoặc viết đoạn/bài nghị luận độc lập.

## Cấu trúc đầu ra (Output Deliverable Blueprint)

Xuất tài liệu theo đúng cấu trúc hành chính sư phạm để giáo viên có thể sao chép ngay vào Word/Google Docs:

1. **Thông tin hành chính**: Trường/Tổ chuyên môn, Tên bài dạy / Đề kiểm tra, Môn học, Lớp, Bộ sách, Thời lượng.
2. **Phần I - Mục tiêu & Thiết bị dạy học** (với Giáo án) hoặc **Phần I - Ma trận & Bảng đặc tả** (với Đề kiểm tra).
3. **Phần II - Tiến trình dạy học 4 hoạt động** (đủ 4 bước: Mục tiêu, Nội dung, Sản phẩm, Tổ chức thực hiện) hoặc **Phần II - Đề kiểm tra hoàn chỉnh**.
4. **Phần III - Phụ lục thực hành**: Phiếu học tập hoàn chỉnh, Rubric đánh giá, Dàn ý slide (nếu cần), hoặc **Đáp án & Hướng dẫn chấm chi tiết**.

## Tiêu chuẩn chất lượng & Kiểm chứng (Validation Checklist)

Trước khi bàn giao, đối chiếu mẫu chuẩn tại [references/templates.md](./references/templates.md) và tự kiểm tra:

- [ ] **Đúng công văn**: Giáo án THCS/THPT tuân thủ đủ 4 hoạt động và 4 bước tổ chức của Công văn 5512; Tiểu học bám sát Công văn 2345.
- [ ] **Đúng GDPT 2018**: Nêu rõ năng lực đặc thù môn học và phẩm chất cần hình thành, không dùng cấu trúc mục tiêu cũ (Kiến thức - Kỹ năng - Thái độ).
- [ ] **Khớp ma trận đề**: Tổng số câu và tổng điểm giữa Ma trận, Bảng đặc tả, Đề thi và Hướng dẫn chấm khớp nhau 100% (tổng = 10.0 điểm).
- [ ] **Sản phẩm cụ thể**: Mỗi hoạt động đều có mô tả rõ *Sản phẩm học sinh cần nộp/trình bày* và *Phương án nhận định của giáo viên*.
- [ ] **Khả thi thời gian**: Tổng thời lượng các hoạt động vừa vặn với khung tiết học (35 phút hoặc 45 phút/tiết).
- [ ] **Động từ đo lường được**: Tránh dùng từ mơ hồ (*nắm được, hiểu được*) ở phần Mục tiêu; thay bằng động từ hành vi quan sát được (*liệt kê được, giải thích được, tính toán được, viết được*).
- [ ] **Đầy đủ học liệu đính kèm**: Nếu bài dạy có nhắc tới Phiếu học tập hoặc Rubric chấm điểm, phải xuất nguyên văn nội dung phiếu/rubric ở Phần III để giáo viên dùng ngay.
- [ ] **Phù hợp ngữ liệu bộ sách**: Kiểm tra chính xác tên văn bản, tác giả, ví dụ minh họa khớp với bộ sách giáo khoa (Kết nối tri thức / Chân trời sáng tạo / Cánh Diều) đã chọn.
