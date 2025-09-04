import socket,threading,time,select,random; from os import system
say = ""

consoleBuffer = []

def consoleInput(myBuffer):
    while True:
        myBuffer.append(input())

HOST = "localhost"  #tmp
PORT = 3000
ip = socket.gethostbyname(socket.gethostname())

print("pychat by Redstonedust653")
print("A universal chat program")
username = input("Please choose a username. (Enter nothing to use IP.) ")
if username == '':
    username = ip
system('clear')
def FakeLoad(text:str):
    print("[ ... ] "+text)
    time.sleep(0.4+(random.randrange(-3,15)/10))
    print ("\033[A                             \033[A")
    print(u'[ \N{check mark} ] '+text)

FakeLoad("Setting up connection")
FakeLoad("Creating client threads")
FakeLoad("Initializing (1 of 5)")
FakeLoad("Initializing (2 of 5)")
FakeLoad("Initializing (3 of 5)")
FakeLoad("Initializing (4 of 5)")
FakeLoad("Initializing (5 of 5)")
time.sleep(1+random.randrange(0,3))
system('clear')


threading.Thread(target=consoleInput, args=(consoleBuffer,), daemon=True).start() # start the thread

def SendText(text:str,user:str,s):
    if user == ip: # No double IPs (i.e. 0.0.0.1 (0.0.0.1) would not be a fun person to talk to.)
        combinedText = user+": "+text # You could use IP instead of username here, but it makes no difference
    if text == '!exit':
        s.sendall(bytes(str(user+' has left the chat.'),encoding='utf-8'))
        exit()
    elif text == "!JOIN":
        s.sendall(bytes(str(user+" joined the chat"),encoding='utf-8'))
        return
    else:
        combinedText = user+' ('+ip+"): "+text # Returns <user (ip): message>
    s.sendall(bytes(combinedText,encoding='utf-8'))

def ReceiveText():
    data = s.recv(1024)
    if data != b'':
        print(str(data,encoding="utf-8"))

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    SendText("!JOIN",username,s)
    while True:
        (reads, writes, _) = select.select([s], [s], [])
        for read in reads:
            ReceiveText()
        for write in writes:
            if consoleBuffer:
                say = consoleBuffer.pop(0)
                if not say == "":
                    print ("\033[A                             \033[A")
                    SendText(say,username,s)
        time.sleep(0.5)
