# Profile revamp

**Date:** 2026-12-29

## Question

The profile page is old and broken: the images no longer load. Can we redesign it?

## Answer (summary)

- **No external services.** The old page used five free services for its statistics. When one of them stops, the page shows a broken image. Now every image is stored on GitHub.
- **Banner.** A circuit board: one chip, "one codebase", connected to the six platforms of Flutter. The electronics is only the style of the drawing: the subject is Flutter.
- **Two versions of the banner.** `banner-narrow.svg` is for screens up to 600 px wide, `banner-wide.svg` for all the others. The `<picture>` tag in the README chooses.
- **One set of colors.** The board has its own background, so it works with both the light and the dark theme of GitHub.
- **Animation.** It is made with CSS inside the SVG, and it stops for people who asked their system for less motion.
- **Packages and apps** have a short description of what they do for the person who uses them, instead of badges.

## How to change something

| What | Where |
| :- | :- |
| Texts | `README.md` |
| Name, role, colors or devices of the banner | the constants in `tool/build_banner.py`, then run it |
| Alternative text of the banner | `README.md` and `ALTERNATIVE_TEXT` in `tool/build_banner.py` |

## Good to know

- The clip of `persistent_window_manager` is loaded from its own repository. If `docs/media/windows.webp` is moved there, update the link here.
- The guides for Flutter and Dart are not listed, because they are no longer maintained.
- Order of the packages: `persistent_window_manager` first, because it is the strongest one, then `dynamic_path_url_strategy`.
- The name of the company is left out: it can be found on LinkedIn.
- Electronics is only a line at the end of the skills. `bt_classic_controller_ship` is mentioned there as a playground, without a link, because the repository is almost empty.
- `Phonodex` has no icon yet, so it uses `assets/icon-placeholder.svg`. When the icon is ready, add it to `assets` and change the link in the README.
- Version numbers are left out on purpose: they would become old. For the downloads see [Downloads from pub.dev](2026-12-30-pub-dev-downloads.md).
