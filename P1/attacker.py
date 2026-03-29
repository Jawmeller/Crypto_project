import socket
import math
import time
import random

def pollards_rho(n, timeout=5):
    start = time.time()
    if n % 2 == 0:
        return 2

    x = y = 2
    d = 1
    c = random.randint(1, n - 1)
    f = lambda x: (x * x + c) % n

    while d == 1:
        if time.time() - start > timeout:
            return None
        x = f(x)
        y = f(f(y))
        d = math.gcd(abs(x - y), n)
        if d == n:
            return None
    return d

def run_attacker():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect(("localhost", 8080))
        except ConnectionRefusedError:
            print("[!] Server not running.")
            return

        data = s.recv(4096).decode().split(",")
        e, n = int(data[0]), int(data[1])

        s.send(str(pow(123, e, n)).encode())

        print(f"[ATTACK] Intercepted n = {n}")

        factor = pollards_rho(n)
        if factor:
            p = factor
            q = n // p
            phi = (p - 1) * (q - 1)
            d_cracked = pow(e, -1, phi)
            print(f"\033[91m[SUCCESS] RSA BROKEN! Cracked d = {d_cracked}\033[0m")
        else:
            print("\033[92m[FAILED] Modulus is secure against Pollard's Rho.\033[0m")

if __name__ == "__main__":
    run_attacker()