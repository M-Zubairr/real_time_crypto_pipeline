FROM apache/spark:3.5.0

USER root
WORKDIR /app

RUN pip install pyspark psycopg2-binary

ADD https://jdbc.postgresql.org/download/postgresql-42.7.3.jar /opt/spark/jars/

COPY streaming_job.py .

CMD ["/opt/spark/bin/spark-submit", "--packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0", "/app/streaming_job.py"]