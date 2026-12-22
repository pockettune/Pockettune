import os, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.formula import ArrayFormula

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

FONT = 'Meiryo'
HEAD_FILL = PatternFill('solid', fgColor='1F3864')
INPUT_FILL = PatternFill('solid', fgColor='FFF9E5')   # 入力するところ
CALC_FILL = PatternFill('solid', fgColor='EEF2F7')    # 自動計算（触らない）
thin = Side(style='thin', color='BFBFBF')
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
YEN = '"¥"#,##0;[Red]-"¥"#,##0'
DATE = 'yyyy/mm/dd'
PCT = '0.0%'


def base_font(ws):
    pass


def header(ws, row, cols, widths=None):
    for i, name in enumerate(cols, 1):
        c = ws.cell(row=row, column=i, value=name)
        c.font = Font(name=FONT, bold=True, color='FFFFFF', size=10)
        c.fill = HEAD_FILL
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        c.border = BORDER
    ws.row_dimensions[row].height = 30
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[L(i)].width = w
    ws.freeze_panes = ws.cell(row=row + 1, column=1)


def style_range(ws, r1, r2, c1, c2, fill=None, fmt=None):
    for r in range(r1, r2 + 1):
        for c in range(c1, c2 + 1):
            cell = ws.cell(row=r, column=c)
            cell.font = Font(name=FONT, size=10)
            cell.border = BORDER
            if fill:
                cell.fill = fill
            if fmt:
                cell.number_format = fmt


def title(ws, text, sub=None):
    ws['A1'] = text
    ws['A1'].font = Font(name=FONT, bold=True, size=14)
    if sub:
        ws['A2'] = sub
        ws['A2'].font = Font(name=FONT, size=9, color='595959')


def dv_list(ws, formula, rng, prompt=None):
    dv = DataValidation(type='list', formula1=formula, allow_blank=True)
    dv.error = 'リストから選んでください'
    dv.errorTitle = '入力エラー'
    if prompt:
        dv.prompt = prompt
    ws.add_data_validation(dv)
    dv.add(rng)


def howto(wb, lines):
    ws = wb.create_sheet('使い方', 0)
    ws.column_dimensions['A'].width = 110
    for i, t in enumerate(lines, 1):
        c = ws.cell(row=i, column=1, value=t)
        c.font = Font(name=FONT, size=11, bold=(i == 1))
        c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.cell(row=len(lines) + 2, column=1, value='色の意味').font = Font(name=FONT, bold=True)
    a = ws.cell(row=len(lines) + 3, column=1, value='薄い黄色：入力するところ')
    a.fill = INPUT_FILL; a.font = Font(name=FONT)
    b = ws.cell(row=len(lines) + 4, column=1, value='薄い青：自動で計算されるところ（消したり上書きしたりしない）')
    b.fill = CALC_FILL; b.font = Font(name=FONT)
    return ws


N = 500  # 入力できる行数

# ─────────────────────────────────────────────
# 1. 注文・制作管理表
# ─────────────────────────────────────────────
wb = Workbook()
ws = wb.active
ws.title = '注文一覧'
# 設定シート（納期の目標と休業日）
cfg = wb.create_sheet('設定')
title(cfg, '納期の目標と休業日', '発送期限の計算に使います。数字と休業日は自由に直してください。')
cfg['A4'] = 'オーダーメイド：入稿から何営業日で発送するか（社内目標）'; cfg['B4'] = 5
cfg['C4'] = 'サイトの表記が 5〜7／7／7〜14営業日とばらばらなので、一番短い5で警告を出す。表記を統一したら合わせる'
cfg['A5'] = '既製品（Pocket Tag）：注文から何営業日で発送するか（社内目標）'; cfg['B5'] = 2
cfg['C5'] = '商品ページの「2営業日以内」に合わせた。配送ページ（2〜5）・特商法表記（3〜5）と統一したら合わせる'
for r in (4, 5):
    cfg.cell(row=r, column=2).fill = INPUT_FILL; cfg.cell(row=r, column=2).border = BORDER
    cfg.cell(row=r, column=3).font = Font(name=FONT, size=9, color='595959')
cfg['A7'] = '休業日（土日以外。祝日・年末年始・お休みの日を足す）'; cfg['A7'].font = Font(name=FONT, bold=True)
cfg['A8'] = '日付'; cfg['B8'] = '内容'
for c in ('A8', 'B8'):
    cfg[c].font = Font(name=FONT, bold=True, color='FFFFFF'); cfg[c].fill = HEAD_FILL
import datetime as dt
hol = [
    ('2026-12-29', '年末年始休み（仮）'), ('2026-12-30', '年末年始休み（仮）'), ('2026-12-31', '年末年始休み（仮）'),
    ('2027-01-01', '元日'), ('2027-01-02', '年末年始休み（仮）'), ('2027-01-03', '年末年始休み（仮）'),
    ('2027-01-11', '成人の日'), ('2027-02-11', '建国記念の日'), ('2027-02-23', '天皇誕生日'),
    ('2027-03-22', '春分の日の振替休日'), ('2027-04-29', '昭和の日'), ('2027-05-03', '憲法記念日'),
    ('2027-05-04', 'みどりの日'), ('2027-05-05', 'こどもの日'), ('2027-07-19', '海の日'),
    ('2027-08-11', '山の日'), ('2027-09-20', '敬老の日'), ('2027-09-23', '秋分の日'),
    ('2027-10-11', 'スポーツの日'), ('2027-11-03', '文化の日'), ('2027-11-23', '勤労感謝の日'),
]
HOL_END = 108
for i, (d, n) in enumerate(hol, 9):
    cfg.cell(row=i, column=1, value=dt.date.fromisoformat(d)); cfg.cell(row=i, column=2, value=n)
