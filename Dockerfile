FROM python:3.12.3-slim-bullseye

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

RUN pip install poetry

COPY . /app

WORKDIR /app

ENV PYTHONPATH=src

RUN poetry install

CMD ["poetry", "run", "uvicorn", "src.main:app", "--port", "8000", "--host", "0.0.0.0", "--reload"]

EXPOSE 8000
