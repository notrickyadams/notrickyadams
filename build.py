"""Draws every SVG in assets/ and writes README.md. Run: python tools/profile/build.py"""
import base64, datetime, functools, html, io, json, pathlib, random, sys
from html import escape as esc
from fontTools import subset
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from content import *

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
OUT = ROOT / "assets"
W = 880
BG, GREEN, VIOLET, WHITE, TEXT, DIM, FAINT, LINE = "#050807", "#00f58a", "#9d8cff", "#f2fff9", "#c6d3cd", "#84958d", "#6d7f76", "#1c3a2d"
ICONS = json.loads((HERE / "icons.json").read_text())


@functools.lru_cache(None)
def font_b64(weight, chars):
    f = TTFont(HERE / f"fonts/jetbrains-mono-latin-{weight}-normal.woff2", recalcTimestamp=False)
    missing = [c for c in chars if ord(c) not in f.getBestCmap()]
    if missing:
        print("not in font:", missing, file=sys.stderr)
    s = subset.Subsetter(subset.Options(layout_features=[], hinting=False))
    s.populate(text=chars); s.subset(f)
    f.flavor = "woff2"; b = io.BytesIO(); f.save(b)
    return base64.b64encode(b.getvalue()).decode()


def outline(text, x, y, size):
    """Text in Syne ExtraBold as one path. Returns (path, width)."""
    f = TTFont(HERE / "fonts/syne-latin-800-normal.woff2")
    gs, cmap, k = f.getGlyphSet(), f.getBestCmap(), size / f["head"].unitsPerEm
    d, x0 = [], x
    for c in text:
        g = cmap[ord(c)]
        p = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        gs[g].draw(TransformPen(p, (k, 0, 0, -k, x, y))); d.append(p.getCommands())
        x += gs[g].width * k
    return "".join(d), x - x0


def t(x, y, s, fill=TEXT, size=15, bold=False, anchor="", extra=""):
    a = f' text-anchor="{anchor}"' if anchor else ""
    b = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}"{b}{a}{extra} xml:space="preserve">{esc(s, False)}</text>'


def prompt(y, cmd, note=""):
    n = f'<tspan fill="{FAINT}">  # {esc(note)}</tspan>' if note else ""
    return (f'<text x="48" y="{y}" fill="{DIM}" font-size="15" xml:space="preserve">'
            f'<tspan fill="{GREEN}">$</tspan> {esc(cmd)}{n}</text>')


def svg(name, h, body, title, w=W, sides="lr", css="", x0=0):
    """x0: where this tile sits in the page, so the grid lines up across tiles."""
    chars = "".join(sorted(set(html.unescape(body) + "$ ") - {"\n"}))
    faces = "".join(f"@font-face{{font-family:J;font-weight:{k};src:url(data:font/woff2;base64,{font_b64(k, chars)})}}" for k in (400, 700))
    grid = "".join(f"M{x} 0V{h}" for x in range(40 - x0 % 40, w, 40)) + "".join(f"M0 {y}H{w}" for y in range(40, h, 40))
    edge = (f"M1 0V{h}" if "l" in sides else "") + (f"M{w-1} 0V{h}" if "r" in sides else "")
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">'
           f"<style>{faces}text{{font-family:J,ui-monospace,Menlo,Consolas,monospace}}"
           "@keyframes blink{50%{opacity:0}}@keyframes pulse{50%{opacity:.3}}"
           ".bk{animation:blink 1.1s step-end infinite}.pl{animation:pulse 1.8s ease-in-out infinite}"
           f"{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
           f'<path fill="{BG}" d="M0 0H{w}V{h}H0z"/><path d="{grid}" stroke="{GREEN}" stroke-opacity=".045" fill="none"/>'
           f'{body}<path d="{edge}" stroke="{GREEN}" stroke-opacity=".55" stroke-width="2" fill="none"/></svg>')
    p = OUT / f"{name}.svg"; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(out, encoding="utf-8")


def head(title, note=""):
    d, w = outline(title, 48, 50, 25)
    n = t(832, 48, note, DIM, 13, anchor="end") if note else ""
    return (f'<path d="{d}" fill="{WHITE}"/>{n}<path d="M48 68H832" stroke="{LINE}"/>'
            f'<path d="M48 68H{48 + w:.0f}" stroke="{GREEN}" stroke-width="3"/>')


