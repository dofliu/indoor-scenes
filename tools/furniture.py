"""通用家具／設備產生器（無任何品牌、商標）。
所有函式的 (x, y) 為家具中心、yaw 為弧度（Blender Z 旋轉；0 = 正面朝 +Y）。
「正面」定義：椅子面向 +Y 時人坐的方向；桌子的「使用者側」在 -Y 側（人坐在桌子南側，面向北）。
"""
import math
from scenelib import Piece, mat

R = math.radians


def desk(S, x, y, yaw=0.0, w=1.4, d=0.7, h=0.74, top="desk_top", name="Desk", panel=True):
    """辦公桌：桌面 + 兩側板 + 背板。使用者坐在 -Y 側。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h - 0.0125, w, d, 0.025, top)
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.02), 0, (h - 0.025) / 2, 0.03, d - 0.08, h - 0.025, "desk_leg")
    if panel:
        p.box(0, d / 2 - 0.05, h * 0.62, w - 0.08, 0.02, h * 0.5, "desk_leg")
    p.finish(footprint=(w, d))
    return p


def chair(S, x, y, yaw=0.0, color="chair_seat", name="Chair"):
    """辦公椅（五星腳）。人坐向 +Y（yaw=0）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.cyl(0, 0, 0.03, 0.30, 0.03, "metal_dark", seg=5)
    p.cyl(0, 0, 0.25, 0.03, 0.40, "metal_dark", seg=8)
    p.box(0, 0.02, 0.48, 0.46, 0.46, 0.07, color)
    p.box(0, -0.2, 0.78, 0.44, 0.07, 0.50, color)
    for sx in (-1, 1):
        p.box(sx * 0.25, 0.0, 0.62, 0.04, 0.30, 0.03, "metal_dark")
    p.finish(obstacle=False)
    return p


def monitor(S, x, y, yaw=0.0, sz=(0.56, 0.32), z=0.74, name="Monitor"):
    """桌上螢幕，螢幕面朝 -Y（面向坐在南側的人）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.01, 0.22, 0.16, 0.02, "metal_dark")
    p.box(0, 0.02, 0.10, 0.04, 0.04, 0.18, "metal_dark")
    p.box(0, 0.03, 0.17 + sz[1] / 2, sz[0], 0.025, sz[1], "plastic_black")
    p.box(0, 0.0165, 0.17 + sz[1] / 2, sz[0] - 0.03, 0.002, sz[1] - 0.03, mat("screen_glow", (0.05, 0.15, 0.3), emit=(0.08, 0.3, 0.6)))
    p.finish(obstacle=False)
    return p


def keyboard(S, x, y, yaw=0.0, z=0.74, name="Keyboard"):
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.01, 0.42, 0.14, 0.02, "plastic_white")
    p.box(0.3, 0, 0.008, 0.06, 0.10, 0.016, "plastic_black")
    p.finish(obstacle=False)
    return p


def laptop(S, x, y, yaw=0.0, z=0.74, name="Laptop"):
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.008, 0.32, 0.22, 0.016, "metal")
    p.box(0, 0.11, 0.115, 0.32, 0.012, 0.21, "metal_dark")
    p.finish(obstacle=False)
    return p


def divider(S, x, y, w, yaw=0.0, h0=0.74, h=0.45, name="Divider"):
    """桌面隔板（磨砂）。"""
    p = Piece(S, name, x, y, h0, yaw=yaw, coll="PROPS")
    p.box(0, 0, h / 2, w, 0.03, h, mat("divider_fabric", (0.55, 0.62, 0.68), rough=0.9))
    p.finish(obstacle=False)
    return p


def cabinet(S, x, y, yaw=0.0, w=0.9, d=0.45, h=1.8, color="cabinet", name="Cabinet", doors=True):
    """儲物櫃，正面朝 -Y 側（靠牆放置時 yaw 使背面貼牆）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h / 2, w, d, h, color)
    if doors:
        p.box(0, -d / 2 - 0.005, h / 2, 0.008, 0.01, h - 0.05, "metal_dark")
        for sx in (-1, 1):
            p.box(sx * 0.06, -d / 2 - 0.012, h * 0.5, 0.02, 0.02, 0.2, "metal")
    p.finish(footprint=(w, d))
    return p


def table(S, x, y, yaw=0.0, w=1.6, d=0.8, h=0.74, top="wood_light", leg="metal_dark", name="Table", obstacle=True):
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h - 0.02, w, d, 0.04, top)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (w / 2 - 0.06), sy * (d / 2 - 0.06), (h - 0.04) / 2, 0.05, 0.05, h - 0.04, leg)
    p.finish(footprint=(w, d), obstacle=obstacle)
    return p


def round_table(S, x, y, r=0.5, h=1.05, top="wood_light", name="RoundTable"):
    p = Piece(S, name, x, y)
    p.cyl(0, 0, h - 0.02, r, 0.04, top, seg=28)
    p.cyl(0, 0, (h - 0.04) / 2, 0.04, h - 0.04, "metal_dark", seg=10)
    p.cyl(0, 0, 0.015, r * 0.5, 0.03, "metal_dark", seg=20)
    p.finish(footprint=(2 * r, 2 * r))
    return p


def whiteboard(S, x, y, yaw=0.0, w=2.4, h=1.2, z=0.9, name="Whiteboard"):
    """壁掛白板，正面朝 -Y（yaw=0 時貼北牆）。(x,y) 為背面中心。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, -0.015, h / 2, w, 0.03, h, "metal")
    p.box(0, -0.032, h / 2, w - 0.06, 0.005, h - 0.06, "whiteboard")
    p.box(0, -0.05, 0.02, w * 0.6, 0.05, 0.02, "metal")
    p.finish(obstacle=False)
    return p


def plant(S, x, y, h=1.1, name="Plant"):
    p = Piece(S, name, x, y, coll="PROPS")
    p.cyl(0, 0, 0.18, 0.2, 0.36, "pot", seg=16)
    p.cyl(0, 0, 0.37, 0.18, 0.02, "wood_dark", seg=16)
    p.cyl(0, 0, 0.37 + h * 0.3, 0.015, h * 0.6, "wood_dark", seg=6)
    p.sphere(0, 0, 0.37 + h * 0.7, 0.30, "leaf", 1, 1, 1.1, seg=10)
    p.sphere(0.12, 0.08, 0.37 + h * 0.5, 0.2, "leaf", seg=8)
    p.sphere(-0.12, -0.06, 0.37 + h * 0.55, 0.2, "leaf", seg=8)
    p.finish(footprint=(0.4, 0.4))
    return p


def printer(S, x, y, yaw=0.0, name="Printer"):
    """多功能影印機（落地型，操作面朝 -Y）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.45, 0.8, 0.65, 0.9, "plastic_white")
    p.box(0, 0, 0.93, 0.8, 0.65, 0.06, "metal")
    p.box(0, -0.2, 0.7, 0.3, 0.18, 0.02, "plastic_black")
    p.box(0, -0.33, 0.3, 0.6, 0.02, 0.04, "metal_dark")
    p.finish(footprint=(0.8, 0.65))
    return p


def water_dispenser(S, x, y, yaw=0.0, name="WaterDispenser"):
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.45, 0.32, 0.34, 0.9, "plastic_white")
    p.cyl(0, 0, 1.12, 0.14, 0.35, mat("water_blue", (0.5, 0.75, 0.95), rough=0.1, alpha=0.6), seg=16)
    p.box(0, -0.18, 0.8, 0.12, 0.02, 0.04, "panel_blue")
    p.finish(footprint=(0.34, 0.36))
    return p


def sofa(S, x, y, yaw=0.0, w=2.0, d=0.9, color="fabric_grey", name="Sofa", seat_clear=False):
    """沙發，坐向 +Y（yaw=0 背靠南側）。seat_clear=True 時導航障礙只含靠背半部，讓坐下點貼近導航網格。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.2, w, d, 0.4, "metal_dark")
    p.box(0, 0.05, 0.43, w - 0.3, d - 0.2, 0.18, color)
    p.box(0, -d / 2 + 0.1, 0.65, w, 0.2, 0.5, color)
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.1), 0, 0.5, 0.2, d, 0.4, color)
    p.finish(footprint=(w, d / 2, 0, -d / 4) if seat_clear else (w, d))
    return p


def rug(S, x, y, w, d, color="rug", name="Rug"):
    p = Piece(S, name, x, y, coll="PROPS")
    p.box(0, 0, 0.005, w, d, 0.01, mat(color, rough=0.95))
    p.finish(obstacle=False)
    return p


def screen_wall(S, x, y, w, h=1.6, yaw=0.0, z=0.8, name="ScreenWall"):
    """壁掛大螢幕。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, -0.03, h / 2, w, 0.06, h, "plastic_black")
    p.box(0, -0.062, h / 2, w - 0.08, 0.004, h - 0.08, mat("screen_glow", (0.05, 0.15, 0.3), emit=(0.08, 0.3, 0.6)))
    p.finish(obstacle=False)
    return p


def status_lamp(S, x, y, z=2.0, name="StatusLamp", color=(0.2, 0.9, 0.3)):
    """小型狀態燈座（吊在 STATUS 錨點下方）。"""
    p = Piece(S, name, x, y, z, coll="PROPS")
    p.cyl(0, 0, 0, 0.05, 0.04, "metal_dark", seg=12)
    p.sphere(0, 0, -0.06, 0.05, mat("status_" + "_".join("%d" % (c * 10) for c in color), color, emit=color), seg=10)
    p.finish(obstacle=False)
    return p


def projector(S, x, y, z, yaw=0.0, name="Projector"):
    """吊掛式投影機（吊桿＋機身＋鏡頭，鏡頭朝 +Y 本地方向）。z 為天花板高度。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.cyl(0, 0, -0.1, 0.02, 0.2, "metal_dark", seg=8)
    p.box(0, 0, -0.24, 0.34, 0.26, 0.1, "plastic_white")
    p.cyl(0, 0.15, -0.24, 0.05, 0.06, "plastic_black", seg=12, axis="Y")
    p.finish(obstacle=False)
    return p


def projector_screen(S, x, y, w=2.8, h=1.75, z=0.95, name="ProjectorScreen"):
    """北牆吊掛式投影布幕，(x,y) 為牆內側面中心，正面朝 -Y。"""
    p = Piece(S, name, x, y, z, coll="PROPS")
    p.box(0, -0.04, h + 0.12, w + 0.1, 0.08, 0.08, "metal_dark")
    p.box(0, -0.045, h / 2 + 0.05, w, 0.01, h, "whiteboard")
    p.finish(obstacle=False)
    return p


def conference_table(S, x, y, yaw=0.0, w=4.0, d=1.4, h=0.74, name="ConferenceTable"):
    """會議長桌：厚桌面＋兩個寬腳座＋桌面中央線路盒與麥克風。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h - 0.03, w, d, 0.06, "wood_dark")
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.5), 0, (h - 0.06) / 2, 0.08, d - 0.4, h - 0.06, "metal_dark")
        p.box(sx * (w / 2 - 0.5), 0, 0.02, 0.1, d - 0.2, 0.04, "metal_dark")
    for sx in (-1.0, 0.0, 1.0):
        p.box(sx * w * 0.28, 0, h + 0.008, 0.16, 0.12, 0.016, "metal")
        p.cyl(sx * w * 0.28, 0.2, h + 0.03, 0.04, 0.06, "plastic_black", seg=12)
    p.finish(footprint=(w, d))
    return p


def glass_panel(S, x, y, w, yaw=0.0, h=2.1, name="GlassPanel"):
    """玻璃隔間板（含上下金屬框）。w 沿本地 X，厚 0.04；列為導航障礙。"""
    p = Piece(S, name, x, y, yaw=yaw, coll="PROPS")
    p.box(0, 0, h / 2, w, 0.01, h - 0.08, mat("glass_panel", (0.6, 0.8, 0.9), rough=0.05, alpha=0.25))
    p.box(0, 0, 0.02, w, 0.04, 0.04, "metal_dark")
    p.box(0, 0, h - 0.02, w, 0.04, 0.04, "metal_dark")
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.02), 0, h / 2, 0.04, 0.04, h, "metal_dark")
    p.finish(footprint=(w, 0.05))
    return p


def stool(S, x, y, h=0.65, color="fabric_orange", name="Stool"):
    p = Piece(S, name, x, y)
    p.cyl(0, 0, h - 0.04, 0.17, 0.08, color, seg=16)
    p.cyl(0, 0, h / 2 - 0.04, 0.025, h - 0.08, "metal_dark", seg=8)
    p.cyl(0, 0, 0.015, 0.16, 0.03, "metal_dark", seg=16)
    p.finish(obstacle=False)
    return p


def conference_chair(S, x, y, yaw=0.0, color="chair_seat", name="MeetChair"):
    """會議椅（四腳固定、無扶手）。人坐向 +Y（yaw=0）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * 0.2, sy * 0.19, 0.22, 0.035, 0.035, 0.44, "metal_dark")
    p.box(0, 0.0, 0.46, 0.46, 0.46, 0.07, color)
    p.box(0, -0.21, 0.74, 0.44, 0.06, 0.45, color)
    p.finish(obstacle=False)
    return p


def speakerphone(S, x, y, z=0.74, name="Speakerphone"):
    """桌面會議喇叭。"""
    p = Piece(S, name, x, y, z, coll="PROPS")
    p.cyl(0, 0, 0.02, 0.12, 0.04, "plastic_black", seg=20)
    p.cyl(0, 0, 0.042, 0.08, 0.004, "metal", seg=20)
    p.finish(obstacle=False)
    return p


# ---------------------------------------------------------------- 茶水間／廚房設備（場景 004 起）
def kitchen_counter(S, x, y, yaw=0.0, w=1.2, d=0.6, h=0.9, name="Counter", top="desk_white", body="wood_dark"):
    """廚房流理台（正面朝 -Y，yaw=0；背靠牆）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0.01, 0.05 + (h - 0.08) / 2, w, d - 0.02, h - 0.08, body)
    p.box(0, 0, h - 0.015, w + 0.01, d, 0.03, top)
    p.box(0, -d / 2 - 0.005, 0.05 + (h - 0.08) * 0.5, w - 0.04, 0.01, h - 0.1, "metal_dark")
    p.box(0, -d / 2 - 0.012, h * 0.7, w * 0.4, 0.012, 0.015, "metal")
    p.finish(footprint=(w, d))
    return p


def sink(S, x, y, yaw=0.0, z=0.9, name="Sink"):
    """檯面水槽＋水龍頭（置於流理台上方，z=檯面高度）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.002, 0.5, 0.38, 0.006, "metal")
    p.box(0, 0, 0.0005, 0.44, 0.32, 0.002, "metal_dark")
    p.cyl(0, 0.2, 0.15, 0.015, 0.3, "metal", seg=8)
    p.box(0, 0.12, 0.3, 0.02, 0.18, 0.02, "metal")
    p.finish(obstacle=False)
    return p


def coffee_machine(S, x, y, yaw=0.0, z=0.9, name="CoffeeMachine"):
    """咖啡機（正面朝 -Y）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0.05, 0.19, 0.34, 0.36, 0.38, "metal_dark")
    p.box(0, -0.1, 0.34, 0.2, 0.06, 0.05, "plastic_black")
    p.box(0, -0.12, 0.08, 0.16, 0.12, 0.02, "metal")
    p.cyl(0, -0.12, 0.12, 0.035, 0.08, mat("mug", (0.9, 0.9, 0.88)), seg=10)
    p.box(0.1, -0.13, 0.28, 0.06, 0.02, 0.04, mat("status_green", (0.2, 0.9, 0.3), emit=(0.2, 0.9, 0.3)))
    p.finish(obstacle=False)
    return p


def microwave(S, x, y, yaw=0.0, z=0.9, name="Microwave"):
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.14, 0.46, 0.34, 0.28, "plastic_white")
    p.box(-0.05, -0.171, 0.14, 0.3, 0.004, 0.2, "plastic_black")
    p.box(0.19, -0.171, 0.14, 0.06, 0.004, 0.2, "metal_dark")
    p.finish(obstacle=False)
    return p


def fridge(S, x, y, yaw=0.0, w=0.75, d=0.7, h=1.85, name="Fridge"):
    """直立冰箱（正面朝 -Y）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h / 2, w, d, h, "metal")
    p.box(0, -d / 2 - 0.004, h * 0.62, w - 0.02, 0.006, 0.01, "metal_dark")
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.08), -d / 2 - 0.02, h * 0.62 - 0.4, 0.025, 0.03, 0.5, "plastic_black")
    p.finish(footprint=(w, d))
    return p


def vending_machine(S, x, y, yaw=0.0, w=0.95, d=0.8, h=1.85, name="VendingMachine"):
    """通用販賣機（無品牌；正面朝 -Y）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h / 2, w, d, h, "panel_blue")
    p.box(-0.08, -d / 2 - 0.004, h * 0.6, w - 0.3, 0.008, h * 0.6, mat("vend_glass", (0.15, 0.2, 0.25), rough=0.1))
    for i in range(4):
        for j in range(3):
            p.box(-0.08 - 0.22 + j * 0.22, -d / 2 - 0.012, h * 0.42 + i * 0.22, 0.14, 0.008, 0.12,
                  ("fabric_orange", "chair_red", "chair_green", "plastic_white")[(i + j) % 4])
    p.box(0.33, -d / 2 - 0.006, h * 0.7, 0.14, 0.008, 0.3, "metal_dark")
    p.box(0, -d / 2 - 0.006, 0.18, 0.5, 0.008, 0.2, "plastic_black")
    p.finish(footprint=(w, d))
    return p


def armchair(S, x, y, yaw=0.0, color="fabric_teal", name="Armchair"):
    """單人沙發椅，坐向 +Y（yaw=0 背靠南側）。"""
    return sofa(S, x, y, yaw, w=0.9, d=0.85, color=color, name=name, seat_clear=True)


def coffee_table(S, x, y, yaw=0.0, w=1.2, d=0.6, h=0.4, top="wood_light", name="CoffeeTable"):
    return table(S, x, y, yaw, w=w, d=d, h=h, top=top, name=name)


def beanbag(S, x, y, color="fabric_orange", r=0.42, name="Beanbag"):
    """懶骨頭（扁球體）。"""
    p = Piece(S, name, x, y)
    p.sphere(0, 0, 0.26, r, color, sz=0.62, seg=16)
    p.sphere(0, -r * 0.45, 0.45, r * 0.62, color, sz=0.9, seg=14)
    p.finish(footprint=(0.1, 0.1))
    return p


def tv_console(S, x, y, yaw=0.0, w=2.0, name="TVConsole"):
    """電視櫃（低櫃）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.25, w, 0.4, 0.5, "wood_dark")
    p.finish(footprint=(w, 0.4))
    return p


def foosball(S, x, y, yaw=0.0, w=1.4, d=0.75, name="Foosball"):
    """桌上足球機（長邊沿 piece X 軸）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.8, w, d, 0.1, "panel_blue")
    p.boxc(-w / 2, -d / 2, 0.8, w / 2, -d / 2 + 0.04, 0.95, "wood_dark")
    p.boxc(-w / 2, d / 2 - 0.04, 0.8, w / 2, d / 2, 0.95, "wood_dark")
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (w / 2 - 0.05), sy * (d / 2 - 0.05), 0.38, 0.07, 0.07, 0.76, "wood_dark")
    for k in range(-3, 4):
        p.cyl(k * 0.17, 0, 1.0, 0.012, d + 0.25, "metal", seg=6, axis="Y")
        p.box(k * 0.17, 0, 0.98, 0.04, 0.06, 0.1, "chair_red" if k < 0 else "plastic_white")
    p.finish(footprint=(w + 0.05, d + 0.3))
    return p


def pool_table(S, x, y, yaw=0.0, w=2.3, d=1.3, name="PoolTable"):
    """撞球桌。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.8, w, d, 0.1, "wood_dark")
    p.box(0, 0, 0.86, w - 0.2, d - 0.2, 0.03, mat("felt", (0.04, 0.32, 0.18), rough=0.9))
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (w / 2 - 0.12), sy * (d / 2 - 0.12), 0.38, 0.14, 0.14, 0.76, "wood_dark")
    for i, (bx, by) in enumerate(((0.3, 0.0), (0.38, 0.04), (0.38, -0.04), (-0.5, 0.0))):
        p.sphere(bx, by, 0.9, 0.028, ("chair_red", "fabric_orange", "chair_seat", "plastic_white")[i], seg=8)
    p.finish(footprint=(w, d))
    return p


# ---------------------------------------------------------------- 大廳／接待設備（場景 006 起）
def reception_desk(S, x, y, yaw=0.0, w=4.0, name="ReceptionDesk"):
    """接待櫃台：訪客側（-Y）為高檯面 1.1 m，工作側（+Y）為 0.74 m 桌面。(x,y) 為整體中心。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, -0.38, 0.55, w, 0.3, 1.1, "wood_dark")
    p.box(0, -0.38, 1.11, w + 0.06, 0.38, 0.04, "desk_white")
    p.box(0, 0.12, 0.735, w - 0.1, 0.72, 0.03, "desk_white")
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.08), 0.12, 0.36, 0.04, 0.6, 0.72, "desk_leg")
    p.box(0, -0.545, 0.55, w - 0.5, 0.02, 0.6, "metal")  # 前飾板（無文字）
    p.finish(footprint=(w, 1.0, 0, -0.05))
    return p


def turnstile(S, x, y, yaw=0.0, name="Turnstile"):
    """閘機柱（通道沿本地 Y 方向；yaw=0 時柱體長軸沿 Y，一對柱形成沿 X 的通道需旋轉）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.5, 0.22, 0.9, 1.0, "metal")
    p.box(0, 0, 1.01, 0.24, 0.92, 0.03, "plastic_black")
    p.box(0, 0.0, 1.03, 0.1, 0.5, 0.004, mat("status_green", (0.2, 0.9, 0.3), emit=(0.2, 0.9, 0.3)))
    p.box(0, 0.35, 0.45, 0.3, 0.02, 0.5, mat("glass_panel", (0.6, 0.8, 0.9), rough=0.05, alpha=0.25))
    p.finish(footprint=(0.3, 0.92))
    return p


def info_kiosk(S, x, y, yaw=0.0, name="InfoKiosk"):
    """立式訪客登記機（螢幕面朝 -Y）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.55, 0.45, 0.3, 1.1, "plastic_white")
    p.box(0, -0.15, 1.25, 0.5, 0.04, 0.4, "plastic_black")
    p.box(0, -0.172, 1.25, 0.46, 0.004, 0.36, mat("screen_glow", (0.05, 0.15, 0.3), emit=(0.08, 0.3, 0.6)))
    p.finish(footprint=(0.5, 0.4))
    return p


def feature_wall(S, x, y, yaw=0.0, w=4.0, h=2.3, name="FeatureWall"):
    """背景裝飾牆板（木紋條 + 無文字金屬圓盤；正面朝 -Y，(x,y) 為背面中心）。"""
    p = Piece(S, name, x, y, yaw=yaw, coll="PROPS")
    p.box(0, -0.02, h / 2 + 0.05, w, 0.04, h, "wood_light")
    for i in range(1, int(w / 0.4)):
        p.box(-w / 2 + 0.4 * i, -0.045, h / 2 + 0.05, 0.02, 0.01, h, "wood_dark")
    p.cyl(0, -0.06, 1.6, 0.3, 0.02, "metal", seg=32, axis="Y")
    p.finish(obstacle=False)
    return p


def bench(S, x, y, yaw=0.0, w=1.6, d=0.45, h=0.45, color="fabric_teal", name="Bench"):
    """長凳，坐向 +Y。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h - 0.06, w, d, 0.12, color)
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.1), 0, (h - 0.12) / 2, 0.04, d - 0.1, h - 0.12, "metal_dark")
    p.finish(footprint=(w, d))
    return p


def server_rack(S, x, y, yaw=0.0, w=0.6, d=1.0, h=2.0, name="Rack", leds=True):
    """19 吋伺服器機櫃（正面朝本地 -Y；yaw=0 時機櫃正面朝南）。含伺服器面板與狀態 LED。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h / 2, w, d, h, "metal_dark")
    p.box(0, -d / 2 - 0.01, h / 2, w - 0.06, 0.02, h - 0.1, mat("rack_front", (0.07, 0.08, 0.09), rough=0.4, metal=0.5))
    green = mat("led_green", (0.1, 0.9, 0.3), emit=(0.1, 0.9, 0.3))
    blue = mat("led_blue", (0.2, 0.5, 1.0), emit=(0.2, 0.5, 1.0))
    for i in range(10):
        zc = 0.25 + i * 0.17
        p.box(0, -d / 2 - 0.025, zc, w - 0.1, 0.02, 0.14, "metal")
        if leds:
            p.box(-w / 2 + 0.09, -d / 2 - 0.04, zc, 0.03, 0.01, 0.02, green if i % 3 else blue)
    p.finish(footprint=(w, d))
    return p


def crac_unit(S, x, y, yaw=0.0, w=0.9, d=0.9, h=1.9, name="CoolingUnit"):
    """精密空調（機房冷卻單元），正面朝本地 -Y。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h / 2, w, d, h, "cabinet")
    p.box(0, -d / 2 - 0.01, h * 0.7, w - 0.2, 0.02, 0.6, "metal")
    for i in range(6):
        p.box(0, -d / 2 - 0.015, 0.2 + i * 0.1, w - 0.2, 0.02, 0.02, "metal_dark")
    p.box(0.25, -d / 2 - 0.02, h * 0.45, 0.2, 0.02, 0.1, mat("crac_display", (0.1, 0.3, 0.5), emit=(0.1, 0.4, 0.7)))
    p.finish(footprint=(w, d))
    return p


def ups_cabinet(S, x, y, yaw=0.0, w=0.8, d=0.8, h=1.7, name="UPS"):
    """不斷電系統櫃，正面朝本地 -Y。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h / 2, w, d, h, "fabric_grey")
    p.box(0, -d / 2 - 0.01, h * 0.8, 0.4, 0.02, 0.25, mat("ups_display", (0.1, 0.5, 0.2), emit=(0.1, 0.8, 0.3)))
    p.box(0, -d / 2 - 0.01, h * 0.35, w - 0.1, 0.02, h * 0.5, "metal_dark")
    p.finish(footprint=(w, d))
    return p


