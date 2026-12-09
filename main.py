"""64-Maze Blitz: fastest shortest-path solver for batches of grid mazes.

Reads one batch from /input/<id>.in and writes one answer line per maze
to /output/<id>.out: the fewest 4-directional steps from 'S' to 'E',
or -1 when 'E' cannot be reached.

Method: bidirectional breadth-first search on a flat grid padded with
walls, expanding one level from each side in strict alternation. The
two frontiers meet in the middle, so an open grid costs about half the
cells of a one-sided search, and a maze whose 'S' or 'E' sits inside a
small walled pocket stops as soon as that pocket is exhausted instead
of walking the whole open area. Alternation keeps the first meeting
optimal: when the S-side expands level d, every node the E-side has
not yet visited is at distance at least (E-side level + 1), so the
meeting found is no longer than any path still undiscovered.

The grid is one flat bytes object with a one-cell wall border, so a
step never needs a bounds check: neighbours are plain index offsets.
Distances for both searches live in one plain int list with a sign
encoding (positive for the S side, negative for the E side, zero
unvisited), so the hot loop does one distance lookup per neighbour.
Only the Python 3.13 standard library is used; no network, no clock,
no randomness, so a run is deterministic.
"""

import os

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')


def shortest(grid, w, start, exit_, n):
    """Fewest steps from start to exit_ on the padded flat grid.

    grid is bytes of length n, walls are WALL, w is the padded row
    width. Returns -1 when exit_ is unreachable.

    One distance list holds both searches: a positive entry is the
    S-side distance plus one, a negative entry is the E-side distance
    plus one negated, zero is unvisited. One list instead of two
    halves the lookups in the hot loop and the allocation per maze.
    """
    dist = [0] * n
    dist[start] = 1
    dist[exit_] = -1
    fa = [start]
    fb = [exit_]
    ad = 0
    bd = 0
    while fa and fb:
        # Expand the S side one level.
        nxt = []
        append = nxt.append
        nd = ad + 1
        for u in fa:
            v = u - w
            if grid[v] != WALL:
                d = dist[v]
                if d == 0:
                    dist[v] = nd + 1
                    append(v)
                elif d < 0:
                    return nd - d - 1
            v = u + w
            if grid[v] != WALL:
                d = dist[v]
                if d == 0:
                    dist[v] = nd + 1
                    append(v)
                elif d < 0:
                    return nd - d - 1
            v = u - 1
            if grid[v] != WALL:
                d = dist[v]
                if d == 0:
                    dist[v] = nd + 1
                    append(v)
                elif d < 0:
                    return nd - d - 1
            v = u + 1
            if grid[v] != WALL:
                d = dist[v]
                if d == 0:
                    dist[v] = nd + 1
                    append(v)
                elif d < 0:
                    return nd - d - 1
        fa = nxt
        ad = nd
        if not fa:
            break
        # Expand the E side one level.
        nxt = []
        append = nxt.append
        nd = bd + 1
        for u in fb:
            v = u - w
            if grid[v] != WALL:
                d = dist[v]
                if d == 0:
                    dist[v] = -(nd + 1)
                    append(v)
                elif d > 0:
                    return nd + d - 1
            v = u + w
            if grid[v] != WALL:
                d = dist[v]
                if d == 0:
                    dist[v] = -(nd + 1)
                    append(v)
                elif d > 0:
                    return nd + d - 1
            v = u - 1
            if grid[v] != WALL:
                d = dist[v]
                if d == 0:
                    dist[v] = -(nd + 1)
                    append(v)
                elif d > 0:
                    return nd + d - 1
            v = u + 1
            if grid[v] != WALL:
                d = dist[v]
                if d == 0:
                    dist[v] = -(nd + 1)
                    append(v)
                elif d > 0:
                    return nd + d - 1
        fb = nxt
        bd = nd
    return -1


def solve_batch(data):
    """Solve one whole input file; data is its bytes. Returns answer text."""
    lines = data.split(b"\n")
    pos = 0
    total = int(lines[pos])
    pos += 1
    out = []
    for _ in range(total):
        r, c = lines[pos].split()
        rows = int(r)
        cols = int(c)
        pos += 1
        w = cols + 2
        n = (rows + 2) * w
        grid = bytearray(b"#" * n)
        for row in range(rows):
            line = lines[pos]
            pos += 1
            base = (row + 1) * w + 1
            grid[base:base + cols] = line
        flat = bytes(grid)
        start = flat.find(b"S")
        exit_ = flat.find(b"E")
        out.append(str(shortest(flat, w, start, exit_, n)))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAZE_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAZE_OUTPUT_DIR", "/output")
    names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(solve_batch(data))


if __name__ == "__main__":
    main()
