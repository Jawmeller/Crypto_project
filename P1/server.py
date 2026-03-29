import socket
import secrets
import random

def fermat_test(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    return pow(2, n - 1, n) == 1

def miller_rabin(n, k=10):
    if n < 3 or n % 2 == 0:
        return n == 2
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def generate_pseudoprime(bits):
    while True:
        p1 = secrets.randbits(bits // 2) | 1
        p2 = secrets.randbits(bits // 2) | 1
        n = p1 * p2
        if n.bit_length() == bits and fermat_test(n):
            return n

def generate_true_prime(bits):
    while True:
        p = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if miller_rabin(p):
            return p

def run_server():
    bits = int(input("Enter RSA key bits (e.g., 64, 128): "))
    mode = input("Select Mode: 1. WEAK (Fermat) 2. STRONG (Miller-Rabin): ")

    if mode == "1":
        print("[!] Using Weak Primality Test...")
        p = generate_pseudoprime(bits // 2)
        q = generate_pseudoprime(bits // 2)
    else:
        print("[!] Using Miller-Rabin...")
        p = generate_true_prime(bits // 2)
        q = generate_true_prime(bits // 2)

    n = p * q
    e = 65537
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("localhost", 8080))
        s.listen(1)
        print(f"[SERVER] Public Key: {n} ({n.bit_length()} bits)")
        print(f"[SERVER] Private Key: {d} ({d.bit_length()} bits)")
        conn, _ = s.accept()
        conn.send(f"{e},{n}".encode())
        ct = int(conn.recv(4096).decode())
        print(f"[SERVER] Decrypted Message: {pow(ct, d, n)}")

if __name__ == "__main__":
    run_server()