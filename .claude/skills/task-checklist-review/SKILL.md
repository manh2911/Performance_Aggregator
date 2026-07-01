---
name: task-checklist-review
description: Sau khi đã (hoặc claim đã) hoàn thành một task, đọc lại file kế hoạch markdown trong .claude/plans/ (được tạo bởi skill task-planner), kiểm tra thực tế từng step đã hoàn thành hay chưa bằng cách đọc code/chạy lệnh kiểm tra, rồi cập nhật trực tiếp checkbox [x]/[ ] và ghi chú vào chính file đó. Dùng skill này khi người dùng nói "review lại các step", "check list xem đã xong chưa", "đối chiếu plan", "task này xong chưa", "đánh giá tiến độ", "cập nhật checklist", hoặc ngay sau khi vừa triển khai xong một plan đã lập trước đó bằng skill task-planner.
---

# Task Checklist Review

Skill này đối chiếu file kế hoạch (tạo bởi skill `task-planner`) với trạng thái thực tế của codebase/kết quả công việc, rồi cập nhật trực tiếp vào file đó — không chỉ báo cáo miệng.

## Nguyên tắc quan trọng

**Kiểm chứng thật, không đoán theo trí nhớ hội thoại.** Dù trong cuộc hội thoại đã nói "đã làm xong step X", vẫn phải tự xác minh lại bằng cách đọc file, grep code, chạy test, hoặc kiểm tra output thực tế — vì có thể đã bị bỏ sót, làm sai, hoặc bị revert sau đó. Chỉ dựa vào bằng chứng quan sát được ở thời điểm review.

## Quy trình

### 1. Xác định file kế hoạch cần review

- Nếu người dùng chỉ rõ file, dùng file đó.
- Nếu không, tìm trong `.claude/plans/` — nếu chỉ có một file khớp với ngữ cảnh task đang nói tới, dùng file đó; nếu có nhiều file khả dĩ, hỏi lại người dùng muốn review file nào (đừng đoán, review nhầm plan sẽ gây hiểu lầm về tiến độ).

### 2. Đọc danh sách step

Đọc toàn bộ file, lấy đúng danh sách các dòng checkbox `- [ ] Step N: ...` dưới mục "## Các bước cần làm". Giữ nguyên số thứ tự và nội dung mô tả gốc — không tự diễn giải lại step theo ý mình.

### 3. Kiểm chứng từng step

Với mỗi step, tìm bằng chứng cụ thể tương ứng với mô tả của step đó, ví dụ:
- Nếu step nói "thêm hàm X" → grep/đọc code xem hàm X có tồn tại, có được gọi đúng nơi không.
- Nếu step nói "viết test cho Y" → kiểm tra file test có tồn tại và chạy thử để xem có pass không.
- Nếu step nói "cập nhật tài liệu Z" → mở file Z kiểm tra nội dung đã được cập nhật.

Nếu một task lớn và việc tự kiểm tra tốn nhiều bước đọc/chạy lệnh, có thể dùng subagent (Explore hoặc general-purpose) để xác minh song song nhiều step độc lập, miễn kết quả trả về là bằng chứng cụ thể (đường dẫn file, đoạn code, output lệnh) chứ không phải chỉ nhận định chung.

Phân loại mỗi step vào một trong ba trạng thái:
- **Xong hoàn toàn** — có bằng chứng rõ ràng, đúng như mô tả.
- **Chưa xong / chưa bắt đầu** — không tìm thấy bằng chứng.
- **Làm dở / làm khác so với kế hoạch** — có bằng chứng nhưng không đầy đủ, hoặc cách làm thực tế khác với mô tả step (ghi rõ khác thế nào).

### 4. Cập nhật trực tiếp vào file kế hoạch

Sửa file gốc bằng Edit, theo quy tắc:

- Step xong hoàn toàn: `- [x] Step N: <mô tả gốc>`
- Step chưa xong hoặc làm dở: giữ `- [ ] Step N: <mô tả gốc>`, thêm một dòng ghi chú thụt lề ngay dưới, ngắn gọn và cụ thể:
  ```
  - [ ] Step 2: Viết unit test cho hàm parseInvoice
    - ⚠️ Chưa xong: không tìm thấy file test nào cho parseInvoice trong tests/
  ```
  Nếu làm dở/khác kế hoạch, ghi rõ đã làm gì thay vào đó, không chỉ nói "chưa xong".

Cập nhật dòng "Trạng thái:" ở đầu file thành một trong: `chưa bắt đầu` / `đang làm` / `hoàn thành` / `hoàn thành có sai khác` tùy kết quả tổng thể.

Thêm (hoặc cập nhật nếu đã có) một mục ở cuối file:

```markdown
## Review <YYYY-MM-DD>

- Hoàn thành: X/N step
- Step chưa xong hoặc có vấn đề: <liệt kê số step, hoặc "không có">
- Ghi chú thêm: <bất kỳ rủi ro/quan sát đáng chú ý nào không thuộc riêng step nào, ví dụ: có thay đổi ngoài kế hoạch, có lỗi phát sinh, v.v. Bỏ qua nếu không có gì đáng nói.>
```

Nếu review nhiều lần, giữ lại các mục "## Review <ngày>" cũ (không xóa lịch sử), thêm mục review mới ở dưới.

### 5. Báo cáo ngắn gọn cho người dùng

Sau khi cập nhật file, tóm tắt trong chat 2-4 câu: bao nhiêu step xong/chưa xong, step nào đáng chú ý nhất cần làm tiếp, và đường dẫn file đã cập nhật. Không lặp lại toàn bộ nội dung file trong chat — người dùng có thể tự mở file xem chi tiết.
