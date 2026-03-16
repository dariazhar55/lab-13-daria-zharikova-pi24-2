import socket
import json

def process_request(request):
    global balance
    action = request.get("action")
    
    if action == "balance":
        return {"ok": True, "balance": balance}
    
    elif action == "deposit":
        amount = request.get("amount", 0)
        if amount > 0:
            balance += amount
            return {"ok": True, "balance": balance}
        else:
            return {"ok": False, "error": "Amount must be positive"}
    
    elif action == "withdraw":
        amount = request.get("amount", 0)
        if amount <= 0:
            return {"ok": False, "error": "Amount must be positive"}
        if amount <= balance:
            balance -= amount
            return {"ok": True, "balance": balance}
        else:
            return {"ok": False, "error": "Insufficient funds"}
    
    else:
        return {"ok": False, "error": "Unknown action"}

balance = 1000  # начальный баланс

sock = socket.socket()
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(('', 9092))
sock.listen(1)
print("Bank server listening on port 9092")
print(f"Initial balance: {balance}
while True:
    try:
        conn, addr = sock.accept()
        print("new client connected from", addr)
        data = conn.recv(1024)
        if data:
            request = json.loads(data.decode())
            print("request:", request)
            response = process_request(request)
            conn.send(json.dumps(response).encode())
            print("response:", response)
        conn.close()
    except KeyboardInterrupt:
        print("\nserver stopped")
        break
    except Exception as e:
        print("error:", e)
        conn.close()
sock.close()
