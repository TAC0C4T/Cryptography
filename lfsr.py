def lfsr_keystream(initial_state, taps, max_iterations=None):
    if isinstance(initial_state, int):
        state = initial_state
        n = state.bit_length()
    else:
        n = len(initial_state)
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

if __name__ == "__main__":
    initial_state = [1, 1, 0, 0, 1]
    taps = [0, 2] 
    keystream = lfsr_keystream(initial_state, taps)
    print(f"Keystream: {keystream[:50]}")
    print(f"Length: {len(keystream)}")