import socket
import select
from os import system

HOST = "localhost" #tmp
PORT = 3000
clients:list[socket.socket] = []
addrs = []
system('clear')
def disconnect(client:socket.socket):
    try:
        idx = clients.index(conn)
        addr = addrs[idx]
        del clients[idx]
        del addrs[idx]
        conn.close()
        return addr
    except:
        pass # This normally breaks for some reason, please help

def send_all(msg):
    for i,sock in enumerate(clients):
        try:
            print(f"send to {addrs[i]}")
            sock.sendall(msg)
        except: pass # Ok, i tried to fix the whole address thing, make a commit if you know how to fix this without, you know, this.

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.bind((HOST,PORT))
    s.listen()
    while True:
        (reads, _, errors) = select.select([s]+clients, [], clients)
        print("ready",reads,"err",errors)
        for sock in reads:
            if sock == s:
                conn, addr = s.accept()
                print(f"Connected by {conn} {addr}")
                clients.append(conn)
                addrs.append(addr)
            else:
                print("start recv")
                data = sock.recv(1024)
                print(f"send from {addrs[clients.index(sock)]}")
                print(str(data))
                if not data or data == "!exit" or data == b'':
                    addr = disconnect(conn)
                    if data == "!exit":
                        send_all(bytes(f"{addr} has left the chat\n",encoding='utf-8'))
                    else:
                        send_all(bytes(f"{addr} dropped\n",encoding='utf-8'))
                else:
                    send_all(bytes(data))
        for sock in errors:
            print("dc")
            try:
                addr = disconnect(sock)
                send_all(bytes(f"{addr} dropped\n",encoding='utf-8'))
            except: pass
