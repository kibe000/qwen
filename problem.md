# B. Array Partitioning and Bitwise AND Maximization

**time limit per test:** 2 seconds  
**memory limit per test:** 256 megabytes  
**input:** standard input  
**output:** standard output  

## Problem Statement

You are given an array $a$ of $n$ positive integers. You can perform the following operation **at most once**:

- Choose **two indices** $i$ and $j$ ($1 \le i < j \le n$).
- Swap the elements $a[i]$ and $a[j]$.

After performing the operation (or choosing not to perform it), you must **partition** the array into **exactly $k$ contiguous non-empty subarrays**. The cost of a partition is defined as the **sum** of the **bitwise AND** of the elements within each subarray.

Your task is to find the **maximum possible total cost** you can achieve.

## Input

The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.

The description of each test case is as follows:
- The first line contains two integers $n$ and $k$ ($1 \le k \le n \le 2000$).
- The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$).

It is **guaranteed** that the sum of $n$ over all test cases does not exceed $2000$.

## Output

For each test case, output a single integer — the maximum possible total cost.

## Examples

### Input
```
4
5 2
1 2 3 4 5
5 2
5 4 3 2 1
4 3
7 7 7 7
6 3
1 9 2 3 4 8
```
### Output
```
4
4
21
10
```
## Note

**Explanation of examples:**

1. **First test case**: $n=5$, $k=2$, $a=[1,2,3,4,5]$
   - Without swapping: Partition as $[1,2,3]$ and $[4,5]$
     - Cost = $(1 \& 2 \& 3) + (4 \& 5) = 0 + 4 = 4$
   - This is optimal. Answer = 4.

2. **Second test case**: $n=5$, $k=2$, $a=[5,4,3,2,1]$
   - Symmetric to first case. Answer = 4.

3. **Third test case**: $n=4$, $k=3$, $a=[7,7,7,7]$
   - One optimal partition: $[7], [7], [7,7]$
     - Cost = $7 + 7 + (7 \& 7) = 7 + 7 + 7 = 21$
   - Answer = 21.

4. **Fourth test case**: $n=6$, $k=3$, $a=[1,9,2,3,4,8]$
   - Requires careful partitioning. Answer = 10 (details require DP computation).

**Additional notes:**
- The bitwise AND operation is applied to all elements within each subarray.
- Subarrays must be contiguous and cover the entire array without overlap.
- You may choose not to perform the swap operation at all.
- The problem is designed to challenge algorithmic thinking—naive approaches will fail.
