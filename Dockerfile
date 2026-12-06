FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN mkdir -p data logs tmp
EXPOSE 8080
# One worker: the app reads/writes CSVs, so parallel workers could clobber each other.
# Long timeout: "Fetch Latest Prices" calls the API once per ticker (30s timeout each).
CMD ["gunicorn", "-b", "0.0.0.0:8080", "--workers", "1", "--timeout", "300", "flask_app:app"]
