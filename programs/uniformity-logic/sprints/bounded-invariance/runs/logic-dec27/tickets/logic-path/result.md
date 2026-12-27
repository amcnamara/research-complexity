# PATH return · bounded disagreement on one directed path

**Obligation `path`.** The [permutation-matrix extension](path.md#checking-the-original-extension) works with row and column checks. For labelled digraphs with loops, one can use a single path program for every unary bound, make it zero off directed paths, and witness every positive by swapping names 1 and 2 in the first two positions. A path inspector and a digraph inspector translate in both directions with polynomial time per fixed description. The translation requires no procedure for finding the inspector’s exponent.

## Size and access

Let $`N=2^{u^2}`$ count matrices at size $u$ and $`k=\min\{l\ge0:l!\ge N\}`$. Reserve the first two names and rank the remaining permutation. The following costs differ in what the decoder must recover and whether it can query the source.

| Requirement | Finding |
|---|---|
| [Recover every graph and permutation](path.md#using-the-full-permutation-of-a-suffix) | At a single length with fixed prefix `1,2` the exact minimum is $`2+\min\{l\ge0:l!\ge N u!\}`$. |
| [Recover every graph](path.md#using-the-full-permutation-of-a-suffix) | Exactly $k+2$ vertices under the same convention. The program can test adjacent generators itself. This is asymptotic to $`u^2/(2\log_2 u)`$ vertices. |
| [Source available only by queries](exchange.md) | One query per path labelling forces at least $(N-4)/u!$ lengths for $u\ge2$. Two fixed queries suffice with polynomial size. At $u=12$ the optimum for two is 39 vertices, allowing shorter lengths. |
| [Query cost of saving vertices](rounding.md) | Saving $s\ge1$ vertices from $k+2$ for all sufficiently large sizes requires $`\limsup q(u)/k^s\ge1`$. A fixed nonadaptive compiler for each $s$ attains equality. |

For the query bounds the compiler learns only the requested answer bits. Both orientations can compute. A [cyclic assignment of comparisons](blocks.md) first uses one adaptive branch. [Sorting the diagonal](groups.md) lets the compiler index sets of relabellings and check adjacent swaps inside the sorted blocks. Giving each orientation one branch then removes adaptation. Requiring zero outside the prefix `1,2` would cost an extra vertex infinitely often at a fixed query cap. If only designated pairs matter and arbitrary differences at the same length are permitted even on invariant sources, the one-query obstruction fails. The distinction is necessary.

**Verification.** The [opening CHECK](../../results/logic-check-path.json) at `f723814c0a84eacce9954c19c6f286c8179c73e3` concerns the predicate statement alone. The extensions here are candidates for separate review. [Lean](Blocks.lean) checks the cyclic test, transcript bound and degree bound for simultaneous equality of pairs of trees. The graph reductions and factorial approximation are hand proofs. Run these controls from this directory, then follow the [Lean command](blocks.md#formal-coverage).

```sh
python3 -B encoding.py
python3 -B groups.py
python3 -B exchange.py
python3 -B rounding.py
```

**Comparison.** [Chen and Flum, 2010](https://doi.org/10.1007/978-3-642-14162-1_27), [author version](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf), Theorem 7 and Remark 9, and [Chen, Flum and Müller, 2022](https://bulletin.eatcs.org/index.php/beatcs/article/view/738), [author PDF pp. 6–7](https://basics.sjtu.edu.cn/~chen/papers/EATCS.pdf#page=6), already encode relations and assignments through order. [Bednarczyk, Kojelis and Szymański, 2026 preprint](https://arxiv.org/abs/2610.20937v1) also use adjacent swaps. The point here is the cost of an exact translation onto one isomorphism type at each size with a prescribed witness. Classical permutation ranking, decision-tree degree and Fourier estimates are used as tools. No external theorem is required to infer the stated bounds.

Search covered the program index, semantic matches, academic titles and selected citation links for order invariance, permutation ranking, nondeterministic queries and adaptive testing. The local S2AG CS subset is dated 2026-11-10 with citing years from 2020. The local arXiv window reported 2026-12-25. The graph had stale legacy vectors and no resolved citation record for the [CCC 2017 comparison](https://doi.org/10.4230/LIPIcs.CCC.2017.27). Primary versions and a web search supplemented these partial indexes. No priority finding follows.

**Next decision.** A fresh check should challenge the exchange lower bound when both mates can compute and the rounding lemma for the sharp constant. The first missing implication for a decision lower bound is control of a compiler or inspector that reads the source description. No such control, logical expressibility restriction or complexity separation is asserted.
