# The replacement can even use subexponential covers

Use $`N=B+w+1`$ and the hypotheses of [the one-pair reduction](proof.md). For absolute constants $`C,c\gt0`$, either $`S_0(f)\le C N^4`$ directly or the reduction gives a source with parameter $`N_*=B_*+2w+1\le C N^4`$, one designated pair, and at most one missed prime. **Every** one-NOT redesign after that identification, with binary size $`B'`$ and maximum individual default rectangle count $`w'\ge1`$, satisfies

```math
S_0(f)\le C N^4+B'
\qquad\text{or}\qquad
w'\ge 2^{cN_*}. \qquad (11)
```

The pair is read once per member. In particular universal polynomial positive size on the original source class is equivalent even to polynomial binary size and $`2^{o(N_*)}`$ rectangles per default matrix after a single identification on that class. Use a common size polynomial and common sublinear bound on the base-two logarithm of the count. This weakens the needed stability hypothesis. With a common polynomial $p$ for both prices, the conclusion strengthens (1) to $`C N^4+p(C N^4)`$ for all sufficiently large $N$. The supplied parameter grows in this reduction. Bounded $N$ costs only a constant by the input count and truth-table expansion.

## Proof of the cost alternative

Obtain $h$ as in [equations (9)–(10)](proof.md#restoring-the-child-columns) with $`n=O(N^2)`$ raw inputs. Keep both selectors and all replacements of leaves. Change just the graph carrying the edge labels. Take $`r=\Theta(N^4)`$ vertices with $`r\ge 80(2n+1)`$ and sufficiently large in absolute terms. Use the simple union of two paths with at least $`r/20`$ crossing edges at every cut having each side of size at least $`r/3`$.

Here is the [two-path argument](https://github.com/amcnamara/research-complexity/blob/91f4257d4dbf29a4b5ed9284020b743333d289f8/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/price.md) for existence. Along a random spanning path the side indicators of a fixed balanced cut are uniform at their weight. With $`H_2`$ binary entropy, there are at most $`2^{1+r H_2(1/20)}`$ strings with at most $`r/20`$ transitions. Choose the first bit and the transition positions, bounding the binomial sum by giving those positions independent probability $`1/20`$. Each set of at most $`r/20`$ positions among $r$ has probability at least $`2^{-r H_2(1/20)}`$. The denominator at the fixed weight $j$ is at least $`2^{r H_2(1/3)}/(r+1)`$ since $j$ is a mode for the binomial of parameter $`j/r`$. The entropy difference is greater than $`1/2`$. Square the probability bound for independent paths and sum over at most $`2^r`$ cuts. The result tends to zero. One path crossing often enough suffices even after dropping duplicate edges. Fix such a union nonuniformly.

Degree at most four keeps the port tests at $`O(r)`$ gates. The proof-language argument uses only positive occupancy and conflict selectors with actual proofs. The same one-miss bound and width $`2w`$ hold. The source has at least $r$ gates from occupancy alone with the indicated syntax. In particular $`r\le N_*\le C_1 r`$ for an absolute constant $`C_1`$.

Apply the replacement-guard restrictions and [edge agreement argument](proof.md#one-pair-and-arbitrary-replacement-guards) unchanged, weighting by distinct vertices. In the counting case each group now fixes at least $`r/20`$ independent bits. Hence either $`S_0(h)\le B'`$ directly or $`B'w'\ge 2^{r/20-n}`$. If $`B'\ge 2^{n+1}`$, positive cofactoring already gives the direct conclusion. Otherwise in the counting case

```math
w'\gt 2^{r/20-2n-1}\ge 2^{r/40}\ge 2^{N_*/(40C_1)}.
```

In the direct case recover $f$ at the additional cost of $`C_0`$ and one OR. This proves (11). No family with a large left side is presumed. The two-path estimate concerns the number of crossing **edges**, and the edge labels supply the independent bits counted here. This use of the graph does not depend on the size lower bound discussed separately in the historical price note.