def cable_tray(S, x, y, length, yaw=0.0, z=2.5, w=0.4, name="CableTray"):
    """天花吊掛線槽（沿本地 X 方向）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0, length, w, 0.03, "metal")
    for sy in (-1, 1):
        p.box(0, sy * (w / 2 - 0.01), 0.04, length, 0.02, 0.08, "metal")
    for i in range(int(length // 1.5) + 1):
        p.box(-length / 2 + 0.2 + i * 1.5, 0, 0.2, 0.03, w, 0.03, "metal_dark")
    p.finish(obstacle=False)
    return p


def crash_cart(S, x, y, yaw=0.0, name="CrashCart"):
    """機房推車（螢幕＋鍵盤），使用者面向本地 +Y 側。"""
    p = Piece(S, name, x, y, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.45, 0.6, 0.5, 0.04, "metal")
    p.box(0, 0, 0.1, 0.6, 0.5, 0.03, "metal")
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * 0.28, sy * 0.22, 0.25, 0.03, 0.03, 0.5, "metal_dark")
    p.box(0, 0.1, 0.8, 0.4, 0.03, 0.28, "screen")
    p.box(0, -0.05, 0.49, 0.36, 0.14, 0.015, "plastic_black")
    p.finish(footprint=(0.6, 0.5))
    return p


# ---------------------------------------------------------------- 控制中心（013 起）
def control_console(S, x, y, yaw=0.0, w=1.6, d=0.85, h=0.74, screens=3, name="Console"):
    """監控工位：桌面＋側板＋後方矮背牆＋弧形排列的 2–3 面螢幕＋鍵盤。使用者坐在 -Y 側、面向 +Y。"""
    p = Piece(S, name, x, y, yaw=yaw)
    glow = mat("screen_glow", (0.05, 0.15, 0.3), emit=(0.08, 0.3, 0.6))
    p.box(0, 0, h - 0.02, w, d, 0.04, "desk_white")
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.02), 0, (h - 0.04) / 2, 0.04, d - 0.06, h - 0.04, "desk_leg")
    p.box(0, d / 2 - 0.03, 0.55, w, 0.06, 1.10, "desk_leg")                 # 背牆（遮線、隔開前排）
    p.box(0, d / 2 - 0.03, 1.115, w, 0.10, 0.03, "metal")                   # 背牆頂蓋
    sw, sh = 0.50, 0.30
    offs = (-1, 0, 1) if screens >= 3 else (-0.5, 0.5)
    for k in offs:
        ang = -k * math.radians(22)
        cx, cy = k * (sw + 0.015) * math.cos(math.radians(11) * abs(k)), d / 2 - 0.20 - abs(k) * 0.085
        p.box(cx, cy + 0.04, h + 0.11, 0.04, 0.04, 0.22, "metal_dark", rz=ang)
        p.box(cx, cy, h + 0.12 + sh / 2, sw, 0.025, sh, "plastic_black", rz=ang)
        p.box(cx + 0.014 * math.sin(ang), cy - 0.014 * math.cos(ang), h + 0.12 + sh / 2, sw - 0.03, 0.002, sh - 0.03, glow, rz=ang)
    p.box(0, -0.12, h + 0.01, 0.42, 0.14, 0.02, "plastic_white")             # 鍵盤
    p.box(0.33, -0.12, h + 0.008, 0.06, 0.10, 0.016, "plastic_black")        # 滑鼠
    p.box(-0.55, -0.05, h + 0.03, 0.16, 0.20, 0.06, "metal_dark")            # 通話面板
    p.finish(footprint=(w, d))
    return p


def video_wall(S, x, y, yaw=0.0, cols=4, rows=2, tw=1.6, th=0.9, z=0.85, name="VideoWall"):
    """拼接大螢幕牆，正面朝 -Y（(x,y) 為背面中心）。每格以發光方塊畫出通用的圖表／狀態矩陣／趨勢線（無文字、無商標）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    W, H = cols * tw, rows * th
    base = mat("vw_base", (0.02, 0.05, 0.10), emit=(0.01, 0.035, 0.08))
    cs = {"g": mat("vw_green", (0.1, 0.8, 0.4), emit=(0.08, 0.75, 0.35)),
          "a": mat("vw_amber", (0.9, 0.6, 0.1), emit=(0.9, 0.55, 0.08)),
          "r": mat("vw_red", (0.9, 0.2, 0.15), emit=(0.9, 0.15, 0.1)),
          "b": mat("vw_blue", (0.2, 0.6, 0.95), emit=(0.15, 0.55, 0.95)),
          "w": mat("vw_white", (0.8, 0.9, 1.0), emit=(0.6, 0.75, 0.9))}
    p.box(0, -0.04, H / 2, W + 0.12, 0.08, H + 0.12, "plastic_black")
    yf = -0.083

    def E(u, v, su, sv, c):   # u,v 為牆面座標（左下為 -W/2, 0）
        p.box(u, yf - 0.004, v, su, 0.004, sv, cs[c])
    for i in range(cols):
        for j in range(rows):
            u0, v0 = -W / 2 + i * tw, j * th
            p.box(u0 + tw / 2, yf, v0 + th / 2, tw - 0.03, 0.006, th - 0.03, base)
            kind = (i + 2 * j) % 4
            E(u0 + 0.33, v0 + th - 0.11, 0.42, 0.045, "w")                  # 標題列
            if kind == 0:      # 長條圖
                for k, hh in enumerate((0.25, 0.42, 0.33, 0.55, 0.47, 0.30, 0.52, 0.38)):
                    E(u0 + 0.22 + k * 0.165, v0 + 0.10 + hh / 2, 0.10, hh, "b" if k % 3 else "g")
            elif kind == 1:    # 代理人狀態矩陣
                pat = "ggagggrggaggggggagggggga"
                for k in range(24):
                    E(u0 + 0.20 + (k % 8) * 0.17, v0 + 0.16 + (k // 8) * 0.17, 0.12, 0.12, pat[(k + 5 * i + 3 * j) % 24])
            elif kind == 2:    # 趨勢折線（以短段近似）
                ys = (0.20, 0.27, 0.24, 0.35, 0.31, 0.44, 0.40, 0.52, 0.49, 0.58)
                for k, yy in enumerate(ys):
                    E(u0 + 0.18 + k * 0.135, v0 + yy, 0.12, 0.03, "g")
                    E(u0 + 0.18 + k * 0.135, v0 + yy * 0.55 + 0.04, 0.12, 0.03, "a")
            else:              # 佇列／進度條
                for k, ww in enumerate((1.1, 0.8, 1.25, 0.55, 0.95)):
                    E(u0 + 0.15 + ww / 2, v0 + 0.14 + k * 0.115, ww, 0.06, ("b", "g", "b", "a", "g")[k])
    p.finish(obstacle=False)
    return p


def pendant_status_lamp(S, x, y, z=2.2, name="StatusPendant", color=(0.2, 0.9, 0.3)):
    """自天花板垂吊的狀態燈（細桿＋燈座＋發光球），發光球中心約在 STATUS 錨點高度 z。"""
    p = Piece(S, name, x, y, 0, coll="PROPS")
    top = S.H
    p.cyl(0, 0, (top + z + 0.08) / 2, 0.008, top - z - 0.08, "metal_dark", seg=6)
    p.cyl(0, 0, z + 0.07, 0.05, 0.04, "metal_dark", seg=12)
    p.sphere(0, 0, z, 0.06, mat("status_" + "_".join("%d" % (c * 10) for c in color), color, emit=color), seg=10)
    p.finish(obstacle=False)
    return p


# ---------------------------------------------------------------- 代理人工作艙（014 起）
def agent_pod(S, x, y, yaw=0.0, w=1.6, d=1.6, h=1.5, accent=(0.10, 0.50, 0.52), lamp=(0.2, 0.9, 0.3),
              lamp_z=2.2, index=1, name="AgentPod"):
    """標準化代理人工作艙：背板（+Y 側，靠牆）＋兩側隔板＋桌面＋雙螢幕＋運算單元＋地墊＋背板頂端狀態燈座。
    (x,y) 為艙位中心，使用者坐在 -Y 側、面向 +Y；艙口開在 -Y 側。狀態燈球心在背板中央上方 lamp_z。
    index 以背板上的小方點數量表示艙號（不使用文字）。回傳 (piece, 椅子位置, 狀態燈位置)（世界座標）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    glow = mat("screen_glow", (0.05, 0.15, 0.3), emit=(0.08, 0.3, 0.6))
    acc = mat("pod_acc_" + "_".join("%d" % (c * 100) for c in accent), accent, rough=0.8)
    shell = mat("pod_shell", (0.80, 0.82, 0.84), rough=0.7)
    t = 0.06
    yb = d / 2 - t / 2                      # 背板中心
    side_len = d - 0.3                      # 側板不到艙口，留 0.3 m 讓出入口較寬
    ys = d / 2 - side_len / 2
    p.box(0, yb, h / 2, w, t, h, shell)                                   # 背板
    p.box(0, yb - t / 2 - 0.006, h - 0.16, w - 2 * t, 0.012, 0.22, acc)       # 背板色帶
    for sx in (-1, 1):
        p.box(sx * (w / 2 - t / 2), ys, (h - 0.1) / 2, t, side_len, h - 0.1, shell)
        p.box(sx * (w / 2 - t / 2), ys, h - 0.1 + 0.015, t + 0.02, side_len, 0.03, "metal_dark")
        p.box(sx * (w / 2 - t / 2), d / 2 - side_len - 0.012, (h - 0.1) / 2, t + 0.01, 0.024, h - 0.1, acc)   # 側板端蓋
    p.box(0, yb, h + 0.015, w + 0.02, t + 0.02, 0.03, "metal_dark")       # 背板頂蓋
    # 桌面
    dd, dh = 0.65, 0.74
    yd = d / 2 - t - dd / 2
    p.box(0, yd, dh - 0.015, w - 2 * t, dd, 0.03, "desk_white")
    p.box(0, yd + dd / 2 - 0.25, dh / 2, 0.05, 0.05, dh - 0.03, "desk_leg")
    p.box(0, yd - dd / 2 + 0.02, dh - 0.045, w - 2 * t, 0.03, 0.03, "desk_leg")
    # 雙螢幕（掛在背板上）
    sw, sh = 0.56, 0.33
    for k in (-1, 1):
        cx = k * (sw / 2 + 0.01)
        p.box(cx, d / 2 - t - 0.035, dh + 0.14 + sh / 2, sw, 0.03, sh, "plastic_black")
        p.box(cx, d / 2 - t - 0.052, dh + 0.14 + sh / 2, sw - 0.03, 0.002, sh - 0.03, glow)
    p.box(0, d / 2 - t - 0.02, dh + 0.14 + sh / 2, 0.10, 0.04, 0.10, "metal_dark")
    p.box(-0.05, yd - 0.12, dh + 0.01, 0.42, 0.14, 0.02, "plastic_white")       # 鍵盤
    p.box(0.28, yd - 0.12, dh + 0.008, 0.06, 0.10, 0.016, "plastic_black")      # 滑鼠
    # 桌下運算單元（通用機箱＋指示燈）
    ux = w / 2 - t - 0.16
    p.box(ux, yd + 0.05, 0.25, 0.20, 0.45, 0.46, "metal_dark")
    led = mat("status_" + "_".join("%d" % (c * 10) for c in lamp), lamp, emit=lamp)
    for k in range(3):
        p.box(ux, yd + 0.05 - 0.2265, 0.38 - k * 0.07, 0.10, 0.004, 0.02, led)
    # 艙號方點（背板色帶上）
    for k in range(index):
        p.box(-w / 2 + t + 0.12 + k * 0.07, yb - t / 2 - 0.014, h - 0.16, 0.04, 0.006, 0.04, "plastic_white")
    # 地墊
    p.box(0, -0.05, 0.004, w - 2 * t - 0.04, d - 0.2, 0.008, acc)
    # 狀態燈座：背板頂端立桿＋燈座＋發光球
    p.cyl(0, yb, (h + lamp_z - 0.08) / 2, 0.012, lamp_z - 0.08 - h, "metal_dark", seg=8)
    p.cyl(0, yb, h + 0.05, 0.05, 0.04, "metal_dark", seg=12)
    p.cyl(0, yb, lamp_z - 0.075, 0.045, 0.03, "metal_dark", seg=12)
    p.sphere(0, yb, lamp_z, 0.07, led, seg=12)
    p.finish()
    # 導航障礙：背板＋桌、兩側隔板
    c, s = math.cos(yaw), math.sin(yaw)

    def wpt(lx, ly):
        return (x + lx * c - ly * s, y + lx * s + ly * c)
    ox, oy = wpt(0, d / 2 - (t + dd) / 2)
    S.obstacles.append((ox, oy, yaw, w, t + dd))
    for sx in (-1, 1):
        ox, oy = wpt(sx * (w / 2 - t / 2), ys)
        S.obstacles.append((ox, oy, yaw, t, side_len))
    return p, wpt(0, yd - dd / 2 - 0.42), wpt(0, yb)


# ---------------------------------------------------------------- 多功能活動空間（015 起）
def tiered_seating(S, x, y, yaw=0.0, w=6.4, tiers=4, depth=0.9, rise=0.45, aisle=1.0, per_side=3,
                   name="TieredSeating"):
    """階梯座位（看台）：tiers 階木質平台，中央走道含半階踏步，每階兩側各 per_side 個坐墊。
    (x,y) 為整體中心；yaw=0 時觀眾面向 +Y（最低階在 +Y 側、最高階靠 -Y 側牆）。
    第 k 階（0 起算）的人坐在該階前緣、腳踩前一階（或地面），故坐下點高度 z = k*rise。
    導航障礙只含前緣後 0.3 m 起的範圍，使最低階坐下點貼近導航網格。
    回傳 (piece, seats)；seats = [(世界x, 世界y, z, 階序k), ...]，由低階到高階、每階由 -X 到 +X。"""
    p = Piece(S, name, x, y, yaw=yaw)
    D = tiers * depth
    wood, dark = "wood_light", "wood_dark"
    cols = ("fabric_teal", "fabric_orange", "fabric_grey")
    side_w = (w - aisle) / 2
    seats = []
    c, s = math.cos(yaw), math.sin(yaw)
    for k in range(tiers):
        y0, y1 = -D / 2, D / 2 - k * depth          # 第 k 階平台（由後牆延伸到前緣）
        z0, z1 = k * rise, (k + 1) * rise
        p.boxc(-w / 2, y0, z0, w / 2, y1, z1, wood)
        p.box(0, y1 + 0.006, (z0 + z1) / 2, w, 0.012, rise - 0.04, dark)            # 立板深色面
        p.box(0, y1 - 0.02, z1 + 0.003, w, 0.04, 0.006, "metal")                    # 踏面前緣止滑條
        # 中央走道半階踏步
        p.boxc(-aisle / 2 + 0.05, y1, z0, aisle / 2 - 0.05, y1 + 0.3, z0 + rise / 2, dark)
        for sx in (-1, 1):
            for i in range(per_side):
                lx = sx * (aisle / 2 + side_w * (i + 0.5) / per_side)
                ly = y1 - 0.28
                p.box(lx, ly, z1 + 0.03, min(0.6, side_w / per_side - 0.12), 0.46, 0.06, cols[(i + k) % 3])
                seats.append((lx, ly, z0, k))
    for sx in (-1, 1):                               # 兩側階梯形封板
        for k in range(tiers):
            p.boxc(sx * w / 2, -D / 2, k * rise, sx * (w / 2 + 0.02), D / 2 - k * depth, (k + 1) * rise, dark)
    p.finish(footprint=(w, D - 0.3, 0, -0.15))
    S.obstacles.append((x - (D / 2 + 0.15) * s, y + (D / 2 + 0.15) * c, yaw, aisle - 0.1, 0.3))   # 最低半階
    seats.sort(key=lambda t: (t[3], t[0]))
    return p, [(x + lx * c - ly * s, y + lx * s + ly * c, z, k) for (lx, ly, z, k) in seats]


def movable_partition(S, x, y, yaw=0.0, w=1.6, h=1.9, color="fabric_teal", name="Partition"):
    """附輪可移動隔間板：-Y 面為白板、+Y 面為吸音布面，兩支橫腳附腳輪。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.12 + (h - 0.12) / 2, w, 0.05, h - 0.12, "metal")
    p.box(0, -0.028, 0.12 + (h - 0.12) / 2, w - 0.08, 0.008, h - 0.2, "whiteboard")
    p.box(0, 0.028, 0.12 + (h - 0.12) / 2, w - 0.08, 0.008, h - 0.2, mat(color, rough=0.95))
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.15), 0, 0.10, 0.05, 0.5, 0.04, "metal_dark")
        for sy in (-1, 1):
            p.cyl(sx * (w / 2 - 0.15), sy * 0.22, 0.04, 0.04, 0.03, "plastic_black", seg=10, axis="X")
    p.finish(footprint=(w, 0.5))
    return p


def stage_platform(S, x, y, yaw=0.0, w=6.0, d=3.0, h=0.2, name="Stage"):
    """矮舞台平台（木質面＋深色側裙＋前緣警示條）。(x,y) 為中心，前緣在 -Y 側。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h / 2, w, d, h, "wood_dark")
    p.box(0, 0, h + 0.004, w - 0.04, d - 0.04, 0.008, mat("stage_top", (0.42, 0.30, 0.19), rough=0.6))
    p.box(0, -d / 2 + 0.05, h + 0.009, w - 0.04, 0.05, 0.003, mat("stage_edge", (0.92, 0.75, 0.15), rough=0.7))
    p.finish(footprint=(w, d))
    return p


def lectern(S, x, y, yaw=0.0, z=0.0, name="Lectern"):
    """講桌（講者站在 -Y 側、面向 +Y）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0.05, 0.5, 0.5, 0.3, 1.0, "wood_light")
    p.box(0, 0.212, 0.5, 0.42, 0.006, 0.7, "wood_dark")
    p.box(0, 0, 1.03, 0.6, 0.45, 0.03, "wood_dark")
    p.cyl(0.15, 0.1, 1.16, 0.008, 0.24, "metal_dark", seg=6)
    p.sphere(0.15, 0.1, 1.29, 0.025, "plastic_black", seg=8)
    p.finish(obstacle=False)
    return p


def stack_chair(S, x, y, yaw=0.0, color="chair_seat", name="StackChair"):
    """可堆疊活動椅（四腳，人坐向 +Y）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    for sx in (-1, 1):
        p.box(sx * 0.2, 0.18, 0.22, 0.025, 0.025, 0.44, "metal")
        p.box(sx * 0.2, -0.2, 0.42, 0.025, 0.025, 0.84, "metal")
    p.box(0, 0, 0.455, 0.44, 0.42, 0.04, color)
    p.box(0, -0.205, 0.72, 0.44, 0.03, 0.26, color)
    p.finish(obstacle=False)
    return p


def pa_speaker(S, x, y, yaw=0.0, z=0.0, name="Speaker"):
    """立架式擴聲喇叭（正面朝 -Y）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.cyl(0, 0, 0.6, 0.02, 1.2, "metal_dark", seg=8)
    for a in range(3):
        an = a * 2.094
        p.box(0.16 * math.cos(an), 0.16 * math.sin(an), 0.02, 0.34, 0.03, 0.03, "metal_dark", rz=an)
    p.box(0, 0, 1.47, 0.32, 0.28, 0.54, "plastic_black")
    p.cyl(0, -0.142, 1.38, 0.11, 0.01, "metal_dark", seg=16, axis="Y")
    p.cyl(0, -0.142, 1.62, 0.05, 0.01, "metal_dark", seg=12, axis="Y")
    p.finish(obstacle=False)
    return p


def lighting_truss(S, x, y, length, yaw=0.0, z=2.7, lamps=5, name="LightTruss"):
    """舞台燈桿：沿本地 X 的桿件＋吊桿＋數盞筒燈（朝本地 +Y 斜下方打光，燈口自發光）。"""
    p = Piece(S, name, x, y, 0, yaw=yaw, coll="PROPS")
    p.cyl(0, 0, z, 0.03, length, "metal_dark", seg=8, axis="X")
    for sx in (-1, 1):
        p.cyl(sx * (length / 2 - 0.2), 0, (z + S.H) / 2, 0.012, S.H - z, "metal_dark", seg=6)
    warm = mat("spot_warm", (1.0, 0.85, 0.6), emit=(1.0, 0.8, 0.5))
    for i in range(lamps):
        lx = -length / 2 + length * (i + 0.5) / lamps
        p.box(lx, 0, z - 0.06, 0.03, 0.03, 0.08, "metal_dark")
        p.cyl(lx, 0.05, z - 0.17, 0.07, 0.2, "plastic_black", seg=12, axis="Y")
        p.cyl(lx, 0.152, z - 0.17, 0.06, 0.006, warm, seg=12, axis="Y")
    p.finish(obstacle=False)
    return p


# ---------------------------------------------------------------- 實驗室（016 起）
def lab_bench(S, x, y, yaw=0.0, w=3.0, d=1.5, h=0.9, shelves=2, name="LabBench"):
    """中島式實驗工作台：雙面使用（±Y 兩側），深色耐蝕檯面＋白色底櫃（中段留膝位）＋中央試劑／儀器層架。
    層架板頂面高度：h+0.38、h+0.70（shelves=2），深 0.3，可放小型儀器與瓶罐。"""
    p = Piece(S, name, x, y, yaw=yaw)
    top = mat("lab_top", (0.13, 0.14, 0.16), rough=0.35)
    p.box(0, 0, h - 0.02, w, d, 0.04, top)
    for sx in (-1, 1):   # 兩端底櫃
        p.box(sx * (w / 2 - 0.3), 0, 0.06 + (h - 0.1) / 2, 0.56, d - 0.12, h - 0.1, "desk_white")
        for sy in (-1, 1):
            for k in range(3):
                zc = 0.2 + k * 0.24
                p.box(sx * (w / 2 - 0.3), sy * (d / 2 - 0.055), zc, 0.5, 0.01, 0.2, "cabinet")
                p.box(sx * (w / 2 - 0.3), sy * (d / 2 - 0.045), zc + 0.06, 0.16, 0.012, 0.015, "metal")
    p.box(0, 0, 0.06 + (h - 0.1) / 2, w - 1.2, 0.3, h - 0.1, "desk_white")   # 中央管線槽
    p.box(0, 0, 0.03, w - 0.1, d - 0.2, 0.06, "metal_dark")                  # 踢腳
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.05), 0, h + (0.32 * shelves + 0.08) / 2, 0.04, 0.3, 0.32 * shelves + 0.08, "metal")
    for k in range(shelves):
        p.box(0, 0, h + 0.37 + 0.32 * k, w - 0.06, 0.3, 0.02, "desk_white")
    for sx in (-0.5, 0.5):  # 檯面插座盒
        for sy in (-1, 1):
            p.box(sx * (w - 1.4), sy * 0.16, h + 0.05, 0.3, 0.02, 0.07, "plastic_white")
    p.finish(footprint=(w, d))
    return p


def _screen(p, cx, cy, cz, sx, sz, color=(0.1, 0.8, 0.5)):
    p.box(cx, cy, cz, sx, 0.004, sz, mat("inst_scr_%d%d%d" % tuple(int(c * 9) for c in color),
                                         tuple(c * 0.3 for c in color), emit=color))


def oscilloscope(S, x, y, yaw=0.0, z=0.9, name="Oscilloscope"):
    """桌上型示波器（正面朝本地 -Y）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.1, 0.34, 0.16, 0.2, "plastic_white")
    _screen(p, -0.05, -0.082, 0.11, 0.2, 0.13, (0.2, 0.9, 0.5))
    for k in range(3):
        p.cyl(0.115, -0.09, 0.05 + 0.05 * k, 0.014, 0.02, "metal_dark", seg=8, axis="Y")
    p.finish(obstacle=False)
    return p


def bench_psu(S, x, y, yaw=0.0, z=0.9, name="PowerSupply"):
    """桌上型直流電源供應器。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.075, 0.2, 0.26, 0.15, "metal")
    _screen(p, -0.02, -0.132, 0.105, 0.12, 0.045, (0.95, 0.3, 0.2))
    for sx, c in ((-0.05, "chair_red"), (0.0, "plastic_black"), (0.05, "chair_green")):
        p.cyl(sx, -0.14, 0.035, 0.012, 0.02, c, seg=8, axis="Y")
    p.finish(obstacle=False)
    return p


def soldering_station(S, x, y, yaw=0.0, z=0.9, name="SolderStation"):
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.05, 0.12, 0.15, 0.1, "panel_blue")
    _screen(p, 0, -0.077, 0.065, 0.07, 0.03, (0.95, 0.6, 0.1))
    p.cyl(0.14, 0, 0.01, 0.045, 0.02, "metal_dark", seg=12)
    p.cyl(0.14, 0, 0.07, 0.012, 0.12, "metal", seg=6)
    p.box(-0.02, -0.22, 0.004, 0.22, 0.14, 0.008, mat("pcb_green", (0.05, 0.35, 0.15), rough=0.4))
    p.finish(obstacle=False)
    return p


def microscope(S, x, y, yaw=0.0, z=0.9, name="Microscope"):
    """立體顯微鏡（目鏡朝本地 -Y 側使用者）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.015, 0.2, 0.26, 0.03, "plastic_white")
    p.box(0, 0.09, 0.17, 0.05, 0.05, 0.3, "plastic_white")
    p.box(0, 0.02, 0.3, 0.09, 0.16, 0.08, "plastic_white")
    p.cyl(0, -0.02, 0.21, 0.03, 0.1, "metal_dark", seg=10)
    for sx in (-1, 1):
        p.cyl(sx * 0.03, -0.07, 0.36, 0.015, 0.08, "plastic_black", seg=8)
    p.cyl(0, -0.02, 0.035, 0.05, 0.008, "metal", seg=12)
    p.finish(obstacle=False)
    return p


def bottles(S, x, y, yaw=0.0, z=0.9, n=5, gap=0.11, name="Bottles"):
    """一排試劑瓶／量杯（沿本地 X 排列）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    cols = [mat("bottle_amber", (0.55, 0.28, 0.05), rough=0.2, alpha=0.85), mat("bottle_blue", (0.2, 0.45, 0.8), rough=0.2, alpha=0.8),
            mat("bottle_white", (0.92, 0.92, 0.9), rough=0.3), mat("bottle_clear", (0.75, 0.9, 0.95), rough=0.05, alpha=0.45)]
    for i in range(n):
        cx = (i - (n - 1) / 2) * gap
        hh = 0.14 + 0.05 * ((i * 7) % 3)
        p.cyl(cx, 0, hh / 2, 0.04, hh, cols[(i * 3) % 4], seg=10)
        p.cyl(cx, 0, hh + 0.015, 0.018, 0.03, "plastic_black" if i % 2 else "plastic_white", seg=8)
    p.finish(obstacle=False)
    return p


def parts_bins(S, x, y, yaw=0.0, z=0.9, n=5, name="PartsBins"):
    """零件盒一排（開口朝本地 -Y）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    cols = ["panel_blue", "chair_red", "fabric_orange", "chair_green"]
    for i in range(n):
        p.box((i - (n - 1) / 2) * 0.17, 0, 0.06, 0.15, 0.22, 0.12, cols[i % 4])
        p.box((i - (n - 1) / 2) * 0.17, -0.1, 0.085, 0.12, 0.03, 0.07, "plastic_black")
    p.finish(obstacle=False)
    return p


def desktop_robot_arm(S, x, y, yaw=0.0, z=0.9, name="DesktopArm"):
    """桌上型小型機械手臂（通用造型，原型測試用）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    body = mat("arm_orange", (0.92, 0.42, 0.08), rough=0.4)
    p.cyl(0, 0, 0.03, 0.09, 0.06, "metal_dark", seg=16)
    p.cyl(0, 0, 0.1, 0.06, 0.08, body, seg=12)
    p.box(0, 0, 0.3, 0.07, 0.07, 0.34, body)
    p.cyl(0, 0, 0.47, 0.05, 0.1, "metal_dark", seg=10, axis="X")
    p.box(0, -0.15, 0.47, 0.06, 0.3, 0.06, body)
    p.cyl(0, -0.3, 0.47, 0.04, 0.08, "metal_dark", seg=10, axis="X")
    p.box(0, -0.3, 0.38, 0.04, 0.04, 0.14, "metal")
    for sx in (-1, 1):
        p.box(sx * 0.025, -0.3, 0.28, 0.012, 0.03, 0.07, "metal_dark")
    p.finish(obstacle=False)
    return p


