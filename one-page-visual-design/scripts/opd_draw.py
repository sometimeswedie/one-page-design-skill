#!/usr/bin/env python3
"""Drawing helpers for one-page designs: build the stage fragment in Python instead of typing coordinates twice.

    import sys; sys.path.insert(0, "<skill>/scripts"); from opd_draw import Page
    p = Page()                                              # A3 landscape stage, 392 x 215 mm (portrait: Page(269, 338))
    tops = p.lanes(["Floor staff", "Till"], y0=14, h=36, icons=["person", "till"])
    a = p.node(40, tops[0] + 9, 52, 18, "Take order", "table 12")
    b = p.node(40, tops[1] + 9, 52, 18, "Open check", "items, prices", cls="c3")
    p.link(a, b)                                            # ports and route come from the two boxes
    p.link(b, a, cls="loop", label="what comes back")
    p.legend([("swatch", "c1", "floor staff"), ("edge", "loop", "rework")])
    print(p.svg())                                          # > frag.svgfrag, then: new_page.py page.html --fragment frag.svgfrag

Everything uses the template vocabulary (assets/page-template.html) and the icon family (assets/library/icons.svg); the icons
a page uses are added to its <defs> automatically. Components and when to use them: assets/library/INDEX.md.
Widths are checked against an estimate (mm per character); the lint in render.py stays the judge. Standard library only.
"""
import re, sys
from pathlib import Path
from xml.sax.saxutils import escape as esc

T2, T3, TH = 2.15, 1.65, 2.55        # mm per character at .t2, .t3, .th (A3 scale)
ICONS = Path(__file__).resolve().parent.parent / "assets" / "library" / "icons.svg"
sg = lambda a, b: (b > a) - (b < a)


def ortho(pts, r=2.5):
    """Orthogonal polyline with rounded corners through the corner list pts; the d attribute of a path.edge."""
    d = f"M{pts[0][0]:g} {pts[0][1]:g}"
    for i in range(1, len(pts) - 1):
        (ax, ay), (bx, by), (cx, cy) = pts[i - 1], pts[i], pts[i + 1]
        rr = min(r, (abs(bx - ax) + abs(by - ay)) / 2, (abs(cx - bx) + abs(cy - by)) / 2)
        d += f" L{bx - sg(ax, bx) * rr:g} {by - sg(ay, by) * rr:g} Q{bx:g} {by:g} {bx + sg(bx, cx) * rr:g} {by + sg(by, cy) * rr:g}"
    return d + f" L{pts[-1][0]:g} {pts[-1][1]:g}"


def elbow(x1, y1, x2, y2, xm=None, r=3):
    """Horizontal, vertical, horizontal connector; xm = x of the vertical run (default halfway)."""
    if abs(y1 - y2) < 0.01: return f"M{x1:g} {y1:g} H{x2:g}"
    xm = (x1 + x2) / 2 if xm is None else xm
    return ortho([(x1, y1), (xm, y1), (xm, y2), (x2, y2)], r)


class Box:
    def __init__(self, x, y, w, h): self.x, self.y, self.w, self.h = x, y, w, h
    cx = property(lambda s: s.x + s.w / 2); cy = property(lambda s: s.y + s.h / 2)
    L = property(lambda s: (s.x, s.cy)); R = property(lambda s: (s.x + s.w, s.cy))
    T = property(lambda s: (s.cx, s.y)); B = property(lambda s: (s.cx, s.y + s.h))


