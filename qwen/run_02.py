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
            current = prefix[i] + suffix[i+1]
            if current > best:
                best = current
                
        # Try all possible swaps
        for i in range(n):
            for j in range(i+1, n):
                b = a[:]
                b[i], b[j] = b[j], b[i]
                
                prefix2 = [0] * n
                suffix2 = [0] * n
                
                prefix2[0] = b[0]
                for x in range(1, n):
                    prefix2[x] = prefix2[x-1] & b[x]
                    
                suffix2[n-1] = b[n-1]
                for x in range(n-2, -1, -1):
                    suffix2[x] = suffix2[x+1] & b[x]
                    
                for x in range(n-1):
                    current = prefix2[x] + suffix2[x+1]
                    if current > best:
                        best = current
                        
        results.append(str(best))
        
    sys.stdout.write("\n".join(results))

solve()