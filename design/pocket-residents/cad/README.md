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
