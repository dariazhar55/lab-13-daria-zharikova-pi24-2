import socket
import pickle

sock = socket.socket()
sock.connect(('localhost', 9090))
data = {"name": "alice", "n": 42}
sock.send(pickle.dumps(data))
response = pickle.loads(sock.recv(4096))
print("echo", response)
sock.close()
