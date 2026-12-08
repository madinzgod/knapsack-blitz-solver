# 0/1 Knapsack Blitz — Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/madinzgod/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/madinzgod/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

My entry to make.fun's [0/1 Knapsack Blitz](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) bounty: an exact 0/1 knapsack solver in pure Python (`main.py`, standard library only). It reads the batch of cases from `/input/<id>.in` and writes one maximum-value answer per case to `/output/<id>.out`.

Every case is guaranteed to meet at least one of four bounds, so the solver picks the exact method that is cheap under a bound each case meets:

- **Everything fits** — total usable weight ≤ W: the answer is the total value.
- **DP over capacities** — when n × effective capacity is smallest: one-row DP whose inner update pairs `dp[w]` with `dp[w − wi]` via `zip(dp[wi:], dp)`, a form benchmarked faster than the two-slice and `map(max, …)` variants.
- **DP over values** — when n × total value is smallest: one-row DP of least weight per value.
- **Meet in the middle** — for n ≤ 30 with huge weights and values: enumerate both halves, prune one to its Pareto envelope, binary-search the best partner per subset.

Verified locally: all 4 public examples reproduce their reference outputs exactly, 600 randomized small cases match a brute-force solver, and stress cases shaped like the hidden tests (1.2M-cell DPs, N = 30 meet-in-the-middle, 20,000-item filters, a 1,500-case batch) each finish far inside their time caps.
