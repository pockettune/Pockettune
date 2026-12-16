// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
// Pocket Link プロフィールページ（/profiles/...）改良版
// 2026-12-16
//  1. フォントが反映されない → 文字を html で描画してフォントを付ける
//  2. 文字色 → 色見本（カラースウォッチ）＋自由入力
//  3. リンクに自分で名前（表示名）を付けられる
//  4. リンクごとに「URL」か「ファイル」かを選べる
//  5. SNS の種類は選ばせず、URL から自動で判断する（ドロップダウンなし）
// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

import wixData from 'wix-data';
import { currentMember } from 'wix-members-frontend';
import wixLocation from 'wix-location-frontend';
import { toPublicFileUrl } from 'backend/pocketLink.web';

// ─────────────────────────────────
// 設定
// ─────────────────────────────────

// フォント：キー = #fontSelector の選択肢の「値」、値 = CSS の font-family
// （2026-12-16 にプレビューのコンソールで Wix 内の名前を確認済み）
const JP_FALLBACK = "'ms gothic','ヒラギノ角ゴ pro w3','hiragino kaku gothic pro',osaka,sans-serif";
const FONTS = {
  'default':      '',                                   // エディタで設定したフォントのまま
  'cookhand':     `cookhand,${JP_FALLBACK}`,            // クックハンド
  'mincho':       'ot-pal-mincho-stdn,serif',           // 明朝体
  'cinemaletter': 'ot-pcinemaletter-stdn,sans-serif',   // シネマレター
  'rodin-l':      `rodin-light,${JP_FALLBACK}`,         // ロダンL
  'Aboreto':      'aboreto,sans-serif',                 // Aboreto
};
// 以前のデータに入っている値 → 新しい値
const FONT_ALIASES = {
  'Noto Sans JP': 'default',
  'yu-mincho':    'mincho',
};
const DEFAULT_FONT = 'default';

// 文字色の見本
const COLORS = [
  '#000000', '#FFFFFF', '#4A4A4A', '#E53935', '#FF7043', '#FBC02D',
  '#43A047', '#00897B', '#1E88E5', '#3949AB', '#8E24AA', '#EC407A',
];
const DEFAULT_COLOR = '#000000';

// SNS の種類（表示名を空にしたときに使う名前）
const SNS_LABELS = {
  instagram: 'Instagram',
  twitter:   'X',
  x:         'X',
  tiktok:    'TikTok',
  youtube:   'YouTube',
  line:      'LINE',
  facebook:  'Facebook',
  threads:   'Threads',
  spotify:   'Spotify',
  applemusic:'Apple Music',
  soundcloud:'SoundCloud',
  note:      'note',
  whatsapp:  'WhatsApp',
  homepage:  'ホームページ',
  custom:    'リンク',
};

// URL のドメイン → SNS の種類（上から順に判定）
const SNS_DOMAINS = [
  { type: 'instagram', domains: ['instagram.com'] },
  { type: 'x', domains: ['x.com', 'twitter.com'] },
  { type: 'tiktok', domains: ['tiktok.com'] },
  { type: 'youtube', domains: ['youtube.com', 'youtu.be'] },
  { type: 'line', domains: ['line.me', 'lin.ee'] },
  { type: 'facebook', domains: ['facebook.com', 'fb.com', 'fb.me'] },
  { type: 'threads', domains: ['threads.net', 'threads.com'] },
  { type: 'spotify', domains: ['spotify.com', 'spotify.link'] },
  { type: 'applemusic', domains: ['music.apple.com'] },
  { type: 'soundcloud', domains: ['soundcloud.com', 'on.soundcloud.com'] },
  { type: 'note', domains: ['note.com'] },
  { type: 'whatsapp', domains: ['wa.me', 'whatsapp.com'] },
];

// 本人だけに見せる部品（editPanel の外に置いた場合も、本人以外には閉じておく）
const EDIT_ONLY = ['#editSnsRepeater', '#colorRepeater', '#addSnsBtn', '#saveBtn', '#saveMsg'];

