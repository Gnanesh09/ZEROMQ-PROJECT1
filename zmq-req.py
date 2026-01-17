import zmq
import json
import time

ctx = zmq.Context()
sock = ctx.socket(zmq.REQ)
sock.connect("tcp://127.0.0.1:5555")

order_id = 1

while True:
    order = {
        "id": order_id,
        "symbol": "NIFTY",
        "side": "BUY",
        "qty": 50
    }

    print(f"Sending order {order_id}")
    sock.send_string(json.dumps(order))

    reply = sock.recv_string()
    print("Reply:", reply)

    order_id += 1
    time.sleep(1)   # throttle for testing
