# PROMPTS.md

Các prompt dưới đây được dán nguyên văn, không chỉnh sửa, theo đúng thứ tự đã dùng với Claude Code (Sonnet 5) trong quá trình thực hiện challenge FV-SEC001. Các câu trả lời cho câu hỏi trắc nghiệm dạng UI (chọn option) không được liệt lại ở đây vì không phải prompt dạng văn bản tự do.

---

### Prompt 1

```
từ repo https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
tôi muốn tải skill này về project local hiện tại để có thể sử dụng được ở project local
hãy tải giúp tôi
```

### Prompt 2

```
từ skill-creator tạo giúp tôi 1 skill để phân tích yêu cầu, vạch ra các step cần làm, cho nó vào 1 file .md
1 skill check list để sau khi làm xong thì sẽ review lại các step trong file md trên , đánh giá các step đã làm xong xong hay chưa
```

### Prompt 3

```
tạo rule để code Python, áp dụng cho toàn project
```

### Prompt 4

```
/var/www/ad_data.csv
```

(Trả lời cho câu hỏi của Claude về đường dẫn dataset thật trên máy, dùng để lập kế hoạch benchmark.)

### Prompt 5

```
hãy đọc spec dưới đây, sử dụng skill task-planner để phân tích spec
FV-SEC001 - Software Engineer Challenge — Ad Performance Aggregator
Introduction
This is a data processing challenge for Developer candidates applying to our company.
You will work with a large CSV dataset (~1GB) containing advertising performance records.

The goal is to evaluate your ability to write clean code, handle large datasets efficiently, optimize performance/memory usage, and design a robust data-processing workflow.

Input Data
Download the Dataset
Download the ad_data.csv.zip file from this repository folder
Unzip it to get the ad_data.csv file (~1GB)
Use this CSV file for your solution
# Example: Unzip the file
unzip ad_data.csv.zip
CSV Schema
Column	Type	Description
campaign_id	string	Campaign ID
date	string	Date in YYYY-MM-DD format
impressions	integer	Number of impressions
clicks	integer	Number of clicks
spend	float	Advertising cost (USD)
conversions	integer	Number of conversions
Example:
campaign_id	date	impressions	clicks	spend	conversions
CMP001	2025-01-01	12000	300	45.50	12
CMP002	2025-01-01	8000	120	28.00	4
CMP001	2025-01-02	14000	340	48.20	15
CMP003	2025-01-01	5000	60	15.00	3
CMP002	2025-01-02	8500	150	31.00	5
🎯 Task Requirements
You must build a console application (CLI) in any programming language (Python, NodeJS, Go, Java, Rust, etc.) that processes the CSV file and produces aggregated analytics.

1. Aggregate data by campaign_id
For each campaign_id, compute:

total_impressions
total_clicks
total_spend
total_conversions
CTR = total_clicks / total_impressions
CPA = total_spend / total_conversions
If conversions = 0, ignore or return null for CPA
2. Generate two result lists
A. Top 10 campaigns with the highest CTR
Output as CSV format.

Expected output format (top10_ctr.csv):

campaign_id	total_impressions	total_clicks	total_spend	total_conversions	CTR	CPA
CMP042	125000	6250	12500.50	625	0.0500	20.00
CMP015	340000	15300	30600.25	1530	0.0450	20.00
CMP008	890000	35600	71200.75	3560	0.0400	20.00
CMP023	445000	15575	31150.00	1557	0.0350	20.00
CMP031	670000	20100	40200.50	2010	0.0300	20.00
B. Top 10 campaigns with the lowest CPA
Output as CSV format. Exclude campaigns with zero conversions.

Expected output format (top10_cpa.csv):

campaign_id	total_impressions	total_clicks	total_spend	total_conversions	CTR	CPA
CMP007	450000	13500	13500.00	1350	0.0300	10.00
CMP019	780000	23400	23400.00	2340	0.0300	10.00
CMP033	290000	8700	10440.00	870	0.0300	12.00
CMP012	560000	16800	21840.00	1680	0.0300	13.00
CMP025	320000	9600	13440.00	960	0.0300	14.00
3. Technical Requirements
The file is large (~1GB).
Your solution must handle large datasets efficiently with good performance and memory optimization.
The program should be runnable via CLI, for example: python aggregator.py --input ad_data.csv --output results/
📬 Submission Instructions
Please submit your GitHub repository link via email to: backoffice@flinters.vn

Your repository should include:

Source code in a GitHub repository
Output result files:
top10_ctr.csv
top10_cpa.csv
A README.md including:
Setup instructions
How to run the program
Libraries used
Processing time for the 1GB file
Peak memory usage (if measured)
(Optional but recommended)
Dockerfile
Benchmark logs
(If used) PROMPTS.md — see AI Coding Assistants section below
✅ Code Quality Expectations
Please write your code carefully. We expect:

Correct results — output must match expected values precisely
Clean, readable code — meaningful names, consistent style, no dead code or commented-out blocks
Error handling — handle missing files, malformed rows, and edge cases gracefully
Performance awareness — the input is ~1GB; your solution must be memory-efficient
Tests — include tests to verify your solution's correctness
Documented decisions — briefly explain non-obvious choices in your README
🤖 AI Coding Assistants
We encourage you to use AI coding assistants such as GitHub Copilot, Claude (Cursor AI, Cline), ChatGPT, or any other AI tools you prefer!

If you use AI coding assistants:
Please include a PROMPTS.md file in the root of your repository. This helps us understand:

How you break down problems
Your communication with AI tools
Your problem-solving approach
Requirements for PROMPTS.md:

Must be a file named exactly PROMPTS.md (no other format accepted)
Paste your prompts as-is — raw, unedited, exactly as you typed them
Do not clean up, polish, or rewrite your prompts before submitting
This is not mandatory but highly valued as it demonstrates your ability to effectively leverage modern development tools.
```

### Prompt 6

```
hãy triển khai theo các step trong plan
```

### Prompt 7

```
chuyển tất cả comment code sang tiếng ANh, các dòng logger sang tiếng anh

```

### Prompt 8

```
cập nhật lại README.md, chỉ cần hướng dẫn cài đặt, chạy, test thông qua docker
```
