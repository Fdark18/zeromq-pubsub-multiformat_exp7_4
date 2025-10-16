import zmq
import person_pb2

def main():
    # Create ZMQ context and SUB socket
    context = zmq.Context()
    socket = context.socket(zmq.SUB)
    socket.connect("tcp://localhost:5556")

    # Subscribe to the 'protob' topic
    socket.setsockopt_string(zmq.SUBSCRIBE, "protob")

    print("Cliente PROTOBUF conectado. Aguardando mensagens no canal 'protob'...\n")

    try:
        while True:
            # Receive multipart message
            topic, payload = socket.recv_multipart()

            # Deserialize protobuf message
            person = person_pb2.Person()
            person.ParseFromString(payload)

            # Print the person information
            print(f"Nome: {person.name}")
            print(f"Altura: {person.height}")
            print(f"Sorte: {list(person.luck_numbers)}\n")

    except KeyboardInterrupt:
        print("\nCliente PROTOBUF encerrado.")
    finally:
        socket.close()
        context.term()

if __name__ == "__main__":
    main()
