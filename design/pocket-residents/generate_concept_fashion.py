# 服装の系統別イメージ案の生成（generate_concept.py の部品を流用）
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
 dict(no="01",en="STREET",ja="ストリート",pocket="#8E949C",stitch="#2A2230",rivets=False,eyes="round",mouth="smirk",
  behind=f'<path d="M118,200 Q110,110 200,96 Q290,110 282,200 Z" fill="#7B828B" stroke="{INK}" stroke-width="3"/>',
  torso=f'<rect x="140" y="194" width="120" height="62" rx="24" fill="#8E949C" stroke="{INK}" stroke-width="2.5"/><line x1="186" y1="200" x2="182" y2="226" stroke="#F2F2F2" stroke-width="3"/><line x1="214" y1="200" x2="218" y2="226" stroke="#F2F2F2" stroke-width="3"/>',
  hair=f'<path d="M138,136 Q138,78 200,76 Q262,78 262,136 Z" fill="#2B2B2E" stroke="{INK}" stroke-width="3"/><rect x="134" y="122" width="132" height="22" rx="8" fill="#3A3A3F" stroke="{INK}" stroke-width="3"/><circle cx="200" cy="72" r="9" fill="#2B2B2E" stroke="{INK}" stroke-width="2.5"/>',
  pattern=f'<path d="M70,300 Q200,262 330,300" fill="none" stroke="{INK}" stroke-width="2.5"/><rect x="150" y="330" width="100" height="34" rx="6" fill="#2B2B2E"/><text x="200" y="353" text-anchor="middle" font-size="17" font-weight="bold" fill="#F2F2F2">P-TUNE</text>'),
 dict(no="02",en="RYOSAN",ja="量産型",pocket="#FFC9D9",stitch="#FFFFFF",rivets=False,eyes="round",mouth="smile",
  behind=f'<path d="M134,150 Q118,250 150,262 L250,262 Q282,250 266,150 Z" fill="#E8B9A0" stroke="{INK}" stroke-width="3"/>',
  torso=f'<rect x="146" y="196" width="108" height="60" rx="26" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/><path d="M168,200 Q200,224 232,200" fill="none" stroke="#FF8FB8" stroke-width="5"/>',
  hair=f'<path d="M138,150 Q134,86 200,84 Q266,86 262,150 Q246,108 200,112 Q154,108 138,150 Z" fill="#E8B9A0" stroke="{INK}" stroke-width="3"/><path d="M200,96 L168,78 L170,112 Z M200,96 L232,78 L230,112 Z" fill="#FF8FB8" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/><circle cx="200" cy="96" r="7" fill="#FF6F9F" stroke="{INK}" stroke-width="2"/>',
  pattern=scallop(232,"#FFFFFF")+'<path d="M200,348 C186,330 166,344 200,370 C234,344 214,330 200,348 Z" fill="#FF8FB8"/>'),
 dict(no="03",en="KOREAN",ja="韓国系",pocket="#E9DCC6",stitch="",rivets=False,eyes="smile",mouth="smile",
  behind=f'<path d="M136,148 Q132,214 150,222 L250,222 Q268,214 264,148 Z" fill="#4A3426" stroke="{INK}" stroke-width="3"/>',
  torso=f'<rect x="146" y="196" width="108" height="60" rx="26" fill="#F3EBDD" stroke="{INK}" stroke-width="2.5"/><path d="M182,197 L200,236 L218,197" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>',
  hair=f'<path d="M138,152 Q134,90 200,88 Q266,90 262,152 Q250,110 204,104 L200,118 L196,104 Q150,110 138,152 Z" fill="#4A3426" stroke="{INK}" stroke-width="3"/><ellipse cx="190" cy="92" rx="66" ry="20" fill="#C9A27A" stroke="{INK}" stroke-width="3" transform="rotate(-8 190 92)"/><circle cx="196" cy="70" r="5" fill="#C9A27A" stroke="{INK}" stroke-width="2"/>',
  pattern=stripes("#D9C7A8",64,220,280,210,22,8)+"".join(f'<circle cx="200" cy="{y}" r="5" fill="#B89B74" stroke="{INK}" stroke-width="1.5"/>' for y in (270,310,350))),
 dict(no="04",en="Y2K",ja="Y2K",pocket="#C7CCE0",stitch="#FF5EC4",rivets=False,eyes="round",mouth="open",
  hair=f'<path d="M136,154 Q132,86 200,84 Q268,86 264,154 Q258,112 226,104 Q200,120 176,104 Q142,112 136,154 Z" fill="#F7D774" stroke="{INK}" stroke-width="3"/><path d="M226,104 Q252,112 262,150 L250,150 Q244,120 222,110 Z" fill="#FF5EC4"/><path d="M156,104 l-12,-10 l2,16 z M156,104 l-14,6 l14,8 z" fill="#5EE6FF" stroke="{INK}" stroke-width="1.5"/>',
  front=f'<path d="M162,140 Q178,132 192,142 Q190,162 176,164 Q160,162 162,140 Z M208,142 Q222,132 238,140 Q240,162 224,164 Q210,162 208,142 Z" fill="#FF5EC4" opacity="0.55" stroke="{INK}" stroke-width="2.5"/><line x1="192" y1="146" x2="208" y2="146" stroke="{INK}" stroke-width="2.5"/>',
  torso=f'<rect x="150" y="198" width="100" height="58" rx="22" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/><text x="200" y="224" text-anchor="middle" font-size="16" font-weight="bold" fill="#FF5EC4">★</text>',
  pattern='<defs><linearGradient id="holo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B8F3FF"/><stop offset="0.5" stop-color="#F7C8FF"/><stop offset="1" stop-color="#FFF2B8"/></linearGradient></defs><rect x="60" y="220" width="280" height="210" fill="url(#holo)"/><path d="M200,330 C188,306 160,312 172,334 C160,350 186,360 200,340 C214,360 240,350 228,334 C240,312 212,306 200,330 Z" fill="#FF5EC4" opacity="0.85" stroke="#2A2230" stroke-width="2"/>'),
 dict(no="05",en="VINTAGE",ja="古着",pocket="#4F78A8",stitch="#F2C14E",eyes="round",mouth="smile",
  torso=f'<rect x="146" y="196" width="108" height="60" rx="26" fill="#C8553D" stroke="{INK}" stroke-width="2.5"/>'+stripes("#F2E8D5",150,204,100,50,14,5,vertical=False),
  hair=f'<path d="M140,122 Q146,80 200,78 Q254,80 260,122 Z" fill="#C9A04A" stroke="{INK}" stroke-width="3"/><path d="M122,126 Q200,104 278,126 L272,140 Q200,122 128,140 Z" fill="#B88E3E" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'+"".join(f'<line x1="{x}" y1="86" x2="{x}" y2="118" stroke="#A97F33" stroke-width="2"/>' for x in range(158,248,12)),
  front=f'<circle cx="178" cy="153" r="14" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="222" cy="153" r="14" fill="none" stroke="{INK}" stroke-width="3"/><line x1="192" y1="153" x2="208" y2="153" stroke="{INK}" stroke-width="3"/>',
  top=f'<path d="M108,232 L136,190" stroke="#4F78A8" stroke-width="12" stroke-linecap="round"/><path d="M292,232 L264,190" stroke="#4F78A8" stroke-width="12" stroke-linecap="round"/><circle cx="110" cy="236" r="7" fill="#D9B44A" stroke="{INK}" stroke-width="2"/><circle cx="290" cy="236" r="7" fill="#D9B44A" stroke="{INK}" stroke-width="2"/>'),
 dict(no="06",en="MODE",ja="モード",pocket="#1E1E22",stitch="",rivets=False,eyes="sleepy",mouth="smile",
  torso=f'<rect x="146" y="188" width="108" height="68" rx="18" fill="#1E1E22" stroke="{INK}" stroke-width="2.5"/>',
  hair=f'<path d="M136,162 Q130,86 200,84 Q270,86 264,130 Q240,110 196,112 Q160,118 152,172 Z" fill="#111114" stroke="{INK}" stroke-width="3"/>',
  front=f'<circle cx="262" cy="178" r="5" fill="none" stroke="#C9CDD4" stroke-width="2.5"/>',
  pattern='<rect x="96" y="262" width="208" height="8" rx="4" fill="#9AA0A8"/>'+"".join(f'<rect x="{x}" y="260" width="4" height="12" fill="#C9CDD4"/>' for x in range(100,300,8))+'<rect x="268" y="256" width="12" height="26" rx="3" fill="#C9CDD4" stroke="#2A2230" stroke-width="1.5"/>'),
]

