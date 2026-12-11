import os, sys

TRANS = bytes.maketrans(b'#SE.', b'0111')

def solve_one(C, rows):
    # Rows joined by a wall byte: width C+1, so left/right shifts land on
    # the separator (never in open_mask) instead of wrapping to the next row.
    W = C + 1
    grid = b'#'.join(rows)
    s = grid.find(b'S'); e = grid.find(b'E')
    open_mask = int(grid.translate(TRANS)[::-1], 2)
    front_a = 1 << s; front_b = 1 << e
    vis_a = front_a; vis_b = front_b
    dist_a = dist_b = 0
    while front_a and front_b:
        if dist_a <= dist_b:
            x = front_a
            new = ((x << 1) | (x >> 1) | (x << W) | (x >> W)) & open_mask & ~vis_a
            if new & vis_b:
                return dist_a + 1 + dist_b
            vis_a |= new; front_a = new; dist_a += 1
        else:
            x = front_b
            new = ((x << 1) | (x >> 1) | (x << W) | (x >> W)) & open_mask & ~vis_b
            if new & vis_a:
                return dist_b + 1 + dist_a
            vis_b |= new; front_b = new; dist_b += 1
    return -1

def solve_data(data):
    tokens = data.split()
    if not tokens:
        return []
    pos = 1
    out = []
    for _ in range(int(tokens[0])):
        R = int(tokens[pos]); C = int(tokens[pos + 1]); pos += 2
        rows = tokens[pos:pos + R]; pos += R
        out.append(str(solve_one(C, rows)))
    return out

def main():
    inp = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    outd = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    files = []
    if os.path.isdir(inp):
        files = [f for f in os.listdir(inp) if f.endswith('.in')]
    if files:
        os.makedirs(outd, exist_ok=True)
        for fn in files:
            with open(os.path.join(inp, fn), 'rb') as f:
                ans = solve_data(f.read())
            with open(os.path.join(outd, fn[:-3] + '.out'), 'w') as f:
                f.write('\n'.join(ans) + ('\n' if ans else ''))
        return
    data = sys.stdin.buffer.read()
    if data:
        ans = solve_data(data)
        sys.stdout.write('\n'.join(ans) + ('\n' if ans else ''))

if __name__ == '__main__':
    main()
