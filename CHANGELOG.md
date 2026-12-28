# Changelog

All notable changes to this project are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.4.0] — 2026-12-28

### Added
- **Callouts** with the look of Quarto's: `callout-note`, `callout-tip`,
  `callout-important`, `callout-warning` and `callout-caution`. They are used
  like `block`, overlays included, and each type has one colour to redefine
  (`cleanNote`, `cleanTip`, and so on).
- The theme now loads `fontawesome5` for the callout icons, unless the deck
  already loads a version of FontAwesome. Without the package, callouts have no
  icon.
- A demo frame for callouts.

## [0.3.0] — 2026-12-28

Catches up with `touying-quarto-clean` 0.2.1.

### Changed
- **Frame content is now top-aligned**, as in the Typst theme, instead of
  vertically centred. To keep the old layout, use `\documentclass[c]{beamer}`, or
  `\begin{frame}[c]` for a single frame. The gap below the frame title is also
  slightly smaller.
- **Links are coloured** in the primary accent. Citations keep the colour of the
  surrounding text, and URLs are set in the body font.
- **Slides after `\appendix` no longer count towards the total**: with nine main
  slides, backup slides read `10 / 9`, `11 / 9`, and so on.
- `[allowframebreaks]` frames are numbered from the second one on ("References",
  "References II"), so a one-page bibliography isn't titled "References I".
- Beamer buttons (`\beamergotobutton` etc.) are solid primary with white text.
- The footer lines up with the text margins.

### Added
- `\cleanfg`, `\cleanbg`, `\smallcite` and `\cleansubheading`, the counterparts of
  `fg`, `bg`, `small-cite` and level-3 headings in the Typst theme.
- `\cleanfooter{...}` for text on the left of the footer, and the
  `hide-slide-numbers` theme option.
- PDF author metadata and `\insertshortauthor` are filled in from `\cleanauthor`.
  An explicit `\author{...}` takes precedence.
- Documented recolouring: redefining `cleanPrimary`, `cleanJet`, etc. after
  `\usetheme{Clean}` recolours the whole deck, body text included.
- Demo frames for buttons, small citations, equations, columns, overlays, tables
  and the appendix.
- `assets/make_preview.py`, which renders the README preview from `demo.pdf`.

### Fixed
- **Author grid alignment.** With 5, 8 or 11 authors the last row was still out of
  line with the columns above; the fix announced in 0.2.0 had no effect.
- The code sample in the demo was printed on a single line.
- README: the level-3 list marker is an arrow, not a dot.

### Internal
- `reference/clean-lib.typ` updated to 0.2.1.
- CI uses `xu-cheng/latex-action@v4` (TeX Live 2026) and no longer renders the
  thumbnail.

## [0.2.0] — 2026-06-30

### Fixed
- **Theme no longer hard-fails without `orcidlink`.** `orcidlink` is now loaded
  defensively (`\IfFileExists`), with a no-op `\orcidlink` fallback, so
  `\usetheme{Clean}` works on TeX installs that lack the package — including
  decks that never render an ORCID id.
- **Title slide is now chrome-free.** `\maketitle` renders the title page as a
  `[plain, noframenumbering]` frame: no footer/slide number on the title, and the
  first *content* slide is numbered `1 / N` instead of `2 / N` (matches the Typst
  reference).
- **Example blocks stay on-palette.** `\begin{exampleblock}` previously rendered
  in Beamer's default green; `example text` / block-title colours are now mapped
  to the theme palette (standard = primary, alert = secondary).
- **Author grid alignment.** The final partial row of the author grid is padded
  to a full set of columns, so 5/8/11-author decks no longer drift the last cell
  toward the slide centre.
- **`\institute` no longer silently dropped** when `\cleanauthor` is used: a
  document-level `\institute{...}` now renders beneath the author grid.
- **Level-3 itemize marker** is the primary arrow (matching level 2, as in the
  Typst theme) instead of a dot.
- **Author names** on the title page use Roboto Regular (400) so they sit heavier
  than the light body, matching the reference.

### Changed
- Package version bumped to `v0.2` (`\ProvidesPackage` date `2026/06/30`).
- CI: added an explicit least-privilege `permissions: contents: read` block and a
  `concurrency` group that cancels superseded in-flight runs.

### Added
- Upstream MIT attribution: `reference/LICENSE-upstream` reproduces the
  kazuyanagimoto and Grant McDermott copyright/permission notices, with a
  "License & attribution" section in the README.
- A **Blocks** demo frame exercising `block` / `alertblock` / `exampleblock`.
- This `CHANGELOG.md`.

## [0.1.0]

Initial release: the Clean Beamer theme (`beamerthemeClean.sty`) plus a `demo.tex`
exercising left-aligned frame titles, primary-accent list markers, `x / y` footer,
automatic section slides, a title-page author grid with ORCID badges,
`biblatex-chicago` citations, figure examples, and a GitHub Actions build that
compiles the demo and uploads `demo.pdf`.

[0.4.0]: https://github.com/andrerecio/clean-beamer/releases/tag/v0.4
[0.3.0]: https://github.com/andrerecio/clean-beamer/releases/tag/v0.3
[0.2.0]: https://github.com/andrerecio/clean-beamer/releases/tag/v0.2
[0.1.0]: https://github.com/andrerecio/clean-beamer/releases/tag/v0.1
