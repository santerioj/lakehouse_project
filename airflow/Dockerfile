FROM apache/airflow:2.8.1
COPY dags/ /opt/airflow/dags/
COPY requirements.txt .
RUN pip3 install --no-cache-dir -r requirements.txt
RUN pip3 install psycopg2-binary

