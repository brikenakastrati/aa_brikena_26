"""Week 9, Advanced Algorithms: dynamic programming."""

calls = 0

def reset_calls():
    """Set the call counter back to 0."""
    global calls
    calls = 0

def get_calls():
    """Return the number of calls counted since the last reset."""
    return calls

def coin_row_rec(c, n=None):
    """Coin-row by plain recursion (exponential time).

    Return the largest total from the first n coins of c, never taking
    two neighbours. n defaults to len(c). Every call is counted.
    """
    global calls
    calls += 1
    if n is None:
        n = len(c)
    if n == 0:
        return 0
    if n == 1:
        return c[0]
    return max(c[n-1] + coin_row_rec(c, n-2), coin_row_rec(c, n-1))

def coin_row_memo(c):
    """Coin-row with memoisation (top-down DP).

    A new memo is made for each call, so results never carry over.
    Return the largest total. Every call of F is counted.
    """
    memo = {}

    def F(n):
        global calls
        calls += 1
        if n in memo:
            return memo[n]
        if n == 0:
            v = 0
        elif n == 1:
            v = c[0]
        else:
            v = max(c[n-1] + F(n-2), F(n-1))
        memo[n] = v
        return v

    return F(len(c))

memo = {}   # created once, shared by every call of coin_row_memo2

def coin_row_memo2(c):
    """Coin-row with one memo shared by all calls (deliberately flawed).

    The memo is keyed only by n, so a later call with different coins
    can return a stale, wrong value.
    """
    def F(n):
        global calls
        calls += 1
        if n in memo:
            return memo[n]
        if n == 0:
            v = 0
        elif n == 1:
            v = c[0]
        else:
            v = max(c[n-1] + F(n-2), F(n-1))
        memo[n] = v
        return v

    return F(len(c))

C = [5, 1, 2, 10, 6, 2]

# Task 2: bottom-up, no recursion
def coin_row(c):
    """Coin-row bottom-up, without recursion.

    Return {"value": best total, "picked": ascending 0-based indices
    of the chosen coins}. O(n) time and space; c is not changed.
    """
    n = len(c)
    F = [0] * (n + 1)
    if n > 0:
        F[1] = c[0]
    for i in range(2, n + 1):
        F[i] = max(c[i-1] + F[i-2], F[i-1])

    picked = []
    i = n
    while i > 0:
        if F[i] != F[i-1]:   # coin i was taken
            picked.append(i - 1)
            i -= 2
        else:
            i -= 1
    picked.reverse()
    return {"value": F[n], "picked": picked}


def change_making(D, n):
    """Pay the amount n with the fewest coins (bottom-up DP).

    D lists the coin values, each usable any number of times. Return a
    list of coins, [] if n is 0, or None if n cannot be paid.
    O(n * len(D)) time; D is not changed.
    """
    F = [float("inf")] * (n + 1)
    last = [0] * (n + 1)
    F[0] = 0
    for x in range(1, n + 1):
        for d in D:
            if d <= x and F[x-d] + 1 < F[x]:
                F[x] = F[x-d] + 1
                last[x] = d

    if F[n] == float("inf"):
        return None

    coins = []
    while n > 0:
        coins.append(last[n])
        n -= last[n]
    return coins


def count_ways(D, n):
    """Count the ways to pay n with the coins in D (bottom-up DP).

    Order does not matter. Coins are the outer loop and amounts the inner
    loop, so each combination is counted once. Return 1 if n is 0.
    O(n * len(D)) time; D is not changed.
    """
    W = [0] * (n + 1)
    W[0] = 1
    for d in D:
        for x in range(d, n + 1):
            W[x] += W[x-d]
    return W[n]


def coin_collecting(board):
    """Collect the most coins moving only Right or Down (bottom-up DP).

    board is a list of equal-length strings: "o" is a coin, "#" a wall.
    Return {"max": coins, "path": string of "R"/"D"} from top-left to
    bottom-right, or None if it cannot be reached. board is not changed.
    O(rows * columns) time and space.
    """
    rows, cols = len(board), len(board[0])
    F = [[float("-inf")] * cols for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            if board[i][j] == "#":
                continue
            coin = 1 if board[i][j] == "o" else 0
            if i == 0 and j == 0:
                F[i][j] = coin
                continue
            up = F[i-1][j] if i > 0 else float("-inf")
            left = F[i][j-1] if j > 0 else float("-inf")
            F[i][j] = max(up, left) + coin

    if F[rows-1][cols-1] == float("-inf"):
        return None

    path = []
    i, j = rows - 1, cols - 1
    while i > 0 or j > 0:
        if i > 0 and (j == 0 or F[i-1][j] >= F[i][j-1]):
            path.append("D")
            i -= 1
        else:
            path.append("R")
            j -= 1
    path.reverse()
    return {"max": F[rows-1][cols-1], "path": "".join(path)}


# Export list: keep this at the end of the file
__all__ = [
    "coin_row_rec", "coin_row_memo", "coin_row_memo2", "coin_row",
    "change_making",
    "count_ways",
    "coin_collecting",
    "reset_calls", "get_calls",
]