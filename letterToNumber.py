from typing import Iterator, Tuple

def alphabet_to_number(shift: int) -> Iterator[Tuple[str, int]]:
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    return zip(alphabet, range(shift, shift + len(alphabet)))

def string_to_numbers(s: str, shift: int) -> Iterator[Tuple[str, int]]:
    out = []
    for char in s:
        out.append((char, (ord(char) - ord('a') + shift) % 26))
    return out


if __name__ == "__main__":
    #print(list(alphabet_to_number(0)))
    print(list(string_to_numbers("cheese", 0)))

