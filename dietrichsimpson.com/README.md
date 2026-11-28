# dietrichsimpson.com

Personal site for Dietrich Simpson. It's plain HTML, CSS and JavaScript with no build step, hosted on Vercel.

## Pages

| URL | File |
| --- | --- |
| `/` | `index.html`: hero, brand logo strip, "What I help with", featured work with filters, "Hey, I'm Dietrich" story, contact |
| `/work` | `work.html`: all work, with Marketing / Web / Communications filters |
| `/work/<slug>` | `work/*.html`: full case studies |
| `/services` | `services.html`: four services and a 3-question quiz (`assets/js/quiz.js`) |
| `/contact` | `contact.html`: contact form and LinkedIn |

Motion lives in `assets/js/site.js` and `assets/css/site.css`. It uses gentle fade-ups on scroll, lifts cards on hover, and scrolls the logo strip. When a visitor has reduced motion turned on, all of it switches off. The logo strip then stays still on one line and can be swiped.

## Still needed (`[NEEDS: …]` on the site)

Search the folder for `NEEDS` to find every placeholder. They show up on the page as yellow highlights.

- **Headshot:** replace `assets/img/headshot.svg` (used in the hero and the story section). For a photo, save it as `assets/img/headshot.jpg` and change the two `headshot.svg` references in `index.html`.
- **Hero:** the one-line intro.
- **Services:** a short description for each of the four services, on the home page, on the services page and in the quiz results (`assets/js/quiz.js`).
- **Featured work / case studies:** title, summary, images, client, role, year, services, overview, challenge, what you did, results. There are three placeholder case studies, one per category. To add or rename them, edit the cards in `index.html` and `work.html` and add a page under `work/`. A card's `data-category` (`marketing`, `web` or `communications`) controls which filter shows it.
- **Story:** the "Hey, I'm Dietrich" paragraphs.
- **Contact:** the invite text, your email address, and the page intros for Work, Services and Contact.
- **Logos:** ABC and Yext show as grey text names until official logo SVGs are added. NBC, iHeart, Ford and Bank of America use single-color marks from Simple Icons.
- **Contact form:** add your email to `data-email=""` on `#contact-form` in `contact.html`. The form then opens the visitor's email app with the message filled in. Until then it points visitors to LinkedIn.

## Deploy on Vercel

1. In Vercel, choose **Add New → Project**, import this repo, and set **Root Directory** to `dietrichsimpson.com`.
2. Framework preset: **Other**. Leave the build command empty and set the output directory to `.` (the root). `vercel.json` turns on clean URLs (`/work` instead of `/work.html`).
3. Deploy, then check the `*.vercel.app` preview link.

## Domain (Wix DNS): do not change yet

The domain is registered on Wix. **No DNS has been changed.** When Dietrich gives the go-ahead:

1. In Vercel → Project → Settings → Domains, add `dietrichsimpson.com` and `www.dietrichsimpson.com`. Vercel will show the exact records to use.
2. In Wix → Domains → Manage DNS, add the records Vercel lists. These are usually an `A` record for `@` and a `CNAME` for `www`; use the exact values Vercel shows. Remove any conflicting `A`/`CNAME` records for those names.
3. Wait for Vercel to verify the domain and issue the SSL certificate.