def printer3d(S, x, y, yaw=0.0, z=0.74, name="Printer3D"):
    """桌上型 3D 列印機（方框式，正面朝本地 -Y）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    s, hh = 0.44, 0.5
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (s / 2 - 0.015), sy * (s / 2 - 0.015), hh / 2, 0.03, 0.03, hh, "metal_dark")
    p.box(0, 0, 0.03, s, s, 0.06, "metal_dark")
    p.box(0, 0, hh - 0.015, s, s, 0.03, "metal_dark")
    p.box(0, 0, 0.13, s - 0.1, s - 0.1, 0.012, "metal")
    p.box(0, 0, 0.17, 0.1, 0.1, 0.07, mat("print_part", (0.95, 0.55, 0.1), rough=0.6))
    p.box(0, 0, 0.36, s - 0.06, 0.03, 0.03, "metal")
    p.box(0.03, -0.02, 0.33, 0.06, 0.06, 0.07, "panel_blue")
    _screen(p, 0.1, -s / 2 - 0.003, 0.03, 0.12, 0.04, (0.3, 0.7, 1.0))
    p.finish(obstacle=False)
    return p


def instrument_rack(S, x, y, yaw=0.0, w=1.2, d=0.5, h=2.0, seed=0, name="InstrumentRack"):
    """儀器架：開放式層架，上有各式量測儀器（發光面板），正面朝本地 -Y。"""
    p = Piece(S, name, x, y, yaw=yaw)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (w / 2 - 0.02), sy * (d / 2 - 0.02), h / 2, 0.04, 0.04, h, "metal_dark")
    levels = (0.12, 0.6, 1.08, 1.56)
    for zc in levels + (h - 0.02,):
        p.box(0, 0, zc, w, d, 0.03, "metal")
    cols = [(0.2, 0.9, 0.5), (0.3, 0.7, 1.0), (0.95, 0.6, 0.1), (0.95, 0.3, 0.2)]
    bodies = ["plastic_white", "metal", "desk_leg", "cabinet"]
    for li, zc in enumerate(levels):
        k = (li + seed) % 3
        if k == 0:      # 兩台並排
            for j, sx in enumerate((-0.28, 0.28)):
                p.box(sx, 0, zc + 0.015 + 0.15, 0.48, d - 0.1, 0.3, bodies[(li + j + seed) % 4])
                _screen(p, sx - 0.08, -d / 2 + 0.048, zc + 0.19, 0.24, 0.16, cols[(li + j + seed) % 4])
                for q in range(3):
                    p.cyl(sx + 0.15, -d / 2 + 0.04, zc + 0.09 + 0.08 * q, 0.016, 0.02, "plastic_black", seg=8, axis="Y")
        elif k == 1:    # 一台寬型＋堆疊
            p.box(0, 0, zc + 0.015 + 0.09, w - 0.2, d - 0.1, 0.18, bodies[(li + seed) % 4])
            _screen(p, -0.25, -d / 2 + 0.048, zc + 0.11, 0.3, 0.09, cols[(li + seed) % 4])
            p.box(0.1, 0, zc + 0.015 + 0.18 + 0.07, w - 0.5, d - 0.14, 0.14, bodies[(li + seed + 2) % 4])
            _screen(p, 0.1, -d / 2 + 0.068, zc + 0.27, 0.3, 0.06, cols[(li + seed + 1) % 4])
        else:           # 收納箱
            for j, sx in enumerate((-0.38, 0.0, 0.38)):
                p.box(sx, 0, zc + 0.015 + 0.12, 0.33, d - 0.12, 0.24, ("panel_blue", "fabric_grey", "fabric_teal")[(j + seed) % 3])
                p.box(sx, -d / 2 + 0.055, zc + 0.19, 0.14, 0.012, 0.03, "plastic_white")
    p.finish(footprint=(w, d))
    return p


def fume_hood(S, x, y, yaw=0.0, w=1.5, d=0.8, h=2.3, name="FumeHood"):
    """排氣櫃／通風櫥（正面朝本地 -Y，背靠牆）：底櫃＋操作腔（半開玻璃拉門、內照明）＋頂部排風管至天花板。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.45, w, d, 0.9, "desk_white")
    p.box(0, -d / 2 - 0.005, 0.47, 0.01, 0.01, 0.8, "metal_dark")
    for sx in (-1, 1):
        p.box(sx * 0.08, -d / 2 - 0.012, 0.6, 0.02, 0.02, 0.16, "metal")
        p.box(sx * (w / 2 - 0.04), 0, 1.3, 0.08, d, 0.8, "desk_white")
    p.box(0, 0, 0.92, w, d, 0.04, mat("lab_top", (0.13, 0.14, 0.16), rough=0.35))
    p.box(0, d / 2 - 0.02, 1.3, w, 0.04, 0.8, "cabinet")
    p.box(0, 0, 2.0, w, d, h - 1.7, "desk_white")
    p.box(0, -d / 2 - 0.004, 2.0, w - 0.3, 0.008, 0.12, "panel_blue")
    p.box(0, 0, 1.69, w - 0.2, d - 0.2, 0.01, mat("light_emit", (1, 0.97, 0.9), emit=(1, 0.95, 0.85)))
    p.box(0, -d / 2 + 0.03, 1.5, w - 0.16, 0.012, 0.4, mat("glass", (0.6, 0.8, 0.9), rough=0.05, alpha=0.25))
    p.box(0, -d / 2 + 0.03, 1.29, w - 0.14, 0.03, 0.03, "metal")
    p.cyl(0, 0.05, (h + S.H) / 2, 0.15, S.H - h, "metal", seg=14)
    p.finish(footprint=(w, d))
    return p


def eyewash_station(S, x, y, yaw=0.0, name="Eyewash"):
    """落地立管式緊急洗眼器＋綠色標示牌（正面朝本地 -Y，(x,y) 為牆面）。"""
    p = Piece(S, name, x, y, 0, yaw=yaw, coll="PROPS")
    green = mat("safety_green", (0.05, 0.55, 0.25), rough=0.5)
    p.box(0, -0.01, 1.75, 0.34, 0.02, 0.34, green)
    p.box(0, -0.022, 1.75, 0.2, 0.004, 0.06, "plastic_white")
    p.box(0, -0.022, 1.75, 0.06, 0.004, 0.2, "plastic_white")
    p.cyl(0, -0.03, 0.96, 0.02, 1.92, mat("safety_yellow", (0.92, 0.72, 0.08), rough=0.5), seg=8)   # 落地立管（同時支撐標示牌）
    p.cyl(0, -0.18, 1.02, 0.14, 0.07, green, seg=16)
    p.box(0, -0.1, 1.0, 0.03, 0.14, 0.03, "metal")
    for sx in (-1, 1):
        p.cyl(sx * 0.05, -0.18, 1.08, 0.015, 0.05, "plastic_white", seg=8)
    p.finish(obstacle=False)
    return p


def fire_extinguisher(S, x, y, name="Extinguisher"):
    p = Piece(S, name, x, y, coll="PROPS")
    p.cyl(0, 0, 0.27, 0.075, 0.5, "chair_red", seg=12)
    p.cyl(0, 0, 0.55, 0.03, 0.08, "metal_dark", seg=8)
    p.box(0.04, 0, 0.6, 0.12, 0.03, 0.03, "plastic_black")
    p.finish(obstacle=False)
    return p


def gas_cylinders(S, x, y, yaw=0.0, n=2, name="GasCylinders"):
    """氣體鋼瓶組（靠牆固定架，背面在本地 +Y）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    cols = [mat("cyl_grey", (0.5, 0.52, 0.55), rough=0.35, metal=0.6), mat("cyl_blue", (0.15, 0.3, 0.6), rough=0.35, metal=0.4)]
    for i in range(n):
        cx = (i - (n - 1) / 2) * 0.3
        p.cyl(cx, 0, 0.65, 0.115, 1.3, cols[i % 2], seg=14)
        p.sphere(cx, 0, 1.3, 0.115, cols[i % 2], seg=10)
        p.cyl(cx, 0, 1.45, 0.035, 0.12, "metal", seg=8)
    p.box(0, 0.1, 0.95, n * 0.3 + 0.1, 0.03, 0.05, "metal_dark")
    p.box(0, -0.125, 0.95, n * 0.3 + 0.06, 0.01, 0.03, "metal")
    p.box(0, 0, 0.02, n * 0.3 + 0.1, 0.3, 0.04, "metal_dark")
    p.finish(footprint=(n * 0.3 + 0.1, 0.3))
    return p


def coat_rail(S, x, y, yaw=0.0, n=3, stand=True, name="CoatRail"):
    """靠牆衣架與實驗衣（正面朝本地 -Y，(x,y) 為牆面）。stand=True 時附落地立柱。"""
    p = Piece(S, name, x, y, 0, yaw=yaw, coll="PROPS")
    w = 0.35 * n + 0.1
    p.box(0, -0.015, 1.75, w, 0.03, 0.08, "wood_light")
    if stand:
        for sx in (-1, 1):
            p.box(sx * (w / 2 - 0.02), -0.02, 0.87, 0.04, 0.04, 1.74, "metal_dark")
            p.box(sx * (w / 2 - 0.02), -0.12, 0.015, 0.04, 0.3, 0.03, "metal_dark")
    for i in range(n):
        cx = (i - (n - 1) / 2) * 0.35
        p.cyl(cx, -0.06, 1.75, 0.012, 0.08, "metal", seg=6, axis="Y")
        p.box(cx, -0.09, 1.25, 0.3, 0.08, 0.95, "plastic_white")
    p.finish(obstacle=False)
    return p


# ---------------------------------------------------------------- 電子組裝產線／SMT（017 起）
MACHINE_WHITE = (0.80, 0.82, 0.84)
SAFETY_YELLOW = (0.92, 0.72, 0.08)
ESD_MAT = (0.12, 0.42, 0.46)
PCB_GREEN = (0.05, 0.36, 0.16)
CONVEYOR_H = 0.95          # 產線輸送高度（板面）


def _signal_tower(p, cx, cy, z0, lit="green"):
    """機台三色警示燈（紅／黃／綠由上而下），lit 指定目前亮的那一層。"""
    p.cyl(cx, cy, z0 + 0.09, 0.012, 0.18, "metal", seg=6)
    cols = (("red", (0.9, 0.12, 0.1)), ("yellow", (0.95, 0.75, 0.1)), ("green", (0.15, 0.85, 0.3)))
    for k, (nm, c) in enumerate(cols):
        on = nm == lit
        m = mat("tower_%s_%s" % (nm, "on" if on else "off"), c if on else tuple(v * 0.45 for v in c),
                rough=0.3, emit=c if on else None)
        p.cyl(cx, cy, z0 + 0.18 + 0.035 + 0.07 * (2 - k), 0.035, 0.068, m, seg=10)
    p.cyl(cx, cy, z0 + 0.18 + 0.215, 0.037, 0.012, "metal_dark", seg=10)


def _hmi(p, cx, cy, cz, color=(0.2, 0.7, 0.95), w=0.36, h=0.27):
    """機台操作螢幕（朝本地 -Y）＋支臂＋下方鍵盤托盤。"""
    p.box(cx, cy + 0.06, cz, 0.05, 0.12, 0.05, "metal_dark")
    p.box(cx, cy, cz, w, 0.035, h, "plastic_black")
    _screen(p, cx, cy - 0.02, cz, w - 0.04, h - 0.04, color)
    p.box(cx, cy - 0.02, cz - h / 2 - 0.1, w, 0.16, 0.02, "metal_dark")


def _passthrough(p, w, d, z=CONVEYOR_H):
    """機台兩側的過板開口＋伸出的短軌。"""
    for sx in (-1, 1):
        p.box(sx * (w / 2 + 0.003), 0, z + 0.06, 0.006, 0.52, 0.2, "plastic_black")
        for sy in (-1, 1):
            p.box(sx * (w / 2 + 0.04), sy * 0.2, z, 0.08, 0.03, 0.05, "metal")


def smt_machine(S, x, y, yaw=0.0, w=1.3, d=1.4, h=1.55, kind="pnp", lit="green", name="SMTMachine"):
    """通用 SMT 機台（無品牌）：底座機櫃＋上罩（深色觀察窗）＋操作螢幕＋急停鈕＋三色警示燈。
    操作面朝本地 -Y，板流沿本地 X、板面高 0.95 m。
    kind：printer 錫膏印刷機、spi 錫膏檢查、pnp 貼片機（前方含供料器排與料捲）、aoi 光學檢查。"""
    accent = {"printer": (0.88, 0.45, 0.15), "spi": (0.10, 0.50, 0.52),
              "pnp": (0.10, 0.35, 0.60), "aoi": (0.22, 0.52, 0.32)}[kind]
    body = mat("machine_white", MACHINE_WHITE, rough=0.4)
    win = mat("machine_window", (0.04, 0.07, 0.10), rough=0.08)
    acc = mat("machine_accent_" + kind, accent, rough=0.4)
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.04, w - 0.06, d - 0.06, 0.08, "metal_dark")
    p.box(0, 0, 0.47, w, d, 0.78, body)
    p.box(0, 0, 0.875, w + 0.01, d + 0.01, 0.05, acc)
    hh = h - 0.9
    p.box(0, 0.04, 0.9 + hh / 2, w, d - 0.08, hh, body)
    p.box(0, -d / 2 + 0.035, 0.9 + hh / 2, w - 0.12, 0.012, hh - 0.14, win)             # 前觀察窗
    p.box(0, -d / 2 + 0.028, 0.9 + hh - 0.035, w - 0.5, 0.02, 0.025, "metal")            # 掀蓋把手
    p.box(0, 0, h + 0.015, w - 0.1, d - 0.2, 0.03, "cabinet")
    for sx in (-1, 1):                                                                    # 底座檢修門縫
        p.box(sx * w / 4, -d / 2 - 0.003, 0.45, w / 2 - 0.06, 0.006, 0.62, "cabinet")
        p.box(sx * 0.05, -d / 2 - 0.012, 0.55, 0.02, 0.02, 0.14, "metal_dark")
    _passthrough(p, w, d)
    front = -d / 2
    if kind == "pnp":       # 供料器排（前側）＋料捲
        fw = w - 0.3
        p.box(0, front - 0.13, 0.8, fw, 0.26, 0.2, "metal_dark")
        n = int(fw / 0.11)
        for i in range(n):
            fx = -fw / 2 + (i + 0.5) * fw / n
            p.box(fx, front - 0.14, 0.915, 0.035, 0.24, 0.03, "metal" if i % 2 else "cabinet")
            p.cyl(fx, front - 0.2, 0.6, 0.085, 0.03, ("plastic_white", "panel_blue", "plastic_black")[i % 3], seg=10, axis="X")
        _hmi(p, w / 2 - 0.2, front - 0.02, 1.38, (0.2, 0.7, 0.95), w=0.32, h=0.22)
        fp = (w, d + 0.3, 0, -0.15)
    else:
        scr = {"printer": (0.95, 0.6, 0.15), "spi": (0.2, 0.85, 0.75), "aoi": (0.3, 0.9, 0.4)}[kind]
        big = kind in ("spi", "aoi")
        _hmi(p, w / 2 - 0.26, front - 0.06, 1.3, scr, w=0.44 if big else 0.36, h=0.3 if big else 0.26)
        if kind == "printer":   # 鋼板抽換口
            p.box(-0.12, front - 0.002, 1.0, w - 0.75, 0.01, 0.05, "plastic_black")
        fp = (w, d)
    p.cyl(-w / 2 + 0.13, front - 0.012, 0.8, 0.035, 0.03, mat("estop_red", (0.85, 0.08, 0.06), rough=0.4), seg=10, axis="Y")
    p.box(-w / 2 + 0.13, front - 0.002, 0.8, 0.11, 0.006, 0.11, mat("safety_yellow", SAFETY_YELLOW))
    _signal_tower(p, -w / 2 + 0.16, d / 2 - 0.2, h + 0.03, lit)
    p.finish(footprint=fp)
    return p


def reflow_oven(S, x, y, yaw=0.0, w=4.2, d=1.4, h=1.5, zones=8, lit="green", name="ReflowOven"):
    """迴焊爐（長型多溫區）：底座＋分段上罩（每溫區小觀察窗）＋操作螢幕＋兩支排風管至天花板＋警示燈。
    操作面朝本地 -Y，板流沿本地 X。"""
    body = mat("machine_white", MACHINE_WHITE, rough=0.4)
    win = mat("machine_window", (0.04, 0.07, 0.10), rough=0.08)
    hot = mat("machine_accent_reflow", (0.75, 0.22, 0.14), rough=0.4)
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.04, w - 0.08, d - 0.06, 0.08, "metal_dark")
    p.box(0, 0, 0.47, w, d, 0.78, body)
    p.box(0, 0, 0.875, w + 0.01, d + 0.01, 0.05, hot)
    hh = h - 0.9
    p.box(0, 0.03, 0.9 + hh / 2, w - 0.1, d - 0.1, hh, body)
    zw = (w - 0.9) / zones
    for i in range(zones):
        zx = -w / 2 + 0.75 + (i + 0.5) * zw
        p.box(zx, -d / 2 + 0.075, 0.9 + hh * 0.55, zw - 0.1, 0.012, hh * 0.42, win)
        p.box(zx, -d / 2 + 0.072, 0.9 + hh * 0.18, zw - 0.2, 0.012, 0.03, "metal")
        if i:
            p.box(zx - zw / 2, 0.03, 0.9 + hh / 2, 0.012, d - 0.09, hh + 0.004, "cabinet")
    for i in range(6):                                                                    # 底座檢修門
        p.box(-w / 2 + (i + 0.5) * w / 6, -d / 2 - 0.003, 0.45, w / 6 - 0.05, 0.006, 0.62, "cabinet")
    _hmi(p, -w / 2 + 0.36, -d / 2 - 0.03, 1.3, (0.95, 0.45, 0.2), w=0.44, h=0.3)
    _passthrough(p, w, d)
    for sx in (-0.28, 0.28):                                                              # 排風管
        p.box(sx * w, 0.1, h + 0.06, 0.36, 0.36, 0.12, "metal_dark")
        p.cyl(sx * w, 0.1, (h + 0.12 + S.H) / 2, 0.13, S.H - h - 0.12, mat("duct", (0.70, 0.72, 0.74), rough=0.3, metal=0.6), seg=14)
    p.cyl(w / 2 - 0.14, -d / 2 - 0.012, 0.8, 0.035, 0.03, mat("estop_red", (0.85, 0.08, 0.06), rough=0.4), seg=10, axis="Y")
    p.box(w / 2 - 0.14, -d / 2 - 0.002, 0.8, 0.11, 0.006, 0.11, mat("safety_yellow", SAFETY_YELLOW))
    _signal_tower(p, -w / 2 + 0.2, d / 2 - 0.25, h + 0.0, lit)
    p.finish(footprint=(w, d))
    return p


def pcb_board(p, cx, cy, cz, sx=0.25, sy=0.2, populated=True):
    """在 Piece 上加一片電路板（populated=True 時附幾顆零件）。"""
    p.box(cx, cy, cz + 0.004, sx, sy, 0.008, mat("pcb_green", PCB_GREEN, rough=0.35))
    if populated:
        p.box(cx - sx * 0.18, cy + sy * 0.1, cz + 0.014, sx * 0.24, sy * 0.3, 0.012, "plastic_black")
        p.box(cx + sx * 0.22, cy - sy * 0.15, cz + 0.012, sx * 0.16, sy * 0.2, 0.008, "metal")
        p.box(cx + sx * 0.2, cy + sy * 0.25, cz + 0.016, sx * 0.3, sy * 0.14, 0.016, "plastic_white")


def conveyor(S, x, y, length, yaw=0.0, h=CONVEYOR_H, pcb=True, populated=True, name="Conveyor"):
    """邊軌式接駁輸送段（沿本地 X）：雙側鋁軌＋皮帶＋支腳，可放一片電路板。"""
    p = Piece(S, name, x, y, yaw=yaw)
    for sy in (-1, 1):
        p.box(0, sy * 0.2, h - 0.01, length, 0.035, 0.07, "metal")
        p.box(0, sy * 0.17, h - 0.004, length - 0.02, 0.02, 0.008, "plastic_black")
    for sx in (-1, 1):
        lx = sx * max(0.0, length / 2 - 0.08)
        for sy in (-1, 1):
            p.box(lx, sy * 0.2, (h - 0.05) / 2, 0.04, 0.04, h - 0.05, "metal_dark")
        p.box(lx, 0, 0.25, 0.04, 0.4, 0.04, "metal_dark")
        if length < 0.3:
            break
    p.box(0, 0, h - 0.2, max(0.12, length - 0.2), 0.3, 0.12, "cabinet")
    if pcb:
        pcb_board(p, 0, 0, h, min(0.25, length - 0.06), 0.34, populated)
    p.finish(footprint=(length, 0.5))
    return p


def pcb_magazine_loader(S, x, y, yaw=0.0, w=1.0, d=1.2, h=1.5, lit="green", name="PCBLoader"):
    """收／送板機（料匣升降式）：封閉機櫃＋透明門內的料匣（層疊電路板）＋操作面板＋警示燈。板流沿本地 X。"""
    body = mat("machine_white", MACHINE_WHITE, rough=0.4)
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.04, w - 0.06, d - 0.06, 0.08, "metal_dark")
    p.box(0, 0, 0.33, w, d, 0.5, body)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (w / 2 - 0.03), sy * (d / 2 - 0.03), (h + 0.58) / 2, 0.06, 0.06, h - 0.58, body)
    p.box(0, 0, h - 0.04, w, d, 0.08, body)
    p.box(0, d / 2 - 0.02, (h + 0.58) / 2, w - 0.12, 0.02, h - 0.66, body)
    p.box(0, -d / 2 + 0.02, (h + 0.5) / 2, w - 0.12, 0.01, h - 0.66, mat("glass", (0.6, 0.8, 0.9), rough=0.05, alpha=0.25))
    mg = mat("magazine_blue", (0.08, 0.16, 0.36), rough=0.5)
    for sy in (-0.25, 0.25):                                                              # 兩組料匣
        for sx in (-1, 1):
            p.box(sx * 0.19, sy, 0.98, 0.02, 0.4, 0.72, mg)
        p.box(0, sy, 0.63, 0.4, 0.4, 0.02, mg)
        p.box(0, sy, 1.33, 0.4, 0.4, 0.02, mg)
        for k in range(9):
            p.box(0, sy, 0.7 + 0.07 * k, 0.34, 0.36, 0.008, mat("pcb_green", PCB_GREEN, rough=0.35))
    _passthrough(p, w, d)
    p.box(w / 2 - 0.2, -d / 2 - 0.012, 0.44, 0.24, 0.02, 0.18, "plastic_black")
    _screen(p, w / 2 - 0.2, -d / 2 - 0.024, 0.44, 0.2, 0.13, (0.2, 0.7, 0.95))
    _signal_tower(p, -w / 2 + 0.14, d / 2 - 0.16, h, lit)
    p.finish(footprint=(w, d))
    return p


def esd_workbench(S, x, y, yaw=0.0, w=1.5, d=0.75, h=0.76, seed=0, name="ESDBench"):
    """防靜電作業台：白色桌面＋防靜電桌墊＋抽屜櫃＋後立柱層板（零件盒）＋燈條＋放大鏡燈＋治具上的電路板。
    使用者在本地 -Y 側、面向 +Y。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h - 0.015, w, d, 0.03, "desk_white")
    p.box(0, -0.06, h + 0.003, w - 0.3, d - 0.3, 0.006, mat("esd_mat", ESD_MAT, rough=0.8))
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.03), -d / 2 + 0.04, (h - 0.03) / 2, 0.04, 0.04, h - 0.03, "metal")
        p.box(sx * (w / 2 - 0.03), d / 2 - 0.03, 0.9, 0.04, 0.04, 1.8, "metal")
        p.box(sx * (w / 2 - 0.03), 0, 0.08, 0.04, d - 0.04, 0.04, "metal")
    p.box(w / 2 - 0.28, 0.05, h - 0.03 - 0.22, 0.42, d - 0.2, 0.44, "cabinet")              # 抽屜櫃
    for k in range(3):
        p.box(w / 2 - 0.28, -d / 2 + 0.145, h - 0.11 - 0.14 * k, 0.2, 0.012, 0.02, "metal_dark")
    p.box(0, d / 2 - 0.15, 1.3, w, 0.28, 0.025, "desk_white")                              # 層板
    p.box(0, d / 2 - 0.02, 1.02, w - 0.08, 0.012, 0.5, mat("pegboard", (0.80, 0.82, 0.80), rough=0.8))
    cols = ("panel_blue", "chair_red", mat("safety_yellow", SAFETY_YELLOW), "chair_green")
    nb = 6
    for i in range(nb):
        bx = -w / 2 + 0.14 + i * (w - 0.28) / (nb - 1)
        p.box(bx, d / 2 - 0.16, 1.3125 + 0.055, 0.17, 0.22, 0.11, cols[(i + seed) % 4])
        p.box(bx, d / 2 - 0.275, 1.3125 + 0.03, 0.13, 0.012, 0.04, "plastic_black")
    p.box(0, d / 2 - 0.2, 1.79, w, 0.36, 0.025, "metal")                                   # 頂燈罩
    p.box(0, d / 2 - 0.2, 1.775, w - 0.2, 0.2, 0.008, mat("light_emit", (1, 0.97, 0.9), emit=(1, 0.95, 0.85)))
    # 放大鏡燈
    lx = -w / 2 + 0.2
    p.cyl(lx, 0.2, h + 0.01, 0.05, 0.02, "metal_dark", seg=10)
    p.box(lx, 0.12, h + 0.2, 0.02, 0.2, 0.02, "metal_dark", rz=0)
    p.cyl(lx, 0.2, h + 0.2, 0.012, 0.38, "metal_dark", seg=6)
    p.box(lx + 0.06, 0.05, h + 0.38, 0.02, 0.32, 0.02, "metal_dark", rz=R(-22))
    p.cyl(lx + 0.12, -0.1, h + 0.37, 0.085, 0.025, "plastic_white", seg=14)
    p.cyl(lx + 0.12, -0.1, h + 0.357, 0.06, 0.004, mat("glass", (0.6, 0.8, 0.9), rough=0.05, alpha=0.25), seg=14)
    # 治具＋電路板、成品盤
    p.box(-0.02, -0.08, h + 0.02, 0.32, 0.26, 0.028, "metal_dark")
    pcb_board(p, -0.02, -0.08, h + 0.034, 0.26, 0.2)
    tote = mat("esd_tote", (0.07, 0.08, 0.10), rough=0.6)
    p.box(0.3, 0.12, h + 0.04, 0.3, 0.22, 0.07, tote)
    for k in range(3):
        p.box(0.22 + 0.08 * k, 0.12, h + 0.075, 0.008, 0.18, 0.11, mat("pcb_green", PCB_GREEN, rough=0.35))
    p.finish(footprint=(w, d))
    return p


def reel_rack(S, x, y, yaw=0.0, w=1.2, d=0.5, h=2.0, seed=0, name="ReelRack"):
    """料捲儲存架：開放層架，每層直立排放 SMD 料捲（正面朝本地 -Y）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (w / 2 - 0.02), sy * (d / 2 - 0.02), h / 2, 0.04, 0.04, h, "metal_dark")
    levels = (0.15, 0.55, 0.95, 1.35, 1.72)
    cols = ("plastic_white", "panel_blue", "plastic_black", "plastic_white", "cabinet")
    for li, zc in enumerate(levels):
        p.box(0, 0, zc, w, d, 0.025, "metal")
        p.box(0, -d / 2 + 0.01, zc + 0.04, w - 0.08, 0.012, 0.06, "metal")
        n = 11
        for i in range(n):
            if (i * 7 + li * 3 + seed) % 9 == 0:
                continue                                                                  # 留幾個空位
            rx = -w / 2 + 0.1 + i * (w - 0.2) / (n - 1)
            p.cyl(rx, -0.02, zc + 0.0125 + 0.15, 0.15, 0.035, cols[(i + li + seed) % 5], seg=12, axis="X")
    p.box(0, 0, h - 0.01, w, d, 0.02, "metal")
    p.finish(footprint=(w, d))
    return p


def tote_shelf(S, x, y, yaw=0.0, w=1.2, d=0.5, h=1.8, name="ToteShelf"):
    """成品／半成品周轉箱層架（防靜電黑色周轉箱，部分露出電路板；正面朝本地 -Y）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    tote = mat("esd_tote", (0.07, 0.08, 0.10), rough=0.6)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (w / 2 - 0.02), sy * (d / 2 - 0.02), h / 2, 0.04, 0.04, h, "metal")
    for li, zc in enumerate((0.15, 0.6, 1.05, 1.5)):
        p.box(0, 0, zc, w, d, 0.025, "metal")
        for j, sx in enumerate((-0.36, 0.0, 0.36)):
            if (li + j) % 5 == 4:
                continue
            p.box(sx * w / 1.2, 0, zc + 0.0125 + 0.13, 0.32, d - 0.08, 0.26, tote)
            p.box(sx * w / 1.2, -d / 2 + 0.035, zc + 0.2, 0.12, 0.008, 0.06, mat("safety_yellow", SAFETY_YELLOW))
    p.finish(footprint=(w, d))
    return p


def feeder_cart(S, x, y, yaw=0.0, w=0.75, d=0.5, name="FeederCart"):
    """供料器台車：附輪框架＋兩層斜置供料器＋料捲＋推把（把手在本地 +X 端）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.cyl(sx * (w / 2 - 0.06), sy * (d / 2 - 0.06), 0.04, 0.04, 0.03, "plastic_black", seg=8, axis="Y")
            p.box(sx * (w / 2 - 0.03), sy * (d / 2 - 0.03), 0.52, 0.03, 0.03, 0.9, "metal")
    p.box(0, 0, 0.1, w, d, 0.03, "metal")
    for zc in (0.45, 0.85):
        p.box(0, 0, zc, w - 0.04, d - 0.04, 0.03, "metal_dark")
        n = 6
        for i in range(n):
            fx = -w / 2 + 0.1 + i * (w - 0.2) / (n - 1)
            p.box(fx, 0, zc + 0.07, 0.035, d - 0.1, 0.1, "cabinet" if i % 2 else "metal")
            p.cyl(fx, -d / 2 + 0.12, zc + 0.16, 0.075, 0.028, ("plastic_white", "panel_blue")[i % 2], seg=10, axis="X")
    p.box(w / 2 + 0.04, 0, 0.97, 0.03, d - 0.06, 0.03, "metal_dark")
    p.finish(footprint=(w, d))
    return p


def esd_tester(S, x, y, yaw=0.0, name="ESDTester"):
    """入口防靜電測試站：腳踏板＋立柱＋測試面板（螢幕與通過燈）；正面朝本地 -Y，(x,y) 為立柱位置。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, -0.38, 0.015, 0.5, 0.5, 0.03, "metal")
    p.box(0, -0.38, 0.032, 0.42, 0.42, 0.006, mat("esd_mat", ESD_MAT, rough=0.8))
    p.box(0, 0, 0.6, 0.08, 0.08, 1.2, "metal_dark")
    p.box(0, -0.03, 1.3, 0.3, 0.1, 0.4, "plastic_white")
    _screen(p, 0, -0.082, 1.36, 0.2, 0.12, (0.2, 0.85, 0.75))
    p.cyl(-0.07, -0.085, 1.18, 0.025, 0.02, mat("status_ok", (0.2, 0.9, 0.3), emit=(0.2, 0.9, 0.3)), seg=10, axis="Y")
    p.cyl(0.07, -0.085, 1.18, 0.03, 0.02, "metal", seg=10, axis="Y")
    p.finish(footprint=(0.3, 0.2))
    return p


