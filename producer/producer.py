import json
import random
import time
from datetime import datetime, timezone

from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="kafka:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

symbols = ["BTCUSDT", "ETHUSDT"]
prices = {s: random.uniform(1000, 50000) for s in symbols}

print("Producer started...")

while True:
    for s in symbols:
        prices[s] *= (1 + random.uniform(-0.002, 0.002))
        event = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "symbol": s,
            "price": round(prices[s], 2)
        }
        producer.send("crypto_ticks", event)
        print(event)

    producer.flush()
    time.sleep(1)