# Ad Performance Aggregator (FV-SEC001)

- Ngày tạo: 2026-07-01
- Trạng thái: chưa bắt đầu

## Bối cảnh / Yêu cầu gốc

Spec FV-SEC001 (Software Engineer Challenge): xây dựng CLI xử lý file CSV lớn (~1GB) chứa dữ liệu hiệu suất quảng cáo (`campaign_id, date, impressions, clicks, spend, conversions`), tổng hợp theo `campaign_id` (total_impressions, total_clicks, total_spend, total_conversions, CTR = clicks/impressions, CPA = spend/conversions), rồi xuất 2 file kết quả:
- `top10_ctr.csv`: 10 campaign có CTR cao nhất.
- `top10_cpa.csv`: 10 campaign có CPA thấp nhất, loại bỏ campaign có `conversions = 0`.

CLI phải chạy được kiểu `python aggregator.py --input ad_data.csv --output results/`. Yêu cầu chính: đúng kết quả, code sạch, xử lý lỗi tốt (file thiếu, dòng hỏng), tối ưu memory cho file 1GB, có test, có README giải thích setup/cách chạy/thư viện dùng/thời gian xử lý/peak memory. Khuyến khích thêm Dockerfile và PROMPTS.md (log prompt AI) nếu dùng AI coding assistant.

Các quyết định đã chốt với người dùng:
- Ngôn ngữ: **Python** (khớp với rule PEP8/black/ruff/type hints/pytest đã đặt trong `CLAUDE.md`).
- Dataset thật đã có sẵn tại: `/var/www/ad_data.csv` (~995MB, đã kiểm tra header đúng schema: `campaign_id,date,impressions,clicks,spend,conversions`).
- Có làm: **Dockerfile** và **PROMPTS.md** (vì đang dùng Claude Code làm AI coding assistant).
- Project hiện chưa phải git repository — cần `git init` trước khi commit/push.
- Hướng kỹ thuật dự kiến: đọc CSV streaming (dòng-theo-dòng) và tổng hợp vào dict theo `campaign_id`, không load toàn bộ file vào RAM — bộ nhớ chỉ tỉ lệ theo số campaign duy nhất, không tỉ lệ theo kích thước file.

## Các bước cần làm

- [ ] Step 1: Khởi tạo cấu trúc project: thư mục package (ví dụ `aggregator/`), `tests/`, `results/`, `requirements.txt` (hoặc `pyproject.toml`), `.gitignore` (loại `ad_data.csv`, `__pycache__/`, `.venv/`, nhưng **không** loại `top10_ctr.csv`/`top10_cpa.csv` vì đây là output cần nộp), README.md khung rỗng.
- [ ] Step 2: Viết module đọc CSV streaming + validate từng dòng (đọc bằng `csv.DictReader`, kiểm tra kiểu dữ liệu của `impressions/clicks/conversions` (int), `spend` (float); dòng thiếu cột/sai kiểu/giá trị âm bất thường thì log warning và skip, không làm crash toàn bộ chương trình).
- [ ] Step 3: Viết module aggregator: dict `campaign_id -> {total_impressions, total_clicks, total_spend, total_conversions}` cộng dồn theo streaming; sau khi đọc hết dữ liệu mới tính `CTR = total_clicks / total_impressions` (tránh chia 0 nếu total_impressions = 0) và `CPA = total_spend / total_conversions` (trả None nếu total_conversions = 0).
- [ ] Step 4: Viết logic chọn top 10: top 10 CTR cao nhất (toàn bộ campaign, sort giảm dần theo CTR) và top 10 CPA thấp nhất (loại các campaign có `total_conversions = 0`, sort tăng dần theo CPA).
- [ ] Step 5: Viết CSV writer xuất đúng cột `campaign_id, total_impressions, total_clicks, total_spend, total_conversions, CTR, CPA` với định dạng số đúng ví dụ trong spec (CTR 4 số thập phân, spend/CPA 2 số thập phân), ghi ra `top10_ctr.csv` và `top10_cpa.csv`.
- [ ] Step 6: Viết CLI entrypoint bằng `argparse`, hỗ trợ đúng cú pháp `python aggregator.py --input ad_data.csv --output results/`; tự tạo thư mục output nếu chưa có; báo lỗi rõ ràng và exit code khác 0 khi file input không tồn tại hoặc không đọc được.
- [ ] Step 7: Viết unit test bằng `pytest` trong `tests/`: tính CTR/CPA đúng, case `conversions = 0` (CPA = None và bị loại khỏi top10_cpa), cộng dồn đúng khi nhiều dòng cùng `campaign_id`, dòng malformed bị skip mà không crash, format output CSV đúng cột/số liệu. Dùng dữ liệu mẫu nhỏ tự tạo, không cần file 1GB thật.
- [ ] Step 8: Chạy thử toàn bộ pipeline trên dataset thật `/var/www/ad_data.csv`, đo processing time và peak memory thực tế (ví dụ `tracemalloc`/`resource.getrusage` hoặc `/usr/bin/time -v`), ghi log kết quả benchmark.
- [ ] Step 9: Review kết quả `top10_ctr.csv` và `top10_cpa.csv` sinh ra từ dataset thật: đúng 10 dòng mỗi file (hoặc ít hơn nếu không đủ campaign hợp lệ cho top10_cpa), đúng cột, không có giá trị bất thường (NaN, âm).
- [ ] Step 10: Viết Dockerfile (base image python slim, copy source, entrypoint chạy `aggregator.py`), build và chạy thử trong container với dataset mount vào để xác nhận hoạt động đúng như chạy local.
- [ ] Step 11: Viết README.md hoàn chỉnh: setup instructions, cách chạy (local + Docker), libraries used, processing time và peak memory đo được ở Step 8, giải thích các quyết định thiết kế không hiển nhiên (vì sao dùng streaming dict + `csv` module thay vì load hết bằng pandas, cách xử lý dòng lỗi, cách tránh chia 0).
- [ ] Step 12: Tạo `PROMPTS.md` ở root repo, dán nguyên văn (không chỉnh sửa/làm sạch) toàn bộ prompt đã dùng khi làm việc với Claude Code cho task này.
- [ ] Step 13: Chuẩn bị submit: `git init` (project hiện chưa phải git repo), commit code + `top10_ctr.csv` + `top10_cpa.csv` + README.md + PROMPTS.md + Dockerfile, push lên GitHub. **Không tự gửi email** — chỉ chuẩn bị, chờ người dùng xác nhận trước khi gửi link repo tới backoffice@flinters.vn.

## Tiêu chí hoàn thành

- CLI chạy đúng cú pháp `python aggregator.py --input <file> --output <dir>`.
- `top10_ctr.csv` và `top10_cpa.csv` đúng logic tính toán và đúng định dạng cột như spec, chạy trên dataset thật `/var/www/ad_data.csv` ra kết quả hợp lý.
- Toàn bộ test `pytest` pass.
- Xử lý được file input thiếu và dòng dữ liệu hỏng mà không crash.
- Bộ nhớ sử dụng không tỉ lệ theo kích thước file 1GB (đã đo và ghi lại peak memory thực tế).
- README.md đầy đủ theo yêu cầu nộp bài (setup, cách chạy, libraries, processing time, peak memory, giải thích quyết định).
- Có Dockerfile chạy được và PROMPTS.md ghi prompt nguyên văn.
