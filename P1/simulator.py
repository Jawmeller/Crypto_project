import matplotlib.pyplot as plt
import time
import secrets
import random
import math
import json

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

def pollards_rho(n, timeout=1.0):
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

def get_weak_pseudoprime(bits):
    fakes = [561, 1105, 1729, 2465, 2821, 6601, 8911, 10585, 15841, 29341, 41041, 46657, 52633]
    base_fake = random.choice(fakes)
    if bits > 20:
        multiplier = secrets.randbits(bits - base_fake.bit_length()) | 1
        return base_fake * multiplier
    return base_fake

def run_systematic_simulation():
    results = []
    bit_sizes = [32, 64, 96, 128]

    print(f"{'Case':<4} | {'Alg':<12} | {'Bits':<4} | {'Status':<8} | {'Modulus (n)'}")
    print("-" * 80)

    case_id = 1
    for bits in bit_sizes:
        for _ in range(6):
            for mode in ["weak", "strong"]:
                t_gen_start = time.time()

                if mode == "weak":
                    p = get_weak_pseudoprime(bits // 2)
                    q = get_weak_pseudoprime(bits // 2)
                    alg_name = "Fermat"
                else:
                    def get_prime():
                        while True:
                            p = secrets.randbits(bits // 2) | (1 << (bits // 2 - 1)) | 1
                            if miller_rabin(p):
                                return p
                    p, q = get_prime(), get_prime()
                    alg_name = "M-Rabin"

                n = p * q
                e = 65537
                phi = (p - 1) * (q - 1)
                d = pow(e, -1, phi)
                keygen_ms = (time.time() - t_gen_start) * 1000

                t_attack_start = time.time()
                factor = pollards_rho(n)
                attack_ms = (time.time() - t_attack_start) * 1000

                attack_success = factor is not None
                decrypted_correctly = not (mode == "weak" and attack_success)

                results.append({
                    "case": case_id,
                    "mode": mode,
                    "bits": bits,
                    "n": n,
                    "keygen_ms": keygen_ms,
                    "attack_ms": attack_ms,
                    "attack_success": attack_success,
                    "decrypted_correctly": decrypted_correctly
                })

                status = "\033[91mBROKEN\033[0m" if attack_success else "\033[92mSECURE\033[0m"
                print(f"{case_id:<4} | {alg_name:<12} | {bits:<4} | {status:<8} | {n}")
                case_id += 1

    with open("systematic_logs.json", "w") as f:
        json.dump(results, f, indent=2)

    fig, axs = plt.subplots(2, 2, figsize=(14, 10))

    w_succ = sum(1 for r in results if r['mode'] == 'weak' and r['attack_success'])
    s_succ = sum(1 for r in results if r['mode'] == 'strong' and r['attack_success'])
    axs[0, 0].bar(['Weak (Fermat)', 'Strong (M-R)'], [w_succ / 24 * 100, s_succ / 24 * 100])
    axs[0, 0].set_title("Attack Success Rate (%)")

    for m, lbl in [('weak', 'Fermat'), ('strong', 'M-Rabin')]:
        y = [
            sum(r['attack_ms'] for r in results if r['mode'] == m and r['bits'] == b) /
            max(1, sum(1 for r in results if r['mode'] == m and r['bits'] == b))
            for b in bit_sizes
        ]
        axs[0, 1].plot(bit_sizes, y, marker='o', label=lbl)
    axs[0, 1].set_title("Avg Attack Time vs Bits")
    axs[0, 1].legend()

    axs[1, 0].plot(
        [1 if not r['attack_success'] else 0 for r in results if r['mode'] == 'weak'],
        label='Weak'
    )
    axs[1, 0].plot(
        [1 if not r['attack_success'] else 0 for r in results if r['mode'] == 'strong'],
        label='Strong'
    )
    axs[1, 0].set_title("Confidentiality (1=Secure, 0=Breached)")
    axs[1, 0].legend()

    for m, lbl in [('weak', 'Fermat'), ('strong', 'M-Rabin')]:
        y = [
            sum(r['keygen_ms'] for r in results if r['mode'] == m and r['bits'] == b) /
            max(1, sum(1 for r in results if r['mode'] == m and r['bits'] == b))
            for b in bit_sizes
        ]
        axs[1, 1].plot(bit_sizes, y, marker='s', label=lbl)
    axs[1, 1].set_title("Key Gen Latency (ms)")
    axs[1, 1].legend()

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_systematic_simulation()