"""MazeBlitz - exact shortest-path solver, tuned for speed on maze batches.

It takes a batch of grid mazes from /input/<id>.in (the single file under
/input) and emits one line per maze in /output/<id>.out: the smallest number
of 4-directional steps from 'S' to 'E', or -1 if 'E' is unreachable. With no
file under /input, it falls back to stdin/stdout instead (sample check).

Approach: two-ended breadth-first search on a flat grid ringed by walls,
always growing the smaller frontier first. Visit markers are stored directly
in the grid (1 = reached from 'S', 2 = reached from 'E'), so testing a
neighbour is a single byte read, and distances live in one flat list. The
first time the two searches meet, the path is shortest: any later meeting
would have a strictly larger total, so stopping at the first meeting is
exact. If either frontier runs dry, that side cannot reach the other.
"""

import os
import sys

WALL = 35  # ord('#')


def _solve_one(rows, nrows, ncols):
    """Shortest S->E distance in one maze, or -1. rows are byte strings."""
    width = ncols + 2
    size = (nrows + 2) * width
    grid = bytearray(b"#" * size)
    start = -1
    goal = -1
    for ri, row in enumerate(rows):
        base = (ri + 1) * width + 1
        grid[base:base + ncols] = row
        if start < 0:
            k = row.find(b"S")
            if k >= 0:
                start = base + k
        if goal < 0:
            k = row.find(b"E")
            if k >= 0:
                goal = base + k
    dist = [0] * size
    grid[start] = 1
    grid[goal] = 2
    cur_s = [start]
    cur_e = [goal]
    ds = 0
    de = 0
    g = grid
    d = dist
    w = width
    while cur_s and cur_e:
        if len(cur_s) <= len(cur_e):
            ds += 1
            nxt = []
            append = nxt.append
            for i in cur_s:
                j = i - 1
                v = g[j]
                if v > WALL:
                    g[j] = 1
                    d[j] = ds
                    append(j)
                elif v == 2:
                    return ds + d[j]
                j = i + 1
                v = g[j]
                if v > WALL:
                    g[j] = 1
                    d[j] = ds
                    append(j)
                elif v == 2:
                    return ds + d[j]
                j = i - w
                v = g[j]
                if v > WALL:
                    g[j] = 1
                    d[j] = ds
                    append(j)
                elif v == 2:
                    return ds + d[j]
                j = i + w
                v = g[j]
                if v > WALL:
                    g[j] = 1
                    d[j] = ds
                    append(j)
                elif v == 2:
                    return ds + d[j]
            cur_s = nxt
        else:
            de += 1
            nxt = []
            append = nxt.append
            for i in cur_e:
                j = i - 1
                v = g[j]
                if v > WALL:
                    g[j] = 2
                    d[j] = de
                    append(j)
                elif v == 1:
                    return de + d[j]
                j = i + 1
                v = g[j]
                if v > WALL:
                    g[j] = 2
                    d[j] = de
                    append(j)
                elif v == 1:
                    return de + d[j]
                j = i - w
                v = g[j]
                if v > WALL:
                    g[j] = 2
                    d[j] = de
                    append(j)
                elif v == 1:
                    return de + d[j]
                j = i + w
                v = g[j]
                if v > WALL:
                    g[j] = 2
                    d[j] = de
                    append(j)
                elif v == 1:
                    return de + d[j]
            cur_e = nxt
    return -1


def solve(data):
    """Solve a whole batch; data holds the raw input bytes."""
    toks = data.split()
    it = iter(toks)
    total = int(next(it))
    out = []
    append = out.append
    for _ in range(total):
        nrows = int(next(it))
        ncols = int(next(it))
        rows = [next(it) for _ in range(nrows)]
        append(str(_solve_one(rows, nrows, ncols)))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = "/input"
    out_dir = "/output"
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        result = solve(data)
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            pass
        stem = name[:-3] if name.endswith(".in") else name
        with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
