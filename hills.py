import numpy as np


def encrypt(message : str, key : np.array, m : int = 26, offset : int = 0):
    n = key.shape[0]
    message = "".join(c for c in message.lower().strip() if c.isalpha())

    chunks = []
    for i in range(0, len(message), n):
        block = [ord(c) - ord('a') for c in message[i:i+n]]
        if len(block) < n:
            block.extend([0] * (n - len(block)))
        chunks.append(np.array(block, dtype=int))
    
    ciphertext = []
    for chunk in chunks:
        chunk = np.array(chunk)
        ciphertext.append((chunk @ key + offset) % m)
    
    ciphertext = "".join(
        chr((int(value) % m) + ord("a"))
        for block in ciphertext
        for value in np.ravel(block)
    )
    return ciphertext


if __name__ == "__main__":
    print(encrypt("I love deadlines. I love the whooshing noise they make as they go by.", key=np.array([[3, 4], [1, 7]])))