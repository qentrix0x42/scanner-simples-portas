import socket
import threading
from datetime import datetime

max_threads = 80

def scan_port(ip, porta):
try:
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1)

```
    if s.connect_ex((ip, porta)) == 0:
        print("porta", porta, "aberta")

    s.close()
except:
    pass
```

def main():
alvo = input("alvo: ").strip()

```
try:
    ip = socket.gethostbyname(alvo)
except:
    print("erro ao pegar ip")
    return

print("\nscan em", ip)
inicio = datetime.now()

for porta in range(1, 500):
    while threading.active_count() > max_threads:
        pass

    t = threading.Thread(target=scan_port, args=(ip, porta))
    t.start()

fim = datetime.now()
print("\ntempo:", fim - inicio)
```

if **name** == "**main**":
main()
