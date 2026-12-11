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

def character(c):
    p=c["pocket"]; s=c["stitch"]
    out=[]
    # keyring
    out.append('<circle cx="66" cy="208" r="20" fill="none" stroke="#B9BEC7" stroke-width="7"/><circle cx="66" cy="208" r="20" fill="none" stroke="#E6E9EE" stroke-width="2"/>')
    out.append(f'<rect x="74" y="218" width="26" height="22" rx="5" fill="{p}"/>')
    # body
    out.append(f'<rect x="146" y="196" width="108" height="60" rx="26" fill="{c["shirt"]}"/>')
    out.append(c.get("behind",""))
    # head
    out.append(f'<circle cx="200" cy="150" r="62" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>')
    out.append(c.get("hair",""))
    out.append(f'<circle cx="166" cy="172" r="9" fill="{CHEEK}" opacity="0.7"/><circle cx="234" cy="172" r="9" fill="{CHEEK}" opacity="0.7"/>')
    out.append(eyes(c["eyes"])); out.append(mouth(c["mouth"]))
    out.append(c.get("front",""))
    # pocket
    out.append(f'<path d="{POCKET}" fill="{p}" stroke="{INK}" stroke-width="3"/>')
    out.append(f'<path d="{STITCH}" fill="none" stroke="{s}" stroke-width="2.5" stroke-dasharray="7 5"/>')
    out.append(f'<circle cx="96" cy="246" r="5" fill="#D9B44A" stroke="{INK}" stroke-width="1.5"/><circle cx="304" cy="246" r="5" fill="#D9B44A" stroke="{INK}" stroke-width="1.5"/>')
    # NFC hint
    out.append(f'<circle cx="200" cy="322" r="34" fill="none" stroke="{s}" stroke-width="2" stroke-dasharray="3 4" opacity="0.8"/>')
    out.append(f'<text x="200" y="327" text-anchor="middle" font-size="15" font-weight="bold" fill="{s}" opacity="0.85" font-family="IPAPGothic">NFC</text>')
    out.append(c.get("emblem",""))
    # hands
    out.append(f'<circle cx="150" cy="232" r="15" fill="{SKIN}" stroke="{INK}" stroke-width="3"/><circle cx="250" cy="232" r="15" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>')
    out.append(c.get("top",""))
    return "\n".join(out)

