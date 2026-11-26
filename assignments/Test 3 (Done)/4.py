def show(A):
    for a in A:
        for s in a:
            print(s, end="   ") if len(str(s))==1 else print(s, end="  ")
        print()

def fill_spiral(m, n):
    res = [['' for _ in range(n)] for _ in range(m)]
    top, bottom, left, right = 0, m - 1, 0, n - 1
    val = 1

    while top <= bottom and left <= right:
        for k in range(left, right + 1):
            res[top][k] = val
            val += 1
        top += 1

        for k in range(top, bottom + 1):
            res[k][right] = val
            val += 1
        right -= 1

        if top <= bottom:
            for k in range(right, left - 1, -1):
                res[bottom][k] = val
                val += 1
            bottom -= 1

        if left <= right:
            for k in range(bottom, top - 1, -1):
                res[k][left] = val
                val += 1
            left += 1

    return res

A = fill_spiral(5, 5)
print("Список А:\n")
show(A)