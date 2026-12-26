# Charging the extra observation

Use exact nonuniform circuits over binary AND and OR and unary NOT, counting input negations. Constants, fan-out and wires are free and shared gates are counted once. Work on native lengths $`n=\binom v2`$, with constant zero elsewhere.

## One labelled cutoff per summand

For [the test (5)](proof.md), put $`w=v-2`$ and $`J=2(w+1)^4`$. The pair bit, both external row lengths, the codegree and the filtered count give at most $J$ attained tuples. The union count is determined. By [the order proof](order.md) every upper cut of an increasing summand is an upper set of attained tuples for (1). This step handles graph monotonicity even when naive coordinatewise comparisons at fixed endpoint degrees fail.

For $N$ tests build the following positive tables.

1. All degree thresholds at cost at most $`2v(v-1)^2`$. Use prefix counts with at most two binary gates per entry, with out-of-range thresholds supplied by constants.
2. All external row, intersection and union thresholds at cost $`n(2w+8w^2)`$ as in [the dense implementation](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/price.md#a-fixed-polynomial-for-the-entire-pool). Share the common-neighbor ANDs.
3. For each test and pair add $w$ ANDs with the specified degree-threshold wires and a further $`2w^2`$ gates for all filtered counts at that cutoff.
4. Express each map as its least value plus one positive jump times an upper-cut bit for each successive distinct value. Each bit costs at most $`6J`$ gates by OR over accepted tuples of ANDs of the six dominance checks. The actual attained tuple witnesses acceptance in one direction. In the other direction use the upper-set property.
5. Move the constants into the test cutoff. A nonnegative weighted threshold on $l$ binary features costs $`B(l)=P(l)(l+P(l)+2)`$ for a fixed nondecreasing polynomial gate bound $P$ of [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7), allowing binary expansion after repeated predecessors are removed. Discard zero weights. For real weights, on the finite Boolean cube of features separate the largest rejected and smallest accepted sums by a cutoff strictly between them. Approximate weights and cutoff by rationals with total error less than either margin and clear denominators. A constant needs only a wire.

Thus a positive upper price for the tests is

```math
S_0=2v(v-1)^2+n(2w+8w^2)+
N\left(n(w+2w^2+6J^2)+B(nJ)\right).
\qquad (10)
```

A fixed polynomial pool bound gives a single fixed polynomial price. With more separately specified summands per pair, count each filtered table and each map and enlarge the threshold input count accordingly. The obstruction also covers arbitrary increasing maps of the entire common-degree multiset even if those maps are free. The enumeration in (10) gives no polynomial price for unrestricted nonlinear maps of a growing number of counts.

Pay the actual joint positive cost $S$ of the rank cuts and any tests they use. For explicit ORs of $Z$ total conjunctions of at most $b$ tests, $`S_0+(b+1)Z`$ suffices. At fixed $b$ the number of possible distinct terms per cut is at most $`\sum_{t=0}^b\binom Nt`$. The one-sided implication on selected yes inputs in the proof does not construct exact cuts on all inputs.

## What the restriction implies for the receiver

**Assume** ordinary circuit size $`s_0\le n^A`$ eventually for a fixed $A$. Use $K$ levels, $Q$ raw entries and $D$ raw input occurrences. [The same-length receiver](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/price.md#same-length-conditional-receiver) applies unchanged. At weight $j$ the threshold for $j$ ones omitting a bit equals its complement. Build all omission and full count tables for at most $`2n(n-1)^2+2n^2`$ gates, and a two-sign copy of the source on every layer at cost $`2(n+1)s_0`$. Raise a tie answer to one above its layer, forcing zero below. At each level OR the conjunctions of guards with their named tie answers. Mask by the lower rank cut and raise to one above that level. At the actual level the directional inequalities and the tie give the correct answer. This costs at most $`2(n+1)+D+2Q+2K`$ gates. Bisection in the rank uses one shared negation per depth, at most $`4(K-1)`$ binary gates for splitting and $`2K-1`$ for selecting the leaf answer. Thus the price is

```math
S+D+2Q+2(n+1)s_0+O(n^3+K)
\quad\text{binary gates and at most}\quad
\lceil\log_2 K\rceil\ \text{NOTs}.
\qquad (11)
```

For [SYNTH's moving schedules (4)–(8)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#a-polynomial-number-of-schedules), follow the anchor choices on the first $K$ pairs of [list (4)](mirror.md#exact-count-of-edges) if $`K\le dT`$. Their weights increase, so anchor bins are nondecreasing and interior bins remain bracketed. At least one pair survives. All yes and no graphs at the respective prescribed weights lie in the retained domains. Apply [the induction](proof.md#passing-omissions) at their new indices, as in [the retained-pairs argument](https://github.com/amcnamara/research-complexity/blob/6782aa74535cb0831270123addf3395ad043a01a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/retained-pairs.md). This excludes the specified certificates at that leaf even with fresh wiring. A hypothetical implementation must still pay for all leaves. For $L$ leaves with positive answer cuts of maximum joint leaf price $U$, [the gluing bound](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/price.md#one-actual-surviving-schedule) is $`2KL(1+\max(2n^2,U))+2K`$ before bisection and output. Uniform budget bounds are needed over schedules.

Finally read the inputs of the $q$ NOT gates of any exact circuit in topological order as a binary integer $R$ with first bit most significant. A first difference on comparable inputs can only be upward because earlier negation outputs agree. If at each yes of rank $i$ at most $b$ true tests as above imply $`2R+F\ge2i+1`$ everywhere, every preserving no has higher rank. The scheduled proof applies directly without a raw guard. In range (6) it gives

```math
2^q b^2=\Omega(n),\qquad q\ge\log_2 n-2\log_2 b-O(1).
```

These short certificates are an additional assumption. No such representation for general positive cuts or small ordinary circuits follows here.
