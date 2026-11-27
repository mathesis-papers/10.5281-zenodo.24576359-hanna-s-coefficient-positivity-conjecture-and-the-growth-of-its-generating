# Hanna's coefficient-positivity conjecture and the growth of its generating function

The note proves existence and uniqueness of the normalized formal power series
for A382316, strict positivity and integrality of its coefficients of positive
degree, and the dyadic expansion in OEIS FORMULA (2). It also gives the
radius of convergence and two-sided bounds on radial and cumulative
coefficient growth.

## Build

Run `tectonic note.tex` with Tectonic 0.17.0, or run `pdflatex note.tex` twice.
The bibliography is included in `note.tex`.

## Proof and finite check

[`HannaA382316CoefficientPositivity.result`](https://github.com/the-omega-institute/trureturing/blob/8a9173761a0a8ce40a4238793b5c18e452f76446/D5/S1/Recurrence/Invariants/HannaA382316CoefficientPositivity.lean#L265)
proves existence over the rationals and nonnegativity for every normalized
solution. The written proof also establishes uniqueness, strict positivity,
integrality, the dyadic expansion, and the analytic results.

Download [the OEIS table](https://oeis.org/A382316/b382316.txt) and run
`python3 verify.py b382316.txt` with Python 3.10 or newer. The script compares
two exact integer recursions: equations (3)–(4) of the note and coefficient
extraction from the denominator-cleared normalized equation. It compares
both coefficient lists to the table for the full range 1 through 1030.

`examples.json` transcribes the decimal prefixes in the SPECIFIC VALUES
subsection of [OEIS A382316](https://oeis.org/A382316/internal), revision 11.
For a rational argument $x$ with $|x|<r=7/8$, the omitted terms after
degree $N$ have absolute sum at most $A(r)(|x|/r)^{N+1}$. The script bounds
$A(r)$ by the two-series identities and the small-argument bounds in the
note. It adds this tail bound to a rational interval for the degree-$1030$
polynomial, certifying 20 value prefixes and opposite signs at the endpoints
of 12 root brackets. The nine positive roots are unique by the note's
monotonicity result. The three negative brackets certify existence only.

The note is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
