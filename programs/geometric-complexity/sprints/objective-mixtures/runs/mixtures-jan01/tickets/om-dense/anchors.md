# Both dense controls fail on an explicit family with few masks per price

DENSE · [faces](../../../../../../OBLIGATIONS.md) · [model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1`. Use the [dense section](segments.md) at `ba570853c34418fbcf763174913c108e2cc76a42` and [high hidden width projection](projection.md#one-projection-with-high-hidden-width) at `0759c7afbe6553784e358db8c451cd68027496e2`. Write $`k=3r`$, $`r=\lfloor n/12\rfloor\ge8`$, $`d=\binom k2`$. For every

```math
                          4\le t\le\lfloor r/2\rfloor
```

the joint width on mixtures of **exactly** $`t+1`$ masks is at least $`(3/2)^t`$ on each of those two bodies. They pay all two-mask segments at linear cost in $D$. Their full-simplex width is $`2^{\Theta(n)}`$, sharpening the earlier lower bounds. The common negative optimizer below is explicit and the proof uses no dimension estimate. The body, lift and dictionary on the segments are unchanged.

More generally permit an attached nonempty polytope $P$ with arbitrary real quadratic readings on the masks. Add its reading to the section's score. Its point $`\xi`$ can also change the cap constraints to

```math
 Cz+G(\xi)\le\left(\frac34+\frac{\sum_i y_i^0}{16k}\right)\mathbf1,
 \qquad 0\le G(\xi)\le\mathbf1/100
 \qquad (1)
```

for any affine $G$ satisfying the indicated bounds throughout $P$. Here and below the score is affine in each separate point and additive between the two bodies. The full table on this coupled body contains a whole subset test on $t$ bits for $P$ alone. For a box of polynomially many coordinates this forces $`2^{\Omega(n)}`$ joint width on the full simplex **for arbitrary extra bids**, including dense maps with many ties. This last assertion uses a further selection on mixtures. The explicit $`t+1`$ support claim is for the two specified examples.

## Prices, including a quadratic restriction

Put $`\epsilon=1/(64k)`$. Divide the labels into a core $C_0$ of size $`r-1`$, a pool $U$ of $t$ items, two fresh labels $L$, and the remaining set $O$ of size $`2r-1-t`$. Choose a pin $p$ and a second label $l$ in the core. Pair the $t$ items injectively with core fillers $`c_i`$ other than these two labels. Choose a label $o$ in $O$. For the projection take $`f=\{l,o\}`$ to be its prescribed pair. The other labels can be assigned arbitrarily. The mask family has the following form.

```math
 \begin{aligned}
 A_i&=C_0\cup\{i\},\qquad
 \mu=\frac1t\sum_{i\in U}\delta_{A_i},\\[0pt]
 B_J&=J\cup L\cup\left(C_0\setminus(\{p\}\cup\{c_i:i\in J\})\right),\\[0pt]
 \lambda_J&=(1-\epsilon)\mu+\epsilon\delta_{B_J},\qquad J\subseteq U.
 \end{aligned}
```

All masks have size $r$, cut $f$, and the last mask is distinct from the anchors by the pin. This needs only $`t\le r-3`$ for the filler pairing. Every mask bit of $`B_J`$ is constant, a bit of $J$, or its complement, so all new readings on $`\lambda_J`$ are quadratic in $J$ even for arbitrary attached readings.

Use mode $`(s,t_{\rm bit})=(0,1)`$ and word labels $`\{p\}\cup Y`$ for $`Y\subseteq U`$. Every anchor hits once or twice. At $`B_J`$ the hit count is $`|J\cap Y|`$. Thus the target losses are exactly $`\epsilon g(|J\cap Y|)`$, where $`g(j)=(j-1)(j-2)/2`$. The original zero word still wins at every mixture.

## A single feasible maximizer of the first layer

Use the section notation $`p_i,D_i^0,D_i^1,\sigma,u_i,v_i,h_i,R`$ and pair coefficients $`c_e`$. In this section $`c_e`$ denotes a bid, while the paired fillers above are labels. First ignore the caps. At $`\mu`$ the three membership probabilities are one, $`1/t`$, zero on the core, pool and remaining labels respectively. Consequently $`\sigma=1/(2k)`$. The following choices maximize the section score at **every** $`\lambda_J`$.

* Put $`y^0=y^1=\mathbf1_{C_0}`$. The unweighted signs are immediate at $`\mu`$. With the second weight $`1\le W_1\lt2`$, a pool bit has one positive anchor of weight below two and $`t-1`$ negative ones of weight at least one. Its bid is at most $`(3-t)/t\le-1/4`$. All weighted bids move by at most $`4\epsilon`$ and the unweighted bids by at most $`2\epsilon`$.
* Take $`u=\mathbf1_{C_0\cup U}`$, $`v=\mathbf1_{[k]\setminus C_0}`$ and $`h_i=R\mathbf1_{\{i\in C_0\}}`$. Indeed the interval maximization in [the segment proof](segments.md#actual-support-on-the-entire-union-of-segments) gives effective bids $`p_i-\sigma,1-p_i-\sigma`$. Their absolute margins at $`\mu`$ are at least $`1/(2k)`$. Each probability moves by at most $\epsilon$ and $`\sigma`$ by at most $`\epsilon/2`$ by its definition. The interval sign is that of $`D_i^0`$.
* Put $`z_e=0`$ on pairs internal to the core, internal to $L$, or internal to $O$, and $`z_e=1`$ elsewhere. At $`\mu`$ the bids on core pairs are $`-1`$. Core to pool gives $`1-2/t`$, core to the remaining labels gives one, inside the pool gives $`2/t`$, and pool to the remaining labels gives $`1/t`$. These signs are preserved by a change of at most $`2\epsilon`$. On pairs in $`L\cup O`$ the anchor bids are zero. The endpoint contains both fresh labels and no member of $O$, giving bids $`-1,1,0`$ inside $L$, between $L$ and $O$, and inside $O$, respectively. The positive multipliers $`\tau_e`$ preserve all these choices.

Write $`x_*`$ for this single lift point. A linear score at a fixed point is affine in the mixture, so its optimality extends to the entire convex hull of the $`\lambda_J`$. The caps are feasible even after adding **every** $`\xi`$ in (1). In fact the number of ones in $z$ is

```math
 N=d-\binom{r-1}2-\binom{2r-1-t}2-1\le 8d/11 .
```

For $`t\le r/2`$, $`8d-11N\ge(35r^2-294r+264)/8\gt0`$ for $`r\ge8`$, by expansion. Each cap left side is at most $`1.01(8/11)+1/100\lt3/4`$. This verifies the actual coupled optimum whenever the attached part is also maximized. The caps can be essential elsewhere, as the uniform-mixture tests in the two examples show.

## The two fixed examples

The section already has the same point at all these prices. In the projection take $`z'=\mathbf1`$. The columns of $T$ were chosen sufficiently close to the unit vector at $f$ that a pure cut of $f$ gives every such column a positive bid. Explicitly, $`\sum_e\tau_e|T_{ej}-\mathbf1_{e=f}|\lt\tau_f`$ suffices for column $j$ since the pure bids are at most one in absolute value. This open condition holds at the specified center even with the original tie equations, and fits the small cap budget for $Jz'$ in that example. All masks used here cut $f$. Thus the same point works on the projection too.

If the common maximizing image point is not a vertex, take one vertex in a fixed convex expression for it. Each such vertex must attain the same support at every tested price. Restrict the joint table to this column choice for each word above. Its negative deficit is zero. The [rectangle count](slices.md#one-choice-works-for-the-entire-difference-space) from [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) now gives $`b\ge(3/2)^t`$. The finite $`2^t`$ tested rows suffice. On their convex hull an upper bound of $`2^t`$ works for every word and vertex, since the common support point makes the whole row affine there. Use those finite rows as the dictionary.

Taking $`t=\lfloor r/2\rfloor`$ gives the exponential lower bound on the full simplex. For the matching order upper bound use the section's $`10k+3d`$ or projection's $`10k+5d`$ slacks with a fixed preimage for each negative vertex, plus one target column coordinate per pure mask. This pays all ties and losses throughout by support duality. The full upper bound is exponential in $n$. It does not fix the same negative optimizer outside the specified test.

## The attached polytope must pay the remaining cube

Let the added part be arbitrary as in (1), with a lift of size $`a_P`$. Denote its pure score on $`\xi`$ by $`v_A(\xi)`$. The coupled lift costs at most $`10k+3d+a_P`$. It still pays **all segments** with joint width at most $`4+26k+18d+a_P`$. Indeed on every segment the positive bids of the first layer permit a maximizer with at most $`25r^2/8`$ ones in $z$ by the segment proof. The bound $`1.01(25r^2/8)/d+1/100\lt3/4`$ holds from $`r=8`$ onward. Thus the separate maxima agree with the actual maximum. Every coupled feasible point projects to the section since $G$ is nonnegative. Apply the section factors to this point's first part, with fixed convex interpolation where needed, and append the slack factors of $P$ for the remaining deficit. Choose a fixed preimage of each coupled vertex. This includes all losing columns and permits unbounded lift fibers.

On the new price hull use the attached readings

```math
                      v'_J(\xi)=(1-\epsilon)v_\mu(\xi)+\epsilon v_{B_J}(\xi) .
```

For every vertex $`\xi`$ of $P$ keep the coupled point $`(x_*,\xi)`$. The negative deficit of its image on each mixture of new prices is exactly the deficit on $P$ for the corresponding mixture of $`v'_J`$. This follows from feasibility for all $`\xi`$ at $`x_*`$ and the independent upper bounds on the two scores. Each such image point is a fixed convex combination of coupled vertices. Interpolating the original joint column factors for every retained word gives one joint dictionary of the original width on the whole subset cube for $P$, with target scale $\epsilon$. No new columns are assumed for free. In particular the simultaneous [active and residual rank test](prefixes.md) at `0ba16990e3e96968e890ef563460c1f16aaf2807` applies directly to this attachment when $t$ is linear in $n$ and the joint width is polynomial.

**Arbitrary extra box.** Let $P$ be a box with polynomially many coordinates and arbitrary affine score coefficients quadratic in the mask. Set $`t=\lfloor r/2\rfloor`$. Restrict $J$ to subsets of size $`k'/3`$ on $`k'=3\lfloor t/3\rfloor`$ item positions. The new price coefficients are quadratic on that layer by the paired fillers. Each coordinate line of the box has pair readings in a space of dimension at most one, including when the coefficient is identically zero. Take $M$ to be the number of lines, or one for a point. In [mixed faces, (3)–(4)](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md#one-restriction-with-the-order-of-choices-explicit) at `a15027aa27475cf4b7aa00504922400ba2805579` use

```math
 h=\binom{k'}2-1,\qquad s=\lfloor k'/2^{50}\rfloor .
```

For sufficiently large $n$, $`\lfloor h/(4k')\rfloor\ge k'/32`$ while $`2^{40}(s+\log_2(2M))\le k'/512`$. Use the selection with $s$ trace bits. Its hypotheses allow the common incoming scale $\epsilon$, a constant term and arbitrary real coefficients. One box optimizer works at every further price, so $`b\ge(3/2)^s=2^{\Omega(n)}`$. See [the independent audit of the selection](../om-check/selection.md#audit-of-the-stronger-selection-used-in-the-pin) at `35531806184558a5130288d753485d23354ad962`. This argument can increase the number of masks per row. It does not assume proximity to any distinguished coordinate.

The failure is local to this design. A cap that is slack for an entire optimizer of the first layer and **every** attached point leaves the attached table intact on these prices. A different coupling could preclude that simultaneous feasibility. Neither the cap argument nor the box selection covers arbitrary projections. [The profile control](../om-descent/profiles.md) uses a different body for a prescribed bound on label patterns. The support dependence here refers to the displayed bodies only. The [bounded moment rank control](../om-glue/patterns.md) at `b101f2eb66f4d24f37125832e20c935264d517ac` uses a different body. Every endpoint row here has moment rank exactly $`t+1`$ since the anchors are independent by their item columns and the last mask has a fresh label. The [private-label control](../om-descent/private-labels.md) at `abb900ed47f5547cba61e619585c1980a80d116f` requires a private label at every mask. If $`i\in J`$, the anchor for $i$ has none. These rows do lie on a grid of denominator $`64kt`$.

## Evidence

Run `python3 -B anchors.py` here. The [rational checks](anchors.py) on 22 fixtures used 864 endpoint rows, 747,168 signed or tied bids and 57,856 target entries, reversing the binary weight order as well. They checked the counting inequality for 9,993 sizes. [Anchors.lean](Anchors.lean), run as in [the width checks](directions.md#reproduction-and-attribution) with this filename, proves the cap count and slack, weighted margin, scalar stability and additive support implication. Lean 4.19.0 at trust zero with warnings as errors reported only standard axioms. The image, interpolation, selection application, simultaneous signs and asymptotic conclusions are hand arguments. The literature comparison and coverage gaps in [the earlier checks](directions.md#reproduction-and-attribution) apply. Independent verification and priority of the new test are open.
