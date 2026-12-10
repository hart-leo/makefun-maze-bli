import sys, os
from array import array

def solve_one(grid, R, C, s, e):
    if s == e:
        return 0
    n = R * C
    ds = array('i', [-1]) * 1
    # array multiplication trick not reliable; build properly
    ds = array('i', [-1] * n)
    de = array('i', [-1] * n)
    ds[s] = 0
    de[e] = 0
    fs = [s]
    fe = [e]
    # bidirectional BFS, expand one full level at a time from smaller frontier
    while fs and fe:
        if len(fs) <= len(fe):
            nd = ds[fs[0]] + 1
            nxt = []
            for u in fs:
                r, c = divmod(u, C)
                # left
                if c:
                    v = u - 1
                    if ds[v] < 0 and grid[v] != 35:  # '#'
                        if de[v] >= 0:
                            return nd + de[v]
                        ds[v] = nd; nxt.append(v)
                if c + 1 < C:
                    v = u + 1
                    if ds[v] < 0 and grid[v] != 35:
                        if de[v] >= 0:
                            return nd + de[v]
                        ds[v] = nd; nxt.append(v)
                if r:
                    v = u - C
                    if ds[v] < 0 and grid[v] != 35:
                        if de[v] >= 0:
                            return nd + de[v]
                        ds[v] = nd; nxt.append(v)
                if r + 1 < R:
                    v = u + C
                    if ds[v] < 0 and grid[v] != 35:
                        if de[v] >= 0:
                            return nd + de[v]
                        ds[v] = nd; nxt.append(v)
            fs = nxt
        else:
            nd = de[fe[0]] + 1
            nxt = []
            for u in fe:
                r, c = divmod(u, C)
                if c:
                    v = u - 1
                    if de[v] < 0 and grid[v] != 35:
                        if ds[v] >= 0:
                            return nd + ds[v]
                        de[v] = nd; nxt.append(v)
                if c + 1 < C:
                    v = u + 1
                    if de[v] < 0 and grid[v] != 35:
                        if ds[v] >= 0:
                            return nd + ds[v]
                        de[v] = nd; nxt.append(v)
                if r:
                    v = u - C
                    if de[v] < 0 and grid[v] != 35:
                        if ds[v] >= 0:
                            return nd + ds[v]
                        de[v] = nd; nxt.append(v)
                if r + 1 < R:
                    v = u + C
                    if de[v] < 0 and grid[v] != 35:
                        if ds[v] >= 0:
                            return nd + ds[v]
                        de[v] = nd; nxt.append(v)
            fe = nxt
    return -1

def solve_data(data: bytes):
    lines = data.split(b'\n')
    idx = 0
    # skip possible BOM / empty head lines
    while idx < len(lines) and lines[idx].strip() == b'':
        idx += 1
    if idx >= len(lines):
        return []
    t = int(lines[idx].strip()); idx += 1
    out = []
    for _ in range(t):
        while idx < len(lines) and lines[idx].strip() == b'':
            idx += 1
        parts = lines[idx].split(); idx += 1
        R = int(parts[0]); C = int(parts[1])
        rows = []
        for _ in range(R):
            rows.append(lines[idx]); idx += 1
        grid = b''.join(rows)
        s = grid.find(b'S'); e = grid.find(b'E')
        out.append(str(solve_one(grid, R, C, s, e)))
    return out

def main():
    inp_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    if os.path.isdir(inp_dir):
        files = [f for f in os.listdir(inp_dir) if f.endswith('.in')]
        if files:
            for fn in files:
                with open(os.path.join(inp_dir, fn), 'rb') as f:
                    data = f.read()
                ans = solve_data(data)
                os.makedirs(out_dir, exist_ok=True)
                out_name = fn[:-3] + '.out'
                with open(os.path.join(out_dir, out_name), 'w') as f:
                    f.write('\n'.join(ans) + ('\n' if ans else ''))
            return
    data = sys.stdin.buffer.read()
    if data:
        ans = solve_data(data)
        sys.stdout.write('\n'.join(ans) + ('\n' if ans else ''))

if __name__ == '__main__':
    main()