for r in range(9, HOL_END + 1):
    cfg.cell(row=r, column=1).number_format = DATE
    for c in (1, 2):
        cfg.cell(row=r, column=c).fill = INPUT_FILL; cfg.cell(row=r, column=c).border = BORDER
cfg.column_dimensions['A'].width = 58; cfg.column_dimensions['B'].width = 22; cfg.column_dimensions['C'].width = 70
cfg['E3'] = '担当者一覧（ここに名前を入れると「注文一覧」の担当者で選べる）'; cfg['E3'].font = Font(name=FONT, bold=True)
cfg['E4'] = '担当者'; cfg['E4'].font = Font(name=FONT, bold=True, color='FFFFFF'); cfg['E4'].fill = HEAD_FILL
for r in range(5, 25):
    cfg.cell(row=r, column=5).fill = INPUT_FILL; cfg.cell(row=r, column=5).border = BORDER
cfg.column_dimensions['E'].width = 20
HOL = f'設定!$A$9:$A${HOL_END}'

cols = ['注文日（入金確認日）', '注文番号', 'お客様名', '販売経路', '商品', 'タイプ・色', '数量', '金額（税込・送料込み）',
        '入稿日（画像受領日）', '状態', '担当者', '発送期限（社内目標）', '残り営業日（マイナス＝遅れ）', '発送日', '配送方法', '追跡番号', '入金確認', 'メモ']
header(ws, 1, cols, [13, 12, 16, 12, 18, 16, 7, 14, 14, 11, 12, 14, 13, 12, 14, 18, 10, 30])
R1, R2 = 2, N + 1
style_range(ws, R1, R2, 1, 18, INPUT_FILL)
for c in (12, 13):
    style_range(ws, R1, R2, c, c, CALC_FILL)
for c in (1, 9, 12, 14):
    style_range(ws, R1, R2, c, c, None, DATE)
style_range(ws, R1, R2, 8, 8, None, YEN)
for r in range(R1, R2 + 1):
    # オーダーメイド：入稿日から／既製品（Pocket Tag）：注文日から
    ws.cell(row=r, column=12, value=(
        f'=IF(I{r}<>"",WORKDAY(I{r},設定!$B$4,{HOL}),'
        f'IF(AND(A{r}<>"",LEFT(E{r},10)="Pocket Tag"),WORKDAY(A{r},設定!$B$5,{HOL}),""))'))
    # 期限前：今日から期限までの営業日（今日を除く）／期限後：遅れた営業日をマイナスで
    ws.cell(row=r, column=13, value=(
        f'=IF(OR(L{r}="",N{r}<>"",J{r}="発送済み",J{r}="キャンセル"),"",'
        f'IF(L{r}>=TODAY(),NETWORKDAYS(TODAY(),L{r},{HOL})-1,-(NETWORKDAYS(L{r},TODAY(),{HOL})-1)))'))
dv_list(ws, '"入稿待ち,制作中,発送準備,発送済み,キャンセル"', f'J{R1}:J{R2}')
dv_list(ws, '"Pocket Tune（CDジャケット）,Pocket Tune（ゲームパッケージ）,Pocket Tune（フォトアルバム）,Pocket Tag（logo design）,その他"', f'E{R1}:E{R2}')
dv_list(ws, '"Wixサイト,POP UP SHOP,委託・卸,法人・団体,Instagram DM,その他"', f'D{R1}:D{R2}')
dv_list(ws, '"クリックポスト,宅急便コンパクト,レターパック,手渡し,その他"', f'O{R1}:O{R2}')
dv_list(ws, '"済み,未"', f'Q{R1}:Q{R2}')
dv_list(ws, f'=設定!$E$5:$E$24', f'K{R1}:K{R2}', '担当者は「設定」シートの担当者一覧から選ぶ')
red = PatternFill('solid', fgColor='F8CBAD')
yellow = PatternFill('solid', fgColor='FFE699')
green = PatternFill('solid', fgColor='D9EAD3')
ws.conditional_formatting.add(f'A{R1}:R{R2}', FormulaRule(formula=[f'OR($J{R1}="発送済み",$N{R1}<>"")'], fill=green, stopIfTrue=True))
ws.conditional_formatting.add(f'A{R1}:R{R2}', FormulaRule(formula=[f'AND(ISNUMBER($L{R1}),$J{R1}<>"キャンセル",$L{R1}<TODAY())'], fill=red, stopIfTrue=True))
ws.conditional_formatting.add(f'A{R1}:R{R2}', FormulaRule(formula=[f'AND(ISNUMBER($M{R1}),$M{R1}<=2)'], fill=yellow))

s = wb.create_sheet('集計')
title(s, '注文の集計', '「注文一覧」から自動で数えます。1行＝1商品なので、件数は「行数」です。年を変えると月ごとの数字が変わります。')
s['A4'] = '年'; s['B4'] = '=YEAR(TODAY())'
s['C4'] = '← 今年が自動で入る。ほかの年を見たいときは数字を直接入れる'
s['C4'].font = Font(name=FONT, size=9, color='595959')
s['B4'].fill = INPUT_FILL
s['A6'] = '状態'; s['B6'] = '行数'
for i, st in enumerate(['入稿待ち', '制作中', '発送準備', '発送済み', 'キャンセル'], 7):
    s.cell(row=i, column=1, value=st)
    s.cell(row=i, column=2, value=f'=COUNTIF(注文一覧!$J:$J,A{i})')