def hanging_display(S, x, y, yaw=0.0, w=1.8, h=0.8, z=2.05, rows=4, name="AndonBoard"):
    """天花板吊掛的產線看板（Andon）：螢幕面朝本地 -Y，以發光色塊表示各站狀態與產量條（無文字）。"""
    p = Piece(S, name, x, y, yaw=yaw, coll="PROPS")
    for sx in (-1, 1):
        p.cyl(sx * (w / 2 - 0.2), 0, (z + h + S.H) / 2, 0.012, S.H - z - h, "metal_dark", seg=6)
    p.box(0, 0, z + h / 2, w, 0.07, h, "plastic_black")
    p.box(0, -0.037, z + h / 2, w - 0.06, 0.004, h - 0.06, mat("andon_bg", (0.02, 0.04, 0.07), rough=0.2))
    cols = [(0.15, 0.85, 0.3), (0.15, 0.85, 0.3), (0.95, 0.75, 0.1), (0.15, 0.85, 0.3), (0.9, 0.15, 0.1)]
    rh = (h - 0.16) / rows
    for r in range(rows):
        zc = z + h - 0.08 - (r + 0.5) * rh
        c = cols[(r * 2) % 5]
        m = mat("andon_%d%d%d" % tuple(int(v * 9) for v in c), tuple(v * 0.3 for v in c), emit=c)
        p.box(-w / 2 + 0.16, -0.04, zc, 0.14, 0.004, rh * 0.6, m)
        frac = (0.82, 0.64, 0.9, 0.47)[r % 4]
        bw = (w - 0.5) * frac
        p.box(-w / 2 + 0.3 + bw / 2, -0.04, zc, bw, 0.004, rh * 0.42,
              mat("andon_bar", (0.05, 0.2, 0.3), emit=(0.2, 0.7, 0.95)))
    p.finish(obstacle=False)
    return p


def floor_line(S, x0, y0, x1, y1, width=0.08, color=None, name="FloorLine"):
    """地面標線（預設安全黃），軸向矩形 (x0,y0)-(x1,y1) 為中心線端點。"""
    p = Piece(S, name, 0, 0, coll="PROPS")
    m = color or mat("safety_yellow", SAFETY_YELLOW)
    if abs(x1 - x0) >= abs(y1 - y0):
        p.boxc(min(x0, x1), y0 - width / 2, 0.001, max(x0, x1), y0 + width / 2, 0.004, m)
    else:
        p.boxc(x0 - width / 2, min(y0, y1), 0.001, x0 + width / 2, max(y0, y1), 0.004, m)
    p.finish(obstacle=False)
    return p


def carton_stack(S, x, y, yaw=0.0, n=3, z=0.0, name="Cartons"):
    """紙箱堆（包裝出貨用）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    cb = mat("cardboard", (0.62, 0.46, 0.28), rough=0.85)
    for k in range(n):
        p.box(0.02 * (k % 2), 0, 0.14 + 0.28 * k, 0.4, 0.3, 0.27, cb, rz=R(4 * (k % 2)))
        p.box(0.02 * (k % 2), 0, 0.276 + 0.28 * k, 0.4, 0.05, 0.002, "paper", rz=R(4 * (k % 2)))
    p.finish(obstacle=False)
    return p


# ---------------------------------------------------------------- CNC 加工車間（018 起）
ROBOT_ORANGE = (0.90, 0.46, 0.10)


def _chip_conveyor(p, cx, cy, length, yaw_dir="Y", w=0.42, h_end=1.15):
    """排屑機（斜升式）＋末端集屑車；沿本地 +Y（yaw_dir='Y'）或 +X 伸出，cx,cy 為伸出起點。"""
    sgn = 1
    body = mat("chip_conv", (0.32, 0.36, 0.40), rough=0.5, metal=0.3)
    if yaw_dir == "Y":
        p.box(cx, cy + length * 0.5 * sgn, 0.35, w, length, 0.3, body)
        p.box(cx, cy + length * sgn - 0.12, (0.35 + h_end) / 2 + 0.1, w, 0.24, h_end - 0.25, body)
        p.box(cx, cy + length * sgn + 0.32, 0.36, 0.62, 0.48, 0.62, mat("chip_bin", (0.20, 0.36, 0.55), rough=0.5))
        p.box(cx, cy + length * sgn + 0.32, 0.68, 0.56, 0.42, 0.02, mat("chips", (0.55, 0.55, 0.52), rough=0.3, metal=0.8))
    else:
        p.box(cx + length * 0.5, cy, 0.35, length, w, 0.3, body)
        p.box(cx + length - 0.12, cy, (0.35 + h_end) / 2 + 0.1, 0.24, w, h_end - 0.25, body)
        p.box(cx + length + 0.32, cy, 0.36, 0.48, 0.62, 0.62, mat("chip_bin", (0.20, 0.36, 0.55), rough=0.5))
        p.box(cx + length + 0.32, cy, 0.68, 0.42, 0.56, 0.02, mat("chips", (0.55, 0.55, 0.52), rough=0.3, metal=0.8))


def cnc_mill(S, x, y, yaw=0.0, w=2.2, d=2.0, h=2.45, lit="green", hmi_side=1, chip=True, name="CNCMill"):
    """立式加工中心（通用、無品牌）：全罩鈑金機身、雙片滑門（透明觀察窗，可見工作台／虎鉗／主軸頭）、
    側柱操作面板（hmi_side=±1 → 本地 ±X 側）、三色警示燈、後方排屑機＋集屑車。操作面朝本地 -Y。"""
    body = mat("machine_white", MACHINE_WHITE, rough=0.4)
    dark = mat("cnc_grey", (0.28, 0.31, 0.34), rough=0.45)
    acc = mat("cnc_accent", (0.10, 0.35, 0.60), rough=0.4)
    glass = mat("glass", (0.6, 0.8, 0.9), rough=0.05, alpha=0.25)
    p = Piece(S, name, x, y, yaw=yaw)
    f = -d / 2
    p.box(0, 0, 0.06, w - 0.04, d - 0.04, 0.12, "metal_dark")                         # 底座
    p.box(0, 0.25, 0.12 + (h - 0.12) / 2, w, d - 0.5, h - 0.12, body)                  # 後段機身
    p.box(0, f + 0.25, 0.12 + 0.35, w, 0.5, 0.7, dark)                                 # 前下裙板（接屑盤）
    p.box(0, f + 0.25, h - 0.18, w, 0.5, 0.36, body)                                   # 前上眉板
    for sx in (-1, 1):                                                                 # 前框側柱
        p.box(sx * (w / 2 - 0.12), f + 0.25, 0.82 + (h - 1.18) / 2, 0.24, 0.5, h - 1.18, body)
    p.box(0, f + 0.5, 0.82 + (h - 1.18) / 2, w - 0.48, 0.02, h - 1.18, dark)           # 內腔背板
    # 內部：工作台＋虎鉗＋工件、主軸頭
    p.box(0, f + 0.75, 0.95, 1.1, 0.5, 0.06, "metal")
    p.box(0, f + 0.75, 1.03, 0.22, 0.16, 0.1, "metal_dark")
    p.box(0, f + 0.75, 1.11, 0.12, 0.08, 0.06, mat("aluminum", (0.80, 0.81, 0.83), rough=0.25, metal=0.9))
    p.box(0.1, f + 0.78, 1.75, 0.34, 0.36, 0.5, dark)
    p.cyl(0.1, f + 0.72, 1.43, 0.06, 0.14, "metal", seg=12)
    p.cyl(0.1, f + 0.72, 1.31, 0.012, 0.1, "metal_dark", seg=8)
    # 滑門（左右各一，微錯開）＋觀察窗
    dw = (w - 0.48) / 2 + 0.04
    for k, sx in enumerate((-1, 1)):
        dy = f - 0.01 - 0.03 * k
        cx = sx * (dw / 2 - 0.02)
        p.box(cx, dy, 0.82 + (h - 1.18) / 2, dw, 0.02, h - 1.18, "cabinet")
        p.box(cx, dy - 0.012, 0.82 + (h - 1.18) / 2 + 0.05, dw - 0.16, 0.006, h - 1.48, glass)
        p.box(cx - sx * (dw / 2 - 0.1), dy - 0.03, 1.4, 0.04, 0.04, 0.4, "metal_dark")   # 門把（靠中縫）
    p.box(0, f + 0.002, 0.8, w - 0.3, 0.004, 0.04, acc)                                 # 色帶
    p.box(0, f + 0.002, h - 0.33, w, 0.004, 0.05, acc)
    # 操作面板（側柱外懸）
    hx = hmi_side * (w / 2 + 0.14)
    p.box(hx, f + 0.25, 1.35, 0.06, 0.06, 0.5, "metal_dark")
    p.box(hx, f + 0.1, 1.45, 0.5, 0.12, 0.62, dark, rz=hmi_side * R(-20))
    _screen(p, hx - hmi_side * 0.02, f + 0.035, 1.58, 0.34, 0.24, (0.2, 0.7, 0.95))
    p.box(hx, f + 0.03, 1.27, 0.38, 0.01, 0.16, "plastic_black")
    p.cyl(hx + hmi_side * 0.17, f + 0.03, 1.22, 0.03, 0.03, mat("estop_red", (0.85, 0.08, 0.06), rough=0.4), seg=10, axis="Y")
    _signal_tower(p, hmi_side * (w / 2 - 0.15), f + 0.35, h, lit)
    # 後方：電控箱、冷卻水箱、排屑機
    p.box(-w / 2 + 0.35, d / 2 + 0.18, 0.95, 0.6, 0.36, 1.6, dark)
    p.box(w / 2 - 0.45, d / 2 + 0.15, 0.3, 0.7, 0.3, 0.45, mat("coolant_tank", (0.20, 0.40, 0.30), rough=0.5))
    fp_d = d + 0.36
    if chip:
        _chip_conveyor(p, 0.15, d / 2, 0.55)
        fp_d = d + 1.25
    p.finish(footprint=(w + 0.36, fp_d, 0, (fp_d - d) / 2))
    return p


def cnc_lathe(S, x, y, yaw=0.0, w=2.6, d=1.5, h=1.95, lit="green", name="CNCLathe"):
    """CNC 車床（斜床式車削中心，通用無品牌）：機身、單片大滑門（觀察窗內可見夾頭與刀塔）、
    右側操作面板、警示燈、右側排屑機＋集屑車。操作面朝本地 -Y。"""
    body = mat("machine_white", MACHINE_WHITE, rough=0.4)
    dark = mat("cnc_grey", (0.28, 0.31, 0.34), rough=0.45)
    acc = mat("cnc_accent", (0.10, 0.35, 0.60), rough=0.4)
    glass = mat("glass", (0.6, 0.8, 0.9), rough=0.05, alpha=0.25)
    p = Piece(S, name, x, y, yaw=yaw)
    f = -d / 2
    p.box(0, 0, 0.06, w - 0.04, d - 0.04, 0.12, "metal_dark")
    p.box(0, 0.2, 0.12 + (h - 0.12) / 2, w, d - 0.4, h - 0.12, body)
    p.box(0, f + 0.2, 0.12 + 0.36, w, 0.4, 0.72, dark)
    p.box(0, f + 0.2, h - 0.15, w, 0.4, 0.3, body)
    p.box(-w / 2 + 0.3, f + 0.2, 0.84 + (h - 1.14) / 2, 0.6, 0.4, h - 1.14, body)       # 主軸箱側
    p.box(w / 2 - 0.12, f + 0.2, 0.84 + (h - 1.14) / 2, 0.24, 0.4, h - 1.14, body)
    p.box(0.15, f + 0.4, 0.84 + (h - 1.14) / 2, w - 0.84, 0.02, h - 1.14, dark)
    p.cyl(-w / 2 + 0.66, f + 0.55, 1.25, 0.16, 0.12, "metal", seg=16, axis="X")         # 夾頭
    p.cyl(-w / 2 + 0.8, f + 0.55, 1.25, 0.04, 0.2, mat("aluminum", (0.80, 0.81, 0.83), rough=0.25, metal=0.9), seg=12, axis="X")
    p.cyl(0.2, f + 0.6, 1.4, 0.18, 0.1, "metal_dark", seg=12, axis="X")                 # 刀塔
    dw = w * 0.52
    p.box(0.05, f - 0.02, 0.84 + (h - 1.14) / 2, dw, 0.02, h - 1.14, "cabinet")
    p.box(0.05, f - 0.032, 0.84 + (h - 1.14) / 2 + 0.04, dw - 0.18, 0.006, h - 1.4, glass)
    p.box(0.05 - dw / 2 + 0.1, f - 0.05, 1.3, 0.04, 0.04, 0.36, "metal_dark")
    p.box(0, f + 0.002, 0.82, w - 0.3, 0.004, 0.04, acc)
    hx = w / 2 - 0.12
    p.box(hx, f - 0.05, 1.4, 0.42, 0.1, 0.56, dark)
    _screen(p, hx, f - 0.102, 1.5, 0.3, 0.22, (0.2, 0.7, 0.95))
    p.box(hx, f - 0.102, 1.24, 0.32, 0.004, 0.12, "plastic_black")
    p.cyl(hx + 0.15, f - 0.11, 1.18, 0.03, 0.03, mat("estop_red", (0.85, 0.08, 0.06), rough=0.4), seg=10, axis="Y")
    _signal_tower(p, w / 2 - 0.2, 0.2, h, lit)
    _chip_conveyor(p, w / 2, 0.15, 0.3, yaw_dir="X", h_end=1.0)
    p.finish(footprint=(w + 0.9, d + 0.1, 0.45, 0))
    return p


def industrial_robot(S, x, y, yaw=0.0, base_h=0.45, j1=0.0, j2=-25.0, j3=40.0, color=ROBOT_ORANGE, name="Robot"):
    """六軸關節型機器手臂（通用造型）＋底座台；j1 底座旋轉（度，0 = 手臂伸向本地 +Y），
    j2 大臂前傾角、j3 小臂相對水平下壓角。末端為雙指氣動夾爪。"""
    arm = mat("robot_body", color, rough=0.4)
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, base_h / 2, 0.6, 0.6, base_h, "metal_dark")                            # 底座台
    p.box(0, 0, base_h + 0.01, 0.66, 0.66, 0.02, mat("safety_yellow", SAFETY_YELLOW))
    p.cyl(0, 0, base_h + 0.09, 0.2, 0.16, "metal_dark", seg=18)                         # J1 底座
    a1 = R(j1)
    ux, uy = -math.sin(a1), math.cos(a1)                                                # 手臂水平方向
    z1 = base_h + 0.3
    p.cyl(0, 0, base_h + 0.22, 0.17, 0.12, arm, seg=18)                                 # 迴轉座
    p.box(0, 0, z1, 0.26, 0.26, 0.2, arm, rz=a1)
    # 大臂：自 J2（z1）向上前傾
    L2, L3 = 0.75, 0.7
    t2 = R(90 + j2)                                                                     # 與水平夾角
    ex, ez = L2 * math.cos(t2), L2 * math.sin(t2)
    _beam(p, (0, 0, z1), (ux * ex, uy * ex, z1 + ez), 0.16, arm)
    e = (ux * ex, uy * ex, z1 + ez)
    t3 = R(-j3)
    fx, fz = L3 * math.cos(t3), L3 * math.sin(t3)
    w_ = (e[0] + ux * fx, e[1] + uy * fx, e[2] + fz)
    p.sphere(e[0], e[1], e[2], 0.12, arm, seg=12)
    _beam(p, e, w_, 0.12, arm)
    p.sphere(w_[0], w_[1], w_[2], 0.08, "metal_dark", seg=10)
    # 夾爪（朝下）
    p.cyl(w_[0], w_[1], w_[2] - 0.1, 0.05, 0.12, "metal", seg=10)
    for s in (-1, 1):
        p.box(w_[0] + s * 0.045 * uy, w_[1] - s * 0.045 * ux, w_[2] - 0.22, 0.03, 0.03, 0.12, "metal_dark", rz=a1)
    p.finish(footprint=(0.66, 0.66))
    return p


def _beam(p, a, b, t, m):
    """在 a、b 兩點間加一根方截面樑（以 bmesh cube 沿向量拉伸）。"""
    from mathutils import Vector as V
    import bmesh as _bm
    va, vb = V(a), V(b)
    L = (vb - va).length
    r = _bm.ops.create_cube(p.bm, size=1.0)
    rot = (vb - va).to_track_quat("Z", "Y").to_matrix().to_4x4()
    from mathutils import Matrix as Mx
    T = Mx.Translation((va + vb) / 2) @ rot @ Mx.Diagonal((t, t, L + t * 0.4, 1))
    _bm.ops.transform(p.bm, matrix=T, verts=r["verts"])
    p._tag(r["verts"], m)


def safety_fence(S, x0, y0, x1, y1, h=1.8, gate=None, name="Fence"):
    """機器人安全圍籬（一段直線，軸向）：黃色立柱＋深灰網片（半透明），gate=(t0,t1) 沿線位置留門（附門框）。"""
    p = Piece(S, name, 0, 0)
    post = mat("safety_yellow", SAFETY_YELLOW)
    net = mat("fence_mesh", (0.15, 0.16, 0.18), rough=0.6, alpha=0.45)
    horiz = abs(x1 - x0) >= abs(y1 - y0)
    L = abs(x1 - x0) if horiz else abs(y1 - y0)
    a = min(x0, x1) if horiz else min(y0, y1)
    n = max(1, int(math.ceil(L / 1.2)))
    seg = L / n

    def pt(t):
        return (a + t, y0) if horiz else (x0, a + t)
    for i in range(n + 1):
        px, py = pt(i * seg)
        p.box(px, py, h / 2, 0.06, 0.06, h, post)
    for i in range(n):
        t0, t1 = i * seg + 0.04, (i + 1) * seg - 0.04
        if gate and t0 < gate[1] and t1 > gate[0]:
            continue
        (ax, ay), (bx, by) = pt(t0), pt(t1)
        cx, cy = (ax + bx) / 2, (ay + by) / 2
        sx, sy = (t1 - t0, 0.012) if horiz else (0.012, t1 - t0)
        p.box(cx, cy, 0.15 + (h - 0.25) / 2, sx, sy, h - 0.25, net)
        p.box(cx, cy, h - 0.05, sx if horiz else 0.03, 0.03 if horiz else sy, 0.04, post)
        p.box(cx, cy, 0.15, sx if horiz else 0.03, 0.03 if horiz else sy, 0.04, post)
    p.finish()
    # 導航障礙：每段（不含門）
    for i in range(n):
        t0, t1 = i * seg, (i + 1) * seg
        if gate and t0 < gate[1] and t1 > gate[0]:
            continue
        (ax, ay), (bx, by) = pt(t0), pt(t1)
        S.obstacles.append(((ax + bx) / 2, (ay + by) / 2, 0.0, (t1 - t0) if horiz else 0.06, 0.06 if horiz else (t1 - t0)))
    return p


def parts_table(S, x, y, yaw=0.0, w=1.0, d=0.7, h=0.8, nx=5, ny=3, done=7, name="PartsTable"):
    """上下料料盤台：台架＋定位料盤，網格排列的毛胚（圓柱）與已加工件（亮面方塊）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (w / 2 - 0.04), sy * (d / 2 - 0.04), (h - 0.05) / 2, 0.05, 0.05, h - 0.05, "metal_dark")
    p.box(0, 0, h - 0.025, w, d, 0.05, "metal")
    p.box(0, 0, h + 0.01, w - 0.08, d - 0.08, 0.02, mat("tray_blue", (0.12, 0.30, 0.50), rough=0.5))
    k = 0
    for j in range(ny):
        for i in range(nx):
            px = -w / 2 + 0.08 + (i + 0.5) * (w - 0.16) / nx
            py = -d / 2 + 0.08 + (j + 0.5) * (d - 0.16) / ny
            if k < done:
                p.box(px, py, h + 0.05, 0.09, 0.09, 0.06, mat("aluminum", (0.80, 0.81, 0.83), rough=0.25, metal=0.9))
            else:
                p.cyl(px, py, h + 0.055, 0.045, 0.07, mat("raw_stock", (0.52, 0.52, 0.54), rough=0.5, metal=0.6), seg=10)
            k += 1
    p.finish(footprint=(w, d))
    return p


def tool_chest(S, x, y, yaw=0.0, w=0.9, d=0.55, h=1.05, color=(0.70, 0.14, 0.12), drawers=7, name="ToolChest"):
    """多抽屜工具櫃（正面朝本地 -Y），頂面放少量刀把。"""
    c = mat("tool_chest_%d" % int(color[0] * 99), color, rough=0.35, metal=0.2)
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.05, w - 0.04, d - 0.04, 0.1, "metal_dark")
    p.box(0, 0, 0.1 + (h - 0.12) / 2, w, d, h - 0.12, c)
    p.box(0, 0, h - 0.01, w + 0.02, d + 0.02, 0.02, "plastic_black")
    dh = (h - 0.16) / drawers
    for i in range(drawers):
        zc = 0.13 + (i + 0.5) * dh
        p.box(0, -d / 2 - 0.004, zc, w - 0.06, 0.008, dh - 0.02, c)
        p.box(0, -d / 2 - 0.016, zc + dh * 0.25, w - 0.2, 0.016, 0.015, "metal")
    for i in range(4):
        p.cyl(-w / 2 + 0.15 + i * 0.2, 0.05, h + 0.06, 0.03, 0.1, "metal", seg=8)
    p.finish(footprint=(w, d))
    return p


def tool_presetter(S, x, y, yaw=0.0, z=0.9, name="ToolPresetter"):
    """對刀儀（光學量測頭＋立柱＋螢幕，桌上型）；量測位朝本地 -Y。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.05, 0.6, 0.4, 0.1, "cabinet")
    p.cyl(-0.12, -0.05, 0.16, 0.05, 0.12, "metal", seg=12)
    p.box(0.14, 0.1, 0.4, 0.08, 0.08, 0.6, "metal_dark")
    p.box(0.02, 0.06, 0.55, 0.22, 0.1, 0.1, "metal_dark")
    p.box(-0.2, 0.12, 0.42, 0.3, 0.04, 0.22, "plastic_black")
    _screen(p, -0.2, 0.098, 0.42, 0.26, 0.18, (0.2, 0.7, 0.95))
    p.finish(obstacle=False)
    return p


def granite_table(S, x, y, yaw=0.0, w=1.6, d=1.0, h=0.82, name="GraniteTable"):
    """量測用花崗岩平台（黑色石材＋鋼架），上有高度規與量表。"""
    p = Piece(S, name, x, y, yaw=yaw)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (w / 2 - 0.1), sy * (d / 2 - 0.1), (h - 0.15) / 2, 0.06, 0.06, h - 0.15, "metal_dark")
    p.box(0, 0, 0.15, w - 0.2, d - 0.2, 0.04, "metal_dark")
    p.box(0, 0, h - 0.075, w, d, 0.15, mat("granite", (0.06, 0.06, 0.07), rough=0.15))
    p.box(-0.4, 0.1, h + 0.015, 0.14, 0.1, 0.03, "metal")                                  # 高度規
    p.box(-0.4, 0.12, h + 0.25, 0.03, 0.03, 0.45, "metal")
    p.box(-0.35, 0.12, h + 0.3, 0.1, 0.02, 0.02, "metal_dark")
    p.box(0.25, -0.05, h + 0.04, 0.2, 0.15, 0.08, mat("aluminum", (0.80, 0.81, 0.83), rough=0.25, metal=0.9))
    p.cyl(0.55, 0.15, h + 0.12, 0.035, 0.03, "plastic_white", seg=12, axis="Y")             # 量表
    p.cyl(0.55, 0.2, h + 0.06, 0.012, 0.14, "metal", seg=6)
    p.finish(footprint=(w, d))
    return p


def vise_bench(S, x, y, yaw=0.0, w=1.8, d=0.75, h=0.88, name="ViseBench"):
    """鉗工／去毛邊工作台：鋼木桌面、背板掛工具、桌角台虎鉗、底層抽屜；使用者在本地 -Y 側。"""
    p = Piece(S, name, x, y, yaw=yaw)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (w / 2 - 0.05), sy * (d / 2 - 0.05), (h - 0.05) / 2, 0.05, 0.05, h - 0.05, "metal_dark")
    p.box(0, 0, h - 0.025, w, d, 0.05, "wood_light")
    p.box(0, 0.05, 0.15, w - 0.1, d - 0.2, 0.03, "metal_dark")
    p.box(0.45, -0.05, h - 0.17, 0.6, d - 0.15, 0.24, "cabinet")
    p.box(0.45, -d / 2 + 0.07, h - 0.17, 0.5, 0.01, 0.18, "metal")
    p.box(0, d / 2 - 0.02, h + 0.45, w, 0.03, 0.85, mat("pegboard", (0.30, 0.45, 0.55), rough=0.7))
    for i in range(7):
        p.box(-w / 2 + 0.25 + i * 0.22, d / 2 - 0.06, h + 0.45 + 0.15 * (i % 2), 0.03, 0.04, 0.22, "metal_dark")
    p.box(-w / 2 + 0.25, -d / 2 + 0.14, h + 0.06, 0.18, 0.24, 0.12, mat("vise_blue", (0.12, 0.28, 0.50), rough=0.4))
    p.box(-w / 2 + 0.25, -d / 2 + 0.02, h + 0.1, 0.03, 0.12, 0.03, "metal")
    p.finish(footprint=(w, d))
    return p


def bar_rack(S, x, y, yaw=0.0, w=2.2, d=0.7, h=1.6, levels=4, name="BarRack"):
    """懸臂式棒料架：背柱＋懸臂，沿本地 X 擺放各種直徑的圓棒料（前方朝本地 -Y）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    for sx in (-1, 0, 1):
        px = sx * (w / 2 - 0.1)
        p.box(px, d / 2 - 0.06, h / 2, 0.1, 0.1, h, mat("rack_blue", (0.12, 0.30, 0.55), rough=0.4))
        p.box(px, 0, 0.04, 0.1, d, 0.08, mat("rack_blue", (0.12, 0.30, 0.55), rough=0.4))
        for k in range(levels):
            p.box(px, 0.0, 0.25 + k * (h - 0.35) / (levels - 1), 0.06, d - 0.1, 0.05, mat("safety_yellow", SAFETY_YELLOW))
    steel = mat("raw_stock", (0.52, 0.52, 0.54), rough=0.5, metal=0.6)
    alu = mat("aluminum", (0.80, 0.81, 0.83), rough=0.25, metal=0.9)
    for k in range(levels):
        zc = 0.25 + k * (h - 0.35) / (levels - 1) + 0.025
        r = (0.04, 0.03, 0.022, 0.016)[k % 4]
        for j in range(4 - (k % 2)):
            p.cyl(0, -d / 2 + 0.12 + j * (2 * r + 0.03), zc + r, r, w + 0.2, alu if (j + k) % 2 else steel, seg=10, axis="X")
    p.finish(footprint=(w + 0.2, d))
    return p