# ───────────────────────────── sections ─────────────────────────────
def header():
    b = [f'<path d="M0 0H880V38H0z" fill="{GREEN}" fill-opacity=".07"/><path d="M0 38H880" stroke="{GREEN}" stroke-opacity=".4"/>',
         t(48, 25, "pipeline: build-lojan   branch: main", GREEN, 13),
         t(832, 25, "build #2028 · running", DIM, 13, anchor="end"),
         f'<circle class="pl" cx="656" cy="20.5" r="4" fill="{GREEN}"/>', prompt(84, "whoami")]
    size = min(72, 72 * 784 / outline(" ".join(NAME), 0, 0, 72)[1])
    d1, _ = outline(" ".join(NAME), 46, 152, size)
    b.append(f'<defs><linearGradient id="s" gradientUnits="userSpaceOnUse" x1="0" x2="240" y1="0" y2="0"><stop stop-color="{WHITE}"/><stop offset=".5" stop-color="{GREEN}"/><stop offset="1" stop-color="{WHITE}"/>'
             '<animateTransform attributeName="gradientTransform" type="translate" values="-260;900;900" keyTimes="0;.35;1" dur="7s" repeatCount="indefinite"/></linearGradient></defs>')
    b.append(f'<path d="{d1}" fill="url(#s)"/>')
    for i, s in enumerate(INTRO):
        b.append(t(48, 204 + i * 27, ">", GREEN, 16, True) + t(68, 204 + i * 27, s, TEXT, 16))
    y, x0, step = 322, 104, 134.4
    b.append(f'<path d="M{x0} {y}H{x0 + 4*step}" stroke="{GREEN}" stroke-width="2"/>'
             f'<path class="fl" d="M{x0 + 4*step} {y}H{x0 + 5*step}" stroke="{GREEN}" stroke-width="2" stroke-dasharray="6 6"/>')
    for i, (n, note, done) in enumerate(PIPELINE):
        x = round(x0 + i * step, 1)
        b.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{GREEN}"/><path d="M{x-5:.1f} {y}l3.6 4.2l6.6-8.4" fill="none" stroke="{BG}" stroke-width="2.4"/>' if done else
                 f'<circle cx="{x}" cy="{y}" r="13" fill="{BG}" stroke="{VIOLET}" stroke-width="2"/><circle class="pl" cx="{x}" cy="{y}" r="6" fill="{VIOLET}"/>')
        b.append(t(x, y + 36, n, WHITE if done else VIOLET, 15, True, "middle") + t(x, y + 56, note, DIM, 12, anchor="middle"))
    b.append(f'<path d="M0 1H880" stroke="{GREEN}" stroke-opacity=".55" stroke-width="2"/>')
    svg("header", 410, "".join(b), "Lojan Farouk. " + ". ".join(INTRO) + ". Pipeline: " + ", ".join(f"{n} ({o})" for n, o, _ in PIPELINE),
        css="@keyframes fl{to{stroke-dashoffset:-24}}.fl{animation:fl 1s linear infinite}")


def links():
    svg("links", 122, head("links", "GET 200 OK") + prompt(108, "curl -sI lojan --all-endpoints"), "Links")
    for i, (f, label, handle, _, icon) in enumerate(LINKS):
        cx = 48 - i * 12  # tiles are 220 wide, cards sit every 208
        ic = (f'<g fill="{GREEN}"><circle cx="6.8" cy="12" r="6.8"/><ellipse cx="17.6" cy="12" rx="3.2" ry="6.4"/><ellipse cx="22.8" cy="12" rx="1.2" ry="5.7"/></g>' if icon == "medium" else
              f'<path fill="{GREEN}" d="{ICONS[icon]}"/>' if icon else f'<path d="M2 5h20v14H2zM2 6l10 7 10-7" fill="none" stroke="{GREEN}" stroke-width="2.2"/>')
        b = (f'<path d="M{cx+.5} 8.5h159v63h-159z" fill="{GREEN}" fill-opacity=".05" stroke="{GREEN}" stroke-opacity=".45"/>'
             f'<svg x="{cx+14}" y="19" width="18" height="18" viewBox="0 0 24 24">{ic}</svg>'
             + t(cx + 42, 33, label, WHITE, 15, True) + t(cx + 14, 58, handle, DIM, 12.5))
        svg(f"links/{f}", 92, b, f"{label}: {handle}", 220, "l" * (i == 0) + "r" * (i == 3), x0=i * 220)


