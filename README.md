# omidemam.com

Source code of the personal academic website of **Omid Emamjomehzadeh**, Ph.D. candidate at NYU Tandon School of Engineering.

Live site: **https://www.omidemam.com**

The site is plain HTML, CSS and a little JavaScript. There is no framework and no build step: the files in this repository are exactly what visitors see. It is hosted for free on GitHub Pages and served on the custom domain `www.omidemam.com`.

For step-by-step instructions on editing, publishing, the domain settings, and fixing problems, see **[DOCUMENTATION.md](DOCUMENTATION.md)**.

## Pages

| Page | URL | File |
|---|---|---|
| Home: bio, research interests, In the news, selected publications | `/` | `index.html` |
| Research & Publications: papers with abstracts and projects | `/projects-and-publications/` | `projects-and-publications/index.html` |
| CV: embedded PDF and download button | `/cv/` | `cv/index.html` and `cv/Omid_E_CV.pdf` |
| Gallery: conference and event photos | `/gallery/` | `gallery/index.html` |

## Folder structure

```
website/
├── index.html                      Home page
├── projects-and-publications/
│   └── index.html                  Research & Publications page (papers, Cite boxes, projects)
├── cv/
│   ├── index.html                  CV page
│   └── Omid_E_CV.pdf               The CV itself (replace to update)
├── gallery/
│   └── index.html                  Gallery page (grouped by event)
├── home/index.html                 Redirect: old Google Sites link /home  → /
├── media/index.html                Redirect: old Google Sites link /media → /#news
├── 404.html                        "Page not found" page
├── assets/
│   ├── css/style.css               All styling, incl. dark mode (colors and fonts at the top)
│   ├── fonts/                      Self-hosted fonts (Inter, Source Serif 4) and their licenses
│   └── js/main.js                  Mobile menu, click-to-enlarge photos, Cite copy buttons
├── images/                         Full-size images (shown when a picture is clicked)
│   ├── thumbs/                     800 px copies shown on large screens
│   │   └── sm/                     400 px copies shown on phones and normal screens
│   ├── cv-preview.jpg              Picture of the CV's first page, shown on phones (see tools/cv-preview)
│   ├── icon-*.png                  Site icons (exported from favicon.svg, see tools/icon)
│   └── og-card.jpg                 Link-preview card (generated, see tools/og-card)
├── tools/
│   ├── cv-preview/                 Makes images/cv-preview.jpg from the CV PDF
│   ├── icon/                       Exports the icon sizes from favicon.svg
│   └── og-card/                    Code that designs and exports the link-preview card
├── favicon.svg                     Site icon, vector master (modern browsers use it directly)
├── favicon.ico                     Icon for older browsers / Google (exported from favicon.svg)
├── site.webmanifest                Icon info for Android / Google
├── sitemap.xml                     List of pages for search engines
├── robots.txt                      Tells search engines they may index the site
├── CNAME                           Custom domain for GitHub Pages; do not delete
├── .nojekyll                       Tells GitHub Pages to publish files as they are
├── README.md                       This file
└── DOCUMENTATION.md                Full guide
```

## 🤖 How the website was built

The website's code, design and documentation were written with [Claude](https://www.anthropic.com/claude), an AI assistant by Anthropic, working under the direction of the author. The author decided the site's content, structure and look, and chose the features.

© Omid Emamjomehzadeh. All rights reserved.
