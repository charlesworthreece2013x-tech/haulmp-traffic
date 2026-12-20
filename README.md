# HaulMP Traffic

Live HaulMP traffic dashboard: drivers online now, servers, 24-hour to 30-day charts, busiest hours of the week, cities, companies and community totals. Fan-made, free, no sign-in.

**Live site:** https://charlesworthreece2013x-tech.github.io/haulmp-traffic/

## What is on the page

- **Right now:** drivers online, driving and parked, average speed, convoys, companies on the road, ping, registered drivers, busiest server, places used and the all-time record.
- **Servers:** Europe 1, Traffic 1 (shared AI traffic) and Events, with how full each server is.
- **Player traffic over time:** a line chart for 24 hours, 7 days or 30 days, by server. Hover or tap the graph for exact numbers. The peak, average and time of the peak sit under the chart.
- **Busiest hours of the week:** a heat map of average drivers online for every weekday and hour, in your local time.
- **Where the trucks are now:** busiest cities and countries right now, and the busiest cities of the week.
- **Companies:** the most active companies right now, and the company community in the last 30 days (company drivers, companies, km driven and the top 10 companies by km).
- **Updates, wallpapers and Christmas on HaulMP:** official update banners, wallpapers and a winter section.
- **Hauly:** a fan-made mascot assistant in the corner. It answers questions about HaulMP, reads links and looks at images.
- **Small extras:** Jingle Bells music played by the page, snow, Christmas lights and a dark theme.

## Data

Live numbers come from HaulMP's public stats feed at `stats.haulmp.com` (`/api/stats`, `/api/deep`, `/api/history?range=24h|7d|30d`). The page refreshes them every 15 seconds. If the feed cannot be reached, the page shows a saved snapshot and says so.

## Run it locally

The site is one static `index.html` file with the CSS and JavaScript inside it.

```bash
python3 -m http.server 3000
# then open http://localhost:3000/
```

## Social image

`social-preview.jpg` (1280 × 640, 236 KB) is the share card for the site and for this repository. The page uses it for link previews (Open Graph and Twitter/X tags). Rebuild it from `hero-2.webp` with `python3 tools/make-social-preview.py` (needs Pillow; the script downloads the free Barlow font).

To use it as the repository social preview on GitHub, open **Settings → Social preview → Edit → Upload an image** and pick `social-preview.jpg`. GitHub has no API for that setting.

## GitHub About box

The About box is a repository setting on GitHub. Copy these values:

- **Description:** `Live HaulMP traffic dashboard: drivers online now, servers, 24-hour to 30-day charts, busiest hours of the week, cities, companies and community totals. Fan-made, free, no sign-in.`
- **Website:** `https://charlesworthreece2013x-tech.github.io/haulmp-traffic/`
- **Topics:** `haulmp`, `ets2`, `euro-truck-simulator-2`, `multiplayer`, `live-stats`, `trucking`, `fan-site`, `static-site`, `github-pages`, `javascript`, `html`, `css`

## Releases

Releases are published by GitHub Actions. When `CHANGELOG.md` has a new top version and the change is pushed to `main`, [`.github/workflows/release.yml`](.github/workflows/release.yml) creates the matching `vX.Y.Z` tag and GitHub release with the notes from `CHANGELOG.md`.

## Disclaimer

This is a fan-made guide. It is not affiliated with or endorsed by HaulMP or SCS Software. Images and update banners belong to the HaulMP team. HaulMP is a free multiplayer mod for Euro Truck Simulator 2.
