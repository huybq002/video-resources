// Original 3D coin-tower scene for the finance videos: two stacks of coins on a glossy floor, built from signed
// distance fields, lit by one soft key light, rendered on the CPU. One frame per call, binary PPM on stdout.
//   towers FRAME WIDTH HEIGHT [SAMPLES] > frame.ppm
// The coin counts come from `counts.txt` (one line per frame: left right tilt_degrees), written by render3d.py,
// so the numbers shown on screen and the towers always match the spec's `facts`.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <thread>
#include <vector>
using std::max; using std::min; using std::sqrt; using std::sin; using std::cos; using std::abs; using std::pow;
struct V { double x, y, z; };
static V operator+(V a, V b) { return {a.x + b.x, a.y + b.y, a.z + b.z}; }
static V operator-(V a, V b) { return {a.x - b.x, a.y - b.y, a.z - b.z}; }
static V operator*(V a, double s) { return {a.x * s, a.y * s, a.z * s}; }
static V operator*(V a, V b) { return {a.x * b.x, a.y * b.y, a.z * b.z}; }
static double dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static double len(V a) { return sqrt(dot(a, a)); }
static V unit(V a) { return a * (1. / len(a)); }
static V mixv(V a, V b, double t) { return a + (b - a) * t; }
static double sat(double x) { return std::clamp(x, 0., 1.); }
static double smooth(double a, double b, double x) { double t = sat((x - a) / (b - a)); return t * t * (3 - 2 * t); }

constexpr double R = .3, T = .065;            // coin radius and thickness
struct Tower { double x, count, tilt; V colour; };
static Tower tw[2];
static double fall[2];                        // fractional part of the count drives the falling top coin

