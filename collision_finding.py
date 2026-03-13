# CSCI361 A2 Task 4 - Collision Finding of Hash Functions
# File Name: collision_finding.py
# py collision_finding.py (Copy this command to execute)

# Message: Monkey J. Luffy owes KueiFang x BTC

import hashlib
import random

def SSHA1(msg_string):
    hash_bytes = hashlib.sha1(msg_string.encode('utf-8')).digest()      # Get the full 160-bit SHA-1 hash by importing hashlib
    hash_int = int.from_bytes(hash_bytes, byteorder='big')              # Convert bytes to a large integer
    first_17 = hash_int >> 143                                          # Extract first 17 bits 
    last_17 = hash_int & 0x1FFFF                                        # Extract last 17 bits
    ssha1_value = (first_17 << 17) | last_17
    return ssha1_value

def finding():
    hashes_seen = {} # Used to store hashes we seen before
    trials = 0
    
    print(f"\nStarting collision search for SSHA-1 (34-bit)...")

    while True:
        trials += 1
        x = random.getrandbits(64) # Generate a random integer x
        
        message = f"Monkey J. Luffy owes KueiFang {x} BTC"
        h_val = SSHA1(message)
        
        # Check if seen this hash before
        if h_val in hashes_seen:
            x_prime = hashes_seen[h_val]
            
            if x == x_prime:
                continue
                
            message_prime = f"Monkey J. Luffy owes KueiFang {x_prime} BTC"
            
            print(f"\n==> Collision Found !!")
            print(f"\n====== REPORT ======")
            print(f"==> Message 1   : {message}")
            print(f"==> Message 2   : {message_prime}")
            print(f"==> SSHA-1 Hash : {hex(h_val)}")
            print(f"==> Total Trials: {trials} times")
            break
        
        hashes_seen[h_val] = x

def main():
    finding()

if __name__ == "__main__":
    main()