s['A13'] = '発送期限を過ぎて未発送'
s['B13'] = f'=COUNTIFS(注文一覧!$M$2:$M${R2},"<0")'
s['F6'] = '担当者'; s['G6'] = '未発送の行数'; s['H6'] = 'うち期限切れ'
for i in range(20):
    r = 7 + i
    s.cell(row=r, column=6, value=f'=IF(設定!E{5+i}="","",設定!E{5+i})')
    s.cell(row=r, column=7, value=f'=IF(F{r}="","",COUNTIFS(注文一覧!$K$2:$K${R2},F{r},注文一覧!$J$2:$J${R2},"<>発送済み",注文一覧!$J$2:$J${R2},"<>キャンセル",注文一覧!$A$2:$A${R2},"<>"))')
    s.cell(row=r, column=8, value=f'=IF(F{r}="","",COUNTIFS(注文一覧!$K$2:$K${R2},F{r},注文一覧!$M$2:$M${R2},"<0"))')
for r in range(6, 27):
    for c in (6, 7, 8):
        cell = s.cell(row=r, column=c); cell.border = BORDER; cell.font = Font(name=FONT, size=10, bold=(r == 6))
        if r > 6 and c > 6: cell.fill = CALC_FILL
s.cell(row=27, column=6, value='担当者が空欄の未発送').font = Font(name=FONT, size=10)
s.cell(row=27, column=7, value=f'=SUMPRODUCT((注文一覧!$K$2:$K${R2}="")*(注文一覧!$A$2:$A${R2}<>"")*(注文一覧!$J$2:$J${R2}<>"発送済み")*(注文一覧!$J$2:$J${R2}<>"キャンセル"))').fill = CALC_FILL
s.column_dimensions['F'].width = 22; s.column_dimensions['G'].width = 14; s.column_dimensions['H'].width = 14
s['A15'] = '月'; s['B15'] = '行数'; s['C15'] = '販売数'; s['D15'] = '売上（税込・キャンセル除く）'
for m in range(1, 13):
    r = 15 + m
    s.cell(row=r, column=1, value=f'{m}月')
    start = f'DATE($B$4,{m},1)'
    end = f'EDATE(DATE($B$4,{m},1),1)'
    s.cell(row=r, column=2, value=f'=COUNTIFS(注文一覧!$A$2:$A${R2},">="&{start},注文一覧!$A$2:$A${R2},"<"&{end},注文一覧!$J$2:$J${R2},"<>キャンセル")')
    s.cell(row=r, column=3, value=f'=SUMIFS(注文一覧!$G$2:$G${R2},注文一覧!$A$2:$A${R2},">="&{start},注文一覧!$A$2:$A${R2},"<"&{end},注文一覧!$J$2:$J${R2},"<>キャンセル")')
    s.cell(row=r, column=4, value=f'=SUMIFS(注文一覧!$H$2:$H${R2},注文一覧!$A$2:$A${R2},">="&{start},注文一覧!$A$2:$A${R2},"<"&{end},注文一覧!$J$2:$J${R2},"<>キャンセル")')
s.cell(row=28, column=1, value='合計')
for c in (2, 3, 4):
    s.cell(row=28, column=c, value=f'=SUM({L(c)}16:{L(c)}27)')
for row in s.iter_rows(min_row=4, max_row=28, max_col=4):
    for c in row:
        c.font = Font(name=FONT, size=10, bold=c.row in (6, 15, 28))
        if c.value is not None:
            c.border = BORDER
for r in range(16, 29):
    s.cell(row=r, column=4).number_format = YEN
for r in list(range(7, 12)) + [13] + list(range(16, 29)):
    for c in range(2, 5):
        if s.cell(row=r, column=c).value is not None:
            s.cell(row=r, column=c).fill = CALC_FILL
s.column_dimensions['A'].width = 26
for c in 'BCD':
    s.column_dimensions[c].width = 16

howto(wb, [
    '注文・制作管理表の使い方',
    '1. 注文が入ったら「注文一覧」に1行追加する。1行＝1商品。Tune と Tag を一緒に買った注文は、同じ注文番号で2行にする（集計の数は「行数」になる）。',
    '2. 金額は、お客様が払った総額（税込・送料込み）を1行目に入れ、同じ注文の2行目以降は商品代だけにするなど、決めたやり方でそろえる。',
    '3. オーダーメイドは、画像を受け取った日を「入稿日」に入れる。既製品（Pocket Tag）は注文日（入金確認日）から期限を計算する。',
    '   「担当者」には、その注文を作る・送る人を選ぶ。名前は「設定」シートの担当者一覧に入れておく。「集計」で担当者ごとの未発送の数が見られる。',
    '4. 「状態」を 入稿待ち → 制作中 → 発送準備 → 発送済み と変えていく。発送したら発送日と追跡番号を入れる。',
    '5. 行の色：赤＝発送期限を過ぎている／黄＝期限まで2営業日以内／緑＝発送済み。',
    '6. 「集計」シートで、状態ごとの行数と月ごとの売上が見られる。',
    '※ 発送期限は「設定」シートの社内目標（オーダーメイド5営業日・既製品2営業日）と休業日で計算する。休業日は年末年始・祝日を入れてある（年末年始は仮。2028年以降の祝日は毎年足す）。',
    '個人情報の扱い',
    '・Wix の CSV には住所・メール・電話も入っている。この表に貼るのは必要な列（注文日〜金額）だけにする。',
    '・このファイルを人に送ったり、共有設定で公開したりしない。クラウドに置く・共有の PC で使う場合はパスワードをかける。',
    '・保管期間を決めて（例：取引から7年。帳簿の保存期間に合わせる）、過ぎた行は消す。',
    '・AI や外部のサービスに、このファイルをそのまま渡さない（名前の列を消してから渡す）。',
])
wb.save(os.path.join(OUT, '01_注文・制作管理表.xlsx'))

