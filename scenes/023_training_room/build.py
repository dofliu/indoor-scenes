"""場景 023：教室／培訓室。
北牆投影布幕＋兩側白板、吊掛投影機、講桌與講師桌、3 排 ×4 列雙人培訓桌共 24 席（每桌有桌面狀態指示燈）、
後方教材矮櫃／事務機／飲水機、海報夾、衣帽架。南牆前後兩扇門通往走廊，西牆前門可接鄰室。
執行：python3.13 build.py（需 pip install bpy）"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from scenelib import *
import furniture as F

S = Scene("023", "training_room", "教室／培訓室", "Classroom / Training Room", "meeting", (12, 10),
          tags=["classroom", "training", "lecture", "projector", "whiteboard", "24-seats"])
R = math.radians

S.add_door("S", 1)      # 後門（西）
S.add_door("S", 11)     # 後門（東）
S.add_door("W", 9)      # 前門，可接鄰室
for off in (2.6, 5.6):
    S.add_window("E", off, width=2.2)
for off in (3.0, 6.0):
    S.add_window("W", off, width=2.2)
S.build_shell(floor="floor_carpet", wall="wall", accent={"N": "wall_accent"})
S.light_grid(3, 2, power=80)

# ---- 北牆（講台側）：投影布幕、白板 ×2、時鐘；吊掛投影機
F.projector_screen(S, 6.0, 9.8, w=3.0, h=1.75, z=0.95)
F.projector(S, 6.0, 6.1, 3.0, 0, name="Projector")
F.whiteboard(S, 3.1, 9.8, 0, w=2.0, name="Whiteboard_01")
F.whiteboard(S, 8.9, 9.8, 0, w=2.0, name="Whiteboard_02")
F.wall_clock(S, 10.7, 9.8, 0, name="WallClock")
S.anchor("STAND", "whiteboard", 3.1, 9.0, 0, n=1)
S.anchor("STAND", "whiteboard", 8.9, 9.0, 0, n=2)
S.anchor("STAND", "screen", 7.75, 8.9, 180, n=1)          # 站在布幕旁面向學員講解

# ---- 講桌（講者面向南）與講師桌（東北角，面向學員）
F.lectern(S, 4.9, 8.35, R(180), name="Lectern")
S.anchor("STAND", "lectern", 4.9, 8.8, 180, n=1)
F.desk(S, 10.3, 8.2, R(180), w=1.5, d=0.7, top="wood_light", name="InstructorDesk")
F.chair(S, 10.3, 8.9, R(180), color="chair_red", name="InstructorChair")
F.monitor(S, 10.55, 8.1, R(180), name="InstructorMonitor")
F.keyboard(S, 10.55, 8.38, R(180), name="InstructorKeyboard")
F.laptop(S, 9.85, 8.25, R(180), name="InstructorLaptop")
instr_seat = S.anchor("SEAT", "instructor", 10.3, 8.9, 180, n=1)
instr_status = S.anchor("STATUS", "", 10.3, 8.4, n=1)
F.pendant_status_lamp(S, 10.3, 8.4, z=2.2, name="StatusPendant_01", color=(0.2, 0.6, 1.0))

# ---- 學員區：3 排（西／中／東）× 4 列雙人桌，共 24 席，全部面向北
COLS, ROWS = (2.7, 6.0, 9.3), (6.9, 5.4, 3.9, 2.4)
tables, seat_n, t_n = [], 0, 0
for r, ty in enumerate(ROWS, 1):
    for c, tx in enumerate(COLS, 1):
        t_n += 1
        tname = "TrainingTable_%02d" % t_n
        F.training_table(S, tx, ty, 0, name=tname)
        st = S.anchor("STATUS", "", tx, ty, n=t_n + 1)
        seats = []
        for sx in (-0.4, 0.4):
            seat_n += 1
            F.stack_chair(S, tx + sx, ty - 0.58, 0, color="chair_green" if c == 2 else "chair_seat",
                          name="StudentChair_%02d" % seat_n)
            seats.append(S.anchor("SEAT", "student", tx + sx, ty - 0.58, 0, n=seat_n))
            if (seat_n + r) % 3:
                F.laptop(S, tx + sx, ty - 0.08, 0, name="StudentLaptop_%02d" % seat_n)
        tables.append({"id": "T%02d" % t_n, "row": r, "col": c, "object": tname, "seats": seats, "status_anchor": st})

# ---- 西側前段：海報夾（紙面朝東）
F.flipchart(S, 0.95, 7.3, R(90), name="Flipchart")
S.anchor("STAND", "flipchart", 1.75, 7.3, 90, n=1)

# ---- 後方（南牆）：教材矮櫃 ×3、事務機、飲水機、衣帽架、植栽
for i in range(3):
    F.cabinet(S, 4.2 + 0.9 * i, 0.2 + 0.225, R(180), h=0.9, name="MaterialCabinet_%d" % (i + 1))
F.carton_stack(S, 4.3, 0.42, R(180), n=2, z=0.9, name="HandoutBoxes")
S.anchor("POI", "materials", 5.1, 1.3, 180, n=1)
F.printer(S, 7.3, 0.2 + 0.36, R(180), name="Printer")
S.anchor("POI", "printer", 7.3, 1.4, 180, n=1)
F.water_dispenser(S, 8.6, 0.42, R(180), name="WaterDispenser")
S.anchor("POI", "water", 8.6, 1.2, 180, n=1)
F.coat_rail(S, 2.9, 0.5, 0, n=3, name="CoatRail")
S.anchor("POI", "coat", 2.9, 1.25, 180, n=1)
for (px, py) in ((11.35, 9.35), (0.65, 5.2), (9.7, 0.65)):
    F.plant(S, px, py)

S.extra_json["tables"] = tables
S.extra_json["instructor"] = {"object": "InstructorDesk", "seat": instr_seat, "status_anchor": instr_status,
                              "teach_anchors": ["STAND_lectern_01", "STAND_screen_01", "STAND_whiteboard_01",
                                                "STAND_whiteboard_02", "STAND_flipchart_01"]}
S.extra_json["displays"] = [
    {"object": "ProjectorScreen", "kind": "screen", "wall": "N", "size_m": [3.0, 1.75]},
    {"object": "Whiteboard_01", "kind": "whiteboard", "wall": "N"},
    {"object": "Whiteboard_02", "kind": "whiteboard", "wall": "N"},
]
S.finish(HERE)