// rounded cylinder from y0 to y1 around the vertical axis through (cx, cz)
static double cyl(V p, double cx, double cz, double y0, double y1, double r) {
    double dx = sqrt((p.x - cx) * (p.x - cx) + (p.z - cz) * (p.z - cz)) - r;
    double dy = max(y0 - p.y, p.y - y1);
    double rr = .004;
    double a = dx + rr, b = dy + rr;
    return min(max(a, b), 0.) + sqrt(max(a, 0.) * max(a, 0.) + max(b, 0.) * max(b, 0.)) - rr;
}
static V tiltp(V p, const Tower& t) {         // rotate the world about the tower base so a stack can lean
    double a = t.tilt * M_PI / 180, c = cos(a), s = sin(a);
    double x = p.x - t.x;
    return {t.x + x * c - p.y * s, x * s + p.y * c, p.z};
}
static double tower(V p, int i, int* mat) {
    const Tower& t = tw[i];
    V q = tiltp(p, t);
    int n = (int)std::floor(t.count);
    double d = 1e9;
    if (n > 0) d = cyl(q, t.x, 0, 0, n * T, R);
    double f = t.count - n;
    if (f > 1e-3) {                           // the next coin drops in and grows to full size
        double h = n * T + (1 - f) * (1 - f) * .7;
        double rr = R * smooth(0., .25, f);
        d = min(d, cyl(q, t.x, 0, h, h + T * smooth(0., .25, f), max(rr, .001)));
    }
    if (mat && d < 1e8) *mat = i;
    return d;
}
static double scene(V p, int* mat) {
    int m0 = -1, m1 = -1;
    double a = tower(p, 0, &m0), b = tower(p, 1, &m1);
    double fl = p.y;
    double d = min(a, min(b, fl));
    if (mat) *mat = d == fl ? 2 : (a < b ? 0 : 1);
    return d;
}
static V normal(V p) {
    const double e = .0015;
    return unit({scene({p.x + e, p.y, p.z}, nullptr) - scene({p.x - e, p.y, p.z}, nullptr),
                 scene({p.x, p.y + e, p.z}, nullptr) - scene({p.x, p.y - e, p.z}, nullptr),
                 scene({p.x, p.y, p.z + e}, nullptr) - scene({p.x, p.y, p.z - e}, nullptr)});
}
static V sky(V d) {                           // dark studio: navy gradient, a teal horizon glow and vertical soft boxes that stripe the metal
    double h = sat(d.y * .5 + .5);
    V c = mixv({.10, .17, .24}, {.008, .015, .04}, pow(h, .7));
    double u = std::atan2(d.x, d.z);
    for (double centre : {-1.15, -.35, .55, 1.45}) {
        double band = smooth(.16, .05, abs(u - centre)) * smooth(-.45, -.1, d.y) * smooth(.85, .5, d.y);
        c = c + V{1, .93, .82} * (band * (centre < 0 ? 2.6 : 1.8));
    }
    V key = unit({-.5, .75, .45});
    c = c + V{1, .93, .8} * (pow(max(dot(d, key), 0.), 120.) * 3.);
    return c;
}
static double softshadow(V p, V l) {
    double res = 1, t = .02;
    for (int i = 0; i < 40; i++) {
        double h = scene(p + l * t, nullptr);
        res = min(res, 10 * h / t);
        t += max(h, .01);
        if (res < .002 || t > 4) break;
    }
    return sat(res);
}
static double ao(V p, V n) {
    double o = 0, w = 1;
    for (int i = 1; i <= 5; i++) { double h = .03 * i; o += (h - scene(p + n * h, nullptr)) * w; w *= .6; }
    return sat(1 - 2.2 * o);
}
static double march(V o, V d, int* mat, double tmax = 12) {
    double t = .05;
    for (int i = 0; i < 110; i++) {
        double h = scene(o + d * t, mat);
        if (h < .0008 * t) return t;
        t += h;
        if (t > tmax) break;
    }
    return -1;
}
static V shade(V o, V d, int depth) {
    int mat = 0;
    double t = march(o, d, &mat);
    if (t < 0) return sky(d);
    V p = o + d * t, n = normal(p);
    V key = unit({-.5, .75, .45});
    double sh = softshadow(p + n * .004, key), occ = ao(p, n);
    V base, spec;
    double rough;
    if (mat == 2) {                           // floor: dark glossy slate with a faint grid so the camera move reads
        double g = smooth(.96, 1., abs(sin(p.x * 6.)) ) * .0 + (smooth(.985, 1., abs(sin(p.x * 5.))) + smooth(.985, 1., abs(sin(p.z * 5.)))) * .5;
        double fade = std::exp(-len({p.x, 0, p.z}) * .45);
        base = V{.035, .05, .08} + V{.06, .1, .15} * (g * fade);
        rough = .0;
    } else {
        V c = tw[mat].colour;
        double y = p.y; double seam = smooth(.0, .12, std::fmod(y / T, 1.));       // dark line between coins
        double ang = std::atan2(p.z - tw[mat].x * 0, p.x - tw[mat].x);
        double reed = .93 + .07 * sin(ang * 70.);                                 // reeded edge
        base = c * (.55 + .45 * seam) * reed;
        rough = 1.;
    }
    double dif = max(dot(n, key), 0.) * sh;
    V r = d - n * (2 * dot(d, n));
    V refl;
    if (mat == 2 && depth < 1) refl = shade(p + n * .003, r, depth + 1);
    else refl = sky(r);
    double fres = pow(1 - max(dot(n, d * -1), 0.), 4.);
    V col;
    if (mat == 2) col = base * (.3 + dif * .7) * occ + refl * (.16 + .5 * fres) * occ;
    else col = base * (.08 + dif * .45) * occ + refl * base * (1.25 * occ) + V{1, .95, .85} * (pow(max(dot(r, key), 0.), 60.) * sh * 1.2);
    (void)rough;
    return col;
}
int main(int argc, char** argv) {
    if (argc < 4) { std::fputs("usage: towers FRAME W H [SAMPLES]\n", stderr); return 1; }
    int frame = std::atoi(argv[1]), W = std::atoi(argv[2]), H = std::atoi(argv[3]);
    int spp = argc > 4 ? std::atoi(argv[4]) : 1;
    std::ifstream in("counts.txt");
    double l, r, tl, orbit; int idx = 0;
    double cam = 0;
    while (in >> l >> r >> tl >> orbit) { if (idx++ == frame) break; }
    tw[0] = {-.5, l, tl, {.95, .48, .30}};
    tw[1] = {.5, r, 0, {1., .78, .28}};
    cam = orbit;
    double a = cam * M_PI / 180;
    double dist = 5.9;
    V target{0, 1.02, 0};
    V eye = target + V{sin(a) * dist, .45, cos(a) * dist};
    V fw = unit(target - eye), rt = unit({-fw.z, 0, fw.x}), up = {0, 1, 0};
    V upv = unit({rt.y * fw.z - rt.z * fw.y, rt.z * fw.x - rt.x * fw.z, rt.x * fw.y - rt.y * fw.x});
    (void)up;
    double fov = std::tan(31. * M_PI / 180);
    std::vector<unsigned char> px((size_t)W * H * 3);
    int jobs = std::max(1u, std::thread::hardware_concurrency());
    std::vector<std::thread> th;
    for (int j = 0; j < jobs; j++) th.emplace_back([&, j] {
        for (int y = j; y < H; y += jobs) for (int x = 0; x < W; x++) {
            V acc{0, 0, 0};
            for (int k = 0; k < spp; k++) {
                double ox = spp > 1 ? (k % 2 + .5) / 2 : .5, oy = spp > 1 ? (k / 2 % 2 + .5) / 2 : .5;
                double u = (2 * (x + ox) - W) / H, v = 1 - 2 * (y + oy) / H;
                V d = unit(fw + rt * (u * fov) + upv * (v * fov));
                acc = acc + shade(eye, d, 0);
            }
            acc = acc * (1. / spp);
            double vig = 1 - .35 * (pow(abs((2. * x - W) / W), 2.) + pow(abs((2. * y - H) / H), 2.)) * .5;
            for (int c = 0; c < 3; c++) {
                double v2 = (&acc.x)[c] * vig;
                v2 = v2 / (1 + v2 * .55) * 1.35;                         // soft tone curve
                px[3 * ((size_t)y * W + x) + c] = (unsigned char)(255 * pow(sat(v2), 1 / 2.2));
            }
        }
    });
    for (auto& t : th) t.join();
    std::printf("P6\n%d %d\n255\n", W, H);
    std::fwrite(px.data(), 1, px.size(), stdout);
}
