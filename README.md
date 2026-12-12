# saintmarzi-site

The one-page site of **saint marzi**, music producer and developer: name, one line, social icons and one link to his programs and plugins. Everything is centred in one narrow column, on one screen. Plain HTML and CSS, no build step, no fonts, no scripts, no tracking.

Live: https://saintmarzi.freebuff.site

## Files

- `public/index.html` – the page
- `public/style.css` – all the styles
- `public/favicon.ico`, `public/icon.png` – the "s" icon
- `tools/` – scripts that draw the icon (not part of the site)
- `sites.json`, `deploy/worker.js` – what the host deploys (static files plus a small worker)

## Change the social links

Open `public/index.html` and edit the `<nav class="social">` block. Each network is one `<a>` with an inline SVG, 26 px, grey, light on hover. To add Spotify, copy a link and swap in a Spotify path, then remove the comment above it:

```html
<a href="https://open.spotify.com/artist/..." target="_blank" rel="noopener" aria-label="saint marzi on spotify (opens in a new tab)">
  <svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" focusable="false">
    <path fill="currentColor" d="..." />
  </svg>
</a>
```

The x mark is the official X glyph as one filled path. Instagram and youtube are drawn as outlines in the same grey, so the row keeps an even weight. Icons take `currentColor`, so hover works without extra CSS.

## Change the programs and plugins link

The line under the icons is one paragraph:

```html
<p class="programs"><a href="https://saintmeter.freebuff.site">programs &amp; plugins →</a></p>
```

It opens in the same tab and uses the same grey as the rest of the page. Change the address, or the words, right there.

## Draw the icon again

```sh
python3 tools/make-icons.py
```

It reads `tools/s-outline.txt` (the lowercase s as a polygon) and writes the PNG and ICO files. No dependencies.

## Deploy

The site is hosted on Freebuff Sites (Cloudflare) at https://saintmarzi.freebuff.site. `sites.json` points at `public/` for the static files and at `deploy/worker.js`, which serves those files and adds `Cache-Control: no-transform`, so the edge does not inject its own analytics script. To publish a change: deploy the same manifest again and open the address.
