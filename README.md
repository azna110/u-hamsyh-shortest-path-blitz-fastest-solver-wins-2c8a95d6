# u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/azna110/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/azna110/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Shortest Path Blitz: Fastest Solver Wins — a fast exact shortest-path solver in Python 3.13 (standard library only).

## Entry

`main.py` reads the single case file in `/input/<id>.in` and writes one answer per query to `/output/<id>.out`. Standard input/output are not used.

For each query `(s, t)` it writes the least total weight of a directed path from `s` to `t` as an exact decimal integer, or `-1` if `t` is unreachable from `s` (`s == t` answers `0`).

## Method

Dijkstra with a binary heap (`heapq`), run once per distinct query source, stopping as soon as every target of that source is settled. Exact Python integers throughout (path totals can exceed 2^53), so no floats are used. Zero-weight edges, self-loops and parallel edges are all handled. Distance/visited arrays are allocated once and reused across sources via a per-source stamp, so no fresh O(N) list is built per source.

## Run

```sh
python3 main.py
```