class Page:
    def __init__(self, w=392, h=215):
        self.w, self.h, self.o, self.used = w, h, [], []

    def add(self, markup): self.o.append(markup); return self

    def text(self, x, y, s, cls="t3", anchor="start", extra=""):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        return self.add(f'<text class="{cls}" x="{x:g}" y="{y:g}"{a}{extra}>{esc(str(s))}</text>')

    def head(self, x, y, s, anchor="start"): return self.text(x, y, s, "th", anchor)

    def rule(self, x1, y1, x2, y2, cls="rule"): return self.add(f'<line class="{cls}" x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}"/>')

    def icon(self, name, x, y, size=7, cls="icon"):
        """One icon from the family, size in mm (6 to 10 keeps the stroke near connector weight). Always pair it with a text label."""
        if name not in self.used: self.used.append(name)
        return self.add(f'<use class="{cls}" href="#i-{name}" x="{x:g}" y="{y:g}" width="{size:g}" height="{size:g}"/>')

    def node(self, x, y, w, h, label, sub="", cls="c1", extra="", id_="", icon=None):
        """Labelled box. extra: ev-proposed | ev-open | key. With icon the text is left-aligned after it."""
        need = max(len(label) * T2, len(sub) * T3) + (15 if icon else 6)
        if need > w: print(f"opd_draw: node {label!r} needs about {need:.0f} mm, has {w:g}", file=sys.stderr)
        tx, anchor = (w / 2, ' text-anchor="middle"') if not icon else (12.5, "")
        t = (f'<text class="t2" x="{tx:g}" y="{h / 2 - 0.8:g}"{anchor}>{esc(label)}</text><text class="t3" x="{tx:g}" y="{h / 2 + 3.8:g}"{anchor}>{esc(sub)}</text>'
             if sub else f'<text class="t2" x="{tx:g}" y="{h / 2 + 1.4:g}"{anchor}>{esc(label)}</text>')
        ic = ""
        if icon:
            if icon not in self.used: self.used.append(icon)
            ic = f'<use class="icon" href="#i-{icon}" x="3" y="{h / 2 - 3.5:g}" width="7" height="7"/>'
        self.add(f'<g class="node {cls}{" " + extra if extra else ""}" data-node{f" id={chr(34)}{id_}{chr(34)}" if id_ else ""} transform="translate({x:g} {y:g})"><rect width="{w:g}" height="{h:g}" rx="2.4"/>{ic}{t}</g>')
        return Box(x, y, w, h)

    def link(self, a, b, cls="", label="", via="auto", a_off=0, b_off=0, xm=None, label_dy=-1.6):
        """Connector from box a to box b. Ports are edge mid-points (shift with a_off / b_off, keep ports >= 5 mm apart).
        via: auto (straight when aligned, else H-V-H) | vh (leave a vertically, enter b from the side) | hv (the reverse)."""
        ox = max(a.x, b.x) < min(a.x + a.w, b.x + b.w); oy = max(a.y, b.y) < min(a.y + a.h, b.y + b.h)
        if via == "auto" and ox:
            x = (max(a.x, b.x) + min(a.x + a.w, b.x + b.w)) / 2 + a_off
            pts = [(x, a.y + a.h), (x, b.y)] if b.y > a.y else [(x, a.y), (x, b.y + b.h)]
        elif via == "auto" and oy:
            y = (max(a.y, b.y) + min(a.y + a.h, b.y + b.h)) / 2 + a_off
            pts = [(a.x + a.w, y), (b.x, y)] if b.x > a.x else [(a.x, y), (b.x + b.w, y)]
        elif via == "vh":
            p0 = (a.cx + a_off, a.y + a.h if b.cy > a.cy else a.y); p2 = (b.x if b.cx > a.cx else b.x + b.w, b.cy + b_off)
            pts = [p0, (p0[0], p2[1]), p2]
        elif via == "hv":
            p0 = (a.x + a.w if b.cx > a.cx else a.x, a.cy + a_off); p2 = (b.cx + b_off, b.y if b.cy > a.cy else b.y + b.h)
            pts = [p0, (p2[0], p0[1]), p2]
        else:
            p0 = (a.x + a.w if b.cx > a.cx else a.x, a.cy + a_off); p3 = (b.x if b.cx > a.cx else b.x + b.w, b.cy + b_off)
            m = (p0[0] + p3[0]) / 2 if xm is None else xm
            pts = [p0, (m, p0[1]), (m, p3[1]), p3]
        return self.path(pts, cls, label, label_dy)

    def path(self, pts, cls="", label="", label_dy=-1.6, free=False, label_dx=1.8):
        """Connector through explicit corner points (use when link() cannot find a clear gutter).
        The label goes above the longest horizontal segment; on a purely vertical route it goes beside the
        longest vertical segment, label_dx mm to the right (negative: to the left, right-aligned)."""
        self.add(f'<path class="edge{" " + cls if cls else ""}" data-edge{"-free" if free else ""} d="{ortho(pts)}"/>')
        if label:
            segs = [(abs(q[0] - p[0]), p, q) for p, q in zip(pts, pts[1:]) if abs(p[1] - q[1]) < 0.01]
            if segs:
                _, p, q = max(segs, key=lambda s: s[0])
                self.add(f'<text class="t3 halo" data-edge-label x="{(p[0] + q[0]) / 2:g}" y="{p[1] + label_dy:g}" text-anchor="middle">{esc(label)}</text>')
            else:   # vertical only: never on the line itself
                _, p, q = max(((abs(q[1] - p[1]), p, q) for p, q in zip(pts, pts[1:])), key=lambda s: s[0])
                anchor = "start" if label_dx >= 0 else "end"
                self.add(f'<text class="t3 halo" data-edge-label x="{p[0] + label_dx:g}" y="{(p[1] + q[1]) / 2 + 1:g}" text-anchor="{anchor}">{esc(label)}</text>')
        return self

    def lanes(self, labels, y0, h, gap=0, icons=None, x0=0, x1=None):
        """Lanes as hairlines with a head at the left (no filled slabs). Returns the y of each lane top."""
        x1 = self.w if x1 is None else x1; tops = []
        for i, lab in enumerate(labels):
            y = y0 + i * (h + gap); tops.append(y)
            self.rule(x0, y, x1, y)
            if icons and icons[i]: self.icon(icons[i], x0, y + 3.2, 6.4)
            lx = x0 + (8.6 if icons and icons[i] else 0)
            parts = lab.split("\n")
            for j, s in enumerate(parts): self.text(lx, y + 8 + j * 5, s, "t2")
        self.rule(x0, y0 + len(labels) * (h + gap) - gap, x1, y0 + len(labels) * (h + gap) - gap)
        return tops

    def callout(self, n, x, y, w, name, fact="", key="", cls="c1", icon=None):
        """Numbered callout: category hairline, badge, name, one fact, one key line. No card. Returns its Box for leader()."""
        h = 13 + (5.6 if fact else 0) + (5.6 if key else 0)
        need = max(len(name) * T2, len(fact) * T3, len(key) * T3 * 1.06) + 11
        if need > w: print(f"opd_draw: callout {name!r} needs about {need:.0f} mm, has {w:g}", file=sys.stderr)
        s = f'<g class="node callout {cls}" data-node transform="translate({x:g} {y:g})"><rect width="{w:g}" height="{h:g}"/><line class="cat" x1="0" y1="0" x2="{w:g}" y2="0"/>'
        if icon:
            if icon not in self.used: self.used.append(icon)
            s += f'<use class="icon" href="#i-{icon}" x="{w - 8:g}" y="3" width="7" height="7"/>'
        s += f'<circle class="badge" cx="4" cy="7.6" r="3.6"/><text class="t3 b" x="4" y="8.7" text-anchor="middle">{n}</text><text class="t2" x="10.5" y="9">{esc(name)}</text>'
        yy = 9
        if fact: yy += 5.6; s += f'<text class="t3" x="10.5" y="{yy:g}">{esc(fact)}</text>'
        if key: yy += 5.6; s += f'<text class="t3 b" x="10.5" y="{yy:g}">{esc(key)}</text>'
        self.add(s + "</g>")
        return Box(x, y, w, h)

    def leader(self, box, target, run=5):
        """Leader from a callout to a point on the hero: leaves at the badge height, one 45 degree kink, ends in a dot.
        All leaders on a page share this geometry. Order callouts by the y of their targets so leaders never cross."""
        tx, ty = target; right = tx > box.cx
        x1, y1 = (box.x + box.w if right else box.x), box.y + 7.6; s = 1 if right else -1
        dy = ty - y1; room = abs(tx - x1) - run - 1
        if abs(dy) < 0.3: d = f"M{x1:g} {y1:g} H{tx:g}"
        elif abs(dy) <= room: d = f"M{x1:g} {y1:g} h{s * run:g} l{s * abs(dy):g} {dy:g} H{tx:g}"
        else:
            print(f"opd_draw: leader to ({tx:g},{ty:g}) is steeper than 45 degrees; move the callout nearer its target's y", file=sys.stderr)
            d = f"M{x1:g} {y1:g} h{s * run:g} L{tx:g} {ty:g}"
        return self.add(f'<path class="leader" data-edge d="{d}"/>')

    def table(self, x, y, widths, rows, aligns=None, head=None, row_h=5.6, total=None):
        """Small table with hairlines (ledger entry, matrix key). aligns: one of l/r per column; numbers get tabular figures."""
        aligns = aligns or "l" * len(widths); xs = [x + sum(widths[:i]) for i in range(len(widths))]; W = sum(widths)
        def row(yy, cells, cls):
            for cx, cw, al, c in zip(xs, widths, aligns, cells):
                if c == "": continue
                self.text(cx + cw - 4 if al == "r" else cx, yy, c, cls + (" tn" if al == "r" else ""), "end" if al == "r" else "start")
        self.rule(x, y, x + W, y, "rule strong")
        if head: row(y + 4.6, head, "t3 b"); y += row_h + 0.6; self.rule(x, y, x + W, y)
        for i, r in enumerate(rows): row(y + 4.6 + i * row_h, r, "t3")
        y += len(rows) * row_h + 1.2
        if total: self.rule(x, y, x + W, y, "rule strong"); row(y + 4.8, total, "t3 b"); y += row_h + 1
        return Box(x, y - 1, W, 0)

    def legend(self, items, x=0, y=None, title="Legend"):
        """One-line legend of glyphs next to the diagram. items: (kind, arg, label) with kind in
        swatch (node class, e.g. "c2" or "c2 ev-proposed") | edge (edge class, "" for the main flow) | icon (name) |
        use (id of a symbol the page defines, centred on its origin like R8's "#mk-full", radius about 4 mm) | text."""
        y = self.h - 5 if y is None else y; s = f'<g class="legend" transform="translate({x:g} {y:g})">'; cx = 0
        if title: s += f'<text class="t3 b" x="0" y="0">{esc(title)}</text>'; cx = len(title) * T3 * 1.1 + 6
        for kind, arg, label in items:
            if kind == "swatch": s += f'<g class="node {arg}" transform="translate({cx:g} -4.1)"><rect width="9" height="5" rx="1"/></g>'; cx += 11.5
            elif kind == "edge": s += f'<path class="edge{" " + arg if arg else ""}" data-edge-free d="M{cx:g} -1.4 H{cx + 13:g}"/>'; cx += 15.5
            elif kind == "icon":
                if arg not in self.used: self.used.append(arg)
                s += f'<use class="icon" href="#i-{arg}" x="{cx:g}" y="-4.9" width="6" height="6"/>'; cx += 8
            elif kind == "use":
                ref = arg if arg.startswith("#") else "#" + arg
                s += f'<g transform="translate({cx + 2.6:g} -1.9) scale(.65)"><use href="{ref}"/></g>'; cx += 7.5
            s += f'<text class="t3" x="{cx:g}" y="0">{esc(label)}</text>'; cx += len(label) * T3 + 9
        if cx - 9 > self.w - x: print(f"opd_draw: legend is about {cx - 9:.0f} mm wide, stage has {self.w - x:g}; shorten it", file=sys.stderr)
        return self.add(s + "</g>")

    def svg(self):
        defs = ""
        if self.used:
            lib = {n: s for s, n in re.findall(r'(<symbol id="i-([a-z0-9-]+)".*?</symbol>)', ICONS.read_text(encoding="utf-8"), flags=re.S)}
            bad = [n for n in self.used if n not in lib]
            if bad: sys.exit(f"opd_draw: unknown icon(s) {', '.join(bad)}; available: {', '.join(sorted(lib))}")
            defs = "<defs>" + "".join(lib[n] for n in self.used) + "</defs>\n"
        return defs + "\n".join(self.o)


