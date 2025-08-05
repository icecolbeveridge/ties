from collections import defaultdict

fact = lambda n: n * fact(n-1) if n > 0 else 1

N = 50
results = [defaultdict(int) for i in range(1,N)]
results[1][(1,)] = 1

for i in range(2, N):
    print(i)
    for k, v in results[i-1].items():
        kl = list(k) + [0]
        lk = len(kl)
        for j in range(lk):
            s = [kl[ii] + (1 if ii == j else 0) for ii in range(lk) ]
            f = 1
            s.sort()
            results[i][tuple(s)] += f * v
            # print(s)
    # print(results[i])
    ties = defaultdict(int)
    tt = 0
    for k, v in results[i].items():
        if k[-1] == k[-2]:
            ties[k[-1]] += v
            tt += v
    F = fact(i)
    kv = [(k,v) for k, v in ties.items()]
    kv.sort()
    for k, v in kv:
        print (f"Tied at {k:2d}:  {100*v/F:8.3f}%")
    print (f"Total ties:  {100*tt/F:8.3f}%")
    input()
