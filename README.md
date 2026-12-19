# Tran Thi Truc Anh — Portfolio

Pixel-art personal portfolio for **Tran Thi Truc Anh**, Ruby on Rails / full-stack developer based in Ho Chi Minh City.

Live at **https://trucanhtran.github.io**

Plain HTML, CSS and a little JavaScript. No build step, no dependencies, so it runs directly on GitHub Pages.

## Features

- Pixel-art look with a pastel palette: notched pixel borders and hard stepped shadows. Three fonts:
  [Press Start 2P](https://fonts.google.com/specimen/Press+Start+2P) for headings and buttons,
  [VT323](https://fonts.google.com/specimen/VT323) for labels, dates, chips and card titles, and
  [Nunito](https://fonts.google.com/specimen/Nunito) for paragraphs
- Game-style sections: player card, inventory (skills), quest log (experience), stages cleared (projects),
  achievements (AWS badge), save point (education)
- Portrait photo in a pixel frame (1x, 2x and 3x versions, so it stays sharp on high-density screens)
- Pixel chibi character in five outfits, one per section: leather jacket (hero, contact), adventurer
  (skills: "item get", experience: walks in), builder (projects: hammering), party dress (badges: trophy
  and confetti) and graduate (education: cap toss). Each hops or walks in when it scrolls into view,
  plays its action and talks in a speech bubble; click for a happy face, a heart and a new line
- AWS badge embedded from Credly, with a plain link shown if the embed can't load
- Day / night theme (follows the system setting, remembers the visitor's choice)
- Responsive layout with a mobile menu
- "Years of experience" figures are computed from the start dates, so they stay current
- Animations are switched off for visitors who prefer reduced motion

## Structure

```
index.html              # all page content (pixel icons are inline SVG)
assets/css/style.css    # styles; palette and theme colors are CSS variables in :root
assets/js/main.js       # theme toggle, mobile menu, Credly fallback, scroll effects
assets/cv/               # downloadable CV (PDF), linked from the header "CV" button and the contact section
assets/img/avatar-240.jpg    # portrait, 240×320 (1x)
assets/img/avatar-480.jpg    # portrait, 480×640 (2x)
assets/img/avatar-720.jpg    # portrait, 720×960 (3x phones)
assets/img/og-card-v2.jpg    # 1200×630 link-preview card (og:image), made from tools/og-card.html
tools/cv/                    # CV source (cv.html + fonts); `node tools/cv/render.js` writes the PDF in assets/cv/
assets/img/px/          # pixel sprites (gem, heart, star, cloud, trophy) as crisp SVG
assets/img/chibi/       # chibi sprite sheets (5 frames of 36×40 px: idle, blink, action ×2, happy)
tools/chibi.py          # draws the chibi sprite sheets (Python + Pillow)
```

## Run locally

Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000
```

## Deploy with GitHub Pages

In the repository, go to **Settings → Pages**, choose **Deploy from a branch**, select `main` and `/ (root)`, then save.

## Editing

- All text lives in `index.html`.
- To update the CV, replace the PDF in `assets/cv/`. If the file name changes, update both CV download links in `index.html`.
- After changing `style.css` or `main.js`, bump the `?v=` number on their links in `index.html` so browsers fetch the new file instead of a cached copy.
- Colors are CSS variables at the top of `assets/css/style.css` (`--pink`, `--blue`, `--mint`, `--lav`, `--yellow`, …).
- To update the link-preview card, open `tools/og-card.html` in a 1200×630 browser window, screenshot it and save it as
  `assets/img/og-card-v2.jpg` (under 300 KB). Use a new file name or a `?v=` query if platforms keep showing the old card.
- To redraw or add chibi outfits, edit `tools/chibi.py` and run `python3 tools/chibi.py assets/img/chibi --preview`.
- To show a different Credly badge, change `data-share-badge-id` in the Badges section and the two Credly links next to it.
