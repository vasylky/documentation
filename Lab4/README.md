# Лабораторна 4 — GoF Strategy

Варіант **20**: Film Locations in San Francisco
(`https://data.sfgov.org/Culture-and-Recreation/Film-Locations-in-San-Francisco/yitu-d5am`).

## Що робить

1. `DatasetReader` завантажує дані з SODA API і зберігає у `data/film_locations.json`.
2. `OutputStrategy` (паттерн **Стратегія**) виводить дані у одне з трьох сховищ:
   - `console` — друк у термінал
   - `kafka` — публікація в топік
   - `redis` — `SET` пар ключ→JSON
3. Перемикання між сховищами — **тільки через `config.yaml`**, код не змінюється.

## Структура

```
Lab4/
├── config.yaml              # тут перемикається стратегія
├── main.py                  # точка входу
├── dataset_reader.py        # вичитка з API + збереження у файл
├── strategies/
│   ├── base.py              # абстрактна OutputStrategy
│   ├── console_strategy.py
│   ├── kafka_strategy.py
│   ├── redis_strategy.py
│   └── factory.py           # створює стратегію за конфігом
├── docker-compose.yml       # Kafka + Redis + UI
└── requirements.txt
```

## Запуск

```bash
# 1. Інфраструктура (Kafka + Redis)
docker compose up -d

# 2. Залежності Python
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 3. Запуск (стратегія береться з config.yaml)
python main.py
```

## Перемикання стратегії

Відредагувати `config.yaml`, поле `output.strategy`:

```yaml
output:
  strategy: console   # console | kafka | redis
```

Зміна коду не потрібна — фабрика `strategies.build_strategy` створює відповідний об'єкт.

## Перевірка результату

- **Console** — записи друкуються одразу в термінал.
- **Kafka UI** — http://localhost:8080 → топік `film-locations`.
- **Redis Commander** — http://localhost:8081 → ключі `film:0`, `film:1`, …

Або через CLI:

```bash
# Redis
docker exec -it lab4-redis redis-cli KEYS 'film:*'
docker exec -it lab4-redis redis-cli GET 'film:0'

# Kafka
docker exec -it lab4-kafka /opt/bitnami/kafka/bin/kafka-console-consumer.sh \
  --bootstrap-server localhost:9092 --topic film-locations --from-beginning
```