# ─────────────────────────────────────────────
# 2. 売上・経費の記録
# ─────────────────────────────────────────────
wb = Workbook()
k = wb.active
k.title = '科目'
title(k, '科目の一覧', '「記録」シートの科目はここから選びます。科目を足したいときは、この表の下に追加する。')
acc = [
    ('売上', '売上高', 'Wix・POP UP SHOP・卸・法人などの売上'),
    ('売上', '雑収入', '売上以外の収入（ポイント、補助金など）'),
    ('経費', '仕入高', 'NFC チップ・キーホルダーの材料など、商品になるもの'),
    ('経費', '荷造運賃', '商品を送る送料、梱包材'),
    ('経費', '支払手数料', 'Wix の決済手数料、売上に応じた販売手数料（委託先・イベントの歩合）、振込手数料'),
    ('経費', '広告宣伝費', 'SNS 広告、チラシ、ショップカード、サンプル配布'),
    ('経費', '消耗品費', '10万円未満の道具・備品、ディスプレイ用品、文房具（青色申告の30万円未満の特例は税理士に確認）'),
    ('経費', '通信費', 'Wix のプラン、ドメイン、スマホ・ネット代、切手'),
    ('経費', '旅費交通費', '電車・ガソリン・駐車場・高速代（営業・出店）'),
    ('経費', '賃借料', '決まった金額のブース代・出店料（場所を借りる代金）。出店料はどちらかに決めて毎回そろえる'),
    ('経費', '地代家賃', '事務所の家賃。自宅兼事務所なら仕事で使う割合だけ（家事按分）'),
    ('経費', '水道光熱費', '電気代など。自宅兼事務所なら仕事で使う割合だけ'),
    ('経費', '減価償却費', '10万円以上の機械・PC など（数年に分けて経費にする。税理士に確認）'),
    ('経費', '外注費', 'デザインや制作を外に頼んだ代金'),
    ('経費', '会議費', '打ち合わせの飲食代'),
    ('経費', '接待交際費', '取引先への贈答・接待'),
    ('経費', '研修費', '本・講座・セミナー'),
    ('経費', '租税公課', '印紙、事業税など'),
    ('経費', '雑費', 'どれにも当てはまらない少額のもの'),
]
header(k, 4, ['区分', '科目', 'こんなときに使う'], [8, 14, 60])
k.freeze_panes = None
for i, (a, b, c) in enumerate(acc, 5):
    for j, v in enumerate((a, b, c), 1):
        cell = k.cell(row=i, column=j, value=v)
        cell.font = Font(name=FONT, size=10); cell.border = BORDER
ACC_END = 40  # 追加用の余白込み

ws = wb.create_sheet('記録', 0)
cols = ['日付', '区分', '科目', '内容', '取引先', '金額（税込）', '支払・入金方法', '領収書・請求書', 'インボイス（登録番号あり）', 'メモ']
header(ws, 1, cols, [12, 8, 13, 32, 18, 13, 16, 12, 14, 30])
style_range(ws, R1, R2, 1, 10, INPUT_FILL)
style_range(ws, R1, R2, 1, 1, None, DATE)
style_range(ws, R1, R2, 6, 6, None, YEN)
dv_list(ws, '"売上,経費"', f'B{R1}:B{R2}')
dv_list(ws, f'=科目!$B$5:$B${ACC_END}', f'C{R1}:C{R2}')
dv_list(ws, '"現金,銀行振込,クレジットカード,Wix決済,PayPay,その他"', f'G{R1}:G{R2}')
dv_list(ws, '"あり,なし"', f'H{R1}:H{R2}')
dv_list(ws, '"あり,なし,不明"', f'I{R1}:I{R2}')
ws.conditional_formatting.add(f'A{R1}:J{R2}', FormulaRule(formula=[f'AND($B{R1}<>"",$C{R1}<>"",IFERROR(INDEX(科目!$A$5:$A${ACC_END},MATCH($C{R1},科目!$B$5:$B${ACC_END},0))<>$B{R1},TRUE))'], fill=PatternFill('solid', fgColor='FFE699')))
ws.conditional_formatting.add(f'A{R1}:J{R2}', FormulaRule(formula=[f'AND($B{R1}="経費",$H{R1}="なし")'], fill=PatternFill('solid', fgColor='F8CBAD')))

s = wb.create_sheet('月次集計', 1)
title(s, '月ごとの売上・経費・利益', '「記録」から自動で計算します。年を変えると数字が変わります。金額は税込。')
s['A4'] = '年'; s['B4'] = '=YEAR(TODAY())'; s['B4'].fill = INPUT_FILL
s['C4'] = '← 今年が自動で入る。ほかの年は数字を直接入れる。※ 仕入れは買った月の経費にしているので、この「利益」は決算の利益とは違う（期末の在庫の調整が入っていない）'
s['C4'].font = Font(name=FONT, size=9, color='595959')
hdr = ['月', '売上', '経費', '利益（売上−経費）', '利益の累計']
for j, h in enumerate(hdr, 1):
    c = s.cell(row=6, column=j, value=h); c.font = Font(name=FONT, bold=True, color='FFFFFF'); c.fill = HEAD_FILL; c.border = BORDER
