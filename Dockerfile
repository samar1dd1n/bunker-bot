FROM python:3.12-slim

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 TZ=Asia/Tashkent

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app
COPY webapp ./webapp
RUN mkdir -p /app/data

EXPOSE 8000
# Diqqat: xonalar xotirada saqlanadi, shuning uchun faqat 1 ta worker!
# --forwarded-allow-ips: port faqat 127.0.0.1 da ochiq, Nginx'dan kelgan haqiqiy IP'ga ishonamiz
# --ws-max-size: bitta WebSocket xabari 64 KB dan oshmasin (spamdan himoya)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1", \
     "--proxy-headers", "--forwarded-allow-ips", "*", "--ws-max-size", "65536"]
