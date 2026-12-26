# The mismatch survives on count profiles with a genuine upper construction

LIFT · strengthened [budget counterexample](budget.md) · [actual model](integral.md)

The first example uses independent choices on individual words. Here the **represented law** can be taken constant on elementary count tuples, with matching logarithmic upper and lower bounds on its true cost. The relaxed list still uses the very same words across all its labels.

Let $`b=b(n)`$ be any integer sequence tending to infinity with $`b\le\log n`$. This is a group count, distinct from the central probability $b_n$. There are laws $Q_b$ within the original TV tolerance $`1/100`$ with the following properties.

1. Each law has one integral list of weighted uniform components satisfying **all** of [the relaxed tests (14)](budget.md#exact-tests-being-retained), including every specified substitution and tilt. Its length satisfies $`b_n^2 K\to7/150`$. The main supports are disjoint and each has one prescribed residue class modulo four in each block.
2. Each block can be split into $b$ groups with sizes differing by at most one, so $Q_b$ depends only on their $2b$ negative counts. The law has an **exact** genuine quadratic list of length at most $`n^{b+o(b)}`$ using limits.
3. For any law $Q'$ within TV $`1/250`$ of $Q_b$, its adaptive score price $`V(Q')`$ from [the earlier comparison (1)](https://github.com/amcnamara/research-complexity/blob/216680fa433d0e6f650dcff60f6a01c54c89031a/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-adaptive/comparison.md#model-and-weak-duality) is at least $`n^{b-o(b)}`$. This lower-bounds every genuine list for $Q'$.

In particular if $`K_{\rm true}(Q_b)`$ denotes the smallest number of genuine labels for **this law exactly**, then

```math
 \lim_{n\to\infty}\frac{\log K_{\rm true}(Q_b)}{b\log n}
 =\lim_{n\to\infty}\frac{\log V(Q_b)}{b\log n}=1 .
 \qquad (22)
```

This is a separation between the retained tests and the actual price at a common law. It is compatible with a linear list elsewhere in the original TV ball. No hypothesis on the shapes of near-extremizers is used.

## Construction and exact upper bound

Use (16) with the same probabilities and main-label counts, but now take $`B=\lceil n/b^{1/10}\rceil`$ buckets per partner group. Keep only words in a window $W$ where every group of size $v$ has negative count within $`\sqrt{4v\log n}`$ of $`v/2`$. The omitted fraction of the full cube is at most $`4b n^{-8}`$ by the binomial tail bound. Set all masses outside $W$ to zero before normalization.

Write $`c(x)`$ for the vector of group counts. Independently for every tuple of heavy parity choose a hole indicator of mean $d$ and for every tuple of first-light parity a promotion indicator of mean $9d$. On $W$ use the choices of (16), sharing **only** these indicators across each tuple. At a surviving heavy word the conditional probabilities of main and partner assignments are $`p/(1-d),a_i/(1-d)`$. Conditional on the table, assignments and bucket choices at distinct words are independent. In the first light cell promotion gives a fourth unit. Thus the **sum** depends just on the counts even though the individual supports may vary within each tuple.

For a uniform word of the original heavy cell, the maximum probability of one tuple is bounded by

```math
 w=4\prod_{\text{groups of size }v} b_v
 \le 4(C b/n)^b = n^{-b+o(b)}
 \qquad (23)
