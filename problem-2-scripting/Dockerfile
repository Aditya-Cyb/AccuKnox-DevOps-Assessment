FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY system_health_monitor.py .
COPY application_health_checker.py .

RUN mkdir -p logs

CMD ["python", "system_health_monitor.py"]