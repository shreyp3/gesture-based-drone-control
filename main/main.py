import socket
import time
import requests
import signal
import sys

# === Tello Setup ===
TELLO_IP = '192.168.10.1'
TELLO_PORT = 8889
ADDR = (TELLO_IP, TELLO_PORT)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(('', 9000))
sock.settimeout(5)

# === Firebase URL ===
firebase_url = "https://vicon-drone-project-default-rtdb.firebaseio.com/marker.json"

# === Emergency LAND on Ctrl+C ===
def emergency_land(sig, frame):
    try:
        print("\n!!! Emergency landing...")
        sock.sendto(b"land", ADDR)
    except:
        pass
    finally:
        sock.close()
        sys.exit()

signal.signal(signal.SIGINT, emergency_land)

# === Send command wrapper ===
def send_command(cmd):
    try:
        print(f">>> {cmd}")
        sock.sendto(cmd.encode(), ADDR)
        response, _ = sock.recvfrom(1024)
        print(f"<<< {response.decode()}")
    except Exception as e:
        print(f"!!! Error: {e}")

# === Start Flight ===
send_command("command")
time.sleep(1)
send_command("takeoff")

# === Gesture Control Loop ===
cooldown = 2  # seconds
last_command_time = 0

while True:
    try:
        # Get Vicon marker data from Firebase
        response = requests.get(firebase_url)
        data = response.json()

        # Parse marker z-values
        z = {"Hand1": 0, "Hand2": 0, "Hand3": 0, "Hand4": 0}
        for key, marker_data in data.items():
            marker = marker_data.get("marker")
            if marker in z:
                z[marker] = marker_data.get("z", 0)

        z1, z2, z3, z4 = z["Hand1"], z["Hand2"], z["Hand3"], z["Hand4"]
        print(f"Z1: {z1}, Z2: {z2}, Z3: {z3}, Z4: {z4}")

        now = time.time()
        if now - last_command_time > cooldown:

            # === Gesture-Based Movement ===
            if z1 + 15 < z2 and z3 + 15 < z4:
                send_command("forward 80")

            elif z2 + 15 < z1 and z4 + 15 < z3:
                send_command("back 80")

            elif z3 + 15 < z1 and z4 + 15 < z2:
                send_command("left 60")

            elif z1 + 15 < z3 and z2 + 15 < z4:
                send_command("right 60")

            elif z1 > 1700:
                send_command("up 50")

            elif z1 == 0:
                send_command("down 50")

            last_command_time = now

        time.sleep(0.25)  # Loop delay

    except Exception as e:
        print("Error:", e)
