# What a short weighted register forces through one shared matrix

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · author candidate.** [Model and rates](../../../../SPRINT.md) · [Counting limit](orders.md) at `ceb0d0528ddf8f1d18f3ec4559edb54c82a1247d`.

## Decision

There is a simultaneous restriction test that allows the resolved rows to change on every cone. It uses the entire space of a linear equality multiplied by arbitrary linear perturbations. It permits a fixed low-rank correction, arbitrary mixing of the observed coordinates, a choice from a large list **after** the weights are known, signed cancellations and fractional counting of physical gates.

* Without a structural hypothesis the register forces $`\Omega(m\log m)`$ strict comparisons even for a triangular system whose only output requirement is injective raw gap inputs.
* With the sparse representation of Section 3, a single register forces $`\Omega(m^2)`$ deletions when at most $`O(m\log m)`$ directions are shared and each paid item has bounded remaining support. A second version uses several representations of the **same** prices at once. Section 4 gives the tests for every fixed degree and a constant fractional loss. Both include the cost of all surviving maxima. Section 5 gives an obstruction to deriving the hypothesis from the raw coefficients.
* For arbitrary lifts the same matrix estimate applies to the positive lift under its own sparsity hypothesis. No sparsity conclusion for a minimum graph or minimum pair is known here. Both unrestricted rates remain **Open**.

## 1. Which directions have to vanish together?

For sufficiently large $m$, put $`k=\lceil2\log_2(m+1)\rceil`$, $`p=\lfloor(m-k)/2\rfloor`$ and $`d=p^2`$. Use the first two groups of $p$ retained bits $x,y$, ignore any extra retained bit in the exposing price, and interpret the discarded $k$ bits as an unsigned integer $U$. For each $`a\in\{0,\ldots,m\}^p`$ take the face $`F_a`$ maximizing

```math
 -(a\cdot x-U)^2 .
```

Every retained word has its own completion because $`pm\lt 2^k`$. Write $`E_a`$ for the price space constant on $`F_a`$. It is the span of the normal cone since nonwinners lose strictly at the displayed price. For $`v\in\mathbb R^p`$ it contains the prices

```math
 \Phi_a v=(a\cdot x-U)(v\cdot y) .                             \qquad (1)
```

The formula denotes the coefficient vector after expanding on distinct coordinates. In the $d$ mixed coordinates $`x_i y_j`$ it reads $`av^\top`$. All remaining coefficients are independent of $a$. By choosing $v$ freely we test a whole matrix of prices at each face. It is enough to take a single generic point of the relative interior arbitrarily close to the square price, avoiding a finite set of proper hyperplanes of $`E_a`$. The directions (1) need not expose the face by themselves.

## 2. A bound with arbitrary shared directions

Fix $`X:\mathbb R^{D_m}\to\mathbb R^d`$ linear and injective on the mixed coordinate subspace, and $`H\in\mathbb R^{d\times r}`$ arbitrary. Put $`R(a)=X\Phi_a`$, a $`d\times p`$ matrix affine in $a$. Let $`\tau(a)`$ be the smallest number of **rows** on which $`R(a)`$ differs from $`HZ`$ for a matrix $`Z\in\mathbb R^{r\times p}`$ chosen separately at each $a$. Even if the exceptional rows were allowed to depend on $v$ in (1), coverage of all $v$ by a fixed budget would give one set of rows. For each possible set the allowable $v$ form a linear subspace, a finite union of proper subspaces cannot cover, and solvability on a basis gives the common matrix.

For $`1\le h\le p`$ and $`0\le z\lt B=p(p-h+1)-r`$ we have the finite bound

```math
 \#\{a:\tau(a)\le z\}\,(1-z/B)^{r+h}\le(m+1)^{p-h}.          \qquad (2)
```

**Proof.** Choose a realizing $`Z_a`$ for each good point. Let $S$ be the remaining set, initially all good points. Call a row exact if $`R_i(a)=H_i Z_a`$ for every $`a\in S`$, and active otherwise. While $`|S|\gt(m+1)^{p-h}`$ the affine dimension of $S$ is at least $`p-h+1`$, by projection to pivot coordinates. The horizontal concatenation of the matrices $`R(a)`$ has rank at least $`p(p-h+1)`$. Indeed take differences from any one member and vary $v$. The resulting mixed matrices with columns in the difference span have that much dimension before and after $X$. The concatenation of the corrections has rank at most $r$. The residual therefore has at least $B$ nonzero rows, all active.

