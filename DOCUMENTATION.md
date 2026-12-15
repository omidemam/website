# omidemam.com — Documentation

This guide explains how the website works, how to edit it, how it is published, and how to fix common problems. You don't need any web-development experience to follow it.

## Contents

1. [How the site works](#1-how-the-site-works)
2. [Tools you need](#2-tools-you-need)
3. [Preview the site on your computer](#3-preview-the-site-on-your-computer)
4. [Publish changes](#4-publish-changes)
5. [Common edits (copy-paste templates)](#5-common-edits-copy-paste-templates)
6. [Images](#6-images)
7. [Changing the look](#7-changing-the-look)
8. [Hosting and domain setup](#8-hosting-and-domain-setup)
9. [Troubleshooting](#9-troubleshooting)
10. [Going back to Google Sites (emergency rollback)](#10-going-back-to-google-sites-emergency-rollback)
11. [Checklist before publishing](#11-checklist-before-publishing)

---

## 1. How the site works

- Each page is one HTML file. The home page is `index.html`, and every other page is an `index.html` inside its own folder (`cv/index.html`, `gallery/index.html` and so on). That gives clean addresses like `omidemam.com/cv/`.
- **Shared parts are copied on every page.** The header menu, the footer, and the social icons appear in each HTML file. To change one of them (say, a new LinkedIn URL), change it in **every** HTML file. Searching all files in VS Code (`Ctrl+Shift+F`) makes this quick.
- **Styling** for the whole site is in `assets/css/style.css`.
- **Behavior** is in `assets/js/main.js`. It's only two small features: the phone menu button and the photo viewer that opens when you click an image.
- **Fonts** (Inter and Source Serif 4) are stored in the site itself, in `assets/fonts/` (free fonts under the SIL Open Font License; license files included). No external font service is used.
- **Hosting:** GitHub Pages publishes the `main` branch of `github.com/omidemam/website`. The `CNAME` file tells it to serve the site on `www.omidemam.com`.

---

## 2. Tools you need

| Tool | Why | Get it |
|---|---|---|
| Git | Upload changes to GitHub | https://git-scm.com |
| A text editor | Edit HTML/CSS | VS Code (recommended): https://code.visualstudio.com |
| Python (any 3.x) | Preview the site locally (optional) | You already have it via Anaconda |

---

## 3. Preview the site on your computer

1. Open a terminal in your local copy of this repository.
2. Run `python -m http.server 8000`.
3. Open http://localhost:8000.
4. Press `Ctrl+C` in the terminal to stop.

To check the phone layout, press `F12` in Chrome or Edge, then click the phone/tablet icon (or press `Ctrl+Shift+M`) and pick a device.

---

## 4. Publish changes

```
git add .
git commit -m "Short description of the change"
git push
```

- The live site updates within **1–2 minutes**. You can watch the progress in the repository's **Actions** tab on GitHub.
- If you still see the old version, hard-refresh with `Ctrl+F5` or open the site in a private window. Browsers cache pages.
- **Without the terminal:** on github.com, open the repo, go to the file, click the pencil icon to edit, then click **Commit changes**. To upload images, use **Add file → Upload files** inside the `images/` folder.

---

## 5. Common edits (copy-paste templates)

### 5.1 Update the CV

Replace `cv/Omid_E_CV.pdf` with your new PDF, **keeping exactly the same file name**.

Phones can't show a PDF inside a page, so on phones the CV page shows a picture of the CV's first page (`images/cv-preview.jpg`) with an "Open full CV" button. Refresh that picture after replacing the PDF by running this in the website folder (first time only: `pip install pymupdf pillow`):

```
python tools/cv-preview/make_cv_preview.py
```

Then publish.

### 5.2 Add a publication

Open `projects-and-publications/index.html`, find the first `<article class="pub">`, and paste this block **above** it so the newest paper comes first:

```html
<article class="pub">
  <div class="pub-thumb"><img src="/images/thumbs/pub-NAME.jpg" data-full="/images/pub-NAME.jpg" alt="Graphical abstract: PAPER TITLE" loading="lazy" data-caption="PAPER TITLE"></div>
  <div>
    <h3><a href="https://doi.org/DOI" target="_blank" rel="noopener">PAPER TITLE</a></h3>
    <p class="authors">Co-author A, <strong>Omid Emamjomehzadeh</strong>, Co-author B</p>
    <p class="venue"><em>Journal Name</em>, VOLUME, PAGES (YEAR)</p>
    <div class="links">
      <a href="https://doi.org/DOI" target="_blank" rel="noopener">Paper</a>
      <a href="https://github.com/omidemam/REPO" target="_blank" rel="noopener">Code</a>
    </div>
    <details><summary>Abstract</summary><div class="abstract">
      <p>Abstract text goes here.</p>
      <p class="kw"><strong>Keywords:</strong> keyword 1; keyword 2</p>
    </div></details>
  </div>
</article>
```

- Replace everything in CAPITALS.
- Delete any link button you don't need (Code, Preprint, and so on), or add more by copying an `<a ...>...</a>` line.
- Put the figure in `images/` and a smaller copy in `images/thumbs/` (see [Images](#6-images)). If you have no figure, delete the whole `<div class="pub-thumb">...</div>` line.
- **Home page:** the home page shows the two newest papers under "Selected publications". To change them, copy the same block into `index.html` under that heading, **without** the `<details>...</details>` abstract part.

### 5.3 Add a project

In `projects-and-publications/index.html`, under the "Projects" heading, copy this inside `<div class="grid-3">`:

```html
<article class="project"><div class="thumb"><img src="/images/thumbs/proj-NAME.jpg" data-full="/images/proj-NAME.jpg" alt="PROJECT TITLE" loading="lazy" data-caption="PROJECT TITLE"></div>
  <div class="body">
    <div class="eyebrow">Method 1 · Method 2 · Tool</div>
    <h3>PROJECT TITLE</h3>
    <p class="summary">One sentence (about 20 words) describing the project.</p>
    <details class="more"><summary>Read more</summary><div class="more-body">
      <p>Longer description.</p>
      <ul><li>Key point 1</li><li>Key point 2</li></ul>
    </div></details>
    <div class="links"><a href="https://github.com/omidemam/REPO" target="_blank" rel="noopener">Code</a></div>
  </div>
</article>
```

Keep the summary short so all cards line up; longer text goes under "Read more". Every card should have a picture. If a project has no figure, use a simple drawing like `images/proj-nyc-aqi.svg` (the air-quality card), with `class="thumb art"`, `alt=""` and no `data-full`.

### 5.4 Add gallery photos

The gallery is grouped by event, **newest at the top**. An event with two or more photos gets its own heading. Two neighboring events that have only one photo each share a row, with the event name under each photo, so no row is half empty.

**Add a photo to an existing event:** inside that event's `<div class="gallery n2">` (the number is how many photos it has; update it, using `n3` for three or more), add:

```html
<figure><div class="ph"><img src="/images/thumbs/gallery-NAME.jpg" data-full="/images/gallery-NAME.jpg" alt="SHORT DESCRIPTION" loading="lazy" data-caption="EVENT TITLE — PLACE · DATE"></div></figure>
```

**Add a new event with several photos:** paste this block at the top of the list (right after `<div class="container" style="padding-top:32px">`):

```html
<section class="event"><div class="event-head"><h2>EVENT TITLE</h2><span class="meta">PLACE &middot; MONTH YEAR</span></div><div class="gallery n2">
  <figure>...one line per photo, as above...</figure>
</div></section>
```

**Add a new event with one photo:** paste this at the top; it makes a row of one or two captioned photos (put a second single-photo event in the same row if you have one):

```html
<section class="event"><div class="gallery singles n2">
  <figure><div class="ph"><img src="/images/thumbs/gallery-NAME.jpg" data-full="/images/gallery-NAME.jpg" alt="SHORT DESCRIPTION" loading="lazy" data-caption="EVENT TITLE — PLACE · DATE"></div><figcaption><strong>EVENT TITLE</strong>PLACE &middot; DATE</figcaption></figure>
</div></section>
```

### 5.5 Add a news item (Home page, "In the news")

In `index.html`, inside `<ul class="press">`, add this at the top:

```html
<li><div class="src">SOURCE &middot; MONTH YEAR</div><a href="https://LINK" target="_blank" rel="noopener">Headline or short description</a></li>
```

### 5.6 Edit the bio or research interests

Both are in `index.html`:

- **Bio:** the `<div class="bio">` block. Each `<p>...</p>` is one paragraph.
- **Research interests:** the `<p class="interests">` line. Items are separated by `<span aria-hidden="true">&middot;</span>`.

### 5.7 Change a social link or the email

The icons appear in the home page hero **and** in the footer of every page. Use VS Code's search across files (`Ctrl+Shift+F`) to find the old URL and replace it everywhere.

| Profile | Current link |
|---|---|
| Google Scholar | `https://scholar.google.com/citations?user=_l0-jQQAAAAJ&hl=en` |
| ResearchGate | `https://www.researchgate.net/profile/Omid-Emamjomehzadeh` |
| LinkedIn | `https://www.linkedin.com/in/omid-emamjomehzadeh-8a376a16b/` |
| GitHub | `https://github.com/omidemam` |
| Email | `mailto:omid.emamjomehzadeh@nyu.edu` |

### 5.8 Update the footer year

Search all files for `&copy; 2026` and change the year. The footer also says **"Last updated July 2026"**: search all files for `Last updated July 2026` and replace it whenever you make a meaningful update.

### 5.9 Add a new page

1. Create a folder, for example `teaching/`, and copy `gallery/index.html` into it as `teaching/index.html`.
2. In the new file, change the `<title>`, the meta `description`, the `canonical` and `og:url` links, and everything inside `<main>`.
3. Add `<a href="/teaching/">Teaching</a>` to the `<nav class="nav">` menu in **every** HTML file.
4. In the menu of the new page only, put `aria-current="page"` on its own link so it shows as highlighted.

---

## 6. Images

Each picture exists twice:

| Folder | Used for | Recommended size |
|---|---|---|
| `images/` | Full view when someone clicks the image | Longest side ≤ 1600 px, JPG, quality ~80 |
| `images/thumbs/` | What the page shows on large/high-resolution screens | Longest side ≤ 800 px, JPG, quality ~75–80 |
| `images/thumbs/sm/` | What the page shows on phones and normal screens | 400 px wide (headshot 520 px), JPG, quality ~80 |

All copies must have the **same file name**. Pages list the small and medium versions in each image's `srcset`, so browsers download only the size they need. If you skip `srcset` in a new image, it still works; it just loads the 800 px version.

**Ways to resize:**

- **Windows Photos:** open the image, click `…` → **Resize image**, choose a custom size, and save.
- https://squoosh.app: drag the image in, resize, set quality, and download.
- **Python:** with Anaconda you already have Pillow. Run this in the website folder to create both versions from an original photo:

```python
from PIL import Image
src = r"C:\path\to\original.jpg"   # your original photo
name = "gallery-my-event-2026.jpg"  # file name to use on the site
im = Image.open(src).convert("RGB")
big = im.copy(); big.thumbnail((1600, 1600)); big.save(f"images/{name}", quality=82, progressive=True)
mid = im.copy(); mid.thumbnail((800, 800)); mid.save(f"images/thumbs/{name}", quality=78, progressive=True)
small = im.copy(); small.thumbnail((400, 10000)); small.save(f"images/thumbs/sm/{name}", quality=80, progressive=True)
```

**Naming:** use lowercase letters, numbers and hyphens only, with no spaces (for example `gallery-agu26-poster.jpg`). Web servers treat `Photo.JPG` and `photo.jpg` as different files.

**The headshot** is `images/omid-headshot.jpg` (full size) and `images/thumbs/omid-headshot.jpg` (the one shown on the home page). It works best as a square photo.

---

## 7. Changing the look

Open `assets/css/style.css`. The first block, `:root { ... }`, controls the whole site:

| Setting | What it changes | Current value |
|---|---|---|
| `--accent` | Buttons, links, highlights | `#0b5d7a` (deep water blue) |
| `--accent-dark` | Hover color | `#083f53` |
| `--ink` | Main text color | `#14212b` |
| `--muted` | Secondary text | `#56646d` |
| `--max` | Maximum content width | `1080px` |
| `--serif` / `--sans` | Heading / body fonts | Source Serif 4 / Inter |

If you change text colors, keep enough contrast with the white background so text stays easy to read. You can check a color pair at https://webaim.org/resources/contrastchecker/.

---

## 8. Hosting and domain setup

### 8.1 GitHub Pages settings

In the repository on github.com, go to **Settings → Pages**:

- **Source:** Deploy from a branch → `main` → `/ (root)`
- **Custom domain:** `www.omidemam.com`
- **Enforce HTTPS:** ticked
- The repository must be **Public** for free GitHub Pages.

### 8.2 Domain and DNS

The domain is registered with a domain registrar, and its DNS records are managed with a DNS provider. Account details (which providers, logins, nameservers, verification codes) are kept in private notes, **not in this public repository**.

The public DNS records the site needs:

| Type | Name | Content | Purpose |
|---|---|---|---|
| A | `@` (root) | `185.199.108.153` | GitHub Pages |
| A | `@` (root) | `185.199.109.153` | GitHub Pages |
| A | `@` (root) | `185.199.110.153` | GitHub Pages |
| A | `@` (root) | `185.199.111.153` | GitHub Pages |
| CNAME | `www` | `omidemam.github.io` | GitHub Pages (main address) |

These are GitHub's standard Pages addresses (see GitHub's documentation on custom domains).

- If the DNS provider offers a proxy or CDN option, keep it **off** ("DNS only") for these records. Otherwise GitHub can't verify the domain or renew the HTTPS certificate.
- Keep the domain renewing every year. If it expires, the site goes offline.
- The domain is verified in the GitHub account (Settings → Pages → Verified domains). Keep the verification TXT record in DNS permanently.

### 8.3 Old Google Sites links

These old addresses keep working through redirects:

| Old link | Goes to |
|---|---|
| `/home` | `/` |
| `/media` | `/#news` (the "In the news" section on Home) |
| `/cv`, `/gallery`, `/projects-and-publications` | Same pages on the new site |

---

## 9. Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| Changes don't appear online | Browser cache, or GitHub still deploying | Wait 2 minutes, then `Ctrl+F5`. Check the **Actions** tab on GitHub for a red ✗. |
| Image shows as broken | Wrong file name or folder, or different capitalization | Check that the file exists in **both** `images/` and `images/thumbs/` with exactly the same name. |
| Page looks unstyled when opened from File Explorer | Paths start with `/` | Preview with `python -m http.server` (section 3) instead of double-clicking. |
| GitHub shows "DNS check unsuccessful" | DNS not updated yet, wrong records, or a proxy/CDN turned on for the records | Recheck the table in 8.2, make sure the proxy is off ("DNS only"), and wait up to 24 h. |
| "Enforce HTTPS" is greyed out | The security certificate is still being issued | Wait (up to about an hour after DNS works), then tick it. |
| Custom domain disappeared from Settings → Pages | The `CNAME` file was deleted | Restore `CNAME` containing `www.omidemam.com` and push. |
| `git push` is rejected | GitHub has newer changes (for example, an edit made on github.com) | Run `git pull`, then `git push` again. |
| CV doesn't show inside the page on a phone | Some phone browsers don't display embedded PDFs | Expected. The **Download CV** and **Open in new tab** buttons still work. |
| Page layout broke after an edit | An unclosed or deleted HTML tag | Undo the edit (`git checkout -- FILE` throws away unsaved changes to that file), or compare with the templates in section 5. |

---

## 10. Going back to Google Sites (emergency rollback)

The old Google Site was disconnected from the domain and unpublished. To go back, you would need to republish it in Google Sites, re-add `www.omidemam.com` under its Settings → Custom domains, and point the `www` CNAME record back to `ghs.googlehosted.com`. The GitHub repository isn't affected by any of this.

---

## 11. Checklist before publishing

- [ ] Previewed locally (section 3) on desktop and in phone view (`F12` → `Ctrl+Shift+M`)
- [ ] New images are in both `images/` and `images/thumbs/`
- [ ] New links open the right page
- [ ] Changes to the menu, footer or social links were made in **every** HTML file
- [ ] `CNAME` is still present
- [ ] Committed and pushed

---

## 12. Google Analytics

Every page has the Google Analytics (GA4) tracking code at the top of its `<head>`. The Measurement ID (starting with `G-`) is in that block.

- **See visitors:** analytics.google.com → Reports → Realtime (live) or Reports → Engagement (history).
- **New page:** if you create a new page by copying an existing one, the tracking code is copied with it. Nothing else to do.
- **Change or remove tracking:** search all files for `googletagmanager` (`Ctrl+Shift+F` in VS Code). Replace the ID, or delete the whole `<!-- Google Analytics (GA4) -->` block on every page.
- Visitors using ad blockers aren't counted, so the numbers are a slight undercount.


---

## 13. Cite buttons on publications

Each paper on the Research & Publications page has a **Cite** toggle with APA and BibTeX versions and Copy buttons. When you add a new paper (section 5.2), paste this block **right after** the `</details>` of its abstract, inside the same `<div class="pub-more">`:

```html
<details class="cite"><summary>Cite</summary><div class="cite-box">
<div class="cite-row"><span class="cite-label">APA</span><button type="button" class="copy-btn">Copy</button></div><pre>Lastname, A., Emamjomehzadeh, O., &amp; Lastname, B. (YEAR). Title. Journal, Volume(Issue), Pages. https://doi.org/DOI</pre>
<div class="cite-row"><span class="cite-label">BibTeX</span><button type="button" class="copy-btn">Copy</button></div><pre>@article{lastnameYEARword,
  title = {{Title}},
  author = {Lastname, First and Emamjomehzadeh, Omid},
  journal = {Journal},
  volume = {V},
  pages = {P},
  year = {YEAR},
  doi = {DOI}
}</pre>
</div></details>
```

In the paper template from 5.2, the abstract `<details>...</details>` and this cite block both sit inside `<div class="pub-more"> ... </div>`.

**Shortcut:** on the paper's DOI page, most journals have a "Cite" or "Export citation" link. You can also get BibTeX by opening `https://api.crossref.org/works/DOI/transform/application/x-bibtex` (replace DOI). In HTML, write `&` as `&amp;` and `<` as `&lt;`.

---

## 14. Search engines (Google Search Console)

- `sitemap.xml` lists every page for search engines, and `robots.txt` tells them they may index the site and where the sitemap is.
- **If you add a new page**, add a line for it to `sitemap.xml`, copying an existing `<url>` line and changing the address.
- The Home page contains hidden structured data (`<script type="application/ld+json">`) describing you: name, NYU, research topics, and your ORCID, Scholar, ResearchGate, LinkedIn and GitHub profiles. Google uses it to understand who the site belongs to. If any of those links change, update them there too.
- Search Console (https://search.google.com/search-console) shows how people find you on Google, which searches show your site, and any indexing problems.

## 15. Profile links

The ORCID link appears with the other icons in the home page hero and in the footer of every page, and in the structured data on the Home page.


---

## 16. Dark mode

The site switches to dark colors automatically when a visitor's phone or computer is set to dark mode. The dark colors are in `assets/css/style.css`, inside the block that starts with `@media (prefers-color-scheme: dark)`. To change a dark color, edit it there. Paper figures stay on a light card in dark mode so they remain readable.

## 17. Link-preview image

`images/og-card.jpg` (1200 × 630) is the picture that LinkedIn, Slack, WhatsApp, X and others show when someone shares a link to the site. It is set in the `og:image` and `twitter:image` lines at the top of every page. It is generated by code: edit `tools/og-card/og-card.html` (text, interests, colors), then run `python tools/og-card/generate_og_card.py` (see `tools/og-card/README.md`). Social sites cache previews: to refresh LinkedIn's, paste your URL into https://www.linkedin.com/post-inspector/.


## 18. Site icon (favicon)

The icon (the serif Œ with a waterline) has a vector master, `favicon.svg` in the repository root. Modern browsers use it directly, so it stays sharp at any size. The raster versions are exported from it:

- `favicon.ico` for Safari, older browsers and Google
- `images/icon-16/32.png` for browser tabs, `images/icon-180.png` for the Apple home screen, and `images/icon-192/512.png` for Android and Google (listed in `site.webmanifest`)

The same `favicon.svg` is also the small logo next to your name at the top of every page, so changing it updates both.

To change the icon, edit the colors in `favicon.svg` and run `python tools/icon/generate_icons.py` (see `tools/icon/README.md`). Browsers cache icons, so check changes in a private window.
