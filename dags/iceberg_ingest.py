from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from datetime import datetime

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
}

with DAG(
    dag_id='iceberg_ingest',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False,
) as dag:
    
  
    ingest_to_iceberg = SparkSubmitOperator(
        task_id='ingest_to_iceberg',
        application='/opt/spark/jobs/ingest_to_iceberg.py',
        conn_id='spark_default',
        verbose=True,
        spark_binary='/opt/spark/bin/spark-submit',
        conf={
            "spark.master": "spark://spark:7077",
            "spark.executor.memory": "1g",
            "spark.executor.cores": "1",
            "spark.driver.memory": "1g",
            "spark.executor.instances": "1",
            "spark.sql.catalog.local": "org.apache.iceberg.spark.SparkCatalog",
            "spark.sql.catalog.local.type": "hadoop",
            "spark.sql.catalog.local.warehouse": "s3a://warehouse/",
            "spark.sql.warehouse.dir": "s3a://warehouse/",
            "spark.hadoop.fs.s3a.impl": "org.apache.hadoop.fs.s3a.S3AFileSystem",
            "spark.hadoop.fs.s3a.access.key": "s3admin",
            "spark.hadoop.fs.s3a.secret.key": "s3admin",
            "spark.hadoop.fs.s3a.endpoint": "http://seaweedfs:8333",
            "spark.hadoop.fs.s3a.path.style.access": "true",
            "spark.hadoop.fs.s3a.connection.ssl.enabled": "false",
            # Habilitando o Multipart e o Block Size na DAG!
            "spark.hadoop.fs.s3a.multipart.uploads.enabled": "true",
            "spark.hadoop.fs.s3a.block.size": "33554432",
            "spark.hadoop.fs.s3a.multipart.size": "10485760",
            # Otimizações de rede
            "spark.hadoop.fs.s3a.connection.timeout": "100000",
            "spark.hadoop.fs.s3a.socket.timeout": "100000",
            "spark.hadoop.fs.s3a.max.retries": "4",
            "spark.hadoop.fs.s3a.retry.limit": "4",
            "spark.hadoop.fs.s3a.attempts.maximum": "5",
            "spark.hadoop.fs.s3a.aws.credentials.provider": "org.apache.hadoop.fs.s3a.SimpleAWSCredentialsProvider",
            "spark.driver.extraClassPath": "/opt/spark/jars/*",
            "spark.executor.extraClassPath": "/opt/spark/jars/*"
        },
        #jars="/opt/spark/external-jars/iceberg-spark-runtime-3.5_2.12-1.5.0.jar,/opt/spark/external-jars/hadoop-aws-3.3.6.jar,/opt/spark/external-jars/aws-java-sdk-bundle-1.12.367.jar",
        deploy_mode="client"
    )

