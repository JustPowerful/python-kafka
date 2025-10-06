from quixstreams import Application

app = Application(
    broker_address="localhost:9092",
    consumer_group="my_consumer_group",
)

def handle_message(message):
    print(f"Received message: {message.value()}")

with app.get_consumer() as consumer:
    consumer.subscribe(["register_user"])
    while True:
        msg = consumer.poll(timeout=1.0)
        if msg is None:
            continue
        if msg.error():
            print(f"Consumer error: {msg.error()}")
            continue

        print(f"Received message: {msg.value().decode('utf-8')}")