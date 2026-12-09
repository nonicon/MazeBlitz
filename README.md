[![MazeBlitz](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/nonicon/MazeBlitz/rank.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/nonicon/MazeBlitz/reward.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# MazeBlitz

The fastest exact shortest-path solver for batches of grid mazes. Entry for
[64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
on make.fun.

## Task

For each maze in a batch, find the fewest 4-directional steps from `S` to
`E`, or `-1` when `E` cannot be reached. The program reads the batch from
`/input/<id>.in` and writes one answer per maze to `/output/<id>.out`.
When no file is present under `/input`, it reads stdin and writes stdout
instead (the listing's free-sample check).

Input format: line 1 holds `T` (1..64), the number of mazes. Each maze has
a line `R C` followed by `R` lines of `C` characters: `.` open, `#` wall,
`S` start, `E` exit. Every hidden test holds at most 250,000 cells and
must finish within 0.75 seconds, interpreter start included.

## Method

Bidirectional breadth-first search over a flat grid padded with walls,
always expanding the smaller frontier first:

- The grid is one flat `bytearray`; padding with walls removes every
  bounds check from the inner loop.
- Visited marks live in the grid itself (`1` = reached from `S`,
  `2` = reached from `E`), so each neighbour test costs a single byte
  read. Distances live in one flat list, consulted only when the two
  searches meet.
- The first meeting of the two searches is the shortest path: any meeting
  not yet discovered would need a strictly larger total, so returning at
  the first meeting is exact. A search whose frontier empties proves its
  side unreachable, which settles pocketed mazes almost for free.

The program uses only the Python standard library and needs no network.

## Verification

All three public examples pass byte-for-byte against the kit's reference
outputs (`ex1-brief`, `ex2-edges`, `p1-practice`). The solver was also
cross-checked against an independent single-direction BFS on 300 random
mazes of every kind (open, random walls, perfect mazes, serpentine
corridors, walled-off pockets, 2x2 up to 120x120) plus a 64-maze batch,
with zero mismatches.

Local timings (Python 3.12, this VM, in-process, best of 5):

| Test | Time |
| --- | --- |
| Practice test, 40 mazes, ~212,000 cells | 0.017 s |
| 64 open 120x120 mazes, 921,600 cells (3.7x the hidden cap) | 0.103 s |
| 32 serpentine 120x120 mazes | 0.024 s |
| 32 pocket-unreachable 120x120 mazes | 0.002 s |

On the practice test the solver runs about 2.4x faster than a plain
single-direction reference BFS measured beside it on the same machine.

## Run

```sh
python3 -P -s main.py
```

## License

MIT. See [LICENSE](LICENSE).
