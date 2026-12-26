# Comparison with the pinned degree proof

**Agreement on (19)–(22).** This is the comparison made after preserving the [independent proof](independent.md) and [adverse test](freeze.md). The [original square argument](https://github.com/amcnamara/research-complexity/blob/72d60e643b30a47e719a36622f4df64427c180ee/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-rectangles/degree.md) is pinned at `72d60e643b30a47e719a36622f4df64427c180ee`. I read the file with `git show` and checked blob `dec368516f4f99384c5c83d36e8ed46d8eebe9f6` in tree `c2fe8aadb7749ecbef814c3a1be1d0f2b2e5531e`. The [model](https://github.com/amcnamara/research-complexity/blob/72d60e643b30a47e719a36622f4df64427c180ee/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-rectangles/matching.md) has independent Boolean cells. Its file matches the one cited by the pin. Only the exact degree question is under review.

## The lower bound in (19) and (20)

For $`n\ge2`$ the all-one board admits only row sources, so some row term is necessary. In bounding the degree after merging, a single designation for each remaining row term suffices. A term with several full rows keeps every other row in its multiplier. A full row conflicts with a zero column, and a checkerboard is impossible on nested inputs. Hence all contributions on those inputs with winning rows are counted once by the designated sum.

Averaging the decomposition over row permutations transports the labels even for coincident masks. On an input with $s$ full rows, the stabilizer is transitive on them, so each gets $`1/s`$. Without transporting the labels this inference can fail. For example a term fixing two full rows is invariant under their swap, although assigning it to the lower index both times would always put its weight on that same index.

On the slice in (20), the free second row lies between the two possible constant rows under inclusion. The first multiplier on the slice therefore has $`2n-2`$ variables and values prescribed by (20). As a separate coefficient check, first take the full difference across the second row. If $r$ of the remaining constant rows win, the answer is $`1/(r+2)-1/(r+1)`$. Taking the other differences gives

```math
\sum_{r=0}^{n-2}(-1)^{n-2-r}\binom{n-2}{r}
\left(\frac{1}{r+2}-\frac{1}{r+1}\right)
=\int_0^1(t-1)^{n-1}\,dt
=\frac{(-1)^{n-1}}{n}.
```

Thus the multiplier needs degree at least $`2n-2`$. Factoring out the designated row costs $n$ distinct cells. Substitution and multilinearization can only decrease degree, giving the stated $`3n-2`$. The single cell for $`n=1`$ is necessary, and its complementary indicators suffice. Averaging is valid after embedding integer coefficients into the reals. The independent proof avoids this division by testing all terms against one signed set, which also works in positive characteristic.

## The full-cube step in (21)

On a nested board without a full row, a largest row neighborhood omits a column. Nesting forces the entire column to be zero. The priorities in (21) select exactly one winner on that domain. They need not sum to one on an alternating board, as either two-by-two checkerboard shows.

For any simple cycle the indicator of a directed orientation expands with leading coefficient of magnitude one. Solving for its top monomial introduces only integers. All other ordinary monomials lose an edge. A directed cycle cannot occur on the nested domain. Indeed splitting at the chord three steps ahead either immediately yields a checkerboard or preserves a shorter directed cycle through the pivot. Each split uses the two possible answers with all existing literals retained.

The first reduction applies to the multiplier **on nested inputs only**. The designated vertex is absent there, so its forest has at most $`2n-2`$ edges. Put back the $n$ cells of the star. After conversion of either polarity to ordinary monomials, any descendant in the full-cube reduction of the discrepancy is still supported in that same star and forest. Removing the center leaves a forest, forcing every cycle through the center. A pivot there makes every new chord a cell already budgeted in the original star. This argument uses the original support even when a particular descendant lost star edges. Keep these directed products in the discrepancy. Its remaining forest part vanishes on every nested input.

For a stress case use the first row star and the four edges on the path from column one through row two, column two and row three to column three. A directed six-cycle through this path and row one costs six edges, with the seventh cell at row one and column two. The row-one pivot tests that seventh cell. Starting instead at row two and blindly testing the opposite chord adds the cell at row two and column three, making eight. This tests the expense of that choice even when a more careful rule could have stopped earlier.

## The last reduction in (22)

For a broken circuit in a forest of degree $d$, the smallest edge of its cycle is absent. In the difference of the two directed expansions the top coefficients cancel. Each monomial missing exactly one cycle edge occurs once with coefficient of magnitude one. After solving for the broken circuit, each other ordinary term of that same degree inserts the smallest edge and omits a larger one. The sum of indices decreases. Lower degrees take priority in this descent. Any further ordinary cycle reduction strictly lowers degree along its continuing branches.

The retained directed products have at most $`d+1`$ cells. Chord splitting on a cycle of length $`2k`$ adds at most $`k-2`$ further cells, hence at most $`(2n-1)+1+(n-2)=3n-2`$ overall. This later step does not require the earlier designated star. The additional cell accounts precisely for the missing edge.

For the remaining monomials take a largest surviving forest $F$ and join its components in decreasing edge order. Each comparison is constant or depends on the one bit at its first common component. A competing monomial must therefore use exactly one edge per join to have nonzero full difference. At the first different edge, the two earlier component paths are common, and every edge on those paths has a larger index than the current chosen edge. The cycle of the two alternative edges and these paths gives a broken circuit in the forest omitting the smaller alternative. This is impossible. The full difference thus isolates the coefficient of $F$ up to sign, including the empty forest when only the constant remains.

The order matters for this proof. Number the four edges of the second square from one through four in row-major order. Both $`\{1,2,3\}`$ and $`\{1,2,4\}`$ avoid the broken circuit $`\{2,3,4\}`$. Joining in increasing order for the first forest makes both monomials depend on all three bits, defeating isolation.

## Reproducible finite checks

The [post-comparison tests](controls.py) group the reciprocal finite difference by Hamming weights through side 64. They enumerate all simple cycles, both directions and every pivot through side four. They also test every forest against each broken circuit, every star with a forest off its center, and all choices of one edge per decreasing join for each forest with no broken circuit. The latter forests have the same count as the nested boards. The isolation test checks uniqueness directly.

| Side | Simple cycles | Forests | Forests without broken circuits | Star and cycle cases | Broken circuit replacements | Maximum charge in (22) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 2 | 2 | 0 | 0 | inapplicable |
| 2 | 1 | 15 | 14 | 4 | 1 | 4 |
| 3 | 15 | 328 | 230 | 396 | 132 | 7 |
| 4 | 204 | 16,145 | 6,902 | 46,368 | 17,796 | 10 |

These checks target individual proof obligations. The [independent program](check.py) uses different cubes to test the full static identity. The comparison found no discrepancy in the assigned equations. It gives no verdict on the separate mass lower bound or on the bit complexity estimates after (22).
