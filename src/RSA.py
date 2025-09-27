import math

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    # Only need to check up to the square root of n
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None


def generate_keypair(p, q):
    if not (is_prime(p) and is_prime(q)):
        raise ValueError("Both numbers must be prime.")
    if p == q:
        raise ValueError("p and q cannot be equal.")
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537  # Common choice for e (Fermat's fourth prime)
    while gcd(e, phi) != 1:
        e += 2  # Find a new e that is coprime
    d = mod_inverse(e, phi)
    if d is None:
        raise ValueError("Modular inverse does not exist.")
    #print("e: ", {d})
    return ((e, n), (d, n))


def encrypt(public_key, plaintext):
    e, n = public_key
    # Convert each character in the plaintext to a number
    # and apply the encryption formula
    ciphertext = [pow(ord(char), e, n) for char in plaintext]
    return ciphertext


def decrypt(private_key, ciphertext):
    d, n = private_key
    # Apply the decryption formula to each number in the ciphertext
    # and convert back to a character
    plaintext = [chr(pow(char, d, n)) for char in ciphertext]
    return "".join(plaintext)

Encrypted_Data =[1853, 641, 2159, 325, 119, 325, 2726, 2790, 669, 1802, 855, 641, 1307, 3165, 669, 1859, 2790, 2159, 2310, 2726, 2790, 2159, 1486, 1307, 3165, 2680, 119, 99, 1307, 2310, 119, 3000, 2790, 1906, 28, 119, 2790, 2159, 2159, 2790, 1486, 3165, 28, 1759, 119, 3165, 1486, 3165, 1877, 2790, 119, 2726, 28, 1906, 28, 2726, 119, 2680, 2159, 2790, 2159, 2310, 2680, 119, 641, 1859, 99, 2933, 2159, 1307, 119, 641, 3000, 2790, 3123, 2933, 1516, 1853]

if __name__ == "__main__":

    message = "!CTF_FLAG5{CONGRATULATIONS_YOU_HAVE_ATTAINED_NINJA_LEVEL_STATUS_CRYPTO_CHAMP}!"

    # Encrypt the message Optional for now
    #encrypted_message = encrypt(public_key, message)
    #print(f"Encrypted message (list of numbers): {encrypted_message}")
    p_q_key_pairs = []
    #You can change the range by increasing the values 99 to any other higher value
    for p in range(1,99):
        for q in range(1,9999):
            if is_prime(p) and is_prime(q) and p != q:
                #Generate Key pair
                public_key, private_key = generate_keypair(p, q)
                # Decrypt the message
                if decrypt(private_key, Encrypted_Data) == message:
                    decrypted_message = decrypt(private_key, Encrypted_Data)
                    print("Found Key Pair: ", {"p":p, "q":q})
                    p_q_key_pairs.append((p,q))
            print('.',end='')
    print("")
    for pq in p_q_key_pairs:
        print("Found Key Pair (p,q): ",{pq})
    print(f"Decrypted message: {decrypted_message}")

