// How a person is drawn (PixiJS Graphics, every frame). Storybook style: round outlined limbs with volume, tunics and long
// robes that follow the legs, mantles, sashes, headcloths, hair and beards with shape, eyes with whites and highlights,
// sandals, a soft cell shade on the side away from the light and a ground shadow.
//
// look keys: skin shirt(=tunic or robe colour) sleeve vest apron belt sash trim mantle headcloth band hair hairStyle(short|long|bald|curly)
//            beard moustache shoes sandals legs robe(true: tunic reaches the feet) skirt rags pack
//            bottom(none|shorts|skirt) bottomColor top(shirt|tunic) longSleeve
import { clamp, lerp, hex, mulberry } from './util.js';
import { DIM, FOOT, skeleton, legOutline } from './skeleton.js';
export { DIM } from './skeleton.js';

const INK = 0x2b2622;

export function shade(c, f) {
  const r = (c >> 16) & 255, g = (c >> 8) & 255, b = c & 255;
  const m = v => Math.max(0, Math.min(255, Math.round(v * f)));
  return (m(r) << 16) | (m(g) << 8) | m(b);
}
const mid = (a, b, u = 0.5) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u)];
const add = (a, b, k = 1) => [a[0] + b[0] * k, a[1] + b[1] * k];
const rad = d => d * Math.PI / 180;

// One closed silhouette covers the ankle and ends on a flat sole, including sandals.
export function paintFoot(g, ankle, facing, scale, shoe, skin, sandals=false) {
  const Q=(x,y)=>[ankle[0]+facing*x*scale,ankle[1]+y*scale];
  g.moveTo(...Q(-10,-11)).quadraticCurveTo(...Q(0,-14),...Q(9,-6))
    .quadraticCurveTo(...Q(27,-5),...Q(27,3)).quadraticCurveTo(...Q(27,9),...Q(19,9))
    .lineTo(...Q(-10,9)).closePath().fill(sandals?skin:shoe)
    .stroke({width:FOOT.outline*scale,color:INK,join:'round'});
  if(sandals) {
    g.moveTo(...Q(-9,6)).lineTo(...Q(23,6)).stroke({width:4*scale,color:shoe,cap:'round'});
    g.moveTo(...Q(3,-8)).lineTo(...Q(10,5)).stroke({width:3*scale,color:shoe,cap:'round'});
  }
}



// a limb as a thick outlined sausage: ink pass over every segment, then colour passes on top (no seams at the joints)
function sausage(g, pts, w, outline, fills) {
  g.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) g.lineTo(pts[i][0], pts[i][1]);
  g.stroke({ width: w + outline * 2, color: INK, cap: 'round', join: 'round' });
  fills.forEach(([a, b, col], i) => {
    g.moveTo(pts[a][0], pts[a][1]); g.lineTo(pts[b][0], pts[b][1]);
    g.stroke({ width: w, color: col, cap: 'round', join: 'round' });
  });
}

