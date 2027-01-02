# One conditional state needs exponentially many rational choices or high degree

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · author proof, independent review and priority open. Use the [registered grid and conditioning identity](../../../../MODEL.md) at `60b6b17981fd40c7e2126f7d24a3fea628649d0e`.

## What is charged

Freeze **all** singleton frequencies, the whole row at a specified rare label $i$, and every pair outside one block. Keep all pair frequencies strictly positive. Give a rule the entire decoded array and let it propose the residual pair state after revealing $i$ at the first step. It suffices to output just its entries within the rare block. Each entry is a quotient of real polynomials in the observed pairs. Denominators may differ and must be nonzero only where the rule is used. Take a list of $L$ rules before the input arrives. Allow an arbitrary choice from the list on each encoding, without even charging selection or imposing convexity on its domains.

For all sufficiently large even $r=2m$, let $v=r-1$ and let $T$ be the sum over rules of the maximum **numerator** degree among the entries of that rule. Any list supplying a safe state on every required input, compatible with the conditioning identity, satisfies

```math
 \binom{v}{m-1}\ \le\space
 L\left(\frac{v}{m-1}\right)^{m-1}+\binom v2 T.                      \qquad (1)
```

Thus $`L+T\ge 2^{r/2}/\mathrm{poly}(r)`$. Even a quasipolynomial list at quasipolynomial degree fails before the second conditioning step. One can allow a nonnegative mixture of list members if every used member separately has the prescribed singleton readings, nonnegative entries and safe losses. A strictly positive weight then suffices for the zero argument below.

This prices an explicit list of whole outputs. Simultaneously choosing separate formulas for different entries can implicitly give exponentially many such outputs. Arithmetic with repeated squaring can also have very high degree. A small lift can evade both counts, even on these very examples.

## A slice with fixed observations

Use a block $D$ of $r$ rare labels including $i$, and $2r$ fillers. Choose a triple from $D$ and independently complete it with a uniform set of $r-3$ fillers. Require every rare label to have frequency $3/r$ and, given $i$, every other rare label to have frequency $2/v$. Thus $`z_{ij}=6/(rv)`$ on that row within $D$. All pairs meeting fillers are fixed by independence and their uniform law. Write $`V=D\setminus\{i\}`$. Use as ambient affine space $A$ all arrays on the pairs of $V$ with these prescribed row sums, namely $`6/r-6/(rv)`$. The allowed variations in $A$ have zero row sums.

Only two conditions on the proposed child entries $`y_{jk}`$ on $V$ are needed.

1. Every $m$-set $R$ in $V$ contains a positive entry. Indeed child safety gives $`y(E(R))\ge 2m/v-1=1/v`$.
2. For each $`P\subset V`$ of size $m-1$, if the parent loss at $`S=P\cup\{i\}`$ is zero, every child entry inside $P$ vanishes. The term of the conditioning identity indexed by $i$ is $`(h_i/r)y(E(P))`$ with positive coefficient. All other terms are nonnegative. This still works with a one-sided certificate whose total is at most the parent loss.

The proof allows arbitrary behavior outside the required examples and only needs these two conditions. In particular the child need have no realizing law.

## Each tie has its own large grid

Fix $P,S$ as above and write $`Q=V\setminus P`$. Use the following triple law. It has mass only on triples with one or two hits in $S$, with positive mass on **all** such triples. Choose uniformly within each of the four types given by presence of $i$ and hit count. Their masses are

```math
\begin{array}{c|cc} &1&2\\[0pt]  i\text{ present}&p(1-q)&p q\\[0pt]
 i\text{ absent}&1/2-p(1-q)&1/2-p q\end{array}\qquad p=3/r,\quad q=(r-2)/(r-1).
```

Given $i$, the other two positions have expected counts $q,2-q$ on $P,Q$, giving $2/v$ at every other label. The overall mean on $S$ is $3/2$. Subtract the contribution of $i$ and use symmetry on each side to obtain the required singletons. Every pair occurs. This is a genuine tie outside the strict excess test. The tight hyperplanes $`F(S)=0`$ are distinct on $A$. At this law each different $`S'=P'\cup\{i\}`$ admits a triple inside $S'$ containing $i$ and an element of $Q$, hence having positive mass and three hits on $S'$.

Hold the probabilities of triples containing $i$ fixed. The pair vectors of all triples avoiding $i$ with one or two hits on $P$ span a hyperplane in the vector space of pairs on $V$. In fact suppose coefficients $`c_{ab}`$ sum to zero on each such triangle. For any distinct $a,b$ in $P$ and $j$ in $Q$,

```math
 c_{ab}+c_{aj}+c_{bj}=0.
```

Subtract the equation for $`j'`$ to get a vector of differences on $P$ with all two-term sums zero. There are at least three labels, so each difference is zero. Interchange the sides as well. The cross coefficients are constant and within-side coefficients are minus twice that constant. The functional is a multiple of the three-slot hit loss, whose within and cross coefficients are $1/3$ and $-1/6$. It is nonconstant on $A$ by the four-edge exchange below.

Intersect the span with the subspace of zero row sums. Every such direction is realized by a signed change to these triple weights preserving every singleton, since each triple contributes twice its incidence vector to row sums. This also preserves mass. We have obtained the full direction space of $`A\cap\{F(S)=0\}`$.

Here is an explicit interpolation budget. In the singleton-by-triple incidence matrix take a full-rank square minor of size equal to its rank. Solving for the pivot columns one free column at a time and clearing the minor determinant gives an integer nullspace basis with entries of magnitude at most $r!$ by determinant expansion. Select basis vectors whose pair images form a basis of the directions just found. Independently add each selected vector times $`a/2^{r^3}`$ for $`a=0,\ldots,2^r`$. The total absolute change per triple is at most $`\binom v3 r!\,2^{r-r^3}`$, below the initial minimum positive weight, which is at least $`r^{-5}`$ for large $r$. Pair positivity persists.

