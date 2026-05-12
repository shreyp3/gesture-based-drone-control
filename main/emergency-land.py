import socket

TELLO_IP = '192.168.10.1'
TELLO_PORT = 8889
ADDR = (TELLO_IP, TELLO_PORT)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(('', 9000))

def send_command(cmd):
    sock.sendto(cmd.encode(), ADDR)
    try:
        response, _ = sock.recvfrom(1024)
        print(f"Response: {response.decode()}")
    except socket.timeout:
        print("No response (timeout)")

# Enter SDK mode first (needed once per session)
send_command("command")

# Then send land command
send_command("land")

sock.close()
