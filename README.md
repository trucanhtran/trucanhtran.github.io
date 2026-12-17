# Tran Thi Truc Anh — Portfolio

Pixel-art personal portfolio for **Tran Thi Truc Anh**, Ruby on Rails / full-stack developer based in Ho Chi Minh City.

Live at **https://trucanhtran.github.io**

Plain HTML, CSS and a little JavaScript. No build step, no dependencies, so it runs directly on GitHub Pages.

## Features

- Pixel-art look with a pastel palette: notched pixel borders, hard stepped shadows, pixel fonts
  ([Press Start 2P](https://fonts.google.com/specimen/Press+Start+2P) and [Pixelify Sans](https://fonts.google.com/specimen/Pixelify+Sans))
- Game-style sections: player card, inventory (skills), quest log (experience), stages cleared (projects),
  achievements (AWS badge), save point (education)
- Pixel-art portrait that turns back into the real photo on hover or tap
- AWS badge embedded from Credly, with a plain link shown if the embed can't load
- Day / night theme (follows the system setting, remembers the visitor's choice)
- Responsive layout with a mobile menu
- "Years of experience" figures are computed from the start dates, so they stay current
- Animations are switched off for visitors who prefer reduced motion

## Structure

```
index.html              # all page content (pixel icons are inline SVG)
assets/css/style.css    # styles; palette and theme colors are CSS variables in :root
assets/js/main.js       # theme toggle, mobile menu, avatar swap, Credly fallback, scroll effects
assets/img/avatar.jpg        # original photo
assets/img/avatar-pixel.png  # 48×64 pixel-art version, scaled up with image-rendering: pixelated
assets/img/px/          # pixel sprites (gem, heart, star, cloud, trophy) as crisp SVG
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
- Colors are CSS variables at the top of `assets/css/style.css` (`--pink`, `--blue`, `--mint`, `--lav`, `--yellow`, …).
- To show a different Credly badge, change `data-share-badge-id` in the Badges section and the two Credly links next to it.
