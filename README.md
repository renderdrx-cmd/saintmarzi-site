# saintmarzi-site

The one-page site of **saint marzi**, music producer and developer: name, one line, social links and the free tools. Everything is centred in one narrow column. Plain HTML and CSS, no build step, no fonts, no scripts, no tracking.

Live: https://saintmarzi.freebuff.site

## Files

- `public/index.html` – the page
- `public/style.css` – all the styles
- `public/saintmeter.webp` – the tool preview, 320×200 (16:10)
- `public/saintmeter-2x.webp` – the same picture at 640×400 for screens that need it
- `public/favicon.ico`, `public/icon.png` – the "s" icon
- `tools/` – scripts that draw the icon (not part of the site)
- `sites.json`, `deploy/worker.js` – what the host deploys (static files plus a small worker)

## Change the social links

Open `public/index.html` and edit the `<nav class="social">` block. Each network is one `<a>` with an inline SVG. To add Spotify, copy a link and swap in a Spotify path, then remove the comment above it:

```html
<a href="https://open.spotify.com/artist/..." target="_blank" rel="noopener" aria-label="saint marzi on spotify (opens in a new tab)">
  <svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true" focusable="false">
    <path d="..." fill="none" stroke="currentColor" stroke-width="1.6" />
  </svg>
</a>
```

Icons are inline on purpose: no icon font, no CDN request. A new icon takes `currentColor`, so hover works without extra CSS. The row spaces itself; the gap stays 24 px.

## Add or change a tool

Each tool is one `<li class="tool">` inside the `<ul>` of the `free tools` section:

```html
<li class="tool">
  <img class="shot" src="/name.webp" srcset="/name.webp 320w, /name-2x.webp 640w" sizes="320px" width="320" height="200" alt="what the picture shows" decoding="async">
  <p class="tool-name">name</p>
  <p class="tool-line">one short line about it</p>
  <a class="button" href="https://name.freebuff.site" target="_blank" rel="noopener" aria-label="open name (opens in a new tab)">open name</a>
</li>
```

Put the new `<li>` right after the saintmeter one. The 44 px gap between tools is already set.

For the picture: take a 16:10 screenshot, save it as WebP at 320×200 and at 640×400, and put both files in `public/`. Keep it light; the dark UI compresses well.

## Draw the icon again

```sh
python3 tools/make-icons.py
```

It reads `tools/s-outline.txt` (the lowercase s as a polygon) and writes the PNG and ICO files. No dependencies.

## Deploy

The site is hosted on Freebuff Sites (Cloudflare) at https://saintmarzi.freebuff.site. `sites.json` points at `public/` for the static files and at `deploy/worker.js`, which serves those files and adds `Cache-Control: no-transform`, so the edge does not inject its own analytics script. To publish a change: deploy the same manifest again and open the address.
