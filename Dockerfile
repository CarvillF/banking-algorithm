FROM python:3.12-slim

WORKDIR /app

COPY banker.py .

CMD ["py", "banker.py", "--help"]
