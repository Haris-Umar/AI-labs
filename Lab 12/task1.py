# Lab 12 in pure Python: no numpy, no tensorflow, no imports at all.
# Matrices are plain lists of lists, vectors are plain lists.


# ---------------- helper functions (replace numpy) ----------------
def my_exp(x):
    """e**x using a Taylor series (with range reduction for accuracy)."""
    halvings = 0
    while x > 0.5 or x < -0.5:      # shrink x so the series converges fast
        x = x / 2
        halvings += 1
    term = 1.0
    total = 1.0
    for n in range(1, 25):
        term = term * x / n
        total = total + term
    for _ in range(halvings):       # undo the shrinking: e^(2x) = (e^x)^2
        total = total * total
    return total


def sigmoid(z):
    return 1 / (1 + my_exp(-z))


def dot(u, v):
    """Dot product of two equal-length lists."""
    s = 0.0
    for i in range(len(u)):
        s = s + u[i] * v[i]
    return s


def matmul(A, B):
    """(m x n) times (n x j) -> (m x j)."""
    m, n, j = len(A), len(B), len(B[0])
    C = []
    for r in range(m):
        row = []
        for c in range(j):
            s = 0.0
            for k in range(n):
                s = s + A[r][k] * B[k][c]
            row.append(s)
        C.append(row)
    return C


# ---------------- Exercise 1: model structure ----------------
def build_model(sizes=(400, 25, 15, 1), seed=1):
    """
    Builds the 400 -> 25 -> 15 -> 1 network with small pseudo-random weights
    (simple linear congruential generator instead of a random library).
    Returns a list of layers: each is {"name", "W" (n x j), "b" (j)}.
    """
    state = seed

    def rand():                      # value in about [-0.5, 0.5)
        nonlocal state
        state = (1103515245 * state + 12345) % 2147483648
        return state / 2147483648 - 0.5

    layers = []
    for i in range(1, len(sizes)):
        n, j = sizes[i - 1], sizes[i]
        W = [[rand() for _ in range(j)] for _ in range(n)]
        b = [0.0 for _ in range(j)]
        layers.append({"name": "layer" + str(i), "W": W, "b": b})
    return layers


def summary(layers):
    total = 0
    for L in layers:
        n, j = len(L["W"]), len(L["W"][0])
        params = n * j + j
        total += params
        print(L["name"], "W shape =", (n, j), "b shape =", (j,), "params =", params)
    print("Total params:", total)


# ---------------- Exercise 2: dense layer with a loop ----------------
def my_dense(a_in, W, b, g):
    """a_in: list (n), W: n x j, b: list (j) -> list (j)."""
    units = len(W[0])
    a_out = [0.0] * units
    for j in range(units):
        w_j = [W[i][j] for i in range(len(W))]   # column j
        z = dot(w_j, a_in) + b[j]
        a_out[j] = g(z)
    return a_out


def my_sequential(x, layers):
    a = x
    for L in layers:
        a = my_dense(a, L["W"], L["b"], sigmoid)
    return a


# ---------------- Exercise 3: matrix version ----------------
def my_dense_v(A_in, W, b, g):
    """A_in: m x n, W: n x j, b: list (j) -> m x j."""
    Z = matmul(A_in, W)
    A_out = []
    for row in Z:
        A_out.append([g(row[c] + b[c]) for c in range(len(b))])
    return A_out


def my_sequential_v(X, layers):
    A = X
    for L in layers:
        A = my_dense_v(A, L["W"], L["b"], sigmoid)
    return A


# ---------------- quick checks (same numbers as the lab) ----------------
if __name__ == "__main__":
    x_tst = [0.1, 0.2]
    W_tst = [[0.1, 0.2, 0.3],
             [0.4, 0.5, 0.6]]
    b_tst = [0.1, 0.2, 0.3]
    print(my_dense(x_tst, W_tst, b_tst, sigmoid))
    # [0.54735762, 0.57932425, 0.61063923]

    X_tst = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6], [0.7, 0.8]]
    for row in my_dense_v(X_tst, W_tst, b_tst, sigmoid):
        print(row)

    layers = build_model()
    summary(layers)
    x = [0.5] * 400
    print("loop   :", my_sequential(x, layers))
    print("matrix :", my_sequential_v([x], layers))