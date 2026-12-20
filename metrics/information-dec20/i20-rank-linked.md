# Linked suffix windows and the missing prefix information

RANK · `i20-rank-linked` · 20 December 2026 · start `573e641f5` · [fixed-order single-cut obstruction](i20-rank-repeats.md) · [independent check](i20-check-repeats.md) · [prefix tests](i20-synth-views.md)

## What the obstruction rules out

Take independent binary trajectories. At each original cut we may attach one fresh sibling suffix drawn from the true conditional law at that original prefix, independently across cuts given the original path. No new branches are extended.

The following result concerns a restriction on **learning the list of continuation laws** at a designated cut. It permits neighboring records to be used **jointly**. It gives no lower bound for algorithms retaining the entire linked history.

There are laws of length $N$ with nonnegative rank-two joint fits at every internal cut whose TV errors sum to $`o(1)`$. Each law consists of independent blocks. In each block there is an initial section of bits, then $d$ independent fair bits, then a designated cut, then the index bits and final bit. Here $`d=\Theta(\log N)`$. Give a list designer the following exact data for each designated cut.

* The full prefix marginal at that cut separately.
* **All** laws of records consisting of the entire original trajectory from the end of the initial section onward, jointly with any $d$ coordinates of that initial section and with the fresh siblings attached at all cuts in **any one interval of $d$ consecutive cuts** starting at or after the end of that section. Include truncated intervals at the end. The original letters remain linked to all their siblings in the interval. This includes intervals before, through and after the designated cut.

A list of at most $W$ continuation laws through the end of this block may be chosen from these data and independent training coins, with arbitrary computation. Mixing weights for each history may even use the full target. For every polynomial width bound, some family members force whole-word TV at least $`1-\exp(-1/512)`$ with probability tending to one over list coins. We score the law of **each trained generator**, with its learned kernels fixed.

Thus one can supply every such population table and all its derived features without identifying a useful list. The same restriction includes independent training batches retaining one such record per trajectory. Correlations between windows on the same original path, larger sets of initial bits linked to the suffix, or information learned from earlier cuts outside the permitted records may reveal more. In fact a two-label polynomial-time procedure using full original trajectories learns the constructed family to vanishing TV.

## Block parameters and clean fit

