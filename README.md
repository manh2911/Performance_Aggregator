# Ad Performance Aggregator

CLI xử lý file CSV lớn (~1GB) chứa dữ liệu hiệu suất quảng cáo, tổng hợp theo `campaign_id` và xuất ra 2 danh sách: top 10 campaign có CTR cao nhất, top 10 campaign có CPA thấp nhất.

## Cấu trúc project

```
Performance_Aggregator/
├── aggregator.py          CLI entrypoint (argparse) — điều phối luồng đọc → aggregate → rank → ghi CSV
├── core/
│   ├── reader.py           Đọc CSV theo kiểu streaming + validate từng dòng, bỏ qua dòng lỗi
│   ├── models.py           CampaignStats: dataclass giữ số liệu tổng hợp theo campaign_id, tính CTR/CPA
│   ├── aggregator.py       Cộng dồn các dòng đã đọc vào dict theo campaign_id
│   ├── rankings.py         Chọn top N theo CTR cao nhất / CPA thấp nhất
│   └── writer.py           Ghi kết quả ra CSV đúng cột/định dạng theo spec
├── tests/                  Unit test (pytest) cho từng module ở trên
├── results/                Output thật: top10_ctr.csv, top10_cpa.csv (sinh ra từ ad_data.csv)
├── requirements-dev.txt    Dependency chỉ dùng lúc phát triển: pytest, black, ruff — không cần để chạy chương trình
├── Dockerfile              Đóng gói chương trình thành image runtime, không kèm dataset/test
├── README.md               Tài liệu chính: setup, cách chạy, benchmark, quyết định thiết kế
├── PROMPTS.md              Log nguyên văn các prompt đã dùng với AI assistant (yêu cầu của spec FV-SEC001)
├── CLAUDE.md               Coding rule Python cho AI assistant khi làm việc trong project này
└── .claude/                Skill/plan nội bộ dùng bởi Claude Code — không phải deliverable của challenge
```

`results/top10_ctr.csv` và `results/top10_cpa.csv` có 7 cột giống nhau: `campaign_id`, `total_impressions`, `total_clicks`, `total_spend`, `total_conversions` (4 số cộng dồn theo campaign), `CTR` (= total_clicks/total_impressions, 4 chữ số thập phân) và `CPA` (= total_spend/total_conversions, 2 chữ số thập phân, để trống nếu campaign có 0 conversions/0 impressions).

## Setup

Yêu cầu duy nhất: **Docker**. Không cần cài Python/pip gì trên máy host — chương trình chạy hoàn toàn trong container.

```bash
git clone <repo-url>
cd Performance_Aggregator
docker build -t ad-aggregator .
```

## Cách chạy

```bash
docker run --rm \
  -v /path/to/ad_data.csv:/data/ad_data.csv:ro \
  -v /path/to/results:/data/results \
  ad-aggregator --input /data/ad_data.csv --output /data/results
```

- Đổi phần bên trái mỗi dấu `:` thành path thật trên máy host (file dataset và thư mục muốn nhận output); phần bên phải giữ nguyên vì phải khớp với `--input`/`--output` truyền vào cuối lệnh.
- Có thể đổi số lượng campaign lấy ra bằng cách thêm `--top N` vào cuối lệnh (mặc định 10).
- Đã build và chạy thật image này trên dataset thật (26.8 triệu dòng, ~995MB) — xem số liệu thời gian/memory ở mục dưới.

## Chạy test

Image chính (`ad-aggregator`) không chứa `pytest` (đây là image runtime, không phải image dev). Chạy test bằng cách mount source vào một container Python sạch rồi cài dev dependency tạm thời:

```bash
docker run --rm -v "$(pwd)":/app -w /app python:3.11-slim \
  bash -c "pip install -q -r requirements-dev.txt && pytest tests/ -v"
```

Đã xác nhận chạy thật: toàn bộ 19 test pass (pytest 9.1.1, Python 3.11). Lưu ý: vì container chạy bằng user root, các thư mục cache (`.pytest_cache/`, `__pycache__/`) sinh ra trong lúc test có thể thuộc quyền sở hữu root trên máy host — xoá bằng chính container đó nếu cần:

