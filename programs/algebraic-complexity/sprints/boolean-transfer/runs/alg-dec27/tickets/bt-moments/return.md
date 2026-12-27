# Individual sparse moments rule out linear excess for growing caps in the band model

**GRID · formal · candidate · 27 December 2026 UTC.** The small-support alternative holds. At $`h=\lfloor Cm\rfloor`$ for every fixed $`C\gt1`$, as $`m,k,Q\to\infty`$, a single binary linear combination of $`T=Q^{o(m)}`$ joint Boolean settings meets [all the individual moment conditions (1)](interpolation.md#moment-problem). This gives the requested saving for every fixed $`0\lt\delta\lt1`$. All settings are chosen in advance. The intermediate moments can depend on the labels.

## Why this changes the grid conclusion

* The [summed permutation tests](https://github.com/amcnamara/research-complexity/blob/c220d4cf99d232aae9a4e7c17018c897c508848c/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-permuted/return.md) could be passed by a circuit that errs on a sparse input. Here the sparse promise fixes each coefficient separately by subset inversion. This allows an asymmetric choice of the intermediate moments, where the [earlier symmetric obstruction (8)](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/moments.md#bound) does not apply.
* [Branching, (10)–(16)](branching.md). Encode each label by a path of length $b$ with $`b^b\le k`$ maximal. Accept supports with at most $b$ occupied children per prefix. A violation consumes at least $b$ units of excess, summed over **all** tree levels. Expand over sets of at most $`\lfloor h/b\rfloor`$ violations. Child tests use binary subset sums and their products are implemented by intersections of settings. The rule counts actual evaluations, with no polynomial size claim.
* [Grid, (17)–(26)](grid.md). On a grid of side $r$ and area $`d=r^2`$, let $m$ now count separated paths and use all $p$ internal vertices as independent seams. The same rule and $`2^d`$ blanking masks work for every terminal pair. They recover an identity of rank $`Q^m`$. Each common setting and mask contributes rank at most the summed extension dimension $R$. Thus $`Q^m\le 2^d R T`$. Tying all internal tables per path instead would require budgeting up to $`h+p-m`$.
* This applies to a binary arithmetic DAG with reuse whose output on the **whole cube** is a sum of projected products of factors on bounded row or column intervals. The two orientations may mix within a product. Agreement with grid parity is required only up to $k$ enabled entries per table, including blanks. Take $h$ to be degree after cancellation minus $d$. For fixed span $L$, polynomial $R$ in $dQ$ and $`k\to\infty`$ below $Q$, one needs $`h=\Omega_L(d\log k/\log\log k)`$. At linear excess one needs $`R\ge Q^{m-o(d)}`$ with $`m=\Omega_L(d)`$. For $`k\ge Q`$ the direct test already forces $`R\ge Q^m`$ at any degree. No bound on local table ranks is needed.
* [Unordered counting, (24)–(25)](grid.md#removing-the-large-alphabet-hypothesis-in-the-lower-bound) absorbs the seam count into $`\exp(p)`$. The suggested extra constraint $`b^2\le\log_2 Q`$ is unnecessary. The lower bound works for polynomial alphabets and even for arbitrarily slow growth. The [fixed-cap upper construction](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/circuit.md) retains its original large-alphabet assumption. The [moving-gap bound](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/gap.md) remains useful for large caps.
* [Center application, (27)](transfer.md). The [pinned read-once identity](https://github.com/amcnamara/research-complexity/blob/ad2d6e84826f42988efd51798b46927916a0ebea/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-restriction/Projection.lean) gives a conditional receiving case. A successful substitution must preserve bounded band span and the agreement domain must include its fixed background. The read-once statement alone guarantees neither condition. The proof gives no unrestricted circuit lower bound.

## What the support bounds do and do not decide

[Thresholds and interpolation, (2)–(9)](interpolation.md) prove the proposed divisibility control. The threshold degree is at least $`\min(m,h-k+1)`$. Combining sparse and nearly full settings still gives exponent at most $`(C/2+o(1))m`$ in the original large alphabet, useful already for $`1\lt C\lt2`$ even with symmetric intermediate moments. Thus the formal degree control alone cannot price the evaluation support.

[Unions and adaptation, (28)–(32)](limits.md) give a complementary lower bound on **arbitrary** support. At the same linear excess, if $`k(\log k)^2=o(m)`$ and $`\log k=o(\log Q)`$, the minimum support has $`\log_Q T_*\ge (2-o(1))h/(\log_2 k)^2`$. Each union step keeps full witnesses of nonzero moments while projecting onto half the active seams. The exact rate between this bound and (16) in the large alphabet remains open.

For point evaluations on the linear space spanned by the prescribed singleton and forbidden monomials, every exact deterministic adaptive procedure uses at least $`T_*`$ settings on every transcript. At worst-case error $`\epsilon\lt1/2`$ the maximum expected cost is at least $`(1-2\epsilon)T_*`$. This does not cover free access to entire cap functionals or a narrower nonlinear input promise.

**Next decision.** For a stronger grid result, test a replacement for the whole-cube rank bound in (22). In particular, can a common restriction force low terminal rank at the actual intersected masks in (13), including their blanked versions, without requiring the global representation (17)? Agreement on sparse inputs alone gives no such control at dense masks. Improving the exponent in (32) is a separate support question.

## Prior work and scope of the evidence

The arguments here are self-contained. Independent mathematical review and priority remain open.

* [Flinth and coauthors, Definition 1 and Remark 1](https://research.chalmers.se/publication/528024/file/528024_Fulltext.pdf#page=3) describe nested sparsity and its multilevel extension. We use this family to choose **free** moments. The excess identity, binary mask realization and simultaneous terminal rank charge are the additional steps.
* [Chen and Schwab, report 2014-36, equations (3.3) and (3.8)](https://www.sam.math.ethz.ch/sam_reports/reports_final/reports2014/2014-36_fp.pdf#page=11) give the sparse tensor interpolation pattern. The finite binary weight basis and its support count in (4)–(9) are proved here.
* Compare the moment matrix rank bound in [Fialkow and Petrović, Theorem 1.1](https://www.cs.newpaltz.edu/~fialkowl/files/cubature.pdf#page=2) in the real cubature setting. [Golovnev, Regev and Weinstein, Lemma 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol081-approx-random2017/LIPIcs.APPROX-RANDOM.2017.46/LIPIcs.APPROX-RANDOM.2017.46.pdf#page=8) bound the number of nonzeros in a matrix with nonzero diagonal in terms of rank. In (28)–(31) we give a direct random-order argument and iterate it on overlapping Boolean supports.

Searches covered the program, historical and public indices, Boolean cubature, binary designs, sparse interpolation, hierarchical sparsity and minrank. Local historical and DOI vectors had freshness gaps. The academic graph reported S2AG CS through 10 November 2026, arXiv metadata through 25 December and Crossref links from July. Reference and citation checks used both arXiv and publication identifiers for the hierarchical measurements and minrank papers. The former had 42 indexed S2AG references, the latter none. The graph did not resolve S2AG records for the Chen–Schwab and Fialkow–Petrović journal identifiers. These are coverage limits.

## Verification

[Tree.lean](Tree.lean) uses Lean 4.19.0 with Std. In `LabelTree`, `price` and `capacity` bound the number of violations and leaves for valid layer lists. `localTest` checks the recursive child-mask XOR. `exactSum`, `seam` and `joint` check the truncated expansion on flags, including normalization and rejection under the cap and budget hypotheses. Reported axioms are `propext` and `Quot.sound` for `price` and `exactSum`, and additionally `Classical.choice` for the other four. [The center replay](transfer.md#what-the-supplied-lemma-guarantees) records its own revision, premises and axioms. Encoding supports into these lists, intersecting masks, counting actual settings, interpolation, grid geometry, rank and adaptation are hand arguments.

Run from the repository root.

```sh
t=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments
for name in orbits branching grid limits
do
    python3 -B "$t/$name.py"
done
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$t/Tree.lean")
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```

* [Interpolation](orbits.py) checks 702 prefix systems, 33,160 choices of threshold profiles and 99,224 individual moments across six exhaustive small cases.
* [Branching](branching.py) checks 179,862 individual moments in six exhaustive cases and 961 further tests, including a nested violation. It distinguishes equal-size supports and detects the error from omitting a necessary intersection.
* [Grid](grid.py) checks 1,536 geometries and 180 unordered counts. A three-by-three example recovers rank nine using 1,849 independent settings. Omitting blanks or tying the internal tables at unchanged budget leaves distinct errors. The adjusted tied rule recovers the identity.
* [Support and adaptation](limits.py) checks 4,165 binary matrices with nonzero diagonal through side four, four families of nonzero moments with witnesses and four small recovery spaces. Every one of the 1,784 fibers below the optimum evaluation cost has balanced target bit. These finite checks include cases outside the asymptotic regime.
