# PATH · preserving the frequency of a prescribed exchange

**Candidate for the path obligation.** With at most two fixed queries per labelling, a path on $k+3$ vertices always suffices. No compiler in this model can use at most $k+2$ at every sufficiently large size. The obstruction is a shortage of comparisons even when every graph fits into a suffix. This strengthens the [earlier existence result](../logic-path/result.md) at `07a08d8508a93024be3a53e7e99bbe3aa02a86b1`.

At size $u\ge2$, write $N=2^{u^2}$ for the number of labelled digraphs with loops allowed, and $k$ for the least integer with $k!\ge N$. The distance $\delta(E)$ is the fraction of bits that must change to make the full Boolean table constant on each relabelling orbit. The target test compares the directed path with first labels `1,2` and uniformly ordered suffix against its mate starting `2,1`. The program is zero outside the first ordered prefix and off exact paths. The compiler and size map use no source information beyond the charged answer bits. The claim is $`a\delta(E)\le p(E)\le b\delta(E)`$ for every table and every size with fixed $0\lt a\le b$, where $p$ is the conditional probability of unequal outputs.

| Question | Evidence |
|---|---|
| Why is a spare vertex enough? | [Use all ranks by balanced repetition](compiler.md) of graph and generator comparisons. The [permutation lists](generators.md) have absolute degree bound $D$, displacement bound $B$ and polynomial generation time in $u$. This gives $`1/(2DB)`$ and $4$ as the two constants. |
| Why is it sometimes necessary? | [Take complementary tables](necessity.md) to turn asymmetric tests into weighted cuts. Singletons bound the maximum degree. The components around a tree centroid then force a positive fractional excess of edges. The [prior factorial lemma](../logic-path/rounding.md#lemma-on-factorial-thresholds) at the revision above gives arbitrarily large sizes violating this condition at $k+2$. |
| When can the shorter path work? | [The exact criterion](slack.md#exact-threshold-for-a-set-of-sizes) on an unbounded set of sizes is that $k!/N$ have lower limit strictly above one there. Every fixed fractional excess $\eta\in(0,1]$ suffices eventually, with lower factor of order $\eta$ and absolute upper factor. Two disjoint blocks of loop patterns let the compiler index the sparse comparisons. |

The [strictly increasing size map](compiler.md#inclusive-bounds-and-the-clock) preserves both directions for every inclusive unary bound, including mixtures of the two lengths. The same program works for all bounds with fixed polynomial overhead and at most two nonadaptive calls at size $u$. A positive answer exhibits a disagreement and its mate is always zero. Among **all** orders of the $v$ vertices the acceptance probability is $`p/(v(v-1))`$ and the probability of change under the transposition is $`2p/(v(v-1))`$.

## Comparison and scope

* [Kassabov, Theorem 3](https://arxiv.org/pdf/math/0505624#page=3) supplies uniform symmetric-group expansion. [The implementation argument](generators.md#source-and-what-is-being-imported) uses the v1 bounds in Theorems 2.3 and 3.1, explicit ring coefficients and an elementary extension to arbitrary degrees. A point image takes polynomial time in the bit length of the degree. The compiler uses a full permutation of $u$ letters, with no enumeration of the group. The constants are large.
* Equality constraints on expanders and rounding to a majority are established techniques. Compare [Dinur, The PCP Theorem by Gap Amplification, Lemma 4.1 in this version](https://www.cs.toronto.edu/~toni/Courses/PCP/handouts/pcp-dinur.pdf#page=13), and [Dinur and Kaufman, Locally Testable Codes and Expanders](https://weizmann.elsevierpure.com/en/publications/locally-testable-codes-and-expanders/). Here invariant tables form a product of repetition codes with one bit per orbit. Their minimum relative distance is $1/N$ because there are singleton orbits. The two-query and factorial restrictions concern a particular distribution on tests of the existing entries, with no auxiliary coordinates.
* The program and academic searches covered group expansion, group invariance testing and both arXiv and journal identifiers for Kassabov. The local arXiv window reported 2026-12-25. The S2AG CS subset dated 2026-11-10 restricts citing years to 2020 onward and did not resolve the main paper for citation coverage. Legacy vectors were stale and Crossref coverage partial. Primary statements and web searches supplemented this search. The [published version](https://doi.org/10.1007/s00222-007-0065-y) is distinguished from the [preprint used for constants](https://arxiv.org/abs/math/0505624v1). Priority is open.

## Reproduction and review

Run the following from this directory.

```sh
python3 -B obstruction.py
python3 -B generators.py
python3 -B compiler.py
python3 -B slack_checks.py
```

From `lean/` run `lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-density/Cuts.lean` under pinned Lean 4.19.0. [Cuts.lean](Cuts.lean) checks complementary charges, the tree budget under incidence hypotheses, and the two projection estimates under the stated fibre, majority and commutation assumptions. Its seven axiom reports use only `propext` and, for six lemmas, `Quot.sound`. The external expansion estimates, factorial lemma and the graph-theoretic constructions have no such formal verification here.

**Next decision.** Seek an independent check of the factorial approximation, the generator implementation against the cited hypotheses and the grid charges for incomplete batches. The earlier predicate review did not cover these claims. A distinct direction would allow the swapped mate its own nonzero test and ask for the minimum length preserving density while still ruling out any path disagreement on invariant tables. The present lower bound needs zero outside the prescribed prefix to analyze each suffix alone. No bound on a compiler reading source code, general inspection algorithm or logical syntax follows.
