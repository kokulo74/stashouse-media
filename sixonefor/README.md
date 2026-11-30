# Six One For Design — website

Static site (no build step): `index.html`, `styles.css`, `script.js`, `favicon.svg`.

## Deploy to Vercel
1. Vercel → Add New → Project → import this repo.
2. Set **Root Directory** to `sixonefor`.
3. Framework preset: **Other**. Leave build command and output directory empty.
4. Deploy, then add `sixonefor.design` under Settings → Domains.

Or drag the `sixonefor` folder into https://vercel.com/new.

## Things to swap in
- Project names on the ticket cards (`#tickets`) are samples.
- Stats on the scoreboard (`data-count` attributes).
- Contact email: `hello@sixonefor.design` (in `index.html` and `script.js`).