const MAX_LABEL = 20;   // 表示名の最大文字数
const MAX_LINKS = 20;   // リンクの最大数

// ─────────────────────────────────
// 状態
// ─────────────────────────────────
let currentLinks = [];   // 編集中のリンク
let editing = { name: '', bio: '', font: DEFAULT_FONT, color: DEFAULT_COLOR };
let baseAttrs = { name: '', bio: '' };  // エディタで付けた文字の大きさなど（<p> の class と style）を保つ

// ─────────────────────────────────
// ページ読み込み
// ─────────────────────────────────
$w.onReady(async function () {
  // 編集用の部品は、本人と分かるまで閉じておく
  EDIT_ONLY.forEach(id => { try { $w(id).collapse(); } catch (e) { /* 部品がなければ無視 */ } });

  // エディタで設定した文字スタイル（font_X クラス）を覚えておく
  baseAttrs.name = readPAttrs($w('#displayName').html);
  baseAttrs.bio  = readPAttrs($w('#bio').html);

  // リピーターは「データを入れる前に」onItemReady を登録する
  $w('#snsRepeater').onItemReady(($item, itemData) => {
    $item('#snsLinkBtn').label  = itemData.label;
    $item('#snsLinkBtn').link   = itemData.url;
    $item('#snsLinkBtn').target = '_blank';
  });

  const path = wixLocation.path;
  const slug = path[path.length - 1];

  const result = await wixData.query('Profiles').eq('slug', slug).limit(1).find();
  if (result.items.length === 0) {
    $w('#displayName').text = 'プロフィールが見つかりません';
    return;
  }
  const profile = result.items[0];

  editing = {
    name:  profile.displayName || '',
    bio:   profile.bio || '',
    font:  normalizeFont(profile.fontFamily),
    color: isColor(profile.fontColor) ? profile.fontColor : DEFAULT_COLOR,
  };

  renderProfile(profile);

  try {
    const member = await currentMember.getMember();
    if (member && member._id === profile.userId) {
      showEditPanel(profile);
    }
  } catch (e) {
    // 未ログイン
  }
});

// ─────────────────────────────────
// 表示
// ─────────────────────────────────
function renderProfile(profile) {
  renderTexts();

  if (profile.profileImage) $w('#iconImage').src = profile.profileImage;

  if (profile.bgImage) {
    $w('#bgImageEl').src = profile.bgImage;
    $w('#bgImageEl').show();
  } else {
    $w('#bgImageEl').hide();
  }

  renderLinks(parseLinks(profile.snsLinks));
}

// 名前と自己紹介を、フォントと色を付けて描画する
function renderTexts() {
  const family = FONTS[editing.font];
  const css = (family ? `font-family:${family};` : '') + `color:${editing.color};`;
  $w('#displayName').html = toHtml(editing.name || '名前未設定', css, baseAttrs.name);
  $w('#bio').html         = toHtml(editing.bio, css, baseAttrs.bio);
}

function renderLinks(links) {
  const shown = links.filter(l => isSafeUrl(l.url));
  if (shown.length === 0) {
    $w('#snsRepeater').data = [];
    $w('#snsRepeater').collapse();
    return;
  }
  $w('#snsRepeater').data = shown.map((l, i) => ({
    _id:   `v${i}`,
    label: displayLabel(l),
    url:   l.url,
  }));
  $w('#snsRepeater').expand();
}

