FROM python:3.14-slim
WORKDIR /app
RUN useradd --create-home --uid 10001 app
COPY main.py ./main.py
USER 10001
EXPOSE 8080
HEALTHCHECK --interval=10s --timeout=3s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health', timeout=2)" || exit 1
CMD ["python", "main.py"]
