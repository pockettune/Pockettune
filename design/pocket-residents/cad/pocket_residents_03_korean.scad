// ポケット住人（仮） 03 韓国系（v2 の一体成形がベース）
// ベレー帽、センター分けのボブ、カーディガン、ニット柄のポケット、にっこり目
// 単位: mm。X = 横幅、Y = 高さ、Z = 厚み（背面 0、手前 +）。背面を下にして平置きで印刷。
//
// 4 色（AMS 1 台で印刷できる）:
//   part = "knit"   … ポケット・カーディガン（クリーム）
//          "skin"   … 頭・手（肌色）
//          "hair"   … 髪・目・口（こげ茶）
//          "accent" … ベレー帽・ボタン（キャメル）
//          "all"（単色で全体） | "assembly"（色付き表示）

part = "assembly";
$fn = 72;

// ---------- v2 と共通 ----------
nfc_d = 20; nfc_clear = 0.5; nfc_t = 0.8; nfc_z = 2.0; nfc_y = 13;
pocket_w = 30; pocket_h = 30; pocket_v = 6; pocket_t = 7; pocket_r = 2;
torso_w = 16; torso_h = 5; torso_t = 6;
head_r = 9; head_rz = 7; head_cz = 3; head_y = pocket_h + 3 + head_r;
hand_d = 5; hand_x = 6.5;
ring_d = 7; ring_hole = 3.5; ring_t = 3;

// ---------- 03 韓国系 ----------
// ボブヘア
hair_rx = head_r + 1.2;   // 横に少し広がるボブ
hair_ry = head_r + 0.8;
hair_rz = head_rz + 0.8;
hair_bottom = head_y - 5.5;       // 毛先の高さ
face_win_rx = 6.6;                // 顔が見える窓（センター分けのアーチ）
face_win_ry = 7.2;
face_win_cy = head_y - 1.2;

// にっこり目（上向きの弧）と口
eye_x = 3.4; eye_cy = head_y + 0.2; eye_arc_r = 1.6; eye_ball = 1.2;
mouth_ball = 1.4; mouth_r = 2.4; mouth_cy = head_y - 2.2;

// ベレー帽
beret_rx = 9.6; beret_ry = 3.2; beret_rz = 6.5;
beret_x = -1.2; beret_y = head_y + 8.2; beret_cz = 3.5; beret_tilt = -8;
beret_nub_d = 2.2;

// カーディガン
vneck_w = 6; vneck_h = 3.6; vneck_d = 0.6;

// ニット柄（ポケットの縦うね）とボタン
rib_w = 1.0; rib_pitch = 2.4; rib_h = 0.4; rib_inset = 1.6; placket_half = 2.6;
button_d = 2.6; button_ys = [22, 16.5, 11];

// =========================================================
function head_surface_z(x, y) =
    head_cz + head_rz * sqrt(max(0, 1 - (x*x + (y - head_y)*(y - head_y)) / (head_r*head_r)));
module ellipsoid3(rx, ry, rz) { scale([rx, ry, rz]) sphere(r = 1); }
module above_back() { translate([-100, -100, 0]) cube([200, 200, 100]); }

module pocket_outline(inset = 0) {
    offset(r = pocket_r) offset(delta = -pocket_r - inset)
        polygon([[-pocket_w/2, pocket_v], [-pocket_w/2, pocket_h],
                 [ pocket_w/2, pocket_h], [ pocket_w/2, pocket_v], [0, 0]]);
}

module pocket_body() {
    difference() {
        union() {
            linear_extrude(pocket_t) pocket_outline();
            translate([-pocket_w/2 - 1.5, pocket_h + 1.5, 0]) cylinder(d = ring_d, h = ring_t);
            // ニットの縦うね（前立ての部分はあける）
            translate([0, 0, pocket_t - 0.01])
                linear_extrude(rib_h + 0.01)
                    intersection() {
                        pocket_outline(rib_inset);
                        for (x = [placket_half + rib_pitch/2 : rib_pitch : pocket_w/2])
                            for (sx = [-1, 1])
                                translate([sx * x - rib_w/2, -10]) square([rib_w, 60]);
                    }
        }
        translate([-pocket_w/2 - 1.5, pocket_h + 1.5, -1]) cylinder(d = ring_hole, h = ring_t + 2);
        translate([0, nfc_y, nfc_z]) cylinder(d = nfc_d + nfc_clear, h = nfc_t);
    }
}