def pallet(S, x, y, yaw=0.0, w=1.2, d=1.0, load="blanks", name="Pallet"):
    """木棧板（可載毛胚箱 blanks 或空）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    wood = mat("pallet_wood", (0.62, 0.48, 0.30), rough=0.85)
    for sy in (-1, 0, 1):
        p.box(0, sy * (d / 2 - 0.05), 0.05, w, 0.1, 0.1, wood)
    for i in range(7):
        p.box(-w / 2 + 0.07 + i * (w - 0.14) / 6, 0, 0.12, 0.12, d, 0.024, wood)
    if load == "blanks":
        p.box(0, 0, 0.135 + 0.2, w - 0.1, d - 0.1, 0.4, mat("crate_grey", (0.35, 0.38, 0.40), rough=0.6))
        steel = mat("raw_stock", (0.52, 0.52, 0.54), rough=0.5, metal=0.6)
        for i in range(6):
            for j in range(5):
                p.cyl(-w / 2 + 0.2 + i * (w - 0.4) / 5, -d / 2 + 0.2 + j * (d - 0.4) / 4, 0.55, 0.05, 0.05, steel, seg=8)
    p.finish(footprint=(w, d))
    return p


def chip_cart(S, x, y, yaw=0.0, name="ChipCart"):
    """可傾倒式集屑車（斗車）：斜面料斗＋框架＋腳輪；把手在本地 -Y。"""
    p = Piece(S, name, x, y, yaw=yaw)
    hop = mat("chip_bin", (0.20, 0.36, 0.55), rough=0.5)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.cyl(sx * 0.3, sy * 0.3, 0.05, 0.05, 0.04, "plastic_black", seg=8, axis="X")
    p.box(0, 0, 0.13, 0.75, 0.75, 0.06, "metal_dark")
    p.box(0, 0.05, 0.45, 0.72, 0.62, 0.55, hop)
    p.box(0, -0.31, 0.62, 0.72, 0.14, 0.2, hop, rz=0.0)
    p.box(0, 0.05, 0.73, 0.66, 0.56, 0.02, mat("chips", (0.55, 0.55, 0.52), rough=0.3, metal=0.8))
    p.box(0, -0.45, 0.9, 0.5, 0.03, 0.03, "metal_dark")
    p.finish(footprint=(0.75, 0.8))
    return p


def teach_pendant_stand(S, x, y, yaw=0.0, name="PendantStand"):
    """機器人控制櫃＋教導器掛架（正面朝本地 -Y）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, 0.55, 0.6, 0.5, 1.1, mat("cnc_grey", (0.28, 0.31, 0.34), rough=0.45))
    p.box(0, -0.251, 0.75, 0.5, 0.004, 0.55, "cabinet")
    p.cyl(0.18, -0.26, 0.98, 0.03, 0.03, mat("estop_red", (0.85, 0.08, 0.06), rough=0.4), seg=10, axis="Y")
    p.box(-0.1, -0.29, 1.0, 0.28, 0.06, 0.2, mat("robot_body", ROBOT_ORANGE, rough=0.4))
    _screen(p, -0.1, -0.322, 1.01, 0.17, 0.12, (0.2, 0.7, 0.95))
    p.finish(footprint=(0.6, 0.5))
    return p


# ---------------------------------------------------------------- 倉儲物流區（019 起）
RACK_BLUE = (0.10, 0.25, 0.55)
RACK_ORANGE = (0.92, 0.42, 0.08)


def _pallet_load(p, cx, cy, z, w, d, kind, k=0):
    """在 piece 座標 (cx,cy,z) 放一個棧板（簡化 2 塊）＋貨物：cartons / wrapped / bins / drum / empty。"""
    wood = mat("pallet_wood", (0.62, 0.48, 0.30), rough=0.85)
    p.box(cx, cy, z + 0.06, w, d, 0.12, wood)
    p.box(cx, cy, z + 0.035, w * 0.9, d * 0.5, 0.07, mat("pallet_gap", (0.25, 0.20, 0.14), rough=0.9))
    z0 = z + 0.12
    if kind == "cartons":
        cb = mat("cardboard", (0.62, 0.46, 0.28), rough=0.85)
        hh = 0.55 + 0.1 * (k % 3)
        p.box(cx, cy, z0 + hh / 2, w - 0.06, d - 0.06, hh, cb)
        p.box(cx, cy - (d - 0.06) / 2 - 0.001, z0 + hh * 0.7, w * 0.35, 0.002, 0.12, "paper")
        p.box(cx, cy, z0 + hh / 2, w - 0.04, d * 0.02, hh + 0.004, mat("carton_tape", (0.72, 0.60, 0.40), rough=0.6))
    elif kind == "wrapped":
        hh = 0.7
        p.box(cx, cy, z0 + hh / 2, w - 0.06, d - 0.06, hh, mat("wrapped_goods", (0.30, 0.48, 0.62), rough=0.5))
        p.box(cx, cy, z0 + hh / 2, w - 0.03, d - 0.03, hh * 0.85, mat("stretch_film", (0.86, 0.90, 0.93), rough=0.15, alpha=0.45))
    elif kind == "bins":
        bm = mat("tote_red" if k % 2 else "tote_grey", (0.72, 0.16, 0.12) if k % 2 else (0.40, 0.44, 0.48), rough=0.5)
        for i in range(3):
            for j in range(2):
                for l in range(2):
                    p.box(cx - w / 2 + (i + 0.5) * w / 3, cy - d / 2 + (j + 0.5) * d / 2, z0 + 0.15 + 0.3 * l,
                          w / 3 - 0.03, d / 2 - 0.03, 0.28, bm)
    elif kind == "drum":
        dm = mat("drum_blue", (0.10, 0.30, 0.62), rough=0.4, metal=0.3)
        for i in (-1, 1):
            for j in (-1, 1):
                p.cyl(cx + i * w / 4, cy + j * d / 4, z0 + 0.4, min(w, d) / 4 - 0.02, 0.8, dm, seg=14)


def pallet_rack(S, x, y, yaw=0.0, bays=3, bay_w=2.1, d=1.0, h=2.7, beams=(0.95, 1.75), pattern=None,
                frame=RACK_BLUE, beam=RACK_ORANGE, name="PalletRack"):
    """選擇式棧板貨架：沿本地 X 排 bays 個儲位，取貨面在本地 -Y。地面層＋beams 兩層樑，每儲位每層 2 板。
    pattern：每格貨物類型序列（循環），None 用預設；'empty' 表示空位。立柱端部含黃色防撞護欄。"""
    p = Piece(S, name, x, y, yaw=yaw)
    fm = mat("rack_frame_%d" % int(frame[2] * 99), frame, rough=0.4, metal=0.3)
    bmz = mat("rack_beam_%d" % int(beam[0] * 99), beam, rough=0.4, metal=0.2)
    yel = mat("safety_yellow", SAFETY_YELLOW)
    deck = mat("wire_deck", (0.55, 0.57, 0.60), rough=0.4, metal=0.3)
    W = bays * bay_w
    pattern = pattern or ["cartons", "wrapped", "bins", "cartons", "empty", "wrapped", "drum", "cartons", "bins",
                          "wrapped", "cartons", "empty", "cartons", "bins", "wrapped", "drum", "cartons"]
    # 立柱框（前後各一柱＋斜撐）
    for i in range(bays + 1):
        ux = -W / 2 + i * bay_w
        for sy in (-1, 1):
            p.box(ux, sy * (d / 2 - 0.04), h / 2, 0.08, 0.07, h, fm)
            p.box(ux, sy * (d / 2 - 0.04), 0.01, 0.16, 0.14, 0.02, "metal_dark")
        for zz in (0.3, 1.2, 2.1):
            p.box(ux, 0, zz, 0.04, d - 0.1, 0.04, fm)
        for zz in (0.75, 1.65):
            p.box(ux, 0, zz, 0.03, (d - 0.1) * 1.25, 0.03, fm, rz=0.0)
    # 端部防撞護欄（黃色）
    for ex in (-W / 2 - 0.12, W / 2 + 0.12):
        p.box(ex, 0, 0.2, 0.08, d, 0.4, yel)
    # 樑與層板
    for zb in beams:
        for sy in (-1, 1):
            p.box(0, sy * (d / 2 - 0.04), zb - 0.06, W, 0.06, 0.12, bmz)
        for i in range(bays):
            p.box(-W / 2 + (i + 0.5) * bay_w, 0, zb + 0.003, bay_w - 0.1, d - 0.1, 0.006, deck)
    # 貨物
    k = 0
    lw = (bay_w - 0.3) / 2
    for li, zl in enumerate((0.0,) + tuple(beams)):
        for i in range(bays):
            for s in range(2):
                kind = pattern[k % len(pattern)]
                k += 1
                if kind == "empty":
                    continue
                cx = -W / 2 + i * bay_w + 0.1 + (s + 0.5) * (lw + 0.05)
                _pallet_load(p, cx, 0.0, zl + (0.006 if zl else 0), lw, d - 0.1, kind, k)
    p.finish(footprint=(W + 0.3, d))
    return p


def forklift(S, x, y, yaw=0.0, fork_h=0.1, name="Forklift"):
    """平衡重式電動堆高機：貨叉朝本地 +Y，配重在 -Y；含門架、頂棚護架、座椅、方向盤、警示燈。"""
    p = Piece(S, name, x, y, yaw=yaw)
    body = mat("forklift_body", (0.95, 0.68, 0.06), rough=0.4)
    dark = "metal_dark"
    tire = mat("tire", (0.03, 0.03, 0.03), rough=0.85)
    # 車體與配重
    p.boxc(-0.52, -0.95, 0.15, 0.52, 0.45, 0.62, body)
    p.boxc(-0.55, -1.12, 0.12, 0.55, -0.72, 1.0, mat("counterweight", (0.18, 0.18, 0.19), rough=0.6))
    p.boxc(-0.5, -0.1, 0.62, 0.5, 0.45, 0.95, body)               # 前方儀表罩
    for sx in (-1, 1):
        p.cyl(sx * 0.46, 0.25, 0.22, 0.22, 0.2, tire, seg=16, axis="X")
        p.cyl(sx * 0.44, -0.72, 0.18, 0.18, 0.18, tire, seg=16, axis="X")
    # 座椅
    p.boxc(-0.25, -0.65, 0.62, 0.25, -0.2, 0.72, "plastic_black")
    p.boxc(-0.25, -0.72, 0.7, 0.25, -0.62, 1.15, "plastic_black")
    # 方向盤
    p.cyl(0, 0.08, 1.05, 0.025, 0.25, dark, seg=8)
    p.cyl(0, 0.02, 1.16, 0.16, 0.03, "plastic_black", seg=16)
    # 頂棚護架
    for sx in (-1, 1):
        p.boxc(sx * 0.46 - 0.03, 0.3, 0.62, sx * 0.46 + 0.03, 0.36, 2.12, dark)
        p.boxc(sx * 0.46 - 0.03, -0.9, 0.95, sx * 0.46 + 0.03, -0.84, 2.12, dark)
    p.boxc(-0.5, -0.92, 2.1, 0.5, 0.38, 2.16, dark)
    for i in range(6):
        p.box(0, -0.85 + i * 0.22, 2.17, 0.96, 0.04, 0.02, dark)
    p.cyl(0, -0.88, 2.24, 0.05, 0.08, mat("beacon_orange", (0.9, 0.45, 0.05), emit=(1.0, 0.5, 0.05)), seg=10)
    # 門架與貨叉
    for sx in (-1, 1):
        p.boxc(sx * 0.33 - 0.04, 0.5, 0.08, sx * 0.33 + 0.04, 0.6, 2.05, mat("mast", (0.15, 0.15, 0.16), rough=0.4, metal=0.5))
    p.boxc(-0.33, 0.5, 2.0, 0.33, 0.6, 2.06, dark)
    p.boxc(-0.45, 0.6, fork_h + 0.05, 0.45, 0.66, fork_h + 0.55, dark)      # 貨叉架
    for sx in (-1, 1):
        p.boxc(sx * 0.25 - 0.05, 0.66, fork_h, sx * 0.25 + 0.05, 1.75, fork_h + 0.045, dark)
        p.boxc(sx * 0.25 - 0.05, 0.62, fork_h, sx * 0.25 + 0.05, 0.68, fork_h + 0.5, dark)
    p.finish(footprint=(1.1, 2.9, 0, 0.3))
    return p


def pallet_jack(S, x, y, yaw=0.0, name="PalletJack"):
    """手動油壓拖板車：貨叉朝本地 +Y，把手在 -Y。"""
    p = Piece(S, name, x, y, yaw=yaw)
    red = mat("jack_red", (0.75, 0.12, 0.10), rough=0.4)
    for sx in (-1, 1):
        p.boxc(sx * 0.28 - 0.08, -0.1, 0.05, sx * 0.28 + 0.08, 1.05, 0.09, red)
        p.cyl(sx * 0.28, 0.98, 0.04, 0.035, 0.1, "plastic_black", seg=8, axis="X")
    p.boxc(-0.36, -0.35, 0.05, 0.36, -0.1, 0.2, red)
    p.cyl(0, -0.3, 0.45, 0.05, 0.5, red, seg=10)
    p.cyl(0, -0.25, 0.1, 0.09, 0.08, "plastic_black", seg=12, axis="X")
    p.box(0, -0.42, 1.0, 0.04, 0.04, 0.75, "metal_dark", rz=0.0)
    p.box(0, -0.48, 1.38, 0.3, 0.04, 0.04, "plastic_black")
    p.finish(footprint=(0.72, 1.5, 0, 0.32))
    return p


def dock_door(S, x, y, yaw=0.0, w=3.0, h=2.7, name="DockDoor"):
    """裝卸碼頭捲門（貼牆裝飾件，非門洞）：捲門片＋捲軸箱＋側導軌＋門封＋防撞墊＋地面升降平台＋紅綠號誌。
    (x,y) 為牆內面中心，正面朝本地 +Y（室內）。"""
    p = Piece(S, name, x, y, yaw=yaw, coll="PROPS")
    slat = mat("shutter_slat", (0.70, 0.72, 0.74), rough=0.35, metal=0.5)
    slat2 = mat("shutter_groove", (0.50, 0.52, 0.55), rough=0.4, metal=0.5)
    p.boxc(-w / 2, 0.0, 0.0, w / 2, 0.05, h, slat)
    for i in range(int(h / 0.25)):
        p.box(0, 0.052, 0.12 + i * 0.25, w, 0.006, 0.02, slat2)
    p.boxc(-w / 2 - 0.1, 0.0, h, w / 2 + 0.1, 0.35, h + 0.28, "metal_dark")
    for sx in (-1, 1):
        p.boxc(sx * w / 2 - 0.06, 0.0, 0.0, sx * w / 2 + 0.06, 0.12, h, "metal_dark")
        p.boxc(sx * (w / 2 - 0.25) - 0.12, 0.0, 0.25, sx * (w / 2 - 0.25) + 0.12, 0.14, 0.75, "plastic_black")
    # 升降平台（與地面齊平的鋼板，黃黑邊）
    p.boxc(-1.0, 0.05, 0.0, 1.0, 2.0, 0.012, mat("leveler", (0.32, 0.33, 0.35), rough=0.5, metal=0.3))
    yel = mat("safety_yellow", SAFETY_YELLOW)
    for sx in (-1, 1):
        p.boxc(sx * 1.0 - 0.06 * (sx > 0), 0.05, 0.0, sx * 1.0 + 0.06 * (sx < 0), 2.0, 0.014, yel)
    # 號誌燈（門右側）
    for k, (c, on) in enumerate((((0.9, 0.12, 0.1), False), ((0.15, 0.85, 0.3), True))):
        m = mat("dock_light_%d" % k, c if on else tuple(v * 0.4 for v in c), emit=c if on else None)
        p.cyl(w / 2 + 0.35, 0.05, 2.0 - 0.18 * k, 0.07, 0.06, m, seg=12, axis="Y")
    p.boxc(w / 2 + 0.25, 0.0, 1.72, w / 2 + 0.45, 0.04, 2.1, "plastic_black")
    p.finish(obstacle=False)
    return p


def dock_control(S, x, y, yaw=0.0, name="DockControl"):
    """碼頭捲門／升降平台控制盒（壁掛），正面朝本地 +Y。"""
    p = Piece(S, name, x, y, 1.1, yaw=yaw, coll="PROPS")
    p.boxc(-0.2, 0.0, 0.0, 0.2, 0.15, 0.45, mat("panel_grey", (0.78, 0.79, 0.80), rough=0.4))
    for k, c in enumerate(((0.15, 0.7, 0.25), (0.15, 0.7, 0.25), (0.85, 0.1, 0.08))):
        p.cyl(-0.1 + 0.1 * k, 0.16, 0.25, 0.03, 0.03, mat("btn_%d" % k, c, rough=0.4), seg=10, axis="Y")
    p.finish(obstacle=False)
    return p


def battery_charger(S, x, y, yaw=0.0, name="Charger"):
    """堆高機電池充電機（落地式），正面朝本地 +Y；含電纜與指示燈。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.boxc(-0.35, -0.2, 0.0, 0.35, 0.2, 1.2, mat("charger_body", (0.25, 0.42, 0.30), rough=0.45))
    _screen(p, 0.0, 0.202, 0.95, 0.3, 0.12, (0.2, 0.9, 0.4))
    for k in range(3):
        p.cyl(-0.15 + 0.15 * k, 0.205, 0.75, 0.025, 0.01, mat("chg_led_%d" % k, (0.1, 0.4, 0.1), emit=(0.2, 1.0, 0.3) if k < 2 else None), seg=8, axis="Y")
    p.cyl(0.2, 0.3, 0.6, 0.025, 1.0, "plastic_black", seg=6)
    p.box(0.2, 0.3, 0.1, 0.12, 0.1, 0.1, mat("plug_red", (0.8, 0.1, 0.08), rough=0.4))
    p.finish(footprint=(0.7, 0.4))
    return p


def stretch_wrapper(S, x, y, yaw=0.0, load=True, name="StretchWrapper"):
    """棧板纏繞機：圓形轉盤＋立柱（立柱在本地 -Y 側，操作面板朝 +X）＋膜架；可放一板已纏繞貨物。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.cyl(0, 0, 0.04, 0.8, 0.08, mat("turntable", (0.30, 0.32, 0.34), rough=0.4, metal=0.5), seg=32)
    p.boxc(-0.25, -1.15, 0.0, 0.25, -0.85, 2.3, mat("wrapper_body", (0.12, 0.38, 0.62), rough=0.4))
    p.boxc(-0.08, -0.85, 0.9, 0.08, -0.7, 1.15, "metal_dark")
    p.cyl(0, -0.72, 1.3, 0.08, 0.45, mat("stretch_film", (0.86, 0.90, 0.93), rough=0.15, alpha=0.45), seg=14)
    p.boxc(0.25, -1.1, 1.1, 0.27, -0.9, 1.35, "plastic_black")
    _screen(p, 0.272, -1.0, 1.25, 0.004, 0.1, (0.2, 0.7, 0.95))
    if load:
        _pallet_load(p, 0, 0, 0.08, 1.0, 1.0, "wrapped")
    p.finish(footprint=(1.6, 2.0, 0, -0.2))
    return p


def safety_mirror(S, x, y, yaw=0.0, z=2.3, name="SafetyMirror"):
    """凸面安全反光鏡（路口），鏡面朝本地 +Y。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.cyl(0, 0, 0, 0.3, 0.04, mat("mirror_rim", (0.92, 0.45, 0.08), rough=0.4), seg=20, axis="Y")
    p.sphere(0, 0.03, 0, 0.27, mat("mirror", (0.85, 0.88, 0.9), rough=0.02, metal=1.0), sy=0.25, seg=16)
    p.box(0, -0.1, 0, 0.04, 0.2, 0.04, "metal_dark")
    p.finish(obstacle=False)
    return p


def aisle_sign(S, x, y, yaw=0.0, color=(0.1, 0.45, 0.8), z=2.45, name="AisleSign"):
    """吊掛走道標示牌（色塊代表走道編號，無文字）。"""
    p = Piece(S, name, x, y, yaw=yaw, coll="PROPS")
    m = mat("sign_%d%d%d" % tuple(int(c * 9) for c in color), color, rough=0.4)
    for sx in (-1, 1):
        p.cyl(sx * 0.35, 0, (z + 0.2 + S.H) / 2, 0.008, S.H - z - 0.2, "metal_dark", seg=6)
    p.box(0, 0, z, 0.9, 0.04, 0.4, m)
    p.box(0, 0, z, 0.5, 0.05, 0.14, "plastic_white")
    p.finish(obstacle=False)
    return p


# ---------------------------------------------------------------- 無塵室（020 起）
STAINLESS = (0.74, 0.76, 0.78)
PANEL_WHITE = (0.90, 0.91, 0.92)


def _ss():
    return mat("stainless", STAINLESS, rough=0.3, metal=0.35)


def _pw():
    return mat("panel_white", PANEL_WHITE, rough=0.4)


def _glass():
    return mat("glass", (0.6, 0.8, 0.9), rough=0.05, alpha=0.25)


def interior_wall(S, x0, y0, x1, y1, t=0.12, doors=(), glass=None, color=None, name="Partition"):
    """室內隔間牆（軸向；(x0,y0)-(x1,y1) 為中心線）。doors=[(a,b)]：沿牆距起點 a~b 公尺為門洞（高 2.2，可走）；
    doors 項目寫成 (a,b,top) 時為自訂高度的素開口。
    glass=(z0,z1)：該高度帶改為玻璃觀景窗（每 1.2 m 一支豎框），其餘為實牆。實牆段列為導航障礙。"""
    horiz = abs(x1 - x0) >= abs(y1 - y0)
    L = abs(x1 - x0) if horiz else abs(y1 - y0)
    H = S.H
    p = Piece(S, name, min(x0, x1), min(y0, y1), coll="STRUCTURE")
    m = color or _pw()

    def B(a, b, z0, z1, mm, tt=t):
        if b - a < 1e-4 or z1 - z0 < 1e-4:
            return
        if horiz:
            p.boxc(a, -tt / 2, z0, b, tt / 2, z1, mm)
        else:
            p.boxc(-tt / 2, a, z0, tt / 2, b, z1, mm)
    segs, cur = [], 0.0
    for dd in sorted(doors):
        a, b = dd[0], dd[1]
        segs.append((cur, a))
        if len(dd) > 2:                               # (a, b, top)：自訂高度的素開口（如風淋室穿牆），不加門框
            B(a, b, dd[2], H, m)
        else:
            B(a, b, DOOR_TOP, H, m)                   # 門楣
            for e in (a, b):                          # 門框
                B(e - 0.03, e + 0.03, 0, DOOR_TOP, "frame", t + 0.04)
            B(a, b, DOOR_TOP, DOOR_TOP + 0.05, "frame", t + 0.04)
        cur = b
    segs.append((cur, L))
    for (a, b) in segs:
        if b - a < 1e-4:
            continue
        if glass:
            B(a, b, 0, glass[0], m)
            B(a, b, glass[1], H, m)
            B(a + 0.02, b - 0.02, glass[0], glass[1], _glass(), 0.012)
            n = max(1, int(round((b - a) / 1.2)))
            for k in range(n + 1):
                c = a + (b - a) * k / n
                B(max(a, c - 0.025), min(b, c + 0.025), glass[0], glass[1], "frame", t)
            B(a, b, glass[0] - 0.02, glass[0] + 0.02, "frame", t + 0.01)
            B(a, b, glass[1] - 0.02, glass[1] + 0.02, "frame", t + 0.01)
        else:
            B(a, b, 0, H, m)
        c = (a + b) / 2
        if horiz:
            S.obstacles.append((min(x0, x1) + c, y0, 0.0, b - a, t))
        else:
            S.obstacles.append((x0, min(y0, y1) + c, 0.0, t, b - a))
    return p.finish()


DOOR_TOP = 2.2


def air_shower(S, x, y, yaw=0.0, length=2.8, w=1.4, h=2.35, lamp=(0.2, 0.9, 0.3), name="AirShower"):
    """風淋室（通道式）：人沿本地 X 方向穿過；兩側不鏽鋼壁板附噴嘴，兩端門框＋開啟的玻璃門，入口（本地 -X 端）門楣有狀態燈。
    兩側壁板列為導航障礙，通道內可走。"""
    t = 0.14
    p = Piece(S, name, x, y, yaw=yaw)
    ss = _ss()
    for sy in (-1, 1):
        p.box(0, sy * (w / 2 - t / 2), 2.1 / 2, length, t, 2.1, ss)
        for k in range(4):                                             # 噴嘴 4 列 × 3 層
            nx = -length / 2 + 0.5 + k * (length - 1.0) / 3
            for nz in (0.6, 1.1, 1.6):
                p.cyl(nx, sy * (w / 2 - t - 0.015), nz, 0.035, 0.03, "metal_dark", seg=10, axis="Y")
    p.box(0, 0, 2.1 + (h - 2.1) / 2, length, w, h - 2.1, ss)           # 頂部風機箱
    p.box(0, 0, 2.094, length - 0.6, 0.3, 0.012, mat("light_emit", (1, 0.97, 0.9), emit=(1, 0.95, 0.85)))
    p.box(0, 0, 0.006, length, w - 2 * t, 0.012, mat("grating", (0.42, 0.44, 0.46), rough=0.5, metal=0.3))
    for sx in (-1, 1):                                                 # 兩端門框＋開啟的玻璃門（貼側壁外開）
        ex = sx * (length / 2 + 0.02)
        for sy in (-1, 1):
            p.box(ex, sy * (w / 2 - t / 2), 1.05, 0.04, t + 0.02, 2.1, "frame")
        p.box(ex + sx * 0.42, -(w / 2 - t / 2), 1.05, 0.8, 0.03, 2.0, _glass())
        p.box(ex + sx * 0.42, -(w / 2 - t / 2), 2.06, 0.8, 0.04, 0.04, "frame")
        p.box(ex + sx * 0.42, -(w / 2 - t / 2), 0.03, 0.8, 0.04, 0.04, "frame")
        p.box(ex + sx * 0.8, -(w / 2 - t / 2), 1.05, 0.04, 0.04, 2.04, "frame")
    ex = -length / 2 - 0.012                                           # 入口門楣：狀態燈＋操作面板
    p.box(ex, 0, 2.2, 0.02, 0.5, 0.14, "plastic_black")
    p.sphere(ex - 0.03, 0, 2.2, 0.05, mat("status_" + "_".join("%d" % (c * 10) for c in lamp), lamp, emit=lamp), seg=10)
    p.box(ex, w / 2 - t / 2, 1.3, 0.02, 0.1, 0.16, "plastic_black")
    _screen_x(p, ex - 0.011, w / 2 - t / 2, 1.3, 0.07, 0.1, (0.2, 0.7, 0.95))
    obj = p.finish()
    c, s = math.cos(yaw), math.sin(yaw)
    for sy in (-1, 1):
        oy = sy * (w / 2 - t / 2)
        S.obstacles.append((x - oy * s, y + oy * c, yaw, length, t))
    for sx in (-1, 1):                                                 # 開啟的門扇
        ox, oy = sx * (length / 2 + 0.44), -(w / 2 - t / 2)
        S.obstacles.append((x + ox * c - oy * s, y + ox * s + oy * c, yaw, 0.8, 0.04))
    return obj


def _screen_x(p, cx, cy, cz, sy, sz, color=(0.1, 0.8, 0.5)):
    """朝本地 -X 的小螢幕。"""
    p.box(cx, cy, cz, 0.004, sy, sz, mat("inst_scr_%d%d%d" % tuple(int(c * 9) for c in color),
                                         tuple(c * 0.3 for c in color), emit=color))


def pass_box(S, x, y, yaw=0.0, w=0.7, d=0.6, h=0.7, z=0.95, name="PassBox"):
    """傳遞箱（嵌在隔間牆上，兩側各一扇玻璃門；穿牆方向為本地 Y）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    ss = _ss()
    p.box(0, 0, h / 2, w, d, h, ss)
    for sy in (-1, 1):
        p.box(0, sy * (d / 2 + 0.008), h / 2, w - 0.12, 0.016, h - 0.12, mat("glass_dark", (0.25, 0.35, 0.42), rough=0.08, alpha=0.55))
        p.box(w / 2 - 0.09, sy * (d / 2 + 0.03), h / 2, 0.025, 0.03, 0.2, "metal_dark")
        p.cyl(-w / 2 + 0.07, sy * (d / 2 + 0.012), h - 0.05, 0.018, 0.012,
              mat("status_2_9_3", (0.2, 0.9, 0.3), emit=(0.2, 0.9, 0.3)), seg=8, axis="Y")
    p.finish(obstacle=False)
    return p


