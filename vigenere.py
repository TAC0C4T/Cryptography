def decrypt(ciphertext : str, key : str) -> str:
    ciphertext = ciphertext.lower().replace(" ", "")
    plaintext = ""
    key_length = len(key)
    for i, char in enumerate(ciphertext):
        shift = ord(key[i % key_length]) - ord('a')
        plaintext += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
    return plaintext


if __name__ == "__main__":
    ciphertext = "CYY UBD SLS LNY WMA XZW"
    key = "gunsnroses"
    print(decrypt(ciphertext, key))