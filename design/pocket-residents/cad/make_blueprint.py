# ポケット住人（仮） 図面 v1 の生成。寸法は pocket_residents.scad と同じ値。
import sys, math
P = dict(pocket_w=30, pocket_h=30, pocket_v=6, pocket_t=7, nfc_d=20, nfc_clear=0.5, nfc_y=13, nfc_z=2.0, nfc_t=0.8,
         slot_w=14.3, slot_depth=5, slot_z0=1.85, slot_z1=5.15, tab_w=14, tab_l=4.8, tab_t=3,
         torso_w=16, torso_h=5, torso_z0=0.5, torso_z1=6.5, head_d=18, head_t=7, head_y=42,
         hand_d=5, hand_x=6.5, hole_d=2.2, peg_d=2.0, eye_x=3.6, eye_y=43, mouth_y=38.5, hole_depth=2.0,
         ring_x=-16.5, ring_y=31.5, ring_d=7, ring_hole=3.5, ring_t=3)
INK = "#1F3A5F"; DIM = "#C0392B"; HID = "#7F8C8D"; BG = "#F7FAFD"
o = []
def T(x, y, s, size=14, anchor="start", w="normal", fill=INK):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{w}" fill="{fill}">{s}</text>')
def L(x1, y1, x2, y2, c=INK, w=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}/>')
def C(cx, cy, r, c=INK, w=1.6, dash=None, fill="none"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" stroke="{c}" stroke-width="{w}" fill="{fill}"{d}/>')
def R(x, y, w, h, c=INK, sw=1.6, dash=None, fill="none"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<rect x="{min(x,x+w):.1f}" y="{min(y,y+h):.1f}" width="{abs(w):.1f}" height="{abs(h):.1f}" stroke="{c}" stroke-width="{sw}" fill="{fill}"{d}/>')
def PL(pts, c=INK, w=1.6, dash=None, fill="none"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{c}" stroke-width="{w}" fill="{fill}"{d}/>')
def dimV(x, y1, y2, label, side=1):
    L(x, y1, x, y2, DIM, 1.2); 
    for y in (y1, y2): L(x - 5, y, x + 5, y, DIM, 1.2)
    T(x + side * 8, (y1 + y2) / 2 + 5, label, 13, "start" if side > 0 else "end", fill=DIM)
def dimH(y, x1, x2, label, up=True):
    L(x1, y, x2, y, DIM, 1.2)
    for x in (x1, x2): L(x, y - 5, x, y + 5, DIM, 1.2)
    T((x1 + x2) / 2, y - 8 if up else y + 20, label, 13, "middle", fill=DIM)

W, H = 1800, 1250
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="IPAPGothic">')
o.append(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
o.append(f'<rect x="20" y="20" width="{W-40}" height="{H-40}" fill="none" stroke="{INK}" stroke-width="3"/>')
T(44, 70, "ポケット住人（仮） 共通パーツ 設計図 v1", 32, w="bold")
T(44, 100, "単位：mm ／ 縮尺：図ごとに記載 ／ 3D データ：cad/pocket_residents.scad（寸法は変数で変更可） ／ 2026-12-11", 15, fill=HID)

# ---------- 正面図 ----------
s = 9; ox, oy = 330, 660          # 原点 = ポケット下端の先端
X = lambda x: ox + x * s; Y = lambda y: oy - y * s
T(70, 150, "① 正面図（組み立て状態） 縮尺 9:1", 20, w="bold")
pw, ph, pv = P["pocket_w"], P["pocket_h"], P["pocket_v"]
PL([(X(-pw/2), Y(pv)), (X(-pw/2), Y(ph)), (X(pw/2), Y(ph)), (X(pw/2), Y(pv)), (X(0), Y(0))], fill="#DCE8F5")
PL([(X(-pw/2+2.2), Y(pv+1.2)), (X(-pw/2+2.2), Y(ph-2.2)), (X(pw/2-2.2), Y(ph-2.2)), (X(pw/2-2.2), Y(pv+1.2)), (X(0), Y(2.6))], c=INK, w=1, dash="6 4")
C(X(P["ring_x"]), Y(P["ring_y"]), P["ring_d"]/2*s, fill="#DCE8F5"); C(X(P["ring_x"]), Y(P["ring_y"]), P["ring_hole"]/2*s, fill=BG)
C(X(0), Y(P["nfc_y"]), (P["nfc_d"]+P["nfc_clear"])/2*s, HID, 1.4, "8 5")
T(X(0), Y(P["nfc_y"]) + 5, "NFC（内部）", 14, "middle", fill=HID)
R(X(-P["slot_w"]/2), Y(ph), P["slot_w"]*s, P["slot_depth"]*s, HID, 1.4, "8 5")
R(X(-P["torso_w"]/2), Y(ph + P["torso_h"]), P["torso_w"]*s, P["torso_h"]*s, fill="#FBE9DD")
C(X(0), Y(P["head_y"]), P["head_d"]/2*s, fill="#FBE9DD")
for sx in (-1, 1): C(X(sx*P["hand_x"]), Y(ph), P["hand_d"]/2*s, fill="#FBE9DD")
for hx, hy in ((-P["eye_x"], P["eye_y"]), (P["eye_x"], P["eye_y"]), (0, P["mouth_y"])):
    C(X(hx), Y(hy), P["hole_d"]/2*s, fill="#FFFFFF")
L(X(-1.1), Y(51), X(-1.1), Y(48), HID, 1.2, "4 3"); L(X(1.1), Y(51), X(1.1), Y(48), HID, 1.2, "4 3")
# 中心線
L(X(0), Y(-2), X(0), Y(53), "#9AA9B8", 1, "14 4 3 4")
# 寸法
dimV(X(pw/2) + 70, Y(0), Y(51), "")
T(X(pw/2) + 78, Y(8), "全高 51", 13, fill=DIM)
dimV(X(pw/2) + 30, Y(0), Y(ph), "30")
dimH(Y(0) + 40, X(-pw/2), X(pw/2), "30", up=False)
dimH(Y(53) - 6, X(-P["head_d"]/2), X(P["head_d"]/2), "φ18")
dimV(X(-pw/2) - 40, Y(0), Y(pv), "6", side=-1)
T(44, Y(P["ring_y"]) - 40, "キーリング穴 φ3.5", 13, fill=DIM)
T(X(pw/2) + 80, Y(P["eye_y"]) - 6, "顔パーツ穴 φ2.2 深さ2", 13, fill=DIM)
T(X(pw/2) + 80, Y(P["eye_y"]) + 12, "（目：中心間 7.2）", 13, fill=DIM)
T(44, Y(ph - 6), "差し込み穴", 13, fill=DIM)
T(44, Y(ph - 6) + 18, "14.3×3.3 深さ5 →", 13, fill=DIM)
T(X(pw/2) + 80, Y(50), "髪・帽子用の穴 φ2.2 深さ3（頭の上）", 13, fill=DIM)

# ---------- 断面図 ----------
s2 = 9; ox2, oy2 = 780, 660
Z = lambda z: ox2 + z * s2; Y2 = lambda y: oy2 - y * s2
T(700, 150, "② 断面図 A-A（中心で縦に切断） 縮尺 9:1", 20, w="bold")
R(Z(0), Y2(ph), P["pocket_t"]*s2, ph*s2, fill="#DCE8F5")
R(Z(P["nfc_z"]), Y2(P["nfc_y"] + 10.25), P["nfc_t"]*s2, 20.5*s2, INK, 1.4, fill="#7BD3A0")
R(Z(P["slot_z0"]), Y2(ph), (P["slot_z1"]-P["slot_z0"])*s2, P["slot_depth"]*s2, INK, 1.4, fill=BG)
R(Z(2), Y2(ph), P["tab_t"]*s2, P["tab_l"]*s2, INK, 1.4, fill="#FBE9DD")
R(Z(P["torso_z0"]), Y2(ph + P["torso_h"]), (P["torso_z1"]-P["torso_z0"])*s2, P["torso_h"]*s2, fill="#FBE9DD")
PL([(Z(0), Y2(33)), (Z(0), Y2(51)), (Z(6), Y2(51)), (Z(7), Y2(50)), (Z(7), Y2(34)), (Z(6), Y2(33))], fill="#FBE9DD")
R(Z(5), Y2(P["mouth_y"] + 1.1), 2*s2, 2.2*s2, INK, 1.2, fill="#FFFFFF")
R(Z(3.5 - 1.1), Y2(51), 2.2*s2, 3*s2, INK, 1.2, fill="#FFFFFF")
R(Z(1.5), Y2(32.5), 7.5*s2, 5*s2, HID, 1.2, "5 4")
T(Z(9) + 6, Y2(31), "手（奥側）", 12, fill=HID)
dimH(Y2(0) + 30, Z(0), Z(7), "厚み 7", up=False)
L(Z(0) - 50, Y2(0), Z(7), Y2(0), "#9AA9B8", 1, "4 3")
T(Z(0) - 10, Y2(0) + 5, "背面（印刷時の下側）", 12, "end", fill=HID)
T(Z(0) - 16, Y2(P["nfc_y"]) + 5, "NFC 穴 φ20.5×0.8", 13, "end", fill=DIM)
T(Z(0) - 16, Y2(P["nfc_y"]) + 23, "底面 Z=2.0 → 上面 Z=2.8", 13, "end", fill=DIM)
T(Z(7) + 14, Y2(27.5), "差し込み板 14×3×4.8", 13, fill=DIM)
T(Z(7) + 14, Y2(25.5) + 10, "（すき間 片側0.15）", 13, fill=DIM)
T(Z(7) + 14, Y2(P["mouth_y"]) + 5, "顔パーツ穴 深さ2", 13, fill=DIM)
T(Z(7) + 14, Y2(15), "ポケット前面", 12, fill=HID)

# ---------- 部品図 ----------
T(70, 790, "③ 部品（印刷する部品） 縮尺 10:1", 20, w="bold")
s3 = 10
def part_box(x, y, title, sub):
    o.append(f'<rect x="{x}" y="{y}" width="210" height="200" rx="10" fill="#FFFFFF" stroke="#C9D6E3" stroke-width="1.5"/>')
    T(x + 105, y + 172, title, 15, "middle", w="bold"); T(x + 105, y + 192, sub, 12, "middle", fill=HID)
items = [("目（丸）", "φ4.5 × 1.2 + 突起 φ2.0×1.8"), ("目（線）", "4.8×1.6 × 1.2 + 突起"),
         ("口（にっこり）", "φ6 半円リング + 突起"), ("口（まる）", "φ4 リング + 突起")]
for i, (t, sub) in enumerate(items):
    bx, by = 70 + i * 225, 810; part_box(bx, by, t, sub)
    cx, cy = bx + 70, by + 75   # 正面
    if i == 0: C(cx, cy, 2.25*s3, fill="#2A2230")
    if i == 1: R(cx - 24, cy - 8, 48, 16, fill="#2A2230")
    if i == 2: o.append(f'<path d="M{cx-30},{cy} A30,30 0 0 0 {cx+30},{cy} L{cx+18},{cy} A18,18 0 0 1 {cx-18},{cy} Z" fill="#2A2230"/>')
    if i == 3: C(cx, cy, 2*s3, fill="#2A2230"); C(cx, cy, 0.8*s3, fill="#FFFFFF")
    pegx = {0: cx, 1: cx, 2: cx, 3: cx + 14}[i]; pegy = {2: cy + 24}.get(i, cy)
    C(pegx, pegy, 1.0*s3, "#F39C12", 1.5, "3 2")
    # 側面
    sx = bx + 160; R(sx - 6, cy - 22, 12, 44, fill="#2A2230"); R(sx + 6, cy - 10, 18, 20, fill="#F39C12")
    T(sx + 9, cy + 40, "側面", 11, "middle", fill=HID)
T(70, 1035, "オレンジの破線＝裏の突起の位置。突起はすべて頭の穴（φ2.2）に差し込む。", 13, fill=HID)

# 本体2部品の表
T(70, 1080, "大きい部品", 17, w="bold")
rows = [("1", "ポケット（土台）", "30×30×7（耳含め 約35幅）", "背面を下に平置き。NFC 封入のため一時停止"),
        ("2", "キャラクター本体", "φ18 頭 ＋ 胴 16×5 ＋ 差し込み板", "背面を下に平置き。手の下だけサポート")]
for k, r in enumerate(rows):
    yy = 1108 + k * 30
    for x, t in zip((70, 110, 290, 560), r): T(x, yy, t, 14)

# ---------- 右パネル ----------
px = 1230
o.append(f'<rect x="{px}" y="130" width="540" height="1090" rx="14" fill="#FFFFFF" stroke="#C9D6E3" stroke-width="1.5"/>')
def block(y, title, lines):
    T(px + 24, y, title, 19, w="bold")
    for k, t in enumerate(lines): T(px + 24, y + 30 + k * 26, t, 14)
    return y + 30 + len(lines) * 26 + 24
y = 170
y = block(y, "印刷の設定（FDM／Bambu Lab P2S 想定）", [
    "・ノズル 0.4mm、積層 0.2mm（1層目も 0.2mm）",
    "・素材 PLA。ポケットとキャラは別々に印刷",
    "・顔パーツは小さいので 0.2mm ノズル推奨",
    "  （0.4mm でも可。仕上がりを試作で確認）",
    "・キャラ本体：手の下にだけサポートを付ける"])
y = block(y, "NFC の封入手順", [
    "1. ポケットを印刷し、高さ 2.8mm の層まで終える",
    "   （スライサーで 3.0mm の層の前に一時停止を設定）",
    "2. φ20 の NFC シール（NTAG213）を穴に置く",
    "   シールの厚みは 0.8mm 以下のものを使う",
    "3. 印刷を再開してふたをする",
    "4. 完成後に URL を書き込み、読み取りを確認"])
y = block(y, "はめあい（すき間）", [
    "・顔パーツ：穴 φ2.2 ／ 突起 φ2.0（片側 0.1）",
    "・差し込み：穴 14.3×3.3 ／ 板 14×3（片側 0.15）",
    "・きつい・ゆるい場合は scad の hole_d と fit を",
    "  0.05mm ずつ変えて試作する",
    "・差し込みは外れないよう接着剤で固定を推奨"])
y = block(y, "未確定・要確認", [
    "・寸法はすべて試作前の仮の値",
    "・NFC の読み取り距離（φ20 は φ25 より短い）",
    "・6ジャンルの髪・帽子パーツ（頭の上の穴に差す）",
    "・顔パーツは小さく、飲み込む危険がある：",
    "  対象年齢の表示（例：3歳未満不可）を検討",
    "・キャラクター名の商標調査"])
T(px + 24, 1195, "※ v1（試作用）。印刷して確かめてから v2 で修正する。", 13, fill=HID)
o.append('</svg>')
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(o))
