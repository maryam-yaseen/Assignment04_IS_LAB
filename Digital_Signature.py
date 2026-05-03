import hashlib

# same RSA keys
e = 3
d = 7
n = 33

def mod_exp(base, exp, mod):
    result = 1
    for i in range(exp):
        result = (result * base) % mod
    return result

# hash function
def hash_msg(msg):
    return int(hashlib.sha256(msg.encode()).hexdigest(), 16)

# sign
def sign(msg):
    h = hash_msg(msg)
    return mod_exp(h, d, n)

# verify
def verify(msg, signature):
    h = hash_msg(msg)
    h_from_sig = mod_exp(signature, e, n)
    return h % n == h_from_sig

# test
message = "Mira"
signature = sign(message)

print("Message:", message)
print("Signature:", signature)
print("Valid:", verify(message, signature))

# modify message
fake_message = "Miraa"
print("Valid after change:", verify(fake_message, signature))