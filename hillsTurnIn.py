import numpy as np
import math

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




def decrypt(text: str, n: int) -> list[str, np.matrix]:
    text = ''.join(c.lower() for c in text if c.isalpha())
    if len(text) % n != 0:
        text += 'a' * (n - len(text) % n)

    chunks = [
        np.array([ord(c) - ord('a') for c in text[i:i+n]], dtype=int)
        for i in range(0, len(text), n)
    ]

    best_match = None
    best_score = float('inf')
    k = None

    for values in np.ndindex(tuple([26] * (n * n))):
        matrix = np.array(values, dtype=int).reshape(n, n)


        det = int(round(np.linalg.det(matrix))) % 26
        if math.gcd(det % 26, 26) != 1:
            continue

        curr = ""
        for chunk in chunks:
            result = (chunk @ matrix) % 26
            curr += ''.join(chr(int(x) + ord('a')) for x in result)

        score = 0.0

        letter_freqs = letter_frequencies(curr)
        for i, freq in enumerate(letter_freqs):
            letter = chr(ord('a') + i)
            score += abs(freq - letter_frequency_table.get(letter, 0.0))

        for ngram, freq in ngrams(curr, 2).items():
            bg = ''.join(ngram)
            score += abs(freq - bigraph_frequency_table.get(bg, 0.0))

        for ngram, freq in ngrams(curr, 3).items():
            tg = ''.join(ngram)
            score += abs(freq - trigraph_frequency_table.get(tg, 0.0))

        if score < best_score:
            best_score = score
            best_match = curr
            k = matrix.copy()
        

    return [best_match, k]
            
def letter_frequencies(text: str) -> list[float]:
    counts = [0] * 26
    offset = 97
    text = text.lower().replace(" ", "")
    if len(text) == 0:
        return counts
    for char in text:
        num = ord(char) - offset
        if 0 <= num < 26:
            counts[num] += 1
    frequencies = [count / len(text) for count in counts]
    return frequencies

def ngrams(text: str, n: int) -> dict[tuple[str, ...], float]:
    text = text.lower().replace(" ", "")
    num_ngrams = len(text) - n + 1
    if num_ngrams <= 0:
        return {}
    ngram_counts: dict[tuple[str, ...], int] = {}
    for idx in range(len(text) - n + 1):
        ngram = tuple(text[idx : idx + n])
        if ngram not in ngram_counts:
            ngram_counts[ngram] = 0
        ngram_counts[ngram] += 1

    ngram_frequencies = {
        ngram: count / num_ngrams for ngram, count in ngram_counts.items()
    }
    return ngram_frequencies
        
        

if __name__ == "__main__":
    print(decrypt("AVA CAC AVR ZEY HRA KFF PJD ADP FBA VYC RUE OYY MGO ZVO XKV ECJ MIG GPB FLN TVE WAH BWQ OEG KLG ZUM GOZ QAX KLD FCJ QFR OID SIJ EIV EVA WWV AAV ZVD TUL PJA VZV DTH YWI RGR BIG LDV EAV WQG UQJ FFS EMI WPF MQO AVB HXX HBE CVL AVF FCM QQP JHU RJY CPU EYO UHV RZQ CPM AMZ IOZ ECO UDA DPC KXO FEA VAO UQC MDH MGO ZPW TEE ZFB KOH VRT JPJ D", 2))




