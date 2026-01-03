# solution_bf.py - Brute-force reference solution for small n
import sys
import itertools

def brute_force_solution(a, k):
    """
    Brute-force solution for testing small n (n ≤ 8).
    Tries all possible swaps and partitions.
    """
    n = len(a)
    best = -10**18
    
    # Try all possible swaps (including no swap)
    for swap_i in range(-1, n):  # -1 means no swap
        for swap_j in range(swap_i + 1, n):
            # Create array with potential swap
            b = a[:]
            if swap_i != -1:
                b[swap_i], b[swap_j] = b[swap_j], b[swap_i]
            
            # Try all possible partitions into exactly k subarrays
            # We need k-1 split points between n-1 possible positions
            for splits in itertools.combinations(range(1, n), k-1):
                total = 0
                prev = 0
                
                # Calculate AND for each subarray
                for split in splits + (n,):  # Add end marker
                    # Compute AND of subarray b[prev:split]
                    if prev < split:
                        sub_and = b[prev]
                        for idx in range(prev + 1, split):
                            sub_and &= b[idx]
                        total += sub_and
                    prev = split
                
                best = max(best, total)
    
    return best

def solve_brute_force():
    """Main function for brute-force solution."""
    data = sys.stdin.read().strip().split()
    if not data:
        return
    
    it = iter(data)
    t = int(next(it))
    results = []
    
    for _ in range(t):
        n = int(next(it))
        k = int(next(it))
        a = [int(next(it)) for _ in range(n)]
        
        if n > 8:
            # Brute force is too slow for n > 8
            results.append("BF_TOO_SLOW")
        else:
            ans = brute_force_solution(a, k)
            results.append(str(ans))
    
    sys.stdout.write("\n".join(results))

if __name__ == "__main__":
    solve_brute_force()