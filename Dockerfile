FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y git nano && rm -rf /var/lib/apt/lists/*

COPY requirements-dev.txt .

RUN pip install --no-cache-dir -r requirements-dev.txt

# Copy the rest of the application code
COPY . .

# tail the log file to keep the container running
CMD ["sh", "-c", "python main.py && tail -f /dev/null"]

#CMD ["python", "main.py"]