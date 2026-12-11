# ポケット住人（仮） 設計図 v2（一体成形・球の顔）の生成。寸法は pocket_residents_v2.scad と同じ値。
import sys, math
pw, ph, pv, pt = 30, 30, 6, 7
nfc_d, nfc_y, nfc_z, nfc_t = 20.5, 13, 2.0, 0.8
torso_w, torso_h, torso_t = 16, 5, 6
head_r, head_rz, head_cz, head_y = 9, 7, 3, 42
hand_d, hand_x = 5, 6.5
bangs_y = head_y + 3.5
eye_d, eye_x, eye_y = 3.2, 3.4, head_y + 1
mouth_ball, mouth_r, mouth_cy = 1.4, 2.4, head_y - 2.2
ring_x, ring_y, ring_d, ring_hole = -16.5, 31.5, 7, 3.5
def hz(x, y): return head_cz + head_rz * math.sqrt(max(0, 1 - (x*x + (y-head_y)**2) / head_r**2))

INK="#1F3A5F"; DIM="#C0392B"; HID="#7F8C8D"; BG="#F7FAFD"
SK="#FBE9DD"; PK="#DCE8F5"; HR="#C9B3A3"; SH="#EEEEEE"; FC="#2A2230"
o=[]
def T(x,y,s,size=14,anchor="start",w="normal",fill=INK): o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{w}" fill="{fill}">{s}</text>')
def L(x1,y1,x2,y2,c=INK,w=1.6,dash=None): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def C(cx,cy,r,c=INK,w=1.6,dash=None,fill="none"): o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" stroke="{c}" stroke-width="{w}" fill="{fill}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def R(x,y,w,h,c=INK,sw=1.6,dash=None,fill="none"): o.append(f'<rect x="{min(x,x+w):.1f}" y="{min(y,y+h):.1f}" width="{abs(w):.1f}" height="{abs(h):.1f}" stroke="{c}" stroke-width="{sw}" fill="{fill}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def PL(pts,c=INK,w=1.6,fill="none",dash=None): o.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" stroke="{c}" stroke-width="{w}" fill="{fill}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def PATH(d,c=INK,w=1.6,fill="none"): o.append(f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}" stroke-linecap="round"/>')
def dimV(x,y1,y2,label,side=1,ly=None):
    L(x,y1,x,y2,DIM,1.2)
    for y in (y1,y2): L(x-5,y,x+5,y,DIM,1.2)
    if label: T(x+side*8,(ly if ly is not None else (y1+y2)/2+5),label,13,"start" if side>0 else "end",fill=DIM)
def dimH(y,x1,x2,label,up=True):
    L(x1,y,x2,y,DIM,1.2)
    for x in (x1,x2): L(x,y-5,x,y+5,DIM,1.2)
    T((x1+x2)/2,y-8 if up else y+20,label,13,"middle",fill=DIM)

W,H=1800,1250
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="IPAPGothic">')
o.append(f'<rect width="{W}" height="{H}" fill="{BG}"/><rect x="20" y="20" width="{W-40}" height="{H-40}" fill="none" stroke="{INK}" stroke-width="3"/>')
T(44,70,"ポケット住人（仮） 設計図 v2　一体成形・球の顔",32,w="bold")
T(44,100,"単位：mm ／ 取り外せる部品なし（1回の印刷で完成） ／ 3D データ：cad/pocket_residents_v2.scad ／ 2026-12-11",15,fill=HID)

# ① 正面図
s=9; ox,oy=330,660
X=lambda x: ox+x*s; Y=lambda y: oy-y*s
T(70,150,"① 正面図 縮尺 9:1",20,w="bold")
PL([(X(-pw/2),Y(pv)),(X(-pw/2),Y(ph)),(X(pw/2),Y(ph)),(X(pw/2),Y(pv)),(X(0),Y(0))],fill=PK)
PL([(X(-pw/2+2.2),Y(pv+1.2)),(X(-pw/2+2.2),Y(ph-2.2)),(X(pw/2-2.2),Y(ph-2.2)),(X(pw/2-2.2),Y(pv+1.2)),(X(0),Y(2.6))],w=1,dash="6 4")
C(X(ring_x),Y(ring_y),ring_d/2*s,fill=PK); C(X(ring_x),Y(ring_y),ring_hole/2*s,fill=BG)
C(X(0),Y(nfc_y),nfc_d/2*s,HID,1.4,"8 5"); T(X(0),Y(nfc_y)+5,"NFC（内部）",14,"middle",fill=HID)
R(X(-torso_w/2),Y(ph+torso_h),torso_w*s,torso_h*s,fill=SH)
C(X(0),Y(head_y),head_r*s,fill=SK)
# 髪（前髪より上）
yy=bangs_y-head_y; hx=math.sqrt(head_r**2-yy**2)
o.append(f'<path d="M{X(-hx):.1f},{Y(bangs_y):.1f} A{head_r*s},{head_r*s} 0 0 1 {X(hx):.1f},{Y(bangs_y):.1f} Z" fill="{HR}" stroke="{INK}" stroke-width="1.6"/>')
for sx in (-1,1): C(X(sx*eye_x),Y(eye_y),eye_d/2*s,fill=FC)
pts=[]
for i in range(21):
    a=math.radians(215+110*i/20); pts.append((X(mouth_r*math.cos(a)),Y(mouth_cy+mouth_r*math.sin(a))))
