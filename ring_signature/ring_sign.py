# CSCI361 A2 Task5 - Ring Signature of 2 users
# File Name: ring_sign.py
# py ring_sign.py (Copy this command to execute)

# This is the SIGN program for ring signature

import os
import json
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.number import long_to_bytes, bytes_to_long

def get_aes_key(msg):
    return hashlib.sha256(msg.encode()).digest()[:16]

def aes_encrypt(key, data_int, size_bytes):
    iv = b'\x00' * 16  
    cipher = AES.new(key, AES.MODE_CFB, iv=iv)
    
    data_bytes = long_to_bytes(data_int, size_bytes)
    encrypted = cipher.encrypt(data_bytes)
    return bytes_to_long(encrypted)

def aes_decrypt(key, data_int, size_bytes):
    iv = b'\x00' * 16
    cipher = AES.new(key, AES.MODE_CFB, iv=iv)
    
    data_bytes = long_to_bytes(data_int, size_bytes)
    decrypted = cipher.decrypt(data_bytes)
    return bytes_to_long(decrypted)

def sign():
    # open message.txt for signing
    try:
        with open("message.txt", "r") as f:
            msg = f.read().strip()
    except FileNotFoundError:
        print("Error: message.txt not found. Please create it.")
        return
    
    # Read in public keys for user1 and user2
    try:
        with open("publickey.txt", "r") as f:
            lines = f.readlines()
            e1 = int(lines[0].strip())
            n1 = int(lines[1].strip())
            e2 = int(lines[2].strip())
            n2 = int(lines[3].strip())
    except FileNotFoundError:
        print("Error: publickey.txt not found.")
        return
    
    # AES symmetric key
    k = get_aes_key(msg)
    byte_size = max(n1.bit_length(), n2.bit_length()) // 8

    signer = input("Who is the signer? (Enter 1 or 2): ").strip()
    
    if signer == "1":
        d_signer = int(input("Enter User 1's private key (d): "))
        my_n, my_e = n1, e1
        other_n, other_e = n2, e2
    elif signer == "2":
        d_signer = int(input("Enter User 2's private key (d): "))
        my_n, my_e = n2, e2
        other_n, other_e = n1, e1
    else:
        print("Invalid user.")
        return

    print("Generating Ring Signature...")

    while True:
        v = bytes_to_long(os.urandom(byte_size))
        
        x_other = bytes_to_long(os.urandom(byte_size)) % other_n
        y_other = pow(x_other, other_e, other_n)
        
        if signer == "1":
            step1 = aes_decrypt(k, v, byte_size)
            step2 = step1 ^ y_other
            step3 = aes_decrypt(k, step2, byte_size)
            y_signer = step3 ^ v
            
        elif signer == "2":
            forward_step = aes_encrypt(k, y_other ^ v, byte_size)
            backward_step = aes_decrypt(k, v, byte_size)
            y_signer = forward_step ^ backward_step

        if y_signer < my_n:
            x_signer = pow(y_signer, d_signer, my_n)
            break 

    x1 = x_signer if signer == "1" else x_other
    x2 = x_other if signer == "1" else x_signer

    sig_data = {
        "v": v,
        "x1": x1,
        "x2": x2,
        "byte_size": byte_size 
    }

    # output signature.txt
    with open("signature.txt", "w") as f:
        json.dump(sig_data, f)
    
    print("signature.txt created.")

if __name__ == "__main__":
    sign()
