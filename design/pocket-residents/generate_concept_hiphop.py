# ヒップホップ・スタイル別イメージ案の生成（generate_concept.py の部品を流用）
import sys
SKIN="#FFE3CC"; CHEEK="#FF9FB0"; INK="#2A2230"
def eyes(kind):
    if kind=="round":
        return f'<ellipse cx="178" cy="152" rx="7" ry="9" fill="{INK}"/><ellipse cx="222" cy="152" rx="7" ry="9" fill="{INK}"/><circle cx="180" cy="148" r="2.5" fill="#fff"/><circle cx="224" cy="148" r="2.5" fill="#fff"/>'
    if kind=="smile":
        return f'<path d="M169,154 Q178,143 187,154" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M213,154 Q222,143 231,154" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if kind=="sleepy":
        return f'<path d="M169,150 Q178,158 187,150" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M213,150 Q222,158 231,150" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if kind=="star":
        def st(cx,cy):
            import math
            pts=[]
            for i in range(10):
                r=10 if i%2==0 else 4.2
                a=-math.pi/2+i*math.pi/5
                pts.append(f"{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f}")
            return f'<polygon points="{" ".join(pts)}" fill="#FFB800" stroke="{INK}" stroke-width="1.5"/>'
        return st(178,152)+st(222,152)
    if kind=="sharp":
        return f'<path d="M168,147 L188,151 L186,158 L170,156 Z" fill="{INK}"/><path d="M232,147 L212,151 L214,158 L230,156 Z" fill="{INK}"/>'
    return ""
def mouth(kind):
    if kind=="grin":
        return f'<path d="M186,172 Q200,190 214,172 Z" fill="{INK}"/><path d="M190,174 L210,174 L208,178 L192,178 Z" fill="#fff"/>'
    if kind=="smirk":
        return f'<path d="M188,177 Q202,184 214,172" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if kind=="o":
        return f'<ellipse cx="200" cy="178" rx="5" ry="6" fill="{INK}"/>'
    if kind=="open":
        return f'<path d="M188,172 Q200,192 212,172 Z" fill="#C8394F" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    if kind=="smile":
        return f'<path d="M190,174 Q200,183 210,174" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if kind=="cat":
        return f'<path d="M186,173 Q193,182 200,174 Q207,182 214,173" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    return ""

POCKET="M80,230 L320,230 L320,368 Q320,384 304,390 L200,416 L96,390 Q80,384 80,368 Z"
STITCH="M92,242 L308,242 L308,364 Q308,376 296,380 L200,404 L104,380 Q92,376 92,364 Z"


def character(c, idx):
    p=c["pocket"]; s=c["stitch"]
    out=[]
    out.append(f'<clipPath id="pk{idx}"><path d="{POCKET}"/></clipPath>')
    out.append('<circle cx="66" cy="208" r="20" fill="none" stroke="#B9BEC7" stroke-width="7"/><circle cx="66" cy="208" r="20" fill="none" stroke="#E6E9EE" stroke-width="2"/>')
    out.append(f'<rect x="74" y="218" width="26" height="22" rx="5" fill="{p}"/>')
    out.append(c.get("behind",""))
    out.append(c.get("torso", f'<rect x="146" y="196" width="108" height="60" rx="26" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'))
    out.append(f'<circle cx="200" cy="150" r="62" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>')
    out.append(c.get("hair",""))
    out.append(f'<circle cx="166" cy="172" r="9" fill="{CHEEK}" opacity="0.7"/><circle cx="234" cy="172" r="9" fill="{CHEEK}" opacity="0.7"/>')
    out.append(eyes(c["eyes"])); out.append(mouth(c["mouth"]))
    out.append(c.get("front",""))
    out.append(f'<path d="{POCKET}" fill="{p}"/>')
    if c.get("pattern"): out.append(f'<g clip-path="url(#pk{idx})">{c["pattern"]}</g>')
    out.append(f'<path d="{POCKET}" fill="none" stroke="{INK}" stroke-width="3"/>')
    if s: out.append(f'<path d="{STITCH}" fill="none" stroke="{s}" stroke-width="2.5" stroke-dasharray="7 5"/>')
    if c.get("rivets", True):
        out.append(f'<circle cx="96" cy="246" r="5" fill="#D9B44A" stroke="{INK}" stroke-width="1.5"/><circle cx="304" cy="246" r="5" fill="#D9B44A" stroke="{INK}" stroke-width="1.5"/>')
    out.append(f'<circle cx="150" cy="232" r="15" fill="{SKIN}" stroke="{INK}" stroke-width="3"/><circle cx="250" cy="232" r="15" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>')
    out.append(c.get("top",""))
    return "\n".join(out)