chars=[
 dict(no="01",en="ROCK",ja="ロック",pocket="#2B2B2E",stitch="#FF4D4D",shirt="#444",eyes="sharp",mouth="grin",
  hair=f'<path d="M137,150 L136,100 L156,116 L160,74 L182,104 L200,62 L218,104 L240,74 L244,116 L264,100 L263,150 Q258,104 200,98 Q142,104 137,150 Z" fill="#E8333A" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>',
  emblem='<path d="M268,262 L252,292 L266,292 L254,320 L284,282 L270,282 L282,262 Z" fill="#FFD23F" stroke="#2A2230" stroke-width="2"/>'),
 dict(no="02",en="HIP-HOP",ja="ヒップホップ",pocket="#3D6FB6",stitch="#FF9F1C",shirt="#F2F2F2",eyes="round",mouth="smirk",
  hair=f'<path d="M137,140 Q138,84 200,82 Q262,84 263,140 L250,132 Q200,116 150,132 Z" fill="#F5C518" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><rect x="186" y="120" width="28" height="10" rx="3" fill="#2A2230"/><path d="M236,92 Q275,70 300,92 Q276,98 250,104 Z" fill="#E0AE00" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>',
  front='<path d="M162,214 Q200,240 238,214" fill="none" stroke="#E5B93A" stroke-width="6" stroke-dasharray="6 3"/>',
  emblem='<text x="268" y="300" text-anchor="middle" font-size="30" font-weight="bold" fill="#FF9F1C" font-family="IPAPGothic">$</text>'),
 dict(no="03",en="JAZZ",ja="ジャズ",pocket="#233A6B",stitch="#E3B85C",shirt="#F5F0E6",eyes="sleepy",mouth="o",
  hair=f'<ellipse cx="200" cy="104" rx="86" ry="14" fill="#5A3B2A" stroke="{INK}" stroke-width="3"/><path d="M150,104 L156,62 Q200,50 244,62 L250,104 Z" fill="#6E4A34" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><rect x="152" y="88" width="96" height="10" fill="#2A2230"/>',
  front='<path d="M182,206 L200,214 L182,222 Z M218,206 L200,214 L218,222 Z" fill="#C8394F" stroke="#2A2230" stroke-width="2" stroke-linejoin="round"/><circle cx="200" cy="214" r="4" fill="#C8394F" stroke="#2A2230" stroke-width="2"/>',
  emblem='<text x="268" y="302" text-anchor="middle" font-size="34" fill="#E3B85C" font-family="IPAPGothic">♪</text>'),
 dict(no="04",en="POP",ja="ポップ",pocket="#FF8FB8",stitch="#FFFFFF",shirt="#FFFFFF",eyes="star",mouth="open",
  behind=f'<circle cx="146" cy="96" r="24" fill="#B58CFF" stroke="{INK}" stroke-width="3"/><circle cx="254" cy="96" r="24" fill="#B58CFF" stroke="{INK}" stroke-width="3"/>',
  hair=f'<path d="M138,148 Q136,88 200,86 Q264,88 262,148 Q250,112 214,110 Q200,124 186,110 Q150,112 138,148 Z" fill="#C8A6FF" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><polygon points="236,96 240,106 251,106 242,112 246,122 236,116 226,122 230,112 221,106 232,106" fill="#FFE14D" stroke="{INK}" stroke-width="1.5"/>',
  front=f'<path d="M140,160 Q146,186 176,184" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="178" cy="184" r="5" fill="#555"/>',
  emblem='<text x="268" y="300" text-anchor="middle" font-size="30" fill="#FFFFFF" font-family="IPAPGothic">♥</text>'),
 dict(no="05",en="CLASSIC",ja="クラシック",pocket="#7A1F3D",stitch="#E8C872",shirt="#222",eyes="round",mouth="smile",
  hair=f'<path d="M138,150 Q132,86 200,84 Q268,86 262,150 Q256,118 230,108 Q196,126 160,112 Q142,124 138,150 Z" fill="#5B3A29" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>',
  front='<path d="M186,206 L200,218 L214,206" fill="#fff" stroke="#2A2230" stroke-width="2"/>',
  top='<line x1="258" y1="224" x2="312" y2="150" stroke="#F5F5F5" stroke-width="5" stroke-linecap="round"/><line x1="258" y1="224" x2="312" y2="150" stroke="#2A2230" stroke-width="1" /><circle cx="256" cy="226" r="5" fill="#5B3A29"/>',
  emblem='<text x="268" y="302" text-anchor="middle" font-size="34" fill="#E8C872" font-family="IPAPGothic">♫</text>'),
 dict(no="06",en="ELECTRO",ja="エレクトロ",pocket="#2D1B4E",stitch="#3DF5FF",shirt="#1E1E2E",eyes="round",mouth="cat",
  hair=f'<path d="M138,140 Q140,86 200,84 Q260,86 262,140 Q240,108 200,106 Q160,108 138,140 Z" fill="#D9DEE8" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>',
  front=f'<rect x="160" y="138" width="80" height="26" rx="13" fill="#3DF5FF" opacity="0.45" stroke="{INK}" stroke-width="2.5"/><path d="M132,150 Q130,72 200,70 Q270,72 268,150" fill="none" stroke="{INK}" stroke-width="7"/><rect x="122" y="132" width="22" height="40" rx="9" fill="#FF3DCB" stroke="{INK}" stroke-width="3"/><rect x="256" y="132" width="22" height="40" rx="9" fill="#FF3DCB" stroke="{INK}" stroke-width="3"/>',
  emblem='<path d="M254,292 L262,280 L270,300 L278,272 L286,292" fill="none" stroke="#3DF5FF" stroke-width="3" stroke-linejoin="round"/>'),
]

W,H=1640,1160
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="IPAPGothic">',
     f'<rect width="{W}" height="{H}" fill="#FFF8F0"/>',
     f'<text x="44" y="64" font-size="38" font-weight="bold" fill="{INK}">ポケット住人（仮）キャラクター イメージ案</text>',
     f'<text x="44" y="98" font-size="18" fill="#7A6F7E">ポケット型の土台から顔を出す人型6種／音楽ジャンル別／顔パーツは差し込み式で付け替え可／NFC はポケット内部に封入</text>']
