// More hand-inked place elements, added so a story can ask for the objects its words name (a candle, a calendar,
// a chalkboard, a fork in the road...) instead of reusing a preset set. Same contract as places.js ELEMENTS:
//   ({ P, rnd, style, rough }, e) => draws paper.js paths for the element at e.x, e.y (feet / base point).
const W = 1920, HGT = 1080;
const L = (P, style, a, b, w = 3) => style(new P.Path.Line(a, b), null, w);
const R = (P, style, x, y, w, h, fill, sw = 3) => style(new P.Path.Rectangle([x, y], [w, h]), fill, sw);
const poly = (P, style, pts, fill, sw = 3) => style(new P.Path({ segments: pts, closed: true }), fill, sw);

export const SCENERY2 = {
  // a lit candle on a small holder
  candle: ({ P, style }, e) => {
    const { x, y, s = 1 } = e;
    R(P, style, x - 26 * s, y - 14 * s, 52 * s, 14 * s, e.holder || '#b58b4a');
    R(P, style, x - 12 * s, y - 92 * s, 24 * s, 80 * s, e.wax || '#f3ead2');
    L(P, style, [x, y - 92 * s], [x, y - 102 * s], 3);
    poly(P, style, [[x - 12 * s, y - 100 * s], [x, y - 150 * s], [x + 12 * s, y - 100 * s], [x, y - 90 * s]], '#f6b73c', 3);
    style(new P.Path.Circle([x, y - 112 * s], 36 * s), '#ffe9a0', 0).opacity = 0.28;
  },
  // wall calendar with a few torn-off pages hanging
  calendar: ({ P, style }, e) => {
    const { x, y, w = 180, h = 230 } = e;
    R(P, style, x, y, w, h, '#f7f1e1');
    R(P, style, x, y, w, 50, e.head || '#b8473a');
    for (let r = 0; r < 4; r++) for (let c = 0; c < 5; c++) R(P, style, x + 16 + c * 30, y + 70 + r * 36, 22, 24, null, 1.2);
    style(new P.Path.Circle([x + w / 2, y - 6], 7), '#2b2622', 1);
    poly(P, style, [[x + w + 30, y + 160], [x + w + 100, y + 150], [x + w + 94, y + 226], [x + w + 24, y + 232]], '#efe6cf', 2).opacity = 0.9;
  },
  chalkboard: ({ P, style }, e) => {
    const { x, y, w = 520, h = 300 } = e;
    R(P, style, x - 12, y - 12, w + 24, h + 24, '#8a6a44');
    R(P, style, x, y, w, h, e.color || '#31453c', 2);
    for (let i = 0; i < 4; i++) L(P, style, [x + 40, y + 60 + i * 52], [x + 40 + (w - 160) * (0.45 + 0.5 * ((i * 37) % 10) / 10), y + 60 + i * 52], 4).strokeColor = '#e9efe6';
    style(new P.Path.Circle([x + w - 80, y + h - 70], 36), null, 3).strokeColor = '#e9efe6';
    R(P, style, x + 30, y + h + 12, w - 60, 10, '#6b5233', 2);
  },
  lectern: ({ P, style }, e) => {
    const { x, y, s = 1 } = e;
    poly(P, style, [[x - 70 * s, y - 210 * s], [x + 70 * s, y - 210 * s], [x + 54 * s, y], [x - 54 * s, y]], e.color || '#8c633d');
    poly(P, style, [[x - 84 * s, y - 224 * s], [x + 84 * s, y - 224 * s], [x + 70 * s, y - 200 * s], [x - 70 * s, y - 200 * s]], '#a67c53');
    R(P, style, x - 38 * s, y - 252 * s, 76 * s, 30 * s, '#f3ead2', 2);
  },
  mountain: ({ P, style }, e) => {
    const y = e.y ?? 700, col = e.color || '#8d9db0';
    for (const [cx, hh, ww] of e.peaks || [[480, 300, 420], [900, 400, 520], [1400, 320, 460]]) {
      poly(P, style, [[cx - ww / 2, y], [cx, y - hh], [cx + ww / 2, y]], col, 3);
      poly(P, style, [[cx - ww * 0.11, y - hh * 0.78], [cx, y - hh], [cx + ww * 0.11, y - hh * 0.78], [cx + ww * 0.04, y - hh * 0.7], [cx - ww * 0.03, y - hh * 0.74]], '#f4f6f8', 2);
    }
  },
  // a wire fence with a closed gate: posts, strands and a gate in the middle (a threshold, not a camp)
  wirefence: ({ P, style }, e) => {
    const y = e.y ?? 840, x0 = e.x0 ?? 120, x1 = e.x1 ?? 1800, gx = e.gate ?? (x0 + x1) / 2;
    for (let x = x0; x <= x1; x += 160) R(P, style, x - 7, y - 220, 14, 220, '#6e5a46', 3);
    for (const dy of [60, 110, 160, 205]) L(P, style, [x0, y - dy], [x1, y - dy], 2);
    if (e.gate !== null) { R(P, style, gx - 120, y - 230, 240, 230, null, 5); L(P, style, [gx - 120, y - 230], [gx + 120, y], 3); L(P, style, [gx + 120, y - 230], [gx - 120, y], 3); }
  },
  bigclock: ({ P, style }, e) => {
    const { x, y, r = 90 } = e;
    style(new P.Path.Circle([x, y], r), '#f7f1e1', 5);
    for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; L(P, style, [x + Math.sin(a) * r * 0.82, y - Math.cos(a) * r * 0.82], [x + Math.sin(a) * r * 0.93, y - Math.cos(a) * r * 0.93], 3); }
    L(P, style, [x, y], [x + r * 0.15, y - r * 0.55], 5); L(P, style, [x, y], [x - r * 0.38, y + r * 0.1], 5);
  },
  barn: ({ P, style }, e) => {
    const { x, y, w = 560, h = 330 } = e;
    poly(P, style, [[x, y], [x, y - h * 0.65], [x + w / 2, y - h], [x + w, y - h * 0.65], [x + w, y]], e.color || '#b0533f');
    R(P, style, x + w * 0.3, y - h * 0.55, w * 0.4, h * 0.55, '#7c3a2c', 4);
    L(P, style, [x + w * 0.3, y - h * 0.55], [x + w * 0.7, y], 3); L(P, style, [x + w * 0.7, y - h * 0.55], [x + w * 0.3, y], 3);
    for (let i = 0; i < 4; i++) style(new P.Path.Ellipse({ center: [x + w * (0.12 + i * 0.26), y - 18], radius: [48, 26] }), '#e2c46a', 3);
  },
  bench: ({ P, style }, e) => {
    const { x, y, w = 360 } = e;
    R(P, style, x, y - 90, w, 18, '#8d6a44'); R(P, style, x, y - 150, w, 16, '#8d6a44'); R(P, style, x, y - 126, w, 16, '#8d6a44');
    for (const dx of [20, w - 36]) R(P, style, x + dx, y - 72, 16, 72, '#6e5238');
  },
  lamppost: ({ P, style }, e) => {
    const { x, y } = e;
    R(P, style, x - 7, y - 330, 14, 330, '#3a3a3a'); R(P, style, x - 26, y - 372, 52, 44, '#f3d682', 4);
    style(new P.Path.Circle([x, y - 350], 90), '#fff1b0', 0).opacity = 0.2;
  },
  bookstack: ({ P, style }, e) => {
    const { x, y, s = 1 } = e;
    [['#8b4a3c', 190], ['#47688a', 170], ['#6c8a47', 150], ['#c19a4a', 120]].forEach(([c, w], i) => R(P, style, x - w * s / 2 + (i % 2) * 8, y - (i + 1) * 30 * s, w * s, 30 * s, c, 3));
  },
  // a chestnut with two blossoms (the girl's tree)
  chestnut: ({ P, style }, e) => {
    const { x, y, s = 1 } = e;
    R(P, style, x - 18 * s, y - 220 * s, 36 * s, 220 * s, '#72523a');
    for (const [dx, dy, r] of [[-90, -280, 90], [70, -300, 100], [-10, -380, 110], [130, -230, 70], [-140, -210, 70]]) style(new P.Path.Circle([x + dx * s, y + dy * s], r * s), e.leaf || '#6f9e55', 3);
    for (const [dx, dy] of [[-30, -330], [60, -270]]) { style(new P.Path.Circle([x + dx * s, y + dy * s], 16 * s), '#f7e9ee', 3); style(new P.Path.Circle([x + dx * s, y + dy * s], 6 * s), '#e9a2b6', 1); }
  },
  doorway: ({ P, style }, e) => {
    const { x, y, w = 260, h = 420 } = e;
    R(P, style, x - 16, y - h - 16, w + 32, h + 16, '#7a5a3a');
    R(P, style, x, y - h, w, h, e.light || '#fff3c4', 3);
    poly(P, style, [[x + w * 0.15, y], [x + w * 0.85, y], [x + w * 1.8, y + 90], [x - w * 0.8, y + 90]], '#fff3c4', 0).opacity = 0.35;
  },
  // a fork in the road: three paths leaving one point, each ending at a small sign
  fork: ({ P, style }, e) => {
    const { x, y } = e, col = e.color || '#d3bf92';
    for (const dx of [-760, 0, 760]) poly(P, style, [[x - 40, y], [x + 40, y], [x + dx + 60, y - 330], [x + dx - 60, y - 330]], col, 3);
    for (const dx of [-760, 0, 760]) { R(P, style, x + dx - 6, y - 440, 12, 110, '#6e5238', 2); R(P, style, x + dx - 70, y - 470, 140, 44, '#e8d6a8', 3); }
  },
  river: ({ P, style }, e) => {
    const y = e.y ?? 780, h = e.h ?? 120;
    const p = new P.Path({ segments: [[-40, y], [W + 40, y - 20], [W + 40, y + h], [-40, y + h + 20]], closed: true }); p.smooth(); style(p, e.color || '#8dbfd8', 3);
    for (let i = 0; i < 9; i++) L(P, style, [i * 220 + 60, y + 40 + (i % 3) * 22], [i * 220 + 150, y + 40 + (i % 3) * 22], 2).opacity = 0.5;
  },
  flowers: ({ P, rnd, style }, e) => {
    const y = e.y ?? 960, n = e.n ?? 70, cols = e.colors || ['#f0b6c8', '#f7e27a', '#ffffff', '#e08a6a'];
    for (let i = 0; i < n; i++) { const fx = (i * 137 % W), fy = y + (i * 53 % 90); L(P, style, [fx, fy], [fx, fy - 38], 2).strokeColor = '#537252'; style(new P.Path.Circle([fx, fy - 42], 9), cols[i % cols.length], 1.5); }
  },
  chessboard: ({ P, style }, e) => {
    const { x, y, s = 1 } = e;
    for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) R(P, style, x + c * 34 * s, y - (r + 1) * 22 * s, 34 * s, 22 * s, (r + c) % 2 ? '#3b2f28' : '#efe2c8', 1.5);
  },
  hourglass: ({ P, style }, e) => {
    const { x, y, s = 1 } = e;
    poly(P, style, [[x - 40 * s, y - 130 * s], [x + 40 * s, y - 130 * s], [x + 6 * s, y - 65 * s], [x + 40 * s, y], [x - 40 * s, y], [x - 6 * s, y - 65 * s]], '#e9f0f0', 3);
    poly(P, style, [[x - 26 * s, y - 120 * s], [x + 26 * s, y - 120 * s], [x, y - 80 * s]], '#e5c26a', 1);
    poly(P, style, [[x - 30 * s, y], [x + 30 * s, y], [x, y - 36 * s]], '#e5c26a', 1);
    R(P, style, x - 48 * s, y - 142 * s, 96 * s, 12 * s, '#7a5a3a', 2); R(P, style, x - 48 * s, y, 96 * s, 12 * s, '#7a5a3a', 2);
  },
  windowframe: ({ P, style }, e) => {
    const { x, y, w = 260, h = 320 } = e;
    R(P, style, x - 12, y - 12, w + 24, h + 24, '#8a6a44'); R(P, style, x, y, w, h, e.glass || '#cfe6ee', 2);
    L(P, style, [x + w / 2, y], [x + w / 2, y + h], 4); L(P, style, [x, y + h / 2], [x + w, y + h / 2], 4);
  },
  emptychair: ({ P, style }, e) => {
    const { x, y, s = 1 } = e;
    R(P, style, x - 50 * s, y - 100 * s, 100 * s, 16 * s, '#8a6a44'); R(P, style, x - 50 * s, y - 220 * s, 14 * s, 130 * s, '#8a6a44');
    for (const dx of [-46, 34]) R(P, style, x + dx * s, y - 84 * s, 12 * s, 84 * s, '#6e5238');
  },
  photoframe: ({ P, style }, e) => {
    const { x, y, w = 130, h = 170 } = e;
    R(P, style, x - 8, y - 8, w + 16, h + 16, '#7a5a3a'); R(P, style, x, y, w, h, '#e7dfd0', 2);
    style(new P.Path.Circle([x + w / 2, y + h * 0.38], 22), '#c9b9a0', 2); poly(P, style, [[x + w * 0.2, y + h], [x + w / 2, y + h * 0.6], [x + w * 0.8, y + h]], '#c9b9a0', 2);
  },
};
