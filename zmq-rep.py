import zmq

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://127.0.0.1:5555")

print("Python REP server started...")

while True:
    message = socket.recv_json()
    print("Received request:", message)

    # simulate processing
    response = {
        "status": "OK",
        "order_id": 12345
    }

    socket.send_json(response)