W,H=1640,1160
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="IPAPGothic">',
     f'<rect width="{W}" height="{H}" fill="#FFF8F0"/>',
     f'<text x="44" y="64" font-size="38" font-weight="bold" fill="{INK}">ポケット住人（仮） 服装の系統別 イメージ案</text>',
     f'<text x="44" y="98" font-size="18" fill="#7A6F7E">服装はポケット（土台）の素材・柄と首まわりで表現／髪・帽子・メガネは付け替えパーツ／顔パーツは差し込み式／NFC はポケット内部</text>']
for i,c in enumerate(chars):
    x=40+(i%3)*400; y=118+(i//3)*510
    svg.append(f'<g transform="translate({x},{y})"><rect x="10" y="10" width="380" height="490" rx="24" fill="#FFFFFF" stroke="#EADFD3" stroke-width="2"/>')
    svg.append(f'<g transform="translate(0,20)">{character(c,i)}</g>')
    svg.append(f'<text x="200" y="468" text-anchor="middle" font-size="26" font-weight="bold" fill="{INK}">{c["no"]}  {c["en"]}</text>')
    svg.append(f'<text x="200" y="490" text-anchor="middle" font-size="16" fill="#7A6F7E">{c["ja"]}</text></g>')
px=1255
svg.append(f'<g transform="translate({px},118)"><rect x="0" y="10" width="345" height="1000" rx="24" fill="#FFFFFF" stroke="#EADFD3" stroke-width="2"/>')
blocks=[("各系統のポイント",["01 ストリート：パーカー、ニット帽、","   カンガルーポケット","02 量産型：リボン、フリル襟、","   レースのポケット","03 韓国系：ベレー帽、カーディガン、","   ニット柄","04 Y2K：色付きサングラス、","   ホログラムのポケット","05 古着：バケットハット、丸メガネ、","   ボーダー、オーバーオール","06 モード：黒一色、片側だけ長い髪、","   ファスナー"]),
 ("作り方のアイデア",["・ポケットの柄は多色印刷か、","  表面に貼る印刷シールで出す","・髪・帽子・メガネは差し込みで","  付け替え。系統を混ぜて遊べる","・音楽ジャンル版と組み合わせて","  「服×音楽」のシリーズにもできる"]),
 ("注意",["・実在ブランドのロゴや、ブランドを","  連想させる柄（定番チェック等）は使わない","・「P-TUNE」は仮の自社ロゴ表記","・ラフのイメージ案です"])]
yy=56
for t,lines in blocks:
    svg.append(f'<text x="24" y="{yy}" font-size="22" font-weight="bold" fill="{INK}">{t}</text>'); yy+=34
    for l in lines: svg.append(f'<text x="24" y="{yy}" font-size="15" fill="{INK}">{l}</text>'); yy+=25
    yy+=30
svg.append('</g></svg>')
open(sys.argv[1],"w",encoding="utf-8").write("\n".join(svg))
