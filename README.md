# saintmarzi-site

The one-page site of **saint marzi**, music producer and developer: name, one line, social links and the free tools. Plain HTML and CSS, no build step, no fonts, no scripts, no tracking.

Live: https://saintmarzi-qqf66q.freebuff.site

## Files

- `public/index.html` – the page
- `public/style.css` – all the styles
- `public/favicon.ico`, `public/icon.png` – the "s" icon
- `tools/` – scripts that draw the icon (not part of the site)
- `sites.json`, `deploy/worker.js` – what the host deploys (static files plus a one-line worker)

## Change the social links

Open `public/index.html` and edit the `<nav class="social">` block. Each network is one `<a>` with an inline SVG. To add Spotify, copy a link and swap in a Spotify path, then remove the comment above it:

```html
<a href="https://open.spotify.com/artist/..." target="_blank" rel="noopener" aria-label="saint marzi on spotify (opens in a new tab)">
  <svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true" focusable="false">
    <path d="..." fill="none" stroke="currentColor" stroke-width="1.6" />
  </svg>
</a>
```

Icons are inline on purpose: no icon font, no CDN request. A new icon takes `currentColor`, so hover works without extra CSS.

## Change the tools list

In the same file, the `<section class="tools">` holds a `<ul>`. Each tool is one `<li>`:

```html
<li>
  <a href="https://example.freebuff.site" target="_blank" rel="noopener" aria-label="example (opens in a new tab)">example</a>
  <p>one short line about it</p>
</li>
```

Add as many `<li>` as you like; the spacing between entries is already set.

## Draw the icon again

```sh
python3 tools/make-icons.py
```

It reads `tools/s-outline.txt` (the lowercase s as a polygon) and writes the PNG and ICO files. No dependencies.

## Deploy

The site is hosted on Freebuff Sites (Cloudflare) at a `freebuff.site` address. `sites.json` points at `public/` for the static files and at `deploy/worker.js`, which only serves those files. To publish a change: deploy the same manifest again and open the address.
