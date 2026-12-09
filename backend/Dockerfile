FROM python:3.13-slim AS app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

FROM app AS smoke-test
LABEL org.opencontainers.image.source="https://github.com/IlviVelaj-ENG/kursi"
CMD ["python", "-m", "tests.smoke"]

FROM app AS backend
EXPOSE 8000

CMD ["sh", "-c", "python manage.py migrate --noinput && python manage.py runserver 0.0.0.0:8000"]
