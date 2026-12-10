import os, sys

TRANS = bytes.maketrans(b'#SE.', b'0111')

def solve_one(R, C, grid):
    s = grid.find(b'S'); e = grid.find(b'E')
    bits = grid.translate(TRANS)
    open_mask = int(bits[::-1], 2) if bits.strip(b'0') else 0
    FULL = (1 << (R * C)) - 1
    if C > 1:
        rep = FULL // ((1 << C) - 1)
        not_right = rep * ((1 << (C - 1)) - 1)
        not_left = (not_right << 1) & FULL
    else:
        not_right = not_left = 0
    front_a = 1 << s; front_b = 1 << e
    vis_a = front_a; vis_b = front_b
    dist_a = dist_b = 0
    while front_a and front_b:
        if front_a.bit_count() <= front_b.bit_count():
            x = front_a
            new = (((x & not_right) << 1) | ((x & not_left) >> 1)
                   | (x << C) | (x >> C)) & open_mask & ~vis_a
            if new & vis_b:
                return dist_a + 1 + dist_b
            vis_a |= new; front_a = new; dist_a += 1
        else:
            x = front_b
            new = (((x & not_right) << 1) | ((x & not_left) >> 1)
                   | (x << C) | (x >> C)) & open_mask & ~vis_b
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
        grid = b''.join(tokens[pos:pos + R]); pos += R
        out.append(str(solve_one(R, C, grid)))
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
