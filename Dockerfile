FROM python:3.11-slim

WORKDIR /app

COPY aggregator.py .
COPY core/ core/

ENTRYPOINT ["python", "aggregator.py"]
CMD ["--input", "/data/ad_data.csv", "--output", "/data/results"]
