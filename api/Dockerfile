FROM python:3.10

WORKDIR /app

RUN pip install flask flask-cors

COPY server.py .

CMD ["python", "server.py"]