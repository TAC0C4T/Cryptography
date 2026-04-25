from math import gcd
import numpy as np
from frequency import letter_frequencies, ngrams
from letterFrequencies import letter_frequency_table, bigraph_frequency_table, trigraph_frequency_table

def encrypt(plain_text: str, a: int, b: int, offset: int = 0) -> list[str, list[int]]:
    cipher_text = ""
    cipher_text_vals = []
    for char in plain_text:
        if char.isalpha():
            idx = ord(char.lower()) - ord('a')
            if offset == 1:
                x = idx + 1
                y = (a * x + b) % 26
                if y == 0:
                    y = 26
                cipher_char = chr((y - 1) + ord('a'))
            else:
                x = idx
                y = (a * x + b) % 26
                cipher_char = chr(y + ord('a'))
            cipher_text += cipher_char
            cipher_text_vals.append(y)
            
        else:
            cipher_text += char
    return [cipher_text, cipher_text_vals]

def decrypt(cipher_text: str, a: int, b: int, offset: int = 0) -> str:
    plain_text = ""
    a_inv = pow(a, -1, 26)
    for char in cipher_text:
        if char.isalpha():
            idx = ord(char.lower()) - ord('a')
            if offset == 1:
                y = idx + 1
                x = (a_inv * (y - b)) % 26
                if x == 0:
                    x = 26
                plain_char = chr((x - 1) + ord('a'))
            else:
                y = idx
                x = (a_inv * (y - b)) % 26
                plain_char = chr(x + ord('a'))
            plain_text += plain_char
        else:
            plain_text += char
    return plain_text

def get_all_decryptions(cipher_text: str, offset: int = 0):
    possible_plain_texts = []
    for a in range(1, 26):
        if gcd(a, 26) == 1:
            for b in range(26):
                plain_text = decrypt(cipher_text, a, b, offset)
                possible_plain_texts.append((plain_text, a, b))
    return possible_plain_texts

def guess_by_decrypted_texts(cipher_text: str, offset: int = 0) -> list[str]:
    possible_plain_texts = get_all_decryptions(cipher_text, offset)
    best_match = None
    best_score = float('inf')
    key = [0, 0]

    for (plain_text, a, b) in possible_plain_texts:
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
            k = (a,b)

    return [best_match, k] if best_match else []

def keyFromCorrespondence(correspondenceA : list[str, str], correspondenceB : list[str, str], offset : int = 0) -> np.array[int, int]:
    """Estimate affine key parameters from two plaintext-ciphertext pairs.

    Each correspondence argument should contain two characters representing a
    mapping pair ([cipher, plain]). Returns a NumPy array [a, b] for the affine relation
    y = a*x + b (mod m). If an inverse does not exist for the intermediate
    value, returns [-1, -1].
    """
    m = 26

    def to_zero_based(c: str) -> int:
        val = ord(c.lower()) - ord('a')
        if not 0 <= val < 26:
            raise ValueError("correspondence entries must be alphabetic letters")
        return val

    # Expected format: [cipher_letter, plain_letter]
    y1 = to_zero_based(correspondenceA[0])
    x1 = to_zero_based(correspondenceA[1])
    y2 = to_zero_based(correspondenceB[0])
    x2 = to_zero_based(correspondenceB[1])

    dy = (y1 - y2) % m
    dx = (x1 - x2) % m

    try:
        a = (dy * pow(int(dx), -1, m)) % m
    except ValueError:
        print("non-invertible")
        return np.array([-1, -1])

    b_zero = (y1 - a * x1) % m

    if offset == 1:
        # Convert b from 0-indexed form to 1-indexed affine form.
        b = (b_zero - a + 1) % m
        if b == 0:
            b = 26
    else:
        b = b_zero

    return np.array([a, b])

if __name__ == "__main__":
    k = guess_by_decrypted_texts("ZDU JEH WFC HWB DUN PDF HER DUR LDE RLR NNH JRH XHP AED LQR BUJ ABU BNS RIW SRU RGW LRN NHJ RBN ZDU WHB URI BUH URU ORC DMR QRB UJS RCI QPD URD APD FEZ CHN NLH WRN WSR RUO RCD MRX BCC QRH IIE RNN RIW DPD FEW RLM DEH EPH CBH NXS BZS BND URD AWS RLE LRU WSR LEL RUH ERH ZDC CRZ WBD UDA ZSH EHZ WRE NAE DLL PAH ODE BWR ZSB CIE RUN QDD TNP DFN SDF CIH NTP DFE ZCH NNL HWR NXS DSH NWS BNR UOR CDM RPD FEH CBH NBN LEW HCC", offset=1)
    print(k)