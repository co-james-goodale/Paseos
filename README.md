# Paseos

Local events app for paseos.life. Starting with Williamson County and Nashville (Davidson), plus Chattanooga and Murfreesboro.

## What this is

A static website: one `index.html` plus JSON event data in `data/`. There's no build step, no server code and no database. Any static host can serve it as is.

```
index.html              the whole app (HTML, CSS, JS)
data/current.json       current events feed
data/ahead-*.json       upcoming events
data/davidson.json      Davidson County events
data/city-*.json        other city feeds
data/cities.json        city list
data/zips/00-99.json    zip code lookup data
```

## Go live (about 10 minutes)

1. Sign in to [Netlify](https://app.netlify.com) (or Cloudflare Pages / Vercel) with GitHub.
2. Choose "Import from Git" and pick this repo.
3. Leave the build command empty and set the publish directory to `/` (the repo root). Deploy.
4. In the host's domain settings, add `paseos.life` and follow its DNS instructions at the place where the domain was bought.

Every push to `main` redeploys automatically.

## Run locally

```
python3 -m http.server 8000
```

Then open http://localhost:8000. The app loads its data with `fetch`, so opening `index.html` directly from disk won't work.

## Notes

- Saved events, favorites and the chosen city live in the visitor's browser (localStorage).
- On claude.ai, the app could also sync favorites across devices. That sync is skipped on other hosts, and the app keeps working without it.
- The event data is a snapshot. Fresh events need the data files updated and pushed again.
