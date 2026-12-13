# CoolBlock — urban heat island sandbox

Paint a city block, pick a city on a heatwave day, and see how hot it **feels** to a person walking there, hour by hour. Then let an optimizer find where trees, cool pavement, cool roofs or depaving cut heat stress the most per dollar.

Built for **STEM for Tomorrow 2026** (tracks: Environmental Science & Sustainability, Mathematics & Physics).

## Why

Extreme heat kills more people than any other weather hazard. Inside a city, two streets a few hundred metres apart can differ by 10 °C or more in how hot they feel. The difference comes from shade, materials and street geometry. City planners decide where to plant trees and what to resurface, but the tools that model this (ENVI-met, SOLWEIG) are expensive, slow, or need GIS expertise. CoolBlock runs in a browser tab and answers "what happens if we put trees *here*?" in under a second.

## Try it

- **Live demo:** https://raus1377.github.io/coolblock/
- **Demo video:** *(link added after upload)*
- **Run locally:** open `index.html` in any modern browser. There is no build step, nothing to install and no network access needed.

## Screenshots

![Feels-like map](gallery/05.jpg)
![Cool pavement trade-off](gallery/10.jpg)

More in [`gallery/`](gallery/).

## What it does

- **Paint** 9 materials on a 40 × 28 grid of 5 m cells: road, parking, sidewalk, grass, tree, water, building, cool-roof building and cool pavement. Building height is adjustable.
- **6 cities** on realistic heatwave days: New Delhi, Phoenix, Seville, Dubai, Lagos and Chicago. A climate-warming slider adds 0–4 °C.
- **Views:** materials with live shadows, surface temperature, pedestrian feels-like temperature, mean radiant temperature and sky view factor. A time slider and play button step through the 24-hour day.
- **Hover** any cell to see its surface temperature, sunlit %, near-ground air temperature, mean radiant temperature, feels-like temperature, UTCI stress band and daily exposure.
- **Results** compared against a baseline: heat-stress degree-hours, peak feels-like, % of area in extreme stress, night-time heat retention, and dollars spent per 1 % of heat stress removed.
- **Optimizer:** a greedy search that simulates a full day for every candidate change and keeps the one that gives the best exposure reduction per dollar, within your budget.

## The model

| Step | Method |
|---|---|
| Sun position | Declination, hour angle, elevation and azimuth from latitude and day of year |
| Irradiance | Meinel air-mass clear-sky model, `DNI = 1361·τ^(AM^0.678)`, plus a diffuse fraction |
| Shadows | A ray is marched toward the sun from every cell at every 15 min. Buildings are opaque; tree canopies pass 20 % |
| Sky view factor | Horizon angle in 16 directions, `SVF = 1 − mean(sin²β)` |
| Surface | Two-layer energy balance (thin skin + heat-storing ground) stepped every 150 s for 3 days. Covers shortwave, sky and wall longwave, emission, convection, evapotranspiration and ground storage |
| Near-ground air | Background diurnal air temperature plus 12 % of the excess of the smoothed surface temperature over the air |
| Pedestrian | Mean radiant temperature for a standing person (projection factor `f_p`, `a_k = 0.7`, `ε_p = 0.97`) and a simplified UTCI-style feels-like index |
| Metric | Degree-hours above 32 °C feels-like (UTCI "strong heat stress") per walkable cell |

### What it reproduces

- Shade is by far the most cost-effective daytime cooling. The optimizer picks trees almost every time.
- Cool pavement lowers surface temperature, but it reflects sunlight back onto people, so pedestrian comfort can get *worse*. This trade-off is documented in the research literature.
- Cool roofs barely change street-level comfort; they mainly help the building.
- Paved street canyons with a low sky view factor stay warmer than the air through the night, while grass cools below it.

### Limitations

This is a planning and teaching sketch, not CFD. Wind is uniform, walls are treated as being near air temperature, vegetation is assumed to be watered, and costs are rough per-cell planning figures.

## Tech

A single HTML file: vanilla JavaScript and Canvas 2D, with no libraries.

## Demo video source

`video/` holds the scripted presentation that made the demo video. `present.html` drives the real app inside an iframe, frame by frame. `tts.py` makes the narration from `scenes.json`, and `capture.py` renders 1080p frames with Playwright and encodes them with ffmpeg.

## License

MIT
