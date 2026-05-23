FROM python:3.11-slim

WORKDIR /app

COPY . .

RUN pip install flask gunicorn ddtrace

EXPOSE 5050

CMD ["ddtrace-run","gunicorn","-w","2","-b","0.0.0.0:5050","app:app"]
