CREATE TABLE IF NOT EXISTS weather_events (
  id BIGSERIAL PRIMARY KEY,
  recorded_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  station_id INT NOT NULL,
  temperature_c NUMERIC(5,2) NOT NULL,
  humidity_pct NUMERIC(5,2) NOT NULL,
  pressure_hpa NUMERIC(6,2) NOT NULL,
  wind_speed_mps NUMERIC(5,2) NOT NULL,
  wind_dir_deg INT NOT NULL,
  condition TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_weather_events_time
  ON weather_events (recorded_at);

CREATE INDEX IF NOT EXISTS idx_weather_events_station
  ON weather_events (station_id);
