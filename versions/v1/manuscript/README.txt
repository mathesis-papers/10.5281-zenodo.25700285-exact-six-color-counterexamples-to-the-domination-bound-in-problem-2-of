Exact six-color counterexamples to the domination bound in Problem 2 of Babu, Brešar, Lakshmanan S and Samadi
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using tectonic note.tex or run pdflatex note.tex twice.
Run python3 verify.py with assertions enabled (Python 3.9+, standard library).
The checker computes domination numbers, tests all same-color pairs in
the path, Heawood graph and product, and computes the clique number of
the product square by exhaustive recursion. The expected values are
1 and 4 for domination, 7 for the clique number and 6 colors against 8.
It also tests Figure 1 of Babu and coauthors (domination number 4) and
array side lengths 2, 3 and 4 (domination numbers 2, 4 and 6).
Theorem 1 and the array formulas are proved in the text. The Lean
declaration result linked on page 3 proves the negative answer using
the path and Heawood graph.
