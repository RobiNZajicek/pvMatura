# 13 — Síť, Berkeley socket (~15 min)

Modul: **`socket`**. U každého: **co → proč → jak → příklad**.

---

## 1. Síťová aplikace

### Co to je
Program komunikuje přes **síť** — jeden počítač **server**, druhý **klient**.

### Proč ne jen soubor
Hra pro dva hráče na různých PC — data musí přes **TCP/IP**, ne sdílený disk.

### Vrstvy (odspodu)
1. **Socket** — bajty, IP + port  
2. **TCP/UDP** — spolehlivost  
3. **HTTP** — web (WA) — request/response nad TCP  

U maturity PV: umět **socket** + vědět že HTTP je výš.

---

## 2. TCP vs UDP

| | TCP `SOCK_STREAM` | UDP `SOCK_DGRAM` |
|---|-------------------|------------------|
| Spojení | ano (connect/accept) | ne |
| Doručení | garantované, po pořadí | může ztratit |
| Použití | HTTP, chat, soubory | video, DNS, hry kde rychlost > 100% doručení |

**Proč TCP pro echo server:** chceš aby klient dostal přesně to co poslal.

---

## 3. Berkeley socket API

### Co to je
Standardní **rozhraní** funkcí — `socket`, `bind`, `listen`, `accept`, `connect`, `send`, `recv`.  
Python modul **`socket`** mapuje 1:1.

### Proč pořadí u serveru
```python
socket()   → vytvoř koncový bod
bind()     → „poslouchám na portu 9999“
listen()   → fronta čekajících klientů
accept()   → BLOKUJE dokud někdo nepřijde
recv()     → přečti data (bytes!)
sendall()  → pošli odpověď
```

### Proč bytes ne str
Síť přenáší **bajty** — vždy `.encode("utf-8")` před send, `.decode()` po recv.

```python
import socket

HOST, PORT = "127.0.0.1", 9999

# SERVER
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen(1)
    conn, addr = s.accept()
    with conn:
        data = conn.recv(1024)
        conn.sendall(data)

# KLIENT
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall("ahoj".encode("utf-8"))
    print(s.recv(1024).decode("utf-8"))
```

**Proč `with`:** socket se zavře i při chybě.

**Proč blokující:** `accept()` a `recv()` **čekají** — program stojí → vlákna/async (soubor 14).

---

## Co říct u maturity

1. „Socket = koncový bod **`(IP, port)`** — modul **`socket`**.“
2. „TCP server: **`bind → listen → accept → recv → sendall`**.“
3. „Data jsou **`bytes`** — **`encode/decode utf-8`**.“
4. „HTTP je nad TCP — pro web knihovna, socket pro učení/vlastní protokol.“

→ [`14-vlakna-paralelni-async-concurrent.md`](./14-vlakna-paralelni-async-concurrent.md)
