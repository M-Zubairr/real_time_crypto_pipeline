import psycopg2

def write_postgres(batch_df, batch_id):

    rows = batch_df \
        .withColumn("window_start", col("window.start")) \
        .withColumn("window_end", col("window.end")) \
        .drop("window") \
        .collect()

    conn = psycopg2.connect(
        host="postgres",
        port="5432",
        database="de_db",
        user="de_user",
        password="de_pass"
    )

    cur = conn.cursor()

    for row in rows:
        cur.execute("""
            INSERT INTO crypto_1min
            (window_start, window_end, symbol,
             avg_price, min_price, max_price,
             tick_count, std_price)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            ON CONFLICT (window_start, symbol)
            DO UPDATE SET
                avg_price = EXCLUDED.avg_price,
                min_price = EXCLUDED.min_price,
                max_price = EXCLUDED.max_price,
                tick_count = EXCLUDED.tick_count,
                std_price = EXCLUDED.std_price;
        """, (
            row["window_start"],
            row["window_end"],
            row["symbol"],
            row["avg_price"],
            row["min_price"],
            row["max_price"],
            row["tick_count"],
            row["std_price"],
        ))

    conn.commit()
    cur.close()
    conn.close()