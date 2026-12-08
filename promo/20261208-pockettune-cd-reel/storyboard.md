# 絵コンテ：Pocket Tune（CD ジャケットタイプ）Instagram リール

- 企画書：`brief.md`
- 尺：15 秒（3 カット × 約 5 秒）／ 9:16（1080 × 1920）
- 作成：マーケティング部（2026-12-08）／状態：下書き

## 全体の流れ

| カット | 秒数 | 内容 | Blender | Seedance の始め方 |
|---|---|---|---|---|
| 1 | 0:00〜0:05 | 暗い背景にペンライト風の光。CD ジャケット型キーホルダーがゆっくり回り、印刷と帯が見える | 作る | 最初と最後のフレーム（Blender）から生成 |
| 2 | 0:05〜0:10 | 手がスマホをキーホルダーにかざす → 画面に音楽プレイヤー風のページが開く | 作らない | 文章から生成、または自社撮影写真を最初のフレームに |
| 3 | 0:10〜0:15 | キーホルダーが正面に戻り、締めのテロップ「かざしてつながろう。」と URL・アカウント | 作る | 最初と最後のフレーム（Blender）から生成 |

### 全カット共通の決まりごと

- 商品の印刷画像は、自社で用意したオリジナルのイラスト・写真（`brief.md` の素材 1）。アニメ・有名人・VTuber・他社ロゴは使わない。
- スマホの画面は自社で作った汎用の音楽プレイヤー風（素材 4）。実在アプリのロゴ・UI は映さない。
- 文字（テロップ・URL・アカウント名）は Seedance に描かせず、編集（ffmpeg）で重ねる。AI 生成の文字は崩れやすいため。Seedance の指示文には毎回「no text, no logos」を入れる。
- テロップは中央寄り。上下約 250px と右端約 150px（Instagram の UI と重なる範囲）には置かない。1 行 12 文字以内、2 行まで。
- 水・雨の演出はしない（防水ではないため）。

---

## カット 1：きらめく「自分だけの 1 枚」（0:00〜0:05）

**画面の内容**
- 黒に近い濃紺の背景。奥にピンク・ブルー・パープルのペンライト風のぼけた光がゆっくりまたたく。
- 画面中央に CD ジャケット型のアクリルキーホルダー（金具とチェーン付き）。アクリルの縁がリムライトで光る。
- 表面の 1:1 のオリジナルイラストと、帯が見える。ゆっくり回って、角度によって透明感と厚みが分かる。

**カメラの動き**
- ゆっくり寄りながら（ドリーイン）、商品は縦軸で約 30 度回転する。

**Blender：作る**
- `s01_start.png`：商品を画面中央、画面の高さの約 45%。正面から右へ約 20 度回した角度で、帯が見える。カメラはやや引き、少し上から（俯角 5 度程度）。金具とチェーンは上に出て、画面上端から 300px 以上離す。背景にペンライト風のぼけた光（色付きの発光する球をぼかす）。
- `s01_end.png`：商品が正面から左へ約 10 度。カメラが寄り、商品が画面の高さの約 55%。印刷面がはっきり読める。リムライトで右の縁が光る。商品の下 1/3 には何も置かない（テロップ用の余白）。
- カメラ名：`cam_s01_start`、`cam_s01_end`。

**Seedance 用指示文（5 秒、最初と最後のフレームを指定）**

```
A transparent acrylic keychain shaped like a square CD jacket, with an original colorful illustration printed inside and a paper-style obi band on one side, hangs from a small silver chain in the center of a dark navy background. Soft bokeh lights in pink, blue and purple, like concert penlights, glow and twinkle slowly in the background. The keychain rotates slowly about 30 degrees around its vertical axis while the camera slowly dollies in. A rim light makes the acrylic edges sparkle. The keychain keeps its exact shape, thickness and printed design at all times; the printed image does not change, warp or melt. Smooth, calm motion, shallow depth of field, clean product commercial look, vertical 9:16. No text, no logos, no people.
```

**テロップ**
- 0:00.5〜0:04.5（中央やや下）
  - 1 行目：あなたの「好き」を
  - 2 行目：CDジャケットに。

**音**
- BGM：明るくきらきらしたポップ（シンセのアルペジオ、BPM 120 前後）。最初の 1 拍から入る。権利確認済みの音源を使う（曲名は指定しない）。
- 効果音：0:00 に小さなきらめき音（シャラン）。

---

## カット 2：かざすと、つながる（0:05〜0:10）

**画面の内容**
- 明るめの室内（白い机、推しカラーのポーチ、リボン、星形のコンフェッティ、ノーブランドのペンライト）。
- カバンのファスナーに付いたキーホルダー、または手のひらに置いたキーホルダーに、もう一方の手でスマホの背面をかざす。
- かざした瞬間に小さな光の輪が広がり、スマホの画面に音楽プレイヤー風のページ（オリジナルのジャケット画像、架空の曲名「Track 01」、再生ボタン）が開く。
- 手元だけを写し、顔は写さない。スマホのメーカーロゴは見せない（無地のケース）。

