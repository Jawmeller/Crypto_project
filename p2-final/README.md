RSA Security Analysis Tool

A fully interactive RSA Security Analysis Tool designed to demonstrate a real-world cryptographic vulnerability: the use of weak Fermat primality testing in RSA key generation. This project simulates how RSA keys generated with pseudoprimes (Carmichael numbers) can be trivially broken by an attacker using Pollard's Rho factorization.

🚀 Project Overview

This tool runs 96 automated test cases across four primality algorithms and four key sizes. It collects timing and security metrics and visualizes the results through six real-time graphs embedded in a Tkinter GUI.
Key Learning Objectives

    Understand Vulnerabilities: Learn why Fermat's primality test is cryptographically unsafe.

    Identify False Positives: See how Carmichael numbers cause false prime classifications.

    Algorithm Comparison: Evaluate Miller-Rabin, Solovay-Strassen, and Baillie-PSW as robust alternatives.

    Attack Simulation: Observe Pollard's Rho in action breaking weak RSA keys in milliseconds.

    Trade-off Analysis: Analyze the security vs. speed trade-off between different algorithms.

🛠️ Project Structure

The project is organized into seven specialized Python modules:
File	Role	Key Functions
main.py	Entry point	

Dependency check, launches GUI
primality.py	Primality tests	

fermat_test, miller_rabin, solovay_strassen, baillie_psw
rsa_core.py	RSA from scratch	

rsa_keygen, rsa_encrypt, rsa_decrypt, mod_inverse
attack.py	Pollard's Rho attack	

pollards_rho, attack_rsa
simulator.py	Simulation engine	

run_simulation, run_case, attack_success_rate
graphs.py	Visualizations	

build_graphs + 6 private graph functions
gui.py	User Interface	

Tkinter App class with sidebar + 5 tabbed panels
🔬 Algorithms Explained
3.1 Primality Tests

All algorithms are implemented from scratch without external cryptographic libraries.

    Fermat Test (Weak): Based on ap−1≡1(modp). It is vulnerable to Carmichael numbers (e.g., 561, 1105), which are composite but always classified as prime.

    Miller-Rabin: A strong, probabilistic test and the modern cryptographic standard.

    Solovay-Strassen: Uses the Euler Criterion and Jacobi Symbol.

    Baillie-PSW: Combines Miller-Rabin with deterministic witnesses; it is deterministically correct for all n<3.3×1024.

3.2 RSA & Attacks

    RSA Key Generation: Implements n=p×q, ϕ(n)=(p−1)(q−1), and the Extended Euclidean Algorithm for the private key d.

    Pollard's Rho Attack: Uses Floyd's cycle detection to find non-trivial factors. It is highly effective against weak Fermat keys because Carmichael-based factors are often small enough to factor in microseconds.

📊 Simulation & Results

The engine runs a grid of 96 cases (4 algorithms × 4 bit-sizes × 6 trials).
Expected Outcomes
Algorithm	Expected Success Rate	Security Level
Fermat (Weak)	~100% (at 32–64 bit)	

INSECURE
Miller-Rabin	~0%	

SECURE
Solovay-Strassen	~0%	

SECURE
Baillie-PSW	~0%	

SECURE
⚙️ Installation & Usage
Requirements

    Python 3.11+ 

    Matplotlib (Third-party dependency) 

    Tkinter (Standard library) 

Setup

    Clone the project:
    Bash

    git clone <repo-url>
    cd rsa-security-analysis

    Install dependencies:
    Bash

    pip install matplotlib

Running the App

Launch the tool via the entry point:
Bash

python main.py

    Click Run Simulation in the sidebar.

    Monitor the Simulation Log for real-time BROKEN/SECURE status.

    View results in the Graphs tab once completed.

⚠️ Disclaimer

This is an educational tool demonstrating cryptographic vulnerabilities. It is not for production use.
