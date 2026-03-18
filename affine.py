from math import gcd
from frequency import letter_frequencies, ngrams
from letterFrequencies import letter_frequency_table, bigraph_frequency_table, trigraph_frequency_table

def encrypt(plain_text: str, a: int, b: int) -> str:
    cipher_text = ""
    for char in plain_text:
        if char.isalpha():
            x = ord(char.lower()) - ord('a')
            y = (a * x + b) % 26
            cipher_char = chr(y + ord('a'))
            cipher_text += cipher_char
        else:
            cipher_text += char
    return cipher_text

def decrypt(cipher_text: str, a: int, b: int) -> str:
    plain_text = ""
    a_inv = pow(a, -1, 26)
    for char in cipher_text:
        if char.isalpha():
            y = ord(char.lower()) - ord('a')
            x = (a_inv * (y - b)) % 26
            plain_char = chr(x + ord('a'))
            plain_text += plain_char
        else:
            plain_text += char
    return plain_text

def get_all_decryptions(cipher_text: str) -> list[str]:
    possible_plain_texts = []
    for a in range(1, 26):
        if gcd(a, 26) == 1:
            for b in range(26):
                plain_text = decrypt(cipher_text, a, b)
                possible_plain_texts.append(plain_text)
    return possible_plain_texts

def guess_by_decrypted_texts(cipher_text: str) -> list[str]:
    possible_plain_texts = get_all_decryptions(cipher_text)
    best_match = None
    best_score = float('inf')

    for plain_text in possible_plain_texts:
        score = 0.0

        # letters
        letter_freqs = letter_frequencies(plain_text)
        if isinstance(letter_freqs, dict):
            letter_iter = letter_freqs.items()
        elif isinstance(letter_freqs, list) and letter_freqs and isinstance(letter_freqs[0], (int, float)): # Every single line that looks like this is AI generated because I got sick of the errors of dict iteration
            letter_iter = zip("abcdefghijklmnopqrstuvwxyz", letter_freqs)
        elif isinstance(letter_freqs, (list, tuple)):
            letter_iter = letter_freqs
        else:
            letter_iter = []

        for item in letter_iter:
            if not isinstance(item, (tuple, list)) or len(item) != 2:
                continue
            letter, freq = item
            expected_freq = letter_frequency_table.get(letter, 0.0)
            score += abs(freq - expected_freq)

        # bigrams
        bigraph_freqs = ngrams(plain_text, 2)
        bigraph_iter = bigraph_freqs.items() if isinstance(bigraph_freqs, dict) else (bigraph_freqs if isinstance(bigraph_freqs, (list, tuple)) else [])
        for item in bigraph_iter:
            if not isinstance(item, (tuple, list)) or len(item) != 2:
                continue
            bigraph, freq = item
            expected_freq = bigraph_frequency_table.get(bigraph, 0.0)
            score += abs(freq - expected_freq)

        # trigrams
        trigraph_freqs = ngrams(plain_text, 3)
        trigraph_iter = trigraph_freqs.items() if isinstance(trigraph_freqs, dict) else (trigraph_freqs if isinstance(trigraph_freqs, (list, tuple)) else [])
        for item in trigraph_iter:
            if not isinstance(item, (tuple, list)) or len(item) != 2:
                continue
            trigraph, freq = item
            expected_freq = trigraph_frequency_table.get(trigraph, 0.0)
            score += abs(freq - expected_freq)

        if score < best_score:
            best_score = score
            best_match = plain_text

    return [best_match] if best_match else []

if __name__ == "__main__":
    plainText = "and then im like so whats the deal with airline food. i mean seriously"
    a = 5
    b = 8
    cipherText = encrypt(plainText, a, b)
    print(f"Cipher Text: {cipherText}")
    decryptedText = decrypt(cipherText, a, b)
    print(f"Decrypted Text: {decryptedText}")
    possible_plain_texts = get_all_decryptions(cipherText)
    #print(f"Possible Decryptions: {possible_plain_texts}")
    best_guess = guess_by_decrypted_texts(cipherText)
    print(f"Best Guess: {best_guess}")