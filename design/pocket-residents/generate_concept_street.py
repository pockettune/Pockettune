# ストリート・スタイル別イメージ案の生成（generate_concept.py の部品を流用）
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

chars=[
 dict(no="01",en="SKATER",ja="スケーター",pocket="#5D6D7E",stitch="#F2F2F2",rivets=False,eyes="round",mouth="smirk",
  torso=f'<rect x="140" y="194" width="120" height="62" rx="22" fill="#F2F2F2" stroke="{INK}" stroke-width="2.5"/>',
  hair=f'<path d="M138,138 Q138,80 200,78 Q262,80 262,138 Z" fill="#2E7D32" stroke="{INK}" stroke-width="3"/><rect x="134" y="124" width="132" height="20" rx="8" fill="#1B5E20" stroke="{INK}" stroke-width="3"/><path d="M150,144 Q160,156 168,146 M232,146 Q240,156 250,144" stroke="#6D4C41" stroke-width="6" fill="none" stroke-linecap="round"/>',
  pattern='<rect x="60" y="300" width="280" height="14" fill="#F2F2F2"/><rect x="60" y="322" width="280" height="6" fill="#F2F2F2"/>',
  top=f'<g transform="rotate(-18 286 236)"><rect x="276" y="150" width="22" height="120" rx="11" fill="#FFB300" stroke="{INK}" stroke-width="2.5"/><circle cx="280" cy="168" r="5" fill="#E53935" stroke="{INK}" stroke-width="1.5"/><circle cx="294" cy="168" r="5" fill="#E53935" stroke="{INK}" stroke-width="1.5"/><circle cx="280" cy="252" r="5" fill="#E53935" stroke="{INK}" stroke-width="1.5"/><circle cx="294" cy="252" r="5" fill="#E53935" stroke="{INK}" stroke-width="1.5"/></g><circle cx="250" cy="232" r="15" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>'),
 dict(no="02",en="TECHWEAR",ja="テックウェア",pocket="#1F2023",stitch="",rivets=False,eyes="sharp",mouth="",
  behind=f'<path d="M120,200 Q112,108 200,94 Q288,108 280,200 Z" fill="#2B2C30" stroke="{INK}" stroke-width="3"/>',
  torso=f'<rect x="140" y="192" width="120" height="64" rx="20" fill="#2B2C30" stroke="{INK}" stroke-width="2.5"/>',
  hair=f'<path d="M140,132 Q142,90 200,88 Q258,90 260,132 Q236,118 200,118 Q164,118 140,132 Z" fill="#3A3B40" stroke="{INK}" stroke-width="3"/>',
  front=f'<path d="M150,166 Q200,158 250,166 L246,196 Q200,206 154,196 Z" fill="#3A3B40" stroke="{INK}" stroke-width="3"/><line x1="160" y1="180" x2="240" y2="180" stroke="#55575E" stroke-width="2"/>',
  pattern=f'<path d="M60,240 L340,380" stroke="#55575E" stroke-width="16"/><rect x="180" y="292" width="40" height="26" rx="4" fill="#9AA0A8" stroke="{INK}" stroke-width="2"/><rect x="60" y="356" width="280" height="6" fill="#B2FF59"/>'),
 dict(no="03",en="SPORTS MIX",ja="スポーツミックス",pocket="#C62828",stitch="",rivets=False,eyes="round",mouth="grin",
  torso=f'<rect x="144" y="194" width="112" height="62" rx="22" fill="#C62828" stroke="{INK}" stroke-width="2.5"/><path d="M176,196 Q200,214 224,196" fill="none" stroke="#F2F2F2" stroke-width="6"/>',
  hair=f'<path d="M138,140 Q136,86 200,84 Q264,86 262,140 Q246,110 200,110 Q154,110 138,140 Z" fill="#4E342E" stroke="{INK}" stroke-width="3"/><rect x="136" y="116" width="128" height="14" rx="6" fill="#F2F2F2" stroke="{INK}" stroke-width="2.5"/>',
  pattern=f'<text x="200" y="356" text-anchor="middle" font-size="72" font-weight="bold" fill="#F2F2F2" stroke="{INK}" stroke-width="2">07</text><rect x="60" y="236" width="280" height="10" fill="#F2F2F2"/>'),
 dict(no="04",en="WORKWEAR",ja="ワークウェア",pocket="#C8A165",stitch="#6D4C41",eyes="round",mouth="smile",
  torso=f'<rect x="144" y="194" width="112" height="62" rx="20" fill="#8D6E63" stroke="{INK}" stroke-width="2.5"/><path d="M170,196 L200,226 L230,196" fill="#C8A165" stroke="{INK}" stroke-width="2"/>',
  hair=f'<path d="M138,134 Q140,84 200,82 Q260,84 262,134 Z" fill="#33691E" stroke="{INK}" stroke-width="3"/><path d="M180,126 Q230,112 286,134 Q240,144 196,138 Z" fill="#2E5A17" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>',
  pattern=f'<rect x="250" y="250" width="40" height="70" rx="4" fill="none" stroke="#6D4C41" stroke-width="3" stroke-dasharray="5 4"/><rect x="262" y="236" width="16" height="22" rx="3" fill="#9AA0A8" stroke="{INK}" stroke-width="2"/><rect x="110" y="270" width="60" height="22" rx="3" fill="#F2E8D5" stroke="{INK}" stroke-width="2"/>'),
 dict(no="05",en="SURF",ja="サーフ",pocket="#4FC3F7",stitch="#FFFFFF",rivets=False,eyes="smile",mouth="open",
  torso=f'<rect x="146" y="196" width="108" height="60" rx="24" fill="#FFF3E0" stroke="{INK}" stroke-width="2.5"/>',
  hair=f'<path d="M136,150 Q128,84 200,82 Q272,84 264,150 Q258,116 236,110 Q228,124 214,112 Q200,126 186,112 Q172,124 164,110 Q142,116 136,150 Z" fill="#F4C26B" stroke="{INK}" stroke-width="3"/><g><ellipse cx="176" cy="96" rx="20" ry="11" fill="#263238" opacity="0.85" stroke="{INK}" stroke-width="2.5"/><ellipse cx="224" cy="96" rx="20" ry="11" fill="#263238" opacity="0.85" stroke="{INK}" stroke-width="2.5"/><line x1="196" y1="96" x2="204" y2="96" stroke="{INK}" stroke-width="2.5"/></g>',
  pattern='<path d="M60,330 Q95,300 130,330 T200,330 T270,330 T340,330 L340,430 L60,430 Z" fill="#0288D1"/><path d="M60,370 Q95,340 130,370 T200,370 T270,370 T340,370 L340,430 L60,430 Z" fill="#01579B"/><circle cx="270" cy="270" r="22" fill="#FFD54F"/>'),
 dict(no="06",en="HARAJUKU",ja="原宿系ストリート",pocket="#B39DDB",stitch="#FF80AB",rivets=False,eyes="star",mouth="cat",
  behind=f'<circle cx="138" cy="120" r="22" fill="#80DEEA" stroke="{INK}" stroke-width="3"/><circle cx="262" cy="120" r="22" fill="#FF80AB" stroke="{INK}" stroke-width="3"/>',
  torso=f'<rect x="146" y="196" width="108" height="60" rx="24" fill="#212121" stroke="{INK}" stroke-width="2.5"/>',
  hair=f'<path d="M138,152 Q134,86 200,84 L200,112 Q160,110 138,152 Z" fill="#80DEEA" stroke="{INK}" stroke-width="3"/><path d="M262,152 Q266,86 200,84 L200,112 Q240,110 262,152 Z" fill="#FF80AB" stroke="{INK}" stroke-width="3"/><rect x="214" y="96" width="22" height="6" rx="3" fill="#FFEB3B" stroke="{INK}" stroke-width="1.5" transform="rotate(-20 225 99)"/><rect x="216" y="106" width="22" height="6" rx="3" fill="#FFEB3B" stroke="{INK}" stroke-width="1.5" transform="rotate(-20 227 109)"/>',
  pattern=f'<circle cx="120" cy="280" r="18" fill="#FFEB3B" stroke="{INK}" stroke-width="2"/><path d="M112,282 Q120,290 128,282" stroke="{INK}" stroke-width="2" fill="none"/><polygon points="270,258 276,274 293,274 279,284 284,300 270,290 256,300 261,284 247,274 264,274" fill="#FF80AB" stroke="{INK}" stroke-width="2"/><rect x="170" y="330" width="60" height="30" rx="6" fill="#80DEEA" stroke="{INK}" stroke-width="2" transform="rotate(-8 200 345)"/><path d="M110,350 L150,340 M150,340 l-8,-6 M150,340 l-6,8" stroke="#9AA0A8" stroke-width="3" fill="none"/>'),
]

