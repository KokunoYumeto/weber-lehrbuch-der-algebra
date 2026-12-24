# Proofreading of the texts, 22 to 24 December 2026

All comparisons were made by AI. The model was Claude Opus 5.6 (Anthropic), at the effort named with each step.

## The German

- The words of all three volumes were compared by program with two separate machine readings of the scans. The emphasis (spaced letters), the numbers of the formulas and the joins of the pages were taken from the scans (effort max).
- The first 153 pages of Volume I were read whole against the print (effort extra high).
- All 186,163 letters in formulas were compared with the print by their shape; a test with 1,467 planted errors showed 1,454 of them. In the order of the work, 160 Fraktur or script letters, 185 zetas and 20 other letters were corrected (effort max).
- Sixty other pages, drawn at random, were read sign by sign beside the scans by four readers (effort high). They found all 33 errors that had been planted there as a test, and of our own only a comma too many.
- The formulas of Tables I to V of Volume III and the 105 class invariants of Table VI were recomputed.
- The 30 figures are redrawn in TikZ and were laid over the scan for comparison.

## The English

- The first English (August 2026) was read whole against the German on 22 December, and corrected.
- The English of 24 December was made anew from the German by OpenAI's GPT-6.2 Sol at reasoning effort max. Twenty-two readers (Claude Opus 5.6 at effort high) read all of it beside the German, 10,697 paragraphs. They found 148 of the 154 changes of meaning that had been planted there as a test. Some 220 corrections followed, about a dozen of them of the meaning.
- Programs compared the formulas, the numbers, the notes and the references of the two languages.

## The reader

- A program compared every word, command and figure of the reader with the page files. Every printed page is marked once in each language.
- About 6,030 formula numbers and 2,520 section numbers in each language are links. A program compared every reference with its target; the doubtful ones were read one by one.

## Still open

In §§ 136 to 152 of Volume III eleven places were questioned that are not worked out yet. German and English keep Weber's reading there.

## Files

- [misprints_of_the_print.tsv](misprints_of_the_print.tsv), 961 rows: misprints of the print, with reasons. The German keeps them, the English has what is meant; a small circle marks them, and the appendix of the reader lists them.
- [glossary.tsv](glossary.tsv), 179 terms with the page where Weber uses them and a work in English for each.
- [sections_of_the_second_editions.tsv](sections_of_the_second_editions.tsv): Volume III cites Volumes I and II by the sections of their second editions; this table gives the sections of the first editions.
- [changes_german.tsv](changes_german.tsv), 2578 rows: the changes made to the German on 22 and 24 December 2026.
- [changes_english.tsv](changes_english.tsv), 3368 rows: the changes made to the first English on 22 December 2026.