for m in range(1, 13):
    r = 6 + m
    st = f'DATE($B$4,{m},1)'; en = f'EDATE(DATE($B$4,{m},1),1)'
    s.cell(row=r, column=1, value=f'{m}月')
    for col, kind in ((2, '売上'), (3, '経費')):
        s.cell(row=r, column=col, value=f'=SUMIFS(記録!$F$2:$F${R2},記録!$B$2:$B${R2},"{kind}",記録!$A$2:$A${R2},">="&{st},記録!$A$2:$A${R2},"<"&{en})')
    s.cell(row=r, column=4, value=f'=B{r}-C{r}')
    s.cell(row=r, column=5, value=f'=D{r}' if m == 1 else f'=E{r-1}+D{r}')
s.cell(row=19, column=1, value='年間合計')
for c in (2, 3, 4):
    s.cell(row=19, column=c, value=f'=SUM({L(c)}7:{L(c)}18)')
for r in range(7, 20):
    for c in range(1, 6):
        cell = s.cell(row=r, column=c)
        cell.font = Font(name=FONT, size=10, bold=(r == 19)); cell.border = BORDER
        if c > 1:
            cell.number_format = YEN; cell.fill = CALC_FILL
# 科目別 × 月
s.cell(row=22, column=1, value='科目別（月ごと）').font = Font(name=FONT, bold=True, size=12)
s.cell(row=23, column=1, value='科目')
for m in range(1, 13):
    s.cell(row=23, column=1 + m, value=f'{m}月')
s.cell(row=23, column=14, value='年間')
for j in range(1, 15):
    c = s.cell(row=23, column=j); c.font = Font(name=FONT, bold=True, color='FFFFFF'); c.fill = HEAD_FILL; c.border = BORDER
for i in range(ACC_END - 4):
    r = 24 + i
    s.cell(row=r, column=1, value=f'=IF(科目!B{5+i}="","",科目!B{5+i})')
    for m in range(1, 13):
        st = f'DATE($B$4,{m},1)'; en = f'EDATE(DATE($B$4,{m},1),1)'
        s.cell(row=r, column=1 + m, value=f'=IF($A{r}="","",SUMIFS(記録!$F$2:$F${R2},記録!$C$2:$C${R2},$A{r},記録!$A$2:$A${R2},">="&{st},記録!$A$2:$A${R2},"<"&{en}))')
    s.cell(row=r, column=14, value=f'=IF($A{r}="","",SUM(B{r}:M{r}))')
    for j in range(1, 15):
        cell = s.cell(row=r, column=j); cell.font = Font(name=FONT, size=10); cell.border = BORDER
        if j > 1:
            cell.number_format = YEN; cell.fill = CALC_FILL
s.column_dimensions['A'].width = 14
for j in range(2, 15):
    s.column_dimensions[L(j)].width = 11
s.column_dimensions['D'].width = 16

howto(wb, [
    '売上・経費の記録の使い方',
    '1. お金が入ったら・出たら「記録」に1行追加する。金額は税込で入れる。',
    '   Wix の売上は、振り込まれた額ではなく「注文の総額（税込・お客様から受け取った送料を含む）」で入れ、引かれた決済手数料は「支払手数料」として別の行に入れる。委託販売・イベントで手数料を引かれて精算される場合も同じ。',
    '   返金・キャンセルは、売上の金額をマイナスで入れる（例：−2,000）。',
    '2. 区分（売上／経費）と科目はリストから選ぶ。どの科目か迷ったら「科目」シートの説明を見る。',
    '   区分（売上／経費）と科目の区分が合わないときは、行が黄色になる。',
    '3. 領収書・請求書がない経費は行が赤くなる。あとで探して、日付順に保管する（紙ならファイル、電子ならフォルダ）。',
    '4. 「月次集計」で、月ごとの売上・経費・利益と、科目ごとの金額が見られる。',
    '5. 毎月1回（例：翌月5日まで）に前の月の分を入れ終える習慣にすると、決算・確定申告が楽になる。',
    '※ 「取引先」に個人のお客様の名前を入れる場合は、ファイルを人に送ったり公開したりしない。',
    '※ 会計ソフト（freee・マネーフォワードなど）を使っている場合は、二重に付けない。会計ソフトに一本化し、このファイルは使わない。',
    '※ 科目は一般的な分け方。最終的な処理は税理士さんか会計ソフトの設定に合わせる。同じ種類の支払いは、毎回同じ科目にそろえる。',
])
wb.save(os.path.join(OUT, '02_売上・経費の記録.xlsx'))

# ─────────────────────────────────────────────
# 3. 在庫・材料管理表
# ─────────────────────────────────────────────
wb = Workbook()
ws = wb.active
ws.title = '在庫一覧'
cols = ['品目', '区分', '単位', '最初の数（棚卸し）', '入庫の合計', '出庫の合計', '今の数', '発注の目安（この数を切ったら発注）', '状態', '仕入先', '仕入単価（1個の原価）', '在庫金額', 'メモ']
header(ws, 1, cols, [26, 10, 7, 12, 11, 11, 10, 16, 10, 18, 12, 12, 30])
items = [
    ('NFC チップ（タグ）', '材料', '枚'),
    ('Pocket Tune 本体（CD ジャケット型）', '材料', '個'),
    ('Pocket Tune 本体（ゲームパッケージ型）', '材料', '個'),
    ('Pocket Tune 本体（フォトアルバム型）', '材料', '個'),
    ('印刷用紙・シール', '材料', '枚'),
    ('ボールチェーン・金具', '材料', '個'),
    ('Pocket Tag（グリーン）', '完成品', '個'),
    ('Pocket Tag（ブルー）', '完成品', '個'),
    ('Pocket Tag（ブラック）', '完成品', '個'),
    ('Pocket Tag（ピンク）', '完成品', '個'),
    ('Pocket Tag（レッド）', '完成品', '個'),
    ('Pocket Tag（パープル）', '完成品', '個'),
    ('OPP 袋', '梱包材', '枚'),
    ('台紙・説明カード', '梱包材', '枚'),
    ('発送用封筒（クリックポスト用）', '梱包材', '枚'),
    ('緩衝材', '梱包材', '個'),
]
IR1, IR2 = 2, 101
style_range(ws, IR1, IR2, 1, 13, INPUT_FILL)
for c in (5, 6, 7, 9, 12):
    style_range(ws, IR1, IR2, c, c, CALC_FILL)
