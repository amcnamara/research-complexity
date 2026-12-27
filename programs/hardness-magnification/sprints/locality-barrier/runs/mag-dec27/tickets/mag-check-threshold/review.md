# Signed thresholds against four-valued reports

**Confirmed under [locality](../../../../../../OBLIGATIONS.md).** This checks [the two assigned assertions](https://github.com/amcnamara/research-complexity/blob/26e5926e3b3addb77cca363bea65421b28da43c1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-isolation/thresholds.md) of `mag-oracle-isolation` at `26e5926e3b3addb77cca363bea65421b28da43c1`. The [supervisor's disclosure](https://github.com/amcnamara/research-complexity/blob/0fd5d85db07174052af3f0cfb1648b8e1ac31d8e/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-123944-address.md#L114) followed the freeze. The [review record](../../results/mag-check-threshold.json) fixes the test, prior exposure, source revision and hashes. The SHA-256 of `thresholds.md` is `ab7a503eb3e7822164e8f517379d5142d12be13d027fa7af38de3c6095cfb43d`.

Write $`N=2^n`$, $`s=n^2`$, $`H=s\log_2 s`$, $`L=N/B`$ with integral $`B=\Theta(n^4\log_2 n)`$. Each of two fixed partitions has at most $`CL`$ parts of size at most $B$. The intersections across partitions are arbitrary. All observations in $A$ read raw bits simultaneously, without preprocessing. Each right part gives an arbitrary fixed report with at most four values. Each left part reports the full vector of up to $`H^\alpha`$ fixed signed real threshold tests, $`0\le\alpha\lt1/3`$ fixed. There is no bound on precision.

Let $Y$ consist of truth tables on addresses produced with at most $s$ gates. Binary AND and OR, unary NOT and constants each cost one. Inputs, fanout and the choice of output are free. Write $`I_A(x)`$ for minimum total degree over $`\mathbb F_2`$ to equal the point indicator of $x$ **on the full fiber** of $`A(x)`$, with arbitrary values off it. Put $`D=\max_{x\in Y}I_A(x)`$ and $`\eta=(1-3\alpha)/2`$.

* **(22) confirmed.** If each left part additionally reports one weighted sum in its own finite abelian group of order at most a fixed $K$, then $`D=\Omega(L\log_2 H)`$.
* **(23) confirmed.** With those sums omitted, $`D=\Omega(LH^\gamma)`$ for every fixed $`0\lt\gamma\lt\eta`$.

Constants can depend on the fixed parameters and the schedule for $B$. They are uniform over the partitions, functions, coefficients, thresholds and group choices. For each assertion the argument gives a single positive for the given observations. There is no pointwise guarantee for every positive. For instance, OR on each left part gives the all-zero word a singleton fiber.

## Independence and failure tests

I froze the following on December 27 at 12:43:29 UTC, before seeing this proof.

> Try to defeat a simultaneous restriction by putting a threshold exactly through the middle layer and a second one just beyond it, or using signed, widely separated weights with a heavy head. Small individual influences need not protect a whole cube. Test whether discarding a deterministic heavy set and sampling remaining positions before seeing their values leaves enough left parts robust against all changes. Stress a right coloring whose rare restrictions isolate the base, including shared lookup labels across parts. Check the order of fixing the masks, cheap word and surviving coordinates. Separately test the degree on products of four-color fibers without sums and the cost of odd and even group constraints on disjoint changes. Track exponents to the open endpoints and check tiny examples by binary monomial ranks.

Prior exposure was substantial.

> I previously checked other claims in this run, including simultaneous four and five readers, point isolation for residues and bounded group sums, and most recently exact counts on both sides. I know the cheap affine mask and lookup method, disjoint monochromatic directions through most words, the finite character transform for bounded abelian sums, and the oriented-cycle argument for exact counts. This is substantial related exposure. I have not read a proof of the present signed-threshold estimates.

I tested both the reserved-coefficient approach and a different argument using the two biased product measures below before the pin at 12:51:23 UTC. The latter uses fewer lookup bits and no sorting. The test concerns the whole marked cube. A threshold at weight two on three bits stays false after every single flip from zero and changes after two flips. Even if one can detect stable parts correctly, conditioning on stability can bias the right word. The finite example below reduces its support from sixteen to four. Both proofs charge failures only after estimating the right contributions.

## A common positive and a random restriction

Put $`\ell=\log_2 s`$, $`k=2^{\lfloor\log_2(s/\ell)\rfloor}=\Theta(H/(\log_2 H)^2)`$ and $`r=2^{\lceil\log_2(4B)\rceil}`$. A uniform affine binary map from addresses to $r$ labels sends distinct addresses to independent uniform labels. Indeed, in each output row the nonzero address difference gives a fair difference and the offset makes the first value independently fair. Give the first $k$ labels independent fair bits and all others zero. Copies of a label agree in the resulting table $X$.

Every realization is in $Y$ for large $n$. Compute $`O(\log n)`$ affine bits with $`O(n\log n)`$ gates, using four gates per XOR by taking the AND of the OR with the negated AND. Require the high label bits to vanish. On the low bits build all prefix equality indicators in a binary tree, sharing input complements, and OR the selected leaves. With both constants paid this costs $`O(n\log n+k)=o(s)`$ overall. Random choices select deterministic circuits.

Call a position a hit if its label is active and unique within the union of its two incident parts. A union bound conditional on the label gives probability at least $`k/(2r)`$, since fewer than $`2B`$ other positions matter. Fix a map with at least $`Lk/16`$ hits. Each part has at most $k$. Right parts with fewer than $`k/(32C)`$ hits account for at most $`Lk/32`$, so at least $`L/32`$ right parts meet that threshold. Within any **one** part the hit bits are independent and fair conditional on all remaining labels' bits, which fix its nonhits. We never require independence between parts.

Take $`m=H^\beta`$ with $`\beta=\eta/4`$ for (22) and $`\beta=\gamma`$ for (23). Mark each hit independently with probability $`p=m/k`$, independently of the lookup bits. Let $T$ be the marked positions. Each of the many right parts just identified has at least $`m/(64C)`$ marks with probability $`1-O(1/m)`$, since its mean is at least $`m/(32C)`$ and variance at most its mean. We vary raw positions in $T$ separately, even when they share labels across parts. Only the base $X$ has to be cheap.

### Instability on the left

A left part fails if any test varies anywhere on the cube of its marks, keeping the other bits at $X$. Fix one test on a part with $t$ hits, condition on the other labels and complement the hit bits carrying negative coefficients. The resulting Boolean function $f$ is monotone. This works test by test, including ties and zero coefficients. A fixed restriction fails for $f$ exactly when its all-one and all-zero completions give different outputs. After averaging over independent marks and fair hit bits, the two completions separately have independent bits of means $`(1+p)/2`$ and $`(1-p)/2`$.

Relative to a uniform word $z$ on the $t$ bits, the first density and its moments are

```math
 D_p(z)=\prod_{i=1}^{t}(1+p(2z_i-1)),\qquad
 \mathbb E D_p=1,\qquad
 \mathbb E(D_p-1)^2=(1+p^2)^t-1.
```

The other density is $`D_{-p}`$. The failure probability for $f$ equals $`\mathbb E[f(D_p-D_{-p})]`$. Subtract one from both densities and use Cauchy–Schwarz on each term. The result is at most $`2\sqrt{(1+p^2)^t-1}=O(m/\sqrt{k})`$ since $`tp^2\le m^2/k=o(1)`$. There is no dependence on the weight scale.

Let $U$ count marks in that part and $Z$ count all marks belonging to failed left parts. A union bound and a second use of Cauchy–Schwarz give

```math
 \begin{aligned}
 \Pr(\text{part fails})&\le\rho=O(H^\alpha m/\sqrt{k})
                          =O(H^{\beta-\eta}\log H),\\[0pt]
 \mathbb E U^2&\le m^2+m,\\[0pt]
 \mathbb E Z&\le CL\sqrt{(m^2+m)\rho}.
 \end{aligned}
```

Here $`\alpha-1/2\le-\eta`$. For (22) this gives $`O(LH^{(3\beta-\eta)/2}\sqrt{\log H})=o(L)`$. For (23) it gives $`o(Lm)`$ throughout the required open range. This accounts for the dependence between the mark count and the failure event.

### Without sums, proof of (23)

Fix $T$. In a right part $V$ with $u$ marks, condition on all label bits except their $u$ bits. The remaining word is uniform on the cube, with the rest of this part fixed. Let $`d_V`$ be the degree needed to isolate this word on its local color class. Within any one class the point indicators are independent. Those obtainable in degree at most $`\lfloor u/4\rfloor`$ lie in the span of the evaluations of squarefree monomials of that degree or less. Thus

```math
 \Pr(d_V\le u/4)\le 4\cdot 2^{-u}\sum_{i\le u/4}\binom ui
 \le 4\left(\frac{(4/3)3^{1/4}}{2}\right)^u.
```

The last bound follows by weighting terms by $`3^{-i}`$. Its base is less than one. Averaging first over bits and then marks gives $`\mathbb E\sum_V d_V=\Omega(Lm)`$ by the many right parts with large expected counts.

For each realization, the local right fibers on the marked positions form a product. On each fiber choose a linear functional that kills evaluations in degree below $`d_V`$ and sends the point indicator to one. It exists by extending a basis since that indicator lies outside the lower degree space, taken to be zero when $`d_V=0`$. Their tensor product takes value one on the joint point indicator and vanishes on every monomial of degree below $`\sum_V d_V`$, since one factor has insufficient degree. This also proves additivity by multiplying local isolators for the reverse inequality.

Now take an optimal joint isolator at $X$ and fix the unmarked raw bits to their values in $X$. Multiply by the binary agreement factors $`1+z_i+X_i`$ for all marks in failed left parts. On the product of right fibers the result is the point indicator. If every agreement holds, the failed parts are fixed completely and the other tests are constant. Otherwise the product vanishes. Consequently

```math
 I_A(X)+Z\ge \sum_V d_V.
```

Taking expectations and subtracting the charge proves (23). No local conditioning used the list of failed parts.

### With bounded sums, proof of (22)

Keep the same order of conditioning. In an arbitrary four-coloring of $u$ marked bits, at least half of all base words admit $`a=\lfloor(\log_2 u)/2\rfloor`$ disjoint nonempty changes with every combination preserving color, for all sufficiently large $u$.

To see this, split the bits into $a$ blocks of sizes at least $`b=\lfloor u/a\rfloor`$. In each block sample two independent uniform words. For any set of density at least $`1/8`$, the probability that all $`2^a`$ corners lie in the set is at least $`(1/8)^{2^a}\ge 2^{-3\sqrt{u}}`$. Indeed, introduce a second copy of one block at a time. Given all other draws, the probability of success is squared, so the new average is at least the square of the old average. The chance of any collision within a block is at most $`a2^{-b}=o(2^{-3\sqrt{u}})`$. Hence there is such a box with different choices in every block. In each color, the subset of words admitting no such box through them inside that color must have density below $`1/8`$ in the whole cube, or applying this argument to the subset contradicts its definition. Summing over colors proves the assertion.

Thus in expectation there are $`\Omega(L\log m)`$ disjoint changes across right parts preserving all their answers in every combination. Delete every change touching a failed left part. Disjointness loses at most $Z$ changes, so some realization with base $x$ retains $`M=\Omega(L\log H)`$. All threshold outputs now stay fixed on the entire cube of switches. The raw variations define an injective affine map over $`\mathbb F_2`$ from $`z\in\{0,1\}^M`$ with zero mapping to $x$. For switch support $`P_j`$ the increment in group $g$ is $`\sum_{i\in P_j}(1-2x_i)w_{gi}`$, using zero weights outside the left part. Disjointness makes the increments additive for simultaneous switches. The restricted isolator has degree at most $`I_A(x)`$ and isolates zero subject to these $`Q\le CL`$ group equations.

#### Degree on the switch cube

Here is a direct bound sufficient for (22). Decompose each group into cyclic prime powers. For an equation of order $`2^h`$, represent its increments by nonnegative integers $`b_j\lt 2^h`$. Over characteristic two take the coefficient of $`t^{2^i}`$ in

```math
 \prod_{j=1}^M \left(1+z_j((1+t)^{b_j}-1)\right).
```

On Boolean inputs this is bit $i$ of $`\sum_j b_jz_j`$, by factoring the corresponding power of $`1+t`$ according to the binary expansion. Its degree in the switches is at most $`2^i`$. Multiply the isolator by one plus each such coefficient for $`0\le i\lt h`$, for every even component. This imposes the even equations with total degree now bounded by $`D'=I_A(x)+O_K(Q)`$.

Let $d$ be the least common multiple of all odd orders up to $K$, including one. The $d$-th roots $R$ in a splitting field are distinct. An odd cyclic zero test is the sum of all its characters, since the geometric sum is zero off the identity and the odd order equals one in the field. The product of these tests is a sum of at most $`K^Q`$ rows $`\prod_j v_j^{z_j}`$ with $`v\in R^M`$. Multiplying by the polynomial just obtained gives the indicator of zero on the full switch cube.

For each $`w\in R^M`$, weight this identity by $`\prod_j w_j^{z_j}`$ and sum over all switch words. The total equals one. For any monomial of the polynomial, a row contributes zero if some coordinate outside the monomial's support has $`v_jw_j=1`$, by the factor $`1+v_jw_j`$. Thus some row has at most $`D'`$ matches. Write $`h(v,w)`$ for the number of matches. Averaging the following real-valued bound over uniform independent entries of $w$ gives

```math
 2^{-D'}\le \mathbb E_w\sum_{\text{rows }v} 2^{-h(v,w)}
        \le K^Q\left(1-\frac1{2d}\right)^M.
```

Hence $`I_A(x)\ge c_K M-O_K(Q)`$ for a positive constant $`c_K`$, proving (22) even when the groups differ. This uses the binary field for the indicator identity and ordinary probabilities for the final count.

## Check of the pinned argument

The pin proves the same assertions by a different restriction. Its symbols in this section are local.

1. The [lookup](https://github.com/amcnamara/research-complexity/blob/26e5926e3b3addb77cca363bea65421b28da43c1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-isolation/hybrid.md#exposing-many-bits-within-parts) uses the larger $`k=2^{\lfloor\log_2(H/8)\rfloor}`$. Doubling the label range to the one above changes only the affine map and the high-bit test. With $`R=2^{\lceil3\log_2\ell\rceil}`$ columns and $`u=\lfloor\ell-6\log_2\ell\rfloor`$, row and column indicators cost $`O((k/R+R)\ell)`$. Precomputing all subset ORs in batches of $u$ columns costs at most $`1+\lceil R/u\rceil2^u`$, using one fewer element for each recurrence and one shared zero. Combining batches per row, masking and combining rows takes at most $`k/u+2k/R`$ further gates before the high-bit test. Only $`k/u\le(1/8+o(1))s`$ can be of order $s$. Thus the paid lookup fits. Privacy in both incident parts gives $`\Omega(LH)`$ hits.
2. Discarding left parts with fewer than $`cH`$ hits loses at most $`CcLH`$ hits. Choose $c$ sufficiently small. In a remaining part with $j$ hits let $`t=\lceil H^\alpha\rceil`$. Reserving the largest $`r_U=\lfloor j/(2t)\rfloor`$ coefficients in absolute value for each test removes at most half the hits in union, and $`r_U=\Omega(H/t)`$. Set $`M=H^{\eta/2}`$ for (22) or $`M=H^\gamma`$ for (23). When sampling eligible hits at rate $`M/H`$, conditional on selecting one hit the other counts at each endpoint are binomial with means at most $M$. A tail bound and union bound lose an exponentially small fraction in $M$ in expectation at endpoints over $`2M+1`$. We can therefore fix $T$ of size $`\Omega(LM)`$ with that cap before seeing any lookup bits. The cap and total force $`\Omega(L)`$ right parts with $`\Omega(M)`$ marks.
3. For one form take the largest varying magnitude $b$. If it is zero the form is fixed. Otherwise each reserved magnitude is at least $b$. Conditional on every other label the reserved bits remain fair and affect no other position of this part. Instability requires the reserved sum to land in an interval of length at most $`(2M+1)b`$. Complement negative weights. Cover the closed interval by $`O(M)`$ intervals of diameter strictly below $b$, so ties cause no issue. Each preimage is an antichain. A random maximal chain meets it at most once and visits each particular set of size $i$ with probability $`1/\binom{r_U}{i}`$. Thus its fraction is at most the central binomial mass $`O(1/\sqrt{r_U})`$.
4. The union bound over the $t$ tests followed by the count of selected positions gives precisely the pinned (24), $`\mathbb E Z=O(LM^2t^{3/2}/\sqrt H)=O(LM^2 H^{-\eta})`$. This is $`O(L)`$ for (22), negligible against $`L\log M`$, and $`o(LM)`$ for (23). The [box construction](https://github.com/amcnamara/research-complexity/blob/26e5926e3b3addb77cca363bea65421b28da43c1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-isolation/hybrid.md#a-growing-number-of-disjoint-changes) and [bounded group estimate](https://github.com/amcnamara/research-complexity/blob/26e5926e3b3addb77cca363bea65421b28da43c1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-isolation/residues.md#finite-abelian-sums) apply in the first case. The [local degree estimate](https://github.com/amcnamara/research-complexity/blob/26e5926e3b3addb77cca363bea65421b28da43c1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-isolation/faces.md#from-a-random-face-to-a-product-of-fibers) and agreement factors apply in the second. The pin estimates the right contribution before the charge in each case, preserving the required conditioning.

## Replay and limits of verification

[Restriction.lean](Restriction.lean) checks the product density moment bound, its pushforward from independent ternary restrictions, and the squared bound on the probability that a monotone Boolean function varies anywhere on the restricted cube. In the probabilistic reading $`0\le p\le1`$ and the coordinate probabilities are $p$ for a free bit and $`(1-p)/2`$ for each fixed bit. The lemma `product_term` checks the finite product argument given local weights annihilating low-degree factors and a separated expansion of the point indicator. Lean 4.19.0 at trust zero with warnings as errors reported only `propext`, `Classical.choice` and `Quot.sound` for all five printed declarations. Sign complementation, dual existence, polynomial specialization, the lookup and its cost, all asymptotics, box selection, the group argument and the conclusions (22)–(23) are hand proofs.

[probe.py](probe.py) enumerates all $`3^8`$ restrictions at $`p=1/9`$ for each of four tests with both weak and strict comparisons. This includes ties, signed pairs of magnitude $`2^{400}`$ and widely separated weights. The endpoint identity holds exactly. The separated test gives different probabilities $`36121/4782969`$ and $`61741/4782969`$ under the two conventions.

The eight-position example repeats each of four labels twice. Each individual part sees all sixteen local words uniformly. With just the first position free, conditioning on stability of the first left vector retains only four first-right words. For all 4,096 pairs of base and mask, squarefree evaluation ranks over $`\mathbb F_2`$ gave equality for the product degree and verified the agreement charge. With sums modulo three and six, the charge was checked with the same sums retained on both sides. Across the sixteen bases the pairs of full degrees without and with sums were $`(1,0),(1,1),(2,0),(2,1)`$ with multiplicities $`6,6,3,1`$. These finite controls test the proof steps only.

Run from the repository root with the checkout's mathlib packages available.

```sh
python3 -B programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-threshold/probe.py
file="$PWD/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-threshold/Restriction.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
```

## Comparison and scope

* [Chen, Tal and Wang, TR26-039, Appendix A.3, Lemmas A.3 and A.3.1](https://eccc.weizmann.ac.il/report/2026/039/download/#page=27) bound failure of a uniformly restricted unate function on $t$ bits with exactly $j$ free by $`O(j/\sqrt t)`$. Mixing over the binomial count, with the zero and full cases immediate, already gives $`O(p\sqrt t)`$ for independent marks when $`t\gt0`$. [Kane and Williams, Lemma 1.1](https://cseweb.ucsd.edu/~dakane/depth2LTF.pdf#page=5) use one free position per equal-sized block for a threshold. These local estimates leave the shared cheap word, two incident partitions and the degree on a full answer fiber to be justified.
* The reserved-bit estimate has the antichain proof of [Erdős, Theorem 1, p. 898](https://www.renyi.hu/~p_erdos/1945-04.pdf#page=1) after rescaling. The dimension count uses the evaluation space of [Moran and Rashtchian, Definition 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.70/LIPIcs.MFCS.2016.70.pdf#page=2). The box count is the repeated duplication argument in [Wigderson, Lemma 2 and Theorem 1](https://ywigderson.math.ethz.ch/math/static/HypergraphSidorenko.pdf#page=2). We need distinct choices through many bases, hence the separate collision and bad-base bounds.
* I compared the shared program and local indexes, semantic search, public sources and available academic reference and citation links for the Kane–Williams and Moran–Rashtchian preprints and proceedings versions and for the Chen–Tal–Wang proceedings DOI. Coverage includes the November 10, 2026 S2AG computer science snapshot, limited computer science citing links from 2020 onward, July 2026 Crossref links and arXiv metadata through December 25, 2026. Some local entries and vectors were stale, and citation links were sparse. I used the indexed March 14 ECCC text for Appendix A.3 when the direct host was intermittently unavailable. I did not match that numbering to the proceedings. Priority remains open.

This verdict covers only the assigned structural bounds at the pin. It leaves the endpoint of (23), unrestricted left functions, preprocessing and any transfer from isolation to decision or ordinary circuit cost open. A parity test, for example, can vary on every nonempty marked cube. Extending the failure estimate to arbitrary left reports would need new input.
