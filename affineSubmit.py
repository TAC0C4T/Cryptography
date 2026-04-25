import string
import numpy as np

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

def keyFromCorrespondence(correspondenceA : list[str, str], correspondenceB : list[str, str], offset : int = 0) -> np.array[int, int]:
    """Estimate affine key parameters from two plaintext-ciphertext pairs.

    Each correspondence argument should contain two characters representing a
    mapping pair ([cipher, plain]). Returns a NumPy array [a, b] for the affine relation
    y = a*x + b (mod m). If an inverse does not exist for the intermediate
    value, returns [-1, -1].
    """
    map(lambda x : x.lower(), correspondenceA)
    map(lambda x : x.lower(), correspondenceB)
    m = 26
    e1 = [ord(correspondenceA[0]) + offset, ord(correspondenceA[1]) + offset]
    e1 = np.array(e1)
    
    e2 = [ord(correspondenceB[0]) + offset, ord(correspondenceB[1]) + offset]
    e2 = np.array(e2)

    ed = (e1 - e2) % m
    
    try:
        ed[0] = (ed[0] * pow(int(ed[1]), -1, m)) % m
    except:
        print("non-invertible")
        return np.array([-1, -1])
    
    ed[1] = (e1 - (e1[1] * ed[0]))[0] % m
    
    return ed

def decrypt(cipher_text: str, a: int, b: int) -> str:
    """Decrypt an affine cipher string using key parameters a and b.

    Alphabetic characters are converted to lowercase during decryption and
    transformed with x = a^{-1}(y - b) mod 26. Non-alphabetic characters are
    preserved unchanged.
    """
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
    


if __name__ == "__main__":
    text = "TAFKH KAR ORFM TDKA FDEMDSR UVVORRRRRRRRRR" #CipherText
    frequencies = letter_frequencies(text)
    alphabet = string.ascii_lowercase
    sorted_letters = sorted(
        zip(alphabet, frequencies), key=lambda item: item[1], reverse=True
    )
    for letter, freq in sorted_letters:
        print(f"{letter}: {freq}")
    
    text_ngrams = ngrams(text, 2) #Find bigraphs
    sorted_ngrams = sorted(text_ngrams.items(), key=lambda item: item[1], reverse=True)
    for ngram, freq in sorted_ngrams:
        print(f"N-gram {ngram}: {freq}")
    
    text_ngrams = ngrams(text, 3) #Find trigraphs
    sorted_ngrams = sorted(text_ngrams.items(), key=lambda item: item[1], reverse=True)
    for ngram, freq in sorted_ngrams:
        print(f"N-gram {ngram}: {freq}")
        
    print(keyFromCorrespondence(['A', 'H'], ['R', 'E'], offset=0))