def cleanroom_tool(S, x, y, yaw=0.0, w=2.0, d=1.1, h=1.9, kind="wet", lit="green", name="ProcessTool"):
    """無塵室製程機台（通用）：白色機殼、正面（本地 -Y）玻璃視窗、操作螢幕、載入埠與三色燈。
    kind：'wet' 濕製程檯（上半開放槽體＋排氣罩）、'tool' 封閉式機台（載入埠）、'oven' 烘箱／爐管（圓窗門）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    pw, ss = _pw(), _ss()
    p.box(0, 0, 0.05, w - 0.06, d - 0.06, 0.1, "metal_dark")
    p.box(0, 0, 0.1 + 0.4, w, d, 0.8, pw)                                     # 下機櫃
    for k in range(3):
        cx = -w / 2 + (k + 0.5) * w / 3
        p.box(cx, -d / 2 - 0.004, 0.5, w / 3 - 0.04, 0.008, 0.7, mat("panel_grey", (0.80, 0.82, 0.84), rough=0.45))
        p.box(cx + w / 6 - 0.07, -d / 2 - 0.014, 0.6, 0.02, 0.02, 0.14, "metal_dark")
    if kind == "wet":
        p.box(0, 0.02, 0.93, w, d - 0.04, 0.06, ss)                           # 檯面
        for k, c in enumerate(((0.35, 0.65, 0.85), (0.4, 0.8, 0.7), (0.35, 0.65, 0.85))):
            cx = -w / 2 + 0.38 + k * (w - 0.76) / 2
            p.box(cx, -0.05, 0.965, 0.42, 0.5, 0.012, mat("bath_%d" % k, c, rough=0.08, alpha=0.75))
            p.box(cx, -0.05, 0.975, 0.46, 0.54, 0.008, "metal_dark")
            p.box(cx, -0.05, 0.99, 0.2, 0.3, 0.1, mat("cassette", (0.92, 0.88, 0.70), rough=0.4, alpha=0.85))
        hz = h - 0.2 - 0.96                                                   # 檯面到排氣罩下緣
        p.box(0, d / 2 - 0.05, 0.96 + hz / 2, w - 0.12, 0.1, hz, pw)           # 背板
        for sx in (-1, 1):
            p.box(sx * (w / 2 - 0.03), 0, 0.96 + hz / 2, 0.06, d, hz, pw)
        p.box(0, 0, h - 0.1, w, d, 0.2, pw)                                    # 排氣罩
        p.box(0, -d / 2 + 0.01, 1.45, w - 0.12, 0.012, 0.5, _glass())          # 上拉門（半開）
        p.box(0, -d / 2 + 0.01, 1.2, w - 0.12, 0.03, 0.03, "frame")
        p.cyl(w / 4, 0.1, h + 0.2, 0.13, 0.4, ss, seg=14)                      # 排氣管
        _hmi(p, -w / 2 + 0.3, -d / 2 - 0.05, 1.55, w=0.3, h=0.22)
    elif kind == "oven":
        p.box(0, 0, 0.9 + (h - 0.9) / 2, w, d, h - 0.9, pw)
        for sx in (-1, 1):
            cx = sx * w / 4
            p.box(cx, -d / 2 - 0.01, 1.35, w / 2 - 0.16, 0.02, 0.7, ss)
            p.cyl(cx, -d / 2 - 0.022, 1.4, 0.16, 0.012, mat("glass_dark", (0.25, 0.35, 0.42), rough=0.08, alpha=0.55), seg=20, axis="Y")
            p.box(cx + sx * (w / 4 - 0.14), -d / 2 - 0.04, 1.35, 0.03, 0.04, 0.3, "metal_dark")
        _hmi(p, 0, -d / 2 - 0.05, 1.5, w=0.24, h=0.2, color=(0.95, 0.6, 0.15))
    else:
        p.box(0, 0.15, 0.9 + (h - 0.9) / 2, w, d - 0.3, h - 0.9, pw)           # 上機體
        p.box(0, -d / 2 + 0.15, 0.93, w, 0.3, 0.06, ss)                        # 載入平台
        p.box(0.2, -d / 2 + 0.31, 1.4, w - 0.7, 0.012, 0.7, _glass())
        for sx in (-1, 1):
            p.box(sx * 0.3 + 0.2, -d / 2 + 0.15, 1.06, 0.36, 0.26, 0.2, mat("cassette", (0.92, 0.88, 0.70), rough=0.4, alpha=0.85))
        _hmi(p, -w / 2 + 0.26, -d / 2 + 0.2, 1.5, w=0.32, h=0.24)
    _signal_tower(p, w / 2 - 0.14, d / 2 - 0.2, h, lit)
    p.finish(footprint=(w, d))
    return p


def laminar_bench(S, x, y, yaw=0.0, w=1.6, d=0.8, h=2.0, name="CleanBench"):
    """潔淨工作台（層流罩）：不鏽鋼檯面、兩側與背面玻璃、頂部風機濾網箱與燈。使用者在本地 -Y 側。"""
    p = Piece(S, name, x, y, yaw=yaw)
    ss, pw = _ss(), _pw()
    p.box(0, 0, 0.86, w, d, 0.04, ss)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (w / 2 - 0.03), sy * (d / 2 - 0.03), 0.42, 0.05, 0.05, 0.84, pw)
        p.box(sx * (w / 2 - 0.03), 0, 0.15, 0.04, d - 0.06, 0.04, pw)
        p.box(sx * (w / 2 - 0.012), 0, 1.28, 0.012, d - 0.04, 0.8, _glass())
        p.box(sx * (w / 2 - 0.03), d / 2 - 0.03, 1.28, 0.05, 0.05, 0.8, pw)
    p.box(0, d / 2 - 0.012, 1.28, w - 0.06, 0.012, 0.8, _glass())
    p.box(0, 0, h - 0.16, w, d, 0.32, pw)                                      # 風機濾網箱
    p.box(0, 0, h - 0.325, w - 0.16, d - 0.16, 0.012, mat("light_emit", (1, 0.97, 0.9), emit=(1, 0.95, 0.85)))
    p.box(0, -d / 2 - 0.004, h - 0.14, 0.3, 0.008, 0.12, "plastic_black")
    _screen(p, 0, -d / 2 - 0.009, h - 0.14, 0.24, 0.07, (0.2, 0.7, 0.95))
    p.finish(footprint=(w, d))
    return p


def stainless_table(S, x, y, yaw=0.0, w=1.8, d=0.8, h=0.85, shelf=True, name="SSTable"):
    """不鏽鋼工作桌（附下層板）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    ss = _ss()
    p.box(0, 0, h - 0.02, w, d, 0.04, ss)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.box(sx * (w / 2 - 0.04), sy * (d / 2 - 0.04), (h - 0.04) / 2, 0.04, 0.04, h - 0.04, ss)
    if shelf:
        p.box(0, 0, 0.2, w - 0.06, d - 0.06, 0.02, ss)
    p.finish(footprint=(w, d))
    return p


def wafer_box(p, cx, cy, cz, color=(0.92, 0.88, 0.70), s=1.0):
    """晶圓／零件傳送盒（半透明盒＋把手），加到既有 Piece 上；cz 為底面高度。"""
    p.box(cx, cy, cz + 0.11 * s, 0.26 * s, 0.24 * s, 0.22 * s, mat("carrier_%d%d%d" % tuple(int(c * 9) for c in color), color, rough=0.35, alpha=0.85))
    p.box(cx, cy, cz + 0.235 * s, 0.14 * s, 0.05 * s, 0.03 * s, "metal_dark")


def wire_shelf(S, x, y, yaw=0.0, w=1.2, d=0.5, h=1.8, levels=4, seed=0, name="WireShelf"):
    """不鏽鋼線架（無塵室儲物，正面朝本地 -Y）：各層放傳送盒與白色耗材盒。"""
    p = Piece(S, name, x, y, yaw=yaw)
    ss = _ss()
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.cyl(sx * (w / 2 - 0.02), sy * (d / 2 - 0.02), h / 2, 0.014, h, ss, seg=8)
    cols = ((0.92, 0.88, 0.70), (0.55, 0.75, 0.90), (0.92, 0.88, 0.70), (0.95, 0.60, 0.45))
    for k in range(levels):
        z = 0.15 + k * (h - 0.25) / (levels - 1)
        p.box(0, 0, z, w, d, 0.015, mat("wire_deck", (0.70, 0.72, 0.74), rough=0.35, metal=0.3))
        if k == levels - 1:
            continue
        n = 3
        for i in range(n):
            cx = -w / 2 + (i + 0.5) * w / n
            if (i + k + seed) % 3 == 2:
                p.box(cx, 0, z + 0.0075 + 0.09, 0.3, 0.34, 0.18, "plastic_white")
            else:
                wafer_box(p, cx, 0, z + 0.0075, cols[(i + 2 * k + seed) % 4])
    p.finish(footprint=(w, d))
    return p


def cleanroom_cart(S, x, y, yaw=0.0, w=0.9, d=0.5, h=0.9, name="CleanCart"):
    """不鏽鋼推車（兩層，載傳送盒；把手在本地 -X 端）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    ss = _ss()
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.cyl(sx * (w / 2 - 0.03), sy * (d / 2 - 0.03), h / 2 + 0.04, 0.014, h - 0.08, ss, seg=8)
            p.cyl(sx * (w / 2 - 0.03), sy * (d / 2 - 0.03), 0.04, 0.04, 0.03, "plastic_black", seg=10, axis="Y")
    for z in (0.22, h - 0.1):
        p.box(0, 0, z, w, d, 0.02, ss)
    p.box(-w / 2 - 0.06, 0, h + 0.02, 0.02, d - 0.04, 0.02, ss)
    for sy in (-1, 1):
        p.box(-w / 2 - 0.03, sy * (d / 2 - 0.03), h - 0.02, 0.08, 0.02, 0.1, ss)
    wafer_box(p, -0.2, 0, h - 0.09)
    wafer_box(p, 0.18, 0, h - 0.09, (0.55, 0.75, 0.90))
    wafer_box(p, 0.0, 0, 0.23, (0.95, 0.60, 0.45))
    p.finish(footprint=(w, d))
    return p


def shoe_rack(S, x, y, yaw=0.0, w=1.2, d=0.35, h=1.0, name="ShoeRack"):
    """無塵鞋櫃（開放格，正面朝本地 -Y）：白色無塵鞋成對擺放。"""
    p = Piece(S, name, x, y, yaw=yaw)
    pw = _pw()
    p.box(0, d / 2 - 0.01, h / 2, w, 0.02, h, pw)
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.01), 0, h / 2, 0.02, d, h, pw)
    rows = 4
    for k in range(rows + 1):
        z = 0.03 + k * (h - 0.06) / rows
        p.box(0, 0, z, w, d, 0.02, pw)
        if k < rows:
            for i in range(4):
                if (i + k) % 5 == 4:
                    continue
                cx = -w / 2 + (i + 0.5) * w / 4
                for s2 in (-1, 1):
                    p.box(cx + s2 * 0.055, -0.02, z + 0.05, 0.09, 0.26, 0.08,
                          mat("clean_shoe", (0.95, 0.95, 0.97), rough=0.5) if (i + k) % 3 else mat("clean_shoe_blue", (0.35, 0.55, 0.80), rough=0.5))
    p.finish(footprint=(w, d))
    return p


def sticky_mat(S, x, y, w=0.9, d=1.2, yaw=0.0, name="StickyMat"):
    """黏塵墊（藍色，貼地）。"""
    p = Piece(S, name, x, y, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.004, w + 0.08, d + 0.08, 0.006, "plastic_white")
    p.box(0, 0, 0.008, w, d, 0.004, mat("sticky_mat", (0.15, 0.40, 0.80), rough=0.25))
    p.finish(obstacle=False)
    return p


def return_grille(S, x, y, yaw=0.0, w=1.0, h=0.5, z=0.12, name="ReturnGrille"):
    """牆面低位回風口（百葉），正面朝本地 -Y，(x,y) 為牆面。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, -0.012, h / 2, w, 0.024, h, mat("grille_frame", (0.70, 0.72, 0.74), rough=0.4, metal=0.3))
    n = 7
    for k in range(n):
        p.box(0, -0.028, 0.05 + k * (h - 0.1) / (n - 1), w - 0.08, 0.012, 0.022, "metal_dark")
    p.finish(obstacle=False)
    return p


def ffu(S, x, y, w=1.2, d=1.2, light=True, name=None):
    """天花板風機濾網機組（FFU）：貼天花板下緣的濾網面＋邊框，light=True 時中央附燈條。
    物件名以 LightPanel_ 開頭，預覽與 viewer「隱藏天花板」時一併隱藏。"""
    p = Piece(S, name or "LightPanel_FFU_%02d" % S._next("ffu"), x, y, S.H, coll="LIGHTS")
    p.box(0, 0, -0.03, w, d, 0.06, mat("grille_frame", (0.70, 0.72, 0.74), rough=0.4, metal=0.3))
    p.box(0, 0, -0.062, w - 0.1, d - 0.1, 0.006, mat("ffu_filter", (0.86, 0.88, 0.90), rough=0.9))
    if light:
        p.box(0, 0, -0.068, w - 0.3, 0.1, 0.008, mat("light_emit", (1, 0.97, 0.9), emit=(1, 0.95, 0.85)))
    p.finish(obstacle=False)
    return p


def particle_counter(S, x, y, yaw=0.0, name="ParticleCounter"):
    """落地式微粒計數器（立柱＋採樣頭＋螢幕，螢幕朝本地 -Y）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.cyl(0, 0, 0.02, 0.2, 0.04, "metal_dark", seg=16)
    p.cyl(0, 0, 0.55, 0.025, 1.05, _ss(), seg=8)
    p.box(0, 0, 1.18, 0.3, 0.2, 0.24, _pw())
    _screen(p, 0, -0.103, 1.2, 0.22, 0.13, (0.1, 0.8, 0.5))
    p.cyl(0.08, 0, 1.38, 0.012, 0.16, _ss(), seg=6)
    p.cyl(0.08, 0, 1.47, 0.03, 0.03, _ss(), seg=10, r2=0.012)
    p.finish(footprint=(0.4, 0.4))
    return p


def ppe_dispenser(S, x, y, yaw=0.0, z=1.0, name="PPEDispenser"):
    """壁掛耗材盒架（手套、口罩、髮網、鞋套），正面朝本地 -Y，(x,y) 為牆面。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, -0.01, 0.35, 0.9, 0.02, 0.8, _pw())
    cols = ((0.55, 0.75, 0.90), (0.95, 0.95, 0.97), (0.60, 0.85, 0.75), (0.95, 0.95, 0.97))
    for k in range(4):
        cx, cz = (-0.22 if k % 2 == 0 else 0.22), (0.55 if k < 2 else 0.15)
        p.box(cx, -0.08, cz, 0.36, 0.13, 0.26, mat("ppe_box_%d" % k, cols[k], rough=0.6))
        p.box(cx, -0.146, cz, 0.18, 0.004, 0.08, "plastic_black")
    p.finish(obstacle=False)
    return p


def wall_mirror(S, x, y, yaw=0.0, w=0.7, h=1.7, z=0.25, name="Mirror"):
    """全身鏡（壁掛），正面朝本地 -Y，(x,y) 為牆面。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, -0.012, h / 2, w, 0.024, h, "metal")
    p.box(0, -0.026, h / 2, w - 0.06, 0.004, h - 0.06, mat("mirror", (0.82, 0.86, 0.88), rough=0.03, metal=1.0))
    p.finish(obstacle=False)
    return p


def waste_bin(S, x, y, color=(0.80, 0.82, 0.84), name="WasteBin"):
    """腳踏式垃圾桶。"""
    p = Piece(S, name, x, y)
    p.cyl(0, 0, 0.3, 0.17, 0.6, mat("bin_%d%d%d" % tuple(int(c * 9) for c in color), color, rough=0.4), seg=16)
    p.cyl(0, 0, 0.615, 0.18, 0.03, "metal_dark", seg=16)
    p.box(0, -0.2, 0.03, 0.12, 0.08, 0.03, "metal_dark")
    p.finish(footprint=(0.36, 0.36))
    return p


def hand_dryer(S, x, y, yaw=0.0, z=1.1, name="HandDryer"):
    """壁掛烘手機，正面朝本地 -Y，(x,y) 為牆面。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, -0.09, 0.15, 0.28, 0.18, 0.3, _pw())
    p.box(0, -0.12, -0.005, 0.2, 0.08, 0.01, "metal_dark")
    p.finish(obstacle=False)
    return p


def stepover_bench(S, x, y, yaw=0.0, w=2.4, d=0.4, h=0.45, name="StepOverBench"):
    """更衣跨越凳（不鏽鋼，分隔髒／淨區；坐著轉身跨到本地 +Y 側）。導航障礙取中央窄帶，讓坐下點貼近導航網格。"""
    p = Piece(S, name, x, y, yaw=yaw)
    ss = _ss()
    p.box(0, 0, h - 0.02, w, d, 0.04, ss)
    p.box(0, 0, (h - 0.04) / 2, w - 0.1, 0.05, h - 0.04, ss)
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.03), 0, (h - 0.04) / 2, 0.05, d - 0.06, h - 0.04, ss)
    p.finish(footprint=(w, 0.2))
    return p


# ---------------------------------------------------------------- 風機機艙組裝廠房（021 起）
NACELLE_BLUE = (0.16, 0.30, 0.46)


def _cast():
    return mat("cast_bluegrey", NACELLE_BLUE, rough=0.45, metal=0.3)


def _steel():
    return mat("machined_steel", (0.66, 0.67, 0.69), rough=0.28, metal=0.85)


def _gearbox(p, cx, cy, cz, s=1.0):
    """增速齒輪箱（軸向沿本地 X；cz 為軸心高度）：方形箱體＋前後圓筒段＋散熱鰭片＋油冷卻器。"""
    c = mat("gearbox_green", (0.20, 0.42, 0.36), rough=0.45, metal=0.25)
    p.box(cx, cy, cz, 0.70 * s, 0.78 * s, 0.74 * s, c)
    p.cyl(cx + 0.42 * s, cy, cz, 0.36 * s, 0.16 * s, c, seg=20, axis="X")
    p.cyl(cx - 0.40 * s, cy, cz + 0.12 * s, 0.22 * s, 0.12 * s, c, seg=16, axis="X")
    for k in range(4):
        p.box(cx - 0.24 * s + k * 0.16 * s, cy, cz + 0.39 * s, 0.03 * s, 0.6 * s, 0.05 * s, c)
    p.box(cx, cy + 0.44 * s, cz + 0.1 * s, 0.4 * s, 0.1 * s, 0.3 * s, "metal_dark")
    for sy in (-1, 1):    # 扭力臂
        p.box(cx + 0.1 * s, cy + sy * 0.47 * s, cz - 0.05 * s, 0.22 * s, 0.18 * s, 0.14 * s, _cast())


def _generator(p, cx, cy, cz, s=1.0, lugs=False):
    """發電機（軸向沿本地 X；cz 為軸心高度）：圓筒機殼＋冷卻肋＋頂部冷卻箱＋接線盒＋底腳。"""
    c = mat("generator_grey", (0.58, 0.61, 0.64), rough=0.4, metal=0.3)
    r, L = 0.36 * s, 1.0 * s
    p.cyl(cx, cy, cz, r, L, c, seg=24, axis="X")
    for k in range(5):
        p.cyl(cx - 0.36 * s + k * 0.18 * s, cy, cz, r + 0.02 * s, 0.03 * s, "metal_dark", seg=24, axis="X")
    p.cyl(cx + L / 2 + 0.03 * s, cy, cz, r * 0.8, 0.06 * s, "metal_dark", seg=20, axis="X")
    p.cyl(cx + L / 2 + 0.12 * s, cy, cz, 0.06 * s, 0.18 * s, _steel(), seg=12, axis="X")
    p.box(cx, cy, cz + r + 0.09 * s, 0.7 * s, 0.5 * s, 0.2 * s, "cabinet")
    p.box(cx - 0.1 * s, cy - r - 0.05 * s, cz + 0.05 * s, 0.3 * s, 0.12 * s, 0.24 * s, "metal_dark")
    for sx in (-1, 1):
        p.box(cx + sx * 0.32 * s, cy, cz - r - 0.02 * s, 0.14 * s, 0.74 * s, 0.08 * s, "metal_dark")
    if lugs:
        for sx in (-1, 1):
            p.cyl(cx + sx * 0.3 * s, cy, cz + r + 0.2 * s, 0.035 * s, 0.03 * s, _steel(), seg=10, axis="Y")


def nacelle_assembly(S, x, y, yaw=0.0, stage=1, generator=True, name="Nacelle"):
    """風機機艙組裝站上的機艙（中小型機組比例；長軸沿本地 X，輪轂端在 +X）。
    stage 1：組裝架＋主機架（底座）＋偏航軸承／偏航驅動；
    stage 2：再加主軸承座、主軸、輪轂法蘭、齒輪箱、煞車盤／聯軸器、（generator=True 時）發電機、機艙控制櫃；
    stage 3：再加玻纖機艙罩（側牆＋後段頂蓋，前段頂蓋未蓋以便檢查）與頂部氣象桅。
    導航障礙 4.0 × 2.0 m。"""
    p = Piece(S, name, x, y, yaw=yaw)
    yel = mat("safety_yellow", SAFETY_YELLOW)
    cast, steel = _cast(), _steel()
    # 組裝架：四支腳座＋縱橫樑
    for sx in (-1.35, 1.35):
        for sy in (-0.6, 0.6):
            p.box(sx, sy, 0.02, 0.36, 0.36, 0.04, "metal_dark")
            p.box(sx, sy, 0.24, 0.16, 0.16, 0.42, yel)
        p.box(sx, 0, 0.40, 0.14, 1.36, 0.10, yel)
    for sy in (-0.6, 0.6):
        p.box(0, sy, 0.18, 2.7, 0.08, 0.08, yel)
    # 主機架（鑄造底座）＋後機架（銲接樑）
    p.box(0.55, 0, 0.56, 2.0, 1.36, 0.22, cast)
    p.box(0.55, 0, 0.70, 1.7, 1.0, 0.06, cast)
    for sy in (-0.55, 0.55):
        p.box(-1.1, sy, 0.58, 1.5, 0.14, 0.18, cast)
    for sx in (-0.75, -1.3, -1.8):
        p.box(sx, 0, 0.56, 0.1, 1.1, 0.12, cast)
    # 偏航軸承＋偏航驅動
    p.cyl(0.7, 0, 0.38, 0.56, 0.14, steel, seg=32)
    p.cyl(0.7, 0, 0.30, 0.50, 0.04, "metal_dark", seg=32)
    for (dx, dy) in ((0.25, 0.52), (1.15, 0.52), (0.25, -0.52), (1.15, -0.52)):
        p.cyl(0.7 + (dx - 0.7), dy, 0.85, 0.075, 0.36, yel, seg=12)
        p.cyl(0.7 + (dx - 0.7), dy, 1.06, 0.06, 0.08, "metal_dark", seg=12)
    AX = 1.12   # 傳動軸心高度
    if stage >= 2:
        for bx in (1.25, 0.55):                       # 主軸承座
            p.box(bx, 0, 0.86, 0.26, 0.74, 0.3, cast)
            p.cyl(bx, 0, AX, 0.30, 0.26, cast, seg=20, axis="X")
        p.cyl(0.95, 0, AX, 0.15, 1.5, steel, seg=20, axis="X")       # 主軸
        p.cyl(1.76, 0, AX, 0.46, 0.10, steel, seg=28, axis="X")      # 輪轂法蘭
        p.cyl(1.82, 0, AX, 0.30, 0.03, "metal_dark", seg=24, axis="X")
        for k in range(12):
            a = k * math.pi / 6
            p.cyl(1.825, 0.39 * math.cos(a), AX + 0.39 * math.sin(a), 0.022, 0.03, "metal_dark", seg=6, axis="X")
        _gearbox(p, -0.25, 0, AX)
        p.box(-0.15, 0, 0.72, 0.5, 1.2, 0.06, cast)
        p.cyl(-0.78, 0, AX + 0.12, 0.24, 0.03, steel, seg=24, axis="X")   # 煞車盤
        p.box(-0.78, 0.2, AX + 0.2, 0.12, 0.14, 0.16, mat("brake_red", (0.75, 0.15, 0.12), rough=0.4))
        p.cyl(-0.9, 0, AX + 0.12, 0.07, 0.24, yel, seg=12, axis="X")        # 聯軸器
        # 發電機座
        for sx in (-1.18, -1.82):
            p.box(sx, 0, 0.70, 0.16, 0.9, 0.08, "metal_dark")
        if generator:
            _generator(p, -1.5, 0, AX + 0.12)
        # 機艙控制櫃（後段右舷）
        p.box(-0.55, -0.56, 1.12, 0.5, 0.2, 0.8, "cabinet")
        p.box(-0.55, -0.665, 1.25, 0.16, 0.01, 0.1, mat("hmi_cyan", (0.1, 0.4, 0.5), emit=(0.2, 0.7, 0.95)))
    if stage >= 3:
        shell = mat("nacelle_shell", (0.93, 0.94, 0.95), rough=0.3)
        z0, z1 = 0.62, 2.0
        p.boxc(-2.0, -0.9, z0, 1.55, 0.9, z0 + 0.04, shell)                 # 底板
        for sy in (-1, 1):
            p.boxc(-2.0, sy * 0.9 - 0.02, z0, 1.55, sy * 0.9 + 0.02, z1, shell)  # 側牆
        p.boxc(-2.02, -0.9, z0, -1.98, 0.9, z1, shell)                      # 後牆
        p.boxc(-2.0, -0.9, z1 - 0.04, -0.4, 0.9, z1, shell)                 # 後段頂蓋
        for sy in (-1, 1):                                                  # 前端圍框（留主軸開口）
            p.boxc(1.51, sy * 0.9, z0, 1.55, sy * 0.52, z1, shell)
        p.boxc(1.51, -0.52, 1.66, 1.55, 0.52, z1, shell)
        p.box(-1.2, 0.905 + 0.006, 1.35, 0.9, 0.012, 0.5, mat("vent_louver", (0.55, 0.57, 0.60), rough=0.5))  # 側通風百葉
        p.box(-1.2, -0.905 - 0.006, 1.35, 0.9, 0.012, 0.5, mat("vent_louver", (0.55, 0.57, 0.60), rough=0.5))
        p.box(0.2, 0.923, 1.3, 2.2, 0.006, 0.12, mat("stripe_teal", (0.10, 0.50, 0.52), rough=0.4))  # 色帶（無文字）
        p.box(0.2, -0.923, 1.3, 2.2, 0.006, 0.12, mat("stripe_teal", (0.10, 0.50, 0.52), rough=0.4))
        p.cyl(-1.7, 0.5, z1 + 0.14, 0.02, 0.28, "metal", seg=8)             # 氣象桅（風速／風向計）
        p.box(-1.7, 0.5, z1 + 0.27, 0.04, 0.3, 0.02, "metal")
        p.cyl(-1.7, 0.63, z1 + 0.31, 0.035, 0.04, "plastic_black", seg=10)
        p.box(-1.7, 0.37, z1 + 0.31, 0.12, 0.015, 0.05, "plastic_black")
    p.finish(footprint=(4.0, 2.0))
    return p


