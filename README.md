# vaskor-site

The public holding page for [vaskor.app](https://vaskor.app), hosted free on GitHub Pages.
Plain HTML and CSS, no build step, no analytics, cookies, trackers, fonts or scripts from
other sites.

- `/` — holding page.
- `/privacy/` — privacy policy, rendered from `legal/privacy.md`.
- `/terms/` — beta terms, rendered from `legal/terms.md`.

## Editing the legal pages

Edit the markdown in `legal/`, then regenerate the HTML:

```bash
python3 scripts/build.py
```

Commit both the edited `.md` and the regenerated `privacy/index.html` / `terms/index.html`.

## DNS

See `DNS-SETUP.md` for the GoDaddy records this needs.
