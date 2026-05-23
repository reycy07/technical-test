FROM python:3.11-slim

WORKDIR /app

COPY etl/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY etl ./etl
COPY sql ./sql

WORKDIR /app/etl

CMD ["python", "src/pipeline.py"]
