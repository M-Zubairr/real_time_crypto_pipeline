#  Real-Time Crypto Streaming Data Pipeline

##  Overview

This project implements a production-style **real-time data engineering
pipeline** that ingests streaming crypto price events, performs stateful
windowed aggregations using Apache Spark Structured Streaming, and
persists results into PostgreSQL using idempotent UPSERT logic.

The system demonstrates distributed stream processing, event-driven
architecture, streaming consistency handling, and containerized data
infrastructure.

------------------------------------------------------------------------

##  Architecture

### High-Level Data Flow

Python Producer\
↓\
Apache Kafka (crypto_ticks topic)\
↓\
Spark Structured Streaming\
↓\
1-Minute Tumbling Window Aggregation + Watermark\
↓\
PostgreSQL (UPSERT Sink)

------------------------------------------------------------------------

##  Tech Stack

 
  Layer              Technology                   Purpose
 
  Event Broker       Apache Kafka                 Real-time event
                                                  streaming

  Stream Processing  Apache Spark 3.5             Stateful windowed
                                                  aggregations

  Database           PostgreSQL 16                Analytical storage

  Language           Python 3.11                  Producer & Spark logic

  Orchestration      Docker Compose               Local container
                                                  orchestration
  

##  Project Structure

real_time_crypto_pipeline/ │ ├── docker-compose.yml ├── README.md │ ├──
producer/ │ ├── Dockerfile │ ├── requirements.txt │ └── producer.py │
├── spark/ │ ├── Dockerfile │ └── streaming_job.py │ └── db/ └──
init.sql



##  How the Pipeline Works

### 1️ Producer

A Python-based producer simulates crypto price movements using a
random-walk model and continuously publishes JSON events to Kafka.

Example event:

{ "ts": "2026-02-25T01:55:00Z", "symbol": "BTCUSDT", "price": 5834.28 }



### 2️ Kafka

Kafka acts as the streaming backbone, storing and distributing events
across partitions for scalable processing.

Topic used:

crypto_ticks



### 3️ Spark Structured Streaming

Spark:

-   Reads from Kafka topic `crypto_ticks`
-   Parses JSON payload
-   Applies 2-minute watermark
-   Performs 1-minute tumbling window aggregation per symbol
-   Computes:
    -   avg_price
    -   min_price
    -   max_price
    -   tick_count
    -   std_price



### 4️ PostgreSQL Sink

The sink table uses a composite primary key:

(window_start, symbol)

Streaming writes use UPSERT logic:

ON CONFLICT (window_start, symbol) DO UPDATE

This ensures:

-   Idempotent writes
-   Safe window updates
-   No duplicate key violations



##  Running the Project

### Start the Full Pipeline

docker compose up -d --build


### Create Kafka Topic (First Run Only)

docker exec -it kafka bash

kafka-topics --bootstrap-server localhost:9092 --create --topic
crypto_ticks --partitions 3 --replication-factor 1

Verify:

kafka-topics --bootstrap-server localhost:9092 --list


### Monitor Producer

docker logs -f producer


### Monitor Spark

docker logs -f spark


### Query Aggregated Data

docker exec -it postgres psql -U de_user -d de_db

SELECT \* FROM crypto_1min ORDER BY window_start DESC LIMIT 10;



##  Engineering Decisions

### Why Structured Streaming?

Provides fault-tolerant micro-batch processing and stateful windowing.

### Why Watermark?

Handles late-arriving data and prevents unbounded state growth.

### Why UPSERT Instead of Append?

Windowed aggregations update multiple times before finalization. UPSERT
ensures correctness and consistency.

### Why Dockerized?

Ensures reproducibility and simplified local deployment.



##  Scalability Considerations

This architecture can scale by:

-   Increasing Kafka partitions
-   Running Spark in cluster mode
-   Moving PostgreSQL to managed service (e.g., AWS RDS)
-   Deploying Kafka to MSK
-   Migrating orchestration to Kubernetes



##  Challenges Solved

-   Spark-Kafka connector dependency management
-   Container networking configuration
-   Idempotent streaming writes
-   Primary key conflict handling
-   Streaming lifecycle management



##  Future Improvements

-   Add Schema Registry (Avro)
-   Add Prometheus + Grafana monitoring
-   Implement dead-letter queue
-   Add dbt transformation layer
-   Deploy to AWS (MSK + EMR + RDS)
-   Add CI/CD pipeline


##  What This Project Demonstrates

-   Distributed systems understanding
-   Event-driven data engineering
-   Stateful streaming design
-   Database consistency strategies
-   Containerized infrastructure



##  Author

Muhammad Zubair
Data Engineering Portfolio Project

GitHub: https://github.com/M-Zubairr

