# Link fixes and repository slimming

Applied after a site review (suggestions 1, 3 and 13).

## Dead manuscript links
The retired `carlos-mendez.rbind.io/pdf/` path no longer serves PDFs, and the
repository has no `/pdf/` folder.
- Review of Development Economics 2021 article (Indonesia clubs) preprint and
  the ARSC 2019 talk now point to MPRA paper 99322.
- JSRSAI 2020 talk (ASEAN spatial convergence) now points to MPRA paper 102510.
- JASID 2019 and BCDE 2020 talks (Latin America clubs): no free copy of that
  manuscript was found, so the dead PDF button was removed. Add a link again if
  a copy is hosted somewhere.

## Slide addresses
Ten `*.netlify.com` slide links moved to `*.netlify.app` (Netlify's current
domain). Five of the decks were opened on `.netlify.app` and load.

## Repository size
- Removed `content/post/` (about 174 MB): leftover third-party reference
  material for three tutorials after the move to `content/tutorials/`.
- `r_did_ring`: removed byte-identical duplicates (`raw_data.csv`,
  `data_prepared.csv` at the top level; `references/data/linden_rockoff.dta`),
  about 89 MB. The published downloads in `data/` are unchanged.
- The paths are now in `.gitignore`. Git history still holds the files; a
  history rewrite would be needed to shrink `.git` itself.

## Not changed
Publisher share links (Taylor & Francis eprints, Wiley share, Springer
SharedIt) were left in place: they give free reading and fall back to the
article page rather than breaking.