def specimen():
    """The library on one stage: every icon, connector style, node state and component. Render it to check the family."""
    p = Page(); names = re.findall(r'<symbol id="i-([a-z0-9-]+)"', ICONS.read_text(encoding="utf-8"))
    p.head(0, 6, f"Icons ({len(names)}), one family: 24 grid, 1.6 stroke, no fills")
    for i, n in enumerate(names):
        x, y = (i % 14) * 28, 12 + (i // 14) * 17
        p.icon(n, x + 2, y, 8); p.text(x + 6, y + 13, n, "t3", "middle")
    p.head(0, 72, "Nodes: category, evidence, emphasis")
    a = p.node(0, 77, 46, 18, "Decided", "solid outline"); b = p.node(62, 77, 46, 18, "Proposed", "dashed outline", "c2", "ev-proposed")
    c = p.node(124, 77, 46, 18, "Open", "dotted, no fill", "c3", "ev-open"); k = p.node(0, 111, 46, 18, "Key item", "one accent", "c4", "key")
    n0 = p.node(62, 111, 46, 18, "Neutral", "no category", "c0"); ni = p.node(124, 111, 46, 18, "With icon", "owner or type", "c5", icon="person")
    p.link(a, b, label="verb"); p.link(b, c, cls="dep"); p.link(a, k); p.link(k, n0, cls="main"); p.link(ni, c, cls="loop")
    p.head(196, 72, "Callout and leader")
    p.add('<rect data-anchor x="318" y="76" width="74" height="54" rx="2" fill="var(--panel)" stroke="var(--line)" stroke-width=".3"/>')
    p.add('<rect class="hatch" x="356" y="76" width="36" height="54"/>'); p.text(374, 127, "hatch = second channel", "t3 halo", "middle")
    c1 = p.callout(1, 196, 77, 96, "Part name", "one fact about the part", "the number that matters", "c1")
    c2 = p.callout(2, 196, 106, 96, "Second part", "ordered by target height", "", "c2", icon="gear")
    p.leader(c1, (332, 92)); p.leader(c2, (340, 118))
    p.head(0, 142, "Table with hairlines"); p.head(196, 142, "Lanes as hairlines")
    p.table(0, 146, [50, 22, 50, 22], [["Dr Cash on hand", "13,200", "Cr Food sales", "44,000"], ["Dr Card receivable", "35,200", "Cr VAT payable", "4,400"]],
            "lrlr", head=["Debit", "", "Credit", ""], total=["Total", "48,400", "", "48,400"])
    tops = p.lanes(["Floor staff", "Till"], 146, 22, icons=["person", "till"], x0=196)
    n1 = p.node(246, tops[0] + 3, 40, 16, "Take order"); n2 = p.node(246, tops[1] + 3, 40, 16, "Open check", cls="c3"); n3 = p.node(330, tops[0] + 3, 40, 16, "Take payment")
    p.link(n1, n2); p.link(n2, n3)
    p.legend([("swatch", "c1", "category"), ("swatch", "c2 ev-proposed", "proposed"), ("edge", "", "flow"), ("edge", "main", "primary path"), ("edge", "dep", "dependency"),
              ("edge", "loop", "rework"), ("icon", "alert", "exception")])
    return p.svg()


if __name__ == "__main__":
    if "--specimen" in sys.argv: print(specimen())
    else: sys.exit(__doc__)
