# CSCI361 A2 Task 6 - Fair Exchange Protocols
# File Name: fair_exchange.py
# py fair_exchange.py (Copy this command to execute)

from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256

def generate_keys():
    print("Generating RSA keys for Alice, Bob, and TTP...")
    return RSA.generate(2048), RSA.generate(2048), RSA.generate(4096)

def sign_message(private_key, message):
    h = SHA256.new(message)
    return pkcs1_15.new(private_key).sign(h)

def verify_signature(public_key, message, signature):
    h = SHA256.new(message)
    try:
        pkcs1_15.new(public_key).verify(h, signature)
        return True
    except (ValueError, TypeError):
        return False

def ttp_fair_exchange():
    # Setup 
    alice_key, bob_key, ttp_key = generate_keys()
    message = b"Contract: We agree to trade 100 BTC."
    print(f"\nMessage to sign: {message.decode()}")

    print("\n--- Normal Path ---")

    sig_A = sign_message(alice_key, message)
    ttp_cipher = PKCS1_OAEP.new(ttp_key.publickey())
    c_ttp = ttp_cipher.encrypt(sig_A)
    print("Step 1: Alice encrypts her signature with TTP's public key and sends it to Bob.")

    sig_B = sign_message(bob_key, message)
    print("Step 2: Bob receives the encrypted signature. Bob signs the message and sends his signature to Alice.")

    is_bob_valid = verify_signature(bob_key.publickey(), message, sig_B)
    if is_bob_valid:
        print("Step 3: Alice verifies Bob's signature. Alice sends her raw signature to Bob.")
        is_alice_valid = verify_signature(alice_key.publickey(), message, sig_A)
        print(f"Result: Exchange Successful! Bob verified Alice's signature: {is_alice_valid}")


    print("\n--- Safer version (Alice Cheat) ---")
    print("Alice received Bob's signature at Step 2 but disconnected her internet to cheat.")
    
    print("Bob invokes the TTP, providing C_TTP (Alice's encrypted signature) and his own signature.")

    print("TTP verifies Bob's signature...")
    if verify_signature(bob_key.publickey(), message, sig_B):
        print("TTP decrypts Alice's signature using TTP's private key.")
        ttp_decipher = PKCS1_OAEP.new(ttp_key)
        recovered_sig_A = ttp_decipher.decrypt(c_ttp)
        print("TTP gives Alice's signature to Bob, and forwards Bob's signature to Alice.")
        bob_check = verify_signature(alice_key.publickey(), message, recovered_sig_A)
        print(f"Result: Exchange Forced by TTP! Bob verified recovered signature: {bob_check}")

if __name__ == "__main__":
    ttp_fair_exchange()