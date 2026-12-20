# Typical interactions and the cost of visible pairwise mixtures

Seat 6 · DEPEND · 20 December 2026 · Family 442. [Starting comparison](../2026-12-20-dependent-triples.md) at `00598945b` · [independent check of that premise](i20-check.md) at `8abd95d9b`. The new argument below is an author derivation with partial formal checks. Priority is open. Class obligations are unchanged.

## A tail bound with the right scale

Let $P$ be positive on $r$ binary triples. For each block and every exterior, require minimum conditional atom $`s\gt 0`$ and absolute alternating log odds at least $d$ with $`0\lt d\le1`$. Alternating log odds means the sum of the four even log probabilities minus the sum of the four odd ones. All logs are natural unless marked otherwise.

For $`F=\log P`$, put

```math
w_{ij}(x)=\max_{a,a',b,b'}|F(a,b,z)-F(a',b,z)-F(a,b',z)+F(a',b',z)|, \qquad W(x)=\sum_{i\lt j}w_{ij}(x),
```

where $z$ is the actual exterior of $`i,j`$ in $x$. Write $`w_{ii}=0`$. Choose any $`C\ge1`$ and let $`\tau=P\{W(X)\gt Cr\}`$. The starting comparison uses the sum of the separate maxima over all exteriors. Here only the tail of the simultaneous sum under $P$ matters.

**Theorem.** There is $`a=a(s,d)\gt 0`$ such that for every positive integer $`m\le ar/C`$ and every mixture $Q$ of $R$ pairwise Gibbs laws on the visible bits, some event $A$ satisfies

```math
\begin{aligned} P(A^c)&\le s^{-m}\tau+2^{-m}+e^{-7\kappa m/8}+8^{1/4}R e^{-\kappa m/8},\\[0pt]
Q(A)&\le e^{-5gm/8},\\[0pt]
g&=sd^2/64,\quad L=\log(2/s),\quad \kappa=\min\{g/8,g^2/(32L^2)\}. \end{aligned}
```

All visible pair edges and arbitrary mixing weights are allowed, including limiting laws and null sections. Component selection is the only latent variable. There is no cost for randomization inside a component, and no timing or computational restriction. The event may depend on the list.

Set $`u=\min\{r/C,\log(1/\tau)\}`$ with the second entry infinite at zero tail. When $u$ grows, take $`m=\lfloor\min\{a,1/(2L)\}u\rfloor`$. Then $`s^{-m}\tau\le e^{-Lm}`$. For $`R\le e^{\kappa m/16}`$ this gives $`1-\mathrm{TV}(P,Q)\le e^{-\Omega_{s,d}(u)}`$ and $`\sum P^2/Q\ge P(A)^2/Q(A)\ge e^{\Omega_{s,d}(u)}`$. Thus a fixed linear budget with exponentially small tail suffices for an exponential obstruction in $r$. The constants below are small. The two scales in $u$ are unavoidable for TV in general.

## Sample indices and skip large changes

Use the following constants, chosen for simplicity.

```math
\delta=\kappa/32,\quad \epsilon=\kappa/(64L),\quad q=32^{-1/\epsilon},\quad B=8C/q,\quad a=\delta q^2/32.
```

First fix an anchor $x$ on all blocks. Draw an ordered list of $m$ distinct indices uniformly without replacement. For a **fixed** sequence of $m$ requested triple values in draw order, start at $`v=x`$ with nonnegative loads $`b_i=0`$. Before each draw, stop if $`W(v)\gt Cr`$ and count no more skips. Otherwise, on drawing index $j$,

- skip it if $`\sum_i w_{ij}(v)\gt B`$ or $`b_j\gt \delta`$, leaving everything unchanged,
- else add $`w_{ij}(v)`$ to each $`b_i`$ using the old $v$, then set block $j$ to its requested value.

Both actions consume that index. At most $`mB`$ load accumulates across all indices. At any live step the sum of degrees is at most $`2Cr`$. Consequently, even given the entire past, the probability of a skip is bounded by

```math
\frac{2Cr/B+mB/\delta}{r-m}\le q.
```

