// ポケット住人（仮） v2：一体成形（取り外せる部品なし）
// 単位: mm。X = 横幅、Y = 高さ（上が +）、Z = 厚み（手前が +、背面が 0）
// 印刷は背面（Z=0）を下にして平置き。1回の印刷で全体ができる（多色印刷）。
//
// 色ごとの部品（Bambu Studio で 1 つの物体として読み込み、部品ごとに色を割り当てる）:
//   openscad -D 'part="pocket"' -o pocket.stl pocket_residents_v2.scad   … ポケット（服の色）
//   part = "shirt" | "skin" | "hair" | "face" | "all"（単色で全体） | "assembly"（色付き表示）

part = "assembly";
$fn = 72;

// ---------- NFC ----------
nfc_d     = 20;     // NFC シールの直径（NTAG213 φ20 を想定）
nfc_clear = 0.5;
nfc_t     = 0.8;    // 封入する穴の深さ（0.2mm × 4 層）
nfc_z     = 2.0;    // 穴の底の高さ → 上面は 2.8mm
nfc_y     = 13;

// ---------- ポケット ----------
pocket_w  = 30;
pocket_h  = 30;
pocket_v  = 6;
pocket_t  = 7;
pocket_r  = 2;
stitch_in = 2.2;
stitch_w  = 0.6;
stitch_d  = 0.4;

// ---------- 体 ----------
torso_w   = 16;
torso_h   = 5;
torso_t   = 6;

// 頭：前に膨らんだ楕円体（背面は平ら）
head_r    = 9;      // 縦横の半径（直径18）
head_rz   = 7;      // 厚み方向の半径
head_cz   = 3;      // 楕円体の中心の Z → 頭の前面は Z = 10
head_y    = pocket_h + 3 + head_r;   // 頭の中心の Y（= 42）

hand_d    = 5;      // 手（球）
hand_x    = 6.5;

// 髪：頭より少し大きい殻を、前髪の高さから上だけ使う
hair_gap  = 0.6;    // 頭からの盛り上がり
bangs_y   = head_y + 3.5;   // 前髪の下端

// ---------- 顔（球で立体に。頭と一体） ----------
eye_d     = 3.2;    // 目の球の直径
eye_x     = 3.4;
eye_y     = head_y + 1;
eye_sink  = 0.4;    // 球の中心を頭の表面からどれだけ沈めるか（出っ張り = 半径 − sink）
mouth_ball = 1.4;   // 口を作る小さな球の直径
mouth_r   = 2.4;    // にっこり口の弧の半径
mouth_cy  = head_y - 2.2;   // 弧の中心
mouth_a0  = 215;    // 弧の開始角度
mouth_a1  = 325;    // 弧の終了角度

// ---------- キーリング穴 ----------
ring_d    = 7;
ring_hole = 3.5;
ring_t    = 3;

// =========================================================
// 頭の前面の Z（x, y の位置での表面の高さ）
function head_surface_z(x, y) =
    head_cz + head_rz * sqrt(max(0, 1 - (x*x + (y - head_y)*(y - head_y)) / (head_r*head_r)));

module ellipsoid(r, rz) { scale([1, 1, rz / r]) sphere(r = r); }
module above_back() { translate([-100, -100, 0]) cube([200, 200, 100]); }

module pocket_outline(inset = 0) {
    offset(r = pocket_r) offset(delta = -pocket_r - inset)
        polygon([[-pocket_w/2, pocket_v], [-pocket_w/2, pocket_h],
                 [ pocket_w/2, pocket_h], [ pocket_w/2, pocket_v], [0, 0]]);
}

module pocket() {
    difference() {
        union() {
            linear_extrude(pocket_t) pocket_outline();
            translate([-pocket_w/2 - 1.5, pocket_h + 1.5, 0]) cylinder(d = ring_d, h = ring_t);
        }
        translate([-pocket_w/2 - 1.5, pocket_h + 1.5, -1]) cylinder(d = ring_hole, h = ring_t + 2);
        translate([0, nfc_y, nfc_z]) cylinder(d = nfc_d + nfc_clear, h = nfc_t);
        translate([0, 0, pocket_t - stitch_d]) linear_extrude(stitch_d + 1)
            difference() { pocket_outline(stitch_in); pocket_outline(stitch_in + stitch_w); }
    }
}

module shirt() {
    // 胴：ポケットに 0.5mm 食い込ませて一体化
    difference() {
        translate([0, pocket_h - 0.5 + (torso_h + 0.5)/2, 0])
            linear_extrude(torso_t)
                offset(r = 2) square([torso_w - 4, torso_h + 0.5 - 4 + 0.001], center = true);
        head_solid();
        hands();
    }
}

module head_solid() {
    intersection() { translate([0, head_y, head_cz]) ellipsoid(head_r, head_rz); above_back(); }
}
module hair_shell() {
    intersection() {
        translate([0, head_y, head_cz]) ellipsoid(head_r + hair_gap, head_rz + hair_gap);
        translate([-50, bangs_y, 0]) cube([100, 50, 50]);
        above_back();
    }
}
module hands() {
    for (sx = [-1, 1]) translate([sx * hand_x, pocket_h, pocket_t - 0.5]) sphere(d = hand_d);
}

module eyes() {
    for (sx = [-1, 1]) {
        x = sx * eye_x;
        translate([x, eye_y, head_surface_z(x, eye_y) - eye_sink]) sphere(d = eye_d);
    }
}
module mouth() {
    steps = 8;
    for (i = [0 : steps - 1]) {
        a0 = mouth_a0 + (mouth_a1 - mouth_a0) * i / steps;
        a1 = mouth_a0 + (mouth_a1 - mouth_a0) * (i + 1) / steps;
        x0 = mouth_r * cos(a0); y0 = mouth_cy + mouth_r * sin(a0);
        x1 = mouth_r * cos(a1); y1 = mouth_cy + mouth_r * sin(a1);
        hull() {
            translate([x0, y0, head_surface_z(x0, y0) - 0.2]) sphere(d = mouth_ball);
            translate([x1, y1, head_surface_z(x1, y1) - 0.2]) sphere(d = mouth_ball);
        }
    }
}
module face() { eyes(); mouth(); }

// 色ごとの部品（重ならないように、先に決めた色で削る）
module part_face()   { intersection() { face(); above_back(); } }
module part_hair()   { difference() { hair_shell(); part_face(); } }
module part_skin()   { difference() { union() { head_solid(); hands(); } hair_shell(); part_face(); pocket(); } }
module part_shirt()  { difference() { shirt(); pocket(); } }
module part_pocket() { pocket(); }

module assembly() {
    color("#3D6FB6") part_pocket();
    color("#F2F2F2") part_shirt();
    color("#FFE3CC") part_skin();
    color("#4A3426") part_hair();
    color("#2A2230") part_face();
}

if      (part == "pocket") part_pocket();
else if (part == "shirt")  part_shirt();
else if (part == "skin")   part_skin();
else if (part == "hair")   part_hair();
else if (part == "face")   part_face();
else if (part == "all")    union() { part_pocket(); part_shirt(); part_skin(); part_hair(); part_face(); }
else if (part == "none")   { }
else                       assembly();