module torso() {
    difference() {
        translate([0, pocket_h - 0.5 + (torso_h + 0.5)/2, 0])
            linear_extrude(torso_t)
                offset(r = 2) square([torso_w - 4, torso_h + 0.5 - 4 + 0.001], center = true);
        // V ネック（溝）
        translate([0, 0, torso_t - vneck_d])
            linear_extrude(vneck_d + 1)
                polygon([[-vneck_w/2, pocket_h + torso_h + 1], [vneck_w/2, pocket_h + torso_h + 1],
                         [0, pocket_h + torso_h - vneck_h]]);
    }
}

module head_solid() { intersection() { translate([0, head_y, head_cz]) ellipsoid3(head_r, head_r, head_rz); above_back(); } }
module hands() { for (sx = [-1, 1]) translate([sx * hand_x, pocket_h, pocket_t - 0.5]) sphere(d = hand_d); }

module hair_volume() {
    intersection() {
        translate([0, head_y, head_cz]) ellipsoid3(hair_rx, hair_ry, hair_rz);
        translate([-50, hair_bottom, 0]) cube([100, 50, 50]);
        above_back();
    }
}
module face_window() {
    // 顔の前だけを開ける（後ろ半分は髪のまま）
    translate([0, face_win_cy, head_cz]) linear_extrude(50) scale([face_win_rx, face_win_ry]) circle(r = 1);
}
module hair() { difference() { hair_volume(); face_window(); } }

module arc_balls(cx, cy, r, a0, a1, d, sink) {
    steps = 8;
    for (i = [0 : steps - 1]) {
        b0 = a0 + (a1 - a0) * i / steps; b1 = a0 + (a1 - a0) * (i + 1) / steps;
        x0 = cx + r * cos(b0); y0 = cy + r * sin(b0);
        x1 = cx + r * cos(b1); y1 = cy + r * sin(b1);
        hull() {
            translate([x0, y0, head_surface_z(x0, y0) - sink]) sphere(d = d);
            translate([x1, y1, head_surface_z(x1, y1) - sink]) sphere(d = d);
        }
    }
}
module face() {
    for (sx = [-1, 1]) arc_balls(sx * eye_x, eye_cy, eye_arc_r, 30, 150, eye_ball, 0.15);
    arc_balls(0, mouth_cy, mouth_r, 215, 325, mouth_ball, 0.2);
}

module beret() {
    intersection() {
        union() {
            translate([beret_x, beret_y, beret_cz]) rotate([0, 0, beret_tilt]) ellipsoid3(beret_rx, beret_ry, beret_rz);
            translate([beret_x - 0.4, beret_y + beret_ry + 0.4, beret_cz]) sphere(d = beret_nub_d);
        }
        above_back();
    }
}
module buttons() {
    for (y = button_ys) translate([0, y, pocket_t - 0.3]) scale([1, 1, 0.6]) sphere(d = button_d);
}

// ---------- 色ごとの部品（重ならないように削る） ----------
module part_accent() { union() { beret(); buttons(); } }
module part_hair()   { difference() { union() { hair(); intersection() { face(); above_back(); } } part_accent(); } }
module part_skin()   { difference() { union() { head_solid(); hands(); } hair(); face(); pocket_body(); part_accent(); } }
module part_knit()   { difference() { union() { pocket_body(); difference() { torso(); head_solid(); hands(); hair(); } } part_accent(); } }

module assembly() {
    color("#EFE4D0") part_knit();
    color("#FFE3CC") part_skin();
    color("#4A3426") part_hair();
    color("#C9A27A") part_accent();
}

if      (part == "knit")   part_knit();
else if (part == "skin")   part_skin();
else if (part == "hair")   part_hair();
else if (part == "accent") part_accent();
else if (part == "all")    union() { part_knit(); part_skin(); part_hair(); part_accent(); }
else if (part == "none")   { }
else                       assembly();
