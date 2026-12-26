# Shared positive signals that cannot restore dense matching copies

**Candidate for [copies](../../../../../OBLIGATIONS.md).** A physical slot can depend on every input flag. This defeats the [direct support count](slot-conflicts.md), even when many slots all read the same OR. The following argument allows unrestricted reuse of some large increasing functions and separate tests of unbounded arity at individual slots. It uses COPY's [bounded bundle statement](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/bounded.md) and [assembly](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/assembly.md) as premises. The independent review of the former concerns the local path lemma only.

## The model and conclusion

Use the [same fixed bipartite graphs](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md) with sides $`h\ge b`$ and one matching output $`F_h`$ on $`3h`$ physical slots. Require

```math
F_h(P(x))=\bigwedge_{i=1}^t F_b(x_i)
```

on the entire product of $t$ independent $`3b`$-bit cubes. Preserve simultaneous flags and unused slots. Use nonuniform positive DAGs with binary AND and OR, free wires, constants and fan-out, arbitrary sharing, depth and redesign. Each gate counts once. The obstruction is independent of gate count within the stated model.

In each small graph use the $`n=\lfloor\sqrt{b/C}\rfloor^2=\Theta(b)`$ designated bits from the [site test](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#sites-with-fixed-names), with $C$ fixed by the sequence. Write $z$ for their concatenation of length $`M=tn`$, and $u$ for every other logical input bit. Assume each physical slot $j$ is an arbitrary increasing function of

* all of $u$,
* one common list of $q$ arbitrary increasing bits of $z$, and
* its own list of $`r_j`$ increasing bits of $z$, each a positive DNF with terms of length at most $k$ or a positive CNF with clauses of length at most $k$. Here $k$ is fixed. The number of terms or clauses is unrestricted.

All lists are fixed before any test. Wires from $z$ can be included as one-literal local functions. Repeated local functions may share an implementation. Only the common list may be used by many slots without counting those uses in the local lists. Define

```math
d_i=\#\{\text{common functions depending on site }i\},\quad
W=\sum_{i=1}^M 2^{-d_i}-q/2,\quad
R=\sum_{j=1}^{3h} r_j^2,\quad
L=\min\{\log_2 b,(\log_2 h)/\log_2 b\}.
```

Assume $`W\ge\rho M`$ for some fixed $`\rho\gt0`$. As $`b\to\infty`$ we obtain

```math
\begin{aligned}
R=O(tb)&\ \Longrightarrow\ tbL=O(h),\\[0pt]
R=O(h),\quad L\to\infty&\ \Longrightarrow\ tb=o(h).
\end{aligned} \qquad (1)
```

For example the second implication rules out constant density even with one arbitrary increasing bit per disjoint pair of sites and a constant number of positive bounded-width tests per slot. In this example $`W=M/4`$ or larger. Another case is any fixed number of unrestricted global site functions shared by all slots. An individual OR of all sites is a width-one DNF. A single AND of all sites is a width-one CNF. Their joint support size can be arbitrarily large. The first implication has the same logarithmic loss as the wire argument when $`(\log b)^2=O(\log h)`$.

## Why sites may be pinned in advance

The local OR experiment gives each tested point an outward and an inward route through separate reserved labels, using $`a_v\to b_v`$ as the selected site arc. At an **unchosen** point leave the two reserved labels out of those routes, with their loops high. The only possible extra arc there is $`a_v\to b_v`$. There is no other incoming arc to $`a_v`$ except its loop. Any cycle cover therefore takes that loop, making the extra arc unusable even if high. The same applies outside all regions, where all other labels may just take loops. Internal split paths and duplicate colors are pinned as in [the logical test](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#independent-disjunctions-on-local-groups). Thus **any** prescribed partial assignment to sites may stay fixed through every later test on remaining sites. Pinned points remain available to route the logical regions.

## Freeze the shared answers

Keep a subcube of the site cube. A free site has mass $`2^{-d}`$ where $d$ counts its incidences in the original supports of the **unprocessed** common answers. Process one answer at a time. A constant answer requires no pins. Otherwise, order its still free supporting sites and raise them along a chain from zero to one. At its first rise there is a pivot between a prefix and a suffix.

* Fixing the pivot and suffix low leaves the prefix free with the answer constantly zero.
* Fixing the prefix and pivot high leaves the suffix free with the answer constantly one.

Both facts use monotonicity on the subcube. Keep the side of greater total mass. On removing this answer from the unprocessed list all retained sites on that side double their mass. They now carry at least the previous combined mass of prefix and suffix. Sites outside the support are untouched. The only possible loss is the old mass of the pivot, at most $`1/2`$. Earlier answers stay fixed. At the end every free site has mass one, so at least $W$ sites remain. Overlapping supports are allowed.

## Shrink all local lists at once

Pin each remaining site independently to zero, one or free with equal probabilities. For any one of the local functions, let $X$ count the semantic support after these pins. I claim

```math
\mathbb E X^2\le B_k \qquad (2)
```

for a constant independent of its number of variables and terms. Complementing the variables and output exchanges the two types and preserves the restriction law. It suffices to handle a positive DNF. Previous fixed pins do not increase term width.

Width zero gives a constant. Otherwise discard constant cases and take a maximal family of $s$ pairwise disjoint terms. Their union $U$ has size at most $ks$ and meets every term. If any one of these terms is pinned high, $X=0$. The probability that none is pinned high is at most $`(1-3^{-k})^s`$. This event depends only on pins inside $U$.

Group the original terms by their nonempty intersections with $U$. For each of the at most $`J=(1+ks)^k`$ different intersections the remaining parts form a DNF of width at most $`k-1`$ outside $U$. The count follows by recording at most $k$ ordered elements with blanks for padding. Independently of the inside pins, each outside support size $`X_i`$ satisfies (2) at width $`k-1`$. On the event above, $`X\le ks+\sum_i X_i`$. The outside functions may be correlated. Cauchy's inequality gives

```math
\mathbb E X^2
 \le (1-3^{-k})^s\big(2k^2s^2+2J^2 B_{k-1}\big).
```

The supremum over positive integers $s$ is finite. This proves (2).

Let $`S_j`$ be the union of the surviving local supports for slot $j$. Another Cauchy inequality yields $`\mathbb E\sum_j |S_j|^2\le B_k R`$. At least one fifth of outcomes leave at least one sixth of the previously free sites, by the mean and the trivial maximum. Markov's inequality, or the zero case directly, therefore gives one common restriction leaving at least $`\rho M/6`$ sites and satisfying

```math
\sum_j |S_j|^2\le 10 B_k R .
```

Each $`S_j`$ bounds the slot support among remaining sites **for every later choice of** $u$. The common answers are fixed. A support computed only after specifying one particular experiment would not justify this step.

## Return to the matching geometry

Suppose $`R\le Ktb`$ with $K$ fixed. Charge a surviving site the sum of $`|S_j|`$ over the sets containing it. All charges sum to at most $`10 B_k Ktb`$. Take a fixed integer $D$ large enough that at most $`\rho M/12`$ sites have charge above $D$. At least $`\rho M/12`$ sites remain eligible. At least $`\rho t/24`$ copies have at least $`\rho n/24`$ eligible sites each, by counting.

Apply [the support coloring and walk argument](slot-conflicts.md#why-the-same-anchors-remain-available) using these sets as upper supports. A color ensures each slot sees at most one live chosen site, giving constants or unchanged wires under every regional test. No copy needs all its sites free. Earlier pins are respected by the unused-label observation. Each eligible site must have an actual occurrence under its one-site test, so can be assigned the permanent anchors used in the argument. Applying (1) of that note to this positive fraction of the copies gives $`tbL=O(h)`$. If $`R=O(h)`$ and $`tb\ge\lambda h`$ for some fixed $`\lambda\gt0`$ on a subsequence, this same first implication applies there and contradicts $`L\to\infty`$.

## Scope and verification

The separation of inputs matters. One expression $`\bigvee_i(u_i\land z_i)`$ can choose any site when the controls change, even at term width two. Indeed to recover every $`z_i`$ on all words by such choices, the combined site summaries available to that slot must distinguish all $`2^M`$ words, requiring at least $M$ bits. A width bound on formulas mixing controls into the terms does not supply the small lists in this proof. No claim about an unrestricted positive DAG or the deterministic NOT budget follows.

[Finite checks](summary_support.py) enumerate all 28,224 ordered pairs of increasing four-bit functions. The mass estimate is tight on 72 pairs for the tested orders. They compare semantic supports with surviving minimal terms in 13,608 restrictions. They also check 60,480 permutations across two-site choices and pin values, including unselected high bits. [Lean with Std](SummarySupport.lean) verifies the two constant subcubes, mass inequality and probability subtraction in cleared denominators at trust zero with warnings fatal, using `propext` and `Quot.sound`. The induction and graph implications are hand proofs. The 14:07 result supplies the geometric reduction. This extension makes no claim of literature priority.
