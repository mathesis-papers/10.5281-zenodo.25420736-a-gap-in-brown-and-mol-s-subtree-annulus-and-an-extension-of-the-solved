A gap in Brown and Mol's subtree annulus and an extension of the Solved Conjectures disproof
Haobo Ma and Wenlin Zhang (2026). CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0 or run pdflatex note.tex twice.
The bibliography is included in note.tex.

Run python3 verify.py with Python 3.8 or newer and its standard library.
The checker computes all 206 shifted coefficients in Proposition 5 and
checks the bounds (2537, 5225, 425) in thousandths and disk containment.
The circular root count follows by Rouché's theorem. The linked Lean
declaration BrownMol.conjecture42_false refutes the annulus conjecture.
The arguments for the gap, the disk of limit points and the real closure
are written proofs.
