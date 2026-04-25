def lfsr_keystream(initial_state, taps, n, max_iterations=None):
    if isinstance(initial_state, int):
        state = initial_state
        #n = state.bit_length()
    else:
        #n = len(initial_state)
        state = int(''.join(map(str, initial_state)), 2)

    keystream = []
    seen_states = {state}
    max_iter = max_iterations or 100000

    for _ in range(max_iter):
        keystream.append(state & 1)

        feedback = 0
        for tap in taps:
            feedback ^= (state >> tap) & 1

        state = (state >> 1) | (feedback << (n - 1))

        if state in seen_states:
            break
        seen_states.add(state)

    return keystream[::-1]

def longest(taps, n):
    if not taps:
        return [], []

    #n = max(taps) + 1
    best_state = None
    best_keystream = []

    for state in range(1, 1 << n):  # skip all-zero state
        ks = lfsr_keystream(state, taps)
        if len(ks) > len(best_keystream):
            best_keystream = ks
            best_state = state
            if len(best_keystream) == (1 << n) - 1:  # maximal possible period
                break

    best_state_bits = [((best_state >> i) & 1) for i in range(n - 1, -1, -1)]
    return best_state_bits, best_keystream

if __name__ == "__main__":
    initial_state = [1, 1, 1, 1]
    taps = [0, 1] 
    n = 5
    keystream = lfsr_keystream(initial_state, taps, n, 300)
    print(keystream)

    # keystream_int = int(''.join(map(str, keystream)), 2)

    # inputs = [0b0111, 0b0011, 0b1101]  # 7, 3, 13
    

    # for inp in inputs:
    #     result = (keystream_int & 15)  ^ inp
        
    #     print(f"{bin(inp)} XOR {bin(keystream_int & 15)} = {bin(result)} ({result})")
    #     keystream_int = keystream_int >> 4