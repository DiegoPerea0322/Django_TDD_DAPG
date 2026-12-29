FROM python:3.15-slim

RUN python -m venv /venv
ENV PATH="/venv/bin:$PATH"

RUN pip install "django"

COPY src /src

WORKDIR /src

CMD ["python", "manage.py", "runserver", "0.0.0.0:8888"]
