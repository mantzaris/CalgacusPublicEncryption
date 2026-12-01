# ICBDAIA 2027 submission

The manuscript is [main.tex](main.tex), with the **10-page [main.pdf](main.pdf)** compiled beside it. All manuscript text, equations, captions, and tables are in that single TeX file. References come from [references.bib](references.bib), copied unchanged from the ICISSP draft. The four original vector figures are in `figures/`. The PDF is anonymous: author details, the author running header, and author metadata are disabled. The supplied names, affiliations, emails, and ORCID remain commented in `main.tex`, with instructions for restoring them later.

This directory adapts the manuscript at repository commit `fc4519a` for the sixth International Conference on Big Data and Artificial Intelligence Applications, Sofia, 21–22 April 2027. The original `paper/icissp2027/` directory and the research code and experimental records are preserved. This work prepares files; it does not submit them to the conference.

## Build and commit

From the repository root:

```bash
bash paper/icbdaia2027/build.sh
```

Requirements: pdfLaTeX, BibTeX, latexmk, Python 3, Poppler (`pdfinfo`, `pdftotext`), and the packages named in `main.tex`, including `newtxtext` and `newtxmath`. The official `llncs.cls` and `splncs04.bst` are included. No model inference, experiments, network access, or project Python environment is needed to compile.

The build uses `build/` for disposable intermediates, checks the finished document, and copies it to `main.pdf` only after the checks pass. Inspect the PDF after changes; render pages with `pdftoppm -r 120 -png paper/icbdaia2027/main.pdf /tmp/icbdaia-page` if helpful. Commit the rebuilt `main.pdf` together with every source, reference, or figure revision. Directory-level [AGENTS.md](AGENTS.md) preserves this workflow for future changes.

## Template and venue requirements

Checked on 22 November 2026 against the [conference website](https://icbdaia.com/) and [official call for papers](https://easychair.org/cfp/ICBDAIA27). The website specifies 8–10 pages; this package treats that as including references and every other component. Initial submission is a PDF through EasyChair. The call identifies Springer Lecture Notes in Networks and Systems proceedings.

The conference's [linked Word template](https://drive.google.com/file/d/1X67baiOAmfXYsMWcHocoHNuiSS75y24w/view?usp=sharing) uses the Springer Lecture Notes layout: one column, a 122 × 193 mm text area, and a 150–250-word abstract. Its LaTeX counterpart is the official [Springer proceedings template](https://link.springer.com/series/558/information-for-authors-and-editors), `llncs` version 2.25 (3 September 2026). The publisher's sample specifies Times fonts through `newtxtext` and `newtxmath`; these are used unchanged. The class and numerical bibliography style are copied byte-for-byte. Download URLs and hashes are in [template_provenance.json](template_provenance.json).

The conference material does not state an anonymity requirement. The camera-ready instructions also request a Word document and signed copyright form; this directory provides the requested LaTeX/PDF package and does not claim to supply those later deliverables.

## Content and evidence

A faithful conversion of the original text occupied 18 Springer pages before adding authors. Shortening was therefore necessary for the ten-page maximum. The two teaching excerpts and the redundant profile-summary table were omitted; the method text and recovery table retain the profile definitions and parameters. The current version foregrounds the experimental contributions, explains their practical value and connections to earlier research, and consolidates scope statements. Its prose uses direct sentences with fewer punctuation-heavy constructions. The title, all eight bibliography entries, four original figure files, and both numerical results tables are preserved. The AI-use disclosure retains the authors' supplied wording. There are no new experiments, altered results, or broader scientific claims.

The source evidence is still documented in the original [evidence map](../icissp2027/EVIDENCE_MAP.md) and [claim matrix](../CLAIM_EVIDENCE_MATRIX.md). In particular, the separate S6, S8, and S9 cohorts are not pooled; unsuccessful transmissions remain in recovery denominators; the historical accepted control prefix remains retrospective; and format acceptance remains distinct from authentication. The underlying Calgacus paper is [arXiv:2510.20075v6](https://arxiv.org/abs/2510.20075v6), the version already cited in the bibliography.
