# sixonefor designs: scarlet & gray homepage

A clean scarlet & gray redesign of the sixonefor.design homepage: real site
content, one big intro (the 6-1-4 barcode builds and gets buckeye-leaf
helmet stickers), varsity sleeve stripes and a vintage gray-crewneck stats band. It's a drop-in
replacement for the homepage in the existing Vercel project.

## Files
| File | Goes to (in the live Vercel project) |
|---|---|
| `index.html` | replaces `/index.html` |
| `css/buckeye.css` | new file at `/css/buckeye.css` |
| `js/buckeye.js` | new file at `/js/buckeye.js` |

It relies on these files that are **already** in the live project, unchanged:
- `/js/form.js` and `/api/request` (the free mock request form)
- `/brand/horizontal-light.png`, `/brand/horizontal-dark.png`, `/brand/mark-light.png` (logos)
- `/favicon.ico`, `/icon-192.png`, `/icon-512.png`, `/apple-touch-icon.png`, `/og.png`
- `/terms`, `/privacy`

The old `/css/site.css`, `/js/nav.js` and `/js/stats.js` are no longer used by
the homepage. They can stay if `/terms` and `/privacy` use them.

## Deploy
1. Copy the three files above into the project that serves sixonefor.design.
2. Push (or `vercel --prod`). Vercel redeploys automatically.

## Content
All copy, prices, Stripe links, stats and sources match the current live site.
No work examples are shown, per the existing note that only approved client
work should appear.
