# Thresholds of increasing local sums cannot supply a fixed exact K3 copy at constant losing score

**RESIDUAL · candidate exclusion.** Yes, exactness with a constant score on all losers is ruled out at every sufficiently large length, for each fixed subtree, arity bound and polynomial size exponent in the question. Each high bit can threshold a nonnegative weighted sum of arbitrary increasing Boolean functions on at most $r$ raw positions each. This includes every globally increasing real quadratic score, even with negative pair coefficients. The negation lower budget is unchanged.

## Fixed seed and physical circuit

Use [the assigned model](https://github.com/amcnamara/research-complexity/blob/832d2e807d0c0bb2495e82f0fe7d956a94c3f8b8/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/result.md#the-model-and-the-cost) from [Kardeş v1, Section 3](https://arxiv.org/pdf/2612.00464v1#page=6) at the scale of [Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7), $`\varepsilon=1`$. With binary logs, take $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$ and keep the fixed constants and rounding for $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$, $`s=\lceil k/2\rceil`$. The seed $h$ accepts a word $`X\subseteq\mathbb F_m`$ if it contains the image of $`1,\ldots,k`$ under a polynomial of degree below $c$ with at least $s$ distinct values there.

Fix $`B=2^\ell`$ bottom words and $`B-1`$ fresh words of length $m$ in a full tree. Each leaf word $Y$ gives answer $`h(Y)`$ and score $`[|Y|\ge s]`$. Each internal node takes the majority of its two child answers and its fresh leaf answer. Its score is $`\max(0,s_1+s_2+s_3-1)`$ on their three scores. Denote root answer and score by $`T,S`$. A high leaf scores one at the empty raw word. A low leaf scores zero there.

One joint nonuniform circuit on $X$ supplies every word. Charge each actual binary AND or OR once, at most $`n^A`$ for fixed $`A\gt0`$. Allow arbitrary depth, fan-out, sharing and redesign, free constants and wires. Low positions have no further restriction. Each high position is constant or has the form

```math
\left[\sum_e w_e f_e(X\cap S_e)\ge b\right],
\qquad w_e\in\mathbb R_{\ge0},\quad b\in\mathbb R,\quad
|S_e|\le r,\quad f_e\text{ increasing and Boolean}.
\qquad (32)
```

The sum can have any finite length. Supports can overlap without limit. This is a restriction on the resulting functions. The physical circuit need not evaluate the summands separately.

For fixed $r$ there are $`O_r(m^r)`$ distinct local functions after merging duplicates, since each support has at most $`2^{2^r}`$ truth tables. Each increasing local function has a positive DNF of size bounded in terms of $r$. To see polynomial implementability of the threshold itself, consider the finite cube of feature bits. For a nonconstant threshold move the quota into the gap between the largest rejecting sum and smallest accepting sum. Discard zero weights, approximate the remaining weights and quota by positive rationals with total error smaller than the new margin, and clear denominators. This keeps accepting ties. Apply [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) to these weighted bits, replacing unbounded gates by binary trees after deleting duplicate inputs. The size is polynomial even across the $`O_B(m)`$ positions. The exclusion charges any implementation as given. Its proof uses the real weights directly.

## From a comparison to a contradiction

The simultaneous [claim (21)](comparison.md) supplies **one winner and one loser** whose final reader answers are ordered. Three changes from [the preceding nonnegative polynomial argument](https://github.com/amcnamara/research-complexity/blob/832d2e807d0c0bb2495e82f0fe7d956a94c3f8b8/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/deletion.md) make it work.

1. An OR can pass without any particular preselected point. [Count the load at every incident position](tables.md#portions-and-probabilities) and decrease the prefix fraction by the arity factor.
2. For growing scales [keep a child for every assignment to each exact cover intersection](tables.md#split-the-residual-by-exact-intersections). The scale $`D^{(r+1)^i}`$ pays for all children at depth $i$ in the probability bound. The resulting table can decrease. [Maximize over subsets](tables.md#a-monotone-bound-from-a-possibly-decreasing-table) and use the **true** child score to compare assignments on the background. Order all cover positions across all depths by their singleton values.
3. At a fixed scale [force all cover positions together](comparison.md#a-fixed-scale-away-from-one-point) in the residual. This gives one smaller-arity sum at the next step and an increasing test away from the first position. The [total test support in (27)](comparison.md#charges-and-the-two-cutoffs) stays polylogarithmic, and (30) excludes multiple hits where needed.

Suppose $`S(X)=d=S(\varnothing)`$ on all losers of $h$. Then $`g=[S\gt d]`$ satisfies $`g\le h`$ on the whole cube. This positive control costs the joint supply plus $`O_B(ms)`$ gates. Compute unary counts up to $s$ by adding leaf bits successively. Each internal threshold for score at least $`u\ge1`$ is an OR over threshold triples of the incoming scores whose levels sum to at least $`u+1`$. AND the three tests for each triple, allowing level zero. The number of possible levels is bounded by the number of leaves. No seed answer is needed. Increase the fixed exponent in (21) to include this overhead.

A high word has at least $s$ positions fixed to one by positivity. Its actual seed answer is increasing in at most $`m-s`$ remaining slots of form (32). Use $`t=2B-1`$ readers with dummy zeros on low leaves and $`\sigma=1/2`$. Apply (21), minimize the winner among winning subsets, and maximize the loser among losing supersets. The control remains zero on the former by monotonicity and on the latter by $`g\le h`$. Since $d$ is the minimum score we obtain

```math
h(P_*)=1,\quad h(N_*)=0,\quad S(P_*)=S(N_*)=d,\quad
F_j(P_*)\le F_j(N_*)\quad(1\le j\le t).
\qquad (33)
```

At base score [erasing low answers preserves the root](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/line.md#applying-it-to-an-arbitrary-fixed-projected-subtree). In detail, every passing node has positive score by induction. In a proof of acceptance choose two passing inputs at each majority. A used low leaf would have increased its score from zero. When an ancestor's incoming base sum is positive, the strict increase survives subtraction of one. When the base sum is zero, another passing input has positive score too, so the sum reaches two and the ancestor again increases. Either way the root would exceed base. Rejection is preserved by erasure by monotonicity. This also handles $`B=1`$. The same increasing tree on just high answers and zeros therefore gives $`T(P_*)\le T(N_*)`$, contradicting exactness.

## Scope for the next decision

The [one-bit comparisons (1)–(5)](classes.md) give three boundaries.

* Globally increasing real quadratic scores on the cube are exactly sums of nonnegative singleton, AND and OR contributions up to constants. The decomposition is known. With many disjoint binary ORs in one slot, the degree required by nonnegative monomials is unbounded, so the present exclusion strictly enlarges the allowed one-bit functions.
* Monotonicity of a **thresholded answer** is weaker. Hitting all three disjoint triples has a signed quadratic representation but no globally increasing quadratic representation. It is covered here by arity three.
* Hitting each of $d$ disjoint blocks of size $d$ needs local arity at least $d$ in one sum, despite a linear-size positive circuit in its input count. In particular arbitrary positive supplies still evade the hypothesis. An unbounded arity would also invalidate the fixed polylogarithmic estimate (16).

The result gives no general recurrence for overlapping restrictions, no conclusion for arbitrary growing subtrees and no general conversion from signed quadratic thresholds with increasing answers to a uniformly bounded arity. It concerns the indicated local copies on the fixed K3 seed. [The replay, full-cube control and source record](checks.md) separate the checked implications from the hand proof. Independent review of (21) and the application (33) remains open.
