FROM python:3.12-slim
WORKDIR /app
RUN python -m pip install --no-cache-dir --upgrade pip
COPY src/ ./src/
CMD ["python", "src/app.py"]
