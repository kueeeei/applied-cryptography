# Task6.py
import string

def key_stream_generator(k, input_msg): # generate key stream, save sequence of int
    key_stream = []
    length = len(input_msg)

    key_stream.append(k % 26)
    key_stream.append((k + 1) % 26 )

    for i in range(2, length):
        num = (key_stream[i-1] + key_stream[i-2]) % 26
        key_stream.append(num)

    return key_stream

def m_stream(input_msg): # transfer message to index num
    message = []
    mapping = dict(zip(string.ascii_uppercase, range(26)))
    for char in input_msg:
        if char in mapping:
            message.append(mapping[char])
        else:
            message.append(char)
    return message
        
def sync_encrypt(k, p_text):
    c_result = ""
    alphabets = string.ascii_uppercase
    num_to_char = {i: char for i, char in enumerate(alphabets)}

    for i in range(len(p_text)):
        if  p_text[i] in range(0, 26):
            c_val = (p_text[i] + k[i]) % 26
            c_str = num_to_char[c_val]
            c_result += c_str
        else:
            c_result += str(p_text[i])
    
    return c_result.upper()


def sync_decrypt(k, c_text):
    p_result = ""
    alphabets = string.ascii_uppercase
    num_to_char = {i: char for i, char in enumerate(alphabets)}
    
    for i in range(len(c_text)):
        if c_text[i] in range(0, 26):
            p_val = (c_text[i] - k[i]) % 26
            p_str = num_to_char[p_val]
            p_result += p_str
        else:
            p_result += str(c_text[i])
        
    return p_result.upper()

if __name__ == "__main__":
    key = int(input("Please enter your key: "))
    input_message = input("Please enter the message: ").upper()
    key_stream = key_stream_generator(key, input_message)
    digested_message = m_stream(input_message)
    option = input("\n1) Encryption\n2) Decryption\n"+ 
                   "\nWhat function you want(enter 1 or 2): ")
    
    if option == '1':
        ctext_result = sync_encrypt(key_stream, digested_message)
        print("Plaintext Input:   " + input_message +
              "\nCiphertext Result: " + ctext_result)
        
    elif option == '2':
        ptext_result = sync_decrypt(key_stream, digested_message)
        print("Ciphertext Input: " + input_message +
              "\nPlaintext Result: " + ptext_result)
    else:
        print("Doesn't have this option.")