# ポケット住人（仮） 3D データ v1

試作用の共通パーツ（6ジャンル共通の土台・体・顔パーツ）。寸法は試作前の仮の値。

| ファイル | 中身 |
|---|---|
| `pocket_residents.scad` | 3D データの元（OpenSCAD）。先頭の変数で寸法を変えられる |
| `stl/pocket.stl` | ポケット（土台）。NFC を入れる穴と、キャラの差し込み穴つき |
| `stl/body.stl` | キャラクター本体（頭・胴・手・差し込み板） |
| `stl/eye_round.stl` ほか | 顔パーツ（目：丸・線、口：にっこり・まる） |
| `preview-v1.png` | 組み立てた状態の確認画像 |
| `make_blueprint.py` | 図面（`../blueprint-v1.svg`）を作るプログラム |

## 印刷のしかた（Bambu Studio）

1. STL を読み込み、すべて背面を下にして平置きする。
2. ポケット：高さ 3.0mm の層の前に「一時停止」を入れる。止まったら直径20mm の NFC シールを穴に置いて再開する。
3. キャラクター本体：手の下にだけサポートを付ける。
4. 顔パーツ：小さいので 0.2mm ノズルが向いている。

## 寸法を変えて作り直す

```
openscad -D 'part="pocket"' -o stl/pocket.stl pocket_residents.scad
```

`part` は `pocket`、`body`、`eye_round`、`eye_line`、`mouth_smile`、`mouth_o`、`assembly`（組み立て表示）。

---

# v2：一体成形・球の顔（2026-12-11）

紛失を防ぐため、取り外せる部品をなくした版。目と口は球で作り、頭は前に膨らむ楕円体にした。図面は `../blueprint-v2.png`。

| ファイル | 中身 |
|---|---|
| `pocket_residents_v2.scad` | v2 の 3D データの元 |
| `stl_v2/pocket.stl` ほか | 色ごとの部品（pocket／shirt／skin／hair／face） |
| `stl_v2/all.stl` | 全体を1つにまとめたもの（単色で試すとき用） |
| `preview-v2.png` | 正面・斜め・横から見た確認画像 |

## 印刷のしかた（Bambu Studio）
1. `stl_v2/` の5つの STL をまとめて選び、「1つの物体として読み込む」を選ぶ（位置は合わせてある）。
2. 部品ごとに色を割り当てる（AMS の4色＋外付け1色。胴をポケットと同じ色にすれば4色）。
3. 高さ 3.0mm の層の前に一時停止を入れ、止まったら NFC シール（φ20）を置いて再開する。
