import zmq
import json

def main():
    # Create ZMQ context and SUB socket
    context = zmq.Context()
    socket = context.socket(zmq.SUB)
    socket.connect("tcp://localhost:5556")

    # Subscribe to the 'json' topic
    socket.setsockopt_string(zmq.SUBSCRIBE, "json")

    print("Cliente JSON conectado. Aguardando mensagens no canal 'json'...\n")

    try:
        while True:
            # Receive multipart message
            topic, payload = socket.recv_multipart()

            # Decode and parse JSON
            person_data = json.loads(payload.decode('utf-8'))

            # Print the person information
            print(f"Nome: {person_data['name']}")
            print(f"Altura: {person_data['height']}")
            print(f"Sorte: {person_data['luck_numbers']}\n")

    except KeyboardInterrupt:
        print("\nCliente JSON encerrado.")
    finally:
        socket.close()
        context.term()

if __name__ == "__main__":
    main()
