# dietrichsimpson.com

Personal site for Dietrich Simpson. It's plain HTML, CSS and JavaScript with no build step, hosted on Vercel.

## Pages

| URL | File |
| --- | --- |
| `/` | `index.html`: hero, brand logo strip, "What I help with", featured work with filters, "Hey, I'm Dietrich" story, contact |
| `/work` | `work.html`: all work, with Marketing / Web / Communications filters |
| `/work/<slug>` | `work/*.html`: full case studies |
| `/services` | `services.html`: three services and a 3-question quiz (`assets/js/quiz.js`) |
| `/contact` | `contact.html`: contact form and LinkedIn |

Motion lives in `assets/js/site.js` and `assets/css/site.css`. It uses gentle fade-ups on scroll, lifts cards on hover, and scrolls the logo strip. When a visitor has reduced motion turned on, all of it switches off. The logo strip then stays still on one line and can be swiped.

## Copy

All public copy comes from the doc "Website copy — dietrichsimpson.com". It follows that doc's rules: the site doesn't hint at a job search, and there's no public email or phone number. People reach Dietrich through the contact form or LinkedIn. Held items from the doc are left off the site on purpose: the media-planning card, the sixth work card, the optional church-wide attendance line, and education.

## Still needed

Search the folder for `NEEDS` to find every placeholder. They show up on the page as yellow highlights.

- **Headshot:** replace `assets/img/headshot.svg` (used in the hero and the story section).
- **Story:** the "Hey, I'm Dietrich" text. The copy doc doesn't include one.
- **Work images:** Year 15 social, the "What Happens When I Die" series, the Annual Report (once final), and a Genesis Hospital screenshot.
- **Results:** the Annual Report result (once final) and Genesis Hospital's scope and result. Those case studies don't show a Results section until these are in.
- **Logos:** ABC and Yext show as grey text names until official logo SVGs are added. NBC, iHeart, Ford and Bank of America use single-color marks from Simple Icons.
- **Contact form endpoint:** create a form on a service like Formspree and put its URL in `data-endpoint=""` on `#contact-form` in `contact.html`. Until then, the form asks visitors to reach out on LinkedIn.

Pages are plain HTML. Edit them directly. Work cards and case studies live in `index.html`, `work.html` and `work/*.html`. A card's `data-category` (`marketing`, `web` or `communications`) controls which filter shows it.

## Deploy on Vercel

1. In Vercel, choose **Add New → Project**, import this repo, and set **Root Directory** to `dietrichsimpson.com`.
2. Framework preset: **Other**. Leave the build command empty and set the output directory to `.` (the root). `vercel.json` turns on clean URLs (`/work` instead of `/work.html`).
3. Deploy, then check the `*.vercel.app` preview link.

## Domain (Wix DNS): do not change yet

The domain is registered on Wix. **No DNS has been changed.** When Dietrich gives the go-ahead:

1. In Vercel → Project → Settings → Domains, add `dietrichsimpson.com` and `www.dietrichsimpson.com`. Vercel will show the exact records to use.
2. In Wix → Domains → Manage DNS, add the records Vercel lists. These are usually an `A` record for `@` and a `CNAME` for `www`; use the exact values Vercel shows. Remove any conflicting `A`/`CNAME` records for those names.
3. Wait for Vercel to verify the domain and issue the SSL certificate.
