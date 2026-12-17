"""Analyse gaps between consecutive prime numbers."""
import math
from collections import Counter

def sieve(limit):
    """All primes up to limit via the sieve of Eratosthenes."""
    is_prime = [True] * (limit + 1)
    is_prime[0:2] = [False, False]
    for n in range(2, int(limit ** 0.5) + 1):
        if is_prime[n]:
            step = n
            start = n * n
            is_prime[start:limit + 1:step] = \
                [False] * ((limit - start) // step + 1)
    return [n for n, flag in enumerate(is_prime) if flag]

def gaps(primes):
    return [(primes[i + 1] - primes[i], primes[i], primes[i + 1])
            for i in range(len(primes) - 1)]

def gap_records(primes):
    """Gaps that set a new maximum when they first appear."""
    records, best = [], 0
    for gap, start, end in gaps(primes):
        if gap > best:
            best = gap
            records.append((gap, start, end))
    return records

def prime_pairs(primes, difference):
    prime_set = set(primes)
    return [(p, p + difference) for p in primes
            if p + difference in prime_set]

def density_report(limit, primes):
    estimate = limit / math.log(limit)
    return (f"pi({limit}) = {len(primes)} primes; "
            f"n/ln(n) estimate = {estimate:.0f} "
            f"(ratio {len(primes) / estimate:.3f})")

def gap_histogram(primes, top=8):
    counts = Counter(gap for gap, _, _ in gaps(primes))
    lines = []
    for gap, count in sorted(counts.items())[:top]:
        bar = "#" * max(1, count * 40 // max(counts.values()))
        lines.append(f"  gap {gap:2}: {count:4} {bar}")
    return "\n".join(lines)

def is_prime(n):
    if n < 2:
        return False
    for factor in range(2, int(n ** 0.5) + 1):
        if n % factor == 0:
            return False
    return True

def next_prime(n):
    candidate = n + 1
    while not is_prime(candidate):
        candidate += 1
    return candidate

def extra_demo():
    print("\nnext_prime(1000) =", next_prime(1000),
          "| is_prime(7919) =", is_prime(7919),
          "| is_prime(7920) =", is_prime(7920))

def demo():
    limit = 10000
    primes = sieve(limit)
    print(density_report(limit, primes))
    print("First 15 primes:", primes[:15])
    print("Largest prime below limit:", primes[-1])
    all_gaps = gaps(primes)
    biggest = max(all_gaps)
    print(f"\nBiggest gap: {biggest[0]} between {biggest[1]} and {biggest[2]}")
    print("Average gap:", round(sum(g for g, _, _ in all_gaps)
                                 / len(all_gaps), 2))
    print("\nRecord-breaking gaps:")
    for gap, start, end in gap_records(primes):
        print(f"  gap {gap:2} after {start} -> {end}")
    for name, diff in [("twin", 2), ("cousin", 4), ("sexy", 6)]:
        pairs = prime_pairs(primes, diff)
        print(f"{name.capitalize()} prime pairs (diff {diff}): "
              f"{len(pairs)} e.g. {pairs[:3]}")
    print("\nGap histogram:\n" + gap_histogram(primes))
    extra_demo()

if __name__ == "__main__":
    demo()
