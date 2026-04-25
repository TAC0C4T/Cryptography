import numpy as np

def decrypt(p: list[int], m: int, a: int, message: list[int]) -> list[int]:
    # 1. Calculate the modular inverse
    b = pow(a, -1, m)
    print(f"b is {b}")
    # 2. Recover the private weights
    key = np.array(p)
    superincrease = (b * key) % m
    print(f"superincrease is {superincrease}")
    
    out = []
    for chunk in message:
        # 3. Transform the ciphertext into the superincreasing space
        transformed_chunk = (chunk * b) % m
        
        bits = []
        # 4. Greedy subtraction (Must go from LARGEST weight to SMALLEST)
        # Since 'superincrease' is [819, 356, 179, 67, 25, 7, 3, 2], 
        # we iterate through it directly.
        for w in superincrease:
            if transformed_chunk >= w:
                bits.append(1)
                transformed_chunk -= w
            else:
                bits.append(0)
        out.append(bits)

    return out

if __name__ == "__main__":
    p_key = [138, 8, 104, 147, 76]
    mod = 157
    multiplier = 38
    ciphertext = [242,335]
    
    decoded = decrypt(p_key, mod, multiplier, ciphertext)
    for row in decoded:
        print(row)