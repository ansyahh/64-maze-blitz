[![64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/ansyahh/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/ansyahh/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-maze-blitz

A fast shortest-path solver for batches of grid mazes in Python 3.13
(standard library only), written for the [make.fun bounty "64-Maze
Blitz: Fastest Python Solver
Wins"](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

## The program

`main.py` reads one batch of mazes from `/input/<id>.in` and writes one
answer line per maze to `/output/<id>.out`: the fewest 4-directional
steps from `S` to `E`, or `-1` when `E` cannot be reached.

## How it is fast

Bidirectional breadth-first search on a flat grid padded with walls,
expanding one level from each side in strict alternation:

- the grid is one flat `bytes` object with a one-cell wall border, so a
  step is a plain index offset and never needs a bounds check;
- distances live in two plain `int` lists; visited is just
  "distance >= 0";
- the two frontiers meet in the middle, so an open grid costs about
  half the cells of a one-sided search — on the kit's practice test
  (about 212,000 cells) this solver runs about 2.2x faster than a
  reference-style one-sided BFS measured on the same machine;
- a maze whose `S` or `E` sits inside a small walled pocket stops as
  soon as that pocket is exhausted, instead of walking the whole open
  area;
- strict alternation keeps the first meeting optimal: when the `S`
  side expands level `d`, every node the `E` side has not yet visited
  is at distance at least (E-side level + 1), so the meeting found is
  no longer than any path still undiscovered.

Verified locally: all 3 public examples pass, 300 random mazes match a
textbook one-sided BFS exactly, and stress batches shaped like the
hidden tests (up to about 242,000 cells) finish in well under the
0.75-second cap.
