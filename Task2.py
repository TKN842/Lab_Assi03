# Elliptic Curve parameters: y^2 = x^3 + ax + b mod p
p = 17
a = 2
b = 2

# Point addition
def point_addition(P, Q):
    if P == Q:
        return point_doubling(P)

    x1, y1 = P
    x2, y2 = Q

    m = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (m*m - x1 - x2) % p
    y3 = (m*(x1 - x3) - y1) % p

    return (x3, y3)

# Point doubling
def point_doubling(P):
    x, y = P
    m = ((3*x*x + a) * pow(2*y, -1, p)) % p
    x3 = (m*m - 2*x) % p
    y3 = (m*(x - x3) - y) % p

    return (x3, y3)

# Scalar multiplication (k * G)
def scalar_multiply(k, G):
    result = G
    for _ in range(k-1):
        result = point_addition(result, G)
    return result
# Base point
G = (5, 1)

# Private key
private_key = 3

# Public key
public_key = scalar_multiply(private_key, G)

print("Private Key:", private_key)
print("Public Key:", public_key)

# Simple "encryption"
message = 7
k = 2

C1 = scalar_multiply(k, G)
C2 = (message + k * public_key[0]) % p

print("\nEncrypted:")
print("C1:", C1)
print("C2:", C2)

# Decryption
decrypted = (C2 - private_key * C1[0]) % p

print("\nDecrypted Message:", decrypted)