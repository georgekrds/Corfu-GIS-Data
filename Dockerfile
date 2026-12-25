FROM python:3.12-slim
WORKDIR /repo
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
ENV PYTHONDONTWRITEBYTECODE=1
CMD ["sh", "-c", "python scripts/check.py && python scripts/export.py"]
