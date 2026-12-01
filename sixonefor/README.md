# sixonefor designs: scarlet & gray site

A clean scarlet & gray redesign of sixonefor.design: real site content, one big
intro (the 6-1-4 barcode builds and gets buckeye-leaf helmet stickers), varsity
sleeve stripes and a vintage gray-crewneck stats band.

## Files
| File | Goes to (in the live Vercel project) |
|---|---|
| `index.html` | replaces the homepage |
| `terms.html` | replaces the page served at `/terms` |
| `privacy.html` | replaces the page served at `/privacy` |
| `og.png` | replaces `/og.png` (the link preview image) |
| `css/buckeye.css` | new file at `/css/buckeye.css` |
| `js/buckeye.js` | new file at `/js/buckeye.js` |

Terms and Privacy wording is unchanged from the live site; only the page design
is new. If your project stores those pages under different file names (for
example `terms/index.html`), put the new files at those same paths.

It relies on these files that are **already** in the live project, unchanged:
- `/js/form.js` and `/api/request` (the free mock request form)
- `/fonts/dm-sans-400.woff2`, `-500`, `-700` (self-hosted body font)
- `/brand/horizontal-light.png`, `/brand/horizontal-dark.png`, `/brand/mark-light.png`
- `/favicon.ico`, `/icon-192.png`, `/icon-512.png`, `/apple-touch-icon.png`

`/css/site.css`, `/js/nav.js` and `/js/stats.js` are no longer used by any page.

## Extras
- **Phone call-to-action bar:** a "Request a free mock" button pinned to the
  bottom of the screen on phones. It appears after the first screen and hides
  over the form.
- **Thank-you moment:** after a successful request, a leaf sticker slaps on with
  "First sticker earned."
- **Privacy consistency:** body text uses your self-hosted DM Sans; only the
  headline font (Archivo) loads from Google Fonts, matching the Privacy page.

## Deploy
1. Copy the files above into the project that serves sixonefor.design.
2. Push (or `vercel --prod`). Vercel redeploys automatically.
3. Link previews are cached by Facebook and others. To refresh one, paste the
   URL into https://developers.facebook.com/tools/debug/ and click "Scrape Again".
