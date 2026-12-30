# Priority of the small-image exponent

**The constant and the use of both factor ranks are earlier work.** For regular polygons, Theorem 4.2 and equation (15) in [the prior round of Holden's September 2026 submission](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/55163265143e2f2b180268b2693ea7d582065806/references/holden-nr01-2026-09-13/submitted/prior_round/NR01_rank_balance_partial.zip) already give $`\gamma=\log_2(27/4)/4`$ and a saving of half a logarithm. The [source locator and derivation](polygon.md) distinguish this unsigned report from the later finite-case manuscript. [Petkov, v1, Lemma 2.1](https://hexagonmath.org/pdf/2612.02365v1#page=4) and [the end of the proof of Theorem 1.3](https://hexagonmath.org/pdf/2612.02365v1#page=12) supply the passage to arbitrary polygons using positive weights and the polar. The proof there treats 30-gons. Its pairing step works for every polygon.

The [assigned estimate](../negative-winners/polarity.md) at `4cb5ab3928c775cc0931806366a393e3fc04393d` has a broader range. For **every** nonempty bounded affine image $P$ of a real lift with $a$ inequalities and free equations, put $`k=\dim P`$. Allow unbounded fibers and nonsimple extensions. The following are [deductions from the earlier proofs](images.md), with binary logs and $N$ counting nonempty faces including the whole image.

| Scope | Consequence |
|---|---|
| Every polygon | $`\log f_0(P)\le\gamma a-\tfrac12\log a+O(1)`$ |
| $`2\le k\le D`$, $`r=k-1`$ | $`\log N(P)\le\gamma a-\tfrac12\log a+\tfrac r2\log(1+a/r)+O(k)`$ |
| $`D=o(a)`$ | $`\log N(P)\le\gamma a+o(a)`$ including points and segments |

**First missing step.** The smaller of the two lifts could project to the polar, whose vertices need not count the desired vertices. Apply [Dewez, Gillis and Glineur, Lemma 3.1](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=7) to complementary face dimensions on both sides of **one** slack factorization. To retain the exact dimensions of a prescribed bounded extension one can instead use [Fiorini et al., §2.2](https://arxiv.org/pdf/1111.0444v2#page=5) with every vertex of that extension. I found no explicit earlier theorem stating the general asymptotic above. Priority for that formulation remains open. This comparison gives no independent verdict.

**A consequence without a wall hypothesis.** In the [earlier face conversion, (1)–(2)](../count-prior/lifts.md) at `fd18fb0ad494b1e28d647c5bd72ee58fbcee4774` take $`A+Q=R`$, $`L=\log_2 N(A)`$ and $`L/D\to\infty`$. For any $b$-inequality lift of $R$, face recovery gives $`L\le\log_2 N(R)\le b`$ by counting tight sets in the lift. Thus $`D=o(b)`$, so the table gives $`b\ge(1-o(1))L/\gamma`$. This improves the coefficient in the one-sided conversion.

**Effect on the budget.** For the exact identity $`C_n+Q=R`$ in dimension $`D=n(n+1)/2`$, take any redesign, a negative lift with $a$ inequalities and a positive lift with $b$. Assume [the positive wall bound, (2)](../../reports/2026-12-30-060827-wall-cost.md#positive-inequality-cost) at `729aa48d4576ab3ba5e43497f0b6244b46152ebc` and at most $`2^{O(D)}`$ active basis cones per witnessing edge on one wall. Write $`\varphi=(1+\sqrt5)/2`$. At the old golden-ratio threshold the [assigned substitution, (5)](../negative-winners/polarity.md#consequence-on-one-correlation-wall) gives

```math
a\le \frac{D\log D}{2\log\varphi}+O(D)
\quad\Longrightarrow\quad
b=\Omega\left(\frac{D^{2-\gamma/\log\varphi}}{\log D}\right),
\qquad 2-\gamma/\log\varphi=1.007951\ldots .
```

This conditional power gain over linear cost comes from applying the earlier rate. The added polynomial saving in the shadow count makes no further change to this power. The count retains full tied faces and supplies no bound on positive basis multiplicity or new charge on a physical maximum. The circuit convention still counts each such maximum once under sharing.

**Next decision.** [The paired numerical tests](limits.md) admit the rate $`\gamma`$ even with every flag count and growing $`k=o(a)`$. They do not establish realizability. A stronger exponent would need a further restriction, for example on how many faces can survive one projection simultaneously. For $`k=\Theta(a)`$ there are actual projections above that rate. See [coverage and replay](coverage.md) for source versions and verification limits.
