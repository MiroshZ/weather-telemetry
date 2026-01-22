# SQL-запросы Redash — Система погодной телеметрии

Данный файл содержит SQL-запросы, используемые для построения
аналитических визуализаций и дашборда в Redash
в рамках проекта «Система погодной телеметрии».

Данные генерируются в реальном времени Python-сервисом
и сохраняются в базе данных PostgreSQL.

Все визуализации создаются через веб-интерфейс Redash
на основе приведённых ниже запросов.

---

## Основные аналитические запросы

Ниже приведён набор SQL-запросов, используемых для построения
основных визуализаций дашборда.

Каждый запрос выполняется отдельно в Redash
и используется для соответствующей визуализации.

```sql
-- 1. Средняя температура во времени
-- Используется для линейного графика динамики температуры

SELECT
  date_trunc('minute', recorded_at) AS minute,
  AVG(temperature_c) AS avg_temperature
FROM weather_events
GROUP BY minute
ORDER BY minute;


-- 2. Распределение погодных условий
-- Используется для столбчатой или круговой диаграммы

SELECT
  condition,
  COUNT(*) AS events_count
FROM weather_events
GROUP BY condition
ORDER BY events_count DESC;


-- 3. Средняя скорость ветра по погодным условиям
-- Используется для столбчатой диаграммы

SELECT
  condition,
  AVG(wind_speed_mps) AS avg_wind_speed
FROM weather_events
GROUP BY condition
ORDER BY avg_wind_speed DESC;


-- 4. Среднее атмосферное давление во времени
-- Используется для линейного графика

SELECT
  date_trunc('minute', recorded_at) AS minute,
  AVG(pressure_hpa) AS avg_pressure
FROM weather_events
GROUP BY minute
ORDER BY minute;