// ─────────────────────────────────
// 編集パネル（本人のみ）
// ─────────────────────────────────
function showEditPanel(profile) {
  $w('#editPanel').expand();
  EDIT_ONLY.forEach(id => { try { $w(id).expand(); } catch (e) { /* 部品がなければ無視 */ } });

  $w('#inputName').value      = editing.name;
  $w('#inputBio').value       = editing.bio;
  $w('#fontSelector').value   = editing.font;
  $w('#inputFontColor').value = editing.color;

  if (profile.bgImage) {
    $w('#bgPreview').src = profile.bgImage;
    $w('#bgPreview').show();
  }

  // ── 画像のアップロード（今までと同じ） ──
  $w('#iconUpload').onChange(async () => {
    try {
      const up = await $w('#iconUpload').uploadFiles();
      if (up.length > 0) $w('#iconImage').src = up[0].fileUrl;
    } catch (e) { console.error('アイコンアップロードエラー:', e); }
  });

  $w('#bgImageUpload').onChange(async () => {
    try {
      const up = await $w('#bgImageUpload').uploadFiles();
      if (up.length > 0) {
        const url = up[0].fileUrl;
        $w('#bgImageEl').src = url;
        $w('#bgImageEl').show();
        $w('#bgPreview').src = url;
        $w('#bgPreview').show();
      }
    } catch (e) { console.error('背景画像アップロードエラー:', e); }
  });

  // ── 名前・自己紹介・フォントのリアルタイムプレビュー ──
  $w('#inputName').onInput(() => { editing.name = $w('#inputName').value; renderTexts(); });
  $w('#inputBio').onInput(()  => { editing.bio  = $w('#inputBio').value;  renderTexts(); });

  $w('#fontSelector').onChange(() => {
    const f = $w('#fontSelector').value;
    if (f in FONTS) { editing.font = f; renderTexts(); }
  });

  // ── 文字色：見本をタップ、または #RRGGBB を入力 ──
  setupColorSwatches();
  $w('#inputFontColor').onInput(() => {
    const c = $w('#inputFontColor').value.trim();
    if (isColor(c)) { setColor(c); }
  });

  // ── リンクの編集 ──
  currentLinks = parseLinks(profile.snsLinks).map(l => ({ ...l, _key: newKey() }));
  setupEditRepeater();
  renderEditRepeater();

  $w('#addSnsBtn').onClick(() => {
    if (currentLinks.length >= MAX_LINKS) return;
    currentLinks.push({ _key: newKey(), kind: 'url', type: 'custom', label: '', url: '', fileName: '' });
    renderEditRepeater();
  });

  $w('#saveMsg').hide();
  $w('#saveBtn').onClick(() => saveProfile(profile._id));
}

// ── 色見本 ──
function setupColorSwatches() {
  $w('#colorRepeater').onItemReady(($item, itemData) => {
    $item('#colorSwatch').style.backgroundColor = itemData.color;
    markSwatch($item, itemData.color === editing.color);
    $item('#colorSwatch').onClick(() => setColor(itemData.color));
  });
  $w('#colorRepeater').data = COLORS.map((c, i) => ({ _id: `c${i}`, color: c }));
}

function setColor(c) {
  editing.color = c.toUpperCase();
  $w('#inputFontColor').value = editing.color;
  renderTexts();
  $w('#colorRepeater').forEachItem(($item, itemData) => {
    markSwatch($item, itemData.color === editing.color);
  });
}

function markSwatch($item, selected) {
  $item('#colorSwatch').style.borderColor = selected ? '#FF4081' : '#CCCCCC';
  $item('#colorSwatch').style.borderWidth = selected ? '3px' : '1px';
}

