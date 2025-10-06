import logging
from quixstreams import Application
import json

def get_user():
    firstname = input("Firstname: ")
    lastname = input("Lastname: ")
    email = input("Email: ")
    user = {
        "firstname": firstname,
        "lastname": lastname,
        "email": email
    }
    return user
    


def main():
    app = Application(broker_address="localhost:9092", loglevel="DEBUG")

    with app.get_producer() as producer:
        while True:
            user = get_user()
            logging.debug("Registered user: %s", user)
            producer.produce(
                topic="register_user",
                key="London",
                value=json.dumps(user),
            )
            logging.info("Produced.")
            

if __name__ == "__main__":
    logging.basicConfig(level="DEBUG")
    main()




