# Python Coding Rules

Áp dụng cho toàn bộ code Python trong project này.

## Style & format

- Tuân theo PEP 8.
- Format code bằng `black` (mặc định 88 cột), lint bằng `ruff` trước khi coi một đoạn code là xong. Nếu `black`/`ruff` chưa có trong project, thêm vào dependency dev khi tạo file Python đầu tiên thay vì bỏ qua.
- Không tự ý đổi style code hiện có sang style khác chỉ vì sở thích — giữ nhất quán với phần code xung quanh.

## Type hints

- Bắt buộc có type hint cho tham số và giá trị trả về của mọi function/method, kể cả function nội bộ (`_helper`). Ngoại lệ: test function đơn giản không cần hint sát nghĩa nếu làm code rối hơn là lợi.
- Dùng `from __future__ import annotations` hoặc cú pháp Python 3.10+ (`str | None` thay vì `Optional[str]`) — chọn theo phiên bản Python thực tế của project, nhất quán trong toàn bộ codebase.
- Với cấu trúc dữ liệu phức tạp (dict lồng nhau, tuple nhiều field), ưu tiên `dataclass`, `TypedDict`, hoặc `pydantic` model thay vì type hint mơ hồ như `dict`.

## Đặt tên & cấu trúc

- `snake_case` cho function/variable/module, `PascalCase` cho class, `UPPER_SNAKE_CASE` cho constant.
- Tên phải mô tả đúng nội dung — không viết tắt tùy ý (`cfg` được chấp nhận nếu phổ biến trong ngữ cảnh, nhưng `x`, `tmp2`, `data1` thì không, trừ biến lặp ngắn hạn trong comprehension).
- Một function nên làm một việc rõ ràng. Nếu function vượt quá ~40-50 dòng hoặc làm nhiều việc không liên quan, cân nhắc tách nhỏ — nhưng đừng tách chỉ vì lý do độ dài nếu logic nhất quán, liền mạch.

## Error handling

- Không dùng `except:` hoặc `except Exception:` trần trụi để nuốt lỗi im lặng. Bắt đúng loại exception cụ thể liên quan đến thao tác đang thực hiện.
- Chỉ validate/try-except ở boundary hệ thống thực sự cần (input người dùng, gọi API ngoài, đọc file, parse dữ liệu bên ngoài). Không thêm try-except phòng hờ cho lỗi logic nội bộ không thể xảy ra.
- Khi raise lỗi, dùng exception message rõ ràng, đủ context để debug (không chỉ `raise ValueError("error")`).

## Import & dependency

- Import theo thứ tự: standard library → third-party → local module, mỗi nhóm cách nhau 1 dòng trắng (đúng convention `isort`/`ruff`).
- Không import `*`. Không để import không dùng tới.
- Trước khi thêm một dependency mới, kiểm tra standard library hoặc dependency đã có trong project có đáp ứng được không.

## Docstring

- Function/class public (không bắt đầu bằng `_`) nên có docstring ngắn nêu mục đích, đặc biệt nếu hành vi không hiển nhiên từ tên và type hint. Không bắt buộc docstring cho function nội bộ đơn giản mà tên đã đủ rõ nghĩa.
- Không viết docstring liệt lại những gì signature/type hint đã nói rõ (ví dụ lặp lại tên param mà không thêm thông tin).

## Testing

- Code logic nghiệp vụ (không phải script chạy 1 lần, không phải glue code đơn giản) nên có test tương ứng bằng `pytest`.
- Test đặt trong `tests/`, tên file `test_<module>.py`, tên function `test_<hành_vi_được_kiểm_tra>`.
- Không mock những gì không cần mock — chỉ mock external dependency (network, DB, filesystem khi không cần test I/O thật).

## Khác

- Không thêm code chết, code comment-out, hoặc TODO mơ hồ không có ngữ cảnh.
- Comment chỉ giải thích **tại sao** khi lý do không hiển nhiên (constraint đặc biệt, workaround cho bug cụ thể, invariant ngầm) — không giải thích **cái gì** khi tên biến/function đã nói rõ.
