FROM python:3.11-slim

WORKDIR /app

# System dependencies (for matplotlib)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy project metadata first (better caching)
COPY pyproject.toml README.md ./

# Install dependencies from pyproject.toml
RUN pip install --no-cache-dir .

# Copy application code
COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
