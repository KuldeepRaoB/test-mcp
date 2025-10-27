# Stage 1: Build
FROM python:3.10-slim as builder

WORKDIR /app

# Install Poetry
RUN python -m pip install --upgrade pip && pip install poetry

# Copy project files
COPY pyproject.toml poetry.lock ./
RUN poetry export -f requirements.txt --without-hashes > requirements.txt

# Install dependencies
RUN python -m pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Stage 2: Runtime
FROM python:3.10-slim

WORKDIR /app

# Copy dependencies from builder stage
COPY --from=builder /app/requirements.txt requirements.txt
RUN python -m pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY --from=builder /app /app

# Expose port and set entrypoint
EXPOSE 5000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "5000"]