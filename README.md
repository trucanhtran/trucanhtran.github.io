# Tran Thi Truc Anh — Portfolio

Personal portfolio site for **Tran Thi Truc Anh**, Ruby on Rails / full-stack developer based in Ho Chi Minh City.

Plain HTML, CSS and a little JavaScript. No build step, no dependencies, so it runs directly on GitHub Pages.

## Features

- Sections: hero, about, skills, experience timeline, projects, education, contact
- Light / dark theme (follows the system setting, remembers the visitor's choice)
- Responsive layout with a mobile menu
- "Years of experience" figures are computed from the start dates, so they stay current
- Subtle reveal-on-scroll animations, disabled for visitors who prefer reduced motion

## Structure

```
index.html            # all page content
assets/css/style.css  # styles and theme colors (see :root variables)
assets/js/main.js     # theme toggle, mobile menu, scroll effects
assets/img/           # avatar and favicon
```

## Run locally

Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000
```

## Deploy with GitHub Pages

1. Push this repository to GitHub.
2. In the repository, go to **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/ (root)`, then save.

If the repository is named `<username>.github.io`, the site is served at `https://<username>.github.io/`.
Otherwise it is served at `https://<username>.github.io/<repository-name>/`.

## Editing

All text lives in `index.html`. Theme colors are CSS variables at the top of `assets/css/style.css`
(`--accent` is the ruby red).
