"""場景 024：醫院護理站（病房單元核心）。
中央 U 型護理站（訪客高檯面＋4 席護理工作位、吊掛病人狀態看板）、西北角玻璃隔間給藥準備室
（自動化藥品調劑櫃、藥品冰箱、備藥檯與水槽、給藥車）、東北角 2 床觀察區（病床、床頭設備帶、生理監視器、
點滴架、床上桌、隔簾）、南側候診長椅、急救車、輪椅、行動護理工作車、布巾車、乾洗手。
南牆兩門通往走廊，東西牆各一門通往病房走廊。
執行：python3.13 build.py（需 pip install bpy）"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from scenelib import *
import furniture as F

S = Scene("024", "nurse_station", "醫院護理站", "Hospital Nurse Station", "service", (12, 10),
          tags=["hospital", "healthcare", "nurse-station", "medication-room", "observation-beds", "service"])
R = math.radians

mat("floor_vinyl", (0.74, 0.78, 0.76), rough=0.35)
mat("wall_mint", (0.70, 0.84, 0.80))
S.add_door("S", 3)
S.add_door("S", 9)
S.add_door("W", 5)
S.add_door("E", 5)
S.add_window("S", 6, width=2.0)
S.add_window("E", 8, width=1.6)
S.build_shell(floor="floor_vinyl", wall="wall", accent={"N": "wall_mint"})
S.light_grid(3, 2, power=50)

# ---- 中央 U 型護理站：前段（訪客側朝南）＋東西兩側回檯
F.nurse_counter(S, 6.0, 3.9, 0, w=6.0, name="NurseCounter_Front")
F.nurse_counter(S, 3.4, 5.15, R(-90), w=1.7, name="NurseCounter_West")
F.nurse_counter(S, 8.6, 5.15, R(90), w=1.7, name="NurseCounter_East")
F.hanging_display(S, 6.0, 3.9, 0, w=2.2, h=0.6, z=2.15, rows=4, name="PatientStatusBoard")
stations = []
for i, sx in enumerate((4.35, 5.45, 6.55, 7.65), 1):
    F.chair(S, sx, 4.95, R(180), color="chair_seat" if i % 2 else "chair_green", name="NurseChair_%02d" % i)
    F.monitor(S, sx, 3.95, R(180), name="NurseMonitor_%02d" % i)
    F.keyboard(S, sx, 4.2, R(180), z=0.76, name="NurseKeyboard_%02d" % i)
    seat = S.anchor("SEAT", "station", sx, 4.95, 180, n=i)
    st = S.anchor("STATUS", "", sx, 4.95, n=i)
    stations.append({"seat": seat, "status_anchor": st, "monitor": "NurseMonitor_%02d" % i})
F.hotline_phone(S, 3.4, 5.6, R(-90), z=0.76, color=(0.85, 0.85, 0.85), name="NursePhone")
F.laptop(S, 8.6, 5.4, R(90), z=0.76, name="ChartLaptop")
S.anchor("STAND", "counter", 4.8, 3.0, 0, n=1)            # 訪客／家屬詢問點（高檯面南側）
S.anchor("STAND", "counter", 7.2, 3.0, 0, n=2)
S.anchor("STAND", "station_back", 6.0, 6.45, 180, n=1)     # 站內交班／查看看板

# ---- 西北：給藥準備室（玻璃隔間，門洞朝站區）
F.interior_wall(S, 0.2, 7.2, 5.0, 7.2, doors=[(2.3, 3.4)], glass=(1.0, 2.1), name="MedRoomWall_S")
F.interior_wall(S, 5.0, 7.14, 5.0, 9.8, name="MedRoomWall_E")
F.med_dispensing_cabinet(S, 1.0, 9.5, 0, name="MedDispenser")
F.fridge(S, 2.1, 9.475, 0, w=0.7, d=0.65, h=1.6, name="MedFridge")
F.kitchen_counter(S, 3.75, 9.5, 0, w=1.8, d=0.6, top="desk_white", body="cabinet", name="PrepCounter")
F.sink(S, 4.2, 9.5, 0, z=0.9, name="PrepSink")
F.bottles(S, 3.35, 9.6, 0, z=0.9, n=4, name="MedBottles")
F.wall_dispenser(S, 4.85, 8.3, R(90), z=1.25, kind="sanitizer", name="Sanitizer_MedRoom")
F.wall_dispenser(S, 3.3, 9.8, 0, z=1.35, kind="gloves", name="GloveRack")
F.wall_dispenser(S, 0.2, 8.4, R(-90), z=1.1, kind="sharps", name="SharpsBin")
F.med_cart(S, 0.75, 7.85, R(-90), laptop=False, name="MedCart")
S.anchor("POI", "med_dispenser", 1.0, 8.7, 0, n=1)
S.anchor("POI", "med_fridge", 2.1, 8.45, 0, n=1)
S.anchor("STAND", "med_prep", 3.75, 8.75, 0, n=1)
S.anchor("POI", "med_cart", 1.55, 7.85, 90, n=1)
med_status = S.anchor("STATUS", "", 2.6, 8.5, n=5)

# ---- 北中：清潔耗材架＋布巾車
F.wire_shelf(S, 6.0, 9.5, 0, w=1.2, d=0.5, seed=2, name="SupplyShelf")
S.anchor("POI", "supplies", 6.0, 8.85, 0, n=1)
F.linen_cart(S, 6.1, 7.75, 0, name="LinenCart")
S.anchor("POI", "linen", 6.1, 7.15, 0, n=1)

# ---- 東北：2 床觀察區
beds = []
for k, bx in enumerate((8.0, 10.7), 1):
    F.hospital_bed(S, bx, 8.7, 0, name="Bed_%02d" % k)
    F.bed_headwall(S, bx, 9.8, 0, name="Headwall_%02d" % k)
    st = S.anchor("STATUS", "", bx, 8.7, n=5 + k)
    beds.append({"id": "BED_%02d" % k, "object": "Bed_%02d" % k, "status_anchor": st})
F.bedside_monitor(S, 7.2, 9.45, R(-30), name="VitalsMonitor_01")
F.bedside_monitor(S, 11.5, 9.45, R(30), name="VitalsMonitor_02")
F.iv_pole(S, 8.85, 9.5, name="IVPole_01")
F.iv_pole(S, 9.95, 9.5, name="IVPole_02")
F.overbed_table(S, 8.25, 8.0, 0, name="OverbedTable_01")
F.overbed_table(S, 10.95, 8.0, 0, name="OverbedTable_02")
F.privacy_curtain(S, 9.4, 8.4, 9.4, 9.8, name="Curtain_Between")
F.privacy_curtain(S, 7.05, 8.6, 7.05, 9.0, folds=4, obstacle=False, name="Curtain_WestGathered")
F.chair(S, 7.0, 8.0, R(-90), color="chair_green", name="VisitorChair_01")
F.chair(S, 11.4, 7.1, R(30), color="chair_green", name="VisitorChair_02")
S.anchor("STAND", "bedside", 8.95, 8.1, 90, n=1)
S.anchor("STAND", "bedside", 9.85, 7.8, -90, n=2)
S.anchor("SEAT", "visitor", 7.0, 8.0, -90, n=1)
S.anchor("SEAT", "visitor", 11.4, 7.1, 30, n=2)
beds[0].update({"nurse_anchor": "STAND_bedside_01", "visitor_seat": "SEAT_visitor_01", "monitor": "VitalsMonitor_01"})
beds[1].update({"nurse_anchor": "STAND_bedside_02", "visitor_seat": "SEAT_visitor_02", "monitor": "VitalsMonitor_02"})

# ---- 行動護理工作車（站區東北）
F.med_cart(S, 9.7, 6.6, R(180), laptop=True, name="WorkstationCart")
S.anchor("STAND", "cart", 9.7, 5.95, 0, n=1)

# ---- 南側：候診長椅、牆鐘、乾洗手
F.bench(S, 6.0, 0.5, 0, w=2.4, color="fabric_teal", name="WaitingBench")
for i, bx in enumerate((5.2, 6.0, 6.8), 1):
    S.anchor("SEAT", "waiting", bx, 0.75, 0, n=i)
F.wall_clock(S, 6.0, 0.2, R(180), z=2.55, name="WallClock")
F.wall_dispenser(S, 3.9, 0.2, R(180), kind="sanitizer", name="Sanitizer_S1")
F.wall_dispenser(S, 8.1, 0.2, R(180), kind="sanitizer", name="Sanitizer_S2")
F.wall_dispenser(S, 0.2, 6.0, R(-90), kind="sanitizer", name="Sanitizer_W")
F.wall_dispenser(S, 11.8, 6.0, R(90), kind="sanitizer", name="Sanitizer_E")
S.anchor("POI", "sanitizer", 3.9, 0.8, 180, n=1)
S.anchor("POI", "sanitizer", 8.1, 0.8, 180, n=2)

# ---- 西側：病人動態白板；東側：急救車、輪椅
F.whiteboard(S, 0.2, 2.6, R(-90), w=1.8, name="PatientBoard")
S.anchor("STAND", "patient_board", 1.0, 2.6, 90, n=1)
F.emergency_cart(S, 11.45, 2.8, R(90), name="EmergencyCart")
S.anchor("POI", "emergency_cart", 10.6, 2.8, -90, n=1)
F.wheelchair(S, 10.4, 0.75, 0, name="Wheelchair_01")
F.wheelchair(S, 11.2, 0.75, 0, name="Wheelchair_02")
S.anchor("POI", "wheelchair", 10.8, 1.55, 180, n=1)
for (px, py) in ((0.6, 0.6), (0.6, 6.8)):
    F.plant(S, px, py)

S.extra_json["stations"] = stations
S.extra_json["beds"] = beds
S.extra_json["rooms"] = [
    {"id": "MED_ROOM", "name_zh": "給藥準備室", "rect": [0.2, 7.2, 5.0, 9.8], "door": [2.5, 3.6],
     "status_anchor": med_status},
    {"id": "OBS_BAY", "name_zh": "觀察區（2 床）", "rect": [7.0, 7.2, 11.8, 9.8]},
]
S.scene.view_settings.exposure = -0.6
S.finish(HERE)