**カメラの動き**
- 手元を斜め上から。かざす動きに合わせて少しだけ寄る（ほぼ固定）。最後は画面が見えるよう、スマホを持ち上げた手を追う。

**Blender：作らない**
- 人の手とスマホの動きは Blender では作りにくいため。次のどちらかで始める。
  - 案 A（推奨）：自社撮影の写真（`brief.md` の素材 5）を最初のフレームにして Seedance で生成。実物の商品が写るので形の崩れが少ない。
  - 案 B：Seedance の文章からの生成。商品は小さめに映し、崩れていたら作り直す。
- スマホの画面の中身は、生成した動画の上に編集で汎用の音楽プレイヤー画面（素材 4）をはめ込む（画面は単色の明るい画面で生成しておく）。AI に画面の UI を描かせると、実在アプリに似たり文字が崩れたりするため。

**Seedance 用指示文（5 秒）**

```
Close-up of hands at a bright white desk decorated with a pastel pouch, ribbons, star-shaped confetti and an unbranded glow stick. One hand holds a small transparent acrylic keychain shaped like a square CD jacket with a colorful original illustration printed inside. The other hand brings a smartphone in a plain case close to the back of the keychain and taps it gently. At the moment of the tap, a soft ring of light ripples out from the keychain, and the phone screen lights up with a plain bright glowing screen. The hand then lifts the phone slightly toward the camera. The keychain keeps its exact shape, size and printed design throughout; it does not bend, stretch or change its image. Natural, realistic hand movements with five fingers on each hand. Camera slightly above, mostly static with a gentle push-in. Warm soft daylight, cheerful and cute atmosphere, vertical 9:16. No faces, no text, no logos, no app interface, no brand names.
```

（案 A で写真から始める場合は、1 文目を「Starting from the provided photo,」に変え、机の小物の描写は写真に合わせて削る。）

**テロップ**
- 0:05.3〜0:07.5（上寄り中央）
  - かざすだけで、推しの曲へ。
- 0:07.5〜0:09.8（下寄り中央、2 行）
  - アプリ不要・充電不要
  - ※NFC対応スマホ（小さめ）

**音**
- BGM：続き。かざす瞬間（0:06 付近）に合わせて曲のフレーズの区切りが来るよう編集。
- 効果音：かざした瞬間にタップ音（ピコッ）、続けて光の輪に合わせた短いきらめき音。

---

## カット 3：かざしてつながろう。（0:10〜0:15）

**画面の内容**
- カット 1 と同じ濃紺の背景とペンライト風の光（色を少し増やして華やかに）。
- キーホルダーが画面の上半分に正面向きで止まる。アクリルの縁がきらりと光る。
- 画面の下半分に締めのテロップ、URL、アカウント名（編集で入れる）。

**カメラの動き**
- 少し引きながら（ドリーアウト）、商品は斜めの角度から正面へ回って止まる。最後の 1.5 秒はほぼ静止（テロップを読ませる）。

**Blender：作る**
- `s03_start.png`：商品が右へ約 25 度回った角度で、画面の中央よりやや上、画面の高さの約 50%。カメラは寄り気味。背景の光はカット 1 の終わりとつながる色。
- `s03_end.png`：商品が正面向き、画面の上から約 35% の位置に中心、画面の高さの約 38%。金具とチェーンは画面上端から 300px 以上離す。画面の下半分（y = 1000〜1650px あたり）は何も置かず、背景の光も弱めてテロップが読めるようにする。
- カメラ名：`cam_s03_start`、`cam_s03_end`。

**Seedance 用指示文（5 秒、最初と最後のフレームを指定）**

```
The same transparent acrylic CD-jacket-shaped keychain with an original colorful illustration and an obi band, on a small silver chain, slowly turns from a three-quarter angle to face the camera directly and settles in the upper part of the frame. The camera slowly pulls back. Pink, blue, purple and yellow penlight-like bokeh lights drift softly in the dark navy background, getting dimmer in the lower half of the frame. A single sparkle glints along the acrylic edge as the keychain comes to rest, then the shot holds still for the last second. The keychain keeps its exact shape, thickness and printed design; the printed image stays sharp and unchanged. Elegant, calm, premium product commercial look, vertical 9:16. No text, no logos, no people.
```

**テロップ（すべて編集で入れる）**
- 0:10.5〜0:15（画面の下半分、中央）
  - 大：かざしてつながろう。
  - 中：1個から ¥2,000〜（税込）
  - 小：pockettunejp.com
  - 小：Instagram @pockettune_
- 0:12〜0:15（最下段、ごく小さく。上下 250px の範囲の外に置く）
  - ※対応機種はサイトでご確認ください