Multiply the normalized array throughout by the **same** integer $`M=2^{r^3}((4r)!)^{10}`$. All type weights, uniform triple denominators and filler pair denominators clear. Each type count is a product of at most two binomials on at most $r$ elements. We have $`\log_2 M=O(r^3)`$ while $`dJ\ge d^3/4`$. These are genuine grid points, with room for cancellations. For comparison remove $`2^{-r^3}`$ on one pair within each of $P,Q$ and add the same on the two edges of a crossing matching on those four vertices at the center. The row sums and positivity persist but $`F(S)=-2^{-r^3}`$. This forbidden grid point prevents identifying a small negative loss with a tie.

## Counting formulas on the same hyperplanes

Discard any rule never used on the required slice. Restrict numerators to affine coordinates on $A$, including the common scaling if the formulas read integer arrays. Associate to each rule a graph on $V$ of the numerators **not identically zero** there. By condition 1 its independence number is at most $m-1$.

Suppose $`T\le 2^r`$, since otherwise (1) already holds. On the grid for $P$, condition 2 forces some rule at each point to have all its internal numerators zero. Hence some one rule has **all** those numerators identically zero on the entire hyperplane. Otherwise take one nonvanishing polynomial there per rule. Their product has degree at most $T$ and vanishes at every point of a Cartesian grid of side $`2^r+1`$ in independent affine coordinates. Successive univariate interpolation contradicts the nonzero product. This step uses no continuity of selection.

For this rule either $P$ is independent in its graph, or a nonzero numerator vanishes on the hyperplane. A nonzero polynomial vanishing there contains its affine linear equation as a factor, by taking that equation as one coordinate. Distinct hyperplanes require distinct factors. The second case thus accounts for at most $`\binom v2 T`$ choices of $P$ in total.

For completeness a graph on $v$ vertices with independence number $a$ has at most $`(v/a)^a`$ independent sets of size $a$. For $a=1$ this is immediate. Otherwise take a minimum-degree vertex whose closed neighborhood has size $b$. Every maximum independent set meets this neighborhood. For each of the $b$ possible picked members, delete its own closed neighborhood, removing at least $b$ vertices. If any completion exists the residual independence number is $a-1$. Induction gives at most $`b((v-b)/(a-1))^{a-1}\le(v/a)^a`$ in total by arithmetic-geometric means. Apply this at $a=m-1$, with no contributions from smaller independence numbers. This proves (1). Its left side is at least $`2^v/(v+1)`$ and each graph contributes at most $`\sqrt{e}\,2^{m-1}`$.

## What remains cheap

On this restricted input family one **common** lift can instead introduce a nonnegative variable per triple and equate the decoded pairs to the sum of their contributions, each completed uniformly outside $D$. The contribution of a triple is one on its three edges, $(r-3)/(2r)$ between the triple and a filler, $`\binom{r-3}2/\binom{2r}2`$ between two fillers, zero elsewhere. Free scaling is already in the variables. This gives $`2N+\binom r3`$ inequalities with equations free. All coefficients including decoding have $`O(dJ+\log r)`$ bits, and even the dense system can be written in polynomial bit cost. The projection includes every encoding of every represented law and zero, and excludes all forbidden corners by genuine completion. The gap stays free. It may miss required points outside this family. The contrast isolates the price of specifying the conditional state by formulas. It gives no lower bound on $p$, no change of optimizer, no discarded strict-loss columns and no inference for arbitrary lifts.

## Checks and attribution

[Tight.lean](Tight.lean) proves the simultaneous grid implication with a choice varying at every point, the zero contribution implication and the half-set arithmetic. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The facet, graph and size arguments are by hand. [Exact controls](tight.py) check five sizes through $r=16$, including modular lower certificates for the two ranks, the common scaling, the true conditional state, 8,774 half-set losses and 15 strict perturbations.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal
python3 -B "$D/tight.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Tight.lean")
```

The [earlier rare-label comparison](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-rare.md) at `6aeaefb62312b59e40f7c6ef1b18e0cc3ee74936` retains a smaller whole direct price in a neighborhood. Here the slice itself has an elementary small lift. [Shared affine rules](../../../../../../SECOND-LOOK.md#2-ask-a-control-theorists-question-about-the-two-lifts) used fixed polyhedral domains. [El Housni and Goyal, Theorem 3](https://elhousni.orie.cornell.edu/assets/piecewise-static.pdf#page=11) bound approximation by piecewise static policies for diagonal uncertainty. [Ben-Tal, El Housni and Goyal, opening description](https://arxiv.org/pdf/1801.06751#page=1) distinguish the number of affine pieces from the cost of implicit use. The present test concerns exact zeros for a single conditional output, arbitrary domains and rational numerators at finite grid points. The graph count is elementary extremal graph theory. No external research premise is needed.

Compared program and semantic searches on rare labels and conditional pair marginals, [sprint sources](../../../../SOURCES.md#pair-marginals-and-designs), offline title and citation searches on piecewise policies, and primary copies on 2 January 2027 UTC. Checked arXiv 1801.06751 and published DOI 10.1007/s10107-019-01385-0 as well as 10.1007/s10107-017-1142-7. The local arXiv overlay runs through 29 December 2026, S2AG CS through its 10 November snapshot, Crossref matches through July with selective later provider updates. The old local graph flagged staleness. Sparse reference coverage, other editions and general recourse lower bounds leave priority open.