```bash
docker run --rm -v "$(pwd)":/app -w /app python:3.11-slim \
  rm -rf .pytest_cache __pycache__ core/__pycache__ tests/__pycache__
```

Cả 2 thư mục cache này đã có trong `.gitignore` nên không ảnh hưởng tới git dù có sinh ra.

## Libraries used

- Chương trình chính: chỉ dùng Python standard library (`csv`, `argparse`, `dataclasses`, `logging`, `pathlib`) — không có dependency runtime nào khác.
- Dev tools (không bắt buộc để chạy, chỉ để phát triển): `pytest`, `black`, `ruff` — xem `requirements-dev.txt`.

## Processing time & peak memory (đo trên dataset thật)

Đo trên file `ad_data.csv` thật: 26,843,545 dòng dữ liệu (~995MB), 50 campaign_id duy nhất.

**Chạy trong Docker** (image `python:3.11-slim`, đo bằng `docker stats` lấy mẫu suốt quá trình chạy) — cách chạy chính thức của repo:
- Processing time: ~146–150 giây.
- Memory ổn định suốt quá trình: ~14.3 MB.

**Đối chiếu thêm — chạy trực tiếp bằng Python 3.8.10 trên máy dev** (`/usr/bin/time -v`, cùng code, không qua container):
- Processing time: ~156 giây, CPU ~99% (single-threaded, không có I/O chờ đáng kể).
- Peak memory (Maximum resident set size): ~12.6 MB.
- Output CSV khớp byte-for-byte với output sinh ra từ Docker.

Máy đo: Linux, single core. Thời gian thực tế có thể khác trên máy khác tùy CPU/tốc độ đĩa. Cả hai cách đo đều xác nhận: bộ nhớ sử dụng gần như không đổi bất kể kích thước file input, vì thuật toán chỉ giữ trạng thái tổng hợp theo số `campaign_id` duy nhất (50 campaign), không load dữ liệu thô vào RAM.

## Quyết định thiết kế đáng chú ý

- **Streaming, không load cả file vào RAM**: đọc CSV bằng `csv.DictReader` theo từng dòng (generator), cộng dồn trực tiếp vào một `dict[campaign_id -> CampaignStats]`. Bộ nhớ sử dụng tỉ lệ theo **số campaign_id duy nhất**, không tỉ lệ theo kích thước file — đây là lý do peak memory chỉ ~12.6MB dù input gần 1GB. Nếu số lượng campaign_id thực tế lên tới hàng triệu, cách này vẫn ổn vì mỗi entry aggregate chỉ nặng vài chục byte.
- **Cộng dồn `spend` ở đơn vị cent (int) thay vì float**: cộng hàng chục triệu số float trực tiếp có thể tích lũy sai số làm sai lệch tổng ở các chữ số cuối. Parse `spend` thành số cent (`round(spend * 100)`) ngay khi đọc, cộng dồn bằng số nguyên, chỉ quy đổi lại về USD lúc hiển thị — loại bỏ hoàn toàn sai số cộng dồn.
- **Dòng dữ liệu lỗi bị skip có log warning, không làm crash toàn chương trình**: thiếu cột, sai kiểu dữ liệu, `campaign_id` rỗng, hoặc giá trị âm bất thường đều bị bỏ qua và ghi log ra stderr (kèm số dòng), để người dùng biết dữ liệu có vấn đề mà vẫn xử lý được phần còn lại của file.
- **Loại trừ campaign không tính được chỉ số**: campaign có `total_impressions = 0` bị loại khỏi bảng CTR (không có CTR); campaign có `total_conversions = 0` bị loại khỏi bảng CPA theo đúng yêu cầu spec, nhưng vẫn xuất hiện trong bảng CTR với cột `CPA` để trống.
- **Không dùng pandas**: với bài toán chỉ cần cộng dồn theo nhóm và không cần các phép biến đổi dữ liệu phức tạp, `csv` module streaming cho memory thấp hơn nhiều so với đọc bằng pandas (dù có `chunksize`), và tránh thêm dependency ngoài không cần thiết.
