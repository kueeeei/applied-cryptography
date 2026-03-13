# CSCI361 A2 Task 7 - RSA Encryption
# File Name: RSA.py
# py RSA.py (Copy this command to execute)

import os
import random
import math

def get_file_path(filename):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_dir, filename)

def prime_check(n, k=5):
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0: return False
    
    r, s = 0, n - 1
    while s % 2 == 0:
        r += 1
        s //= 2
        
    for each in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, s, n)
        if x == 1 or x == n - 1:
            continue
        for each in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def generate_prime(bits):
    while True:
        p = random.getrandbits(bits)
        p |= (1 << (bits - 1)) | 1
        if prime_check(p):
            return p

def key_gen():
    try:
        bit_length = int(input("Enter bit-length for p and q (up to 32): "))
        if bit_length < 2 or bit_length > 32:
            print("Please keep bit-length between 2 and 32.")
            return
            
        p = generate_prime(bit_length)
        q = generate_prime(bit_length)
        while p == q:
            q = generate_prime(bit_length)
            
        n = p * q
        phi = (p - 1) * (q - 1)
        
        e = 65537
        if math.gcd(e, phi) != 1 or e >= phi:
            while True:
                e = random.randrange(3, phi, 2)
                if math.gcd(e, phi) == 1:
                    break
                    
        d = pow(e, -1, phi)
        
        # Get absolute paths for all three files
        pk_path = get_file_path("pk.txt")
        sk_path = get_file_path("sk.txt")
        msg_path = get_file_path("mssg.txt")
        
        # Save Public Key
        with open(pk_path, "w") as pk_file:
            pk_file.write(f"{n}\n{e}\n")
            
        # Save Private Key
        with open(sk_path, "w") as sk_file:
            sk_file.write(f"{n}\n{p}\n{q}\n{d}\n")
            
        # generate valid Message m < n
        m = random.randrange(1, n)
        with open(msg_path, "w") as msg_file:
            msg_file.write(f"{m}\n")
            
        print("\n--- Generation Complete ---")
        print(f"Public Key saved to:  {pk_path}")
        print(f"Private Key saved to: {sk_path}")
        print(f"Auto-generated test message M = {m} saved to: {msg_path}")
        
    except ValueError:
        print("Invalid input. Please enter a valid integer.")


def encrypt():
    pk_path = get_file_path("pk.txt")
    msg_path = get_file_path("mssg.txt")
    cipher_path = get_file_path("cipher.txt")

    if not os.path.exists(pk_path):
        print(f"Error: Could not find {pk_path}. Did you run KeyGen first?")
        return
    if not os.path.exists(msg_path):
        print(f"Error: Could not find {msg_path}.")
        print("Windows Note: If your file is named 'mssg.txt', Windows might be hiding the extension.")
        print("Try renaming your file to just 'mssg' (without the .txt).")
        return
        
    with open(pk_path, "r") as pk_file:
        n = int(pk_file.readline().strip())
        e = int(pk_file.readline().strip())
        
    with open(msg_path, "r") as msg_file:
        m = int(msg_file.readline().strip())
        
    if m >= n or m <= 0:
        print("Error: Message M must be a positive integer smaller than N.")
        return
        
    c = pow(m, e, n)
    
    with open(cipher_path, "w") as cipher_file:
        cipher_file.write(str(c) + "\n")
        
    print(f"Encryption successful! Ciphertext saved to {cipher_path}")

def decrypt():
    sk_path = get_file_path("sk.txt")
    cipher_path = get_file_path("cipher.txt")

    if not os.path.exists(sk_path) or not os.path.exists(cipher_path):
        print("Error: sk.txt or cipher.txt not found.")
        return
        
    with open(sk_path, "r") as sk_file:
        n = int(sk_file.readline().strip())
        p = int(sk_file.readline().strip()) 
        q = int(sk_file.readline().strip()) 
        d = int(sk_file.readline().strip())
        
    with open(cipher_path, "r") as cipher_file:
        c = int(cipher_file.readline().strip())
        
    m = pow(c, d, n)
    
    print("\n--- Decrypted Message ---")
    print(f"M = {m}")
    print("-------------------------")

def main():
    while True:
        print("\n--- RSA Menu ---")
        print("1. KeyGen (Generate RSA Keys)")
        print("2. Encrypt")
        print("3. Decrypt")
        print("4. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == '1':
            key_gen()
        elif choice == '2':
            encrypt()
        elif choice == '3':
            decrypt()
        elif choice == '4':
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()