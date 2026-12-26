# What a rank must detect on a hidden clique

**Candidate obstruction.** In [the directional test (1)](diagonal.md#model-and-same-length-price), allow arbitrary ranks and a polynomial list of raw edge conjunctions of **any** lengths. A sublinear number of levels forces the rank thresholds themselves to have complex positive certificates. In particular, an OR of polynomially many nonnegative weighted comparisons per threshold cannot work. There is a quantitative version for intersections of such comparisons. This is a restriction on the rank representation. Existence of a general positive circuit for each threshold makes no such promise.

Keep native HALF-CLIQUE on $`n=\binom v2`$ edges with $`h=\lceil v/2\rceil`$, and $K$ ranks. No ordinary size assumption enters the obstruction. When testing a conversion under eventual ordinary size $`n^A`$ for fixed $A$, the price of the positive rank and guard circuits is still charged as in [the receiver](diagonal.md#model-and-same-length-price).

## A necessary condition on any rank

Fix **any** set $C$ of $h$ vertices. Let $B$ be all edges on $C$. Take as optional set $P$ all pairs on $`v-h-1`$ vertices outside $C$, omitting one outside vertex. All other edges are zero. Write $`x=B\cup U`$ for $`U\subseteq P`$. This is a yes. Removing any core edge leaves a no even with all optional edges present. The only possible clique of size $h$ throughout the family is $C$.

Start with $`U=\varnothing`$. Whenever adding one or two fresh optional edges can strictly increase the rank, make such an addition. In at most $`K-1`$ steps the process stops with $`|U|\le 2(K-1)`$. Set $`i=R(x)`$. Every addition of two fresh optional edges preserves $i$. Take any enabled term $T$ witnessing (1) at $x$, with name $`j\le |x|`$. Then

```math
R\big((x\setminus\{e\})\cup Y\big)\lt i
\quad(e\in B\setminus T,\ Y\subseteq P\setminus U,\ |Y|=2). \qquad (3)
```

Indeed the modified graph is a strictly heavier no containing $T$. Its rank is at most $i$ by comparison with $`x\cup Y`$, and (1) forbids equality. In particular if $`|P|\ge 2K`$, **every positive certificate** $`S\subseteq x`$ for the threshold $`[R\ge i]`$ satisfies $`B\subseteq S\cup T`$. Otherwise the heavier graph would retain the certificate. At rank zero even the empty set certifies that threshold.

Two consequences help identify what is being charged.

* Let $`M_i`$ be the number of guard entries at rank $i$, and let a positive DNF representing $`[R\ge i]`$ have $`L_i`$ terms, counting one empty term for the constant true. Then $`\sum_i M_i L_i\ge\binom vh`$ whenever $`|P|\ge 2K`$. Choose a satisfied threshold term for $S$. The union with the guard contains the unique $h$-clique and therefore identifies $C$. This counts the terms in a representation, even if a DAG can generate exponentially many implicitly.
* For all but a vanishing fraction of the hidden cliques, every fitting guard touches $`O(\log n)`$ vertices when the list is polynomial. Color vertices independently and uniformly in two colors and condition the first color to have size $h$, an event of probability at least $`1/(v+1)`$. A fitting term can have no bichromatic edge. With $z$ nonisolated vertices, this event before conditioning has probability at most $`2^{-z/2}`$, since each connected component on those vertices has at least two members and must be monochromatic. A union bound proves the assertion, simultaneously over the ranks and all optional settings. Thus (3) forces sensitivity to all but $`O(\log^2 n)`$ core edges on these inputs, even for long raw terms.

## Weighted comparisons

A score test on the original edges has the form

```math
\left[\sum_{e\in x} w_e\ge t\right],\qquad w_e\ge0 .
```

Fix a polynomial pool of such tests, allowing arbitrary real weights, different orderings and thresholds. The following **certificate assumption** is enough. For every yes word $x$ above, at its actual rank $i$, some set of at most $`b-1`$ true tests forces $`R\ge i`$ on every word satisfying them. Here $`b\ge1`$. We only need this when an entry witnessing (1) is selected. Include each possible raw conjunction in the pool as one more test, giving weight one to its edges and cutoff its cardinality. Thus at most $b$ tests suffice to retain both the rank threshold and this particular guard. Repeated names and arbitrary behavior of the list on other ranks are harmless. The certificate itself can be chosen afresh at every input, with no bound on the number of choices.

**Claim.** If $`b=o(v/\log n)`$, then

```math
K b=\Omega(n). \qquad (4)
```

This allows any increasing Boolean combination of the pool with the indicated bound on the number of true tests certifying a threshold. In particular each rank threshold can be a union of arbitrary intersections of up to $`b-1`$ comparisons from the pool. For any fixed bound, (4) rules out every growing saving based on a sublinear rank of this kind. It even grants the comparisons and their combinations for free in the lower bound. For general positive DAGs the input bits themselves form a polynomial pool, but a certificate may need many of them.

### Simultaneous distribution of the optional edges

For each comparison order **all** edges by decreasing weight, breaking ties once. Let $`p=\lfloor n/(64b)\rfloor`$, and take as a family $`\mathcal P`$ all prefixes of these orders of size at least $p$, including the entire edge set. It has polynomial cardinality. For large lengths we can choose $C,P$ as above so that

```math
|P\cap Q|\ge |Q|/16\qquad (Q\in\mathcal P). \qquad (5)
```

Here are details handling dependence among pairs on the same vertices. Fix $`Q`$ with $`m=|Q|`$ and put $`d=\lfloor m/(8v)\rfloor`$. Before coloring, take successive edge-disjoint matchings of $d$ pairs from $Q$ until they cover at least half its edges. While more than half remain a greedy matching has size at least $`m/(4v)`$, since a selected edge removes at most $`2v`$ edges including itself. The batches can use the same vertices. Within one batch the number $X$ of pairs colored entirely outside $C$ before conditioning is binomial with parameters $`d,1/4`$. In particular

```math
\Pr[X\lt d/6]\le 2^{d/6}\mathbb E[2^{-X}]
=(2^{1/6}\cdot 7/8)^d .
```

The base is strictly less than one. Since $`d=\omega(\log n)`$ uniformly, all batches of all prefixes meet the lower threshold simultaneously with failure probability $`o(1/(v+1))`$. Condition as above. Each prefix has at least $`m/12`$ outside edges. Removing the one unused outside vertex loses at most $v$ per prefix, leaving (5) since $`p/v\to\infty`$.

### One step with controlled consumption

Start with all core edges and no optionals, and at a general step suppose

```math
|U\cap Q|\lt |Q|/32\quad (Q\in\mathcal P). \qquad (6)
```

Choose a witness and its at most $b$ joint tests at $`x=B\cup U`$. We will find a set $`Y\subseteq P\setminus U`$ with $`2\le |Y|\le 3b`$ forcing a strict increase from $x$ to $`x\cup Y`$. To make many steps possible, first give a law on such sets.

Discard core edges among the first $p$ positions of **any** chosen test. At least $`|B|-bp\ge n/8`$ eligible edges remain for large $v$. For each chosen test separately, assign every eligible edge $e$ to a fresh optional edge at least as valuable in this test. At most 32 eligible edges need the same assigned edge per test. Indeed process the eligible edges in this test's order. At position $l$ there are more than $`l/32`$ fresh optionals among the first $l$ by (5) and (6). In zero-based order, send eligible number $k$ to fresh number $`\lfloor k/32\rfloor`$. This slot is available because $`k\lt l`$.

Pick one eligible $e$ uniformly and take the union of its assigned edges over the chosen tests. Also include a uniform pair of distinct fresh optional edges, allowing overlap with the assignments. The union $Y$ has the stated size. Each particular edge is included with probability at most

```math
\frac{32b}{n/8}+\frac{2}{n/32}\le\frac{320b}{n}.
```

The second denominator follows by applying (5) and (6) to the whole edge set. Both the guard and the positive rank certificate survive at $`y=(x\setminus\{e\})\cup Y`$ because every selected score recovers its loss and all coefficients are nonnegative. Thus $`R(y)\ge i`$. Since $y$ is a heavier no retaining the guard, equality is impossible. Monotonicity now forces $`R(x\cup Y)\gt i`$ for **every** possible outcome.

### Keeping later choices available

It would be too expensive to charge the entire set of previously used edges against every future prefix separately. Use

```math
\lambda=p/(3b),\qquad
\Phi(U)=\sum_{Q\in\mathcal P}\exp\left(\lambda\,\frac{|U\cap Q|}{|Q|}\right).
```

At each step the increment $`z=\lambda |Y\cap Q|/|Q|`$ lies between zero and one. By $`\exp(z)\le 1+2z`$ there and the inclusion bound, the conditional mean of the new potential is at most $`(1+640\lambda b/n)\Phi(U)`$. Fix one outcome meeting that bound. The tests used at the next step may change completely.

After $`s\le\lfloor n/(65536b)\rfloor`$ steps this gives

```math
\Phi(U)\le |\mathcal P|\exp(640s\lambda b/n)
\lt \exp(\lambda/32).
```

Indeed $`\lambda=\omega(\log n)`$ and $`640/65536\lt 1/32`$. This verifies (6) inductively from the empty set. Every step strictly increases the rank, proving (4). The law is an existence proof with no coins in the model.

## Boundary tests

**Arbitrary ranks.** No argument counting just the raw supports can forbid the two-level rank $`R=F`$ if positive size is ignored. The [transcript refinement](diagonal.md#why-arbitrary-ranks-are-the-core-difficulty) makes the same point with polynomial size given a polynomial scalar witness at a growing saving. Equation (3) applies nevertheless. For example, any positive certificate of $F$ on the test graph has to contain the whole core.

**Several comparisons can really help.** On the restricted family of the full core and one-edge deletions with arbitrary allowed optionals, test for at least $h$ vertices of degree at least $`h-1`$. This is a valid two-level positive rank on that family, computed with $`O(v^3)`$ binary gates by counting. Each of the $h$ core vertices must qualify on a yes, two fail on a no, and no outside vertex can qualify. A true rank has a certificate of $h$ degree comparisons. One empty guard with name zero at rank one suffices there, or use all singleton gates. This checks that a bound on the number of simultaneous comparisons matters. It supplies no cover of all native inputs.

**Comparison.** [GLOBAL at the assigned pin](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/result.md) constructs unfavorable transcripts for readout from relabelled score columns and weight. The comparison there is on $`2R+F`$, with no direct edge inputs at the readout. Its [degree test](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/chain.md#one-positive-test-on-a-downward-closed-region) also handles a region with few eligible vertices. Here the readout has raw edges and a list chosen together with the rank. The candidates for (4) are *every* rank with the weighted certificate property. These raw weighted sums are a different object from GLOBAL's transcript scores. Its obstruction does not imply (3) or (4), and (4) imposes no restriction on unrestricted transcript readouts.

## Checks and a failed finite control

[Swap.lean](Swap.lean) proves stable-state extraction with step cost two, the two rank inequalities after a surviving swap, and the ordinal assignment arithmetic including the 32 possible offsets. The graph construction, score argument, matching estimates and potential proof are by hand.

With Python 3.14, [scores.py](scores.py) checks every binary monotone rank on one core bit and four optional bits. Across 7,581 ranks it tests 150,154 supports on stable words, checking 2,502 forced drops. It also exercises the assignments and prefix tests for 16 steps with 160 vertices, three joint tests per step and ties in the orders. This run used 126,550 prefixes, 149,061 assignments and 80 optional edges. Eleven proposals were rejected. It directly tests the prefix invariants at this finite size, independently of any claim about the mean or the number of steps attainable asymptotically.

The same seeded experiment with `weighted(128)` exhausted its 100 proposals at step 12. At this size the initial potential already exceeds the target and the guaranteed step count rounds to zero. The failure concerns a finite sampling rule with an extra check of (6). It gives no evidence that *every* continuation fails. A proof by accepting arbitrary swaps or by extrapolating the samples would be inadequate.