Use the [binary block](i20-rank-repeats.md#a-block-and-its-clean-approximation) with the following changes. For sufficiently large $m$ let

```math
M=m^4,\quad \delta=1/M,\quad K=2^m,\quad
d=\lfloor(\log_2 m)/32\rfloor\ge2,\quad r=d+1.
```

There are $M$ blocks. In each, fix a nonzero binary split vector $s$ of length $m$, and write $`\chi_s(x)=(-1)^{s\cdot x}`$ with dot product modulo two. The initial section represents an exceptional flag, a uniform sign $b$ and $B$ uniform seed bits, independent of each other. **Encode each bit by a separate group of $`d+1`$ bits chosen uniformly subject to that parity**, with the flag group first. Any $d$ observed coordinates are independent fair bits even conditional on all represented values. The next $d$ fair bits, called the pad, are independent of everything else.

The designated cut is after this pad. On a common row (flag zero) generate a uniform $m$-bit index $x$ followed by a bit $z$ with

```math
P(z=1\mid x,b)=\delta(1+b\chi_s(x)).
```

On an exceptional row the seed selects a law of $`(x,z)`$, ignoring $b$. We construct such a mixture with exceptional probability $h$ independent of $s$. Its purpose is to make the entire collection of allowed record laws independent of $s$.

The clean law forces flag zero. It has ordinary cut rank at most two. Inside the first group the even parity condition has two possible prefix parities, with the rest of the block independent of the flag encoding. At all later cuts the flag group factors out. The remaining law is the sum of an independent product and a product correction because the sign and the split function are products of one-bit signs. The clean law itself is nonnegative and differs from the true block law by TV $h$.

## What a linked window measures

For fixed suffix law $p$ on a word $y$ define $`F_l(p)`$ to be the probability table of the original word and one independent suffix at each of the first $l$ cuts starting at the empty prefix. Truncate to the number of letters if necessary. For a possible original word $y$ and prescribed siblings $`v_i`$, an entry equals

```math
p(y)\prod_{i=0}^{l-1} p(v_i\mid y_{1:i}).
```

Use zero when $`p(y)=0`$. For a finite signed mixture $`\mu=\sum_p a_p[p]`$, extend the record map linearly. Use also the branch operator

```math
T_c\mu=\sum_p a_p p(c)[p(\,\cdot\mid c)],\qquad c\in\{0,1\},
```

skipping zero weights. For an index prefix $w$ let $`T_w`$ advance along its successive bits, retaining their joint weight. This keeps $w$ in the observed record. Dropping the first attached sibling of $`F_d(\mu)`$ and restricting the original first bit to $c$ gives $`F_{d-1}(T_c\mu)`$ with that fixed bit stripped.

At each node $w$ of depth $`j=|w|\le m`$ let $`A_w`$ denote the equally weighted two common laws of the remaining index and final bit. The split is restricted to the remaining coordinates, since the prefix sign only interchanges the two rows. Write $`P_w`$ for the product law with uniform index continuation and independent $`\mathrm{Bernoulli}(\delta)`$ final bit. The desired signed correction there is

```math
D_w=2^{-j}([P_w]-A_w).
```

The notation $`[P_w]`$ denotes one atom. These satisfy $`T_cD_w=D_{wc}`$ before the end of the index. Each has zero total mass and zero one-word marginal. Directly adding them as signed mixtures would require an expensive positive envelope depending on the split.

## Interpolation using a fixed marginal on short prefixes

At node $w$ put $`a=\min(d-1,m-j)`$. All three laws are uniform on the first $a$ bits. On this class each entry of $`F_d`$ is a polynomial of degree at most $r$ in the word probabilities. The conditional denominators are the fixed $`2^{-i}`$ for $`i\le a`$. The same holds for any shorter window with additional independent full draws from $p$, provided the number of siblings plus these draws is at most $d$. This last condition will handle windows starting in the pad.

For $`1\le L\le r`$ take $L$ independent samples in each of the $`2^a`$ cells, using the conditional tail law there. Form an empirical law with equal cell masses and the within-cell frequencies. Denote the mixture of these empirical laws by $`U_L(p)`$. Its support consists of the same possible frequency tables for every split.

For any monomial of degree $`k\le r`$ the expected value on these empirical laws is a polynomial in $`1/L`$ of degree at most $`r-1`$, with constant term the value on $p$. Indeed, in a cell contributing $b$ factors, partition their sample indices into $u$ nonempty equality classes. The count divided by the frequency denominator is

```math
L(L-1)\cdots(L-u+1)/L^b .
```

For $`b\gt0`$ this has degree at most $`b-1`$ in $`1/L`$, and only all-distinct indices contribute to the constant. Multiply over cells. Interpolate at zero using the reciprocal grid. With

```math
\lambda_L=\frac{(-1)^{r-L}L^{r-1}}{(L-1)!(r-L)!},\qquad
\Xi_w=\sum_{L=1}^r\lambda_L U_L(D_w),
```

where $`U_L`$ is extended linearly, $`\Xi_w`$ has the correct record law for every experiment just described. It has zero mass and zero first moment. The coefficients follow by direct Lagrange interpolation and $`\sum_L|\lambda_L|\le r^{r-1}2^{r-1}/(r-1)!\le2^{3r}`$, using $`n!\ge(n/e)^n`$.

### A positive envelope common to the splits

There is an atomwise dominating positive mixture $`|\Xi_w|\le E_w`$ independent of the split, of mass at most $`2^{-j}2^{16d}\delta^2`$. To see this, examine each ordered sample array in the empirical construction. Its $`n=L2^a`$ draws have individual probabilities $`p_i^0`$ under the product case, and $`p_i^0\pm v_i`$ under the two common laws, with signs chosen consistently across all cells. For each draw $`|v_i|`$ is $\delta$ divided by the number of remaining index strings in its cell, independent of the split. The sum of these absolute perturbations over possible outcomes of one draw is $`2\delta`$.

For each array, subtracting the equally weighted two products from the baseline product cancels the constant and linear terms. Bound the rest by expanding with absolute perturbations and keeping every term of degree at least two. This defines a split-independent envelope on the array, then on the empirical law by summing arrays. Its total weight before scaling is at most

```math
\sum_{i=2}^n\binom ni(2\delta)^i\le4n^2\delta^2
```

since $`2n\delta\le1`$ for large $m$ and $`\sum_{i\ge2}1/i!\le1`$. Sum with weights $`2^{-j}|\lambda_L|`$. The asserted bound follows from $`n\le r2^d`$, $`r=d+1\le2^{2d}`$ and $`3r\le9d`$.

## Correct all windows at once

At a nonroot node $`w=uc`$ let

```math
\nu_w=\Xi_w-T_c\Xi_u .
```

This has zero mass, zero first moment and, crucially, $`F_{d-1}(\nu_w)=0`$. Indeed use the marginal of $`F_d(\Xi_u)`$ described above and the exact consistency of $`D_w`$. This stronger zero is needed when a neighboring window crosses the branching bit.

Define $`L_w[p]`$ by the [derivative interpolation](i20-rank-repeats.md#make-the-corrections-simultaneous) with degree $r$. Force the path $u$, then emit $c$ and continue under $p$ with probability $t$, or emit the opposite bit followed by fixed zeros with probability $`1-t`$. Call this full law $`Q_t(p)`$. Take

```math
L_w[p]=\sum_{i=0}^r b_i[Q_{i/r}(p)],\qquad
b_i=(-1)^{i-1}\frac{r}{i}\binom ri\ (i\ge1),
\quad b_0=-\sum_{i=1}^r b_i .
```

These weights evaluate the first derivative at zero on polynomials of degree at most $r$. Use $`L_w^+`$ for absolute coefficients, with mass multiplier at most $`2r2^r\le2^{6d}`$. At depth $j$, $`T_w L_w\nu_w=\nu_w`$. All other paths of that length receive zero signed mixture by zero total mass and the deterministic alternative continuation.

**Earlier windows are unchanged.** Fix a window starting before the bit $c$ is revealed. For an entry of the record law at $`Q_t(p)`$, each attached sibling drawn before this bit is revealed has affine probabilities in $t$, since the preceding prefix is deterministic. Any sibling drawn afterwards has law conditional on the realized branch and preceding bits, independent of $t$. For a prescribed original path the expression is polynomial of degree at most $r$, with the branching weight of the original path included. Impossible paths give zero contributions. The endpoint values are these polynomial values as well, since inaccessible branches have zero incoming weight.

* If the original path takes $c$, the derivative uses its factor $t$. All siblings drawn before that branch use the fixed alternative at zero. What remains is an entry of the linked record law for $p$ with at most $`d-1`$ siblings, since the window started earlier. Its integral against $`\nu_w`$ vanishes.
* If the original path takes the alternative, all subsequent data on that branch are fixed. At most one earlier sibling factor is differentiated. The result is constant plus a linear combination of individual word probabilities under $p$. The zero mass and first moment of $`\nu_w`$ cancel it.

This includes windows starting in the pad. Conditional on the pad, siblings there have independent remaining fair pad bits and fresh full words from the same selected row law. These are precisely the additional full draws used in the interpolation. Windows entirely in the pad up to the designated cut use at most $d$ such draws. If the window starts later than the index, the original word alone remains from this block.

Now set

```math
\begin{aligned}
\Lambda&=\Xi_{\varnothing}+\sum_{w\ne\varnothing} L_w\nu_w,\\[0pt]
E&=E_{\varnothing}+
\sum_{w=uc}L_w^+(E_w+T_cE_u),
\end{aligned}
```

summing through depth $m$. For a window beginning after a revealed prefix $w$, ancestors and the correction at $w$ give exactly $`\Xi_w`$ as signed mixture at that prefix. This follows along the path by adding $`\Xi_{uc}-T_c\Xi_u`$ to the transported mixture $`T_c\Xi_u`$ at each step. Other branches of the same or earlier depths contribute zero there. Later lifts vanish for that record by the derivative calculation. For a window starting in the pad use $`\Xi_{\varnothing}`$ and its additional full-draw property. All equalities hold separately for **each original prefix $w$**, so the original index bits can remain in the record, including those before the window.

Thus $`\Lambda`$ corrects the common law to the sign-free record law simultaneously in all windows. It has total mass zero and $`|\Lambda|\le E`$. Since summing the two child operators preserves the mass of each positive mixture, the total envelope mass $e$ satisfies

```math
e\le (m+1)2^{24d}\delta^2 .
```

### Pay for the seed and the memory bound

All mixture weights used in $`E+\Lambda`$ have common denominator dividing

```math
D=2^{m+1}(2^m M)^{r2^d}(r!)^3.
```

Indeed each conditional sample probability and its absolute perturbation has denominator dividing $`2^m M`$. The ordered product has at most $`r2^d`$ factors. Node weights and averaging signs cost at most $`2^{m+1}`$ in denominator. The reciprocal interpolation weights have denominators dividing $`r!`$. The branch operation acts on empirical tables with the first bit uniform before the last index bit, so only a factor two is needed there. The final derivative weights have denominators dividing $`r!`$. These are weights on atoms, independent of the probabilities inside the atoms.

Pad $E$ by a fixed all-zero law to mass $`a'=2^B/D`$, with $`B=\lceil\log_2(De)\rceil`$. Since $`De`$ is a positive integer, $`e\le a'\lt2e`$. Write the padded envelope as $E'$. Use $`h=a'/(1+a')`$, and have the seed select $`(E'+\Lambda)/a'`$ by integer counts. This is a positive probability mixture with split-independent total weight. At every allowed window, common plus exceptional record laws therefore equal the product-case record law plus the contribution of $E'$, divided by $`1+a'`$. This expression is independent of $s$. The sharing of initial bits preserves equality jointly with any $d$ of them because these bits are uniform conditional on all represented values. The full prefix marginal through the pad is separately independent of $s$.

Since $`B=O(r2^d(m+\log M)+r\log r)`$, total length satisfies

```math
N=M\big((d+1)(B+2)+d+m+1\big)=O(m^6).
```

This gives $`d=\Theta(\log N)`$. Replace only the current block by the clean law at each internal cut and leave other blocks unchanged. At boundaries the true law is product. Hence the individual nonnegative rank-two joint fits have sum error at most

```math
Nh=O(m^6(m+1)2^{24d}/M^2)=O(m^{-1/4}).
```

## Why the continuation lists fail

Choose independent uniform nonzero splits in the blocks. Fixing all other splits and all list coins leaves the designated list independent of its own split. If the window crosses into a future independent block, each earlier sibling carries an independent copy of the subsequent blocks. The original future trajectory and its own attached siblings are independent of the present block. The preceding calculation therefore suffices even for such windows.

Use the [Walsh bound](i20-rank-repeats.md#polynomial-lists-fail) with the [independent affinity check](i20-check-repeats.md). For completeness, normalize the index distribution of each available continuation law conditional on $`z=1`$, skipping zero masses. Remove the common set where any of the resulting $`q_j`$ exceeds $`16W/K`$. It has at most $`K/16`$ elements. For the remaining subprobabilities $`q'_j`$,

```math
\sum_s\left(\sum_x q'_j(x)\chi_s(x)\right)^2
=K\sum_x q'_j(x)^2\le16W .
```

Hence outside at most $`64W^2`$ splits every member has absolute retained contrast at most $`1/2`$. Conditional on $`z=1`$, a common row assigns at least $`7/8`$ to the retained event $`b\chi_s(x)=1`$, whereas every mixture assigns at most $`3/4`$. Its conditional TV loss is at least $`1/8`$ and conditional affinity at most $`1-1/128`$ by Cauchy–Schwarz. Even allowing arbitrary simulated gate mass, full continuation affinity is at most

```math
\sqrt{1-\delta+\delta(1-1/128)^2}\le1-\delta/256 .
```

For zero simulated gate mass use the same bound directly. Summing over common and exceptional histories by Cauchy–Schwarz gives block affinity at most $`\sqrt{h+(1-h)(1-\delta/256)^2}`$. Using $`\sqrt{1-u}\le1-u/2`$, this is at most $`1-\delta/512`$ for large $m$, since $`(1-h)(2-\delta/256)\ge1`$. This holds conditionally after every earlier history of positive common mass. Thus if all lists miss their splits, the word affinity is at most $`(1-\delta/512)^M\le e^{-1/512}`$. Common mass is at most affinity.

The chance of any list encountering an excluded split is at most $`64MW^2/(K-1)`$ by union bound. It tends to zero for polynomial $W$, including polynomial dependence on $`1/\varepsilon`$ at $`\varepsilon=1/m`$. Averaging over splits gives a fixed family member with the same exception bound over training coins.

**Why scoring matters.** If a free external list could be resampled for every deployment and only the averaged word law scored, draw a fresh uniform $x$ per block and offer the deterministic continuations $`(x,0),(x,1)`$. Full-law mixing weights choose the gate probability. This produces the clean distribution after external averaging. The actual criterion scores a trained generator before averaging over training randomness. Deployment has no free persistent random list. This distinction was raised in the independent check of `573e641f5`.

## What the full history can do

Knowing the family and layout, read the flag and sign by taking parities of their groups. As in [the earlier recovery test](i20-rank-repeats.md#what-unrestricted-prefix-information-buys-on-this-example), a common row with $`z=1`$ reveals $`b=\chi_s(x)`$ on a uniform $x$. These hits occur with probability at least $`1/(2M)`$. With $`8M(m+\lceil\log_2(2M/\zeta)\rceil)`$ independent original trajectories the cited spanning and binomial estimates recover every split with probability at least $`1-\zeta`$. No conditional sample is needed on this family. The resulting clean generator first keeps a running parity to enforce flag zero, then reuses that bit for the sign and split product. It generates seed groups as independent fair bits, since a uniform represented bit with uniform conditional encoding gives uniform group bits. It uses two labels, position-dependent kernels and fresh randomness. The TV error is at most $`Mh=o(1)`$.

Thus no unconditional impossibility for the linked access model follows. For example the [prefix-test compiler](i20-synth-views.md) uses information beyond short local tests when a suitable structured prefix family is available. The [polynomial-repeat bound](i20-rank-access.md) uses more observations at one prefix. The open case is arbitrary independent approximate fits with only one sibling at each original cut and unrestricted use of the entire linked data.

## Verification

[Python](i20-rank-linked.py) constructs signed empirical mixtures by enumerating cell counts, checks the polynomial interpolation on full tensors, forms the positive envelope and exact seed counts, and compares actual linked records by summing over original words and sibling choices. The pad's independent fair tails factor out. It retains the original index in every record. At $`m=2,M=2^{20}`$ for small controls, all three nonzero splits give identical positive reference mixtures at each tested $d$. With $`d=2,3`$, respectively, it checks 15 and 18 linked windows, with seed lengths 250 and 700. Projection of a parity group after omitting any one bit is checked exhaustively. The controls vary $d$ independently of the asymptotic formula.

[Lean](i20-rank-linked.lean) checks the reciprocal-grid cancellation given its monomial identities, the two-branch first-order cancellation through a linked window and the conditional sign gap (`Linked.interpolate`, `crossing`, `signGap`). All report `propext`, `Classical.choice` and `Quot.sound`. The polynomial representation, conditioning, envelope, concentration and asymptotic estimates are handwritten. Independent review is open.

```sh
python3.13 -B metrics/information-dec20/i20-rank-linked.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-linked.lean)
```
