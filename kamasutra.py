import sys
import string
import random

# generate random keyfile
def key_generator(key_fn):
    alphabets = list(string.ascii_lowercase)
    random.shuffle(alphabets)

    with open(key_fn, "w") as f:
        f.write("".join(alphabets))
    print(f"\n===> {key_fn} has been generated.")

# same cipher process for encrypt and decrypt
def process_cipher(keyfile, input_fn, output_fn):
    with open(keyfile, 'r') as input:
        key = input.read().strip()

    pairs = {}
    for i in range(0, 26, 2):
        char1 = key[i]
        char2 = key[i+1]
        pairs[char1] = char2
        pairs[char2] = char1

    with open(input_fn, 'r') as f:
        inputtext = f.read().strip()

    result = ""
    for iter in range(len(inputtext)):
        char = inputtext[iter]
        if char in key:
            if char == 'f' or pairs[char] == 'f':
                result += char
                continue
            else:
                result += pairs[char]
        else:
            result += char
            

    with open(output_fn, 'w') as file:
        file.write(result)
    print(f"\n===> {output_fn} has been created.")


if __name__ == "__main__":
    try:
        if len(sys.argv) < 3:
            print("Usage: python kamasutra.py [-k | -e | -d] <args>")
            sys.exit(1)

        option = sys.argv[1]

        if option == "-k":
            key_generator(sys.argv[2])
        
        elif option == "-e" or option == "-d":
            if len(sys.argv) < 5:
                print("Error: Missing file arguments.")
            else:
                process_cipher(sys.argv[2], sys.argv[3], sys.argv[4])
    except IndexError:
        print("Wrong fromat...Please follow the format: kamasutra -k keyfile.txt")
        print("Options: -k (key generate), -e (encryption), -d (decryption)")


    
