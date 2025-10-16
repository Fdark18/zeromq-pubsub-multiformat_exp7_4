import zmq
import time
import json
import person_pb2

def create_people():
    """Create the 3 people with their data"""
    people = []

    # Pessoa 1: Rickelme G Dias - 224276
    person1 = person_pb2.Person()
    person1.name = "Rickelme G Dias"
    person1.height = 1.75
    person1.luck_numbers.extend([2, 2, 4, 2, 7, 6])
    people.append(person1)

    # Pessoa 2: Rafael Rocha Leite - 222469
    person2 = person_pb2.Person()
    person2.name = "Rafael Rocha Leite"
    person2.height = 1.80
    person2.luck_numbers.extend([2, 2, 2, 4, 6, 9])
    people.append(person2)

    # Pessoa 3: Jhonatan Frossard - 200304
    person3 = person_pb2.Person()
    person3.name = "Jhonatan Frossard"
    person3.height = 1.78
    person3.luck_numbers.extend([2, 0, 0, 3, 0, 4])
    people.append(person3)

    return people

def person_to_dict(person):
    """Convert a protobuf Person to a dictionary for JSON serialization"""
    return {
        "name": person.name,
        "height": person.height,
        "luck_numbers": list(person.luck_numbers)
    }

def main():
    # Create ZMQ context and PUB socket
    context = zmq.Context()
    socket = context.socket(zmq.PUB)
    socket.bind("tcp://*:5556")

    print("Server iniciado. Publicando pessoas nos canais 'json' e 'protob'...")
    print("Aguardando conexão dos clientes...")
    time.sleep(1)  # Give time for subscribers to connect

    # Create the 3 people
    people = create_people()

    # Cyclic publishing
    index = 0
    try:
        while True:
            person = people[index]

            # Send on JSON channel (multipart: topic + payload)
            json_payload = json.dumps(person_to_dict(person))
            socket.send_multipart([b"json", json_payload.encode('utf-8')])
            print(f"Enviado no canal JSON: {person.name}")

            # Send on protob channel (multipart: topic + payload)
            protob_payload = person.SerializeToString()
            socket.send_multipart([b"protob", protob_payload])
            print(f"Enviado no canal PROTOB: {person.name}")

            print()

            # Move to next person (cyclic)
            index = (index + 1) % len(people)

            # Wait 1 second
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nServidor encerrado.")
    finally:
        socket.close()
        context.term()

if __name__ == "__main__":
    main()
