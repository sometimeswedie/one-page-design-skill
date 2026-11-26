# Asset library (v1)

A small kit so pages share one visual family instead of re-inventing marks. Everything here is original work under the skill's MIT licence; there are no third-party assets, so no attribution file is needed. `scripts/opd_draw.py --specimen` draws the whole kit on one stage; render it to check a change.

| Asset | Where it lives | Used in step | How |
|---|---|---|---|
| Icon family (42) | `assets/library/icons.svg` | 7 (and lane heads in 4) | `new_page.py --icons person,till` adds the symbols to `<defs>`; `Page.icon()` and `Page.node(icon=)` add them on their own |
| Components: node, callout + leader, lanes, table, legend | `scripts/opd_draw.py` (`Page`) | 4 to 6 | build the stage fragment in Python, then `new_page.py --fragment` |
| Connectors: `link`, `path`, `ortho`, `elbow` | `scripts/opd_draw.py` | 4 to 6 | `p.link(a, b)` derives ports from the two boxes |
| Connector and marker styles, hatch, callout, key outline | `assets/page-template.html` (CSS and `<defs>`) | every step | classes below |
| Layout recipes R1 to R9 | `assets/recipes/` | 3 and 4 | `new_page.py --recipe R1` |

## Icons
24-unit grid, 1.6 stroke, round caps and joins, no fills, `currentColor`. Size 6 to 10 mm at A3. An icon is a recognition aid for a repeated category (lane owner, document type, legend entry): always next to a text label, never alone and never as decoration. One family per page; if the brand has its own icon geometry, redraw rather than mix.

- People and places: `person` `people` `shop` `factory` `bank`
- Documents and money: `doc` `receipt` `ledger` `till` `card` `cash` `coins` `balance` `chart`
- Time and status: `clock` `calendar` `flag` `check` `cross` `alert` `loop` `lock` `target`
- Physical flow: `box` `truck` `cart` `utensils` `gear` `drop` `bolt` `pin`
- Information flow: `phone` `mail` `chat` `search` `eye` `pencil` `code` `database` `server` `cloud` `radial`

Use: `<use class="icon" href="#i-till" x="0" y="20" width="7" height="7"/>`. Colour comes from `.icon` (`--ink-2`), or the category colour inside a `.node` or `.callout`.

## Template classes
| Class | Meaning (one meaning per page) |
|---|---|
| `.th` | stage, column, lane and band heads: sentence case, about 13 pt. Never bold capitals at label size |
| `.t3.b`, `.tn`, `.mute` | bold tier-3 key, tabular figures, quiet note |
| `.node.c0` to `.c6` | category; `c0` is neutral |
| `.node.ev-proposed`, `.ev-open` | evidence status by outline |
| `.node.key` | the one thing the page exists to show (accent outline). One per view |
| `.node.callout` + `.cat` + `.badge` | callout without a card: category hairline, number, name, fact, key line |
| `.edge` | flow; add `.main` (primary path, by weight), `.dep` (dependency, thin), `.loop` (feedback or exception, dashed accent) |
| `.leader` | callout to part: horizontal run, one 45 degree kink, ends in a dot (`#dot`) |
| `.rule`, `.rule.strong` | hairlines for lanes, rows and tables |
| `.hatch` | a second channel over a fill (waiting, planned, out of scope) that survives grayscale |

## `opd_draw.Page` in one screen
```python
import sys; sys.path.insert(0, "<skill>/scripts"); from opd_draw import Page
p = Page()                                   # 392 x 215; portrait Page(269, 338)
p.head(70, 7, "Order", "middle")
tops = p.lanes(["Floor staff", "Till"], y0=12, h=34, icons=["person", "till"])
a = p.node(44, tops[0] + 8, 52, 18, "Take order", "table 12")
b = p.node(44, tops[1] + 8, 52, 18, "Open check", "items, prices", cls="c3", extra="key")
p.link(a, b); p.link(b, a, cls="loop", via="hv", label="what comes back")
c = p.callout(1, 0, 150, 100, "Part", "one fact", "key number", cls="c2"); p.leader(c, (180, 170))
p.table(250, 150, [40, 24], [["Food sales", "44,000"]], "lr", head=["Credit", "amount"])
p.legend([("swatch", "c1", "floor staff"), ("edge", "loop", "rework"), ("icon", "alert", "exception")])
# matrix marks the page defines itself (R8): ("use", "#mk-full", "fully covered")
print(p.svg())                               # python3 build.py > frag.svgfrag
```
It prints a warning when a label is wider than its node, a legend is wider than the stage, or a leader is steeper than 45 degrees. Keep the build script next to the page: a revision is then an edit and a re-run with `new_page.py --force`.
