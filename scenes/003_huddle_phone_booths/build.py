"""場景 003：小型討論室／電話亭（4 人討論桌 + 2 個單人電話亭）。執行：python3 build.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from scenelib import *
from scenelib import Piece
import furniture as F

S = Scene("003", "huddle_phone_booths", "小型討論室／電話亭", "Huddle Room & Phone Booths", "meeting", (6, 4),
          tags=["meeting", "huddle", "phone-booth", "4-seats", "focus"])

# ---- 結構：門、窗
S.add_door("S", 3)
S.add_door("W", 1)
S.add_window("W", 2.7, width=1.4)
S.build_shell(floor="floor_carpet", accent={"N": "wall_accent"})
S.light_grid(2, 1, margin=1.2, power=60)

# ---- 西半部：4 人討論桌（桌長軸南北向，面向北牆螢幕）
TX, TY = 2.0, 2.1
F.rug(S, TX, TY, 2.8, 2.2, "rug")
F.table(S, TX, TY, 0, w=0.9, d=1.6, top="wood_light", name="HuddleTable")
n = 0
for dy in (-0.4, 0.4):
    n += 1  # 西側，面向東
    F.chair(S, TX - 0.8, TY + dy, -math.pi / 2, color="chair_green", name="Chair_%02d" % n)
    S.anchor("SEAT", "huddle", TX - 0.8, TY + dy, -90, n=n)
for dy in (-0.4, 0.4):
    n += 1  # 東側，面向西
    F.chair(S, TX + 0.8, TY + dy, math.pi / 2, color="chair_green", name="Chair_%02d" % n)
    S.anchor("SEAT", "huddle", TX + 0.8, TY + dy, 90, n=n)
F.laptop(S, TX - 0.15, TY - 0.4, -math.pi / 2, z=0.74)
F.laptop(S, TX + 0.15, TY + 0.4, math.pi / 2, z=0.74)
S.anchor("STATUS", "", TX, TY, n=1)
F.status_lamp(S, TX, TY, z=2.2, name="StatusLamp_01")

# ---- 北牆：壁掛螢幕 + 小白板
F.screen_wall(S, 2.0, 3.8, 1.5, h=0.85, yaw=0, z=1.05, name="WallDisplay")
S.anchor("STAND", "screen", 1.25, 3.3, 180, n=1)
F.whiteboard(S, 3.55, 3.8, 0, w=1.2, h=1.0, z=0.95, name="Whiteboard_N")
S.anchor("STAND", "whiteboard", 3.55, 3.2, 0, n=1)
F.plant(S, 0.6, 3.4)

# ---- 東牆：兩個單人電話亭（開口朝西）
BX = 5.8 - 1.3 / 2
for k, by in enumerate((1.0, 3.0)):
    F.phone_booth(S, BX, by, -math.pi / 2, name="PhoneBooth_%02d" % (k + 1))
    F.stool(S, BX - 0.2, by, name="BoothStool_%02d" % (k + 1))
    F.laptop(S, BX + 0.38, by, -math.pi / 2, z=0.755, name="BoothLaptop_%02d" % (k + 1))
    S.anchor("SEAT", "booth", BX - 0.2, by, -90, n=k + 1)
    S.anchor("POI", "booth", BX - 1.15, by, -90, n=k + 1)   # 艙口外等候／進入點
    S.anchor("STATUS", "", BX - 0.55, by, n=k + 2)
    F.status_lamp(S, BX - 0.55, by, z=2.2, name="StatusLamp_%02d" % (k + 2))

S.finish(HERE, plan_px_per_m=120)