W,H=1640,1160
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="IPAPGothic">',
     f'<rect width="{W}" height="{H}" fill="#FFF8F0"/>',
     f'<text x="44" y="64" font-size="38" font-weight="bold" fill="{INK}">ポケット住人（仮） ストリート・スタイル別 イメージ案</text>',
     f'<text x="44" y="98" font-size="18" fill="#7A6F7E">ストリートの中の6スタイル／服装はポケットの柄と首まわり、小物は手に持たせる／一体成形（外れる部品なし）を前提</text>']
for i,c in enumerate(chars):
    x=40+(i%3)*400; y=118+(i//3)*510
    svg.append(f'<g transform="translate({x},{y})"><rect x="10" y="10" width="380" height="490" rx="24" fill="#FFFFFF" stroke="#EADFD3" stroke-width="2"/>')
    svg.append(f'<g transform="translate(0,20)">{character(c,i)}</g>')
    svg.append(f'<text x="200" y="468" text-anchor="middle" font-size="26" font-weight="bold" fill="{INK}">{c["no"]}  {c["en"]}</text>')
    svg.append(f'<text x="200" y="490" text-anchor="middle" font-size="16" fill="#7A6F7E">{c["ja"]}</text></g>')
px=1255
svg.append(f'<g transform="translate({px},118)"><rect x="0" y="10" width="345" height="1000" rx="24" fill="#FFFFFF" stroke="#EADFD3" stroke-width="2"/>')
blocks=[("各スタイルのポイント",["01 スケーター：ニット帽、白T、","   スケートボードを持つ","02 テックウェア：黒のフード、ネックゲイター、","   斜めのベルト、バックル、蛍光ライン","03 スポーツミックス：ヘアバンド、","   ゲームシャツ風（背番号 07）","04 ワークウェア：キャップ、ワークジャケット、","   ペン差しポケット、ループ","05 サーフ：ウェーブヘア、頭にサングラス、","   波と太陽の柄","06 原宿系：左右で色が違うお団子ヘア、","   ヘアピン、ワッペンや安全ピン"]),
 ("立体にするときのメモ",["・スケートボードは手と一体で作る","  （細い部分は 2mm 以上の厚みに）","・テックウェアは口元が隠れるので","  口の部品がいらない（色が減る）","・ワッペンや柄は浮き出しで表現"]),
 ("注意",["・実在ブランドのロゴや、ブランドを","  連想させる柄（定番のチェック柄等）は","  使わない","・背番号「07」は仮","・ラフのイメージ案です"])]
yy=56
for t,lines in blocks:
    svg.append(f'<text x="24" y="{yy}" font-size="22" font-weight="bold" fill="{INK}">{t}</text>'); yy+=34
    for l in lines: svg.append(f'<text x="24" y="{yy}" font-size="15" fill="{INK}">{l}</text>'); yy+=25
    yy+=30
svg.append('</g></svg>')
open(sys.argv[1],"w",encoding="utf-8").write("\n".join(svg))
