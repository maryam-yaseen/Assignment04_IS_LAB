# RSA without libraries
# power mod function
def mod_exp(base, exp, mod):
    result = 1
    for i in range(exp):
        result = (result * base) % mod
    return result

# keys
e = 3
d = 7
n = 33

# encrypt
def encrypt(msg):
    return [mod_exp(ord(c), e, n) for c in msg]

# decrypt
def decrypt(cipher):
    return ''.join(chr(mod_exp(c, d, n)) for c in cipher)

# test
message = "M"
cipher = encrypt(message)
plain = decrypt(cipher)

print("Original:", message)
print("Encrypted:", cipher)
print("Decrypted:", plain)