import sys

def solve():
    data = sys.stdin.read().split()
    t = int(data[0])
    index = 1
    results = []
    for _ in range(t):
        n = int(data[index])
        k = int(data[index+1])
        index += 2
        a = list(map(int, data[index:index+n]))
        index += n
        
        if k == 1:
            total_and = a[0]
            for i in range(1, n):
                total_and &= a[i]
            results.append(str(total_and))
            continue
            
        if k >= 3:
            results.append(str(sum(a)))
            continue
            
        # k == 2
        best = 0
        prefix = [0] * n
        suffix = [0] * n
        
        prefix[0] = a[0]
        for i in range(1, n):
            prefix[i] = prefix[i-1] & a[i]
            
        suffix[n-1] = a[n-1]
        for i in range(n-2, -1, -1):
            suffix[i] = suffix[i+1] & a[i]
            
        for i in range(n-1):
            best = max(best, prefix[i] + suffix[i+1])
            
        # Try all possible swaps
        for i in range(n):
            for j in range(i+1, n):
                b = a[:]
                b[i], b[j] = b[j], b[i]
                
                prefix_swapped = [0] * n
                suffix_swapped = [0] * n
                
                prefix_swapped[0] = b[0]
                for idx in range(1, n):
                    prefix_swapped[idx] = prefix_swapped[idx-1] & b[idx]
                    
                suffix_swapped[n-1] = b[n-1]
                for idx in range(n-2, -1, -1):
                    suffix_swapped[idx] = suffix_swapped[idx+1] & b[idx]
                    
                for split in range(n-1):
                    candidate = prefix_swapped[split] + suffix_swapped[split+1]
                    if candidate > best:
                        best = candidate
                        
        results.append(str(best))
        
    sys.stdout.write("\n".join(results))

solve()