from kafka import KafkaConsumer

topic = "demo-topic"
consumer = KafkaConsumer(
    topic,
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    group_id="demo-group",
)

print(f"Listening on {topic}...")
for msg in consumer:
    print(msg.value.decode("utf-8"))
