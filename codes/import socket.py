import socket
import matplotlib.pyplot as plt

HOST = "0.0.0.0"
PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind((HOST, PORT))
sock.listen(1)

print("Waiting for ESP32 connection...")

conn, addr = sock.accept()
print("Connected from", addr)

pressure = []
depth = []

while True:
    data = conn.recv(1024).decode().strip()
    if not data:
        break

    for line in data.split("\n"):
        if line == "DATA_START":
            pressure.clear()
            depth.clear()

        elif line == "DATA_END":
            print(f"Received {len(depth)} depth readings and {len(pressure)} pressure readings")

            if len(depth) != len(pressure):
                print("Warning: length mismatch! Trimming to smallest size.")
                min_len = min(len(depth), len(pressure))
                depth = depth[:min_len]
                pressure = pressure[:min_len]

            conn.close()
            sock.close()

            plt.plot(depth, pressure, marker="o")
            plt.xlabel("Depth (m)")
            plt.ylabel("Pressure (kPa)")
            plt.title("Pressure vs Depth")
            plt.grid(True)
            plt.show()
            exit()

        else:
            try:
                parts = line.split(",")
                if len(parts) == 3:
                    _, p, d = parts
                    pressure.append(float(p))
                    depth.append(float(d))
            except Exception as e:
                print(f"Skipping invalid line: {line} ({e})")