style_range(ws, IR1, IR2, 11, 12, None, YEN)
for i, (n, kind, unit) in enumerate(items):
    r = IR1 + i
    ws.cell(row=r, column=1, value=n); ws.cell(row=r, column=2, value=kind); ws.cell(row=r, column=3, value=unit)
for r in range(IR1, IR2 + 1):
    ws.cell(row=r, column=5, value=f'=IF(A{r}="","",SUMIFS(入出庫!$C:$C,入出庫!$B:$B,A{r}))')
    ws.cell(row=r, column=6, value=f'=IF(A{r}="","",SUMIFS(入出庫!$D:$D,入出庫!$B:$B,A{r}))')
    ws.cell(row=r, column=7, value=f'=IF(A{r}="","",N(D{r})+E{r}-F{r})')
    ws.cell(row=r, column=9, value=f'=IF(OR(A{r}="",H{r}=""),"",IF(G{r}<=H{r},"要発注","OK"))')
    ws.cell(row=r, column=12, value=f'=IF(OR(A{r}="",K{r}=""),"",G{r}*K{r})')
dv_list(ws, '"材料,完成品,梱包材,その他"', f'B{IR1}:B{IR2}')
ws.conditional_formatting.add(f'A{IR1}:M{IR2}', FormulaRule(formula=[f'$I{IR1}="要発注"'], fill=PatternFill('solid', fgColor='F8CBAD')))
ws.cell(row=IR2 + 2, column=11, value='在庫金額の合計').font = Font(name=FONT, bold=True)
t = ws.cell(row=IR2 + 2, column=12, value=f'=SUM(L{IR1}:L{IR2})'); t.number_format = YEN; t.fill = CALC_FILL; t.font = Font(name=FONT, bold=True)

m = wb.create_sheet('入出庫')
header(m, 1, ['日付', '品目', '入庫（仕入れた数）', '出庫（使った・売れた数）', '理由', 'メモ'], [12, 34, 14, 16, 16, 30])
style_range(m, 2, N + 1, 1, 6, INPUT_FILL)
style_range(m, 2, N + 1, 1, 1, None, DATE)
dv_list(m, f'=在庫一覧!$A${IR1}:$A${IR2}', f'B2:B{N+1}')
dv_list(m, '"仕入れ,制作で使用,販売,サンプル・プレゼント,不良・破損,棚卸しの調整,その他"', f'E2:E{N+1}')

howto(wb, [
    '在庫・材料管理表の使い方',
    '1. 最初に、手元にある数を数えて「在庫一覧」の「最初の数（棚卸し）」に入れる。品目は自由に足し・書き換えてよい（本体の材料名は実物に合わせて直す）。ただし名前の書き換えは「入出庫」を付け始める前に。あとで変えると記録とのつながりが切れる。',
    '2. 仕入れたら・使ったら・売れたら「入出庫」に1行追加する。品目はリストから選ぶ。',
    '3. 「今の数」が自動で計算される。「発注の目安」を入れておくと、その数を切ったときに「要発注」と赤く表示される。',
    '   目安の決め方の例：1か月に使う数 ×（仕入れにかかる日数 ÷ 30）＋ 予備。',
    '4. 年に1回（決算の前）は実際に数えて、ずれていたら「棚卸しの調整」として入出庫に入れる。在庫金額は決算の棚卸しの参考にする（単価を税込・税抜のどちらで入れるかは、経理のやり方に合わせる）。',
    '※ Pocket Tag の色は、サイトの選択肢（グリーン・ブルー・ブラック・ピンク・レッド・パープル）に合わせている。',
])
wb.save(os.path.join(OUT, '03_在庫・材料管理表.xlsx'))

# ─────────────────────────────────────────────
# 4. 原価・価格表
# ─────────────────────────────────────────────
wb = Workbook()
p = wb.active
p.title = '前提'
title(p, '計算の前提（ここを変えると全部の計算が変わる）', '数字はすべて仮。実際の契約・明細を見て直してください。')
dv_list(p, '"はい,いいえ"', 'B9')
pre = [
    ('消費税率', 0.10, PCT, ''),
    ('決済手数料率（Wix など）', 0.036, PCT, '要確認：Wix の決済の明細で実際の率を見る（手数料に消費税がかかるかも確認）'),
    ('1件あたりの送料（店が負担する分）', 250, YEN, 'クリックポスト想定。送料無料になる注文で店が負担する額'),
    ('送料無料になる金額（税込）', 2000, YEN, '未確定：「2,000円以上」で計算。Wix の設定は「2,000円を超える」なので、統一したら合わせる'),
    ('お客様から受け取る送料', 200, YEN, '未確定：配送ページは200円、特商法表記は250円。統一したら直す'),
    ('課税事業者か（インボイス登録あり）', 'いいえ', None, '要確認：「はい」なら税抜どうし、「いいえ」なら税込どうしで利益を計算する'),
    ('まとめ買い・卸の1注文の送料（店が負担）', 520, YEN, '宅急便コンパクト想定（特商法表記の520円）。10個を1注文で送るとして1個あたりに割る'),
]
for i, (a, v, f, note) in enumerate(pre, 4):
    p.cell(row=i, column=1, value=a).font = Font(name=FONT, size=10)
    c = p.cell(row=i, column=2, value=v); c.fill = INPUT_FILL; c.border = BORDER
    if f: c.number_format = f
    p.cell(row=i, column=3, value=note).font = Font(name=FONT, size=9, color='595959')