def stripes(color, x0, y0, w, h, step, sw, vertical=True):
    r=[]
    if vertical:
        for x in range(x0, x0+w, step): r.append(f'<rect x="{x}" y="{y0}" width="{sw}" height="{h}" fill="{color}"/>')
    else:
        for y in range(y0, y0+h, step): r.append(f'<rect x="{x0}" y="{y}" width="{w}" height="{sw}" fill="{color}"/>')
    return "".join(r)

def scallop(y, color):
    return "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{color}" stroke="{INK}" stroke-width="1.5"/>' for x in range(88, 320, 18))

GOLD="#E5B93A"
def chain(y0=212, color=GOLD):
    return f'<path d="M160,{y0} Q200,{y0+30} 240,{y0}" fill="none" stroke="{color}" stroke-width="6" stroke-dasharray="5 2"/>'
def splatter(cx, cy, col):
    return "".join(f'<circle cx="{cx+dx}" cy="{cy+dy}" r="{r}" fill="{col}"/>' for dx,dy,r in [(0,0,9),(14,-6,4),(-12,8,5),(8,12,3),(-6,-12,3)])

chars=[
 dict(no="01",en="OLD SCHOOL",ja="オールドスクール（90年代）",pocket="#2E7D4F",stitch="",rivets=False,eyes="round",mouth="grin",
  torso=f'<rect x="144" y="194" width="112" height="62" rx="22" fill="#2E7D4F" stroke="{INK}" stroke-width="2.5"/><path d="M190,196 L200,214 L210,196" fill="none" stroke="#F2F2F2" stroke-width="3"/>'+chain(),
  hair=f'<path d="M140,124 Q146,82 200,80 Q254,82 260,124 Z" fill="#E8E2D0" stroke="{INK}" stroke-width="3"/><path d="M120,128 Q200,104 280,128 L274,144 Q200,124 126,144 Z" fill="#D8D0BA" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>',
  pattern=f'<rect x="60" y="220" width="20" height="210" fill="#F2F2F2"/><rect x="84" y="220" width="8" height="210" fill="#F2F2F2"/><rect x="308" y="220" width="8" height="210" fill="#F2F2F2"/><rect x="320" y="220" width="20" height="210" fill="#F2F2F2"/>'
          f'<rect x="150" y="290" width="100" height="56" rx="8" fill="#2A2230"/><circle cx="174" cy="318" r="15" fill="#555" stroke="{GOLD}" stroke-width="3"/><circle cx="226" cy="318" r="15" fill="#555" stroke="{GOLD}" stroke-width="3"/><rect x="190" y="298" width="20" height="10" rx="2" fill="{GOLD}"/><path d="M160,290 Q200,270 240,290" fill="none" stroke="#2A2230" stroke-width="5"/>'),
 dict(no="02",en="B-BOY",ja="Bボーイ（ブレイキン）",pocket="#3F51B5",stitch="",rivets=False,eyes="sharp",mouth="grin",
  torso=f'<rect x="144" y="194" width="112" height="62" rx="22" fill="#FFC107" stroke="{INK}" stroke-width="2.5"/><rect x="144" y="226" width="112" height="30" fill="#E53935"/>',
  hair=f'<path d="M137,140 Q138,84 200,82 Q262,84 263,140 L250,132 Q200,116 150,132 Z" fill="#E53935" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><rect x="186" y="120" width="28" height="10" rx="3" fill="#2A2230"/><path d="M236,92 Q275,70 300,92 Q276,98 250,104 Z" fill="#C62828" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>',
  pattern='<polygon points="60,220 340,220 340,300 60,360" fill="#FFC107"/><polygon points="60,360 340,300 340,330 60,390" fill="#E53935"/>',
  top=f'<rect x="136" y="222" width="28" height="14" rx="5" fill="#F2F2F2" stroke="{INK}" stroke-width="2"/><rect x="236" y="222" width="28" height="14" rx="5" fill="#F2F2F2" stroke="{INK}" stroke-width="2"/>'),
 dict(no="03",en="DJ",ja="DJ",pocket="#26262B",stitch="#7C4DFF",rivets=False,eyes="sleepy",mouth="smirk",
  torso=f'<rect x="146" y="196" width="108" height="60" rx="24" fill="#7C4DFF" stroke="{INK}" stroke-width="2.5"/>',
  hair=f'<path d="M138,140 Q138,84 200,82 Q262,84 262,140 Q240,112 200,110 Q160,112 138,140 Z" fill="#2B2B2E" stroke="{INK}" stroke-width="3"/>',
  front=f'<path d="M130,156 Q128,70 200,68 Q272,70 270,156" fill="none" stroke="{INK}" stroke-width="8"/><rect x="116" y="134" width="30" height="46" rx="12" fill="#7C4DFF" stroke="{INK}" stroke-width="3"/><rect x="254" y="134" width="30" height="46" rx="12" fill="#7C4DFF" stroke="{INK}" stroke-width="3"/>',
  pattern=f'<circle cx="200" cy="322" r="56" fill="#111" stroke="#444" stroke-width="2"/><circle cx="200" cy="322" r="40" fill="none" stroke="#333" stroke-width="2"/><circle cx="200" cy="322" r="26" fill="none" stroke="#333" stroke-width="2"/><circle cx="200" cy="322" r="16" fill="#7C4DFF"/><circle cx="200" cy="322" r="3" fill="#111"/>'),
 dict(no="04",en="MC",ja="MC（ラッパー）",pocket="#1E3A8A",stitch="",rivets=False,eyes="round",mouth="open",
  torso=f'<rect x="144" y="194" width="112" height="62" rx="22" fill="#F2F2F2" stroke="{INK}" stroke-width="2.5"/><path d="M176,196 Q200,214 224,196" fill="none" stroke="#1E3A8A" stroke-width="6"/>'+chain(214,"#C9CDD4"),
  hair=f'<path d="M138,132 Q140,82 200,80 Q260,82 262,132 Z" fill="#2A2230" stroke="{INK}" stroke-width="3"/><rect x="130" y="124" width="140" height="12" rx="3" fill="#1A1A1D" stroke="{INK}" stroke-width="2.5"/><circle cx="246" cy="118" r="6" fill="#E5B93A" stroke="{INK}" stroke-width="1.5"/>',
  pattern=f'<rect x="60" y="220" width="40" height="210" fill="#F2F2F2"/><rect x="300" y="220" width="40" height="210" fill="#F2F2F2"/><text x="200" y="350" text-anchor="middle" font-size="64" font-weight="bold" fill="#F2F2F2" stroke="#E5B93A" stroke-width="3">P</text>',
  top=f'<rect x="242" y="196" width="16" height="40" rx="6" fill="#3A3A3F" stroke="{INK}" stroke-width="2"/><circle cx="250" cy="190" r="13" fill="#9AA0A8" stroke="{INK}" stroke-width="2.5"/>'),
 dict(no="05",en="GRAFFITI",ja="グラフィティ",pocket="#4F78A8",stitch="#F2C14E",eyes="round",mouth="smile",
  torso=f'<rect x="146" y="196" width="108" height="60" rx="24" fill="#2B2B2E" stroke="{INK}" stroke-width="2.5"/>',
  hair=f'<path d="M138,136 Q138,80 200,78 Q262,80 262,136 Z" fill="#FF7043" stroke="{INK}" stroke-width="3"/><rect x="134" y="122" width="132" height="22" rx="8" fill="#F4511E" stroke="{INK}" stroke-width="3"/>',
  front=f'<circle cx="230" cy="176" r="4" fill="#00BFA5"/><circle cx="170" cy="184" r="3" fill="#FFD23F"/>',
  pattern=splatter(130,300,"#FF4081")+splatter(260,350,"#FFD23F")+splatter(220,270,"#00BFA5")+splatter(110,370,"#7C4DFF"),
  top=f'<rect x="250" y="190" width="22" height="44" rx="6" fill="#00BFA5" stroke="{INK}" stroke-width="2.5"/><rect x="254" y="182" width="14" height="10" rx="2" fill="#9AA0A8" stroke="{INK}" stroke-width="2"/><circle cx="280" cy="178" r="3" fill="#00BFA5"/><circle cx="288" cy="170" r="2" fill="#00BFA5"/><circle cx="286" cy="184" r="2" fill="#00BFA5"/>'),
 dict(no="06",en="GIRLS HIP-HOP",ja="ガールズ・ヒップホップ",pocket="#D81B60",stitch="",rivets=False,eyes="round",mouth="smirk",
  behind=f'<path d="M226,88 Q290,70 286,140 Q280,190 266,210 Q262,150 236,108 Z" fill="#3E2723" stroke="{INK}" stroke-width="3"/>',
  torso=f'<rect x="146" y="196" width="108" height="60" rx="24" fill="#F8BBD0" stroke="{INK}" stroke-width="2.5"/>',
  hair=f'<path d="M138,150 Q134,86 200,84 Q266,86 262,150 Q250,110 200,108 Q150,110 138,150 Z" fill="#3E2723" stroke="{INK}" stroke-width="3"/><circle cx="232" cy="92" r="9" fill="#D81B60" stroke="{INK}" stroke-width="2"/>',
  front=f'<circle cx="140" cy="184" r="12" fill="none" stroke="{GOLD}" stroke-width="4"/><circle cx="260" cy="184" r="12" fill="none" stroke="{GOLD}" stroke-width="4"/>',
  pattern="".join(f'<g transform="translate({x},{y})"><path d="M0,-10 Q10,-2 0,10 Q-10,-2 0,-10 Z" fill="#F8BBD0"/><circle cx="0" cy="0" r="3" fill="#D81B60"/></g>' for x in range(90,320,46) for y in (262,310,358,406))+'<rect x="60" y="220" width="280" height="10" fill="#F8BBD0"/>'),
]