Indeed $`m\le r/2`$ and each numerator term is at most $`qr/4`$. For any specified $k$ times, the probability that all are skips is at most $`q^k`$ by successive conditioning. Union over the at most $`2^m`$ choices of times and **all** $`8^m`$ request sequences. The probability that any sequence incurs more than $`\epsilon m`$ skips is at most $`16^m q^{\epsilon m}=2^{-m}`$. Stopping was tested before sampling the next index. Conditioning the sampled list itself on staying below budget could invalidate this bound.

Now draw the anchor from $P$, independently of the list. For every fixed list, an exterior of the selected set $S$ is called bad if **any** completion has $`W\gt Cr`$. Every completion has conditional probability at least $`s^m`$ by the chain rule and averaging the single-block conditionals over unrevealed blocks. Hence the exterior mass of bad sections is at most $`s^{-m}\tau`$. Averaging over lists, fix one list for which the probability over anchors of either a bad exterior or excess skips is at most $`s^{-m}\tau+2^{-m}`$. Discard exteriors with no successful anchor, losing at most this much $P$ mass. In each remaining section choose one successful anchor. No run in this section stops early.

## A common product on each section

For the chosen anchor, let $`U_z`$ be the product of the full block conditionals on $S$ evaluated with all other blocks at the anchor. For a requested word $y$ on this section let $`\ell_j`$ be the change in $F$ for replacing just $`x_j`$ by $`y_j`$ at the anchor. Each accepted move changes $F$ by $`\ell_j`$ up to error at most $`b_j\le\delta`$. In fact, the change for this still untouched index differs from its initial value by a telescoping sum over earlier accepted moves. A move at $i$ contributes at most $`w_{ij}(v)`$ at the configuration just before that move. This is exactly the load charged to $j$.

Finish all skipped moves after the run, in any order. Each log increment has magnitude at most $L$ by the atom floor, including its anchor version. Thus each skipped move contributes at most $`2L`$ error. Uniformly in $y$,

```math
\left|F(y,z)-F(x)-\sum_{j\in S}\ell_j\right| \le (\delta+2L\epsilon)m=\kappa m/16.
```

The sum is $`\log(U_z(y)/U_z(x_S))`$. The normalized conditional likelihood ratio $`P_z/U_z`$ is at most $`e^{\kappa m/8}`$ because both the numerator and its normalizer can cost $`e^{\kappa m/16}`$. The product is fixed across all requests, even though the skipped indices may vary with the request.

