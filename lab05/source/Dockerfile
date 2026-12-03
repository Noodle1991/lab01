FROM python:3.11-slim AS builder

WORKDIR /hello
COPY requirements.txt .
RUN pip wheel --wheel-dir=/wheels -r requirements.txt

FROM python:3.11-slim

WORKDIR /hello
COPY --from=builder /wheels /wheels
COPY requirements.txt .

RUN pip install --no-index --find-links=/wheels -r requirements.txt

COPY typersteel.py .

ENV PYTHONUNBUFFERED=1

RUN groupadd --system app && \
    useradd --system --gid app --no-create-home app

USER app

CMD ["python", "typersteel.py", "Stanislav"]