// ── リンク編集用リピーター ──
function setupEditRepeater() {
  $w('#editSnsRepeater').onItemReady(($item, itemData) => {
    const key = itemData._id;
    const link = () => currentLinks.find(l => l._key === key);
    const l = link();

    $item('#linkLabelInput').value  = l.label || '';
    $item('#linkLabelInput').placeholder = l.kind === 'file'
      ? 'ボタンに表示するファイル名'
      : `表示名（空なら「${displayLabel({ ...l, label: '' })}」）`;
    $item('#linkKindRadio').value   = l.kind === 'file' ? 'file' : 'url';
    $item('#snsUrlInput').value     = l.kind === 'file' ? '' : (l.url || '');
    $item('#fileNameText').text     = l.kind === 'file' && l.fileName ? `📎 ${l.fileName}` : 'ファイル未選択';
    showKind($item, l.kind === 'file' ? 'file' : 'url');


    $item('#linkLabelInput').onInput(() => {
      link().label = String($item('#linkLabelInput').value || '').substring(0, MAX_LABEL);
    });

    $item('#linkKindRadio').onChange(() => {
      const kind = $item('#linkKindRadio').value;
      const cur = link();
      cur.kind = kind;
      cur.url = '';
      cur.fileName = '';
      $item('#snsUrlInput').value = '';
      $item('#fileNameText').text = 'ファイル未選択';
      showKind($item, kind);
      $item('#linkLabelInput').placeholder = kind === 'file'
        ? 'ボタンに表示するファイル名'
        : `表示名（空なら「${displayLabel({ ...cur, label: '' })}」）`;
    });

    $item('#snsUrlInput').onInput(() => {
      const cur = link();
      cur.url = $item('#snsUrlInput').value.trim();
      cur.type = detectType(cur.url);
      $item('#linkLabelInput').placeholder = `表示名（空なら「${displayLabel({ ...cur, label: '' })}」）`;
    });

    $item('#linkFileUpload').onChange(async () => {
      if ($item('#linkFileUpload').value.length === 0) return;
      $item('#fileNameText').text = 'アップロード中…';
      try {
        const up = await $item('#linkFileUpload').uploadFiles();
        if (up.length === 0) return;
        const publicUrl = await toPublicFileUrl(up[0].fileUrl);
        const cur = link();
        cur.url = publicUrl;
        cur.type = 'file';
        cur.fileName = up[0].originalFileName || 'ファイル';
        $item('#fileNameText').text = `📎 ${cur.fileName}`;
        // 表示名が空なら、元のファイル名（拡張子なし）を入れておく。あとから自由に書き換えられる
        if (!cur.label || !cur.label.trim()) {
          cur.label = cur.fileName.replace(/\.[^.]+$/, '').slice(0, MAX_LABEL);
          $item('#linkLabelInput').value = cur.label;
        }
      } catch (e) {
        console.error('ファイルアップロードエラー:', e);
        $item('#fileNameText').text = '❌ アップロードに失敗しました';
      }
    });

    $item('#deleteSnsBtn').onClick(() => {
      currentLinks = currentLinks.filter(x => x._key !== key);
      renderEditRepeater();
    });
  });
}

function renderEditRepeater() {
  // _id を行ごとに固定（削除しても他の行の入力がずれないようにする）
  $w('#editSnsRepeater').data = currentLinks.map(l => ({ _id: l._key }));
  if (currentLinks.length >= MAX_LINKS) $w('#addSnsBtn').disable();
  else $w('#addSnsBtn').enable();
}

function showKind($item, kind) {
  if (kind === 'file') {
    $item('#snsUrlInput').collapse();
    $item('#linkFileUpload').expand();
    $item('#fileNameText').expand();
  } else {
    $item('#linkFileUpload').collapse();
    $item('#fileNameText').collapse();
    $item('#snsUrlInput').expand();
  }
}

// ─────────────────────────────────
// 保存
// ─────────────────────────────────
async function saveProfile(profileId) {
  $w('#saveBtn').disable();
  $w('#saveMsg').hide();

  try {
    const member  = await currentMember.getMember();
    const current = await wixData.get('Profiles', profileId);
    if (!member || member._id !== current.userId) {
      throw new Error('権限エラー');
    }

    // 不正な URL を弾く（http/https のみ）
    const bad = currentLinks.filter(l => l.url && !isSafeUrl(l.url));
    if (bad.length > 0) {
      showMsg('❌ URL は https:// から始まる形で入力してください。');
      $w('#saveBtn').enable();
      return;
    }

    const links = currentLinks
      .filter(l => l.url && l.url.trim() !== '')
      .map(l => ({
        kind:  l.kind === 'file' ? 'file' : 'url',
        type:  l.kind === 'file' ? 'file' : detectType(l.url),
        label: (l.label || '').trim().slice(0, MAX_LABEL),
        url:   l.url.trim(),
        fileName: l.kind === 'file' ? (l.fileName || '') : '',
      }));

    await wixData.update('Profiles', {
      ...current,                          // ほかの項目を消さない
      displayName:  editing.name,
      bio:          editing.bio,
      bgImage:      $w('#bgImageEl').src,
      fontFamily:   editing.font,
      fontColor:    editing.color,
      profileImage: $w('#iconImage').src,
      snsLinks:     JSON.stringify(links),
    });

    renderLinks(links);
    showMsg('✅ 保存しました！');
  } catch (error) {
    console.error('保存エラー:', error);
    showMsg('❌ 保存に失敗しました。再度お試しください。');
  }

  $w('#saveBtn').enable();
}

