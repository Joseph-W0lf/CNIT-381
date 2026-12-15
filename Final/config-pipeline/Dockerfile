FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --progress-bar off --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "generate.py"]
