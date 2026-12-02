# Build the five tomes — v480-rc4

The released five PDFs are the review authority. The A0 roadmap is included at the beginning of Tome A. All 31 LaTeX documents (A0 and the thirty mathematical manuscripts) and their inputs are included. Four PDF annex assets contain eight inherited pages whose original editable LaTeX was unavailable in the previous release; the annex PDFs are required source inputs, not extra reading volumes. Original upstream notices are retained in `upstream-notices/`.

From this directory, with a full TeX Live installation, Python 3 and PyMuPDF installed, run:

```bash
python3 build_tomes.py
# To build only one tome, for example:
python3 build_tomes.py --tomes A --out /tmp/grh-rebuild-a
# To edit/compile an individual document:
pdflatex -interaction=nonstopmode -halt-on-error A0.tex
# Repeat until references stabilize.
```

The build helper compiles each required document until references stabilize, checks page counts and rebinds the tomes with verified bookmarks and PDF links. Each tome is numbered continuously from page 1, including its opening page; the small manuscript-page locators preserve the original local references and contents tables. It writes regenerated volumes under `../rebuilt/` by default, not over the distributed PDFs. Temporary standalone PDFs are deleted. If edits change pagination, update the A0 page locator and the helper's expected counts before generating a new edition. Different TeX installations may render slight typographic differences; the supplied reading PDFs remain authoritative.

Pinned source: `https://github.com/lsernau/grh-lean` at `72fead102f663d5c7a407964a13dc0cf9d977207`, readable edition. Original argument by Levent Alpöge with Claude; shortened formal development by Luke Sernau, colleagues at Anthropic and Claude, building on Mathlib. This AI-assisted prose exposition retains its stated conditional mathematical inputs. Independent mathematical review, source correspondence, local replay and other certification gates remain pending, as described in A0. The upstream license notices are included. The four inherited annex PDFs are retained as required build inputs from earlier prose editions.
