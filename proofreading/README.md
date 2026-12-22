# Proofreading of the texts, 22 December 2026

All comparisons were made by AI: by one reader, Claude Opus 5.6 (Anthropic) at effort extra high, and by two sessions of Claude Opus 5.6 at effort max, which judged the findings, corrected the texts, and made the figures, the glossary and the reader.

- German: the words of all three volumes were compared by program with two separate machine readings of the scans. The emphasis (spaced letters), the numbers of the formulas and the joins of the pages were taken from the scans. The first 153 pages of Volume I were read whole against the print.
- Letters in formulas: all 186,163 were compared with the print by their shape; a test with 1,467 planted errors showed 1,454 of them. In the order of the work, 160 Fraktur or script letters, 185 zetas and 20 other letters were corrected.
- Tables: the formulas of Tables I to V of Volume III and the 105 class invariants of Table VI were recomputed.
- English: 2202 of 2,202 pages read whole against the German, page by page.
- From the page files to the reader: a program compared every word, command and figure. Every printed page is marked once in each language.
- References: about 6,030 formula numbers and 2,520 section numbers in each language are links. A program compared every reference with its target; the doubtful ones were read one by one.
- Figures: the 30 figures are redrawn in TikZ and were laid over the scan for comparison.

Files:

- [changes_german.tsv](changes_german.tsv), 2572 rows, and [changes_english.tsv](changes_english.tsv), 3368 rows: the changes made to the texts on 22 December 2026.
- [misprints_of_the_print.tsv](misprints_of_the_print.tsv), 685 rows: misprints of the print. They stay in the text, are marked there with a small circle, and are listed in the appendix of the reader.
- [glossary.tsv](glossary.tsv), 174 terms with the page where Weber uses them and a work in English for each.
- [sections_of_the_second_editions.tsv](sections_of_the_second_editions.tsv): Volume III cites Volumes I and II by the sections of their second editions; this table gives the sections of the first editions.
