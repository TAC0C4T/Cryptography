import string

def decrypt(ciphertext : str, key : str) -> str:
    ciphertext = ciphertext.lower().replace(" ", "")
    plaintext = ""
    key_length = len(key)
    for i, char in enumerate(ciphertext):
        shift = ord(key[i % key_length]) - ord('a')
        plaintext += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
    return plaintext

def generate_strings(n: int) -> list[str]:
    return generate_strings_of_length(n)

def generate_strings_of_length(n: int) -> list[str]:
    if n == 0:
        return [""]
    if n == 1:
        return list(string.ascii_lowercase)
    return [s + c for s in generate_strings_of_length(n - 1) for c in string.ascii_lowercase]



def kasiski_test(ciphertext: str, min_seq_len: int = 3, max_seq_len: int = 15, max_key_length: int = 100) -> list[tuple[int, int]]:
    text = "".join(ch for ch in ciphertext.lower() if ch.isalpha())
    candidate_counts: dict[int, int] = {}

    for n in range(min_seq_len, max_seq_len + 1):
        positions: dict[str, list[int]] = {}
        for i in range(len(text) - n + 1):
            seq = text[i : i + n]
            positions.setdefault(seq, []).append(i)

        for seq_positions in positions.values():
            if len(seq_positions) < 2:
                continue

            distances = [
                seq_positions[i + 1] - seq_positions[i]
                for i in range(len(seq_positions) - 1)
            ]

            g = distances[0]
            for dist in distances[1:]:
                g = gcd(g, dist)

            for k in range(2, min(g, max_key_length) + 1):
                if g % k == 0:
                    candidate_counts[k] = candidate_counts.get(k, 0) + 1

    return sorted(candidate_counts.items(), key=lambda item: (-item[1], item[0]))


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a
    
    
def decryptNoKey(ciphertext : str, maxKeyLength : int = 100):
    ciphertext = "".join(ch.lower() for ch in ciphertext if ch.isalpha())
    candidate_lengths = [length for length, _ in kasiski_test(
        ciphertext, max_key_length=maxKeyLength
    )]
    if not candidate_lengths:
        candidate_lengths = list(range(1, min(maxKeyLength, 12) + 1))

    def shift_text(text: str, shift: int) -> str:
        return "".join(
            chr((ord(ch) - ord('a') - shift) % 26 + ord('a'))
            for ch in text
        )

    best_key = None
    best_plaintext = None
    best_score = float('inf')

    for length in candidate_lengths:
        key_chars = []
        for offset in range(length):
            column = ciphertext[offset::length]
            best_column_score = float('inf')
            best_shift = 0

            for shift in range(26):
                decrypted_column = shift_text(column, shift)
                column_score = guess_by_decrypted_texts(decrypted_column, 0)[1]
                if column_score < best_column_score:
                    best_column_score = column_score
                    best_shift = shift

            key_chars.append(chr(ord('a') + best_shift))

        key = "".join(key_chars)
        plaintext = decrypt(ciphertext, key)
        plaintext_score = guess_by_decrypted_texts(plaintext, 0)[1]

        if plaintext_score < best_score:
            best_score = plaintext_score
            best_key = key
            best_plaintext = plaintext

    if best_key is not None:
        print(best_key)
        return best_key, best_plaintext
            
def score(k : str):
    return guess_by_decrypted_texts(k, 0)[1]
            
def letter_frequencies(text: str) -> list[float]:
    """Compute normalized frequency for each letter a-z in the input text.

    The text is lowercased and spaces are removed before counting. Characters
    outside a-z are ignored in the counts. The returned list has 26 entries,
    where index 0 corresponds to 'a' and index 25 corresponds to 'z'.
    """
    counts = [0] * 26
    offset = 97
    text = text.lower().replace(" ", "")
    for char in text:
        num = ord(char) - offset
        if 0 <= num < 26:
            counts[num] += 1
    frequencies = [count / len(text) for count in counts]
    return frequencies

def ngrams(text: str, n: int) -> dict[tuple[str, ...], float]:
    """Return relative frequencies of n-grams in the input text.

    The text is lowercased and spaces are removed first. Each n-gram is stored
    as a tuple of characters, and the result maps each observed n-gram to its
    frequency count divided by the total number of n-grams.
    """
    text = text.lower().replace(" ", "")
    ngram_counts: dict[tuple[str, ...], int] = {}
    for idx in range(len(text) - n + 1):
        ngram = tuple(text[idx : idx + n])
        if ngram not in ngram_counts:
            ngram_counts[ngram] = 0
        ngram_counts[ngram] += 1

    num_ngrams = len(text) - n + 1
    ngram_frequencies = {
        ngram: count / num_ngrams for ngram, count in ngram_counts.items()
    }
    return ngram_frequencies



def guess_by_decrypted_texts(cipher_text: str, offset: int = 0) -> list[str]:
    #possible_plain_texts = get_all_decryptions(cipher_text, offset)
    possible_plain_texts = [cipher_text]
    best_match = None
    best_score = float('inf')
    key = [0, 0]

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

    return [best_match, score] if best_match else []

letter_frequency_table = {
    'a': 0.082, 'b': 0.015, 'c': 0.028, 'd': 0.043, 'e': 0.127,
    'f': 0.022, 'g': 0.020, 'h': 0.061, 'i': 0.070, 'j': 0.002,
    'k': 0.008, 'l': 0.040, 'm': 0.024, 'n': 0.067, 'o': 0.075,
    'p': 0.019, 'q': 0.001, 'r': 0.060, 's': 0.063, 't': 0.091,
    'u': 0.028, 'v': 0.010, 'w': 0.024, 'x': 0.002, 'y': 0.020,
    'z': 0.001
}

