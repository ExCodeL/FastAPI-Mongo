FROM python:3.11-slim

RUN pip install --no-cache-dir poetry==1.8.3

WORKDIR /my-clean-DI

COPY pyproject.toml poetry.lock ./

COPY . .


RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi

EXPOSE 8000

ENV PYTHONPATH=/my-clean-DI/app

CMD ["poetry", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
