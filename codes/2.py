import socket
import matplotlib.pyplot as plt
import time

HOST = "0.0.0.0"
PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind((HOST, PORT))
sock.listen(1)

print("Waiting for ESP32...")
conn, addr = sock.accept()
print("ESP32 connected from", addr)

time.sleep(2)
conn.sendall(b"START\n")
print("START sent")

pressure = []
depth = []

while True:
    data = conn.recv(1024).decode()
    if not data:
        break

    for line in data.split("\n"):
        if line == "DATA_START":
            pressure.clear()
            depth.clear()

        elif line == "DATA_END":
            conn.close()
            sock.close()

            min_len = min(len(depth), len(pressure))
            depth = depth[:min_len]
            pressure = pressure[:min_len]

            plt.plot(depth, pressure, marker="o")
            plt.xlabel("Depth (m)")
            plt.ylabel("Pressure (kPa)")
            plt.title("Pressure vs Depth")
            plt.grid()
            plt.show()
            exit()

        else:
            try:
                _, p, d = line.split(",")
                pressure.append(float(p))
                depth.append(float(d))
            except:
                pass