```

with some absolute constant $C$, since there are $2b$ groups. The same bound holds for each parity cell. Consequently each weighted average of independent hole or promotion indicators over its original cell, including a restriction to the window, has variance at most $w$. With probability tending to one each differs from expectation by at most $`n^{-2}`$. Window loss is $`o(n^{-2})`$ in total mass since the unnormalized word heights are bounded by $h$. As in (16), the common normalization costs $`O(n^{-2})`$ in sum norm. TV from $P$ stays within $`1/100`$.

Each nonempty tuple is a uniform visible quadratic limit, by imposing its counts with negative squared count deviations and sending their common coefficient to infinity in magnitude. Give it its actual normalized mass. The number of tuples in the window is at most

```math
 \prod_{\text{groups of size }v}(2\sqrt{4v\log n}+2)
 \le (C' n\log n/b)^b=n^{b+o(b)} .
```

This representation uses neither hidden spins nor knowledge of the random assignments used to certify (14).

## Lower bound around the same law

Use as $Z$ the heavy words whose tuple was designated a hole, **including** those outside the window if so designated. For any strict quadratic threshold $S$ in the heavy cell, put $`w_c=|S\cap\{x:c(x)=c\}|`$. Then $`\sum_c w_c^2\le mw|S|`$. Independence of the tuple indicators and the same centered moment bound as for (20) give, simultaneously with probability tending to one,

```math
 d|S|-|Z\cap S|\le\sqrt{L_n mw|S|},\qquad
 L_n=(4+2n+\tbinom{2n}2)\log(m+1) .
```

The union bound still uses the full threshold count on the words. The [score and TV calculation of (21)](distance.md) now gives a price at most $`hL_n mw/(2d)`$ per genuine label. The value at $Q_b$ still tends to $`221/45000`$. Discarding the tails changes it by $o(1)$. Therefore

```math
 V(Q')\ge\frac{2d}{H L_n w}
 \left(\frac{221}{45000}-\frac1{250}-o(1)\right)
 \ge n^{b-o(b)} .
 \qquad (24)
```

Only $`O(\log n)`$ is lost in the logarithm from $L_n$. This proves the lower side and, with the exact upper, (22).

## Why the relaxed tests still hold

There are two sources of randomness. Conditional on **any** table, all support decisions are independent across words. Thus the previous concentration estimate for (15) applies simultaneously with error $`M/n^3`$ about the conditional expectations. Here $`M=2^k`$ is the number of parameter words in the given substitution. It remains to control those conditional expectations, including when the substitution concentrates on atypical tuples.

Call the nonempty-mask pair test large when **each** of $`d_a,s_a-d_a`$ is at least $`n/\sqrt b`$, and call a single test large when both $`s_a`$ are at least $`n/\sqrt b`$. These definitions concern the two-product tests. The empty mask repeats the single test. Conditional word probabilities are always $`O(1/B)`$ for partner labels and $`O(1/n)`$ for main labels. Thus single-product tests fit directly as in (15). For two products the non-large single tests have $`R/M\gg b^{1/4}/n`$, and the non-large pair tests have $`W_g/M\gg b^{1/4}/n^2`$. These absorb even the crude conditional counts since $`1/B\le b^{1/10}/n`$ and $`1/B^2\le b^{1/5}/n^2`$. Pair membership probabilities multiply conditional on the table at distinct words.

### A bound for substituted count atoms

Under an allowed substitution the count vector is an integer affine function of the $k$ parameter bits. For every parameter active in a product, the vector coefficient is nonzero since some original block uses that parameter an odd number of times. Each coordinate of the vector occurs nontrivially for at most $`\lceil n/b\rceil`$ parameters. This holds even with opposite signed copies and cancellations.

For any collection of at least $`n/\sqrt b`$ such active parameters, the sum of their coefficient vectors times independent fair bits has largest atom at most $`n^{-20}`$ eventually. Here are details. Fix $`j=60`$. Any subspace of dimension below $j$ contains at most $`j\lceil n/b\rceil`$ of the nonzero columns counted with multiplicity. Choose at most $j$ coordinate positions where projection is injective on the subspace by linear elimination. Every nonzero column in it touches one of those coordinates. Since $b$ tends to infinity, we may repeatedly take $j$ independent columns, deleting them before continuing, for $`r\gg n/\sqrt b`$ disjoint groups, where the implicit constant is fixed.

By Fourier inversion on the integer lattice, each atom is bounded above by the integral over the unit torus of the product of $`|\cos(\pi v\cdot\theta)|`$ for the columns $v$. Ignore columns outside the chosen groups. Apply Hölder with exponent $r$ to the $r$ group products. Within each group the $j$ linear forms modulo one at uniform $`\theta`$ are jointly uniform on the $j$-torus. Indeed every nonzero integer frequency gives a nonzero combination of the independent columns, with integral zero. Hence the atom is at most

```math
 \left(\int_0^1|\cos(\pi u)|^r\,du\right)^j
 \le (C''/\sqrt r)^j\le n^{-20}.
 \qquad (25)
```

For the middle inequality bound the integrand by a Gaussian in distance to the nearest integer, using the Taylor expansion at the endpoints and compactness elsewhere. The last inequality uses $`b\le\log n`$. The same argument applies when all selected columns are doubled.

In every large test (25) bounds the fraction of words of any one tuple. In large pair tests it also bounds the fraction with $`c(x)=c(x^g)`$, since the difference uses doubled columns on the flipped parameters. These exceptional pairs have proportion at most $`n^{-20}`$.

### Table concentration

Average each conditional expectation in (15) **over the words**, dividing by $M$. Changing a single tuple indicator affects its summands only at words having that tuple, or whose mate has that tuple. The change is at most twice the tuple's fraction, since cell signs are fixed and probabilities lie in $`[0,1]`$. The sum of squared bounds is at most $`4 n^{-20}`$ by (25) in each large test. Expose the independent indicators successively. Conditional expectation increments have mean zero and range length at most the corresponding change bound, by coupling the remaining indicators identically. The same log moment estimate gives probability at most $`2\exp(-n^{14}/2)`$ of deviation above $`n^{-3}`$. This permits the same $`\exp(O(n^3))`$ union bound.

Thus one can use **unconditional** expectations in every large test up to total error at most $`2M/n^3`$ with high probability. In each pair test, except on the $`n^{-20}`$ fraction just bounded, the two table entries used are independent when both are needed. The original expected counts therefore apply with the added window condition on both words. For the main tests one can drop the window in the positive upper bound. The previously proved class frequencies and margins suffice since the active sizes under consideration are even larger than $`\sqrt n`$.

### A window in the partner discrepancy test

For a partner, we need (18) now intersected with the window at the tested word and, in a pair test, at its mate too. Those conditions are an intersection of at most $8b$ affine halfspaces after substitution.

On $s$ signs, the absolute parity sum on the intersection of a quadratic threshold and $t$ affine halfspaces divided by $`2^s`$ is at most

```math
 b_u+t u/\sqrt s\qquad(1\le u\le s).
 \qquad (26)
```

To prove this, choose $u$ uniform distinct variables to leave free and fix the rest uniformly. Inside the resulting subcube replace the conjunction by its value at one independent uniform completion. The expected normalized discrepancy with the conjunction so frozen is at most $b_u$ by the one-block threshold bound. For an affine halfspace on $s$ signs the sum of the probabilities of changing membership on a single-coordinate flip is at most $`\sqrt s`$. Orient each sign so that the halfspace is increasing. For its sign-valued function $f$, the flip probabilities are precisely $`\mathbb E[f(x)x_i]`$ by conditioning on the other variables. Their sum is bounded by Cauchy against $`\sum_i x_i`$. Resample the selected variables one by one. At every step the word is uniform conditional on the chosen indices, and a change is bounded by the corresponding flip probability. Averaging the indices and taking a union bound over the halfspaces gives the second term of (26).

Use (26) with $`u=\lfloor s^{1/3}\rfloor`$ on each changed block, fixing the other parameters first. The normalized discrepancy in (18) becomes at most $`O((1+b)(n/\sqrt b)^{-1/6})`$. This is $`o(b^{-1/5})`$ for $`b\le\log n`$. Multiplying by the single or paired inclusion factors $`O(1/B)`$ and $`O(1/B^2)`$ leaves $`o(1/n)`$ and $`o(1/n^2)`$ respectively. These fit $`R/M`$ and $`W_g/M`$ uniformly. The concentration and exceptional-pair errors fit as well. This finishes the simultaneous test proof.

All uses of independence in this construction concern the choice of one witness. The resulting laws use one normalized list each. Group counts here design an adverse example for the relaxed tests. They impose no symmetry on a competing actual list in (24).