def pods():
    b = [head("workloads", "namespace: lojan"), prompt(108, "kubectl get pods -n lojan")]
    b += [t(x, 146, s, DIM, 13) for x, s in zip((48, 306, 386, 510), ("NAME", "READY", "STATUS", "NOTES"))]
    for i, (n, r, s, note) in enumerate(PODS):
        y = 176 + i * 30; run = s == "Running"; c = GREEN if run else VIOLET; cls = ' class="pl"' if run else ""
        b.append(f'<path d="M48 {y-20}H832" stroke="{LINE}"/>' + t(48, y, n, WHITE, 15, True) + t(306, y, r) +
                 f'<circle{cls} cx="390" cy="{y-5}" r="4" fill="{c}"/>' + t(402, y, s, c) + t(510, y, note, TEXT, 14.5))
    svg("workloads", 330, "".join(b), "Workloads. " + ". ".join(f"{n}: {s}, {o}" for n, _, s, o in PODS))


def impact():
    b = [head("impact", "measured, not vibes"), prompt(108, "cat impact.log")]
    for i, (big, label, a, c) in enumerate(IMPACT):
        x = 48 + i * 200
        d, _ = outline(big, x - 2, 174, 36)
        b.append(f'<path d="M{x} 130h184" stroke="{GREEN}" stroke-width="2"/><path d="{d}" fill="{GREEN}"/>' +
                 t(x, 206, label, WHITE, 15, True) + t(x, 230, a, DIM, 13) + t(x, 249, c, DIM, 13))
    svg("impact", 280, "".join(b), "Impact. " + ". ".join(f"{a} {l}: {c}, {d}" for a, l, c, d in IMPACT))


