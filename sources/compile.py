"""A plain PDF of one volume from the page files.
usage: python sources/compile.py de|en b1|b2|b3
The PDF is written to sources/build/. It has no links, drawings or contents; the reader in reader_german_english/ has them."""
import pathlib, subprocess, sys

lang, band = sys.argv[1:3]
here = pathlib.Path(__file__).resolve().parent
out = here / "build"
out.mkdir(exist_ok=True)
name = f"weber_{band}_{lang}"
pages = sorted((here / lang / band).glob("*.tex"))
body = "".join(f"\\input{{{lang}/{band}/{p.name}}}\n" for p in pages)
text = "\\input{preamble.tex}\n\\begin{document}\n" + ("\\selectlanguage{ngerman}\n" if lang == "de" else "") + body + "\\end{document}\n"
(here / f"{name}.tex").write_text(text, encoding="utf-8")
subprocess.run(["pdflatex", "-interaction=nonstopmode", f"-output-directory={out.name}", f"{name}.tex"], cwd=here, stdout=subprocess.DEVNULL)
(here / f"{name}.tex").unlink()
log = (out / f"{name}.log").read_text(encoding="latin-1")
print(f"{out / (name + '.pdf')}: {log.count(chr(10) + '! ')} errors")
