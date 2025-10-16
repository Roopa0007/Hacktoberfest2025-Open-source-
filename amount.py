T = int(input())
for _ in range(T):
    N, K = map(int, input().split())
    A = list(map(int, input().split()))
    for amount in A:
        if amount <= K:
            print("1", end="")
            K -= amount
        else:
            print("0", end="")
    print()
