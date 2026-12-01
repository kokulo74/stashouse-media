# dietrichsimpson.com

A static portfolio site for Dietrich Simpson in a retro broadcast/VHS style (CRT hero, LIVE news crawl, a TV you flip channels on, VHS tapes for projects), built for Vercel with clean URLs. It has no framework and no build step on Vercel: the folder is the site.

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

The script rewrites every `.html` page and `sitemap.xml`. Tape colors, the LIVE crawl lines and the TV channels are at the bottom of `content.py`. Styles live in `assets/css/site.css` and behavior in `assets/js/site.js`. Neither is generated.

## Project images

All nine project screenshots are in `assets/img/` as `work-<name>.jpg` with a matching `.webp`. Pages serve the WebP and fall back to the JPG. The three projects the document gives a typographic cover (Year 15 social, "What Happens When I Die", Year 15 Annual Report) keep that cover.

To replace an image, overwrite both files with the same name and run `python3 _src/build.py`. If a project has no image file, the build falls back to a typographic cover made from its tag line.

## Making a TV channel play inside the TV

Only YouTube and Vimeo videos can play inside another website. The ABC 6 and FOX 28 pages and the Faith Life Now TV storefront can't be shown inside the TV, so those channels open in a new tab with a "Watch on ABC 6 ↗" button.

To make a channel play inside the TV:

1. Upload the clip to YouTube or Vimeo. Unlisted is fine; private is not. Make sure embedding is allowed: on Vimeo, Privacy → Embed → Anywhere; on YouTube, "Allow embedding" is on by default.
2. In `_src/content.py`, find that channel in `CHANNELS` and paste the link into `video=""`, e.g. `video="https://youtu.be/abc123"`.
3. Run `python3 _src/build.py`. The build converts the link to a player URL and stops with a message if the link isn't YouTube or Vimeo.

Without a video, a channel can show a still picture on the TV screen: set `still="<file in assets/img>"` and `still_alt="…"` for that channel. ABC 6, Provision 2026/2025 and FLN TV use stills now; FOX 28 has no picture from that segment, so it shows color bars.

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
