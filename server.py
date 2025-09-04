import socket
import select
from os import system
HOST = "localhost" #tmp
PORT = 3000
clients:list[socket.socket] = []
addrs = []
system('wmctrl -r :ACTIVE: -b toggle,maximized_vert,maximized_horz') # This is just to fullscreen, feel free to comment out
system('clear') # Please don't remove this one though
def disconnect(client:socket.socket):
    try:
        idx = clients.index(conn)
        addr = addrs[idx]
        del clients[idx]
        del addrs[idx]
        conn.close()
        return addr
    except:
        pass # There is no way i'm gonna try to fix this :3

def send_all(msg):
    for i,sock in enumerate(clients):
        print(f"send to {addrs[i]}")
        sock.sendall(msg)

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
                        try:
                            send_all(bytes(f"{addr} has left the chat\n",encoding='utf-8'))
                        except: pass # or this
                    elif data == '!list':
                        send_all("ACTIVE USERS (by IP):")
                        send_all(addrs)
                    else:
                        try:
                            send_all(bytes(f"{addr} dropped\n",encoding='utf-8'))
                        except: pass # or this
                else:
                    try:
                        send_all(data)
                    except: pass # at this rate all of these are just failsafes.
        for sock in errors:
            print("dc")
            addr = disconnect(sock)
            try:
                send_all(bytes(f"{addr} dropped\n",encoding='utf-8'))
            except: pass