W,H=1640,1160
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="IPAPGothic">',
     f'<rect width="{W}" height="{H}" fill="#FFF8F0"/>',
     f'<text x="44" y="64" font-size="38" font-weight="bold" fill="{INK}">ポケット住人（仮） ヒップホップ・スタイル別 イメージ案</text>',
     f'<text x="44" y="98" font-size="18" fill="#7A6F7E">ヒップホップの中の6スタイル／服装はポケットの柄と首まわり、小物は手に持たせる／一体成形（外れる部品なし）を前提</text>']
for i,c in enumerate(chars):
    x=40+(i%3)*400; y=118+(i//3)*510
    svg.append(f'<g transform="translate({x},{y})"><rect x="10" y="10" width="380" height="490" rx="24" fill="#FFFFFF" stroke="#EADFD3" stroke-width="2"/>')
    svg.append(f'<g transform="translate(0,20)">{character(c,i)}</g>')
    svg.append(f'<text x="200" y="468" text-anchor="middle" font-size="26" font-weight="bold" fill="{INK}">{c["no"]}  {c["en"]}</text>')
    svg.append(f'<text x="200" y="490" text-anchor="middle" font-size="16" fill="#7A6F7E">{c["ja"]}</text></g>')
px=1255
svg.append(f'<g transform="translate({px},118)"><rect x="0" y="10" width="345" height="1000" rx="24" fill="#FFFFFF" stroke="#EADFD3" stroke-width="2"/>')
blocks=[("各スタイルのポイント",["01 オールドスクール：バケットハット、","   ジャージ、金のチェーン、ラジカセ","02 Bボーイ：後ろ向きキャップ、","   切り替えのウインドブレーカー、リストバンド","03 DJ：大きなヘッドホン、","   レコード柄のポケット","04 MC：つばが平らなキャップ、マイク、","   スタジャン（P のワッペン）","05 グラフィティ：ニット帽、","   ペンキ柄のデニム、スプレー缶","06 ガールズ：ポニーテール、","   大きなフープピアス、バンダナ風の柄"]),
 ("立体にするときのメモ",["・マイク・スプレー缶は手と一体で作る","・レコードやワッペンは浮き出しで表現","・チェーンは小さな球をつないで作る"]),
 ("注意",["・ジャージの線は2本にする","  （3本線は他社の商標を連想させる）","・実在のチーム・ブランドのロゴ、","  実在のアーティストに似せた姿は使わない","・「P」は自社の仮のワッペン","・ラフのイメージ案です"])]
yy=56
for t,lines in blocks:
    svg.append(f'<text x="24" y="{yy}" font-size="22" font-weight="bold" fill="{INK}">{t}</text>'); yy+=34
    for l in lines: svg.append(f'<text x="24" y="{yy}" font-size="15" fill="{INK}">{l}</text>'); yy+=25
    yy+=30
svg.append('</g></svg>')
open(sys.argv[1],"w",encoding="utf-8").write("\n".join(svg))
