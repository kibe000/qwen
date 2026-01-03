# generator.py - Test case generator for "Array Partitioning and Bitwise AND Maximization"
import random
import sys
import math

def generate_random_test(t, max_n=2000, max_k=2000, max_val=10**9):
    """
    Generate random test cases with constraints.
    
    Args:
        t: Number of test cases
        max_n: Maximum n per test case
        max_k: Maximum k per test case
        max_val: Maximum array value
    """
    test_cases = []
    total_n = 0
    
    for _ in range(t):
        # Ensure total n doesn't exceed 2000
        remaining_n = 2000 - total_n
        if remaining_n <= 0:
            break
            
        # Generate n and k
        n = random.randint(1, min(max_n, remaining_n))
        k = random.randint(1, min(n, max_k))
        
        # Generate array with interesting bit patterns
        a = []
        
        # Mix of random numbers and numbers with common bits
        for i in range(n):
            # 30% chance to create numbers with common high bits
            if random.random() < 0.3 and i > 0:
                # Take previous number and modify some bits
                base = a[-1]
                # Flip some random bits
                mask = random.randint(1, (1 << 20) - 1)
                val = base ^ mask
                if val == 0:
                    val = random.randint(1, max_val)
            else:
                # Generate random number, biased toward smaller numbers for more AND>0
                if random.random() < 0.7:
                    val = random.randint(1, min(max_val, 1023))  # Smaller range
                else:
                    val = random.randint(1, max_val)
            
            a.append(val)
        
        test_cases.append((n, k, a))
        total_n += n
    
    return test_cases

def generate_edge_cases():
    """Generate specific edge cases."""
    cases = []
    
    # Case 1: k = 1 (AND of whole array)
    cases.append((5, 1, [7, 3, 15, 31, 63]))
    
    # Case 2: k = n (sum of individual elements)
    cases.append((4, 4, [1, 2, 4, 8]))
    
    # Case 3: All elements equal
    cases.append((6, 3, [255, 255, 255, 255, 255, 255]))
    
    # Case 4: All powers of 2 (minimal AND)
    cases.append((5, 2, [1, 2, 4, 8, 16]))
    
    # Case 5: Single element
    cases.append((1, 1, [42]))
    
    # Case 6: Maximum n (stress test)
    # We'll generate this separately
    
    return cases

def generate_qwen_breaking_cases():
    """Generate cases that specifically break Qwen's logic."""
    cases = []
    
    # Case that breaks "if k >= 3: return sum(array)"
    # Qwen would return 15, but correct is less
    cases.append((4, 3, [1, 2, 4, 8]))
    
    # Another case with k=3 where sum is wrong
    cases.append((5, 3, [7, 7, 7, 3, 3]))
    
    # Case where swap actually helps
    cases.append((6, 2, [15, 31, 7, 3, 63, 127]))
    
    return cases

def write_test_cases(test_cases, filename_prefix="test"):
    """Write test cases to files."""
    
    # Write input
    with open(f"{filename_prefix}.in", "w") as f:
        f.write(f"{len(test_cases)}\n")
        for n, k, a in test_cases:
            f.write(f"{n} {k}\n")
            f.write(" ".join(map(str, a)) + "\n")
    
    print(f"Generated {len(test_cases)} test cases")
    print(f"Input written to {filename_prefix}.in")

