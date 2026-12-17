# Homepage design

The Academy homepage is `index.html`. Its look lives in `src/calm.css`, and only `body.calm` uses it. Other pages load `src/site.css` from `src/style.css` and use these same tokens for the header, footer, type, buttons, and cards. The homepage markup stays as it is.

## Tokens

Change colours, type, space, and corner radii at the top of `src/calm.css`, on `body.calm`.

| Token | Role |
|---|---|
| `--paper` | Page background, `#F6F1E7` |
| `--surface` | Path card |
| `--ink` | Headings and body, `#1C1917` |
| `--ink-2` | Secondary sentences |
| `--muted` | Notes and the footer |
| `--rule`, `--rule-2` | Hairlines |
| `--accent` | The one blue, `#0056D2`, for Start and the current step |
| `--accent-hover` | Button hover |
| `--accent-soft` | The highlighted path row |
| `--serif` | `"Source Serif Pro", "Source Serif 4", Georgia, serif` |
| `--sans` | `"IBM Plex Sans", "Segoe UI", system-ui, sans-serif` |
| `--mono` | `"IBM Plex Mono", Consolas, monospace` |
| `--text-display` and the other `--text-*` tokens | Type scale |
| `--space-1` through `--space-7` | Spacing |
| `--radius`, `--radius-card`, `--radius-row` | Corners |

Do not hard-code a new colour, type size, space, or radius in a rule. Add a token in that block, then use `var(...)`. The rules under the block already do this.

`theme-color` in `index.html` matches `--paper`. The icon stroke matches `--accent`. Those two cannot read a custom property, so change them when you change the tokens.

## The six steps

Edit the ordered list `ol.path` in `index.html`. Step 01 is the item with `class="is-start"`. The blue circle and the "Start here" line come from that class. Keep the six names in this order: physical understanding, mathematical formulation, computational implementation, engineering simulation, verification and validation, research and defence.

## What this page does not draw

The teaching beam is not on the homepage. It stays in the course lessons. A room address such as `#/push` on this page still opens `studio.html`.