def bridge_crane(S, x, y, y0, y1, x0=0.6, x1=None, hook_z=2.0, z_rail=2.84, load=None, pendant=(-0.2, 1.35), name="Crane"):
    """懸掛式單樑天車（低淨高廠房用）。軌道沿 X 貼南北牆（y0、y1），大車（主樑）在 x、小車在 y，吊鉤底約在 hook_z。
    產生三個物件方便程式做動畫：<name>Runway（軌道＋牆托架）、<name>Bridge（主樑＋端樑，原點在 (x,0)）、
    <name>Trolley（小車＋吊鉤＋鋼索＋吊掛物，原點在 (x,y)）。load="generator" 時吊著一台發電機。
    天車皆在 z ≥ 1.3 m，不列為導航障礙。"""
    x1 = S.W - 0.6 if x1 is None else x1
    yel = mat("safety_yellow", SAFETY_YELLOW)
    rw = Piece(S, name + "Runway", 0, 0, coll="FURNITURE")
    for ry, sgn in ((y0, -1), (y1, 1)):
        rw.boxc(x0, ry - 0.06, z_rail, x1, ry + 0.06, z_rail + 0.14, "metal_dark")
        rw.boxc(x0, ry - 0.09, z_rail - 0.012, x1, ry + 0.09, z_rail, "metal_dark")
        n = int((x1 - x0) / 2.4)
        for k in range(n + 1):
            bx = x0 + 0.2 + k * (x1 - x0 - 0.4) / n
            wy = ry + sgn * 0.26
            rw.boxc(bx - 0.05, min(ry, wy), z_rail + 0.02, bx + 0.05, max(ry, wy), z_rail + 0.12, "metal_dark")
        for ex in (x0, x1):      # 止擋
            rw.box(ex, ry, z_rail - 0.07, 0.06, 0.12, 0.12, mat("brake_red", (0.75, 0.15, 0.12), rough=0.4))
    rw.finish(obstacle=False)
    br = Piece(S, name + "Bridge", x, 0, coll="FURNITURE")
    zb0, zb1 = z_rail - 0.30, z_rail - 0.04
    br.boxc(-0.11, y0 - 0.1, zb0, 0.11, y1 + 0.1, zb1, yel)
    br.boxc(-0.14, y0 - 0.1, zb0 - 0.02, 0.14, y1 + 0.1, zb0, yel)
    for ry in (y0, y1):
        br.box(0, ry, z_rail - 0.07, 0.7, 0.2, 0.13, yel)
        for sx in (-1, 1):
            br.cyl(sx * 0.26, ry, z_rail + 0.07 + 0.05, 0.06, 0.05, "metal_dark", seg=12, axis="Y")
        br.box(0.42, ry, z_rail - 0.07, 0.16, 0.14, 0.12, "metal_dark")     # 走行馬達
    k = 0
    yy = y0 + 0.5
    while yy < y1 - 0.4:      # 主樑側面黑色警示段
        if k % 2 == 0:
            br.box(0, yy, (zb0 + zb1) / 2, 0.224, 0.25, 0.1, "plastic_black")
        yy += 0.5
        k += 1
    br.finish(obstacle=False)
    tr = Piece(S, name + "Trolley", x, y, coll="FURNITURE")
    zt = zb0 - 0.02
    tr.box(0, 0, zt - 0.08, 0.5, 0.42, 0.16, "metal_dark")
    tr.cyl(0, 0, zt - 0.2, 0.09, 0.4, mat("hoist_orange", (0.90, 0.46, 0.10), rough=0.4), seg=14, axis="X")
    tr.box(0.3, 0, zt - 0.2, 0.14, 0.16, 0.16, "metal_dark")
    hb = hook_z + 0.2          # 吊鉤滑車中心
    for sx in (-0.05, 0.05):
        tr.cyl(sx, 0, (zt - 0.28 + hb) / 2, 0.008, max(0.02, zt - 0.28 - hb), "metal_dark", seg=6)
    tr.box(0, 0, hb, 0.2, 0.08, 0.18, yel)
    tr.cyl(0, 0, hb, 0.07, 0.085, "plastic_black", seg=12, axis="Y")
    tr.cyl(0, 0, hook_z + 0.06, 0.02, 0.12, _steel(), seg=8)
    tr.cyl(0, 0, hook_z, 0.05, 0.03, _steel(), seg=12, axis="Y")
    # 控制吊盒（垂到 1.3 m）
    px, py = pendant
    tr.box(px / 2, py / 2, zt - 0.02, abs(px) + 0.04, abs(py) + 0.04, 0.02, "metal_dark")
    tr.cyl(px, py, (zt + 1.42) / 2, 0.006, zt - 1.42, "plastic_black", seg=6)
    tr.box(px, py, 1.36, 0.07, 0.05, 0.2, yel)
    if load == "generator":
        gz = hook_z - 0.74
        _generator(tr, 0, 0, gz, lugs=True)
        sling = mat("sling_blue", (0.15, 0.35, 0.75), rough=0.7)
        for sx in (-1, 1):
            _beam(tr, (0, 0, hook_z), (sx * 0.3, 0, gz + 0.56), 0.022, sling)
    tr.finish(obstacle=False)
    return rw, br, tr


def rolling_platform(S, x, y, yaw=0.0, w=1.6, d=0.8, h=0.8, name="WorkPlatform"):
    """附輪工作平台（組裝登高用）：平台板在高度 h，-X 端設階梯，外側（本地 -Y）與 +X 端有護欄，內側朝機台開放。"""
    p = Piece(S, name, x, y, yaw=yaw)
    yel = mat("safety_yellow", SAFETY_YELLOW)
    deck = mat("checker_plate", (0.45, 0.47, 0.50), rough=0.5, metal=0.5)
    dw = w - 0.5                      # 平台板長度（+X 側）
    cxd = w / 2 - dw / 2
    p.box(cxd, 0, h - 0.02, dw, d, 0.04, deck)
    for sx in (cxd - dw / 2 + 0.04, cxd + dw / 2 - 0.04):
        for sy in (-1, 1):
            p.box(sx, sy * (d / 2 - 0.04), (h - 0.04) / 2 + 0.04, 0.05, 0.05, h - 0.12, yel)
            p.cyl(sx, sy * (d / 2 - 0.04), 0.045, 0.045, 0.04, "plastic_black", seg=10, axis="Y")
    p.box(cxd, 0, 0.14, dw - 0.08, d - 0.08, 0.04, yel)
    n = max(2, int(round(h / 0.2)) - 1)
    for k in range(n):                # 階梯
        zz = h * (k + 1) / (n + 1)
        xx = -w / 2 + 0.07 + (0.5 - 0.1) * k / max(1, n - 1)
        p.box(xx, 0, zz, 0.2, d - 0.1, 0.03, deck)
    for sy in (-1, 1):
        _beam(p, (-w / 2, sy * (d / 2 - 0.03), 0.02), (cxd - dw / 2, sy * (d / 2 - 0.03), h - 0.04), 0.04, yel)
    # 護欄：外側與 +X 端
    for sx in (cxd - dw / 2 + 0.04, cxd + dw / 2 - 0.04):
        p.box(sx, -d / 2 + 0.03, h + 0.5, 0.035, 0.035, 1.0, yel)
    p.box(cxd + dw / 2 - 0.04, d / 2 - 0.03, h + 0.5, 0.035, 0.035, 1.0, yel)
    for zz in (h + 0.5, h + 1.0):
        p.box(cxd, -d / 2 + 0.03, zz, dw, 0.035, 0.035, yel)
        p.box(cxd + dw / 2 - 0.04, 0, zz, 0.035, d - 0.06, 0.035, yel)
    p.finish(footprint=(w, d))
    return p


def hub_on_stand(S, x, y, yaw=0.0, name="RotorHub"):
    """待裝的輪轂（球形鑄件，三個葉片法蘭朝外，主軸法蘭面朝下）放在運輸架上。"""
    p = Piece(S, name, x, y, yaw=yaw)
    yel = mat("safety_yellow", SAFETY_YELLOW)
    cast, steel = _cast(), _steel()
    p.box(0, 0, 0.06, 1.3, 1.3, 0.12, yel)
    p.cyl(0, 0, 0.17, 0.46, 0.1, steel, seg=28)
    p.sphere(0, 0, 0.78, 0.6, cast, sz=0.95, seg=20)
    for k in range(3):
        a = k * 2 * math.pi / 3 + math.pi / 2
        c, s = math.cos(a), math.sin(a)
        from mathutils import Matrix as Mx
        import bmesh as _bm
        for (r, L, off, m) in ((0.40, 0.3, 0.52, cast), (0.43, 0.05, 0.69, steel)):
            res = _bm.ops.create_cone(p.bm, cap_ends=True, cap_tris=False, segments=24, radius1=r, radius2=r, depth=L)
            T = Mx.Translation((c * off, s * off, 0.78)) @ Mx.Rotation(a, 4, "Z") @ Mx.Rotation(R(90), 4, "Y")
            _bm.ops.transform(p.bm, matrix=T, verts=res["verts"])
            p._tag(res["verts"], m)
    p.cyl(0, 0, 1.36, 0.2, 0.05, steel, seg=16)
    p.finish(footprint=(1.5, 1.5))
    return p


def component_pallet(S, x, y, yaw=0.0, kind="gearbox", name="ComponentPallet"):
    """棧板上的大型待裝件：kind = gearbox（齒輪箱）/ generator（發電機）/ shaft（主軸，置於 V 型托架）/ cover（玻纖罩板疊放）。"""
    w, d = (2.0, 1.0) if kind in ("shaft", "cover") else (1.4, 1.1)
    p = Piece(S, name, x, y, yaw=yaw)
    wood = mat("pallet_wood", (0.62, 0.48, 0.30), rough=0.85)
    for sy in (-1, 0, 1):
        p.box(0, sy * (d / 2 - 0.05), 0.05, w, 0.1, 0.1, wood)
    n = int(w / 0.2)
    for i in range(n + 1):
        p.box(-w / 2 + 0.06 + i * (w - 0.12) / n, 0, 0.112, 0.11, d, 0.024, wood)
    z = 0.125
    if kind == "gearbox":
        p.box(0, 0, z + 0.05, 0.9, 0.9, 0.1, "metal_dark")
        _gearbox(p, 0, 0, z + 0.1 + 0.38)
    elif kind == "generator":
        _generator(p, 0, 0, z + 0.44)
    elif kind == "shaft":
        for sx in (-0.55, 0.55):
            p.box(sx, 0, z + 0.12, 0.12, 0.6, 0.24, wood)
        p.cyl(0, 0, z + 0.34, 0.15, 1.6, _steel(), seg=20, axis="X")
        p.cyl(0.84, 0, z + 0.34, 0.42, 0.1, _steel(), seg=28, axis="X")
        p.cyl(-0.4, 0, z + 0.34, 0.2, 0.3, _cast(), seg=20, axis="X")
    else:
        shell = mat("nacelle_shell", (0.93, 0.94, 0.95), rough=0.3)
        for k in range(4):
            p.box(0.03 * (k % 2), 0, z + 0.05 + k * 0.11, w - 0.1, d - 0.08, 0.05, shell)
            p.box(0.03 * (k % 2), 0, z + 0.1 + k * 0.11, 0.1, d - 0.2, 0.05, wood)
    p.finish(footprint=(w, d))
    return p


def cable_reel(S, x, y, yaw=0.0, r=0.5, w=0.55, name="CableReel"):
    """電纜盤（木製盤面＋黑色電纜，軸向沿本地 X），置於止滑楔上。"""
    p = Piece(S, name, x, y, yaw=yaw)
    wood = mat("pallet_wood", (0.62, 0.48, 0.30), rough=0.85)
    for sx in (-1, 1):
        p.cyl(sx * (w / 2 - 0.02), 0, r, r, 0.04, wood, seg=24, axis="X")
    p.cyl(0, 0, r, r * 0.72, w - 0.08, "plastic_black", seg=20, axis="X")
    p.cyl(0, 0, r, 0.05, w + 0.06, "metal_dark", seg=10, axis="X")
    for sy in (-1, 1):
        p.box(0, sy * 0.3, 0.04, w, 0.14, 0.08, wood)
    p.finish(footprint=(w, 2 * r))
    return p


def torque_cart(S, x, y, yaw=0.0, name="TorqueCart"):
    """液壓扭力扳手台車：油壓泵浦＋壓力錶＋油管＋扳手頭，正面朝本地 -Y。"""
    p = Piece(S, name, x, y, yaw=yaw)
    blue = mat("pump_blue", (0.12, 0.30, 0.62), rough=0.4, metal=0.2)
    p.box(0, 0, 0.16, 0.6, 0.45, 0.03, "metal_dark")
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.cyl(sx * 0.24, sy * 0.17, 0.06, 0.06, 0.04, "plastic_black", seg=10, axis="X")
    p.box(-0.08, 0.02, 0.36, 0.34, 0.3, 0.36, blue)
    p.cyl(-0.08, 0.02, 0.6, 0.07, 0.12, "metal_dark", seg=12)
    p.cyl(-0.08, -0.14, 0.62, 0.05, 0.02, "plastic_white", seg=14, axis="Y")
    p.box(0.2, 0, 0.24, 0.16, 0.3, 0.12, _steel())
    p.cyl(0.2, -0.1, 0.33, 0.045, 0.07, _steel(), seg=6)
    _beam(p, (-0.02, 0.1, 0.5), (0.2, 0.1, 0.3), 0.02, "plastic_black")
    for sx in (-1, 1):
        p.box(sx * 0.29, 0.21, 0.55, 0.025, 0.025, 0.8, "metal")
    p.box(0, 0.21, 0.94, 0.6, 0.03, 0.03, "metal")
    p.finish(footprint=(0.6, 0.45))
    return p


def beacon_post(S, x, y, h=2.2, lit="green", name="BeaconPost"):
    """落地式站別狀態燈柱：細柱＋三色警示燈，燈頂約在高度 h（配合 STATUS 錨點）。"""
    p = Piece(S, name, x, y, coll="PROPS")
    p.cyl(0, 0, 0.01, 0.14, 0.02, "metal_dark", seg=14)
    p.cyl(0, 0, (h - 0.42) / 2, 0.02, h - 0.42, "metal", seg=8)
    _signal_tower(p, 0, 0, h - 0.42 - 0.02, lit=lit)
    p.finish(obstacle=False)
    return p


# ---------------------------------------------------------------- 控制室／SCADA 中控（022 起）
def scada_wall(S, x, y, yaw=0.0, cols=5, rows=2, tw=1.6, th=0.9, z=0.85, name="ScadaWall"):
    """風場 SCADA 拼接螢幕牆，正面朝本地 -Y（(x,y) 為背面中心）。需 cols ≥ 5、rows = 2。
    上排中央三格合併為「風場總覽圖」（風機圖示依狀態上色＋陣列電纜＋海上變電站＋輸出電纜），
    其餘各格：風花圖、警報清單、出力趨勢／預測、單線圖、總出力儀表、機組狀態矩陣、海象。皆為發光色塊，無文字、無商標。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    W, H = cols * tw, rows * th
    base = mat("vw_base", (0.02, 0.05, 0.10), emit=(0.01, 0.035, 0.08))
    sea = mat("scada_sea", (0.02, 0.08, 0.13), emit=(0.01, 0.06, 0.11))
    cs = {"g": mat("vw_green", (0.1, 0.8, 0.4), emit=(0.08, 0.75, 0.35)),
          "a": mat("vw_amber", (0.9, 0.6, 0.1), emit=(0.9, 0.55, 0.08)),
          "r": mat("vw_red", (0.9, 0.2, 0.15), emit=(0.9, 0.15, 0.1)),
          "b": mat("vw_blue", (0.2, 0.6, 0.95), emit=(0.15, 0.55, 0.95)),
          "w": mat("vw_white", (0.8, 0.9, 1.0), emit=(0.6, 0.75, 0.9)),
          "d": mat("scada_dim", (0.10, 0.22, 0.32), emit=(0.05, 0.16, 0.26))}
    p.box(0, -0.04, H / 2, W + 0.12, 0.08, H + 0.12, "plastic_black")
    yf = -0.083

    def E(u, v, su, sv, c, ry=0.0, lift=0.0):   # u,v 為牆面座標（左下為 -W/2, 0）
        p.box(u, yf - 0.004 - lift, v, su, 0.004, sv, cs[c], ry=ry)

    def line(u0, v0, u1, v1, c, t=0.012):
        L = math.hypot(u1 - u0, v1 - v0)
        E((u0 + u1) / 2, (v0 + v1) / 2, L, t, c, ry=-math.atan2(v1 - v0, u1 - u0))

    def turbine(u, v, c, s=1.0, phase=0.0):
        E(u, v + 0.055 * s, 0.012 * s, 0.11 * s, "w")                      # 塔架
        for k in range(3):                                                # 三葉片
            a = phase + k * 2.0944
            E(u + 0.045 * s * math.cos(a), v + 0.11 * s + 0.045 * s * math.sin(a), 0.09 * s, 0.014 * s, c, ry=-a, lift=0.002)
        E(u, v + 0.11 * s, 0.028 * s, 0.028 * s, c, lift=0.004)            # 輪轂（狀態色）

    for i in range(cols):
        for j in range(rows):
            u0, v0 = -W / 2 + i * tw, j * th
            overview = (j == rows - 1 and 1 <= i <= cols - 2)
            p.box(u0 + tw / 2, yf, v0 + th / 2, tw - 0.03, 0.006, th - 0.03, sea if overview else base)
            if overview:
                continue
            E(u0 + 0.33, v0 + th - 0.11, 0.42, 0.045, "w")                  # 標題列
            if j == rows - 1 and i == 0:          # 風花圖：8 方位徑向長條
                cu, cv = u0 + tw / 2, v0 + 0.36
                for k, L in enumerate((0.10, 0.16, 0.27, 0.20, 0.09, 0.07, 0.12, 0.08)):
                    a = k * math.pi / 4
                    line(cu + 0.03 * math.cos(a), cv + 0.03 * math.sin(a), cu + (0.03 + L) * math.cos(a), cv + (0.03 + L) * math.sin(a),
                         "b" if L < 0.2 else "g", t=0.045)
                E(cu, cv, 0.04, 0.04, "w", lift=0.002)
                for k in range(4):
                    E(u0 + 0.18 + k * 0.1, v0 + 0.08, 0.07, 0.03, "d")
            elif j == rows - 1:                   # 警報清單
                pat = "raagggbg"
                for k in range(6):
                    vv = v0 + th - 0.24 - k * 0.095
                    E(u0 + 0.16, vv, 0.07, 0.055, pat[k])
                    E(u0 + 0.26 + (0.9 - 0.11 * (k % 3)) / 2, vv, 0.9 - 0.11 * (k % 3), 0.04, "d" if k > 1 else "w")
                    E(u0 + tw - 0.2, vv, 0.14, 0.04, "d")
            elif i == 0:                          # 出力趨勢（綠）與預測（琥珀）
                ys = (0.22, 0.26, 0.33, 0.30, 0.41, 0.47, 0.44, 0.55, 0.58, 0.52)
                fc = (0.25, 0.28, 0.30, 0.36, 0.40, 0.44, 0.49, 0.52, 0.55, 0.57)
                for k in range(9):
                    ua, ub = u0 + 0.20 + k * 0.135, u0 + 0.20 + (k + 1) * 0.135
                    line(ua, v0 + ys[k], ub, v0 + ys[k + 1], "g", t=0.022)
                    line(ua, v0 + fc[k], ub, v0 + fc[k + 1], "a", t=0.012)
                E(u0 + tw / 2, v0 + 0.12, tw - 0.3, 0.008, "d")
                E(u0 + 0.15, v0 + 0.38, 0.008, 0.52, "d")
            elif i == 1:                          # 單線圖：匯流排＋饋線＋斷路器＋變壓器
                E(u0 + tw / 2, v0 + 0.56, tw - 0.3, 0.02, "w")
                for k in range(6):
                    uu = u0 + 0.25 + k * 0.22
                    E(uu, v0 + 0.37, 0.012, 0.38, "b")
                    E(uu, v0 + 0.44, 0.055, 0.055, "r" if k == 4 else "g", lift=0.002)
                    E(uu, v0 + 0.16, 0.08, 0.06, "d" if k == 4 else "b")
                E(u0 + tw / 2, v0 + 0.64, 0.012, 0.14, "w")
                E(u0 + tw / 2, v0 + 0.68, 0.09, 0.07, "a", lift=0.002)
            elif i == cols - 2:                   # 機組狀態矩陣
                pat = "ggggaggggggrgggggbgggggg"
                for k in range(24):
                    E(u0 + 0.20 + (k % 8) * 0.17, v0 + 0.16 + (k // 8) * 0.17, 0.12, 0.12, pat[k])
            elif i == cols - 1:                   # 海象：浪高長條＋風速線
                for k, hh in enumerate((0.18, 0.22, 0.30, 0.36, 0.33, 0.27, 0.21, 0.16, 0.14)):
                    E(u0 + 0.20 + k * 0.15, v0 + 0.12 + hh / 2, 0.09, hh, "b")
                    E(u0 + 0.20 + k * 0.15, v0 + 0.46 + hh * 0.5, 0.12, 0.025, "a" if hh > 0.3 else "g")
            else:                                 # 總出力儀表：大橫條＋三個小指標
                E(u0 + tw / 2, v0 + 0.50, tw - 0.34, 0.12, "d")
                E(u0 + 0.17 + (tw - 0.34) * 0.36, v0 + 0.50, (tw - 0.34) * 0.72, 0.12, "g", lift=0.002)
                for k, c in enumerate("gba"):
                    E(u0 + 0.36 + k * 0.44, v0 + 0.24, 0.34, 0.18, "d")
                    E(u0 + 0.36 + k * 0.44, v0 + 0.20, 0.26, 0.05, c, lift=0.002)
    # ---- 風場總覽圖（上排中央合併區）
    ua, ub, vb = -W / 2 + tw, W / 2 - tw, (rows - 1) * th
    span = ub - ua
    E(ua + 0.33, vb + th - 0.11, 0.42, 0.045, "w")
    ssu, ssv = ub - 0.42, vb + 0.42                                       # 海上變電站
    E(ssu, ssv, 0.16, 0.12, "a", lift=0.004)
    line(ssu + 0.08, ssv, ub - 0.03, ssv - 0.12, "a", t=0.02)              # 輸出電纜
    nx, ny = 8, 3
    status = "ggggggggggagggggrgggbggg"
    for r in range(ny):
        vv = vb + 0.10 + r * 0.22
        xs = [ua + 0.30 + c * (span - 1.25) / (nx - 1) + (0.07 if r % 2 else 0.0) for c in range(nx)]
        line(xs[0], vv + 0.004, xs[-1], vv + 0.004, "b", t=0.008)          # 陣列電纜（串接）
        line(xs[-1], vv + 0.004, ssu - 0.08, ssv, "b", t=0.008)
        for c in range(nx):
            turbine(xs[c], vv, status[r * nx + c], s=1.0, phase=0.5 + 0.7 * c + 1.3 * r)
    p.finish(obstacle=False)
    return p


def annunciator_panel(S, x, y, yaw=0.0, cols=6, rows=5, cw=0.16, ch=0.11, z=1.15, lit=None, name="Annunciator"):
    """壁掛式警報窗（annunciator）：cols×rows 個燈窗＋下方確認／復歸／測試按鈕，正面朝本地 -Y。
    lit={(col,row): 'r'|'a'|'g'} 指定亮起的窗格，其餘為熄滅的乳白窗。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    w, h = cols * cw + 0.10, rows * ch + 0.26
    p.box(0, -0.05, h / 2, w, 0.10, h, "metal_dark")
    off = mat("annun_off", (0.72, 0.72, 0.66), rough=0.35)
    cm = {"r": mat("annun_red", (0.9, 0.15, 0.1), emit=(0.9, 0.12, 0.08)),
          "a": mat("annun_amber", (0.95, 0.65, 0.1), emit=(0.95, 0.6, 0.08)),
          "g": mat("annun_green", (0.15, 0.8, 0.3), emit=(0.12, 0.75, 0.3))}
    lit = lit if lit is not None else {(1, 4): "r", (4, 3): "a", (2, 2): "a", (0, 0): "g", (5, 0): "g"}
    for i in range(cols):
        for j in range(rows):
            m = cm.get(lit.get((i, j)), off)
            p.box(-w / 2 + 0.05 + (i + 0.5) * cw, -0.103, 0.20 + (j + 0.5) * ch, cw - 0.02, 0.006, ch - 0.02, m)
    for k, c in enumerate(((0.9, 0.75, 0.1), (0.15, 0.4, 0.85), (0.85, 0.85, 0.85))):
        p.cyl(-0.18 + k * 0.18, -0.11, 0.09, 0.032, 0.03, mat("annun_btn_%d" % k, c, rough=0.3), seg=12, axis="Y")
    p.finish(obstacle=False)
    return p


def control_cabinet(S, x, y, yaw=0.0, w=0.8, d=0.6, h=2.1, kind="plc", name="ControlCabinet"):
    """落地式控制盤櫃（RTU／PLC／通訊／保護電驛盤），正面朝本地 -Y。
    kind: plc（操作螢幕＋指示燈＋選擇開關）、relay（多層保護電驛面板）、comm（玻璃門＋網通設備燈號）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    body = mat("panel_grey", (0.74, 0.76, 0.75), rough=0.45, metal=0.2)
    p.box(0, 0, 0.05, w, d, 0.10, "metal_dark")
    p.box(0, 0, 0.10 + (h - 0.10) / 2, w, d, h - 0.10, body)
    yf = -d / 2
    p.box(0, yf - 0.008, 0.10 + (h - 0.10) / 2, w - 0.06, 0.016, h - 0.16, mat("panel_door", (0.80, 0.82, 0.81), rough=0.4, metal=0.2))
    p.box(w / 2 - 0.08, yf - 0.03, 1.05, 0.03, 0.03, 0.16, "metal_dark")                    # 把手
    for k in range(5):
        p.box(0, yf - 0.018, 0.22 + k * 0.035, w - 0.3, 0.006, 0.012, "metal_dark")          # 通風百葉
    lamp = {"g": mat("led_green", (0.1, 0.9, 0.3), emit=(0.1, 0.9, 0.3)),
            "r": mat("annun_red", (0.9, 0.15, 0.1), emit=(0.9, 0.12, 0.08)),
            "a": mat("annun_amber", (0.95, 0.65, 0.1), emit=(0.95, 0.6, 0.08)),
            "b": mat("led_blue", (0.2, 0.5, 1.0), emit=(0.2, 0.5, 1.0))}
    if kind == "plc":
        p.box(0, yf - 0.02, 1.48, 0.36, 0.02, 0.26, "plastic_black")
        _screen(p, 0, yf - 0.031, 1.48, 0.32, 0.22, (0.2, 0.7, 0.95))
        for k, c in enumerate("ggarg"):
            p.cyl(-0.24 + k * 0.12, yf - 0.02, 1.80, 0.022, 0.02, lamp[c], seg=10, axis="Y")
        for k in range(4):
            p.cyl(-0.18 + k * 0.12, yf - 0.025, 1.20, 0.025, 0.03, "plastic_black", seg=10, axis="Y")
            p.box(-0.18 + k * 0.12, yf - 0.042, 1.20, 0.012, 0.01, 0.045, "plastic_white", ry=(k - 1.5) * 0.5)
        p.cyl(0.26, yf - 0.03, 0.92, 0.035, 0.04, mat("estop_red", (0.85, 0.08, 0.06), rough=0.35), seg=12, axis="Y")
    elif kind == "relay":
        for r in range(4):
            zc = 0.62 + r * 0.36
            for k in range(3):
                ux = -0.22 + k * 0.22
                p.box(ux, yf - 0.02, zc, 0.18, 0.02, 0.28, "plastic_black")
                _screen(p, ux, yf - 0.031, zc + 0.07, 0.13, 0.08, (0.3, 0.85, 0.5))
                for q, c in enumerate("gga" if (r + k) % 4 else "grg"):
                    p.box(ux - 0.045 + q * 0.045, yf - 0.032, zc - 0.05, 0.022, 0.004, 0.022, lamp[c])
    else:
        p.box(0, yf - 0.02, 1.15, w - 0.16, 0.012, 1.55, mat("glass_dark", (0.10, 0.14, 0.17), rough=0.08, alpha=0.55))
        for r in range(7):
            zc = 0.50 + r * 0.21
            p.box(0, yf + 0.03, zc, w - 0.2, 0.05, 0.13, "metal_dark")
            for q in range(8):
                p.box(-0.22 + q * 0.055, yf + 0.002, zc + 0.02, 0.02, 0.004, 0.02, lamp["g" if (q + r) % 5 else "a"])
            p.box(0.22, yf + 0.002, zc - 0.03, 0.06, 0.004, 0.02, lamp["b"])
    p.finish(footprint=(w, d))
    return p


def radio_base(S, x, y, yaw=0.0, z=0.74, name="RadioBase"):
    """桌上型無線電基地台（通用海事／對講機型式）：主機＋頻道顯示＋旋鈕＋手持麥克風＋喇叭＋短天線。面板朝本地 -Y。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.055, 0.30, 0.22, 0.11, "metal_dark")
    _screen(p, -0.05, -0.112, 0.07, 0.14, 0.045, (0.95, 0.6, 0.1))
    for k in range(2):
        p.cyl(0.07 + k * 0.05, -0.12, 0.07, 0.016, 0.02, "plastic_black", seg=10, axis="Y")
    p.box(0.20, -0.02, 0.02, 0.06, 0.09, 0.04, "plastic_black")                 # 手持麥克風
    p.box(0.20, -0.02, 0.045, 0.045, 0.06, 0.012, "metal")
    p.box(-0.26, 0.0, 0.07, 0.14, 0.12, 0.14, "plastic_black")                  # 外接喇叭
    p.box(-0.26, -0.061, 0.07, 0.11, 0.004, 0.11, "metal")
    p.cyl(0.11, 0.08, 0.26, 0.006, 0.30, "metal", seg=6)                       # 天線
    p.finish(obstacle=False)
    return p


