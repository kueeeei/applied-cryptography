# CSCI361 A2 Task5 - Ring Signature of 2 users
# File Name: ring_sign.py
# py ring_keygen.py (Copy this command to execute)

# This is the KEY GENERATOR program for ring signature

from Crypto.PublicKey import RSA

def generate_keys():
    key1 = RSA.generate(1024)
    key2 = RSA.generate(1024)

    
    with open("publickey.txt", "w") as f:
        f.write(f"{key1.e}\n") # e1
        f.write(f"{key1.n}\n") # n1
        f.write(f"{key2.e}\n") # e2
        f.write(f"{key2.n}\n") # n2

    print("Generated publickey.txt")
    
    # save 2 private key as two files
    with open("sk_user1.txt", "w") as f:
        f.write(f"User 1 Private Key (d): {key1.d}") 
    with open("sk_user2.txt", "w") as f:
        f.write(f"User 2 Private Key (d): {key2.d}")
    
    print("Private keys are saved in sk_user1.txt and sk_user2.txt")

if __name__ == "__main__":
    generate_keys()