import sys, time
t0 = time.perf_counter()
from build123d import Box, Cylinder, Pos, export_step
t_imp = time.perf_counter()
W, H, T = 36.0, 40.0, 1.6
WALL, FLOOR, LID, GAP, STANDOFF, SPACER, TOPCLEAR = 2.0, 2.0, 2.0, 0.5, 4.0, 10.0, 8.0
zb1 = FLOOR + STANDOFF; zt1 = zb1 + T; zb2 = zt1 + SPACER; zt2 = zb2 + T; ceil = zt2 + TOPCLEAR
x0, x1, y0, y1 = -GAP - WALL, W + GAP + WALL, -(H + GAP + WALL), GAP + WALL
def bx(ax, ay, az, bx_, by, bz):
    return Pos((ax + bx_) / 2, (ay + by) / 2, (az + bz) / 2) * Box(bx_ - ax, by - ay, bz - az)
holes = [(3.5, -3.5), (32.5, -3.5), (3.5, -36.5), (32.5, -36.5)]
base = bx(x0, y0, 0, x1, y1, ceil) - bx(-GAP, -(H + GAP), FLOOR, W + GAP, GAP, ceil + 1)
for x, y in holes:
    base += Pos(x, y, FLOOR + STANDOFF / 2) * Cylinder(2.5, STANDOFF)
    base -= Pos(x, y, FLOOR + STANDOFF / 2) * Cylinder(1.25, 20)
base -= bx(18 - 4.8, -(H + GAP + WALL + 1), zt1, 18 + 4.8, -(H - 1), zt1 + 3.6)
def pcb(zb):
    p = bx(0, -H, zb, W, 0, zb + T)
    for x, y in holes:
        p -= Pos(x, y, zb + T / 2) * Cylinder(1.6, 10)
    return p
pcb1, pcb2 = pcb(zb1), pcb(zb2)
spacers = None
for x, y in holes:
    s = Pos(x, y, zt1 + SPACER / 2) * (Cylinder(2.5, SPACER) - Cylinder(1.25, 20))
    spacers = s if spacers is None else spacers + s
lid = bx(x0, y0, ceil, x1, y1, ceil + LID)
parts = dict(base=base, lid=lid, pcb1=pcb1, pcb2=pcb2, spacers=spacers)
for n, p in parts.items():
    export_step(p, f"b_{n}.step")
    print(n, "vol=%.3f" % p.volume)
ov = lambda a, b: sum(x.volume for x in [a & b] if x is not None)
print("overlap pcb1&base=%.6f pcb2&lid=%.6f spacers&pcb1=%.6f" % (ov(pcb1, base), ov(pcb2, lid), ov(spacers, pcb1)))
t1 = time.perf_counter()
print("import=%.2fs model+export=%.2fs" % (t_imp - t0, t1 - t_imp))
