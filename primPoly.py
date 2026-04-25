
def poly_degree(p: int) -> int:
    return p.bit_length() - 1

def poly_mul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r

def poly_divmod(a: int, b: int) -> tuple[int, int]:
    if b == 0:
        raise ZeroDivisionError("polynomial division by zero")
    qb = poly_degree(b)
    q = 0
    r = a
    while r and poly_degree(r) >= qb:
        shift = poly_degree(r) - qb
        q ^= 1 << shift
        r ^= b << shift
    return q, r

def poly_mod(a: int, m: int) -> int:
    return poly_divmod(a, m)[1]

def poly_gcd(a: int, b: int) -> int:
    while b:
        a, b = b, poly_mod(a, b)
    return a

def poly_pow_mod(base: int, exp: int, mod_poly: int) -> int:
    result = 1
    base = poly_mod(base, mod_poly)
    while exp:
        if exp & 1:
            result = poly_mod(poly_mul(result, base), mod_poly)
        exp >>= 1
        if exp:
            base = poly_mod(poly_mul(base, base), mod_poly)
    return result

def prime_factors(n: int) -> set[int]:
    factors = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.add(d)
            n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        factors.add(n)
    return factors

def frobenius_power(k: int, mod_poly: int) -> int:
    x = 2  # represents the polynomial 'x'
    for _ in range(k):
        x = poly_mod(poly_mul(x, x), mod_poly)
    return x

def is_irreducible(poly: int) -> bool:
    if poly < 2:
        return False
    if (poly & 1) == 0:
        return False
    n = poly_degree(poly)
    if n == 1:
        return True  
    if frobenius_power(n, poly) != 2:
        return False
    for p in prime_factors(n):
        g = poly_gcd(poly, frobenius_power(n // p, poly) ^ 2)
        if g != 1:
            return False
    return True

def is_primitive_polynomial(poly: int) -> bool:
    if not is_irreducible(poly):
        return False
    n = poly_degree(poly)
    order = (1 << n) - 1
    x = 2
    for p in prime_factors(order):
        if poly_pow_mod(x, order // p, poly) == 1:
            return False
    return True

def polyToN(n):
    prims = []
    for p in range(0, 1 << (n + 1)):  
        if is_primitive_polynomial(p):
            prims.append(p)
    return prims

if __name__ == "__main__":
    #poly = 0b10010
   # print(is_primitive_polynomial(poly))          
    print(list(map(bin, polyToN(3))))