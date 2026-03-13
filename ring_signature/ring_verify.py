# CSCI361 A2 Task5 - Ring Signature of 2 users
# File Name: ring_verify.py
# py ring_verify.py (copy this command to execute)

# This is the VERIFY program for ring signature

import hashlib
import json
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

def verify():
    # read in three txt files
    try:
        with open("publickey.txt", "r") as f:
            lines = f.readlines()
            e1 = int(lines[0].strip())
            n1 = int(lines[1].strip())
            e2 = int(lines[2].strip())
            n2 = int(lines[3].strip())
            
        with open("message.txt", "r") as f:
            msg = f.read().strip()
            
        with open("signature.txt", "r") as f:
            sig_data = json.load(f)
            v = sig_data["v"]
            x1 = sig_data["x1"]
            x2 = sig_data["x2"]
            byte_size = sig_data["byte_size"]
    except FileNotFoundError:
        print("Error: Missing input files.")
        return

    k = get_aes_key(msg)
    y1 = pow(x1, e1, n1)
    y2 = pow(x2, e2, n2)
    
    mix_1 = v ^ y1
    out_1 = aes_encrypt(k, mix_1, byte_size)
    mix_2 = out_1 ^ y2
    out_2 = aes_encrypt(k, mix_2, byte_size)

    if out_2 == v:
        print("True")
    else:
        print("False")

if __name__ == "__main__":
    verify()
