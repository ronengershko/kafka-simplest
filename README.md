# Simple Kafka Python Demo

This project has:
- `producer.py`: sends one message to Kafka
- `consumer.py`: reads messages and prints them
- `docker-compose.yml`: runs a single local Kafka broker

## 1) Start Kafka

```bash
docker compose up -d
```

Wait ~10-20 seconds for Kafka to boot.

## 2) Install Python dependency

```bash
python3 -m pip install -r requirements.txt
```

## 3) Run consumer (terminal 1)

```bash
python3 consumer.py
```

## 4) Send a message (terminal 2)

```bash
python3 producer.py
```

Type a message and press Enter. You should see it printed by the consumer.

## 5) Stop Kafka

```bash
docker compose down
```
