FROM python:3.11-slim

WORKDIR /app/backend

# Copy only backend code - no frontend needed (pure API server)
COPY backend/ .

RUN pip install --no-cache-dir -r requirements.txt

ENV PYTHONPATH=/app/backend

EXPOSE 5000

CMD ["python", "app.py"]