def port():
    cal = [(datetime.date.fromisoformat(d), n) for d, n in json.loads((HERE / "data/calendar.json").read_text())]
    total, active = sum(n for _, n in cal), sum(n > 0 for _, n in cal)
    top_d, top = max(cal, key=lambda c: c[1])
    H, ox, oy, u, v = 590, 66, 456, (12.9, -4.3), (9.2, 5.4)
    P = lambda a, d, z=0: (ox + a*u[0] + d*v[0], oy + a*u[1] + d*v[1] - z)
    poly = lambda *p: "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "z"
    weeks = (len(cal) - 1) // 7 + 1
    zb = min(11, 170 / max(top, 1))
    b = [head("container port", "last 365 days"), prompt(108, "docker ps", "one container per contribution")]
    rnd = random.Random(7)
    for _ in range(90):  # water
        x, y, w, dl = rnd.uniform(130, 820), rnd.uniform(360, 575), rnd.uniform(12, 40), rnd.uniform(0, 5)
        if y > P(0, 8)[1] + (x - P(0, 8)[0]) * u[1] / u[0] + 48 and not (y > 550 and x > 640):
            b.append(f'<path class="wv" style="animation-delay:-{dl:.1f}s" d="M{x:.0f} {y:.0f}h{w:.0f}" stroke="{VIOLET}" stroke-opacity=".4"/>')
    a, c, e, f = P(-1, -1), P(weeks + 1, -1), P(weeks + 1, 8), P(-1, 8)
    dn = lambda p: (p[0], p[1] + 14)
    b.append(f'<path d="{poly(a, c, e, f)}" fill="#0c1512" stroke="{LINE}"/><path d="{poly(f, e, dn(e), dn(f))}" fill="#12241c"/><path d="{poly(a, f, dn(f), dn(a))}" fill="#0a120f"/>')
    slots = "".join(poly(P(i//7+.1, i%7+.12), P(i//7+.9, i%7+.12), P(i//7+.9, i%7+.88), P(i//7+.1, i%7+.88)) for i in range(len(cal)))
    b.append(f'<path d="{slots}" fill="#15261f"/>')
    for i in range(0, len(cal), 7):
        d = cal[i][0]
        if d.day <= 7:
            x, y = P(i // 7, 8); b.append(t(round(x + 2, 1), round(y + 32, 1), d.strftime("%b"), DIM, 12))
    pal = [("#00f58a", "#00b468", "#007a48"), ("#5dffb6", "#22c27c", "#12804f"), ("#9d8cff", "#6d5ad6", "#4a3a9e"),
           ("#e9fff5", "#a9c6b9", "#6f8a7e"), ("#00c777", "#008f55", "#005f39")]

    def box(w0, w1, d0, d1, z0, z1, c):
        A, B, C, D = (w0, d0), (w1, d0), (w1, d1), (w0, d1)
        return (f'<path d="{poly(P(*D, z0), P(*C, z0), P(*C, z1), P(*D, z1))}" fill="{c[1]}"/>'
                f'<path d="{poly(P(*A, z0), P(*D, z0), P(*D, z1), P(*A, z1))}" fill="{c[2]}"/>'
                f'<path d="{poly(P(*A, z1), P(*B, z1), P(*C, z1), P(*D, z1))}" fill="{c[0]}"/>')

    # the crane parks over the quietest stretch of the year
    wk = [sum(n for _, n in cal[i*7:i*7+7]) for i in range(weeks)]
    w0 = min(range(4, weeks - 12), key=lambda i: (sum(wk[max(0, i-3):i+6]), abs(i - 9)))
    zt, L = 146, []
    for w in (w0, w0 + 3):
        L += [(P(w, d), P(w, d, zt)) for d in (-.6, 7.6)]
        L += [(P(w, -.6, zt), P(w, 15, zt)), (P(w, 7.6, zt), P(w, 7.6, zt + 38)), (P(w, 7.6, zt + 38), P(w, 15, zt)),
              (P(w, 7.6, zt + 38), P(w, -.6, zt)), (P(w, -.6, 70), P(w, 7.6, 70))]
    L += [(P(w0, d, z), P(w0 + 3, d, z)) for d, z in ((-.6, zt), (7.6, zt), (15, zt), (7.6, zt + 38))]
    c1, c2 = P(w0 + 1.5, 2.5, zt), P(w0 + 1.5, 2.5, 92)
    crane = (f'<path d="{"".join(f"M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}" for p, q in L)}" fill="none" stroke="#6b9c87" stroke-width="2"/>'
             f'<g class="tr"><path d="M{c1[0]:.1f} {c1[1]:.1f}V{c2[1]:.1f}" stroke="{TEXT}"/>{box(w0+.6, w0+2.4, 2, 3, 78, 92, pal[2])}</g>')
    for w in range(weeks - 1, -1, -1):
        for d in range(7):
            i = w * 7 + d
            if i < len(cal) and cal[i][1]:
                r = random.Random(cal[i][0].toordinal())
                b += [box(w + .08, w + .92, d + .1, d + .9, k * zb, (k + 1) * zb - .8, r.choice(pal)) for k in range(cal[i][1])]
        if w == w0:
            b.append(crane)
    for k, (s, l) in enumerate(((total, "containers shipped"), (active, "active days"), (top, f"on the busiest day, {top_d:%b} {top_d.day}"))):
        b.append(t(48, 152 + 25*k, str(s), GREEN, 17, True) + t(58 + 11 * max(len(str(total)), 3), 152 + 25*k, l, TEXT, 14))
    b.append(t(832, 570, f"synced {cal[-1][0]}", FAINT, 12, anchor="end"))
    svg("port", H, "".join(b), f"Container port: one shipping container per GitHub contribution. {total} in the last year over {active} active days, busiest {top_d:%b} {top_d.day} with {top}.",
        css=f"@keyframes tr{{0%,12%{{transform:none}}45%,60%{{transform:translate({9*v[0]:.0f}px,{9*v[1]:.0f}px)}}95%,100%{{transform:none}}}}.tr{{animation:tr 9s ease-in-out infinite}}"
            "@keyframes wv{50%{transform:translateX(9px);opacity:.3}}.wv{animation:wv 5s ease-in-out infinite}")


def projects():
    svg("projects", 122, head("projects", f"{len(PROJECTS)} images") + prompt(108, "docker images --filter label=proud-of"), "Projects")
    for i, (f, name, tag, lines, tech, _) in enumerate(PROJECTS):
        left = i % 2 == 0; x = 48 if left else 8; w = 384
        d, _ = outline(name, x + 20, 50, 23)
        c = VIOLET if i % 4 in (1, 2) else GREEN
        b = (f'<path d="M{x+.5} 8.5h{w-1}v183h-{w-1}z" fill="{c}" fill-opacity=".045" stroke="{c}" stroke-opacity=".4"/><path d="M{x} 8h{w}" stroke="{c}" stroke-width="3"/>'
             f'<path d="{d}" fill="{WHITE}"/>' + t(x + 20, 74, tag, c, 12, True, extra=' letter-spacing="1"') +
             "".join(t(x + 20, 102 + k * 21, s, TEXT, 15) for k, s in enumerate(lines)) + t(x + 20, 175, tech, DIM, 13) +
             f'<path d="M{x+w-30} 36l10-10m-8 0h8v8" fill="none" stroke="{c}" stroke-width="2"/>')
        svg(f"projects/{f}", 208, b, f"{name}. {' '.join(lines)} {tech}", 440, "l" if left else "r", x0=0 if left else 440)


def stack():
    b = [head("stack", "all layers cached"), prompt(108, "docker history lojan:latest")]
    for i, (k, items) in enumerate(STACK):
        y = 128 + i * 42; x = 158
        b.append(t(48, y + 21, k, GREEN, 15, True))
        for s in items:
            w = len(s) * 9 + 26
            b.append(f'<path d="M{x+.5} {y+.5}h{w-1}v30h-{w-1}z" fill="{GREEN}" fill-opacity=".06" stroke="{LINE}"/>' + t(x + 13, y + 21, s, WHITE, 15)); x += w + 10
    svg("stack", 400, "".join(b), "Stack. " + ". ".join(f"{k}: {', '.join(v)}" for k, v in STACK))


def config():
    b = [head("config", "lint: passed"), t(48, 108, "Dockerfile", GREEN, 15, True), t(546, 108, "SLOs I hold myself to", GREEN, 15, True)]
    for i, (k, v) in enumerate(DOCKERFILE):
        y = 142 + i * 25
        b.append(t(48, y, str(i + 1), FAINT, 13) + f'<text x="72" y="{y}" font-size="15" fill="{TEXT}" xml:space="preserve"><tspan fill="{VIOLET}" font-weight="700">{k}</tspan>{" " if k else ""}{esc(v, False)}</text>')
    for i, (k, v) in enumerate(SLOS):
        y = 152 + i * 54
        b.append(t(546, y, v, WHITE, 20, True) + t(546, y + 21, k, DIM, 14))
    b.append(f'<path d="M514 96V350" stroke="{LINE}"/>')
    svg("config", 378, "".join(b), "Config. Dockerfile: " + " / ".join(f"{k} {v.strip()}".strip() for k, v in DOCKERFILE) + ". SLOs: " + ", ".join(f"{k}: {v}" for k, v in SLOS))


def writing(arts):
    svg("writing", 122, head("writing", "medium.com/@" + MEDIUM) + prompt(108, "tail -n 4 blog.log"), "Writing")
    for i, a in enumerate(arts):
        rows = [""]
        for w in a["title"].split():
            if len(rows[-1]) + len(w) + 1 > 62: rows.append("")
            rows[-1] = (rows[-1] + " " + w).strip()
        rows = rows[:2]
        b = (f'<path d="M48 .5H832" stroke="{LINE}"/>' + t(48, 32, a["date"], DIM, 14) + "".join(t(162, 32 + k * 22, r, WHITE, 16, True) for k, r in enumerate(rows)) +
             f'<path d="M818 32l10-10m-8 0h8v8" fill="none" stroke="{GREEN}" stroke-width="2"/>')
        svg(f"writing/post-{i+1}", 30 + 22 * len(rows), b, f"{a['title']} ({a['date']})")


def footer():
    b = (f'<path d="M48 .5H832" stroke="{LINE}"/>' + prompt(46, "git push origin main") + t(48, 74, "next release: Jun 2028. Until then, always in staging.", TEXT, 15) +
         t(48, 108, "$", GREEN) + f'<path class="bk" d="M66 95h9v16h-9z" fill="{GREEN}"/><path d="M0 139H880" stroke="{GREEN}" stroke-opacity=".55" stroke-width="2"/>')
    svg("footer", 140, b, "Next release: Jun 2028. Until then, always in staging.")


def readme(arts):
    alt = lambda f: (OUT / f"{f}.svg").read_text(encoding="utf-8").split('aria-label="')[1].split('"')[0]
    img = lambda f, w=100: f'<img src="./assets/{f}.svg" width="{w}%" align="top" alt="{alt(f)}">'
    a = lambda url, i: f'<a href="{esc(url)}">{i}</a>'
    L = ["<!-- Generated by tools/profile/build.py. Edit tools/profile/content.py, not this file. -->", '<p align="center">', img("header"), img("links"),
         "".join(a(l[3], img(f"links/{l[0]}", 25)) for l in LINKS), img("workloads"), img("impact"), img("port"), img("projects")]
    L += ["".join(a(f"https://github.com/{USER}/{p[5]}", img(f"projects/{p[0]}", 50)) for p in PROJECTS[i:i+2]) for i in range(0, len(PROJECTS), 2)]
    L += [img("stack"), img("config"), img("writing")] + [a(x["url"], img(f"writing/post-{i+1}")) for i, x in enumerate(arts)] + [img("footer"), "</p>", ""]
    (ROOT / "README.md").write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    arts = json.loads((HERE / "data/articles.json").read_text(encoding="utf-8"))[:4]
    header(); links(); pods(); impact(); port(); projects(); stack(); config(); writing(arts); footer(); readme(arts)
