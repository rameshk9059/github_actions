FROM python:3.12-slim
WORKDIR /app
RUN python -m pip install --no-cache-dir --upgrade pip setuptools
COPY src/ ./src/
CMD ["python", "src/app.py"]