p.column_dimensions['A'].width = 34; p.column_dimensions['B'].width = 12; p.column_dimensions['C'].width = 60

c = wb.create_sheet('原価')
title(c, '1個あたりの原価', '材料費などを1個あたりで入れる（税込）。わからないところは空欄のままでよい。')
prods = ['Pocket Tune（CDジャケット）', 'Pocket Tune（ゲームパッケージ）', 'Pocket Tune（フォトアルバム）', 'Pocket Tag（logo design）']
parts = ['NFC チップ', '本体・ケース', '印刷・シール', '金具（ボールチェーンなど）', '梱包（OPP 袋・台紙・カード）', '発送用封筒・緩衝材', 'その他']
c.cell(row=4, column=1, value='費用の内訳')
for j, pr in enumerate(prods, 2):
    c.cell(row=4, column=j, value=pr)
for j in range(1, 6):
    h = c.cell(row=4, column=j); h.font = Font(name=FONT, bold=True, color='FFFFFF', size=10); h.fill = HEAD_FILL; h.border = BORDER
    h.alignment = Alignment(wrap_text=True, horizontal='center')
c.row_dimensions[4].height = 32
for i, part in enumerate(parts, 5):
    c.cell(row=i, column=1, value=part)
    for j in range(1, 6):
        cell = c.cell(row=i, column=j); cell.border = BORDER; cell.font = Font(name=FONT, size=10)
        if j > 1:
            cell.fill = INPUT_FILL; cell.number_format = YEN
TOT = 5 + len(parts)
c.cell(row=TOT, column=1, value='1個あたりの原価（合計）')
for j in range(2, 6):
    cell = c.cell(row=TOT, column=j, value=f'=IF(COUNT({L(j)}5:{L(j)}{TOT-1})=0,"",SUM({L(j)}5:{L(j)}{TOT-1}))')
    cell.fill = CALC_FILL; cell.number_format = YEN; cell.border = BORDER; cell.font = Font(name=FONT, bold=True)
c.cell(row=TOT, column=1).font = Font(name=FONT, bold=True); c.cell(row=TOT, column=1).border = BORDER
c.cell(row=TOT + 2, column=1, value='制作にかかる時間（1個・分）')
for j in range(2, 6):
    cell = c.cell(row=TOT + 2, column=j); cell.fill = INPUT_FILL; cell.border = BORDER
c.cell(row=TOT + 3, column=1, value='（時間はお金に入れていない。時給を考えるときの参考）').font = Font(name=FONT, size=9, color='595959')
c.column_dimensions['A'].width = 30
for j in range(2, 6):
    c.column_dimensions[L(j)].width = 18

v = wb.create_sheet('価格表', 0)
title(v, '価格と利益（1個あたり・税込で入力）', '赤い行：まとめ買いの単価が1個買いより高い（ロット割引になっていない）か、赤字。利益は手数料と送料を引いた後の額（会計の「粗利」とは違う）。')
cols = ['商品', '売り方', '数量の範囲', '販売単価（税込）', '販売単価（税抜）', '原価（1個）', '決済手数料（1個）',
        '送料負担（1個）', '利益（1個・手数料と送料を引いた後）', '利益率', '1個買いの一番安い単価', 'メモ']
header(v, 4, cols, [28, 12, 12, 13, 13, 12, 13, 13, 15, 9, 13, 40])
PR1 = 5
rows = [
    # 商品, 売り方, 範囲, 単価, 原価列(原価シートの列), 送料負担?, メモ
    ('Pocket Tune（CDジャケット）', '1個（通常）', '1個', 2000, 'B', True, 'サイトの通常価格。送料無料は「2,000円以上」で計算（「超える」なら送料はお客様負担になり、利益が約220円変わる）'),
    ('Pocket Tune（CDジャケット）', '1個（セール）', '1個', 1000, 'B', True, 'サイトのセール価格（期間なし）'),
    ('Pocket Tune（CDジャケット）', 'まとめ買い', '10〜29個', 1750, 'B', False, 'FAQ の価格表。1個（セール）より高い'),
    ('Pocket Tune（ゲームパッケージ）', '1個（通常）', '1個', 2000, 'C', True, '価格は要確認'),
    ('Pocket Tune（フォトアルバム）', '1個（通常）', '1個', 2000, 'D', True, '価格は要確認'),
    ('Pocket Tag（logo design）', '1個（通常）', '1個', 880, 'E', True, 'サイトの通常価格。送料無料にならない金額なので、送料は差額だけ店が負担'),
    ('Pocket Tag（logo design）', '1個（セール）', '1個', 660, 'E', True, 'サイトのセール価格（期間なし）'),
    ('Pocket Tag（logo design）', 'まとめ買い', '10〜49個', 1100, 'E', False, 'FAQ の価格表。1個より高い'),
    ('Pocket Tune（CDジャケット）', '卸', '', None, 'B', False, '卸値を決めたら入れる（営業部の見積もり参照）'),
    ('Pocket Tag（logo design）', '卸', '', None, 'E', False, '卸値を決めたら入れる'),
]
PR2 = PR1 + 29
style_range(v, PR1, PR2, 1, 12, INPUT_FILL)
for col in (5, 6, 7, 9, 10, 11):
    style_range(v, PR1, PR2, col, col, CALC_FILL)
