# Independent check of the depth-five lower bound

**Confirmed for both output gates.** For the families in the question, a nonnegative real circuit with at most five operation gates per path computing the exact shifted coefficient polynomial needs $`2^{\Omega(n)}`$ gates, wires or formula leaves for every $`2^{-hn/12}\le\epsilon\le1`$. The printable address construction gives $`K=\Theta(n^2)`$ and the claimed range in $K$. This is about exact formal coefficients with nonnegative weights. On Boolean assignments the DNF itself is a tautology.

I checked [unary.md](https://github.com/amcnamara/research-complexity/blob/3caa85c56ce9bd47e2785a18e659a4a20f016046/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-depth/unary.md) and its [depth-four inputs](https://github.com/amcnamara/research-complexity/blob/3caa85c56ce9bd47e2785a18e659a4a20f016046/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-depth/depth.md) at `3caa85c56ce9bd47e2785a18e659a4a20f016046` only. All five digests match the [record](../../results/bt-review-four.json). The frozen disclosure includes my earlier context, depth-four and grid checks and the earlier idea to charge large blocks by leaf counts. I had not seen the depth-five proof. My tests targeted shared medium factors, partial selector exposure, a product output, the smallest shift and the address construction.

I use simple three-edge-connected graphs with fixed maximum degree bound $`\Delta`$ and fixed edge expansion lower bound $h$ for sets of at most half the vertices, with $`0\lt h\le\Delta`$. Exactly one vertex is charged. Each of the $m$ edges has a private word of $`r=O(\log N)`$ bits selecting one of $`N\ge2m^2`$ shared locations. The address is uniform and every point probability after fixing at most $r/8$ bits is at most $`\rho`$, with $`m^2\rho\le2^{-193}(h\ln(2)/(4096\Delta))^2`$. On each assignment the required coefficient is the number of satisfied terms minus $`\epsilon`$, on the monomial choosing one variable per bit. There are $`K=N+mr`$ such blocks. All other coefficients are zero.

## Cost of arbitrary reuse

Let $I$ be the event that independent uniform raw words give distinct addresses. Then $`\Pr(I)\ge1-\binom m2/N\ge1/2`$. Each pair of roles contributes at most one true collision term. Each vertex contributes at most one true violation term. A collision suffices for a true term, and without a collision the violation count is odd. On $I$, every choice of the unused data gives the same table on the live edges. Write $`z_e=(-1)^{a_e}`$ for the sign of the data bit selected by edge $e$, $`D_v`$ for the incident edges and $`c_v`$ for the charge. The table is

```math
T(z)=\frac n2-\epsilon-\frac12\sum_v(-1)^{c_v}\prod_{e\in D_v}z_e .
```

On **all** raw and data assignments the shifted table lies between zero and $`M=\binom m2+n`$. This global bound matters because a large summand maximum could occur on colliding addresses.

Prune zeros and ignore zero-weight edges. For any occurrence of a gate fix the other choices on a path to the output, including one monomial per product sibling. Every gate monomial extends with this same context to a full monomial, since coefficients cannot cancel. Thus every gate has one fixed set of bit blocks, sums preserve it and products partition it. Empty scopes can be replaced by scalars.

**Gate counting when inputs are free.** The fan-in bound in the pin involves $K$, which could be much larger than any fixed exponential in $n$. The following count supplies the missing size comparison for this convention. On $I$ the table $T$ has mean $`n/2-\epsilon\ge n/4`$ and maximum at most $n$. At least one eighth of the $`2^K`$ full monomials therefore have positive coefficient. In a parse, a nonconstant gate cannot occur twice. Its two occurrences would diverge at a product, contradicting disjointness. With $s$ operation gates, each nonconstant sum chooses from at most $s$ gate children and at most two distinct direct variables, because all its children have the same scope. Parallel edges can be combined. Complete the choices at unused sums arbitrarily. The choices determine a monomial, giving

```math
2^{K-3}\le(s+2)^s,\qquad K\le3+s\log_2(s+2).
```

After merging constants the maximum fan-in is at most $2K+s+1$. Unfolding at most five operation levels therefore costs polynomially many leaves in $s$. A wire count already bounds fan-in. It suffices to lower-bound the number $S$ of formula leaves. Flatten equal adjacent operations and pad shorter paths with unary identities, preserving $S$.

## An independent product-root test

For any two adjacent edges, pin the other bits at their common vertex $v$ to zero and average the bits outside its star. Every other star has a free edge by simplicity and minimum degree three. The resulting two-by-two matrix has diagonal $A+B$ and off-diagonal $A-B$, with $`A=n/2-\epsilon`$ and $`B=-(-1)^{c_v}/2`$. Its determinant $`4AB`$ is nonzero, including at $`\epsilon=1`$. Two different root factors would yield a rank-one matrix or zero, since the averaging is independent across disjoint scopes. Any two data locations can be placed on these two edges in a valid injection. Hence one child contains **all** data blocks.

For a $`\Pi\Sigma\Pi\Sigma\Pi`$ root, that child begins with a sum. Distribute the product of all other children over this sum as one raw-only multiplier, keeping its value as a table. Each new summand is still bounded by $M$. The multiplier has empty data scope, so, after normalization, its restriction costs at most one. Single variables in the distinguished child's bottom products are unary tables. Consequently both roots reduce to at most $S$ top products of disjoint factors. For a $`\Sigma\Pi\Sigma\Pi\Sigma`$ root this follows directly from the scope rule. Each factor with data is a sum of at most $S$ products of nonnegative unary tables. This route avoids any need for a common scalar across different injections.

## The signed functional

For $`d=\lceil hn/2\rceil-1\ge\Delta`$ eventually, sum the normalized Walsh coefficients on cuts $`\partial U`$ with $`|U|\lt n/2`$ and $`|\partial U|\le d`$, weighted by $`(-1)^{\sum_{v\in U}c_v}`$. Connectedness gives unique representatives here. The empty cut and stars give $`\Lambda(T)=-\epsilon`$.

On an indicator fixing a set $F$ of edges, each contributing cut is contained in $F$ and contributes a signed $`2^{-|F|}`$. For $`|F|\le d`$, deleting $F$ leaves a component containing more than half the vertices, or summing edge expansion would give $`hn\le2d`$. All unions of the other components contribute. Their signs multiply, so the sum is nonnegative. For $`|F|\gt d`$, with $p$ remaining components there are at most $`2^{p-1}`$ contributing cuts by complement pairing. Three-edge connectivity gives $`3(p-1)\le2|F|`$. The loss is at most $`2^{-|F|/3}\le2^{-hn/6}`$. A unary product divided by its positive maximum is a mixture of these indicators, by expanding each normalized unary as a mixture of one and an indicator. Thus for any decomposition into unary products the sum of their maxima, called the charge below, must be at least $`\epsilon\,2^{hn/6}`$ if they sum to $T$.

## A common sample for all products

Set $`\eta=h\ln(2)/(4096\Delta)`$. Assume $`S\le2^{m/2}`$, since $`m\ge3n/2`$. On $I$ pin the raw words and average every unused data bit fairly. In the formal polynomial the latter substitution sets both variables for that bit to one half. Independence makes a product on disjoint scopes commute with averaging. This operation preserves the whole target table on the selected bits.

For one top product normalize every nonzero factor by its maximum over its own raw and data bits. Disjointness implies that the product of the maxima, with any outer weight, is at most $M$. The data sets $`B_j`$ partition the locations up to empty parts. The numbers $`u_{ej}`$ of raw bits of role $e$ in those factors sum to $r$ for each role. These sets and counts are fixed before any sampling. They may vary between top products.

* For $`|B_j|\le\eta N/m`$, expand the restricted table on all but one live bit. With $a$ live bits the charge is at most $`2^{\max(0,a-1)}`$, using the normalized maximum bound. Write $D$ for the number of repeat hits to these small parts.
* For $`|B_j|\gt\eta N`$, keep the given unary expansion. There are at most $`1/\eta`$ such parts, each costing at most $S$ because every summand is bounded by one.
* There are fewer than $`m/\eta`$ remaining medium parts. For a summand of one such factor, let $p$ be its data mean at the given raw bits, and write each nonzero data unary divided by its mean as $`1+\beta_x z_x`$. Omit identically zero terms. Put $`b_x=\log_2(1+|\beta_x|)`$ and $`L=\sum_x b_x`$. Only $p$ can vary with raw bits. Across summands $`\sum p\le1`$, and individually $`p2^L\le1`$. The restricted maximum is $p$ times two raised to the sum of biases $`b_x`$ on the live locations.

The terms with $`L\gt2m`$ therefore cost at most $`t=S2^{-m}`$ per factor in total. For each medium factor sample one remaining label with its weight $p$, using a zero-bias dummy for the leftover probability. Use conditionally independent samples given all raw words, including words with collisions. The expected power of two for the selected label is at least one, so multiplying it by $1+t$ pays for the discarded terms as well. This is an alternative to dividing each weight by $1+t$ as in the pin.

Write $H$ for hits by role $e$ in a medium part $j$ with $`u_{ej}\gt r/16`$. For each other medium hit, charge the sampled label's bias at the address. Let $X$ be their sum. On $I$ the top product costs at most

```math
M S^{1/\eta}(1+t)^{m/\eta}\,2^{D+H}\,\mathbb E[2^X\mid\text{raw words}].
```

### Feedback between selectors

My check takes the expectation **with replacement** throughout, paying $`1/\Pr(I)\le2`$ just once for the nonnegative bound. Count hits with multiplicity on invalid samples. The decomposition itself is needed only on $I$.

After $i$ draws, the next role hits an already visited small part with probability at most $`i\eta/m`$. At most sixteen medium parts read more than a sixteenth of this role, so the probability of an $H$ hit is at most $`16\eta`$. These two events are disjoint. Iterating conditional expectations gives

```math
\mathbb E\,4^{D+H}\le\prod_{i=0}^{m-1}\left(1+3(i\eta/m+16\eta)\right)\le \exp((99/2)\eta m).
```

For fixed raw words and labels, sample a common set $J$ by retaining each medium factor with probability $1/32$ independently. A role is free when the retained factors read at most an eighth of its bits. In $`X_J`$ count only hits to retained parts by free roles. Given retention of a hit's own part, at most $r/16$ bits are already exposed there, and the expected additional exposure is at most $r/32$. Thus each light hit survives with probability at least $1/64$. Jensen's inequality gives

```math
8^X\le\mathbb E_J 2^{192X_J}.
```

[Thinning.lean](Thinning.lean) checks this for arbitrary fixed nonnegative hit weights, using only single and pair retention bounds. It requires no independence between the hits.

Now fix $J$. Reveal just its raw bits and its sampled labels. The joint probability of a completion of the raw bits and the observed labels is its uniform raw mass times the product of the retained local label probabilities. The other label probabilities have summed to one. That product is constant across completions. Thus the remaining bits are independent fair bits, even if the retained labels carry information about many roles. This step would be invalid with an injection condition still in force.

The free set is determined by the read counts and $J$ alone. At a location $x$ let $`b(x)`$ be the retained sampled bias there, zero if absent. The disjoint data sets give $`0\le b(x)\le1`$ and $`\sum_x b(x)\le2m^2/\eta`$. We have $`X_J\le\sum_{e\ \mathrm{free}}b(A_e)`$ because the right side can also include hits already charged to $H$. Each free role's address has point masses at most $`\rho`$. The chord bound for the exponential and the hypothesis give

```math
\mathbb E\,2^{192b(A_e)}\le1+2^{192}\rho\sum_x b(x)\le1+\eta .
```

[Free.lean](Free.lean) checks this estimate and its multiplication under the conditional product law. Hence $`\mathbb E\,8^X\le(1+\eta)^m`$. Cauchy–Schwarz on $`2^{D+H}`$ and $`2^X`$, using $`4^X\le8^X`$, gives $`\mathbb E\,2^{D+H+X}\le\exp(26\eta m)`$. In the pin's Hölder calculation, sampling without replacement at most doubles the two hit probabilities. The expectations of $`8^D`$ and $`8^H`$ are then at most $`\exp(7\eta m)`$ and $`\exp(224\eta m)`$. The third moment bound for $`2^X`$ incurs a factor at most two upon removing the injection condition. Taking cube roots gives the stated $`2\exp(78\eta m)`$ bound.

### Smallest shift

For large $m$, $`(1+t)^{m/\eta}\le2`$. Sum over at most $S$ top products under the same sampling distribution. Using the looser exponent of the pin,

```math
\epsilon\,2^{hn/6}\le4M S^{1+1/\eta}\exp(78\eta m),\qquad 78\eta m\le hn(\ln 2)/24.
```

At $`\epsilon=2^{-hn/12}`$ this still gives $`S^{1+1/\eta}\ge2^{hn/24}/(4M)`$. Larger shifts only strengthen it. Since $M$ is polynomial in $n$ and $`\eta`$ is fixed, the conclusion follows.

## Printing the addresses

Two tempting choices fail. A projection onto the first $b$ bits with $`r=8b`$ can be made constant by fixing those bits. Taking a separate parity of eight bits per coordinate permits $`\lfloor b/8\rfloor`$ coordinates to be fixed. This multiplies a point probability by $`2^{\lfloor b/8\rfloor}`$, unbounded at the intended quadratic pool size.

Choose a fixed integer $`C_0\ge2^{193}/\eta^2`$, round $`C_0m^2`$ up to a power of two $N$, and set $`b=\log_2 N`$, $r=8b$. For the row construction in the pin, the forbidden fraction at each greedy choice is at most

```math
2^{b-r}\sum_{i=0}^b\binom ri \le 2^{2b-r}(3/2)^r=\left(\frac{3^8}{2^{14}}\right)^b\lt1 .
```

Choose the first binary row outside all balls of radius $b$ around the previous span. The sum bound follows by weighting the shell of radius $i$ by $`2^{b-i}\ge1`$ for $`i\le b`$ and completing the binomial sum. Every nonzero combination retains a nonzero coordinate after any $b$ columns are deleted. Take the address to be the vector of binary dot products with these rows. The remaining linear map has full row rank, and each pin only adds a translation. All addresses thus have conditional probability $`1/N`$, meeting the bound on $`m^2\rho`$. Searching at most $`2^r=N^8`$ candidates against at most $N$ span elements per row takes polynomial time. The map itself can be tabulated within polynomial time as well.

Distinct raw words matter even if they have identical addresses. The number of printed terms is at most $`\binom m2 2^{2r}+n2^{(r+1)\Delta}`$, with width at most $`\Delta(r+1)`$. This is polynomial in $K$ for fixed $`\Delta`$. Since $`3n/2\le m\le\Delta n/2`$, the rounded choice gives $`K=N+mr=\Theta(n^2)`$. Choose a fixed $B$ with $`\sqrt K\le Bn`$ eventually and take $`c=h/(12B)`$. Then $`2^{-c\sqrt K}\ge2^{-hn/12}`$ and the size bound is $`2^{\Omega(\sqrt K)}`$. This reasoning uses only the given graph hypotheses.

## Verification record

From the repository root use Lean 4.19.0 with the built mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` and dependencies. The commands replay the original files directly from their commit.

```sh
rev=3caa85c56ce9bd47e2785a18e659a4a20f016046
tickets=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets
for file in check.py selectors.py; do git show "$rev:$tickets/bt-depth/$file" | python3 -B -; done
export LEAN_PATH="$(python3 -c 'from pathlib import Path; print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
git show "$rev:$tickets/bt-depth/Collision.lean" | (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin)
for file in Thinning.lean Free.lean; do
  (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin) < "$tickets/bt-review-four/$file"
done
python3 -B "$tickets/bt-review-four/cycle.py"
```

* The pinned programs passed, including 2,471 conditional address supports, 3,750 unary averages and 64 feedback cases. The pinned `mass_le_cap` and `common_rank_bound` concern the earlier depth-four counting steps. The independent `light_hit`, `thin_moment` and `free_moment` concern the fifth level. All five declarations report only `propext`, `Classical.choice` and `Quot.sound`. Circuit interpretation, the signed functional, the joint law after revealing factors, the printing argument and the end-to-end conclusion remain hand checks.
* [cycle.py](cycle.py) uses three factors in a cycle. Each reads one raw bit of its own role and fifteen of the next. Its selected unary depends on both. Of 35,937 states of retained factors, observed bits summarized by the relevant parities, and retained labels, every one has the uniform joint law for the free addresses before imposing injection. Imposing injection makes 3,169 positive-probability states nonuniform. All 32,768 word-summary and label draws passed the common thinning inequalities. The script also checks every exposure set of at most two out of sixteen bits for its toy map, and 60 averaged minors across two small graphs. These examples test individual identities outside the asymptotic parameter bounds.

## Comparison and limit

[Part, Definition 2.4 and Lemma 2.8](https://arxiv.org/pdf/2611.01055v1#page=11) give the certificate convention and the monotone scope rule. The [older binary address construction](https://github.com/amcnamara/research-complexity/blob/87b3d50461d99b258750126be583f07d2317bc91/branches/tiny-shifts-on-the-planted-public-activation-rows.md#prior-bounds-and-the-changed-step) uses collision and violation terms for a flattening. [Lee, Theorem 1.1, proof in Section 3](https://zenodo.org/records/24668142/files/Main.pdf#page=6) supplies the cut functional on the unlifted graph. Its use here needs control of summed maxima after averaging. A rank lower bound alone would not give that control. The fifth level allows a full-support unary product to survive every restriction. The proof controls the bias surviving on selected data instead.

I matched Lee's PDF to the [recorded digest](../../../../../../../2026-12-27-search.md). Local history was flagged stale. Public semantic search and reference and citation checks used arXiv updates through 25 December 2026, the partial 10 November computer science snapshot and July Crossref mapping. The deposit DOI did not resolve in the citation index. Priority remains open. The result leaves smaller shifts, greater depth and ordinary Boolean circuit size outside its scope.