Each member fails on at most $z$ rows. Some active row $i$ is exact for at least a $`1-z/B`$ fraction of $S$. Retain just the successes, keeping their original matrices $`Z_a`$. Either the span of $`H_j`$ on common exact rows grows or the affine dimension of $S$ falls. Indeed if $`H_i`$ was in the old span, subtract the corresponding linear combination of the old exact equations. This leaves an affine row in $a$ which vanishes on all retained points and fails at a discarded point. There are at most $r$ span increases and $h$ dimension drops are enough. Equivalently use the remaining rank allowance plus the positive part of the excess dimension over $`p-h`$. This proves (2).

For later use let $`h=\lceil p/2\rceil`$, $`r\le d/4`$ and

```math
 T=\frac d8\min\left(1,\frac{h\log_2(m+1)}{4(r+h)}\right),
 \qquad \epsilon=(m+1)^{-h/2}.                              \qquad (3)
```

Allow at most $`(m+1)^{h/4}`$ pairs $`(X,H)`$ fixed **before** the weights. Except on an $`\epsilon`$ fraction of weights, $`\tau(a)\gt T`$ for every pair simultaneously. In (2) put $`z=\lfloor T\rfloor`$. We have $`B\ge d/4`$, $`z/B\le 1/2`$ and $`-\log_2(1-z/B)\le2z/B`$ by convexity. The cost in the exponent is at most $`h\log_2(m+1)/4`$ per pair before the union bound.

## 3. From one physical graph to a matrix

Normalize to $`g=B_0w+A[g]_+`$ with $A$ strictly lower triangular. The raw matrix $`B_0`$ is injective since the output is linear on its kernel whereas the target is full dimensional. At generic $`q_a`$ as in Section 1, each compatible resolution $s$ gives

```math
 L_s=(I-A\mathrm{diag}(s))^{-1}B_0,\qquad
 I_a=\{i:g_i(q_a)\ne0\}.
```

All tied rows vanish on $`E_a`$ in **every** such resolution. A formal resolved form nonzero there was excluded from vanishing at $`q_a`$. Locally within $`E_a`$ the strict signs persist and these tie rows stay zero, by induction. Write $`\sigma_i`$ for the actual sign and $`u_i=[\sigma_i g_i]_+`$ on strict labels, with signs valued in $`\{1,-1\}`$. In particular the input identities

```math
 B_0 w=\sum_i (e_i-A_{:i})[g_i(w)]_+-\sum_i e_i[-g_i(w)]_+       \qquad (4)
```

specialize on the entire space (1) by linear extension of that local piece. Only one column per strict label is used. No common resolution across weights is assumed.

**Unconditional test.** For each fixed formal word choose $d$ rows of $`L_s`$ independent on the mixed coordinates and use these as $X$ with $`r=0`$. For every $a$ with $`|I_a|\le z`$ a uniform formal word is compatible with probability at least $`2^{-z}`$. When compatible the selected rows have $`\tau(a)\le z`$. Averaging (2) over the words gives

```math
 \Pr_a(|I_a|\le z)
 \le 2^z(m+1)^{-h}(1-z/(p(p-h+1)))^{-h}.                   \qquad (5)
```

With $`h=\lceil p/2\rceil`$ and $`z=\lfloor h\log_2(m+1)/2\rfloor`$ this tends to zero. A stronger unconditional pinning count for logarithmic $k$ appears in [the order test](orders.md).

**Readout hypothesis.** For a fixed list of the size in Section 2, at each $a$ require at least one entry to give

```math
 X\Phi_a=HZ_a+\sum_{i\in I_a} c_{i,\sigma_i}\,l_i(a),          \qquad (6)
```

where $`l_i(a)`$ is a row of length $p$, and $`c_{i,\sigma_i}`$ a column supported on at most $`b_i`$ of the $d$ rows. A price-independent sufficient test is to premultiply (4) by any matrix $P$ such that $`X=PB_0`$ is injective on the mixed coordinates. Split each resulting signed column into a vector in the common column space of $H$ and a remainder of support at most $`b_i`$. Use the restriction of the appropriate signed gap form to (1) as $`l_i(a)`$. For example, if $`A`$ is rank $r$ plus at most $b$ nonzeros per column, select $d$ independent raw rows on the mixed coordinates. This gives $`b_i\le b+1`$.

More generally one can first use any exact linear dependencies of the two positive parts in (4) across all prices. The argument also permits verifying (6) just on the actual cells after summing signed paths. Bounds on supports seen in a different resolution are insufficient. By (3) and (6),

```math
 \sum_{i\in I_a} b_i\ \gt T                                \qquad (7)
```