function showMsg(text) {
  $w('#saveMsg').text = text;
  $w('#saveMsg').show();
  setTimeout(() => $w('#saveMsg').hide(), 3000);
}

// ─────────────────────────────────
// ユーティリティ
// ─────────────────────────────────
function parseLinks(raw) {
  let arr = [];
  try { arr = typeof raw === 'string' ? JSON.parse(raw) : (raw || []); }
  catch (e) { arr = []; }
  if (!Array.isArray(arr)) return [];
  // 古い形式 { type, url } もそのまま読める
  return arr.map(l => ({
    kind:  l.kind === 'file' ? 'file' : 'url',
    type:  l.type || 'custom',
    label: l.label || '',
    url:   l.url || '',
    fileName: l.fileName || '',
  }));
}

function displayLabel(l) {
  if (l.label && l.label.trim()) return l.label.trim();
  if (l.kind === 'file') return l.fileName || 'ファイル';
  const type = l.type && l.type !== 'custom' ? l.type : detectType(l.url);
  if (SNS_LABELS[type] && type !== 'custom') return SNS_LABELS[type];
  return hostOf(l.url) || 'リンク';
}

// URL から SNS の種類を判断する。分からなければ 'custom'
function detectType(url) {
  const host = hostOf(url);
  if (!host) return 'custom';
  for (const entry of SNS_DOMAINS) {
    const hit = entry.domains.filter(d => host === d || host.endsWith('.' + d)).length > 0;
    if (hit) return entry.type;
  }
  return 'custom';
}

// URL からドメイン（www. を除く）を取り出す
function hostOf(url) {
  const m = /^https?:\/\/([^\/?#:]+)/i.exec((url || '').trim());
  return m ? m[1].toLowerCase().replace(/^www\./, '') : '';
}

function isSafeUrl(u) {
  return typeof u === 'string' && /^https?:\/\/[^\s]+$/i.test(u.trim());
}

function isColor(c) {
  return typeof c === 'string' && /^#[0-9A-Fa-f]{6}$/.test(c);
}

function newKey() {
  return 'k' + Math.random().toString(36).slice(2, 10);
}

// 最初の <p> の class と style をそのまま取り出す（文字の大きさなどを保つため）
function readPAttrs(html) {
  const m = /<p\b([^>]*)>/i.exec(html || '');
  if (!m) return '';
  const attrs = [];
  const cls = /class="([^"]*)"/.exec(m[1]);
  const sty = /style="([^"]*)"/.exec(m[1]);
  if (cls) attrs.push(`class="${cls[1]}"`);
  if (sty) attrs.push(`style="${sty[1]}"`);
  return attrs.join(' ');
}

function normalizeFont(v) {
  const f = FONT_ALIASES[v] || v;
  return f in FONTS ? f : DEFAULT_FONT;
}

function escapeHtml(s) {
  return String(s)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function toHtml(text, css, attrs) {
  const body = escapeHtml(text).replace(/\n/g, '<br>');
  const a = attrs ? ` ${attrs}` : '';
  return `<p${a}><span style="${css}">${body}</span></p>`;
}