export function paintActor(A, g, t, at, p, k) {
  const lk = A.look, F = at.facing, seed = A.seed;
  const skin = hex(lk.skin || '#f1c9a0'), skinD = shade(skin, 0.86);
  const shirt = hex(lk.shirt || '#4f86c6'), shirtD = shade(shirt, 0.8);
  const sleeve = hex(lk.sleeve || lk.shirt || '#4f86c6');
  const shoeC = hex(lk.shoes || '#5a3f28'), legC = skin;
  const skirt = lk.bottom === 'skirt' || !!lk.skirt;
  const shortTop = !lk.robe && (lk.top === 'shirt' || (lk.top == null && lk.bottom != null));
  const bottomC = hex(lk.bottomColor || lk.legs || '#43536b');
  const OUT = 3.4 * k, X = at.x, Y = at.y;
  const robe = !!lk.robe;

  // ---- skeleton
  const { hip, neckB, sh, u, n, hc, legBack, legFront, armBack, armFront } = skeleton(at, p, k);
  const nr = n[0] >= 0 ? n : [-n[0], -n[1]];
  const hd = p.headDrop, R = DIM.head * k;
  const hairC = hex(lk.hair || '#3a2a1e'), style = lk.hairStyle || 'short';

  // ---- ground shadow
  g.ellipse(X, Y + 3 * k, 62 * k, 12 * k).fill({ color: 0x1a1208, alpha: 0.13 });
  g.ellipse(X, Y + 3 * k, 38 * k, 7 * k).fill({ color: 0x1a1208, alpha: 0.12 });

  const sway = Math.sin(t * 3 + seed % 5) * 4 * k, drag = at.moving ? -F * (at.moving.verb === 'run' ? 26 : 12) * k : 0;
  const TW = 30 * k, HW = (robe ? 36 : shortTop ? 28 : skirt ? 36 : 31) * k, len = (shortTop ? 7 : skirt ? 56 : 44) * k;
  const Sa = add(sh, n, TW), Sb = add(sh, n, -TW);
  const wmid = mid(hip, sh, 0.42), Wa = add(wmid, n, 26 * k), Wb = add(wmid, n, -26 * k);
  const Ha = add(hip, n, HW), Hb = add(hip, n, -HW);

  // Back hair is behind the body, not a beard-shaped oval painted over the collar.
  if (style === 'long') {
    const Q = (x, y) => [hc[0] + F * x * R, hc[1] + y * R];
    g.moveTo(...Q(-1.02, -0.12)).bezierCurveTo(...Q(-1.13, -1.25), ...Q(0.83, -1.28), ...Q(1.02, -0.24))
      .bezierCurveTo(...Q(1.12, 0.46), hc[0] + F * R * 1.13, sh[1] + 14 * k, hc[0] + F * R * 0.65, sh[1] + 17 * k)
      .quadraticCurveTo(hc[0] - F * R * 0.40, sh[1] + 24 * k, hc[0] - F * R * 1.08, sh[1] + 12 * k)
      .bezierCurveTo(...Q(-1.20, 0.96), ...Q(-1.12, 0.26), ...Q(-1.02, -0.12)).closePath()
      .fill(hairC).stroke({ width: OUT * 0.85, color: INK, join: 'round' });
    g.moveTo(...Q(-0.90, 0.20)).quadraticCurveTo(...Q(-1.05, 0.90), hc[0] - F * R * 0.82, sh[1] + 8 * k)
      .stroke({ width: 2 * k, color: shade(hairC, 1.32), alpha: 0.55 });
  }
  // ---- mantle (behind everything: a cloak hanging from the shoulders)
  if (lk.mantle) {
    const m = hex(lk.mantle), tail = add(hip, u, -(robe ? 120 : 70) * k), tx = drag * 1.6 + sway * 0.6;
    g.moveTo(...add(sh, n, TW + 7 * k)).lineTo(...add(Ha, n, 14 * k)).quadraticCurveTo(tail[0] + n[0] * 30 * k + tx, tail[1] + 24 * k, tail[0] - n[0] * 30 * k + tx, tail[1] + 24 * k).lineTo(...add(Hb, n, -14 * k)).lineTo(...add(sh, n, -TW - 7 * k)).closePath()
      .fill(m).stroke({ width: OUT, color: INK, join: 'round' });
  }
  // ---- back leg and arm
  const foot = leg => paintFoot(g, leg[2], F, k, shoeC, skin, lk.sandals);
  const leg = l => {
    // One silhouette: no seam around the knee and no round cap below the shoe.
    g.poly(legOutline(l,k).flat())
      .fill(legC).stroke({width:2.8*k,color:INK,join:'round'});
    if (lk.bottom === 'shorts' && !robe && !skirt) {
      const end = mid(l[0], l[1], 0.68);
      g.moveTo(...l[0]).lineTo(...end).stroke({ width: 29 * k + OUT * 2, color: INK, cap: 'butt' });
      g.moveTo(...l[0]).lineTo(...end).stroke({ width: 29 * k, color: bottomC, cap: 'butt' });
    }
  };
  const arm = a => {
    const longSleeve = lk.longSleeve ?? robe;
    const cuff = longSleeve ? mid(a[1], a[2], 0.84) : mid(a[0], a[1], 0.46);
    const exposed = longSleeve ? [cuff, a[2]] : [cuff, a[1], a[2]];
    sausage(g, exposed, 16 * k, OUT * 0.8, exposed.slice(1).map((_,i) => [i, i+1, skin]));
    // A fitted sleeve has a flat cuff, not a pill-shaped shoulder sticking out of the torso.
    const pts = longSleeve ? [a[0], a[1], cuff] : [a[0], cuff];
    const edge = (pt, next, width) => {
      const dx = next[0] - pt[0], dy = next[1] - pt[1], len = Math.hypot(dx, dy) || 1;
      return [-dy / len * width, dx / len * width];
    };
    const sides = pts.map((pt, i) => edge(pts[Math.max(0, i - 1)], pts[Math.min(pts.length - 1, i + 1)], (i === 0 ? 11 : 9) * k));
    const poly = [...pts.map((pt,i) => add(pt,sides[i])), ...pts.map((pt,i) => add(pt,sides[i],-1)).reverse()];
    g.poly(poly.flat()).fill(sleeve).stroke({ width: OUT * 0.8, color: INK, join: 'round' });
    g.circle(a[2][0], a[2][1], 8.5 * k).fill(skin).stroke({ width: OUT * 0.7, color: INK });
  };
  // Both legs belong under the garment, including the near leg during a stride.
  leg(legBack); leg(legFront); arm(armBack);

  // ---- torso: tunic (to mid-thigh) or robe (follows the legs down to the feet)
  const hem = (lk.rags ? 0 : 1);
  const bodyPath = () => {
    g.moveTo(...Sa).lineTo(...Wa);
    if (robe) {
      // the hem is as wide as the body and hangs from the hips; it swings out toward the stepping foot
      const fF = legFront[2], fB = legBack[2], cx = (fF[0] + fB[0]) / 2 + drag * 0.4, hy = Math.max(Math.min(fF[1], Y), Math.min(fB[1], Y)) - 7 * k, hw = HW + 16 * k;
      const lying = Math.abs(p.lean) > 1;
      const hf = lying ? [fF[0], fF[1] - 6 * k] : [cx + hw, hy - (fF[1] < fB[1] ? 5 * k : 0)], hb = lying ? [fB[0], fB[1] - 6 * k] : [cx - hw, hy - (fB[1] < fF[1] ? 5 * k : 0)];
      g.lineTo(...add(Ha, n, 4 * k)).quadraticCurveTo(hf[0] + 4 * k, hip[1] + (hy - hip[1]) * 0.55, hf[0], hf[1])
        .quadraticCurveTo((hf[0] + hb[0]) / 2, Math.max(hf[1], hb[1]) + 9 * k, hb[0], hb[1])
        .quadraticCurveTo(hb[0] - 4 * k, hip[1] + (hy - hip[1]) * 0.55, ...add(Hb, n, -4 * k));
    } else {
      const Ea = add(add(hip, u, -len), n, HW + (shortTop ? 0 : 9) * k), Eb = add(add(hip, u, -len), n, -HW - (shortTop ? 0 : 9) * k);
      g.lineTo(...Ea).quadraticCurveTo(...add(mid(Ea, Eb), u, -9 * k + (at.moving ? 4 * k : 0)), ...Eb);
    }
    g.lineTo(...Wb).lineTo(...Sb).closePath();
  };
  bodyPath(); g.fill(shirt).stroke({ width: OUT, color: INK, join: 'round' });
  // cell shade on the side away from the light
  g.poly([...sh, ...add(sh, nr, TW), ...add(wmid, nr, 26 * k), ...add(hip, nr, HW), ...add(add(hip, u, -len * (robe ? 2.6 : 0.9)), nr, HW * 0.9), ...add(add(hip, u, -len * (robe ? 2.6 : 0.9)), u, 0)]).fill({ color: 0x000000, alpha: 0.08 });
  // A skirt has its own colour; the shirt keeps the character's signature colour.
  if (skirt && !robe) {
    const waist = add(hip, u, 12 * k), ea = add(add(hip, u, -56*k), n, HW + 9 * k), eb = add(add(hip, u, -56*k), n, -HW - 9 * k);
    // Cloth rests on the mattress too; a flared skirt must not cut through its surface.
    if(p.support?.kind==='bed'&&Math.abs(p.lean)>1) {
      for(const edge of [ea,eb])edge[1]+=(Math.min(edge[1],p.support.y-2*k)-edge[1])*p.support.weight;
    }
    const fold=p.fold||0;
    if(fold>0) {
      const knee=mid(legFront[1],legBack[1]),back=add(waist,n,-F*28*k),front=add(waist,n,F*28*k);
      const standing=[back,front,F>0?ea:eb,add(mid(ea,eb),u,-4*k),F>0?eb:ea];
      const seated=[back,front,[knee[0]+F*20*k,knee[1]-15*k],[knee[0]+F*20*k,knee[1]+18*k],[hip[0]-F*28*k,hip[1]+18*k]];
      g.poly(standing.map((pt,i)=>mid(pt,seated[i],fold)).flat()).fill(bottomC).stroke({width:OUT,color:INK,join:'round'});
    } else g.moveTo(...add(waist, n, 28 * k)).lineTo(...ea).quadraticCurveTo(...add(mid(ea, eb), u, -9 * k), ...eb).lineTo(...add(waist, n, -28 * k)).closePath().fill(bottomC).stroke({ width: OUT, color: INK, join: 'round' });
  }
  // details
  if (lk.trim) { const t0 = hex(lk.trim), e = robe ? mid(legFront[2], legBack[2]) : add(hip, u, -len + 4 * k); g.moveTo(...add(e, n, HW + 6 * k)).lineTo(...add(e, n, -HW - 6 * k)).stroke({ width: 7 * k, color: t0 }); }
  if (lk.vest) {
    const v = hex(lk.vest);
    g.poly([...add(sh, n, TW - 1 * k), ...add(wmid, n, 22 * k), ...add(hip, n, HW - 2 * k), ...add(hip, n, 8 * k), ...add(wmid, n, 9 * k), ...add(sh, n, 7 * k)]).fill(v).stroke({ width: OUT * 0.7, color: INK, join: 'round' });
    g.poly([...add(sh, n, -TW + 1 * k), ...add(wmid, n, -22 * k), ...add(hip, n, -HW + 2 * k), ...add(hip, n, -8 * k), ...add(wmid, n, -9 * k), ...add(sh, n, -7 * k)]).fill(shade(v, 0.92)).stroke({ width: OUT * 0.7, color: INK, join: 'round' });
  }
  if (lk.apron) g.poly([...add(add(sh, u, -8 * k), n, 19 * k), ...add(add(sh, u, -8 * k), n, -19 * k), ...add(add(hip, u, -52 * k), n, -27 * k), ...add(add(hip, u, -52 * k), n, 27 * k)]).fill(hex(lk.apron)).stroke({ width: OUT * 0.8, color: INK, join: 'round' });
  if (lk.sash || lk.belt) {
    const c = hex(lk.sash || lk.belt), th = lk.sash ? 15 * k : 8 * k, wb = add(hip, u, 14 * k);
    g.moveTo(...add(wb, n, HW - 3 * k)).lineTo(...add(wb, n, -HW + 3 * k)).stroke({ width: th + OUT, color: INK, cap: 'round' });
    g.moveTo(...add(wb, n, HW - 3 * k)).lineTo(...add(wb, n, -HW + 3 * k)).stroke({ width: th, color: c, cap: 'round' });
    if (lk.sash) { const kn = add(wb, nr, -HW * 0.5); g.circle(kn[0], kn[1], 7 * k).fill(c).stroke({ width: OUT * 0.7, color: INK }); g.poly([...kn, ...add(add(kn, u, -34 * k), nr, 7 * k + sway * 0.4), ...add(add(kn, u, -30 * k), nr, -5 * k)]).fill(c).stroke({ width: OUT * 0.6, color: INK, join: 'round' }); }
  }
  if (lk.rags) for (let i = 0; i < 5; i++) { const e = add(add(hip, u, -len + 2 * k), n, -HW + i * HW * 0.5); g.poly([...e, ...add(add(e, u, -16 * k), n, 7 * k), ...add(e, n, HW * 0.5)]).fill(shirt).stroke({ width: OUT * 0.6, color: INK, join: 'round' }); }
  if (lk.pack) { const pk = add(add(sh, u, -34 * k), n, -F * TW * 1.0); g.ellipse(pk[0], pk[1], 20 * k, 30 * k).fill(hex(lk.pack)).stroke({ width: OUT * 0.8, color: INK }); }
  // V neck
  g.poly([...add(sh, n, 12 * k), ...add(sh, n, -12 * k), ...add(sh, u, -17 * k)]).fill(skin).stroke({ width: OUT * 0.7, color: INK, join: 'round' });

  foot(legBack); foot(legFront);

  // ---- neck, head
  g.moveTo(...add(sh, u, 4 * k)).lineTo(...mid(sh, hc, 0.85)).stroke({ width: 17 * k + OUT * 2, color: INK, cap: 'round' });
  g.moveTo(...add(sh, u, 4 * k)).lineTo(...mid(sh, hc, 0.85)).stroke({ width: 17 * k, color: skinD, cap: 'round' });
  const P = (deg, r = R) => [hc[0] + Math.cos(rad(deg)) * r, hc[1] + Math.sin(rad(deg)) * r];
  // behind the head: long hair, headcloth drape
  if (lk.headcloth) {
    const c = hex(lk.headcloth), d = (F > 0 ? -1 : 1);
    g.poly([hc[0] + d * R * 0.2, hc[1] - R * 1.0, hc[0] - R * 1.2, hc[1] - R * 0.1, hc[0] - R * 1.45, hc[1] + R * 1.5, hc[0] + R * 1.45, hc[1] + R * 1.5, hc[0] + R * 1.2, hc[1] - R * 0.1])
      .fill(c).stroke({ width: OUT * 0.9, color: INK, join: 'round' });
  }
  // ear and head
  g.circle(hc[0] - F * R * 0.93, hc[1] + R * 0.1, R * 0.2).fill(skinD).stroke({ width: OUT * 0.7, color: INK });
  g.circle(hc[0], hc[1], R).fill(skin).stroke({ width: OUT, color: INK });
  g.moveTo(...P(-62)).arc(hc[0], hc[1], R * 0.97, rad(-62), rad(62)).closePath().fill({ color: 0x7a3a20, alpha: 0.1 });       // cheek shade, away from the light
  // hair / cloth over the head
  if (style === 'long') {
    const Q = (x, y) => [hc[0] + F * x * R, hc[1] + y * R];
    // Parted fringe stays above the eyebrows; the long mass stays behind the shoulders.
    g.moveTo(...Q(-1.02, -0.04)).bezierCurveTo(...Q(-1.15, -1.12), ...Q(-0.15, -1.27), ...Q(0.30, -1.00))
      .quadraticCurveTo(...Q(-0.08, -0.48), ...Q(-0.72, -0.35)).lineTo(...Q(-0.86, 0.12)).closePath()
      .fill(hairC).stroke({ width: OUT * 0.75, color: INK, join: 'round' });
    g.moveTo(...Q(0.27, -1.00)).quadraticCurveTo(...Q(1.10, -1.07), ...Q(1.00, -0.12))
      .quadraticCurveTo(...Q(0.70, -0.28), ...Q(0.27, -1.00)).closePath().fill(hairC).stroke({ width: OUT * 0.7, color: INK });
    g.moveTo(...Q(-0.82, -0.65)).quadraticCurveTo(...Q(-0.52, -0.95), ...Q(-0.18, -0.96))
      .stroke({ width: 3 * k, color: shade(hairC, 1.40), alpha: 0.6, cap: 'round' });
  } else if (style !== 'bald') {
    const top = style === 'curly' ? 1.07 : 1.02;
    g.moveTo(...P(188, R * top)).arc(hc[0], hc[1], R * top, rad(188), rad(352)).quadraticCurveTo(hc[0] + F * R * 0.2, hc[1] - R * 0.2 - hd * R * 0.1, ...P(188, R * top)).closePath().fill(hairC).stroke({ width: OUT * 0.8, color: INK, join: 'round' });
    g.ellipse(hc[0] + F * R * 0.45, hc[1] - R * 0.74, R * 0.4, R * 0.2).fill(shade(hairC, 1.25));
    if (style === 'curly') for (let i = 0; i < 6; i++) { const q = P(196 + i * 28, R * 1.02); g.circle(q[0], q[1], R * 0.2).fill(hairC).stroke({ width: OUT * 0.5, color: INK }); }
  } else if (lk.fringe !== false && lk.hair) {
    g.moveTo(...P(150)).arc(hc[0], hc[1], R * 0.99, rad(150), rad(205)).stroke({ width: 7 * k, color: hairC, cap: 'round' });
    g.moveTo(...P(335)).arc(hc[0], hc[1], R * 0.99, rad(335), rad(30)).stroke({ width: 7 * k, color: hairC, cap: 'round' });
  }
  if (lk.headcloth) {
    const c = hex(lk.headcloth);
    g.moveTo(...P(195, R * 1.04)).arc(hc[0], hc[1], R * 1.04, rad(195), rad(345)).quadraticCurveTo(hc[0], hc[1] - R * 0.5, ...P(195, R * 1.04)).closePath().fill(c).stroke({ width: OUT * 0.9, color: INK, join: 'round' });
    g.moveTo(...P(200, R * 1.0)).quadraticCurveTo(hc[0], hc[1] - R * 1.05, ...P(340, R * 1.0)).stroke({ width: 8 * k, color: hex(lk.band || '#2b2622'), cap: 'round' });
  }
  paintFace(A, g, t, hc, R, F, k, p, hd, skin, lk.beard ? hex(lk.beard) : null);

  armFront && arm(armFront);
  A.hands = { front: armFront[2], back: armBack[2], head: hc, hip, facing: F, scale: k };
  A.at = at;
}