bigraph_frequency_table = {
    'th': 0.029, 'he': 0.0248, 'in': 0.0187, 'er': 0.0173,
    'an': 0.0165, 're': 0.0138, 'es': 0.0135, 'st': 0.0119,
    'on': 0.0117, 'nd': 0.0114, 'en': 0.0113, 'at': 0.0108,
    'nt': 0.0108, 'ed': 0.0104, 'ea': 0.0101, 'to': 0.01,
    'or': 0.0096, 'ti': 0.0096, 'ha': 0.0094, 'ar': 0.0089,
    'ng': 0.0089, 'is': 0.0089, 'it': 0.0088, 'te': 0.0088,
    'ou': 0.0085, 'et': 0.0084, 'of': 0.0082, 'al': 0.0082,
    'as': 0.008, 'le': 0.0074, 'se': 0.0073, 'hi': 0.0072,
    'sa': 0.0068, 'ra': 0.0064, 'ro': 0.0064, 'ne': 0.0064,
    've': 0.0063, 'me': 0.0062, 'ri': 0.0062, 'so': 0.006,
    'de': 0.0059, 'll': 0.0058, 'ta': 0.0058, 'li': 0.0057,
    'si': 0.0057, 'el': 0.0055, 'ec': 0.0052, 'co': 0.0052,
    'no': 0.0052, 'ot': 0.0051, 'ma': 0.005, 'di': 0.005,
    'ic': 0.0049, 'la': 0.0049, 'ho': 0.0049, 'om': 0.0048,
    'tt': 0.0048, 'na': 0.0048, 'sh': 0.0047, 'ch': 0.0046,
    'be': 0.0046, 'ss': 0.0046, 'rt': 0.0046, 'ee': 0.0045,
    'em': 0.0045, 'ns': 0.0044, 'rs': 0.0044, 'ce': 0.0043,
    'ur': 0.0042, 'ei': 0.0041, 'ca': 0.0041, 'io': 0.0041,
    'ac': 0.004, 'ts': 0.004, 'da': 0.0039, 'lo': 0.0039,
    'us': 0.0039, 'wa': 0.0038, 'ni': 0.0038, 'dt': 0.0038,
    'pe': 0.0038, 'fo': 0.0038, 'ew': 0.0037, 'ut': 0.0037,
    'wi': 0.0036, 'il': 0.0036, 'eo': 0.0036, 'ly': 0.0036,
    'wh': 0.0036, 'ad': 0.0035, 'un': 0.0034, 'ow': 0.0034,
    'tr': 0.0034, 'nc': 0.0033, 'ft': 0.0033, 'do': 0.0032,
    'ge': 0.0032, 'ep': 0.0032, 'mo': 0.0032, 'we': 0.0031
}

trigraph_frequency_table = {
    'the': 0.0187, 'and': 0.0078, 'ing': 0.0069, 'her': 0.0042,
    'tha': 0.0037, 'ent': 0.0036, 'ere': 0.0033, 'ion': 0.0033,
    'eth': 0.0032, 'nth': 0.0032, 'hat': 0.0031, 'int': 0.0029,
    'for': 0.0028, 'all': 0.0027, 'sth': 0.0026, 'ter': 0.0026,
    'est': 0.0026, 'tio': 0.0026, 'his': 0.0025, 'oft': 0.0024,
    'hes': 0.0024, 'ith': 0.0024, 'ers': 0.0024, 'ati': 0.0024,
    'oth': 0.0023, 'fth': 0.0023, 'dth': 0.0023, 'ver': 0.0022,
    'tth': 0.0022, 'thi': 0.0022, 'rea': 0.0021, 'san': 0.0021,
    'wit': 0.0021, 'ate': 0.0020, 'are': 0.0020, 'ear': 0.0019,
    'res': 0.0019, 'ont': 0.0018, 'tin': 0.0018, 'ess': 0.0018,
    'rth': 0.0018, 'was': 0.0018, 'sof': 0.0018, 'ean': 0.0017,
    'you': 0.0017, 'sin': 0.0017, 'sto': 0.0017, 'ist': 0.0017,
    'edt': 0.0016, 'eof': 0.0016, 'eve': 0.0016, 'one': 0.0016,
    'ast': 0.0016, 'ons': 0.0016, 'din': 0.0016, 'ome': 0.0016,
    'con': 0.0016, 'era': 0.0016, 'sta': 0.0015, 'our': 0.0015,
    'nce': 0.0015, 'ted': 0.0015, 'ght': 0.0015, 'hem': 0.0015,
    'man': 0.0015, 'hen': 0.0015, 'not': 0.0015, 'ore': 0.0015,
    'out': 0.0015, 'ort': 0.0015, 'esa': 0.0015, 'ert': 0.0015,
    'she': 0.0014, 'ant': 0.0014, 'ngt': 0.0014, 'edi': 0.0014,
    'eri': 0.0014, 'ein': 0.0014, 'ndt': 0.0014, 'nto': 0.0014,
    'att': 0.0014, 'eco': 0.0013, 'ave': 0.0013, 'men': 0.0013,
    'hin': 0.0013, 'hea': 0.0013, 'ive': 0.0013, 'eda': 0.0013,
    'ine': 0.0013, 'ran': 0.0013, 'hec': 0.0013, 'tan': 0.0013,
    'rin': 0.0013, 'ill': 0.0013, 'nde': 0.0013, 'tho': 0.0013,
    'han': 0.0013, 'com': 0.0012, 'igh': 0.0012, 'ain': 0.0012,
}
if __name__ == "__main__":
    ciphertext = "CYY UBD SLS LNY WMA XZW"
    key = "gunsnroses"
    print(decryptNoKey(ciphertext))