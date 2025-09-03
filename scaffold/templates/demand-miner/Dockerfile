FROM python:3.11-slim
WORKDIR /app
COPY src/ ./src/
RUN pip install --no-cache-dir fastapi uvicorn pydantic
EXPOSE 7082
CMD ["uvicorn", "src.health:app", "--host", "0.0.0.0", "--port", "7082"]
