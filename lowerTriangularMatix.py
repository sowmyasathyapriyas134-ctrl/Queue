n = int(input())
matrix = [list(map(int,input().split())) for _ in range(n)]

for i in range(n):
    for j in range(n):
        if i<j:
            matrix[i][j]=0
        else:
            continue
for row in matrix:
    print(*row)
