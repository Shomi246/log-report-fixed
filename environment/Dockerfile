FROM python:3.13-slim-bookworm@sha256:0ab32a3ab94fdb193bbac2c7590aa0095a942d8618bf2176190b157fdbf33c34

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
