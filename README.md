[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Teguhhardian12/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Teguhhardian12/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# knapsack-blitz-solver

Exact 0/1 knapsack solver in pure Python 3.13 stdlib — fastest-solver entry for make.fun's “0/1 Knapsack Blitz” bounty, $2 in USDC.

`main.py` solves batches of 0/1 knapsack cases exactly (optimal integer value per case, no heuristics). Per case it dispatches to the cheapest exact method the case's bound allows:

- all usable items fit → sum of values;
- n ≤ 30 → meet-in-the-middle with Pareto pruning;
- otherwise the cheaper of a capacity DP (C-speed `map(max, …)`) and a value DP (C-speed `map(min, …)`).

## Run it

```sh
python3 main.py
```

It reads the single batch file in `/input/` (`/input/<id>.in`) and writes one answer line per case to `/output/<id>.out`.
