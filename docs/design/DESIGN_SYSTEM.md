# Design system

Tokens live in `src/atlas/tokens.css`. Component rules live in `src/atlas/atlas.css`. Both load after `src/style.css` on the Phase 1 pages. Lesson pages do not load them yet.

Contrast below was calculated from the sRGB relative luminance of the stated hex values. Body text is held at 4.5:1 or more. A force, a support, or a result is also named in words.

## Colour

| Role | Hex | On | Ratio |
| --- | --- | --- | --- |
| Porcelain ground | `#e6eef3` | | |
| Paper | `#f7fafc` | | |
| Ink | `#12202b` | porcelain | 14.12 |
| Soft text | `#3e5160` | porcelain | 7.01 |
| Indigo action | `#1e3a8a` | porcelain, as text | 8.82 |
| White on indigo | `#ffffff` | `#1e3a8a` | 10.36 |
| Cyan text | `#0f5f78` | porcelain | 6.11 |
| Coral text | `#9a3412` | porcelain | 6.22 |
| Teal text | `#0f5f56` | porcelain | 6.41 |
| Sand text | `#7a4a1e` | porcelain | 6.33 |
| Night ground | `#10161c` | | |
| Night ink | `#e7eef3` | night | 15.54 |
| Night soft | `#c5d2dc` | night | 11.81 |
| Load mark on night | `#fdba74` | night | 10.79 |
| Response mark on night | `#67e8f9` | night | 12.56 |
| Relation mark on night | `#93c5fd` | night | used with the word "moment" |

Indigo is the action and the mathematical link. Cyan is a response or a selected variable. Coral is a load. Teal is a reaction or a checked result. Sand is an assumption or a limit. On the night panel the brighter marks are strokes, and each stroke has a word beside it.

Focus on porcelain is a 2 px `#1e3a8a` outline. Focus on the night panel is a 2 px `#67e8f9` outline.

Borders are `#c5d2dc` on porcelain and `#2c3b48` on the night panel. The instrument uses a hairline frame and two corner ticks. It does not use a drop shadow as the only separator. The shadow under the instrument is `0 18px 40px rgba(16, 22, 28, 0.16)`.

## Type

Display is Palatino Linotype, then Palatino, Book Antiqua, and Georgia. Those faces are local. They are not downloaded.

Body is the vendored Geist file in `vendor/fonts/geist.woff2`, then system-ui.

Numbers on the beam are Consolas, then Cascadia Mono, then ui-monospace.

The beam equation uses Cambria, then Cambria Math, then Georgia.

Body size stays 1 rem at 1.5 line height. The homepage title uses `clamp(2.7rem, 1.1rem + 3.6vw, 4.75rem)`.

## Diagram convention

A pin is a triangle on a hatched ground. A roller is a triangle on a circle. A load arrow points in the direction of the load and is labelled. A reaction arrow points in the direction of the reaction and is labelled. Deflection is a dashed curve and is labelled as exaggerated. The moment plot has axes marked M and x.

The same Course 14 closed form feeds the picture and the numbers. Changing the load redraws both.

## Motion

The beam updates when the load changes. There is no looping decoration and no scroll hijacking. `prefers-reduced-motion: reduce` removes transitions on the hero and the figure. The static figure at 12000 N/m is already a complete picture. The slider, the step buttons, and Reset view are keyboard controls.

## Chart series

On the night panel the moment curve is `#93c5fd` and is titled "Sagging moment". One series is drawn. It is not a research chart.