for i,c in enumerate(chars):
    x=40+(i%3)*400; y=118+(i//3)*510
    svg.append(f'<g transform="translate({x},{y})"><rect x="10" y="10" width="380" height="490" rx="24" fill="#FFFFFF" stroke="#EADFD3" stroke-width="2"/>')
    svg.append(f'<g transform="translate(0,20)">{character(c)}</g>')
    svg.append(f'<text x="200" y="468" text-anchor="middle" font-size="26" font-weight="bold" fill="{INK}">{c["no"]}  {c["en"]}</text>')
    svg.append(f'<text x="200" y="490" text-anchor="middle" font-size="16" fill="#7A6F7E">{c["ja"]}</text></g>')

# right panel
px=1255
svg.append(f'<g transform="translate({px},118)"><rect x="0" y="10" width="345" height="1000" rx="24" fill="#FFFFFF" stroke="#EADFD3" stroke-width="2"/>')
svg.append(f'<text x="24" y="56" font-size="22" font-weight="bold" fill="{INK}">A. 顔パーツ（差し込み式）</text>')
# head with holes
svg.append(f'<circle cx="110" cy="170" r="72" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>')
for cx,cy in [(86,160),(134,160)]:
    svg.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="3.5" fill="#B59A86"/>')
svg.append(f'<circle cx="110" cy="196" r="7" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/><circle cx="110" cy="196" r="3.5" fill="#B59A86"/>')
svg.append(f'<text x="110" y="268" text-anchor="middle" font-size="14" fill="#7A6F7E">頭（穴あき）</text>')
# parts
def part(x,y,inner,label):
    return (f'<g transform="translate({x},{y})"><rect x="-4" y="16" width="8" height="18" fill="#B9A08C" stroke="{INK}" stroke-width="1.5"/>'
            f'<circle cx="0" cy="0" r="20" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>{inner}'
            f'<text x="0" y="54" text-anchor="middle" font-size="13" fill="#7A6F7E">{label}</text></g>')
svg.append(part(250,110,f'<ellipse cx="0" cy="0" rx="7" ry="9" fill="{INK}"/>',"目パーツ"))
svg.append(part(250,210,f'<path d="M-10,-3 Q0,12 10,-3 Z" fill="#C8394F" stroke="{INK}" stroke-width="2"/>',"口パーツ"))
svg.append(f'<path d="M222,120 L162,154" stroke="#FF8FB8" stroke-width="3" marker-end="url(#ar)"/><path d="M222,218 L140,198" stroke="#FF8FB8" stroke-width="3" marker-end="url(#ar)"/>')
svg.append(f'<text x="24" y="310" font-size="15" fill="{INK}">・裏の突起を頭の穴に差し込む</text>')
svg.append(f'<text x="24" y="334" font-size="15" fill="{INK}">・穴と突起のすき間は 0.1〜0.2mm</text>')
svg.append(f'<text x="24" y="358" font-size="15" fill="{INK}">  （試作で調整）</text>')
svg.append(f'<text x="24" y="382" font-size="15" fill="{INK}">・6種で共通の穴位置にして</text>')
svg.append(f'<text x="24" y="406" font-size="15" fill="{INK}">  ほかのキャラと入れ替え可能に</text>')

svg.append(f'<text x="24" y="470" font-size="22" font-weight="bold" fill="{INK}">B. ポケット断面（NFC）</text>')
# cross-section
svg.append(f'<g transform="translate(40,500)">'
           f'<rect x="0" y="0" width="265" height="110" rx="14" fill="#3D6FB6" stroke="{INK}" stroke-width="3"/>'
           f'<rect x="20" y="44" width="225" height="22" rx="4" fill="#FFF8F0" stroke="{INK}" stroke-width="2" stroke-dasharray="5 4"/>'
           f'<rect x="72" y="49" width="120" height="12" rx="3" fill="#3DD68C" stroke="{INK}" stroke-width="1.5"/>'
           f'<text x="132" y="59" text-anchor="middle" font-size="10" font-weight="bold" fill="{INK}">NFC タグ</text>'
           f'<text x="132" y="28" text-anchor="middle" font-size="13" fill="#FFFFFF">表側</text>'
           f'<text x="132" y="94" text-anchor="middle" font-size="13" fill="#FFFFFF">裏側</text></g>')
svg.append(f'<text x="24" y="650" font-size="15" fill="{INK}">・印刷を途中で一時停止して</text>')
svg.append(f'<text x="24" y="674" font-size="15" fill="{INK}">  NFC タグを置き、続きで封入</text>')
svg.append(f'<text x="24" y="698" font-size="15" fill="{INK}">・キャラごとにジャンル別の</text>')
svg.append(f'<text x="24" y="722" font-size="15" fill="{INK}">  プレイリストなどを登録</text>')
svg.append(f'<text x="24" y="746" font-size="15" fill="{INK}">・金属パーツは NFC から離す</text>')

svg.append(f'<text x="24" y="810" font-size="22" font-weight="bold" fill="{INK}">C. 未定のこと</text>')
for k,t in enumerate(["キャラクター名・シリーズ名","サイズ（全高 約40〜50mm 想定）","配色・顔パーツの種類","商標の調査（名前を決めた後）"]):
    svg.append(f'<text x="24" y="{846+k*28}" font-size="15" fill="{INK}">・{t}</text>')
svg.append(f'<text x="24" y="986" font-size="13" fill="#9A8F9E">※ ラフのイメージ案です</text></g>')
svg.append('<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#FF8FB8"/></marker></defs>')
svg.append('</svg>')
open(sys.argv[1],"w",encoding="utf-8").write("\n".join(svg))
