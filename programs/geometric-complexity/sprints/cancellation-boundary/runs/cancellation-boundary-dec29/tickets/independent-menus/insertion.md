# A constant fraction on one graph

**Candidate for the third obligation.** Let $`m=k^2`$ with $k$ even, and $D=m(m-1)$. Use the [same square menu test and observation rules](menus.md#precise-test). For polynomially many polynomial-order graphs, **one individual procedure on one path needs rank $`\Omega(D)`$**. Separate adaptive reads, arbitrary shared information charged on each using path, and any common compact convex support are allowed. Exact real answers require Borel decisions. The same bound holds at the [real tolerance](menus.md#precise-test) and on the [fine rational grid](grid.md) with its height and error hypotheses.

Here is the improvement over [the erasure proof](labels.md). Try adding signals on empty rows. There are many places to put them, and the procedure sees little of their energy on a low-trace history. Given an enlarged truth, the history and one reported space, the added set is **unique**. This saves enough to pay a logarithmic likelihood cost per added signal. We can use the whole reported space even when most of its dimension lies outside the tested block.

## Quantitative version

Keep $M=m-2$, $d=mM$, $g=k$, $`E=(2V+1)^2`$, $`\mu`$, $R$, $L$, $h$, $t$ and the accuracy scales of [the real test](menus.md#precise-test). In particular $`t=g-\lceil\log_2(4L)\rceil\ge g/2`$. Set $n=k$, $N=nM$. Take

```math
0\lt\rho\le 1/64,\qquad \tau=\rho N/128\ge1,\qquad\space
1\le p\le n/2,\qquad pM+p^3/\rho\le N/8
```

with $p$ integral. Define

```math
\mathcal I=\exp(-\tau)\space
+E\left(\frac{4p}{n}\exp(\mu\sqrt\rho+\rho\mu^2)\right)^p .
```

Then

```math
\boxed{\quad h+g\gt g\tau/4\quad\text{or}\quad\space
2 Lg(d+1)\sqrt k(1+2Rd)\,\mathcal I\ge1/2 \quad} \qquad (1)
```

without a factor for conditioning on the number of signals. This replaces (2) of the earlier proof, without requiring its subset size or trace assumptions.

For instance $`\rho=2^{-16}`$ and $`p=\lfloor\sqrt k\rfloor`$ satisfy the conditions eventually. The log of the parenthesized base is $`(-1/2+1/16+o(1))\log k`$ because $`\mu^2/\log k\to4096`$. Even for $`\log(LV)=o(\sqrt{k}\log k)`$ the second alternative fails for large $k$. Thus

```math
h\gt 2^{-25}m(m-2)-\sqrt m .
```

This constant is sufficient for the decision. No optimal constant is asserted. The [joint center result](https://github.com/amcnamara/research-complexity/blob/401dbbe8dc162d03032386c922043d3054baa632/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/adaptive-prices/center.md#quantitative-claim) gives a much smaller *deficit* for a different cost, the union at a specified price. The individual conclusion here need only hold somewhere.

## The probability estimate before normal conditioning

Consider a block of $N$ coordinates, with $n/2$ of the $n$ rows occupied uniformly, independently choosing one uniform label among $M$ on each occupied row. Write $`\theta`$ for this indicator, zero outside the block. Use unconditioned standard Gaussian noise in the whole ambient space, mean $`\mu\theta`$ and any known extra bias. The ambient space can have extra orthogonal directions. Consider a Borel procedure asking adaptively chosen orthonormal questions, padding with dummy zero questions and independent standard normal replies to a fixed length if needed.

Use $U$ for the span of the asked directions. Write $F$ for the trace of its orthogonal projector on the block. Given the history the procedure reports at most $E$ spaces, each containing $U$, with block trace at most $F+1$. Consider the event

```math
F\le\tau,\qquad\space
\mathrm{dist}_2(\theta,W)\le1/8\space
\ \text{for at least one reported space } W. \qquad (2)
```

We will show this event has probability at most $`\mathcal I`$. The enlarged truths below are comparison distributions. We impose no success requirement on them, and no menu tie or conditioning on them.

### Noise on the empty rows

Write $A$ for the matrix of the question rows restricted to the block. Conditional on the truth, let $G$ be the successive answers minus their conditional means. By [orthogonal slicing](labels.md#experiment) the entries of $G$ are independent standard normals, and each row of $A$ is predictable. Pathwise $`\|A\|_{\mathrm{op}}\le1`$ and $`\mathrm{tr}(A^\top A)=F`$. Put $`b=A^\top G`$. For any fixed $w$,

```math
\mathbb E\exp\left(\langle Aw,G\rangle-\|Aw\|^2/2\right)=1 .
```

Integrate against a standard Gaussian in $w$. As in [the earlier mixture calculation](labels.md#stopping-the-columns), the resulting integrand is

```math
\det(I+A^\top A)^{-1/2}\space
\exp\left(\tfrac12 b^\top(I+A^\top A)^{-1}b\right)\space
\ge \exp\left(\|b\|^2/4-F/2\right).
```

Thus, except on probability at most $`\exp(-\tau)`$, if $`F\le\tau`$ then $`\|b\|^2\le\rho N/16=8\tau`$. This bound is valid under the original truth, even on a procedure that chooses its final row using all preceding answers. The calculation never treats the realized question matrix as independent of the noise.

### Many choices of added labels

Take a successful history in (2) satisfying this noise bound. Choose the first qualifying report $W$, with orthogonal projector $P$. For block coordinate axes $e,f$, write $`P_{ef}=\langle Pe,Pf\rangle`$. Of the $N/2$ coordinates in empty rows discard those with $`|b_e|\gt\sqrt\rho`$ or $`P_{ee}\gt\rho`$. This discards at most $N/16+N/64$ since the trace of $P$ on the block is at most $`\tau+1\le2\tau`$.

Pick $p$ remaining coordinates in distinct rows with $`|P_{ef}|\le\rho/p`$ for every distinct pair picked. For each earlier pick $e$ we have

```math
\sum_{f\ \text{in block}} |P_{ef}|^2\le \|Pe\|^2\le\rho ,
```

so at most $`p^2/\rho`$ coordinates conflict with it. Along with its row this rules out at most $`M+p^2/\rho`$ coordinates. The assumed bound on $p$ leaves at least $N/4$ choices at every step. There are at least $`(N/4)^p/p!`$ different unordered sets $J$.

For **every** subset $B$ of one such $J$, write $`s_B`$ for the sum of its unit vectors. The Gram row sums in absolute value are at most $`2\rho`$. Hence

```math
\|P s_B\|^2\le 2\rho |B| .\space
\qquad (3)
```

Since $`U\subseteq W`$, the squared norm of $`A s_J`$ is at most $`2\rho p`$ as well. Here $A$ acts on the block restriction. In particular the mixed terms for simultaneous insertions are paid for.

### Compare the two densities on the same history

For any such $J$ let $`\eta=\theta+s_J`$. This is another legal word with $n/2+p$ occupied rows. At the same replies each asked row is the same, so the conditional means for $`\eta`$ are those for $`\theta`$ plus $`\mu A s_J`$. The log of the history density under $`\theta`$ divided by that under $`\eta`$ is

```math
-\mu\sum_{e\in J} b_e+\tfrac12\mu^2\|A s_J\|^2\space
\le p(\mu\sqrt\rho+\rho\mu^2). \qquad (4)
```

Both densities are on the answer space including any padding. This is a pointwise comparison for fixed truths, on the measurable sets of histories where the choices are valid. Although the proof selects the insertions using a completed history, the comparison law for a fixed $`\eta`$ always uses that same $`\eta`$ from its first question.

### Recover the insertion

Fix the history, $`\eta`$ and one report index. Suppose two pairs $`(\theta,J)`$ and $`(\theta',J')`$ give this same data. Write $`u=s_{J\setminus J'}`$ and $`v=s_{J'\setminus J}`$. Then

```math
z=\theta'-\theta=u-v,\qquad\space
\|Pz\|^2\le 2(\|Pu\|^2+\|Pv\|^2)\le4\rho\|z\|^2 .
```

The last estimate uses (3) separately for the two disjoint remainders. **Cross terms between the two different sets need no entrywise bound.** Both old words are within distance $1/8$ of the same space, hence $`\|(I-P)z\|\le1/4`$. If the words differ, $`\|z\|\ge1`$, contradicting $`\sqrt{4\rho}\le1/4`$ and the triangle inequality. Equal words also force equal insertions.

### Sum over histories

There are $`B_r=\binom nr M^r`$ words with $r$ occupied rows. Each original word has weight $`1/B_{n/2}`$. Count pairs of a successful original and a valid insertion, integrating their original densities. This count is at least $`(N/4)^p/p!`$ times the success probability excluding the noise exception. For each enlarged word and history there are at most $E$ pairs by uniqueness. By (4), integrating the enlarged densities gives the upper bound

```math
E \exp(p(\mu\sqrt\rho+\rho\mu^2))\,\space
\frac{B_{n/2+p}}{B_{n/2}}\space
\le E\exp(p(\mu\sqrt\rho+\rho\mu^2))M^p .
```

Divide by the lower multiplicity, use $`p!\le p^p`$ and add the noise exception. This proves the bound $`\mathcal I`$ for (2).

## Return to the menu fibers

Use the [good-input and reflection estimates](menus.md#why-one-procedure-must-see-many-masks). They give total probability at least $1/2$ summed over procedures for successes with at least $t$ hits. On the grid use the [cell transfer](grid.md#transfer-the-total-mass), which gives the same summed bound. Neither step uses the old label estimate.

Suppose $`h+g\le g\tau/4`$. For a path with at least $t$ hits, [the block trace sum (6)](menus.md#localizing-the-budget-to-a-single-block) gives a hit whose block trace in the final span enlarged by all the normals is at most $`\tau`$. Fix this block for a union bound. Condition on the other masks and their exact normal values and project away their span. Drop the tested normal interval temporarily. At each prefix considered there the simulated observations are exactly the Gaussian experiment above, with $n/2$ occupied rows. For the first pure hit use the span including the next direction, determined **before** observing it. For a hit with no pure hit use the final span plus one projected endpoint sum per report. These spaces contain the observed span and increase block trace by at most one. The useful space contains a vector within $`1/R\le1/8`$ of the block word in the full remaining ambient space. This is the approximation *before* the spectral cutoff in that proof. There is no need to restrict the reported space to the block.

For the observed prefix the block has no pure hit. The [normal comparison](menus.md#removing-the-last-normal-conditioning) therefore restores its interval at cost at most $`2\sqrt k(1+2Rd)`$, independent of width. The event to which this comparison applies requires just the observed prefix, masks, small prefix trace, no prior pure hit on this block, and the close report. No constraint from any unobserved answer is imposed. The enlarged truths were used only inside the unconditioned estimate. Sum over $L$ procedures, $g$ blocks and at most $d+1$ prefix lengths. Comparing with $1/2$ proves (1).

## Why the pair restriction matters

A diagonal bound alone would allow two disjoint sets of 64 coordinates in distinct rows, with a space containing each of their two indicator vectors. Take the span of just those indicators on these coordinates, so the diagonal there is $1/64$. Complete each old word with the same occupied rows elsewhere to size $n/2$, including their common vector in the space. Each old word lies in the space. Adding the opposite set gives the same enlarged word. This example tests the uniqueness inference in isolation. It also gives squared projected norm 64 for each whole set despite its small diagonal. In (3) the off-diagonal bound excludes this case.

## Reproduction and remaining proof work

[Insert.lean](Insert.lean) proves the projected energy bound from the absolute Gram row sums and the contradiction for two candidate insertions after removing their common coordinates. It takes the disjointness, integer separation and projection estimates for the two remainders as hypotheses. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` for both results. Use [the earlier invocation](labels.md#checks-and-limitations) with `Insert.lean` in place of `Replay.lean`. The selection, Gaussian law, density comparison, averaging, conditioning and matching steps remain hand proofs.

Run `python3 -B insert.py` here. [The checks](insert.py) exercise 8,640 admissible insertion pairs at nine fixed histories, including 480 negative log ratios. All contain a nonzero mixed term. There are 7,488 ambiguous enlarged words counted across histories if screening is dropped. The script also checks the diagonal example and twelve square budget choices. The small examples test the local inferences independently of the large-size assumptions in (1). No independent review is claimed.
