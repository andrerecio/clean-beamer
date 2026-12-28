# clean-beamer

[![build](https://github.com/andrerecio/clean-beamer/actions/workflows/build.yml/badge.svg)](https://github.com/andrerecio/clean-beamer/actions/workflows/build.yml)
[![license](https://img.shields.io/github/license/andrerecio/clean-beamer)](LICENSE)
[![release](https://img.shields.io/github/v/release/andrerecio/clean-beamer)](https://github.com/andrerecio/clean-beamer/releases/latest)
[![demo](https://img.shields.io/badge/demo-PDF-EC1C24?logo=adobeacrobatreader&logoColor=white)](demo.pdf)

A minimalist Beamer theme — a LaTeX port of the Typst
[`touying-quarto-clean`](https://typst.app/universe/package/touying-quarto-clean/)
slide theme (itself based on Grant McDermott's *Clean* theme for Quarto +
Reveal.js). It tracks version **0.2.1** of the Typst package.

<p align="center">
  <a href="demo.pdf"><img src="assets/demo-thumb.png" width="800"
     alt="Six slides from the demo deck: title page, nested lists, emphasis and buttons, citations, callouts, and a table"></a>
</p>

The full rendered deck is **[`demo.pdf`](demo.pdf)**; its source,
[`demo.tex`](demo.tex), is a good starting point for your own slides.

## Quick start

Put [`beamerthemeClean.sty`](beamerthemeClean.sty) next to your `.tex` file:

```latex
\documentclass[aspectratio=169, 11pt]{beamer}
\usepackage[T1]{fontenc}
\usepackage[sfdefault, light]{roboto}
\usepackage[scaled, lining]{FiraMono}
\usefonttheme[onlymath]{serif}   % serif maths, as in the Typst theme
\usetheme{Clean}

\title{A title}
\subtitle{A subtitle}
\cleanauthor{Your Name}{0009-0007-1967-8304}{you@inst.edu}{Your Institution}

\begin{document}
\maketitle

\section{A section}              % adds a section slide

\begin{frame}{Frame title}{Optional subtitle}
  Content.
\end{frame}

\end{document}
```

Compile with `latexmk -pdf`. On Overleaf, fork this repo and import it through
the GitHub integration, or upload the `.sty` to an existing project.

The log may show a harmless ``Font shape `T1/cmss/l/n' undefined`` warning; the
preamble of [`demo.tex`](demo.tex) shows how to silence it.

## Features

- **Frame titles** are left-aligned, with an optional italic subtitle in the
  primary colour. Content starts right below them.
- **Section slides** are created by every `\section{...}`. Use `\section*{...}`
  to skip one.
- **List markers** use the primary colour: a filled triangle, then arrows for
  nested items; numbered lists nest as `1.` / `i.` / `a.`.
- **Slide counter** `x / y` in the footer. Title and section slides are not
  counted, and `y` stops at the last frame before `\appendix`.
- **Title page** with an [author grid](#title-page), ORCID badges included.
- **Links, blocks, captions and buttons** follow the theme palette.
- **[Callouts](#callouts)** are boxed blocks in five types, as in Quarto.
- **PDF metadata** (title and authors) is filled in for you; add
  `\keywords{...}` and `\subject{...}` if you need them.

### Commands

| command | what it does |
|---|---|
| `\alert{text}` | emphasis in the secondary colour |
| `\cleanfg[colour]{text}` | coloured text (pink by default) |
| `\cleanbg[colour]{text}` | coloured, rounded background; stays on one line |
| `\smallcite{\citep{key}}` | small, muted text for citations and sources |
| `\cleansubheading{text}` | a second italic heading inside a frame |
| `\cleanfooter{text}` | text on the left of the footer |
| `\cleanauthor{name}{orcid}{email}{affiliation}` | one cell of the author grid |
| `\hyperlink{label}{\beamergotobutton{text}}` | button that jumps to `\begin{frame}[label=label]` |

`\alert`, `\cleanfg`, `\cleanbg` and `\smallcite` accept Beamer overlays, e.g.
`\cleanbg<2>{text}`.

### Callouts

Titled boxes with the look of
[Quarto's callouts](https://quarto.org/docs/authoring/callouts.html). They are
used like Beamer's `block`, overlays included:

```latex
\begin{callout-note}{Regression specification}
  The main specification is as follows: ...
\end{callout-note}

\begin{callout-warning}<2->{}   % an empty title shows "Warning"
  ...
\end{callout-warning}
```

The five types are `callout-note`, `callout-tip`, `callout-important`,
`callout-warning` and `callout-caution`. Icons come from the `fontawesome5`
package; if it is not installed, the boxes simply have no icon.

Beamer's own `block`, `alertblock` and `exampleblock` are unboxed: a coloured title
with plain text below.

### Title page

Instead of `\author`, list the authors one by one. They are laid out in up to
three columns:

```latex
\cleanauthor{Your Name}{0009-0007-1967-8304}{you@inst.edu}{Your Institution}
\cleanauthor{Coauthor}{}{coauthor@other.edu}{Other Institution}
```

ORCID, email and affiliation can each be left empty (`{}`). A document-level
`\institute{...}` is shown beneath the grid. Without any `\cleanauthor`, the
title page uses plain `\author` / `\institute`.

### Appendix and backup slides

```latex
\appendix
\section{Appendix}
\begin{frame}[label=robustness]{Robustness checks}
  ...
\end{frame}
```

After `\appendix` the counter keeps running but the total doesn't: with nine
main slides, the first backup slide reads `10 / 9`.

## Customisation

**Slide numbers.** `\usetheme[hide-slide-numbers]{Clean}` removes the counter.

**Footer.** `\cleanfooter{\insertshorttitle}` adds text (or a logo, with
`\includegraphics`) on the left.

**Colours.** Redefine any of these after `\usetheme{Clean}` and the whole deck
follows, body text included:

| name | default | used for |
|---|---|---|
| `cleanPrimary` | `#107895` | subtitles, markers, links, buttons, section slides |
| `cleanSecondary` | `#9A2515` | `\alert`, alert blocks |
| `cleanJet` | `#131516` | text |
| `cleanBg` | `#FFFFFF` | background |
| `cleanHighlight` | `#E64173` | default of `\cleanfg` and `\cleanbg` |
| `cleanNote` | `#0758E5` | `callout-note` |
| `cleanTip` | `#00A047` | `callout-tip` |
| `cleanImportant` | `#CC1914` | `callout-important` |
| `cleanWarning` | `#EB9113` | `callout-warning` |
| `cleanCaution` | `#FC5300` | `callout-caution` |

```latex
\usetheme{Clean}
\definecolor{cleanPrimary}{HTML}{009F8C}
\colorlet{cleanNote}{cleanPrimary}   % notes in the primary colour
```

**Vertical alignment.** To centre the content of every frame, load Beamer with
the `c` option: `\documentclass[c]{beamer}`. For a single frame, use
`\begin{frame}[c]`.

**Handout.** `\documentclass[handout]{beamer}` collapses overlays into one page
per frame.

## Citations

The demo uses [`biblatex-chicago`](https://ctan.org/pkg/biblatex-chicago) with the
`biber` backend for Chicago author–date references:

```latex
\usepackage[authordate, backend=biber, natbib=true]{biblatex-chicago}
\addbibresource{references.bib}
```

Load it before `\usetheme{Clean}`, so that URLs and DOIs are set in the body font.
With `natbib=true`, the `\citet` / `\citep` commands work alongside biblatex's own:

| command | renders |
|---|---|
| `\citet{key}` or `\textcite{key}` | Callaway and Sant'Anna (2021) |
| `\citep{key}` or `\parencite{key}` | (Callaway and Sant'Anna 2021) |
| `\smallcite{\citep{key}}` | the same, small and muted |

Print the bibliography with `\printbibliography[heading=none]` in a
`\begin{frame}[allowframebreaks]{References}`. `latexmk` runs `biber` for you.

## Figures and tables

Include `.png` and `.pdf` files as usual; captions are small, with the label in
the primary colour:

```latex
\begin{figure}
  \includegraphics[width=\linewidth]{figures/example-plot.png}
  \caption{A raster .png plot.}
\end{figure}
```

For tables, `booktabs` rules suit the theme. To highlight a row, load Beamer with
the `xcolor=table` option and start the row with `\rowcolor{cleanPrimary!15}`.

To place text next to a figure, use `\begin{columns}[T, onlytextwidth]`, which
aligns the columns at the top and with the frame title.

## Fonts and engine

The default is **pdfLaTeX** with the `roboto` and `FiraMono` packages. Both ship
their fonts with TeX Live, so there is nothing else to install.

The theme also works with **LuaLaTeX**, for example to use *Fira Code* as in the
Typst theme. Replace the `fontenc` and `FiraMono` lines with:

```latex
\usepackage{fontspec}
\setmonofont{Fira Code}
```

Fira Code is not part of TeX Live: install it on your system first.

## Building the demo

```bash
latexmk -pdf demo.tex
```

A full TeX Live or MacTeX has everything it needs. On BasicTeX or another small
installation, add:

```bash
sudo tlmgr install beamer roboto fira fontawesome5 microtype orcidlink booktabs \
  biblatex biblatex-chicago biber latexmk csquotes \
  figureversions fontaxes koma-script mweights sansmathaccent xkeyval xstring
```

GitHub Actions also compiles the demo on every push and uploads the result as an
artifact (Actions → latest run → Artifacts → `demo-pdf`).

## License & attribution

This Beamer theme is released under the [MIT License](LICENSE),
© 2026 Andrea Recine.

It is a derivative **port** of two MIT-licensed upstream projects, whose
copyright and permission notices are preserved in
[`reference/LICENSE-upstream`](reference/LICENSE-upstream):

- [`quarto-clean-typst`](https://github.com/kazuyanagimoto/quarto-clean-typst)
  (the Typst / Touying theme this port follows) — © 2024 Kazuharu Yanagimoto.
  Its source is vendored read-only under [`reference/`](reference/).
- [Grant McDermott's *Clean* theme](https://github.com/grantmcdermott/quarto-revealjs-clean)
  for Quarto + Reveal.js (the original design) — © 2023 Grant McDermott.

With thanks to both authors for the original work.