def hotline_phone(S, x, y, yaw=0.0, z=0.74, color=(0.78, 0.10, 0.08), name="HotlinePhone"):
    """調度熱線電話（紅色話機＋話筒），鍵盤面朝本地 -Y。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    m = mat("phone_%d%d%d" % tuple(int(c * 9) for c in color), color, rough=0.35)
    p.box(0, 0, 0.025, 0.17, 0.21, 0.05, m)
    p.box(-0.05, 0.0, 0.065, 0.05, 0.20, 0.035, m)                              # 話筒
    p.box(0.03, -0.03, 0.052, 0.08, 0.10, 0.006, "plastic_white")               # 按鍵區
    p.finish(obstacle=False)
    return p


def digital_clock(S, x, y, yaw=0.0, z=2.3, n=3, name="ClockBar"):
    """壁掛數位時鐘列（n 個時區顯示窗），以發光七段式色塊示意，正面朝本地 -Y。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    cw = 0.46
    w = n * cw + 0.06
    p.box(0, -0.025, 0.09, w, 0.05, 0.18, "plastic_black")
    seg = mat("clock_seg", (0.95, 0.25, 0.1), emit=(0.95, 0.22, 0.08))
    for k in range(n):
        u0 = -w / 2 + 0.03 + k * cw
        for q, uu in enumerate((0.07, 0.15, 0.27, 0.35)):
            p.box(u0 + uu, -0.052, 0.10, 0.05, 0.004, 0.09, seg)
        for vv in (0.08, 0.12):
            p.box(u0 + 0.21, -0.052, vv, 0.014, 0.004, 0.014, seg)
        p.box(u0 + cw / 2 - 0.02, -0.052, 0.025, 0.2, 0.004, 0.012, "plastic_white")
    p.finish(obstacle=False)
    return p


def logbook(S, x, y, yaw=0.0, z=0.9, name="Logbook"):
    """攤開的值班日誌＋筆＋一疊檔案夾（放在矮櫃或桌面）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.box(0, 0, 0.012, 0.44, 0.30, 0.024, mat("book_cover", (0.12, 0.22, 0.40), rough=0.6))
    for sx in (-1, 1):
        p.box(sx * 0.108, 0, 0.027, 0.20, 0.27, 0.006, "paper")
    p.box(0.16, -0.05, 0.034, 0.012, 0.14, 0.01, "plastic_black", rz=0.5)
    for k, c in enumerate(((0.75, 0.2, 0.15), (0.15, 0.45, 0.25), (0.85, 0.65, 0.15))):
        p.box(0.42 + k * 0.075, 0.02, 0.16, 0.06, 0.26, 0.32, mat("binder_%d" % k, c, rough=0.6))
    p.finish(obstacle=False)
    return p


# ---------------------------------------------------------------- 教室／培訓室（023 起）
def training_table(S, x, y, yaw=0.0, w=1.6, d=0.6, h=0.74, top="desk_white", lamp=(0.2, 0.9, 0.3), name="TrainingTable"):
    """雙人培訓桌（T 型腳、前擋板、走線孔蓋；學員坐在 -Y 側面向 +Y）。lamp：桌面前緣的小型狀態指示燈顏色（None 不放）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h - 0.0125, w, d, 0.025, top)
    p.box(0, 0, h - 0.027, w - 0.1, d - 0.1, 0.004, "desk_leg")
    for sx in (-1, 1):
        lx = sx * (w / 2 - 0.12)
        p.box(lx, 0, 0.015, 0.06, d - 0.06, 0.03, "desk_leg")
        p.box(lx, 0.02, (h - 0.025) / 2, 0.05, 0.08, h - 0.05, "desk_leg")
    p.box(0, d / 2 - 0.06, h - 0.22, w - 0.3, 0.015, 0.34, "desk_leg")           # 前擋板
    for sx in (-1, 1):
        p.box(sx * w / 4, d / 2 - 0.09, h + 0.002, 0.14, 0.06, 0.004, "plastic_black")  # 走線孔蓋
    if lamp:
        p.cyl(0, d / 2 - 0.09, h + 0.02, 0.03, 0.04, "metal_dark", seg=10)
        p.sphere(0, d / 2 - 0.09, h + 0.055, 0.028,
                 mat("status_" + "_".join("%d" % (c * 10) for c in lamp), lamp, emit=lamp), seg=8)
    p.finish(footprint=(w, d))
    return p


def flipchart(S, x, y, yaw=0.0, name="Flipchart"):
    """三腳架海報夾（翻頁白板紙），紙面朝 -Y。"""
    p = Piece(S, name, x, y, yaw=yaw, coll="PROPS")
    p.box(0, -0.02, 1.35, 0.7, 0.025, 1.0, "metal")
    p.box(0, -0.036, 1.33, 0.64, 0.008, 0.9, "paper")
    p.box(0, -0.04, 1.80, 0.66, 0.03, 0.05, "metal_dark")
    p.box(0, -0.06, 0.86, 0.6, 0.06, 0.02, "metal_dark")
    for sx in (-1, 1):
        p.box(sx * 0.33, -0.12, 0.92, 0.025, 0.025, 1.86, "metal_dark", rz=0.0)
    p.box(0, 0.28, 0.9, 0.025, 0.025, 1.84, "metal_dark")
    p.box(0, 0.08, 1.2, 0.03, 0.42, 0.02, "metal_dark")
    for k, c in enumerate(((0.8, 0.1, 0.1), (0.1, 0.3, 0.8), (0.1, 0.6, 0.2))):
        p.cyl(-0.15 + 0.15 * k, -0.06, 0.885, 0.012, 0.11, mat("marker_%d" % k, c), seg=8, axis="X")
    p.finish(footprint=(0.7, 0.6))
    return p


def wall_clock(S, x, y, yaw=0.0, z=2.45, r=0.17, name="WallClock"):
    """壁掛圓鐘，鐘面朝 -Y（yaw=0 時貼北牆）。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    p.cyl(0, -0.02, 0, r, 0.04, "metal_dark", seg=24, axis="Y")
    p.cyl(0, -0.042, 0, r - 0.02, 0.004, "whiteboard", seg=24, axis="Y")
    p.box(0, -0.046, 0.05, 0.012, 0.004, 0.11, "plastic_black")
    p.box(0.035, -0.046, 0.0, 0.08, 0.004, 0.012, "plastic_black")
    p.finish(obstacle=False)
    return p


# ---------------------------------------------------------------- 醫院護理站（024 起）
HOSP_TEAL = (0.16, 0.55, 0.56)
HOSP_MINT = (0.70, 0.86, 0.82)


def _hm(name, rgb, **kw):
    return mat("hosp_" + name, rgb, **kw)


def nurse_counter(S, x, y, yaw=0.0, w=3.0, d=0.8, h_low=0.76, h_high=1.08, name="NurseCounter"):
    """護理站櫃台段：訪客側（本地 -Y）為高檯面 h_high 的前板＋檯緣，工作側（本地 +Y）為 h_low 的書寫桌面；
    前板下緣一條青綠飾帶（無文字）。(x,y) 為整段中心，footprint = w×d。"""
    p = Piece(S, name, x, y, yaw=yaw)
    body = _hm("counter_body", (0.93, 0.93, 0.91), rough=0.45)
    top = _hm("counter_top", (0.80, 0.68, 0.52), rough=0.4)
    p.box(0, -d / 2 + 0.15, h_high / 2, w, 0.3, h_high, body)                    # 前板
    p.box(0, -d / 2 + 0.13, h_high + 0.015, w + 0.04, 0.38, 0.03, top)          # 高檯面
    p.box(0, -d / 2 - 0.002, 0.12, w - 0.02, 0.006, 0.08, _hm("teal", HOSP_TEAL, rough=0.4))
    p.box(0, -d / 2 - 0.003, 0.62, w - 0.3, 0.006, 0.02, _hm("mint", HOSP_MINT))
    p.box(0, 0.15, h_low - 0.015, w - 0.02, d - 0.3, 0.03, top)                  # 工作桌面
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.02), 0.15, (h_low - 0.03) / 2, 0.04, d - 0.32, h_low - 0.03, body)
    p.box(0, d / 2 - 0.25, 0.42, w - 0.1, 0.02, 0.5, _hm("counter_modesty", (0.85, 0.86, 0.85)))
    p.finish(footprint=(w, d))
    return p


def hospital_bed(S, x, y, yaw=0.0, L=2.1, W=1.0, backrest=25, name="HospitalBed"):
    """病床：床頭在本地 +Y，附床頭／床尾板、可收側欄、床墊、枕頭、蓋被、四輪；床背抬起 backrest 度。"""
    p = Piece(S, name, x, y, yaw=yaw)
    frame = _hm("bed_frame", (0.70, 0.72, 0.74), rough=0.35, metal=0.4)
    pl = _hm("bed_panel", (0.88, 0.90, 0.91), rough=0.4)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.cyl(sx * (W / 2 - 0.08), sy * (L / 2 - 0.12), 0.06, 0.06, 0.05, "plastic_black", seg=10, axis="X")
            p.box(sx * (W / 2 - 0.08), sy * (L / 2 - 0.12), 0.2, 0.04, 0.04, 0.24, frame)
    p.box(0, 0, 0.36, W - 0.1, L - 0.2, 0.08, frame)
    p.box(0, -0.25, 0.47, W - 0.06, L * 0.62, 0.14, _hm("mattress", (0.55, 0.72, 0.85), rough=0.7))
    # 抬起的床背（繞本地 X 旋轉 → 以多個階梯盒近似）
    a = math.radians(backrest)
    seg_l = L * 0.36
    cy0 = L / 2 - 0.12 - seg_l
    for k in range(4):
        t = (k + 0.5) / 4
        p.box(0, cy0 + math.cos(a) * seg_l * t, 0.47 + math.sin(a) * seg_l * t, W - 0.06, seg_l / 4 + 0.02, 0.14,
              _hm("mattress", (0.55, 0.72, 0.85), rough=0.7))
    p.box(0, cy0 + math.cos(a) * seg_l * 0.72, 0.62 + math.sin(a) * seg_l * 0.72, W * 0.6, 0.3, 0.12,
          _hm("pillow", (0.96, 0.96, 0.95), rough=0.8))
    p.box(0, -0.45, 0.56, W - 0.02, L * 0.5, 0.06, _hm("blanket", (0.82, 0.88, 0.92), rough=0.85))
    p.box(0, -0.66, 0.595, W - 0.02, 0.35, 0.02, _hm("blanket_band", HOSP_TEAL, rough=0.85))
    p.box(0, L / 2 - 0.03, 0.72, W, 0.05, 0.6, pl)                                # 床頭板
    p.box(0, -L / 2 + 0.03, 0.62, W, 0.05, 0.42, pl)                              # 床尾板
    p.box(0, -L / 2 - 0.005, 0.72, W * 0.5, 0.01, 0.12, _hm("bed_ctrl", (0.25, 0.3, 0.35)))
    for sx in (-1, 1):
        p.box(sx * (W / 2 + 0.01), 0.35, 0.72, 0.03, 0.7, 0.24, pl)              # 頭側欄（升起）
        p.box(sx * (W / 2 + 0.01), -0.45, 0.48, 0.03, 0.7, 0.05, frame)            # 尾側欄（收下）
    p.finish(footprint=(W + 0.06, L))
    return p


def bed_headwall(S, x, y, yaw=0.0, w=1.6, name="Headwall"):
    """床頭設備帶（壁掛，面朝本地 -Y）：醫療氣體出口、插座、閱讀燈、護理呼叫鈕。"""
    p = Piece(S, name, x, y, yaw=yaw, coll="PROPS")
    p.box(0, -0.04, 1.55, w, 0.08, 0.32, _hm("headwall", (0.90, 0.92, 0.92), rough=0.4))
    p.box(0, -0.081, 1.72, w, 0.004, 0.025, _hm("teal", HOSP_TEAL, rough=0.4))
    cols = ((0.15, 0.55, 0.25), (0.92, 0.92, 0.92), (0.95, 0.80, 0.10), (0.20, 0.35, 0.80))
    for k, c in enumerate(cols):
        p.cyl(-w / 2 + 0.2 + k * 0.16, -0.085, 1.5, 0.035, 0.02, _hm("gas_%d" % k, c), seg=12, axis="Y")
    for k in range(3):
        p.box(w / 2 - 0.5 + k * 0.14, -0.083, 1.5, 0.08, 0.006, 0.06, "plastic_white")
    p.box(0, -0.1, 1.85, 0.5, 0.12, 0.05, "plastic_white")
    p.box(0, -0.1, 1.823, 0.44, 0.1, 0.004, _hm("reading_light", (1, 0.95, 0.85), emit=(1, 0.92, 0.8)))
    p.cyl(w / 2 - 0.12, -0.085, 1.6, 0.025, 0.02, _hm("call_btn", (0.9, 0.2, 0.15), emit=(0.9, 0.2, 0.1)), seg=10, axis="Y")
    p.finish(obstacle=False)
    return p


def bedside_monitor(S, x, y, yaw=0.0, name="VitalsMonitor"):
    """生理監視器（附輪立架）：螢幕面朝本地 -Y，以發光波形條表示心電圖／血氧／呼吸（無文字）。"""
    p = Piece(S, name, x, y, yaw=yaw, coll="PROPS")
    for k in range(5):
        a = k * 2 * math.pi / 5
        p.box(0.14 * math.cos(a), 0.14 * math.sin(a), 0.04, 0.28, 0.03, 0.025, "metal_dark", rz=a)
    p.cyl(0, 0, 0.7, 0.018, 1.3, "metal", seg=8)
    p.box(0, 0.03, 1.42, 0.36, 0.08, 0.28, "plastic_white")
    p.box(0, -0.012, 1.43, 0.31, 0.004, 0.22, _hm("monitor_bg", (0.02, 0.03, 0.04), rough=0.2))
    for k, c in enumerate(((0.2, 0.95, 0.3), (0.2, 0.8, 0.95), (0.95, 0.85, 0.2))):
        z = 1.5 - k * 0.065
        for j in range(6):
            hz = 0.012 + (0.03 if (j + k) % 3 == 1 and k == 0 else 0.006 * ((j * 7 + k) % 3))
            p.box(-0.12 + j * 0.035, -0.015, z, 0.03, 0.002, hz, _hm("wave_%d" % k, c, emit=c))
        p.box(0.11, -0.015, z, 0.05, 0.002, 0.035, _hm("wave_%d" % k, c, emit=c))
    p.finish(obstacle=False)
    return p


def iv_pole(S, x, y, name="IVPole"):
    """點滴架：五爪附輪底座、立桿、掛勾與點滴袋、輸液幫浦。"""
    p = Piece(S, name, x, y, coll="PROPS")
    for k in range(5):
        a = k * 2 * math.pi / 5
        p.box(0.13 * math.cos(a), 0.13 * math.sin(a), 0.04, 0.26, 0.025, 0.02, "metal", rz=a)
    p.cyl(0, 0, 1.0, 0.012, 1.95, "metal", seg=8)
    p.box(0, 0, 1.97, 0.3, 0.015, 0.015, "metal")
    for sx in (-1, 1):
        p.box(sx * 0.1, 0, 1.82, 0.12, 0.012, 0.18, _hm("iv_bag", (0.85, 0.92, 0.95), rough=0.1, alpha=0.6))
        p.cyl(sx * 0.1, 0, 1.68, 0.004, 0.12, "plastic_white", seg=6)
    p.box(0, 0.06, 1.15, 0.14, 0.1, 0.18, "plastic_white")
    p.box(0, 0.009, 1.18, 0.09, 0.002, 0.05, _hm("pump_scr", (0.2, 0.7, 0.95), emit=(0.2, 0.7, 0.95)))
    p.finish(obstacle=False)
    return p


def overbed_table(S, x, y, yaw=0.0, w=0.8, d=0.4, h=0.9, name="OverbedTable"):
    """床上桌（C 型底座，桌面懸臂朝本地 -X）。"""
    p = Piece(S, name, x, y, yaw=yaw, coll="PROPS")
    p.box(w / 2 - 0.05, 0, 0.03, 0.08, d + 0.1, 0.04, "metal_dark")
    p.box(w / 2 - 0.05, 0, h / 2, 0.05, 0.05, h, "metal")
    p.box(0, 0, h, w, d, 0.025, _hm("counter_top", (0.80, 0.68, 0.52), rough=0.4))
    p.cyl(-0.2, 0, h + 0.06, 0.035, 0.11, _hm("cup", (0.95, 0.95, 0.95)), seg=10)
    p.finish(obstacle=False)
    return p


def privacy_curtain(S, x0, y0, x1, y1, z0=0.35, z1=2.75, folds=None, obstacle=True, name="Curtain"):
    """隔簾：沿軸向線段（(x0,y0)-(x1,y1)）的皺褶布簾＋天花板軌道（掛到 S.H）。上方 0.4 m 為網眼段。"""
    horiz = abs(x1 - x0) >= abs(y1 - y0)
    L = abs(x1 - x0) if horiz else abs(y1 - y0)
    p = Piece(S, name, min(x0, x1), min(y0, y1), coll="PROPS")
    n = folds or max(3, int(L / 0.16))
    cloth = _hm("curtain", (0.62, 0.80, 0.80), rough=0.9)
    mesh = _hm("curtain_mesh", (0.9, 0.92, 0.92), rough=0.9, alpha=0.55)
    seg = L / n
    for k in range(n):
        c = (k + 0.5) * seg
        off = 0.035 if k % 2 else -0.035
        rz = 0.45 if k % 2 else -0.45
        for (za, zb, m) in ((z0, z1 - 0.4, cloth), (z1 - 0.4, z1, mesh)):
            if horiz:
                p.box(c, off, (za + zb) / 2, seg * 1.12, 0.012, zb - za, m, rz=rz)
            else:
                p.box(off, c, (za + zb) / 2, 0.012, seg * 1.12, zb - za, m, rz=rz)
    if horiz:
        p.box(L / 2, 0, S.H - 0.03, L + 0.1, 0.04, 0.03, "metal")
    else:
        p.box(0, L / 2, S.H - 0.03, 0.04, L + 0.1, 0.03, "metal")
    p.finish(obstacle=False)
    if obstacle:
        if horiz:
            S.obstacles.append((min(x0, x1) + L / 2, y0, 0.0, L, 0.08))
        else:
            S.obstacles.append((x0, min(y0, y1) + L / 2, 0.0, 0.08, L))
    return p


def med_dispensing_cabinet(S, x, y, yaw=0.0, w=1.0, d=0.6, h=1.9, name="MedDispenser"):
    """自動化藥品調劑櫃（通用型）：上段觸控螢幕與指紋／條碼讀取，中下段彩色抽屜格與狀態燈。正面朝本地 -Y。"""
    p = Piece(S, name, x, y, yaw=yaw)
    p.box(0, 0, h / 2, w, d, h, _hm("disp_body", (0.88, 0.89, 0.90), rough=0.4))
    p.box(0, -d / 2 - 0.004, h - 0.08, w, 0.01, 0.1, _hm("teal", HOSP_TEAL, rough=0.4))
    p.box(-0.15, -d / 2 - 0.03, 1.38, 0.36, 0.05, 0.26, "plastic_black")
    p.box(-0.15, -d / 2 - 0.056, 1.38, 0.32, 0.002, 0.22, _hm("disp_scr", (0.1, 0.4, 0.6), emit=(0.15, 0.55, 0.85)))
    p.box(0.25, -d / 2 - 0.02, 1.36, 0.14, 0.04, 0.1, "metal_dark")
    p.box(0.25, -d / 2 - 0.041, 1.38, 0.06, 0.002, 0.03, _hm("scan_red", (0.9, 0.15, 0.1), emit=(0.9, 0.1, 0.1)))
    cols = ((0.30, 0.55, 0.85), (0.90, 0.90, 0.88), (0.95, 0.75, 0.25), (0.90, 0.90, 0.88), (0.45, 0.70, 0.45))
    for r in range(5):
        z = 1.12 - r * 0.21
        for c in range(3):
            cx = -w / 2 + (c + 0.5) * w / 3
            p.box(cx, -d / 2 - 0.006, z, w / 3 - 0.03, 0.012, 0.18, _hm("drawer_%d" % ((r + c) % 5), cols[(r + c) % 5]))
            lit = (0.2, 0.9, 0.3) if (r * 3 + c) % 4 else (0.95, 0.7, 0.1)
            p.box(cx + w / 6 - 0.05, -d / 2 - 0.014, z + 0.06, 0.02, 0.004, 0.02, _hm("led_%d" % ((r * 3 + c) % 4 == 0), lit, emit=lit))
    p.finish(footprint=(w, d))
    return p


def med_cart(S, x, y, yaw=0.0, w=0.75, d=0.5, h=1.0, laptop=True, name="MedCart"):
    """給藥車／行動護理工作車：彩色抽屜、側掛垃圾桶、推把；laptop=True 時頂部有筆電與掃碼槍。推把在本地 +Y。"""
    p = Piece(S, name, x, y, yaw=yaw)
    body = _hm("cart_body", (0.90, 0.91, 0.92), rough=0.4)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.cyl(sx * (w / 2 - 0.06), sy * (d / 2 - 0.06), 0.045, 0.04, 0.035, "plastic_black", seg=10, axis="X")
    p.box(0, 0, 0.12 + (h - 0.16) / 2, w, d, h - 0.16, body)
    p.box(0, 0, h - 0.02, w + 0.04, d + 0.04, 0.04, _hm("teal", HOSP_TEAL, rough=0.4))
    cols = ((0.30, 0.55, 0.85), (0.95, 0.75, 0.25), (0.45, 0.70, 0.45), (0.85, 0.40, 0.35), (0.30, 0.55, 0.85))
    for k in range(5):
        z = 0.22 + k * 0.15
        p.box(0, -d / 2 - 0.006, z, w - 0.06, 0.012, 0.13, _hm("drawer_c%d" % k, cols[k]))
        p.box(0, -d / 2 - 0.016, z + 0.03, 0.2, 0.012, 0.015, "metal")
    p.box(0, d / 2 + 0.06, h - 0.05, w - 0.1, 0.025, 0.025, "metal")
    for sx in (-1, 1):
        p.box(sx * (w / 2 - 0.08), d / 2 + 0.04, h - 0.05, 0.02, 0.06, 0.02, "metal")
    p.box(w / 2 + 0.08, 0, h * 0.55, 0.12, 0.25, 0.3, _hm("bin_yellow", (0.95, 0.80, 0.15)))
    if laptop:
        p.box(0, 0.02, h + 0.008, 0.32, 0.22, 0.016, "metal")
        p.box(0, 0.13, h + 0.115, 0.32, 0.012, 0.21, "metal_dark")
        p.box(0.25, -0.1, h + 0.03, 0.05, 0.12, 0.05, "plastic_black")
    p.finish(footprint=(w + 0.2, d + 0.1))
    return p


def emergency_cart(S, x, y, yaw=0.0, w=0.8, d=0.55, h=1.05, name="EmergencyCart"):
    """急救車：紅色抽屜車、頂部除顫器、側掛氧氣瓶、背板（CPR 板）。正面朝本地 -Y。"""
    p = Piece(S, name, x, y, yaw=yaw)
    red = _hm("ecart_red", (0.78, 0.14, 0.12), rough=0.4)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.cyl(sx * (w / 2 - 0.07), sy * (d / 2 - 0.07), 0.05, 0.045, 0.04, "plastic_black", seg=10, axis="X")
    p.box(0, 0, 0.12 + (h - 0.16) / 2, w, d, h - 0.16, red)
    p.box(0, 0, h - 0.02, w + 0.04, d + 0.04, 0.04, "plastic_black")
    for k in range(5):
        z = 0.22 + k * 0.16
        p.box(0, -d / 2 - 0.006, z, w - 0.06, 0.012, 0.14, _hm("ecart_drawer", (0.86, 0.22, 0.18), rough=0.4))
        p.box(0, -d / 2 - 0.016, z + 0.03, 0.26, 0.012, 0.015, "metal")
    p.box(0.08, 0.02, h + 0.1, 0.36, 0.28, 0.16, _hm("defib", (0.95, 0.75, 0.15)))
    p.box(0.08, -0.12, h + 0.12, 0.2, 0.004, 0.08, _hm("defib_scr", (0.2, 0.9, 0.4), emit=(0.2, 0.9, 0.4)))
    p.cyl(-w / 2 - 0.07, 0, 0.65, 0.06, 0.6, _hm("oxygen", (0.92, 0.92, 0.92), metal=0.3), seg=12)
    p.cyl(-w / 2 - 0.07, 0, 0.99, 0.025, 0.08, _hm("o2_top", (0.15, 0.55, 0.25)), seg=10)
    p.box(0, d / 2 + 0.02, h + 0.25, w * 0.8, 0.02, 0.5, _hm("cpr_board", (0.95, 0.62, 0.15)))
    p.finish(footprint=(w + 0.2, d + 0.05))
    return p


def wheelchair(S, x, y, yaw=0.0, name="Wheelchair"):
    """輪椅（人坐向本地 +Y）：兩大後輪、前小輪、座墊、椅背、扶手、腳踏。"""
    p = Piece(S, name, x, y, yaw=yaw)
    frame = _hm("wc_frame", (0.62, 0.64, 0.66), rough=0.35, metal=0.5)
    seat = _hm("wc_seat", (0.12, 0.18, 0.24), rough=0.8)
    for sx in (-1, 1):
        p.cyl(sx * 0.33, -0.12, 0.3, 0.30, 0.03, "plastic_black", seg=24, axis="X")
        p.cyl(sx * 0.35, -0.12, 0.3, 0.26, 0.01, frame, seg=24, axis="X")
        p.cyl(sx * 0.22, 0.28, 0.08, 0.08, 0.03, "plastic_black", seg=12, axis="X")
        p.box(sx * 0.24, 0.05, 0.3, 0.025, 0.55, 0.025, frame)
        p.box(sx * 0.24, -0.2, 0.68, 0.025, 0.025, 0.55, frame)
        p.box(sx * 0.27, 0.0, 0.68, 0.05, 0.36, 0.04, seat)
        p.box(sx * 0.12, 0.42, 0.12, 0.14, 0.12, 0.015, frame)
        p.box(sx * 0.2, 0.36, 0.22, 0.02, 0.02, 0.25, frame)
    p.box(0, 0.02, 0.48, 0.44, 0.42, 0.05, seat)
    p.box(0, -0.2, 0.72, 0.44, 0.03, 0.4, seat)
    p.finish(footprint=(0.66, 0.8, 0, 0.05))
    return p


def wall_dispenser(S, x, y, yaw=0.0, z=1.2, kind="sanitizer", name="Dispenser"):
    """壁掛小設備（面朝本地 -Y）：kind=sanitizer 乾洗手、gloves 手套盒架、sharps 尖銳物收集盒。"""
    p = Piece(S, name, x, y, z, yaw=yaw, coll="PROPS")
    if kind == "sanitizer":
        p.box(0, -0.05, 0, 0.12, 0.1, 0.24, "plastic_white")
        p.box(0, -0.101, 0.04, 0.08, 0.004, 0.05, _hm("sanit_win", (0.55, 0.80, 0.85), rough=0.1))
        p.box(0, -0.09, -0.1, 0.06, 0.05, 0.02, "metal_dark")
    elif kind == "gloves":
        p.box(0, -0.06, 0, 0.42, 0.12, 0.26, "metal")
        for k, c in enumerate(((0.35, 0.55, 0.9), (0.6, 0.45, 0.85), (0.92, 0.92, 0.92))):
            p.box(-0.14 + k * 0.14, -0.065, 0.0, 0.12, 0.1, 0.22, _hm("glove_%d" % k, c))
    else:
        p.box(0, -0.07, 0, 0.26, 0.14, 0.3, _hm("sharps", (0.92, 0.80, 0.15)))
        p.box(0, -0.07, 0.16, 0.27, 0.15, 0.03, _hm("sharps_lid", (0.85, 0.20, 0.15)))
    p.finish(obstacle=False)
    return p


def linen_cart(S, x, y, yaw=0.0, w=0.8, d=0.5, h=1.0, name="LinenCart"):
    """布巾車：不鏽鋼框、兩個布袋（乾淨藍／污衣黃）。"""
    p = Piece(S, name, x, y, yaw=yaw)
    frame = _hm("lc_frame", (0.72, 0.74, 0.76), rough=0.3, metal=0.4)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.cyl(sx * (w / 2 - 0.04), sy * (d / 2 - 0.04), h / 2 + 0.03, 0.012, h - 0.06, frame, seg=6)
            p.cyl(sx * (w / 2 - 0.04), sy * (d / 2 - 0.04), 0.04, 0.035, 0.03, "plastic_black", seg=8, axis="X")
    p.box(0, 0, h, w, d, 0.02, frame)
    p.box(-w / 4, 0, h * 0.6, w / 2 - 0.04, d - 0.06, h * 0.72, _hm("bag_blue", (0.35, 0.55, 0.80), rough=0.9))
    p.box(w / 4, 0, h * 0.6, w / 2 - 0.04, d - 0.06, h * 0.72, _hm("bag_yellow", (0.92, 0.82, 0.30), rough=0.9))
    p.finish(footprint=(w, d))
    return p