def main():
    """Main generator function."""
    print("Test Case Generator for: Array Partitioning and Bitwise AND Maximization")
    print("=" * 70)
    
    # Generate different types of tests
    all_cases = []
    
    # 1. Edge cases
    print("\n1. Generating edge cases...")
    edge_cases = generate_edge_cases()
    all_cases.extend(edge_cases)
    print(f"   Added {len(edge_cases)} edge cases")
    
    # 2. Qwen-breaking cases
    print("\n2. Generating Qwen-breaking cases...")
    qwen_cases = generate_qwen_breaking_cases()
    all_cases.extend(qwen_cases)
    print(f"   Added {len(qwen_cases)} Qwen-breaking cases")
    
    # 3. Random cases (small, for brute-force verification)
    print("\n3. Generating small random cases (n ≤ 8)...")
    small_random = generate_random_test(5, max_n=8, max_k=8, max_val=255)
    all_cases.extend(small_random)
    print(f"   Added {len(small_random)} small random cases")
    
    # 4. Random cases (medium)
    print("\n4. Generating medium random cases...")
    medium_random = generate_random_test(3, max_n=100, max_k=50, max_val=10**6)
    all_cases.extend(medium_random)
    print(f"   Added {len(medium_random)} medium random cases")
    
    # 5. Random cases (large, but within total n ≤ 2000)
    print("\n5. Generating large random cases...")
    large_random = generate_random_test(2, max_n=1000, max_k=500, max_val=10**9)
    all_cases.extend(large_random)
    print(f"   Added {len(large_random)} large random cases")
    
    # 6. Maximum constraint case (single test with n=2000)
    print("\n6. Generating maximum constraint case...")
    n_max = 2000
    k_max = 1000
    a_max = []
    for i in range(n_max):
        # Mix of patterns for interesting test
        if i % 3 == 0:
            a_max.append(random.randint(1, 1023))
        elif i % 3 == 1:
            a_max.append(random.getrandbits(30) & ((1 << 20) - 1))
        else:
            a_max.append(random.randint(1, 10**9))
    
    # Ensure total n doesn't exceed 2000
    existing_n = sum(n for n, _, _ in all_cases)
    if existing_n + n_max <= 2000:
        all_cases.append((n_max, k_max, a_max))
        print(f"   Added maximum constraint case (n={n_max}, k={k_max})")
    else:
        print(f"   Skipped maximum case (would exceed total n limit)")
    
    # Write all test cases
    print("\n" + "=" * 70)
    total_n = sum(n for n, _, _ in all_cases)
    print(f"Total: {len(all_cases)} test cases, {total_n} total n")
    
    write_test_cases(all_cases, "generated_test")
    
    print("\n" + "=" * 70)
    print("Usage instructions:")
    print(f"1. Test with solution: python3 solution.py < generated_test.in")
    print(f"2. Test with brute-force: python3 solution_bf.py < generated_test.in")
    print(f"3. Compare outputs: diff output1 output2")
    print(f"4. Validate constraints: total n = {total_n} ≤ 2000")
    
    # Generate a simple validation script
    with open("validate.py", "w") as f:
        f.write("""#!/usr/bin/env python3
# validate.py - Simple test case validator
import sys

def validate_test_cases(filename):
    with open(filename, 'r') as f:
        data = f.read().strip().split()
    
    if not data:
        print("Empty file")
        return False
    
    it = iter(data)
    t = int(next(it))
    total_n = 0
    
    print(f"Checking {t} test cases...")
    
    for case_idx in range(t):
        try:
            n = int(next(it))
            k = int(next(it))
            a = [int(next(it)) for _ in range(n)]
        except StopIteration:
            print(f"Error: Incomplete test case {case_idx+1}")
            return False
        
        # Check constraints
        if not (1 <= k <= n <= 2000):
            print(f"Error in case {case_idx+1}: n={n}, k={k}")
            return False
        
        for val in a:
            if not (1 <= val <= 10**9):
                print(f"Error in case {case_idx+1}: value {val} out of bounds")
                return False
        
        total_n += n
        if total_n > 2000:
            print(f"Error: Total n exceeds 2000 at case {case_idx+1}")
            return False
    
    print(f"✓ All test cases valid")
    print(f"✓ Total n = {total_n} ≤ 2000")
    print(f"✓ All values in [1, 10^9]")
    return True

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 validate.py <input_file>")
        sys.exit(1)
    
    if validate_test_cases(sys.argv[1]):
        sys.exit(0)
    else:
        sys.exit(1)
""")
    
    print(f"\nValidation script created: validate.py")
    print(f"Run: python3 validate.py generated_test.in")

if __name__ == "__main__":
    main()