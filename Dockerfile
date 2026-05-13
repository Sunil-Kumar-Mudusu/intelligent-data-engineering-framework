FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY examples/ ./examples/
COPY tests/ ./tests/
COPY pyproject.toml .

ENV PYTHONPATH=/app/src

CMD ["python", "examples/sample_pipeline.py"]
