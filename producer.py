from kafka import KafkaProducer

topic = "demo-topic"
msg = input("Message to send: ").strip() or "hello kafka"

producer = KafkaProducer(bootstrap_servers="localhost:9092")
producer.send(topic, msg.encode("utf-8"))
producer.flush()
print(f"Sent to {topic}: {msg}")
