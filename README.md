# Cryptography Implementation Suite

This repository contains various cryptographic algorithms and protocols implemented during my cryptography coursework. It covers a range of concepts from classical substitution ciphers to modern asymmetric structures and signature schemes.

## Repository Structure

| File / Folder | Description |
| :--- | :--- |
| `ring_signature/` | Implementation of Linkable/Spontaneous Anonymous Group (Ring) signatures. |
| `RSA.py` | Core RSA implementation including key generation, encryption, and digital signatures. |
| `CFB.cpp` | C++ implementation of the **Cipher Feedback (CFB)** mode for block ciphers. |
| `fair_exchange.py` | Implementation of an optimistic fair exchange protocol for digital signatures. |
| `collision_finding.py` | Scripts demonstrating hash collisions and birthday attacks. |
| `kamasutra.py` | Implementation of the classical Kamasutra (Adbash-style) substitution cipher. |
| `synchronous_cipher.py` | Implementation of stream ciphers and synchronous encryption methods. |

---

## 🛠️ Technical Details

### 1. Asymmetric Cryptography (RSA)
The `RSA.py` script provides the mathematical foundation for public-key encryption.
- **Encryption:** $C = M^e \pmod{n}$
- **Decryption:** $M = C^d \pmod{n}$
- **Signatures:** Uses SHA-256 hashing to sign and verify data integrity.

### 2. Block Cipher Modes (CFB)
The `CFB.cpp` file demonstrates how a block cipher can be turned into a self-synchronizing stream cipher using the Cipher Feedback mode.



### 3. Advanced Signatures (Ring Signature)
The `ring_signature` directory contains logic for creating digital signatures that allow a member of a group to sign a message anonymously, proving the signer belongs to the group without revealing their specific identity.

---

## 🚀 How to Run

### Python Scripts
Most implementations (RSA, Fair Exchange, etc.) require **Python 3.x**.
```bash
python RSA.py
python fair_exchange.py
