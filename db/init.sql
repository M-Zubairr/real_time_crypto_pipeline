CREATE TABLE IF NOT EXISTS crypto_1min (
  window_start TIMESTAMP NOT NULL,
  window_end   TIMESTAMP NOT NULL,
  symbol       TEXT NOT NULL,
  avg_price    DOUBLE PRECISION,
  min_price    DOUBLE PRECISION,
  max_price    DOUBLE PRECISION,
  tick_count   BIGINT,
  std_price    DOUBLE PRECISION,
  PRIMARY KEY (window_start, symbol)
);