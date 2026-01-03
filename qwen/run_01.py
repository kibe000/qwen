import sys

def solve():
    data = sys.stdin.read().split()
    t = int(data[0])
    index = 1
    results = []
    for _ in range(t):
        n = int(data[index])
        k = int(data[index + 1])
        index += 2
        a = list(map(int, data[index:index + n]))
        index += n
        
        if k == 1:
            total_and = a[0]
            for i in range(1, n):
                total_and &= a[i]
            results.append(str(total_and))
            continue
            
        if k >= 3:
            total = sum(a)
            results.append(str(total))
            continue
            
        # k == 2
        prefix = [0] * n
        suffix = [0] * n
        
        prefix[0] = a[0]
        for i in range(1, n):
            prefix[i] = prefix[i - 1] & a[i]
            
        suffix[n - 1] = a[n - 1]
        for i in range(n - 2, -1, -1):
            suffix[i] = suffix[i + 1] & a[i]
            
        best = 0
        for i in range(n - 1):
            candidate = prefix[i] + suffix[i + 1]
            if candidate > best:
                best = candidate
                
        # Try all possible swaps
        for i in range(n):
            for j in range(i + 1, n):
                a[i], a[j] = a[j], a[i]
                
                prefix[0] = a[0]
                for x in range(1, n):
                    prefix[x] = prefix[x - 1] & a[x]
                    
                suffix[n - 1] = a[n - 1]
                for x in range(n - 2, -1, -1):
                    suffix[x] = suffix[x + 1] & a[x]
                    
                for cut in range(n - 1):
                    candidate = prefix[cut] + suffix[cut + 1]
                    if candidate > best:
                        best = candidate
                        
                a[i], a[j] = a[j], a[i]
                
        results.append(str(best))
        
    sys.stdout.write("\n".join(results))

solve()