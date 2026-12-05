import ezdxf
doc = ezdxf.new("R2010"); msp = doc.modelspace()
doc.layers.add("WALL"); doc.layers.add("FS-PIPE")
t = 150  # 牆厚 mm
# 外牆：6000x4000 房間，四面牆各一個封閉多段線
walls = [
    [(0, 0), (6000, 0), (6000, t), (0, t)],
    [(0, 4000 - t), (6000, 4000 - t), (6000, 4000), (0, 4000)],
    [(0, t), (t, t), (t, 4000 - t), (0, 4000 - t)],
    [(6000 - t, t), (6000, t), (6000, 4000 - t), (6000 - t, 4000 - t)],
    [(3000, t), (3000 + 120, t), (3000 + 120, 2500), (3000, 2500)],  # 隔間牆
]
for w in walls:
    msp.add_lwpolyline(w, close=True, dxfattribs={"layer": "WALL"})
# 另加一段用 LINE 雙線畫的牆（實務常見畫法），測試轉換器能否處理
msp.add_line((3000, 2500), (3000, 3000), dxfattribs={"layer": "WALL"})
# 消防主管中心線，天花下 300（z 由轉換器給）
msp.add_lwpolyline([(500, 2000), (2800, 2000), (2800, 3500), (5500, 3500)], dxfattribs={"layer": "FS-PIPE"})
doc.saveas("plan.dxf"); print("saved")
