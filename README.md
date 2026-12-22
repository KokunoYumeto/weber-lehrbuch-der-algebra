# Heinrich Weber, *Lehrbuch der Algebra* — German text and English translation

Heinrich Weber's *Lehrbuch der Algebra* in three volumes (Braunschweig: Friedrich Vieweg und Sohn, 1895, 1896 and 1908): the German text and an English translation, made by AI.

**Reader in German and English, 22 December 2026:** [PDF](reader_german_english/Weber_Lehrbuch_der_Algebra_I-III_German_English_Reader.pdf) (all three volumes, 2,888 pages) · [LaTeX source](reader_german_english/source/)

Single volumes, each in German and English with its own glossary: [Volume I](reader_german_english/Weber_Lehrbuch_der_Algebra_I_German_English.pdf) (847 pages) · [Volume II](reader_german_english/Weber_Lehrbuch_der_Algebra_II_German_English.pdf) (1,019 pages) · [Volume III](reader_german_english/Weber_Lehrbuch_der_Algebra_III_German_English.pdf) (1,047 pages)

The reader holds the three volumes whole: title pages, prefaces, tables of contents, all 596 sections, the 30 figures, the tables, the indexes and the author's lists of corrections. The letters at the head of a page lead to the same section in the other language, and the printed page numbers in the margin lead to the same page. References to sections and formulas, the tables of contents and the page numbers in the indexes are links. An appendix gives a German–English glossary of 174 terms with references, a guide to Weber's notation, a table of the sections of the second editions that Volume III cites, and a list of the misprints of the print.

- The German keeps the spelling, the notation and the misprints of the print. A small circle marks a misprint and leads to the list.
- The English was read whole against the German, and the German was compared with the scans ([record of the proofreading](proofreading/README.md)).
- The readings were done by AI, and errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/weber-lehrbuch-der-algebra/issues).

## How it was made

The German text was transcribed from the Internet Archive scans
[lehrbuchderalgeb01weberich](https://archive.org/details/lehrbuchderalgeb01weberich),
[lehrbuchderalgeb02weberich](https://archive.org/details/lehrbuchderalgeb02weberich) and
[lehrbuchderalgeb03webe_0](https://archive.org/details/lehrbuchderalgeb03webe_0). Four pages that the scan of Volume II lacks were taken from the [Harvard copy](https://archive.org/details/lehrbuchderalge00unkngoog).

OpenAI GPT-5.6 Sol, working in Codex at reasoning effort ultra, and Anthropic Claude Fable 5 at effort max transcribed the text and translated it into English in August 2026. Claude Opus 5.5 at effort max added Volume III from p. 609 on and the front matter in October 2026. On 22 December 2026 Claude Opus 5.6 read and corrected the texts and made the figures, the glossary, the notation guide and the reader (efforts and scope in the [record of the proofreading](proofreading/README.md)).

**Maxim Leyenson** wrote out the German and English tables of contents of Volume III, all 201 sections with their pages, and sent them to this project ([issue #263](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues/263)). The transcribed contents were checked against them.

## Earlier files

The six files below are the versions of August to October 2026, one for each volume and language. **The reader supersedes them**; they do not have the corrections of 22 December 2026.

| Volume | German | English |
| --- | --- | --- |
| I (Braunschweig: Vieweg, 1895) | [PDF](pdf/Weber_Lehrbuch_der_Algebra_Band_I_German.pdf) · [LaTeX](tex/Weber_Lehrbuch_der_Algebra_Band_I_German.tex) | [PDF](pdf/Weber_Lehrbuch_der_Algebra_Band_I_English.pdf) · [LaTeX](tex/Weber_Lehrbuch_der_Algebra_Band_I_English.tex) |
| II (Braunschweig: Vieweg, 1896) | [PDF](pdf/Weber_Lehrbuch_der_Algebra_Band_II_German.pdf) · [LaTeX](tex/Weber_Lehrbuch_der_Algebra_Band_II_German.tex) | [PDF](pdf/Weber_Lehrbuch_der_Algebra_Band_II_English.pdf) · [LaTeX](tex/Weber_Lehrbuch_der_Algebra_Band_II_English.tex) |
| III: *Elliptische Funktionen und algebraische Zahlen*, 2nd edition (Braunschweig: Vieweg, 1908) | [PDF](pdf/Weber_Lehrbuch_der_Algebra_Band_III_German.pdf) · [LaTeX](tex/Weber_Lehrbuch_der_Algebra_Band_III_German.tex) | [PDF](pdf/Weber_Lehrbuch_der_Algebra_Band_III_English.pdf) · [LaTeX](tex/Weber_Lehrbuch_der_Algebra_Band_III_English.tex) |

## Other readings

[Three early German transcriptions](working-texts/weber.zip) overlap the text of the first volume. A file arranged by section has groups 1–6 and 8. Two other files are labelled by source ranges 1–400 and 1–686. They are useful for comparing an individual passage. For reading the book and following its pagination, use the German and English editions above. See the [catalogue of early texts](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/early) for related sources.

[An earlier English text of Volume II](working-texts/weber-II.zip) starts with the preface and reaches material labelled §194. It abridges some arguments. Compare the examples on reciprocal groups, the Lagrange resolvents and the passage from the tetrahedral to the icosahedral group with the German text.

## Sources

- `reader_german_english/source/`: the LaTeX of the reader; run pdfLaTeX on `main.tex` until the references settle. The figures are TikZ code in `figures.tex`.
- `sources/de/` and `sources/en/`: the texts, one LaTeX file for each printed page, with the corrections of 22 December 2026; `% !PRINTED n` gives the page of the original.
- `sources/front_matter/`: title pages, prefaces and tables of contents, in German and English.
- `sources/index/`: the indexes of Volumes II and III, the English ones in English alphabetical order.
- `sources/commands.tex`: the commands of the page files. `python sources/compile.py de b1` sets a plain PDF of a volume from them.
- `tex/` and `figures/`: the LaTeX of the earlier files and their pictures.

## Rights

Weber's text is in the public domain. The transcription, translation and typesetting are dedicated to the public
domain under [CC0 1.0](LICENSE).

---

[Sponsor this work](https://github.com/sponsors/KokunoYumeto)
