import string


def letter_frequencies(text: str) -> list[float]:
    counts = [0] * 26
    offset = 97
    text = text.lower()
    for char in text:
        num = ord(char) - offset
        counts[num] += 1
    frequencies = [count / len(text) for count in counts]
    return frequencies

def bigrams(text: str) -> dict[tuple[str, str], float]:
    text = text.lower()
    bigram_counts: dict[tuple[str, str], int] = {}
    for char in range(len(text) - 1):
        bigram = (text[char], text[char + 1])
        if bigram not in bigram_counts:
            bigram_counts[bigram] = 0
        bigram_counts[bigram] += 1

    num_bigrams = len(text) - 1
    bigram_frequencies = {
        bigram: count / num_bigrams for bigram, count in bigram_counts.items()
    }
    return bigram_frequencies



if __name__ == "__main__":
    text = "fdsaafdsaf"
    frequencies = letter_frequencies(text)
    alphabet = string.ascii_lowercase
    for i, freq in enumerate(frequencies):
        print(f"{alphabet[i]}: {freq}")
    
    text_bigrams = bigrams(text)
    for bigram, freq in text_bigrams.items():
        print(f"Bigram {bigram}: {freq}")