PATH("M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts),FC,mouth_ball*s)
for sx in (-1,1): C(X(sx*hand_x),Y(ph),hand_d/2*s,fill=SK)
L(X(0),Y(-2),X(0),Y(53),"#9AA9B8",1,"14 4 3 4")
dimV(X(pw/2)+70,Y(0),Y(51.6),"",1); T(X(pw/2)+78,Y(8),"全高 約51.6",13,fill=DIM)
dimV(X(pw/2)+30,Y(0),Y(ph),"30")
dimH(Y(0)+40,X(-pw/2),X(pw/2),"30",up=False)
dimH(Y(53)-6,X(-head_r),X(head_r),"頭 φ18")
dimV(X(-pw/2)-40,Y(0),Y(pv),"6",side=-1)
T(44,Y(ring_y)-40,"キーリング穴 φ3.5",13,fill=DIM)
T(X(pw/2)+80,Y(eye_y)-4,"目：球 φ3.2（中心間 6.8）",13,fill=DIM)
T(X(pw/2)+80,Y(mouth_cy)+18,"口：球 φ1.4 を弧状につなぐ",13,fill=DIM)
T(X(pw/2)+80,Y(bangs_y)-20,"髪：前髪の下端から上",13,fill=DIM)
T(X(pw/2)+80,Y(ph)+28,"手：球 φ5（縁をつかむ）",13,fill=DIM)

# ② 断面図
s2=9; ox2,oy2=780,660
Z=lambda z: ox2+z*s2; Y2=lambda y: oy2-y*s2
T(700,150,"② 断面図 A-A（中心で縦に切断） 縮尺 9:1",20,w="bold")
R(Z(0),Y2(ph),pt*s2,ph*s2,fill=PK)
R(Z(nfc_z),Y2(nfc_y+nfc_d/2),nfc_t*s2,nfc_d*s2,INK,1.4,fill="#7BD3A0")
R(Z(0),Y2(ph+torso_h),torso_t*s2,(torso_h+0.5)*s2,fill=SH)
prof=[(Z(0),Y2(head_y-head_r*math.sqrt(1-(head_cz/head_rz)**2*0)))]
pts=[]
for i in range(0,61):
    y=head_y-head_r+2*head_r*i/60; pts.append((Z(hz(0,y)),Y2(y)))
yb=head_y-head_r; yt=head_y+head_r
head_poly=[(Z(0),Y2(yb))]+pts+[(Z(0),Y2(yt))]
PL(head_poly,fill=SK)
hair=[(Z(0),Y2(bangs_y))]+[(Z(hz(0,y)+0.6),Y2(y)) for y in [bangs_y+(yt+0.6-bangs_y)*i/30 for i in range(31)]]+[(Z(0),Y2(yt+0.6))]
PL(hair,fill=HR)
my=mouth_cy-mouth_r
C(Z(hz(0,my)-0.2),Y2(my),mouth_ball/2*s2,fill=FC)
C(Z(pt-0.5),Y2(ph),hand_d/2*s2,HID,1.2,"5 4")
T(Z(pt+2)+6,Y2(ph)+4,"手（奥側）",12,fill=HID)
dimH(Y2(0)+30,Z(0),Z(pt),"ポケット 7",up=False)
dimH(Y2(yt+0.6)-14,Z(0),Z(10.6),"最大の厚み 約10.6")
L(Z(0)-50,Y2(0),Z(pt),Y2(0),"#9AA9B8",1,"4 3"); T(Z(0)-10,Y2(0)+5,"背面（印刷時の下側）",12,"end",fill=HID)
T(Z(0)-16,Y2(nfc_y)+5,"NFC 穴 φ20.5×0.8",13,"end",fill=DIM)
T(Z(0)-16,Y2(nfc_y)+23,"底面 Z=2.0 → 上面 Z=2.8",13,"end",fill=DIM)
T(Z(10)+16,Y2(head_y)+5,"頭：前に膨らむ楕円体",13,fill=DIM)
T(Z(10)+16,Y2(head_y)+23,"（前面 Z=10、背面は平ら）",13,fill=DIM)
T(Z(10)+16,Y2(my)+12,"口の球",13,fill=DIM)

# ③ 顔の詳細
T(70,790,"③ 顔の立体の詳細 縮尺 20:1",20,w="bold")
o.append(f'<rect x="70" y="810" width="900" height="230" rx="10" fill="#FFFFFF" stroke="#C9D6E3" stroke-width="1.5"/>')
s3=20; bx,by=230,960
PATH(f"M{bx-110},{by} Q{bx},{by-40} {bx+110},{by}",INK,2)
T(bx+118,by-6,"頭の表面",12,fill=HID)
C(bx,by-26,eye_d/2*s3,fill=FC)
L(bx-60,by-26+0.4*s3*0,bx+60,by-26,"#9AA9B8",1,"4 3")
dimV(bx+60,by-26-1.6*s3,by-26-1.6*s3+1.2*s3,"",1)
T(bx+70,by-58,"出っ張り 1.2",12,fill=DIM)
T(bx,by+40,"目：球 φ3.2 を 0.4 沈めて配置",13,"middle")
cx2=640
for i in range(9):
    a=math.radians(215+110*i/8); C(cx2+mouth_r*s3*math.cos(a)*1.0,by-40-mouth_r*s3*math.sin(a),mouth_ball/2*s3,FC,1,fill=FC)
T(cx2,by+40,"口：φ1.4 の球 9 個を半径 2.4 の弧に沿ってつなぐ",13,"middle")
T(90,1065,"顔は頭と一体。外れる部品はないので、紛失・飲み込みの心配が減る。",13,fill=HID)

T(70,1110,"色ごとの部品（Bambu Studio で 1 つの物体として読み込み、部品ごとに色を割り当てる）",17,w="bold")
rows=[("pocket.stl","ポケット（服の色）"),("shirt.stl","胴（シャツの色）"),("skin.stl","頭と手（肌色）"),("hair.stl","髪"),("face.stl","目と口（黒・こげ茶）")]
for k,(f,d) in enumerate(rows):
    T(70+(k%3)*330,1140+(k//3)*28,f"{f}：{d}",14)

# 右パネル
px=1230
o.append(f'<rect x="{px}" y="130" width="540" height="1090" rx="14" fill="#FFFFFF" stroke="#C9D6E3" stroke-width="1.5"/>')
def block(y,title,lines):
    T(px+24,y,title,19,w="bold")
    for k,t in enumerate(lines): T(px+24,y+30+k*26,t,14)
    return y+30+len(lines)*26+24
y=170
y=block(y,"v1 からの変更点",[
 "・顔パーツ・差し込み・髪パーツの穴をなくし、",
 "  全体を一体成形に（外れる部品なし）",
 "・目と口を球で作り、立体感を出した",
 "・頭を前に膨らむ楕円体に（v1 は平らな円板）",
 "・ポケットと体を 1 回の印刷で作る"])
y=block(y,"印刷の設定（Bambu Lab P2S＋AMS）",[
 "・ノズル 0.4mm、積層 0.2mm、素材 PLA",
 "・背面を下に平置き。サポートは基本不要",
 "  （手の外側だけ少し張り出す。様子を見て判断）",
 "・5 色使う。AMS 1 台（4 色）＋外付け 1 色、",
 "  または胴をポケットと同じ色にして 4 色",
 "・目と口が細かいので、外周の速度を落とす"])
y=block(y,"NFC の封入手順",[
 "1. 高さ 3.0mm の層の前に一時停止を設定",
 "2. 止まったら φ20 の NFC シールを穴に置く",
 "3. 再開してふたをする",
 "4. 完成後に URL を書き込み、読み取りを確認"])
y=block(y,"未確定・要確認",[
 "・寸法はすべて試作前の仮の値",
 "・目の大きさ・間隔、口の形は試作で調整",
 "・NFC φ20 の読み取り距離",
 "・頭が厚くなった分、NFC との距離は変わらない",
 "  （NFC はポケット内）",
 "・系統別の髪・服は、この形をもとに作る"])
T(px+24,1195,"※ v2（試作用）。印刷して確かめてから修正する。",13,fill=HID)
o.append('</svg>')
open(sys.argv[1],"w",encoding="utf-8").write("\n".join(o))
