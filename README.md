# saintmarzi-site

The one-page site of **saint marzi**, music producer and app developer, with a few quiet text pages beside it. Centred, one narrow column, dark by default and light when the browser asks for it, no build step, no fonts, no scripts, no tracking.

Live: https://saintmarzi.freebuff.site

## Files

- `public/index.html` – the home page
- `public/privacy.html`, `public/terms.html`, `public/accessibility.html` – the text pages, served at `/privacy`, `/terms` and `/accessibility`
- `public/404.html` – the page for a wrong address
- `public/style.css` – all the styles, shared by every page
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

The x mark, tiktok and soundcloud are the official glyphs as one filled path each (soundcloud from Simple Icons), in the same grey. Instagram and youtube are outlines. Icons take `currentColor`, so hover works without extra CSS. SoundCloud is 28 px wide because its glyph is wide and flat. The row is now x, instagram, youtube, tiktok, soundcloud; the spotify comment is still empty.

## Change the free plugins and programs link

```html
<p class="programs"><a href="https://saintmarzi-repos.freebuff.site">free plugins &amp; programs →</a></p>
```

It opens in the same tab.

## Change the footer

The footer is the same block of HTML on every page:

```html
<p class="footer-row">
  <span>© 2026 saint marzi</span>
  <span class="sep" aria-hidden="true">·</span>
  <a href="/privacy">privacy</a>
  <span class="sep" aria-hidden="true">·</span>
  <a href="/terms">terms</a>
  <span class="sep" aria-hidden="true">·</span>
  <a href="/accessibility">accessibility</a>
</p>
```

It is 10 px, #6f6f6f, one centred row, and wraps to two centred lines on a very narrow screen. It sits at the bottom of the window on every page: the content stays centred in the space above it.

## Colours

Every colour is a variable in `:root` in `public/style.css`. Dark is the default. A `@media (prefers-color-scheme: light)` block swaps the same variables when the browser or system asks for light. There is no switch and no script, and no stored choice.

| token | dark | light |
| --- | --- | --- |
| `--bg` | `#0e0e0e` | `#f4f4f2` |
| `--fg` | `#e9e9e9` | `#141414` |
| `--muted` | `#8a8a8a` | `#5f5f5f` |
| `--faint` | `#6f6f6f` | `#6f6f6f` |
| `--line` | `#2c2c2c` | `#dcdcda` |
| `--sep` | `#4a4a4a` | `#a6a6a6` |

Contrast against the background: text 15.9:1 dark, 16.7:1 light; secondary 5.6:1 dark, 5.8:1 light; footer 3.8:1 dark, 4.6:1 light (the footer is meant to be nearly invisible). The `<meta name="theme-color">` pair and `<meta name="color-scheme" content="dark light">` follow the same setting.

## The text pages

Each one is a copy of the same skeleton: a `← back` link, an `<h1>`, and a `.doc-text` block with the paragraphs. Add `.doc-page` to the `<body>` class to get the top-aligned layout with the footer at the bottom.

## Pretty addresses and the 404

`deploy/worker.js` serves `/privacy` from `privacy.html`, and sends `404.html` with a 404 status for any address that does not exist. It also sets `Cache-Control: no-transform`, so the edge does not inject its own analytics script.

## Draw the icon again

```sh
python3 tools/make-icons.py
```

It reads `tools/s-outline.txt` (the lowercase s as a polygon) and writes the PNG and ICO files. No dependencies.

## Deploy

The site is hosted on Freebuff Sites (Cloudflare) at https://saintmarzi.freebuff.site. `sites.json` points at `public/` for the static files and at `deploy/worker.js`. To publish a change: deploy the same manifest again and open the address.
