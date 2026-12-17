# Publish your copy

Suggested name — **bell-hop-blender**

Suggested description — **A hands-on 2D animation workshop in Blender. Scrub 96 frames, study hand contact and comic timing, then rebuild a four-second film with Python.**

Suggested topics — `blender`, `animation`, `2d-animation`, `python`, `character-animation`, `sound-design`, `education`.

1. Extract the archive and enter the directory containing README.md. Open the film and try the local frame study. The package contains a proposed MIT license. Confirm the terms and the credit line reflect your intent before publishing. Add your own introduction if desired.
2. Create an empty repository on GitHub. Leave its starter README, license and ignore file unchecked because they are already included.
3. Open a terminal inside the extracted project. Replace YOUR-ACCOUNT with your account name and use your actual repository name. Run these commands once.

```sh
git init -b main
git add .
git status --short
```

Check the list. It should include the film, Blender project, WAV, source, lessons, templates, tests, preview images, .gitignore and .github workflow. Exclude private assets, backups and raw render directories. Then run the following.

```sh
git commit -m "Publish Bell Hop animation workshop"
git remote add origin https://github.com/YOUR-ACCOUNT/bell-hop-blender.git
git push -u origin main
```

4. Check the README preview and download a clean copy. Open docs/index.html locally from the extracted folder. GitHub’s normal file view displays source for HTML. The workshop needs no web server. To host the interactive page, serve the whole repository at its root so the relative film links resolve.

The repository contains an optional Python-only GitHub Actions workflow. It does not install Blender or launch a render. Delete the workflow before publishing if you do not want automatic checks.
