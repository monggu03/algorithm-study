n = int(input())
arr = list(map(int, input().split()))
v = int(input())

result = 0
for x in arr:
    if x == v:
        result += 1
print(result)
        