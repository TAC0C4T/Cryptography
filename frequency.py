import string


def letter_frequencies(text: str) -> list[float]:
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


if __name__ == "__main__":
    text = "AVA CAC AVR ZEY HRA KFF PJD ADP FBA VYC RUE OYY MGO ZVO XKV ECJ MIG GPB FLN TVE WAH BWQ OEG KLG ZUM GOZ QAX KLD FCJ QFR OID SIJ EIV EVA WWV AAV ZVD TUL PJA VZV DTH YWI RGR BIG LDV EAV WQG UQJ FFS EMI WPF MQO AVB HXX HBE CVL AVF FCM QQP JHU RJY CPU EYO UHV RZQ CPM AMZ IOZ ECO UDA DPC KXO FEA VAO UQC MDH MGO ZPW TEE ZFB KOH VRT JPJ D"
    frequencies = letter_frequencies(text)
    alphabet = string.ascii_lowercase
    sorted_letters = sorted(
        zip(alphabet, frequencies), key=lambda item: item[1], reverse=True
    )
    for letter, freq in sorted_letters:
        print(f"{letter}: {freq}")
    
    text_ngrams = ngrams(text, 2)
    sorted_ngrams = sorted(text_ngrams.items(), key=lambda item: item[1], reverse=True)
    for ngram, freq in sorted_ngrams:
        print(f"N-gram {ngram}: {freq}")
    
    text_ngrams = ngrams(text, 3)
    sorted_ngrams = sorted(text_ngrams.items(), key=lambda item: item[1], reverse=True)
    for ngram, freq in sorted_ngrams:
        print(f"N-gram {ngram}: {freq}")
