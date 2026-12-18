# Fastest Python 3.13 Maze Shortest-Path Solver.
# Bidirectional breadth-first search, one level at a time, always
# expanding the smaller frontier, over a byte grid padded with a
# wall border so neighbour checks need no bounds tests.
import os
import sys


def solve(maze):
    rows = maze.split(b"\n")
    cols = len(rows[0])
    width = cols + 2
    wall_row = b"#" * width
    grid = bytearray(wall_row)
    for row in rows:
        grid += b"#"
        grid += row
        grid += b"#"
    grid += wall_row

    start = grid.index(83)  # 'S'
    goal = grid.index(69)   # 'E'

    # A wall-free grid: the answer is the Manhattan distance.
    if 35 not in maze:
        sr, sc = divmod(start, width)
        gr, gc = divmod(goal, width)
        return abs(sr - gr) + abs(sc - gc)

    size = len(grid)
    mark = bytearray(size)          # 1 = from S, 2 = from E
    dist = [-1] * size
    mark[start] = 1
    mark[goal] = 2
    dist[start] = 0
    dist[goal] = 0
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0

    while front_a and front_b:
        # Expand the smaller frontier by one level.
        if len(front_a) <= len(front_b):
            front, other, depth = front_a, 2, depth_a
            mine = 1
        else:
            front, other, depth = front_b, 1, depth_b
            mine = 2
        nxt = []
        append = nxt.append
        best = -1
        nd = depth + 1
        for cell in front:
            for nb in (cell - 1, cell + 1, cell - width, cell + width):
                if grid[nb] == 35:
                    continue
                m = mark[nb]
                if m == 0:
                    mark[nb] = mine
                    dist[nb] = nd
                    append(nb)
                elif m == other:
                    # Meeting the other search. Finish the level:
                    # another cell of it may meet closer in.
                    total = nd + dist[nb]
                    if best < 0 or total < best:
                        best = total
        if best >= 0:
            return best
        if mine == 1:
            front_a, depth_a = nxt, nd
        else:
            front_b, depth_b = nxt, nd
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    data = None
    out_path = None
    try:
        for name in os.listdir(in_dir):
            if name.endswith(".in"):
                with open(os.path.join(in_dir, name), "rb") as f:
                    data = f.read()
                out_path = os.path.join(out_dir, name[:-3] + ".out")
                break
    except OSError:
        pass
    if data is None:
        data = sys.stdin.buffer.read()

    answers = [str(solve(m)) for m in data.rstrip(b"\n").split(b"\n\n") if m]
    text = "\n".join(answers) + ("\n" if answers else "")
    if out_path:
        with open(out_path, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
