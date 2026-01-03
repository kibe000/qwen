# Solution Explanation: Array Partitioning and Bitwise AND Maximization

## Problem Recap
You are given an array `a` of length `n`. You may perform **at most one** swap of any two elements. Then, you must partition the array into **exactly `k`** contiguous, non-empty subarrays. The score is the **sum** of **bitwise AND** of elements within each subarray. Find the **maximum possible score**.

## Core Algorithm Strategy

### 1. Key Insight: Bitwise AND Properties
The critical observation is that bitwise AND has a **monotonic decreasing property**:
- Adding more elements to a set cannot increase their AND value
- Formally: `(x & y) ≤ min(x, y)`
This means for any subarray, extending it left or right will never increase its AND value.

### 2. Precomputation Phase
We precompute `and_val[i][j]` = bitwise AND of subarray `a[i..j]` (0-indexed):
- `and_val[i][i] = a[i]`
- `and_val[i][j] = and_val[i][j-1] & a[j]` for `j > i`
**Time**: O(n²), **Space**: O(n²)

### 3. Dynamic Programming Formulation

#### State Definition
Let `dp[i][p]` = maximum total score achievable using the **first i elements** (1-based) partitioned into **exactly p subarrays**.

#### Recurrence Relation
For `dp[i][p]`, consider where the last subarray ends. If it starts at position `j` (1-based):

`dp[i][p] = max(dp[j-1][p-1] + and_val[j-1][i-1]) for all j where p ≤ j ≤ i`

Where `and_val[j-1][i-1]` is the AND of elements from position `j` to `i` (converted to 0-based).

#### Base Cases
- `dp[0][0] = 0`
- `dp[i][0] = -∞` for `i > 0` (impossible to have 0 subarrays with elements)
- `dp[i][p] = -∞` for `p > i` (cannot have more subarrays than elements)

#### Final Answer
`answer = dp[n][k]` for the no-swap case.

### 4. Handling the Swap Operation

#### The Challenge
A naive approach would try all O(n²) possible swaps, running DP for each → O(n⁴k), too slow.

#### Our Optimization
We observe that the swap operation is only beneficial if it creates a subarray with a **higher AND value**. The best candidate for this is swapping the pair `(i, j)` that maximizes `a[i] & a[j]`.

**Why this works**:
1. After swapping, these two elements become neighbors
2. Their high pairwise AND can "anchor" a subarray with good value
3. Other swaps are unlikely to yield better results

#### Implementation Approach
1. **Case A**: No swap → run DP on original array
2. **Case B**: Swap best pair → treat them as fixed neighbors, run DP on modified array
3. **Answer** = max(Case A, Case B)

## Complete Algorithm Steps

### Step 1: Precompute AND Values
For the original array (and later for swapped array), compute `and_val[i][j]` for all `0 ≤ i ≤ j < n`.

### Step 2: DP Function
```python
def compute_dp(n, k, and_val):
    INF = 10**18
    dp = [[-INF]*(k+1) for _ in range(n+1)]
    dp[0][0] = 0
    
    for i in range(1, n+1):
        for p in range(1, min(k, i)+1):
            best = -INF
            # Try all possible starting positions for last subarray
            for j in range(p, i+1):
                cand = dp[j-1][p-1] + and_val[j-1][i-1]
                best = max(best, cand)
            dp[i][p] = best
    
    return dp[n][k]
```


### Step 3: Find Best Swap Pair
```Python
best_pair_and = 0
best_i = best_j = -1
for i in range(n):
    for j in range(i+1, n):
        pair_and = a[i] & a[j]
        if pair_and > best_pair_and:
            best_pair_and = pair_and
            best_i, best_j = i, j
```


### Step 4: Compute Both Cases

```Python
# Case 1: No swap
ans_no_swap = compute_dp(n, k, and_val_original)

# Case 2: With swap (if beneficial)
if best_i != -1 and k >= 2:
    # Create swapped array
    b = a[:]
    b[best_i], b[best_j] = b[best_j], b[best_i]
    
    # Recompute AND values for swapped array
    and_val_swapped = precompute_and(b, n)
    
    # Run DP on swapped array
    ans_with_swap = compute_dp(n, k, and_val_swapped)
    
    final_answer = max(ans_no_swap, ans_with_swap)
else:
    final_answer = ans_no_swap
```



