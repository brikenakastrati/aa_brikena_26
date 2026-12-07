"""run the six calls from the table, in order, in one run."""
from dynamic_p import (C, reset_calls, get_calls,
                coin_row_rec, coin_row_memo, coin_row_memo2)

for func, coins in [
    (coin_row_rec, C),
    (coin_row_rec, [1] * 20),
    (coin_row_memo, C),
    (coin_row_memo2, C),
    (coin_row_memo2, [1, 2, 3]),
    (coin_row_memo, [1, 2, 3]),
]:
    reset_calls()
    value = func(coins)
    calls = "-" if func is coin_row_memo2 else get_calls()
    print(f"{func.__name__:15} n={len(coins):<3} value={value:<3} calls={calls}")