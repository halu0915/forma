"""DXF 牆線 -> Forma-Pipe：WALL 封閉多段線擠出成牆、FS-PIPE 多段線變管。LINE 牆跳過並回報。"""
import sys, ezdxf
WALL_H, PIPE_Z, PIPE_R = 3000.0, 2700.0, 50.0
doc = ezdxf.readfile(sys.argv[1]); msp = doc.modelspace()
out = ['units("mm")']; skipped = []
for i, e in enumerate(msp.query("LWPOLYLINE[layer=='WALL']")):
    if not e.closed:
        skipped.append(f"open polyline #{i}"); continue
    pts = ", ".join(f"({x:.1f}, {y:.1f})" for x, y, *_ in e.get_points())
    out.append(f"wall{i} = extrude2d([{pts}], 0, {WALL_H})")
for e in msp.query("LINE[layer=='WALL']"):
    skipped.append(f"LINE {tuple(e.dxf.start)[:2]}->{tuple(e.dxf.end)[:2]} (single line, no thickness)")
for i, e in enumerate(msp.query("LWPOLYLINE[layer=='FS-PIPE']")):
    pts = ", ".join(f"({x:.1f}, {y:.1f}, {PIPE_Z})" for x, y, *_ in e.get_points())
    out.append(f"pipe{i} = tube([{pts}], r={PIPE_R})")
out.append(f"slab = box(6000, 4000, 150, at=(3000, 2000, {WALL_H} + 75))")
print("\n".join(out))
for s in skipped:
    print("SKIPPED:", s, file=sys.stderr)
