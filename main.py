# Fastest maze shortest path: bidirectional level BFS on a wall-padded grid.
import os


def solve(chunk):
    lines = chunk.split(b"\n")
    while lines and not lines[-1]:
        lines.pop()
    if not lines:
        return -1
    rows = len(lines)
    cols = len(lines[0])
    flat = b"".join(lines)
    start_flat = flat.find(83)  # S
    end_flat = flat.find(69)  # E
    if 35 not in flat:  # no walls: Manhattan distance
        sr, sc = divmod(start_flat, cols)
        er, ec = divmod(end_flat, cols)
        return abs(sr - er) + abs(sc - ec)
    width = cols + 2
    wall_row = b"#" * width
    grid = bytearray(wall_row)
    for line in lines:
        grid += b"#"
        grid += line
        grid += b"#"
    grid += wall_row
    sr, sc = divmod(start_flat, cols)
    er, ec = divmod(end_flat, cols)
    start = (sr + 1) * width + sc + 1
    end = (er + 1) * width + ec + 1
    size = len(grid)
    dist_a = [-1] * size
    dist_b = [-1] * size
    dist_a[start] = 0
    dist_b[end] = 0
    front_a = [start]
    front_b = [end]
    depth_a = 0
    depth_b = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            depth_a += 1
            nxt = []
            append = nxt.append
            for cell in front_a:
                for nb in (cell - 1, cell + 1, cell - width, cell + width):
                    if grid[nb] != 35 and dist_a[nb] < 0:
                        other = dist_b[nb]
                        if other >= 0:
                            return depth_a + other
                        dist_a[nb] = depth_a
                        append(nb)
            front_a = nxt
        else:
            depth_b += 1
            nxt = []
            append = nxt.append
            for cell in front_b:
                for nb in (cell - 1, cell + 1, cell - width, cell + width):
                    if grid[nb] != 35 and dist_b[nb] < 0:
                        other = dist_a[nb]
                        if other >= 0:
                            return depth_b + other
                        dist_b[nb] = depth_b
                        append(nb)
            front_b = nxt
    return -1


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    chunks = data.strip(b"\n").split(b"\n\n")
    answers = [str(solve(chunk)) for chunk in chunks if chunk]
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + out_name, "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