- （ロゴデータがあれば、商品の上か URL の上に小さく）

**音**
- BGM：曲の終わりのフレーズ（またはフェードアウト）を 0:15 に合わせる。リールはループ再生されるので、カット 1 の頭に自然につながる終わり方が望ましい。
- 効果音：0:14 付近、商品が止まる瞬間に小さなきらめき音（カット 1 と同じ音で統一）。

---

## テロップ全文（監査用）

| 時間 | テロップ |
|---|---|
| 0:00.5〜0:04.5 | あなたの「好き」を／CDジャケットに。 |
| 0:05.3〜0:07.5 | かざすだけで、推しの曲へ。 |
| 0:07.5〜0:09.8 | アプリ不要・充電不要／※NFC対応スマホ |
| 0:10.5〜0:15 | かざしてつながろう。／1個から ¥2,000〜（税込）／pockettunejp.com／Instagram @pockettune_ |
| 0:12〜0:15 | ※対応機種はサイトでご確認ください |

## 作業メモ（次の工程）

- Blender のフレーム（`frames/s01_start.png`、`s01_end.png`、`s03_start.png`、`s03_end.png`）は、Blender MCP がつながった PC の Claude Code で `blender-product-model` スキルに従って作る。このクラウドのセッションでは作らない。
- 実物の寸法が未計測のため、それまでは仮の寸法で作り、計測後に作り直す。
- Seedance のサービスと API キーは未決定（`TODO.md`）。生成は 3 カット（作り直しを含めると 6〜9 回程度、推測）。料金が決まったら、生成前にユーザーの了承を得る。

## 総合監査への提出事項

- **目的**：オーダーメイドの Pocket Tune（CD ジャケットタイプ）を推し活層（10〜20 代中心）に知ってもらい、Instagram → 公式サイトへの訪問と注文を増やす。15 秒・9:16 の Instagram リール 1 本。
- **前提**
  - 商品情報は依頼文と `blender-product-model` スキルの記載による：CD ジャケット型アクリルキーホルダー、画像 1:1 と 7:5 で計 2〜4 枚、帯 6 種、NFC で登録 URL が開く、アプリ不要（NFC 対応スマホ）、充電不要、1 個から、¥2,000〜（税込）。
  - 納期・送料・支払い方法は `TODO.md` で未解決のため、動画・投稿文では触れていない。
  - 動画内の印刷画像・小物・スマホ画面はすべて自社オリジナル素材の想定。BGM・効果音・フォントは権利確認済みのものを使う前提。
- **数字**
  - 価格「¥2,000〜（税込）」：依頼文とスキル記載による。サイト上の CD ジャケットタイプの表示価格・税込表記と一致するかは未確認。
  - 尺 15 秒・3 カット・Seedance 生成 3 カット（作り直し込みで 6〜9 回は推測）。生成料金はサービス未決定のため不明。
  - 指標の目標値は過去のリールのデータがないため未設定。
- **リスク**
  - AI 生成による商品の形・印刷の崩れ（特にカット 2 の文章からの生成）。実物と違って見えると景品表示法上の問題になりうる → カット 2 は自社撮影写真から始める案 A を推奨。生成後に全フレームを目視確認する。
  - 対応機種：「NFC 対応スマホ」と注記し、「どのスマホでも」は使っていない。ただし Android の対応バージョンがサイト内で食い違っている（`TODO.md`）ため、動画ではバージョンに触れていない。
  - 「かざすだけで、推しの曲へ。」は、お客様が推しの曲の URL を登録した場合の使い方の例。リンクは 1 製品 1 つで書き込み後は変更できない点は投稿文の注記で伝える（動画内には入れていない）。
  - お客様が権利のない画像（アニメ・有名人など）を入稿するのを促さないよう、「推しの写真を」ではなく「あなたの『好き』を」という言い方にしている。
  - スマホの機種ロゴ・実在アプリの UI が生成映像に紛れ込むおそれ → 「no logos, no app interface」を指示し、画面は編集ではめ込む。
  - 動画内の画像は「イメージ」である旨を投稿文に注記。
- **判断してほしい点**
  1. 価格表示「1個から ¥2,000〜（税込）」を動画に入れてよいか（サイトの CD ジャケットタイプの価格・税込表記の確認を含む）。
  2. カット 2 を自社撮影写真から始めるか（案 A、推奨）、文章からの生成にするか（案 B）。撮影する場合の担当と日程。
  3. 動画内の注記を「※NFC対応スマホ」「※対応機種はサイトでご確認ください」の 2 つで十分とするか。リンク変更不可・防水ではない点を動画内にも入れるか（現案は投稿文のみ）。
  4. 帯 6 種のうち、どれを動画で使うか。1:1 と 7:5 の画像が CD ジャケットタイプのどの面に入るか（商品開発部への確認）。
  5. Seedance の生成料金の上限（サービス決定後）。