except on at most an $`\epsilon`$ fraction. This is a support bound after one common rank correction. It does not follow from the number of gates or their fan-in alone.

## 4. One costed child and the growth test

Take any finite collection of tests (6) of the same mixed coordinates. Each may use a different list and different $`r_j,T_j,b_{ji}`$, with $`T_j`$ as in (3). Assign nonnegative weights $`\lambda_j`$ with $`\sum_j\lambda_j b_{ji}\le1`$ for every physical label $i$. Take expectations of the pointwise bound on total charges and use (7) separately. There is **one** $a$ with

```math
 |I_a|\ \ge W=(1-\epsilon)\sum_j\lambda_j T_j,\qquad
 G(m-k)\le M-W .                                             \qquad (8)
```

No deletions at different prices are added. At that one center take the derivative graph once per physical gate, keep the strict winning derivatives, keep all ties at cost one apiece, preserve sharing and feed the price on the retained singles and pairs. This is the support of the full projected face for every child price. Even if the tests use widely different linear maps, none of those maps is required in the child. There are no new comparisons.

For a single test with all $`b_i\le b`$ and $`b\ge1`$ this gives

```math
 W=\Omega\left(\frac{m^2}{b}\min\left(1,\frac{m\log m}{r+m}\right)\right).
```

Here are precise ways to use the implication at putative records of the [brief](../../../../SPRINT.md#the-test-at-a-hard-length), with the structural hypotheses imposed on a minimum graph at each such record. They do not posit that the smaller graph satisfies any of the hypotheses.

| Hypothesis | Consequence |
|---|---|
| $`b=O(1)`$, $`r=O(m\log m)`$ | $`G(m)=\Omega(m^3/\log m)`$ |
| $`b=O(1)`$, $`r=O(m\log^2 m)`$ | $`G(m)=\Omega(m^3/\log^2 m)`$ |
| $`W\ge AkM/m`$ for every fixed integer $`A\ge4`$ at all sufficiently large corresponding records | No polynomial upper bound |
| $`W\ge\delta M`$ for some fixed $`\delta\gt0`$ at every sufficiently large length | $`G(m)\ge 2^{\Omega(m/\log m)}`$ |

In the first two cases a failure of the asserted lower bound gives arbitrarily large strict record lows tending to zero. The required loss at such a length is at most $`3kM/m`$ by the cubic test, hence little-oh of the guaranteed loss. The third line uses $`1-(1-k/m)^A\le Ak/m`$. The last line iterates to half size. For example with $`r_j=O(m\log m)`$ uniformly, a fixed fraction follows if the sum of feasible $`\lambda_j`$ is $`\Omega(M/m^2)`$. At records for unbounded exponents, a sufficient weaker condition is that this sum divided by $`kM/m^3`$ tends to infinity for each fixed exponent. Neither condition follows from high rank of a single cut.

**Positive lift of an arbitrary pair.** Take $`R=C_m+Q`$ and real lifts of $R$ and $Q$ of total cost $L$, with arbitrary fibers. At a generic $`q_a`$ in the same relative open set also avoid nonpersistent ties between vertices of $Q$. The entire face of $R$ and therefore its full preimage in the positive lift are fixed locally on $`E_a`$. Use as variables the directions of the affine hull of that lift. The price pullback $`B_0`$ into their dual is injective because $R$ has full dimension. Let $`I_a`$ index the original inequalities tight throughout the lifted face. The pulled-back prices on $`E_a`$ lie in the span of the rows in $`I_a`$. Indeed they annihilate the direction space of that lifted face by linearity from the relative open patch. This space is the common kernel of its tight rows by the [averaging argument](pinning.md#5-one-price-one-graph-two-separate-costs). This uses no choice of one favorable preimage.

Apply (6) to these row normals after a fixed readout $P$ with $`PB_0`$ injective on mixed coordinates. Each tight row has a coefficient row on (1), found by choosing a representation on a basis. Exactly the same proof yields $`V(m-k)\le L-W`$ under this version of the hypothesis. Turn those tight rows into equations and project both faces on the ordinary retained coordinates. The image of the positive face is the sum of the target child and the image of the negative face. No cost reduction from the latter is needed. The unconditional binary word argument (5) has no such implication for arbitrary lifts.

## 5. A limitation of using just the two columns in (4)

One cannot assume all raw signed columns have small support modulo low rank, even when requiring that **both** signs occur on genuine weighted tests. Given any supplied exact graph there is an equivalent homogeneous graph with $`O(m^2)`$ additional comparisons but just $`O(\log m)`$ additional strict ones at **any input**. In it the sufficient premultiplication test following (6) fails for $`r\le d/4`$ and $`b_i\le d/16`$ on all added pairs, for every single $P$. The obstruction disappears when their exact cancellation is used. This tests the hypothesis, not the conclusion (8), and implies nothing against minimality.

Use $`K=2d`$ pairs and choose a real $`d\times K`$ matrix $D$ with algebraically independent entries over the rationals. No invertible $`d\times d`$ matrix $J$ makes $`JD`$ the sum of rank at most $`d/4`$ and a matrix with at most $`d/8`$ nonzeros per column. Otherwise $`D=J^{-1}(UV+S)`$ would have transcendence degree at most

```math
 d^2+(d+K)d/4+Kd/8=2d^2 .
```

At these endpoints the crude count is an equality. To get a strict deficit, take a basis of the rank part from $`r'`$ of its own columns. It needs only $`d r'+r'(K-r')`$ numbers, strictly fewer for $`r'\gt0`$, where $`r'\le d/4`$. For rank zero the strict bound holds directly. This contradicts the choice of $D$.

Here are the comparison gaps of the added pairs. Use the lowest register bit $`z_0`$ and put

```math
 s=[-w_{z_0}]_+,\qquad
 x=\frac{w_{x_1z_0}+(m+1)w_{x_2z_0}}2 .
```

In this construction $x$ denotes a scalar. Choose $N$ the smallest power of two at least $`(m+1)^2`$. Clip $x$ to $`[0,Ns]`$ with two comparisons, obtaining $u$. Start the list $`(Ns-u,u)`$. At each refinement of a list $h$ compute $`t_j=\min(h_j,h_{j+1})`$ for consecutive positions and use the next list

```math
 h'_{2j}=h_j-t_{j-1}-t_j,\qquad h'_{2j+1}=2t_j
```

with outside minima zero and the last odd entry omitted. Stop at length $`N+1`$. These are the usual piecewise linear hat functions. At length $`b+1`$ the value at position $j$ is $`[Ns-|bu-jNs|]_+`$. Indeed between two adjacent centers only those two entries can be positive and they sum to $`Ns`$. Subtracting their minimum and inserting twice it gives the interpolation on the two half intervals. For $`s=0`$ everything vanishes. Thus at most three minima per level compare different entries, and the total comparison count of refinement is $`N-1`$.

For $`0\le j\lt K`$ give two separate positive parts the same gap $`h_{2j}-h_{2j+1}`$. At most two pairs can be strict anywhere. At a square price $`s=1`$ and $`u=a_1+(m+1)a_2`$. Every index through $`2K-1`$ occurs. The pair has gap $`+N`$ or $`-N`$ at indices $`2j`$ or $`2j+1`$ respectively, persisting on nearby generic tests. The whole controller reads no mixed coordinate.

Let $`B_*`$ be the old raw matrix on the mixed coordinates only. Add the difference of the two positive parts for pair $j$ with vector coefficient $`B_* D_{:j}`$ to the old gaps, and use no other outgoing wires from that pair. This changes no old value. In the new matrix each first member has column of $A$ equal to that vector in the old rows and zero elsewhere. If both signed columns in (4) survive the proposed sparse test, their **sum** yields $`-P_{\mathrm{old}} B_* D_{:j}`$ modulo the shared space with support at most $`d/8`$. But $`J=P_{\mathrm{old}} B_*`$ is invertible by the mixed requirement, impossible.

All extra maxima are charged. They are lower order in the [baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md), yet are removable wholesale. Combining the identical pairs first reduces (6) to the original graph and permits zero columns for all these gates. In particular, failure of a test on supplied coefficients is insufficient evidence of a barrier for a minimum graph.

## 6. Verification boundary

[Thin.lean](Thin.lean) proves the one-row averaging and finite thinning inequality given the active count and potential decrease. It also proves the linear identity preventing both spans from staying fixed in a nontrivial thinning, using homogeneous coordinates for the affine weights. Lean 4.19.0 uses `propext`, `Classical.choice` and `Quot.sound`. The rank lower bound, numerical estimates, geometric applications, hat construction and dimension argument are hand proofs. [weighted.py](weighted.py) checks 90 small instances of (2) using two observation bases and correction ranks zero through two. It checks 2,788 dyadic inputs including actual square-price witnesses for every sign in three small sizes.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-restrict
python3 -B "$d/weighted.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Thin.lean")
node graph/github_math.cjs "$d/weighted.md"
```
