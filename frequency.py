import string


def letter_frequencies(text: str) -> list[float]:
    counts = [0] * 26
    offset = 97
    text = text.lower().strip()
    for char in text:
        num = ord(char) - offset
        counts[num] += 1
    frequencies = [count / len(text) for count in counts]
    return frequencies

def ngrams(text: str, n: int) -> dict[tuple[str, ...], float]:
    text = text.lower().strip()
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


if __name__ == "__main__":
    text = "fdsaafdsaf"
    frequencies = letter_frequencies(text)
    alphabet = string.ascii_lowercase
    for i, freq in enumerate(frequencies):
        print(f"{alphabet[i]}: {freq}")
    
    text_ngrams = ngrams(text, 3)
    for ngram, freq in text_ngrams.items():
        print(f"N-gram {ngram}: {freq}")