for col in (4, 5, 6, 7, 8, 9, 11):
    style_range(v, PR1, PR2, col, col, None, YEN)
style_range(v, PR1, PR2, 10, 10, None, PCT)
colmap = {pr: L(j) for j, pr in enumerate(prods, 2)}
for i, (pr, how, rng, price, ccol, ship, note) in enumerate(rows):
    r = PR1 + i
    v.cell(row=r, column=1, value=pr); v.cell(row=r, column=2, value=how); v.cell(row=r, column=3, value=rng)
    if price is not None:
        v.cell(row=r, column=4, value=price)
    if ship:
        # 1個で送料無料になる価格なら店が送料を負担。ならないならお客様が払うので 0
        v.cell(row=r, column=8, value=f'=IF(D{r}="","",IF(D{r}>=前提!$B$7,前提!$B$6,MAX(0,前提!$B$6-前提!$B$8)))')
    else:
        v.cell(row=r, column=8, value=f'=IF(D{r}="","",ROUND(前提!$B$10/10,0))')
    v.cell(row=r, column=12, value=note)
for r in range(PR1, PR2 + 1):
    v.cell(row=r, column=5, value=f'=IF(D{r}="","",ROUND(D{r}/(1+前提!$B$4),0))')
    v.cell(row=r, column=6, value=f'=IF(A{r}="","",IFERROR(INDEX(原価!$B${TOT}:$E${TOT},MATCH(A{r},原価!$B$4:$E$4,0)),""))')
    v.cell(row=r, column=7, value=f'=IF(OR(D{r}="",B{r}="卸"),IF(D{r}="","",0),ROUND(D{r}*前提!$B$5,0))')
    v.cell(row=r, column=9, value=f'=IF(OR(D{r}="",F{r}=""),"",IF(前提!$B$9="はい",E{r}-F{r}/(1+前提!$B$4)-G{r}-N(H{r})/(1+前提!$B$4),D{r}-F{r}-G{r}-N(H{r})))')
    v.cell(row=r, column=10, value=f'=IF(OR(I{r}="",E{r}=0),"",I{r}/IF(前提!$B$9="はい",E{r},D{r}))')
    # 配列数式（古い Excel でも動くように MINIFS を使わない）
    v[f'K{r}'] = ArrayFormula(f'K{r}', f'=IF(A{r}="","",IF(COUNTIFS($A${PR1}:$A${PR2},A{r},$C${PR1}:$C${PR2},"1個",$D${PR1}:$D${PR2},">0")=0,"",MIN(IF(($A${PR1}:$A${PR2}=A{r})*($C${PR1}:$C${PR2}="1個")*($D${PR1}:$D${PR2}>0),$D${PR1}:$D${PR2}))))')
dv_list(v, '"1個（通常）,1個（セール）,まとめ買い,卸,法人・団体"', f'B{PR1}:B{PR2}')
dv_list(v, f'=原価!$B$4:$E$4', f'A{PR1}:A{PR2}')
v.conditional_formatting.add(f'A{PR1}:L{PR2}', FormulaRule(formula=[f'AND($B{PR1}="まとめ買い",$D{PR1}<>"",ISNUMBER($K{PR1}),$D{PR1}>=$K{PR1})'], fill=PatternFill('solid', fgColor='F8CBAD')))
v.conditional_formatting.add(f'A{PR1}:L{PR2}', FormulaRule(formula=[f'AND(ISNUMBER($J{PR1}),$J{PR1}<0)'], fill=PatternFill('solid', fgColor='F8CBAD')))

howto(wb, [
    '原価・価格表の使い方',
    '1. 「前提」シートで、決済手数料率・送料などを実際の数字に直す（今は仮の数字）。',
    '2. 「原価」シートに、商品ごとの1個あたりの材料費などを入れる。仕入れの明細を、使う数で割って求める。',
    '3. 「価格表」に、売り方ごとの販売単価を入れると、粗利と粗利率が自動で出る。今はサイトと FAQ に載っている価格を入れてある。原価を入れるまでは粗利は空欄になる。',
    '4. 赤い行は、まとめ買いの単価が1個買いより高い（割引になっていない）行か、赤字の行。価格を決め直すときの材料にする。',
    '5. 卸値・法人向けの価格を決めるときは、行を足して単価を入れ、粗利率を見て判断する。',
    '※ 利益は「売上 − 原価 − 決済手数料 − 店が負担する送料」。前提シートで課税事業者「はい」なら税抜どうし、「いいえ」（免税事業者）なら税込どうしで計算する。どちらか分からなければ税理士に確認する。制作にかかる時間（人件費）は入れていない。',
    '※ 送料負担：1個で送料無料になる価格（前提の金額以上）なら店が送料を負担、それ未満はお客様から受け取る送料との差額（例：250−200＝50円）を店が負担とした。まとめ買い・卸は、1注文の送料（前提シート）を10個で割った額。実際の送り方に合わせて直す。'
    , '※ 1注文で複数個買うと送料無料になり、1個あたりの送料負担は小さくなる。この表は1注文1個のいちばん厳しい場合で見ている。',
])
wb.save(os.path.join(OUT, '04_原価・価格表.xlsx'))
print('ok')
