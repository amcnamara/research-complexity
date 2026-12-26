# Short winning certificates obstruct a transfer by restricted correlation

**For HOST, family obligation.** A recent signed depth-three bound has more than enough exponent if its hard input can be embedded at a constant-density anchor. Its hard restrictions fail a necessary test for any embedding by constants and signed literals, including paired encodings. Even when the winning mass retained is small, the loss on losers exceeds what the monochromatic cover argument can afford. This is an obstruction to a method. It supplies no upper bound for the seed predicate on its two promises.

## Target and two errors

Use [the assigned promises](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md) and [fixed K3 seed](https://github.com/amcnamara/research-complexity/blob/0a3542eac97431ea3b2077803bd224a41a102316/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation/result.md#common-target-and-price). All logarithms are binary. Write $`L=\log n`$, $`\ell=\log L`$. The field size $m$ is the least prime at least $`L^2\ell^3`$. Each eligible image is the set of at least $`\lceil k/2\rceil`$ values taken on the first $k$ field points by a polynomial of degree less than $c$, with the fixed $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log m)`$. The seed $h$ accepts exactly sets containing some eligible image.

Choose an actual anchor $`p\in[m/32,m/16]`$. Write $`B=\lceil 2k/\log\ell\rceil+\lfloor L/\ell^6\rfloor`$. At weight $p$ the required winners $P$ are seed-true sets with a single deletion to false. Required losers $N$ are seed-false sets missing at most $B$ entries of some eligible image. All other answers are free.

Let $`g:\{0,1\}^r\to\{-1,1\}`$ be a hard source, with positive sign indicating the side to be accepted. A fixed embedding $`\pi`$ outputs $m$ bits. Define absolute masses under the uniform data law by

```math
\alpha=\Pr[g=1,\ \pi(x)\in P],\qquad
\beta=\Pr[g=-1,\ \pi(x)\notin N].
```

Thus the missed positive mass is $`\Pr[g=1]-\alpha`$. Count the full negative loss, including negative inputs sent to the wrong weight, far losers or nonpivotal winners. No inference is available there from the promises alone. Under signed literal substitutions an OR of CNFs of total literal count $S$ still has count at most $S$ after simplification. Use $S\ge1$ as a budget. After dropping identically false terms there are at most $S$ terms and at most $S$ nonempty clauses. An identically true OR can be replaced by one empty conjunction. Every such pulled-back separator accepts positive mass at least $`\alpha`$ and negative mass at most $`\beta`$.

## The lower bound one would get

Let $`\kappa_W(g)`$ be the maximum of $`|\mathbb E[gH]|`$ over Boolean signed CNFs with bottom clause width at most $W$, including the constant one. No clause count is charged in this maximum. Dropping all clauses longer than $W$ from a term $i$ creates at most $`s_i2^{-W}`$ extra mass, where $`s_i`$ counts its original clauses. Each clause uses distinct variables after simplification. Every term separately paid at most $`\beta`$ negative mass before dropping clauses. Summing over the OR therefore gives

```math
\alpha\le S\left(\kappa_W(g)+\beta+2^{-W}\right).
\qquad (1)
```

This is the direct literal-count version of [Li and Zhong v1, Section 6, Lemma 6.1](https://arxiv.org/pdf/2610.27127v1#page=14), with explicit sign losses. Overlap among accepting terms is why the full negative loss is charged to **each** term. For an exact comparison the source proof uses zero loss and permits either output orientation. Here the output OR is fixed.

Now use [their Section 3, Lemmas 3.1–3.2](https://arxiv.org/pdf/2610.27127v1#page=8). For integers $`1\le b\le W`$ take a random restriction $`\rho`$ independently leaving each data bit free with probability $`\theta=b/(64W)`$, otherwise fixing it to a fair bit. Suppose $`\kappa_b(g_\rho)\le\gamma`$ except with probability at most $`\Delta`$. Then $`\kappa_W(g)\le\gamma+\Delta`$. This uses the expected mass lemma with no outer restriction. Thus the lower bound on $S$ furnished by these estimates for $`\alpha\gt0`$ is

```math
R=\frac{\alpha}{\gamma+\Delta+\beta+2^{-W}}.
\qquad (2)
```

To exclude every fixed power of $n$ by this test along a subsequence requires $`\log R=\omega(L)`$. The retained positive mass may be small, but the missed negative mass must then be still smaller by a superpolynomial factor. This quantifier comes from (1), without positing any error tolerance for the actual seed source.

## A necessary inequality for the embedding

Suppose every retained positive has a certificate of size at most $C$ forcing $`F=h\circ\pi`$ to be true on the whole corresponding subcube. **The certificate need not force the promise.** For constants and signed literals one can take $C=k$. Pick one contained witness and fix the data bits that its at most $k$ occurrences read. Repetition, shared positions and opposite signs pose no problem since the certificate comes from one realized input. More generally if each required high coordinate can be forced by at most $d$ input bits, use $C=kd$. A nonlinear map also needs a separate proof that the separator pulls back at the claimed depth and cost.

The following inequality is independent of the depth-three theorem.

```math
\alpha(1-\theta)^C
\le \mathbb E_\rho\left|\mathbb E[g_\rho]\right|+\beta
\le \gamma+\Delta+\beta.
\qquad (3)
```

Draw a uniform full word and a separate live mask. Keep its bits outside that mask. Each retained positive contributes with probability at least $`(1-\theta)^C`$ to a restriction fixing all of its chosen certificate. On any restriction with such a contribution, **every** completion is seed-true. Every negative completion therefore belongs to the lost negative mass. Within this restriction the fraction of contributing positives is at most the absolute signed imbalance plus the fraction of lost negatives. On other restrictions the same inequality is trivial. Average, using uniformity of the completions given the fixed bits. The second inequality holds since the constant-one test is a CNF of width $b$. Only this one test is needed to find the failure.

Equivalently, if $`\gamma+\Delta`$ is small then the negative loss must obey

```math
\beta\ge\alpha(1-\theta)^C-\gamma-\Delta.
```

This pays for an arbitrary choice of answers off the two promises. It uses no claim that a nonpivotal true word has to be accepted.

### Arbitrary weights and fixed-size live masks

For nonnegative masses $u,v$ on a finite input set and any partition into fibers $A$, define its imbalance as $`\sum_A|u(A)-v(A)|`$. Let winners be a submass of $u$ and charge as loss a submass of $v$ containing every negative in a fiber forced true by a winner. If each winner forces such a fiber with probability at least $z$ over the partition, then

```math
z\cdot\text{winner mass}
\le\mathbb E\sum_A|u(A)-v(A)|+\text{loss}.
\qquad (4)
```

In a contributing fiber the detected winner mass is at most $`u(A)\le|u(A)-v(A)|+v(A)`$. Sum and average. This form covers unbalanced or omitted examples without treating the mass bound of the source paper as valid for unbounded densities. For the uniform law $u,v$ are its two sign parts, and the expected sum in (4) is the middle imbalance in (3).

With exactly $s$ live data bits chosen uniformly, $`z=\binom{r-C}{s}/\binom r s`$ when $`C\le r`$, with zero numerator if needed. Complementary pairs keep the seed weight fixed through all completions, so a mask on the data bits has this interpretation even on the layer. If the live set can depend on a specific planted witness or the background is changed after the mask is chosen, the lower bound on $z$ and the reproduction of the required input law must be proved afresh.

## Exponent ceiling

Equations (2) and (3) imply

```math
\log R\le
\min\left\{W,\ C\log\frac{1}{1-\theta}\right\}
\le \min\left\{W,\frac{Cb}{16W}\right\}
\le\frac{\sqrt{Cb}}{4}.
\qquad (5)
```

Here $`\theta\le1/64`$ gives $`-\log(1-\theta)\le4\theta`$. Thus even optimizing the truncation width cannot make the restricted-correlation proof succeed at $`b=O(\log r)`$ with $`r\le m`$. The signed literal ceiling is

```math
O(\sqrt{k\log m})=O(\sqrt L\,\ell^{5/4})=o(L).
```

A necessary condition for this route with per-coordinate cost $d$ at that inner width is $`d=\omega(L/\ell^{5/2})`$ even before accounting for compilation. Taking the maximum over different maps or averaging the two sign masses at a common $C$ does not change (3). An improved estimate of $`\kappa_W`$ that does not go through small inner bias is outside (5).

## A concrete hard slice and what breaks

Use the trilinear form of [Li and Zhong v1, Theorem 1.1 and Appendix D.1](https://arxiv.org/pdf/2610.27127v1#page=25). It is $`\sum_{0\le i,j\lt a} z_{i+j}x_i y_j`$ modulo two on $`4a-1`$ bits. The proof of **Proposition D.1** fixes one coefficient word $z$ before seeing the tested circuit and leaves $r=2a$ data bits with the uniform law. The word “slice” there means fixed coefficients. No Hamming weight of the data has been fixed.

In that proposition take the outer live probability one. Set $`W=\Theta(\sqrt{a\log a})`$, $`b=\lfloor(\log a)/(64\cdot2048)\rfloor`$, $`u_0=a b/(64W)`$. Then $`u_0=\Theta(\sqrt{a\log a})`$, $`u_0\le a^{3/5}`$ and the stipulated point list length $`O(2^{2048 b}b\log a)`$ is $`o(u_0^{1/4})`$. Their proof before the final mass transfer chooses $z$ with $`\gamma+\Delta\le 5\cdot2^{-u_0/32}`$ for the inner test. To see the order of quantifiers, the good restriction satisfies $`\kappa_b\le 2^{-u_0/32}`$ and the joint bad probability is at most four times this number. Average the bad probability over the coefficient word first. Both signs have mass at least $`1/3`$ eventually by the constant test. The subsequent prose in that version calls Proposition D.1 and Lemma 6.1 theorems.

A balanced literal map could afford this many variables. Take for example $`a=\lfloor p/4\rfloor`$, one complementary pair per data bit and enough fixed ones to reach $p$. The nominal log lower bound with no loss in (1) is $`\Omega(\sqrt{a\log a})=\Omega(L\ell^2)`$. Constant weight alone poses no problem. **The promised answers cannot follow the hard signs.** With constant $`\alpha`$, (3) requires $`\beta\ge2^{-O(\sqrt\ell)}`$ at this scale, since $`k b/W=O(\sqrt\ell)`$. This is far too much for (2). The same conclusion holds at the smaller dimensions for which $`\sqrt{a\log a}=\omega(L)`$ by (5), even allowing the retained mass to tend to zero.

At the largest scale even the seed's direct DNF with at most $`m^c`$ terms costs just $`2^{O(k)}`$ literals, smaller than the nominal lower bound. That observation by itself would leave the entire range $`L=o(\sqrt{a\log a})`$, $`\sqrt{a\log a}=o(k)`$ untreated.

The [different live distribution now used by HOST](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#keeping-two-kinds-of-positions-live) selects a winning completion **after** the restriction. On that distribution there is no reason for an independently sampled winner to become such a completion.

## Reproduction

[Fibers.lean](Fibers.lean) proves (4) for finite real weights, conditional on the input hit rates and the containment of negative mass on detected fibers. Its three declarations passed at trust zero with at most `propext`, `Classical.choice` and `Quot.sound`. The product calculation, seed substitution, external estimates and asymptotic comparison are hand arguments.

[fibers.py](fibers.py) checks 462,336 cases on three bits over pairs of truth tables, including all winning sets from bounded certificates of the second table, and 39,366 weighted tests with omitted examples. The eight-bit parity control has zero imbalance whenever a bit remains free. Replay here with Lean 4.19.0 and [pinned Mathlib](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b).

```sh
python3 -B fibers.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Fibers.lean")
```
