# One rectangle must reach arbitrarily many mixed positions

**TRANSFER · [faces](../../../../../../OBLIGATIONS.md) · author result.** Allow an inequality to pay in several incomparable blocks, charging a weight for each position it visits. Under the complete prefix readings, **even arbitrary position weights** controlled this way give at most $`a+o(n^3)`$ total. This removes the disjointness assumption of [the first-difference count](overlap.md). The obstruction already holds on raw correlation gaps and persists on every sum.

## 1. Scope and charge

Use $`n=3p`$, with $p$ selectors and two banks of $p$ bits each. Fix a constant $`0\lt\gamma\le1`$. At any tested position $`(a_t,b_t)`$ use a nonempty finite collection of histories. Each history is one [block as in (9)](overlap.md#claim). It fixes, per label, both bank prefixes ending immediately before the target bits. It includes all remaining bits free, with both toggles of each target. At least one row per trace on $`\gamma p`$ or more labels has the specified reading with one parity $`e_t`$ for that history. The labels can change with the history. Explicitly, on an eligible word of label $j$ the scaled raw price gap is

```math
 H_{t,u}=[X_{a_t}=u_j,\ Y_{b_t}=u_j\mathbin{\mathrm{xor}}e_t]. \qquad (14)
```

Other rows used in a local charge must also have (14), possibly with their own parity. All coefficients away from eligible words can be arbitrary subject to being actual prices. For each block take all its eligible atoms, with one or more translations per atom. Choose any preimages in the real lifts, with the column and its decomposition fixed across prices. Include all cross entries when testing rectangles. As before $`T=H+S`$, with $S$ the gap on the added point in $Q$. A rectangle is a product of a row set and a column set contained in the positive entries of $T$. It **visits** a position if it meets an own block there at a positive entry of $T$.

Assign each position a nonnegative weight $`\lambda_t`$ such that

```math
 \sum_{t\text{ visited by }A}\lambda_t\le1
 \qquad\text{for every positive rectangle } A. \qquad (15)
```

The same weight is used across that position's histories. Within each position take **any convex average** of the local signed charges satisfying [the unit test (7)](chain.md#1-the-proposed-charge-on-physical-inequalities). Write $`V_t`$ for this average. These choices can depend on the lifts.

**Conclusion.** Uniformly over all these choices,

```math
 \sum_t\lambda_t=o(p^2),\qquad
 \sum_t\lambda_t V_t\le a+4p\sum_t\lambda_t=a+o(n^3). \qquad (16)
```

The first conclusion needs (15) only for visits at raw positive cells. In particular, any constant cap on the number of positions visited by one rectangle leaves only $O(p)$ possible positions. Even allowing a growing cap and dividing the local charges by that cap fails to give cubic excess. Section 6 gives the accounting and the boundary for entrywise charges.

## 2. A simultaneous rectangle

Here is the stronger assertion that implies (16). Fix any integer $`L\ge2`$. There are constants $`K,\eta,c\gt0`$ depending only on $`L,\gamma`$. For all sufficiently large $p$, take any $K$ distinct positions with a common first bit $X$ and choose any one history at each. Select one row for each trace on the promised labels, then independently pick a uniform trace per position. With probability at least $`1-2^{-cp}`$, there are $L$ of these rows from distinct positions and a single positive rectangle on them that at each selected position contains at least an $\eta$ fraction of **its matched words**. The fraction is under uniform label and uniform suffixes with the two target bits set as in (14) for the selected row. Every cross gap on these columns is strictly positive already in $H$. Consequently any translations of the words work, even if they change with every column.

We prove the assertion. Order the $K$ positions by increasing second index. Write $`Y_s=Y_{b_s}`$ locally and $`J_s`$ for the shattered labels in the selected history at $s$. All the selected rows are functions of their own traces alone once the table and representatives have been fixed. The independent trace draws are a proof device. There is no randomness assumption on the lifts.

## 3. A rank estimate for sparse evaluations

We need the following estimate in both orders. At each of $r$ ordered indices choose a random affine form on $n$ bits. At index $i$ fix a list $`C_i`$ of between $`\alpha p`$ and $p$ inputs for a constant $`0\lt\alpha\le1`$. The vector of readings of the form of $i$ on $`C_i`$ is uniform on a product of two distinct real values per coordinate. The values can vary from coordinate to coordinate. No independence between indices is needed for this estimate.

Take $`r\gt8/\alpha`$ fixed. For some $`\delta=\delta(\alpha,r)\gt0`$ and all sufficiently large $p$, the probability that **every** form is nonzero on at most $`\delta p`$ members of **each** later list is less than $`2^{-\alpha p/8}`$.

Suppose the probability were at least this large. At each $i$ the corresponding event for its own form then has at least that probability. Record its nonzero supports on all later lists. Take $\delta$ small enough that $`r\delta\lt\alpha/4`$ and the number of possible records is at most $`2^{\alpha p/8}`$. Indeed for $`z=\sqrt\delta\lt1`$ a single list permits at most $`z^{-\delta p}(1+z)^p`$ supports by the binomial expansion.

At each $i$ fix a record accounting for probability at least $`2^{-\alpha p/4}`$. At least $`2^{3\alpha p/4}`$ distinct own readings occur, by uniformity. Their span has dimension at least $`3\alpha p/4`$ since projection onto independent coordinates of a subspace is injective. Choose forms independent on those own columns. In their span, killing every recorded coordinate costs at most $`r\delta p`$ dimensions. There remain at least $`\alpha p/2`$ dimensions, still independent on their own columns and zero on every later list. The contributions are independent across indices by taking the last nonzero component of a vanishing sum and testing on its own list. This requires $`r\alpha p/2\gt n+1`$ dimensions, impossible for affine forms. This proves the estimate.

## 4. Earlier rows leave many possible labels and signs

For a bit $B$ let $`\Delta_B H`$ be the value at one minus the value at zero, with all else fixed. Each such difference is affine in the bits since the raw gap is quadratic. Use the rank estimate on $`\Delta_X H_i`$. On the list at $s$ take one word per label in $`J_s`$, with fixed prefixes, $`Y_s=e_s`$, $X=0$ and the remaining suffixes zero. The own readings are $`u_j-1`$. Thus with $`\alpha=\gamma`$ we have constants $`r_1,\delta_1`$ for that estimate.

For an earlier index $i$ and a later $s$, mark $`(j,x)`$ with $`j\in J_s`$ when

```math
 (2x-1)\Delta_X H_i\gt0
 \quad\text{on the list word for }(s,j).
```

At a marked pair, $`H_i`$ is positive on **every** completion at $s$ having $X=x$. In fact the difference is independent of the free suffixes and of $`Y_s`$. Their interaction coefficients with $X$ vanish by toggling at $i$, where they are free and (14) ignores them. Nonnegativity at the other value of $X$ gives strict positivity at the marked value. A nonzero reading marks exactly one bit.

For a set $I$ of earlier indices, let $`P_s(I)`$ be the pairs marked by all of $I$, taking $`J_s\times\{0,1\}`$ when $I$ is empty. Whenever possible choose one marked bit $`x_j`$ per label by a fixed rule. Write $`J'_s(I)`$ for the resulting label set. Crucially, this uses neither the row at $s$ nor any later row.

We use a finite averaging observation. If $N$ sets in a probability space each have measure at least $d$, some $\ell$ distinct sets have intersection of measure at least

```math
 B(d,\ell)=(d/2)(d/4)^\ell
 \quad\text{when }N\ge4\ell/d.
```

At least $d/2$ of the space belongs to at least $`dN/2`$ sets by averaging. At each such point, in $\ell$ successive draws without replacement, each conditional probability of another hit given the preceding hits is at least $d/4$. Average over the draws.

Use uniform measure on all $2p$ label-bit pairs. Whenever every earlier index marks more than $`\delta_1 p`$ pairs at $s$, the observation supplies $I$ of any given size at most $L$ from sufficiently many earlier indices with $`|J'_s(I)|\ge\beta p`$, where

```math
 \beta=\min\{\gamma,B(\delta_1/2,L)\}.
```

Each label accounts for at most two pairs. Section 5 makes this conclusion simultaneous on a subsequence.

## 5. Later rows and one rectangle

Fix $I$ of size at most $L$ and condition on just its row choices. For each later $s$ with $`|J'_s(I)|\ge\beta p`$, take a new list of words on those labels. Set $`X=x_j`$ and $`Y_s=x_j\mathbin{\mathrm{xor}}e_s`$, with the given prefixes and all remaining suffixes zero. Use the **first difference in each row's own second bit** $`\Delta_{Y_h}H_h`$ at index $h$. These are affine forms on the same $n$ bits even though the differentiated bit varies. Their own readings at $s=h$ are

```math
 [u_j=x_j]\big(2(x_j\mathbin{\mathrm{xor}}e_s)-1\big).
```

These are independent two-valued readings even after fixing $I$. Apply Section 3 in reverse order with $`\alpha=\beta`$, giving constants $`r_2,\delta_2`$.

If $h$ is later than $s$ and its form is nonzero on more than $`\delta_2p`$ list words of $s$, it gives many actual positive gaps on the corresponding completions. For each such label the affine difference is nonzero on at least half the suffixes other than $`Y_h`$. Either it is a nonzero constant there, or one can flip a free bit with a nonzero coefficient. The bit $`Y_h`$ itself is free at $s$. At least one of its two values gives positive gap when the difference is nonzero. Thus on uniform labels and suffixes, the set with $`j\in J'_s(I)`$, targets set to the chosen pair and $`H_h\gt0`$ has measure at least $`\delta_2/4`$.

For a set $F$ of later indices let $`E_s(I,F)`$ be the intersection of these positive events, retaining the label requirement also when $F$ is empty. Put

```math
 \rho=\min\{\beta,B(\delta_2/4,L)\}.
```

When many later forms have the stated number of nonzero readings, the averaging observation supplies $F$ of any prescribed size at most $L$ with $`\Pr(E_s(I,F))\ge\rho`$. This set still does not consult $`u_s`$. Conditional on all rows except $s$, whenever the measure is at least $\rho$, at least $`\rho p/2`$ labels each have conditional suffix measure at least $`\rho/2`$. On these labels the own bits agree with the chosen bits independently with probability one half. Except with exponentially small probability at least one quarter agree. Indeed for $M$ such labels and $Z$ agreements,

```math
 \Pr[Z\lt M/4]\le 2^{M/4}\mathbb E\,2^{-Z}
 =2^{M/4}(3/4)^M .
```

Hence at least $`\eta=\rho^2/16`$ of all matched words meet every earlier and later requirement.

**Simultaneous choices.** Here are the quantifiers for the subsequence argument. Choose a constant length $N$ so large that

```math
 N-L-1\ge \max\{r_1,r_2,8L/\delta_1,16L/\delta_2,L\}.
```

Take $K$ large enough for a homogeneous subsequence of length $N$ for each of the following finitely many yes-or-no tests on ordered tuples. Each test is applied at its own fixed tuple length, with $`|I|,|F|\le L`$. The members of $I$ precede $s$ and those of $F$ follow $s$.

1. For $`i\lt s`$, does $i$ mark more than $`\delta_1 p`$ pairs at $s$?
2. For $I,s$, is $`|J'_s(I)|\ge\beta p`$?
3. For $I,s,h$ with $`s\lt h`$, does the later form have more than $`\delta_2 p`$ nonzero readings on the new list of $s$?
4. For $I,s,F$, is $`\Pr(E_s(I,F))\ge\rho`$?

This is finite Ramsey selection. For completeness, a fixed finite coloring of increasing tuples admits arbitrarily long homogeneous subsequences given a sufficiently long input. Induct on tuple length, with pigeonholing for singletons. Select successive first elements, thinning the remaining tail at each step by induction so tuples beginning at the chosen element have constant color on that tail. Prescribe sufficiently many such steps by choosing the required tail sizes backwards. Pigeonhole the colors of the chosen elements. Iterate the finite statement over the list of tests.

Before selection, apply the first rank estimate to every $`r_1`$-tuple. Apply the second rank estimate for every fixed $I$ and $`r_2`$ later indices with large lists, conditioning on $I$ as above. Apply the agreement estimate for every fixed $I,s,F$ with large intersection, conditioning off $s$. There are only constantly many choices since $K$ is fixed independently of $p$. A union bound makes all three conclusions simultaneous with probability at least $`1-2^{-cp}`$ for some $`c\gt0`$. Thus no rank estimate or independence claim is conditioned on the selected subsequence.

On the homogeneous subsequence, test 1 must be yes by the first rank estimate. Test 2 must be yes for each size by averaging at the last index. For each size of $I$, fix the first such indices. Test 3 must be yes by the second rank estimate on the remaining indices. For test 4, fix $s$ immediately after those first indices, and average over the later ones. This forces yes for each pair of sizes, including the empty cases by the definitions. Take any $L$ members. At each $s$ among them let $I,F$ be all the others before and after it. The simultaneous agreement estimate gives the required fraction of columns. Taking their union over $s$ and using these $L$ rows gives the asserted rectangle.

## 6. Consequences for physical charges

For any fixed $`\epsilon\gt0`$, choose $`L\gt\max(1,1/\epsilon)`$. If a first bit has at least $K$ positions with $`\lambda_t\ge\epsilon`$, choose a history at each and use Section 2. Their common rectangle at $L$ positions violates (15). Thus at most $`(K-1)p`$ positions can have this much weight. Every weight is at most one by a single raw positive cell. Therefore

```math
 \sum_t\lambda_t\le (K-1)p+\epsilon p^2.
```

Let $p$ grow first and then let $\epsilon$ decrease. This proves the first part of (16), using only visits to raw positives. The same argument with $L$ one larger than a fixed visit cap gives the linear count of positions. Either bank orientation can be treated separately.

To see precisely which lower bound fails, take fixed preimages for the selected points and a dual optimum per price of any positive lift. Each of its $b$ physical inequalities gives one nonnegative product dominated by $T$, with support a positive rectangle if nonempty. Its charge in a visited position is at most one before weighting, by the local unit tests and convex averaging. With full (15) the weighted sum is thus a valid lower bound on $b$. Repeat this argument for the $a$ products of any negative lift giving $S$. They are dominated by the same $T$ and pay at most $a$ in total. For $H$, within each history the columns have at most $4p$ types by label and target bits. Keeping one type at a time and setting the other columns to zero gives a product dominated by the local $T$. The raw contribution per position after averaging is therefore at most $4p$, proving (16). This accounting uses the [physical product argument](chain.md#1-the-proposed-charge-on-physical-inequalities) with no restrictions on fibers, ties, coefficients or shared inequalities.

Consequently these charges cannot force the needed $`\Omega(n^3)`$ contradiction under $`a=o(n^3)`$. Padding to $`(Q+R,2R)`$ still gives a negative cost of at most $a+b$ under the hypothetical subcubic sequence. All the rectangle witnesses survive any changes of preimages, optimizer choices or replacement of the pair preserving the raw readings. The proof already works for $Q$ a point.

**Boundary.** This is a lower bound on the necessary overlap of complete tests. No upper bound on lift size follows. The argument uses one row at each of the $L$ positions. It gives no constant fraction of *all rows*. A unit test that charges rectangles by actual sampled entry mass, or uses restrictions on products occurring in a specific lift, need not satisfy (15). Nor does the proof address freely summing distinct histories at one position with unrelated charges instead of the stated averaging. In the [earlier mixed proof](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-motion/review.md) it is precisely the full mass calculation over histories and masks that permits a small charge despite large overlap. That proof requires the earlier movement hypothesis. Extending its entrywise control to arbitrary changing translations remains open.

## 7. Sources and verification

[The disjoint count](overlap.md) at `20afdd9581aaf18544eed0bbcd15d93d86d875bc` needs only a logarithmic number of shattered labels for its counting statement. The result here requires a linear number and tests all position weights simultaneously. For the comparison with generalized fooling sets, Fiorini, Kaibel, Pashkovich and Theis, [v2, Section 5.4, pages 20–21](https://arxiv.org/pdf/1111.0444v2#page=20), [journal](https://doi.org/10.1016/j.disc.2012.09.015), consider counting individual support entries per rectangle. Our obstruction concerns visits to entire positions containing structured row and column families. The two rank estimates and simultaneous choice argument above are self-contained.

[Prior search and snapshot](checks.md) covers both identifiers of that paper. I also searched for positive rectangles, overlap, first differences and fooling sets locally and publicly, including Ramsey and fractional packing bounds. The local semantic index warned of stale data. The offline preprint lookup in both directions returned 20 incoming S2AG links and zero outgoing, seven incoming Crossref links and eight outgoing. No exhaustive priority claim follows.

[Incidence.lean](Incidence.lean) verifies the dimension cost of annihilating the recorded supports while retaining independent diagonal readings, disjointness from earlier spaces, the strict corner and slope implications, two averaging inequalities and the weight contradiction. The seven axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The selection of the row spaces, support counts, probability bounds, finite Ramsey argument and full inference for lifts remain hand proofs.

[incidence.py](incidence.py) checks the local inequalities with exact arithmetic. Four-bit quadratic tables with coefficients in $`\{-1,0,1\}`$ shifted by the minimum give 1,458 first-bit checks and 161,838 later-bit checks, including 2,803 events of probability exactly one quarter. It also checks eight own readings, 14,637 probabilities without replacement, 5,237 density implications, 729 support eliminations in binary vector spaces and the binomial tail for label counts from one through 128. No numerical inference about $K$ or the asymptotic decision is used.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-transfer
python3 -B "$t/incidence.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Incidence.lean")
node graph/github_math.cjs "$t/incidence.md"
node --test graph/test_markdown_math.cjs
```
