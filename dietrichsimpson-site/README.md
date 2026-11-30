# dietrichsimpson.com

A static portfolio site for Dietrich Simpson, built for Vercel with clean URLs. It has no framework and no build step on Vercel: the folder is the site.

## Deploy

1. In Vercel, import the repo and set **Root Directory** to `dietrichsimpson-site`.
2. Framework preset: **Other**. Leave the build command and output directory empty.
3. Add `dietrichsimpson.com` under Settings → Domains. Then point the domain's DNS away from Wix to Vercel: an A record for `@` to `76.76.21.21` and a CNAME for `www` to `cname.vercel-dns.com`, or use the values Vercel shows you.

`vercel.json` turns on `cleanUrls`, so `work.html` is served at `/work` and `work/rock-city-church.html` at `/work/rock-city-church`. `404.html` is used for unknown paths. `.vercelignore` keeps `_src/` and this README off the live site.

## Routes

| Page | File |
|---|---|
| `/` | `index.html` |
| `/work` | `work.html` (category filters and a preview drawer) |
| `/work/<slug>` | `work/<slug>.html` (12 case studies) |
| `/services` | `services.html` (offerings and the quiz) |
| `/contact` | `contact.html` |
| 404 | `404.html` |

The "Next" links at the bottom of each case study run 01 → 12 in Work page order, then 12 returns to 01. The build script checks that each project appears exactly once.

## Editing copy

All text comes from `dietrichsimpson-site-content-and-links.docx` and lives in `_src/content.py`. Edit it there, then regenerate the pages:

```sh
cd dietrichsimpson-site
python3 _src/build.py
```

The script rewrites every `.html` page, `sitemap.xml` and `assets/img/contours.svg`. Styles live in `assets/css/site.css` and behavior in `assets/js/site.js`. Neither is generated.

## Project images

The document lists a screenshot for nine projects, but those image files weren't included. Until they are added, each project shows a typographic cover built from its own tag line. To use the real images, put them in `assets/img/` with these names and run the build again. The build picks them up automatically and uses the alt text from the document.

```
work-driving-the-american-dream.jpg   work-provision-conference.jpg
work-rock-city-church.jpg             work-faith-life-now-tv.jpg
work-christmas-tv-toys-for-tots.jpg   work-faith-life-connect.jpg
work-stashouse-originals.jpg          work-genesis-healthcare.jpg
work-sixonefor-designs.jpg
```

A 16:10 ratio at about 1600 × 1000 works best.

## Wiring the contact form

The form is complete on the front end: validation, topic pills, `?topic=` preselection from the quiz, and the status messages from the document. It doesn't send anything yet. Submitting shows: "The form isn't connected yet. Please reach out on LinkedIn for now."

To connect it:

1. Create an endpoint with a form service such as Formspree, Basin or Getform, or with a Vercel serverless function.
2. In `_src/build.py`, find `contact_form()` (marked `EMAIL ENDPOINT`) and set `data-endpoint=""` to that URL.
3. Run `python3 _src/build.py`.

The form then sends a `POST` of `FormData` with these fields: `name`, `company`, `email`, `phone`, `details`, and one `topics` value per selected pill. It shows "Sending…", then "Thanks. Your message was sent." or the error message from the document. LinkedIn stays the visible contact link on every page.

## Still open (from the document's notes)

- The domain still points at Wix (see Deploy, step 3).
- The contact form backend (see above).
- Wireless Masters isn't on the site yet. It's waiting on a blurb.
