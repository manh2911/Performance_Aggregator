---
name: task-planner
description: Phân tích một yêu cầu hoặc nhiệm vụ, chia nhỏ thành các bước (step) cụ thể, có thể kiểm chứng được, và ghi kế hoạch ra một file markdown checklist trong .claude/plans/. Dùng skill này bất cứ khi nào người dùng đưa ra một yêu cầu nhiều bước, một tính năng/task cần triển khai, hoặc nói những câu như "lập plan cho việc này", "vạch ra các bước cần làm", "chia nhỏ task này ra", "làm giúp checklist cho task X" — ngay cả khi họ không yêu cầu rõ ràng phải tạo file .md. Không dùng cho các yêu cầu một bước, tầm thường (ví dụ "sửa lỗi chính tả ở dòng 10").
---

# Task Planner

Skill này giúp biến một yêu cầu (thường còn mơ hồ hoặc nhiều phần) thành một kế hoạch rõ ràng, từng bước, lưu lại thành file để sau này dùng skill `task-checklist-review` đối chiếu xem đã làm xong hay chưa.

## Quy trình

### 1. Hiểu yêu cầu

Đọc kỹ yêu cầu của người dùng. Nếu có phần mơ hồ, thiếu thông tin quan trọng (ví dụ: phạm vi, ràng buộc, tiêu chí "xong"), hỏi lại ngắn gọn trước khi lập kế hoạch — đừng đoán khi có thể hỏi. Nếu yêu cầu liên quan đến code, đọc nhanh các file/thư mục liên quan để nắm bối cảnh trước khi chia step, tránh lập kế hoạch chung chung không ăn khớp với codebase thực tế.

### 2. Chia thành các step cụ thể

Mỗi step phải là một đơn vị công việc **có thể kiểm chứng được** — sau này ai đó (hoặc skill `task-checklist-review`) nhìn vào codebase/kết quả là biết ngay step đó xong hay chưa. Tránh step mơ hồ kiểu "cải thiện code", "tối ưu hiệu năng" — thay vào đó viết cụ thể "thêm index cho bảng X", "viết unit test cho hàm Y".

Sắp step theo đúng thứ tự phụ thuộc (step nào cần làm trước thì đứng trước). Số lượng step tùy độ phức tạp thật của task — không cần chia vụn một task đơn giản thành nhiều step giả tạo, và không gộp một task lớn thành một step duy nhất.

### 3. Xác định vị trí và tên file

Lưu kế hoạch tại `.claude/plans/<ten-task-kebab-case>.md`. Đặt tên file ngắn gọn, mô tả đúng nội dung task (ví dụ: `them-tinh-nang-export-csv.md`, `refactor-auth-module.md`). Nếu file trùng tên đã tồn tại và là một task khác, thêm số thứ tự hậu tố (`-2`, `-3`...). Nếu là tiếp tục/mở rộng task cũ, hỏi người dùng có muốn cập nhật file cũ hay tạo file mới.

Tạo thư mục `.claude/plans/` nếu chưa có.

### 4. Ghi file kế hoạch

Dùng đúng cấu trúc sau (giữ định dạng checkbox `- [ ]` vì skill `task-checklist-review` sẽ đọc và cập nhật đúng theo định dạng này):

```markdown
# <Tên task>

- Ngày tạo: <YYYY-MM-DD>
- Trạng thái: chưa bắt đầu

## Bối cảnh / Yêu cầu gốc

<Tóm tắt ngắn gọn yêu cầu ban đầu của người dùng, kèm các giả định/ràng buộc quan trọng đã chốt khi hỏi lại (nếu có).>

## Các bước cần làm

- [ ] Step 1: <mô tả cụ thể, có thể kiểm chứng>
- [ ] Step 2: <mô tả cụ thể, có thể kiểm chứng>
- [ ] Step 3: ...

## Tiêu chí hoàn thành

<Điều kiện tổng thể để coi cả task là "xong" — ví dụ: build pass, test pass, tính năng chạy được trên trình duyệt, v.v. Bỏ qua nếu đã rõ từ các step.>
```

Không tự thêm mục "## Review" — mục đó do skill `task-checklist-review` thêm vào sau.

### 5. Xác nhận với người dùng

Sau khi ghi file, báo ngắn gọn cho người dùng đường dẫn file kế hoạch và số step đã chia, hỏi họ có muốn chỉnh sửa trước khi bắt đầu triển khai hay không. Nếu người dùng đồng ý, có thể tiếp tục triển khai theo đúng thứ tự step trong file.

Nhắc người dùng (một câu ngắn, không cần nhấn mạnh): sau khi làm xong, họ có thể dùng skill review checklist để đối chiếu lại các step trong file này.
