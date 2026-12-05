import sys, time
from build123d import import_step
for f in sys.argv[1:]:
    t = time.perf_counter()
    try:
        shp = import_step(f)
    except Exception as e:
        print(f, "READ_FAIL", repr(e)[:200]); continue
    sols = shp.solids()
    bb = shp.bounding_box()
    print(f, "read=%.2fs solids=%d faces=%d valid=%s vol=%.3f bbox=(%.3f,%.3f,%.3f)..(%.3f,%.3f,%.3f)" % (
        time.perf_counter() - t, len(sols), len(shp.faces()), shp.is_valid,
        sum(s.volume for s in sols), bb.min.X, bb.min.Y, bb.min.Z, bb.max.X, bb.max.Y, bb.max.Z))
    for s in sols:
        b = s.bounding_box()
        print("   solid vol=%.3f valid=%s size=(%.3f,%.3f,%.3f)" % (s.volume, s.is_valid, b.size.X, b.size.Y, b.size.Z))
