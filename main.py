#!/usr/bin/env python3
"""0/1 Knapsack Blitz — exact solver, Python standard library only.

Reads the batch of cases from /input/<id>.in and writes one answer per
case (the maximum total value whose total weight is at most W) to
/output/<id>.out.

Every case is guaranteed to meet at least one of four bounds, and this
solver picks, per case, the exact method that is cheap under a bound the
case meets:

  * every usable item fits (total weight <= W)  -> sum the values
  * n x effective capacity is small             -> DP over capacities
  * n x total value is small                    -> DP over values
  * n <= 30                                     -> meet in the middle

MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override /input and /output for
local testing; the grader leaves them unset.
"""

import os
from bisect import bisect_right

INF = 1 << 62


def dp_capacity(items, cap):
    """DP over capacities: dp[w] = best value with total weight <= w.

    zip(dp[wi:], dp) pairs dp[w] with dp[w - wi] from the old row; the
    comprehension materialises before the slice assignment replaces the
    row, so no item is used twice. (Measured against the alternatives:
    the two-slice form costs an extra slice copy per item, and a
    map(max, ...) form was slower still on this Python.)
    """
    dp = [0] * (cap + 1)
    for wi, vi in items:
        if vi == 0 or wi > cap:
            continue
        dp[wi:] = [a if a >= b + vi else b + vi for a, b in zip(dp[wi:], dp)]
    return dp[cap]


def dp_value(items, cap):
    """DP over values: dp[v] = least weight achieving total value v."""
    total_v = 0
    for _, vi in items:
        total_v += vi
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for wi, vi in items:
        if vi == 0:
            continue
        dp[vi:] = [a if a <= b + wi else b + wi for a, b in zip(dp[vi:], dp)]
    ans = total_v
    while dp[ans] > cap:
        ans -= 1
    return ans


def _subsets(part):
    pairs = [(0, 0)]
    for wi, vi in part:
        pairs = pairs + [(w + wi, v + vi) for w, v in pairs]
    return pairs


def meet_in_the_middle(items, cap):
    """Exact for small n: enumerate both halves, prune the right half to
    its Pareto envelope (weights ascending, values strictly increasing),
    then binary-search the best partner for every left subset."""
    half = len(items) // 2
    left = _subsets(items[:half])
    right = [(w, v) for w, v in _subsets(items[half:]) if w <= cap]
    right.sort()
    env_w = []
    env_v = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            env_w.append(w)
            env_v.append(v)

    ans = 0
    for w, v in left:
        if w > cap:
            continue
        i = bisect_right(env_w, cap - w) - 1
        if i >= 0:
            total = v + env_v[i]
            if total > ans:
                ans = total
    return ans


def solve_case(items, cap):
    usable = [(w, v) for w, v in items if w <= cap]
    if not usable:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= cap:
        return total_v

    items = [(w, v) for w, v in usable if v > 0]
    if not items:
        return 0
    n = len(items)

    eff_cap = cap if cap < total_w else total_w
    cap_cost = n * eff_cap
    val_cost = n * total_v
    # Meet in the middle is only ever the fallback the bounds guarantee
    # (n <= 30); estimate its work so a cheap DP still wins when both fit.
    mitm_cost = (1 << ((n + 1) // 2)) * (n + 2) if n <= 30 else None

    if mitm_cost is not None and mitm_cost <= cap_cost and mitm_cost <= val_cost:
        return meet_in_the_middle(items, cap)
    if cap_cost <= val_cost:
        return dp_capacity(items, eff_cap)
    return dp_value(items, cap)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))

    t = nums[0]
    p = 1
    answers = []
    for _ in range(t):
        n = nums[p]
        cap = nums[p + 1]
        p += 2
        items = []
        for _ in range(n):
            items.append((nums[p], nums[p + 1]))
            p += 2
        answers.append(str(solve_case(items, cap)))

    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