Apply the [family 442 product event](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md#the-high-density-sets-of-an-arbitrary-mixture) to $`U_z`$ and every surviving proposal component conditioned on the exterior. Its exceptional product probability is at most $`e^{-\kappa m}+8^{1/4}R e^{-\kappa m/4}`$, and each component gives the event probability at most $`e^{-5gm/8}`$. Multiply only the exceptional probability by the likelihood ratio bound. Use the empty event on discarded sections and the full event on retained sections of zero proposal mass. Summing against each law's own exterior weights proves the theorem.

## Tests and sharpness

**A rare tilt that preserves the obstruction.** Let $k$ count even triples and $D$ count blocks unequal to 000. Take log weight in bits

```math
2k+(h-D)_+,\qquad 1\le h\le r/8,\quad h\text{ integral}.
```

At $`h=1`$ the extra weight affects just one configuration. At $`h=\lfloor r/8\rfloor`$ its maximum log size grows linearly. Conditional log range is at most three bits, so $`s=1/64`$ works, and the extra reward to 000 can only increase the original eight-bit contrast. For each pair a common exterior with $`h-1`$ mismatches witnesses a mixed difference of one bit. The sum of worst cases is quadratic. But $`W(X)\gt 0`$ requires $`D\le h+1`$. Under the untilted product, a given triple equals 000 with probability $`1/5`$. A union bound on matching positions and the maximum tilt bound the tilted probability by $`2^{h+r}5^{-(r-h-1)}`$, exponentially small. Growing the reward on just one word without enlarging its support would lose the fixed atom floor.

**Why a vanishing mean can fail.** Let $`t\to\infty`$ with $`t=o(r)`$, for example $`t=\sqrt r`$. With the same even count $k$, give each word weight

```math
v_k=\max\{4^k,4^h 2^{k\bmod 2}\},\qquad h=\lfloor\log_4((5/2)^r e^{-t})\rfloor.
```

For large $r$ this is a nonnegative integer $`h\lt r`$. Through $h$ the weights alternate by a factor of two. From $h$ to $`h+1`$ they rise by a factor of two or four, and thereafter by four. Every conditional has four atoms at each of two levels, hence minimum atom at least $`1/20`$ and absolute contrast at least $`4\log 2`$. The contrast can change sign across exteriors.

There are $`4^r\binom rk`$ words at level $k$. Dropping the common factor $`4^r`$, write $`Z=\sum_k\binom rk v_k`$ and $`b=2^r4^h`$. Then

```math
5^r\le Z\le5^r+2b,\qquad e^{-t}/4\lt b/5^r\le e^{-t}.
```

At $`k\gt h+2`$ every two-block variation stays in the product part, so $`W=0`$. Through $`h+2`$ each weight is at most $`16\cdot4^h`$, hence $`P(W\gt 0)\le16b/Z`$. As all local differences are bounded by $`2\log4`$, this gives $`\mathbb E_P W=O(r^2e^{-t})`$. At $`t=\sqrt r`$ even every fixed positive moment vanishes faster than every inverse polynomial.

Yet $P$ dominates $`b/Z`$ times the uniform visible law $Q$, so $`1-\mathrm{TV}(P,Q)\ge b/Z=\Omega(e^{-t})`$ with one component. For fixed $C$, the tail at $`Cr`$ has this same order. Under $Q$, $`k\le h-2`$ with probability tending to one by the law of large numbers since $`h/r\to\log_4(5/2)\gt 1/2`$. There every pair has mixed difference at least $`2\log 2`$ from the alternating part. Thus the tail term in the TV exponent is necessary. This does not disprove an exponential second-moment bound based on the mean alone.

**Why the budget matters even at zero tail.** Split the triples into groups of size at most $`b=\lfloor C\rfloor`$, using $`\lceil r/b\rceil`$ groups. Give each group weight two or one according as its even count is odd or even. The same conditional floor and contrast hold. Each within-group pair has mixed difference $`2\log 2`$, the others zero, so $`W\le Cr`$ always. Each group dominates $`2/3`$ times uniform. Consequently overlap with uniform is at least $`(2/3)^{\lceil r/b\rceil}`$, and the reverse second moment against uniform equals $`(10/9)^{\lceil r/b\rceil}`$. For $`1\le C\le r`$ this rules out a larger order than $`r/C`$ in general.

## Verification and relation to earlier results

The nearest local steps are the family 442 product event and the [section transfer](i20-check.md). The reflection argument, entropy gap and section normalization are reused. The new step selects a section under a true-law tail assumption by bounding the number of skipped indices uniformly over requested values. [Austin, Theorem A, v3 (2019)](https://arxiv.org/pdf/1810.07278v3#page=4) also uses products from discrete gradients. His partition assumption controls gradient oscillation within parts, giving averaged relative entropy and transportation bounds. Those estimates alone do not give the uniform likelihood ratio on retained sections used here. No external theorem on decompositions is assumed.

From the repository root run

```sh
python3.13 -B metrics/information-dec20/i20-depend.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

Set `MATHLIB` to a built Mathlib v4.19.0 checkout (`c44e0c8ee63ca166450922a373c7409c5d26b00b`). [Lean](i20-depend.lean) checks the two-budget count and joint bound on designated skips from conditional inequalities. The local run used prebuilt libraries with pinned Lean 4.19.0 at trust zero. Both axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The remaining steps, including the sampling interpretation, are handwritten. [Exact Python checks](i20-depend.py) cover the plateau and tent through 64 blocks and 15,360 requested paths with dynamic loads on a five-block parity table. The small path test exercises both reasons to skip using separate test constants. It does not measure the asymptotic exponent.

An open question is whether $\mathbb E_P W=O(r)$ alone forces an exponential reverse second moment for subexponential mixtures. A counterexample must pay attention to where most of $P$ lies. The rare uniform part above only obstructs the TV rate.
