// ポケット住人（仮） 共通パーツ v1
// 単位: mm。X = 横幅、Y = 高さ（上が +）、Z = 厚み（手前が +、背面が 0）
// 印刷はすべて背面（Z=0）を下にして平置き。
//
// 書き出し例:
//   openscad -D 'part="pocket"' -o pocket.stl pocket_residents.scad
// part: "pocket" | "body" | "eye_round" | "eye_line" | "mouth_smile" | "mouth_o" | "assembly"

part = "assembly";
$fn = 64;

// ---------- NFC ----------
nfc_d      = 20;    // NFC シールの直径（NTAG213 直径20mm を想定）
nfc_t      = 0.8;   // 封入する穴の深さ（0.2mm 積層 × 4 層）
nfc_z      = 2.0;   // 穴の底の高さ（背面から）
nfc_clear  = 0.5;   // 直径方向の余裕
nfc_y      = 13;    // NFC 中心の高さ

// ---------- ポケット（土台） ----------
pocket_w   = 30;    // 横幅
pocket_h   = 30;    // 高さ（下の先端〜上端）
pocket_v   = 6;     // 下の V 字部分の高さ
pocket_t   = 7;     // 厚み
pocket_r   = 2;     // 角の丸み
stitch_in  = 2.2;   // ステッチ溝の内側オフセット
stitch_w   = 0.6;   // ステッチ溝の幅
stitch_d   = 0.4;   // ステッチ溝の深さ

// ---------- 差し込み（キャラ → ポケット） ----------
tab_w      = 14;    // キャラ下部の差し込み板の幅
tab_t      = 3;     // 差し込み板の厚み
tab_l      = 4.8;   // 差し込み板の長さ
slot_depth = 5;     // ポケット側の差し込み穴の深さ
fit        = 0.15;  // 片側のすき間

// ---------- キャラクター ----------
torso_w    = 16;
torso_h    = 5;
torso_t    = 6;
torso_z    = 0.5;
head_d     = 18;
head_t     = 7;
head_y     = pocket_h + 4 + head_d/2 - 1;   // 頭の中心
hand_d     = 5;
hand_x     = 6.5;

// ---------- 顔パーツ（差し込み式） ----------
peg_d      = 2.0;   // パーツ裏の突起の直径
hole_d     = 2.2;   // 頭の穴の直径（すき間 0.1mm × 両側）
peg_l      = 1.8;   // 突起の長さ
hole_depth = 2.0;   // 穴の深さ
eye_x      = 3.6;
eye_y      = head_y + 1;
mouth_y    = head_y - 3.5;
face_t     = 1.2;   // 顔パーツの板の厚み
top_hole_depth = 3; // 頭の上の穴（髪・帽子パーツ用）

// ---------- キーリング穴 ----------
ring_d     = 7;
ring_hole  = 3.5;
ring_t     = 3;

// =========================================================
module pocket_outline(inset = 0) {
    offset(r = pocket_r) offset(delta = -pocket_r - inset)
        polygon([[-pocket_w/2, pocket_v], [-pocket_w/2, pocket_h],
                 [ pocket_w/2, pocket_h], [ pocket_w/2, pocket_v],
                 [0, 0]]);
}

module pocket() {
    difference() {
        union() {
            linear_extrude(pocket_t) pocket_outline();
            // キーリング用の耳（左上）
            translate([-pocket_w/2 - 1.5, pocket_h + 1.5, 0])
                cylinder(d = ring_d, h = ring_t);
        }
        // キーリング穴
        translate([-pocket_w/2 - 1.5, pocket_h + 1.5, -1])
            cylinder(d = ring_hole, h = ring_t + 2);
        // NFC を封入する穴（内部）
        translate([0, nfc_y, nfc_z])
            cylinder(d = nfc_d + nfc_clear, h = nfc_t);
        // キャラの差し込み穴（上面から）
        translate([-(tab_w/2 + fit), pocket_h - slot_depth,
                   pocket_t/2 - tab_t/2 - fit])
            cube([tab_w + 2*fit, slot_depth + 1, tab_t + 2*fit]);
        // ステッチ溝（前面）
        translate([0, 0, pocket_t - stitch_d])
            linear_extrude(stitch_d + 1)
                difference() {
                    pocket_outline(stitch_in);
                    pocket_outline(stitch_in + stitch_w);
                }
    }
}

module body() {
    difference() {
        union() {
            // 差し込み板
            translate([-tab_w/2, pocket_h - tab_l, pocket_t/2 - tab_t/2])
                cube([tab_w, tab_l, tab_t]);
            // 胴
            translate([0, pocket_h + torso_h/2, torso_z])
                linear_extrude(torso_t)
                    offset(r = 2) square([torso_w - 4, torso_h - 4 + 0.001], center = true);
            // 頭（前の縁を面取り）
            translate([0, head_y, 0])
                hull() {
                    cylinder(d = head_d, h = head_t - 1);
                    cylinder(d = head_d - 2, h = head_t);
                }
            // 手（ポケットの縁をつかむ）
            for (sx = [-1, 1])
                difference() {
                    translate([sx * hand_x, pocket_h, torso_z + 1])
                        cylinder(d = hand_d, h = pocket_t + 2 - torso_z - 1);
                    // ポケットと重なる部分は削る
                    translate([-50, pocket_h - 50, -1])
                        cube([100, 50, pocket_t + 1]);
                }
        }
        // 顔パーツの穴
        for (p = [[-eye_x, eye_y], [eye_x, eye_y], [0, mouth_y]])
            translate([p[0], p[1], head_t - hole_depth])
                cylinder(d = hole_d, h = hole_depth + 1);
        // 頭の上の穴（髪・帽子パーツ用）
        translate([0, head_y + head_d/2 - top_hole_depth, head_t/2])
            rotate([-90, 0, 0]) cylinder(d = hole_d, h = top_hole_depth + 1);
    }
}

module peg() { translate([0, 0, -peg_l]) cylinder(d = peg_d, h = peg_l + 0.01); }

// 顔パーツ: 板の裏（Z=0）から突起が出る。印刷は板を下、突起を上に向ける。
module eye_round()   { cylinder(d = 4.5, h = face_t); peg(); }
module eye_line()    { translate([-2.4, -0.8, 0]) cube([4.8, 1.6, face_t]); peg(); }
module mouth_smile() {
    intersection() {
        difference() { cylinder(d = 6, h = face_t); translate([0, 0, -1]) cylinder(d = 3.6, h = face_t + 2); }
        translate([-4, -4, -1]) cube([8, 4, face_t + 2]);
    }
    translate([0, -2.4, 0]) peg();
}
module mouth_o()     {
    difference() { cylinder(d = 4, h = face_t); translate([0, 0, -1]) cylinder(d = 1.6, h = face_t + 2); }
    translate([1.4, 0, 0]) peg();
}

module assembly() {
    color("#3D6FB6") pocket();
    color("#FFE3CC") body();
    color("#2A2230") {
        for (x = [-eye_x, eye_x]) translate([x, eye_y, head_t - hole_depth + peg_l]) eye_round();
        translate([0, mouth_y + 2.4, head_t - hole_depth + peg_l]) mouth_smile();
    }
}

if (part == "pocket")           pocket();
else if (part == "body")        body();
else if (part == "eye_round")   eye_round();
else if (part == "eye_line")    eye_line();
else if (part == "mouth_smile") mouth_smile();
else if (part == "mouth_o")     mouth_o();
else if (part == "none")        { }
else                            assembly();
