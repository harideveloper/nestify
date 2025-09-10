FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt /app/
RUN pip install --upgrade pip
RUN pip install -r requirements.txt
COPY . /app/
ARG APP_PORT=8080
EXPOSE $APP_PORT
CMD streamlit run main.py --server.port=$APP_PORT --server.address=0.0.0.0