function paintFace(A, g, t, c, R, F, k, p, hd, skin, beardC) {
  const lk = A.look, turn = clamp(p.head, -0.6, 0.6), fx = c[0] + F * R * (0.3 + turn * 0.28), fy = c[1] + hd * R * 0.22 + R * 0.04;
  const e = A.emotion(t), expression=A.expression(t), gaze=A.gaze;
  const shut = A.blink(t);
  const ex = [fx - R * 0.34, fx + R * 0.3], ey = fy - R * 0.06;
  const OUT = 3 * k;
  // beard first (so the mouth sits on it)
  if (beardC) {
    g.moveTo(c[0] - R * 0.86, c[1] + R * 0.02).quadraticCurveTo(c[0] - R * 0.95, c[1] + R * 1.2, c[0] + F * R * 0.05, c[1] + R * 1.34).quadraticCurveTo(c[0] + R * 0.95, c[1] + R * 1.2, c[0] + R * 0.86, c[1] + R * 0.02)
      .quadraticCurveTo(c[0] + R * 0.5, c[1] + R * 0.5, c[0], c[1] + R * 0.5).quadraticCurveTo(c[0] - R * 0.5, c[1] + R * 0.5, c[0] - R * 0.86, c[1] + R * 0.02).closePath().fill(beardC).stroke({ width: OUT * 0.8, color: INK, join: 'round' });
  }
  for (const x of ex) {
    if (shut) g.moveTo(x - 6 * k, ey + 1 * k).quadraticCurveTo(x, ey + 5 * k, x + 6 * k, ey + 1 * k).stroke({ width: 2.8 * k, color: INK, cap: 'round' });
    else {
      const rx = (5.2+1.2*expression.surprise)*k, ry = (6.8+1.6*expression.surprise)*k;
      g.ellipse(x, ey, rx, ry).fill(0xffffff).stroke({ width: 1.5 * k, color: INK });
      const px = x + (gaze?gaze.x*2.4:F*2+turn*2)*k, py = ey + (gaze?gaze.y*2:1+(hd>.3?2:0))*k;
      g.circle(px, py, 3.3 * k).fill(0x2b2622); g.circle(px + 1.1 * k, py - 1.3 * k, 1.1 * k).fill(0xffffff);
    }
  }
  const brow = expression.brow;
  const by = ey - 12 * k - expression.surprise*5*k;
  ex.forEach((x, i) => { const a = brow[i] * F, d = (i ? -1 : 1) * 5.5 * k; g.moveTo(x - 7.5 * k, by + Math.sin(-a) * d).quadraticCurveTo(x, by - 2 * k, x + 7.5 * k, by + Math.sin(a) * d).stroke({ width: 3.2 * k, color: lk.beard ? hex(lk.hair || lk.beard) : 0x3a2a1e, cap: 'round' }); });
  g.moveTo(fx + F * 2 * k, ey + 8 * k).quadraticCurveTo(fx + F * 9 * k, ey + 17 * k, fx + F * 1 * k, ey + 19 * k).stroke({ width: 2.4 * k, color: 0x7a4a30, cap: 'round', alpha: 0.8 });   // nose
  const m = A.mouth(t), mx = fx - R * 0.02, my = fy + R * 0.46;
  const lumB = beardC ? (((beardC >> 16) & 255) * 0.3 + ((beardC >> 8) & 255) * 0.59 + (beardC & 255) * 0.11) : 0, mc = beardC && lumB < 130 ? 0xffe0cf : INK;
  if (m > 0.05) g.ellipse(mx, my, (6 + 2.4 * m) * k, (2.4 + 7 * m) * k).fill(0x6a2420).stroke({ width: 2.2 * k, color: INK });
  else if (expression.surprise>.05) g.ellipse(mx,my,(4+2*expression.surprise)*k,(1+7*expression.surprise)*k).fill(0x6a2420).stroke({width:2.2*k,color:INK});
  else {
    const edge=1+expression.sad*4-expression.smile*4,curve=3-expression.sad*6+expression.smile*6;
    g.moveTo(mx-9*k,my+(edge+expression.angry)*k).quadraticCurveTo(mx,my+curve*k,mx+9*k,my+(edge-expression.angry)*k)
      .stroke({width:3*k,color:mc,cap:'round'});
  }
  if (lk.moustache) g.moveTo(mx - 12 * k, my - 8 * k).quadraticCurveTo(mx, my - 15 * k, mx + 12 * k, my - 8 * k).stroke({ width: 5 * k, color: hex(lk.moustache === true ? '#efe9df' : lk.moustache), cap: 'round' });
  if (expression.tears>.1) g.ellipse(ex[0],ey+14*k,2.4*k,3.4*k).fill({color:0x7fb4e0,alpha:expression.tears});
  g.circle(fx - R * 0.5, fy + R * 0.24, 6 * k).fill({ color: 0xe88a7a, alpha: 0.32 });
}
