# Creator Atlas

An open, static social-growth workspace for creators. Explore playbooks for X, LinkedIn, Instagram, YouTube, Substack, Medium and Product Hunt, prepare brand pitches and manage a weekly growth routine.

## Run locally

No build step or dependencies are required. From the repository root:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000. The site also works by opening `index.html` directly, although clipboard support depends on browser security settings.

## Publish with GitHub Pages

1. Push this repository to GitHub with `main` as the default branch.
2. In the repository, open **Settings → Pages → Build and deployment** and select **GitHub Actions** as the source.
3. Push to `main`, or run **Deploy Creator Atlas to GitHub Pages** from the Actions tab.
4. Open the deployment URL shown in the workflow or Pages settings.

The workflow uploads the static site and deploys it to GitHub Pages. Relative asset paths and hash navigation support project sites hosted under a repository name.

## Customize

- Edit the `platforms` array in `assets/app.js` to update platform guides.
- Edit the collaboration playbook and weekly planner in the same file.
- Change the visual design in `assets/style.css`.
- Edit `index.html` for the page shell and navigation.

Saved guides, checklist progress and planner settings are stored in the visitor’s browser using local storage. They are not shared between devices. Clearing browser storage removes them. The site has no analytics, accounts or backend.

## Contribute

Open a pull request with practical, accurate guidance. Verify platform-specific policies against official documentation before updating advice. Avoid promises of guaranteed growth.

## Design guidance

The interface follows the web build track of [Apple Design Skill](https://github.com/dickwu/apple-design-skill), an independent project. The design uses system typography, a desktop sidebar, compact bottom navigation and system light and dark appearances. Navigation uses translucent materials while content cards remain opaque.

Relevant references include `layout.md › Adaptability`, `typography.md › Using system fonts`, `materials.md › Liquid Glass` and `accessibility.md › Vision`. The indigo accent and growth illustration are Creator Atlas design choices. The skill’s contrast checker passed the main text and primary action color pairs in both appearances.
