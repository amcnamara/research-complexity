# What a quadratic source cannot retain of the Hall tests

**RESIDUAL · reuse · candidate obstruction.** Two transfers fail at the prescribed deletion schedule. First, even a positive circuit combining many separately budgeted increasing bits cannot recover the two hard Hall layers at the scale needed for a superpolynomial comparison. Second, even selecting an entire separately budgeted circuit for free by the number of edges cannot cover a large dense ballot with the proposed number of choices. The second conclusion permits scattered sets of weights and unrestricted behavior elsewhere. Neither conclusion assumes an upper estimate for the cost of a thin interval.

The all-large Hall-only separation at this schedule remains open. The two obstructions apply to ways of constructing or decoding the **source**. Comparing numerical positive sizes of different functions can bypass both.

## Fix the power and the length first

For every sufficiently large integer $N$ put

```math
L=\lfloor\log_2 N\rfloor,\qquad
p=d=\lfloor\log_2 L\rfloor=\lfloor\log_2\log_2 N\rfloor,\qquad
K=2^p,\qquad L/2\lt K\le L .
```

Use nonuniform circuits with one total increasing output essential in all $N$ variables. Charge binary AND and OR and unary NOT gates, including input negations. Inputs, wires and constants are free, with arbitrary depth and sharing. The proposed witness has exact size at most $`N^2`$ with at most $`p+d=2p`$ NOTs. One wants $`\log_N u\to\infty`$ for its minimum exact size $u$ at $p$ NOTs, allowing arbitrary redesign on those very same bits. The witness may depend on $N$.

The only hardness input here is the [reviewed one-shape comparison](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) and the closure and spread estimates **inside** [that proof](https://github.com/amcnamara/research-complexity/blob/9cfcb06b00ddaf331d80cb61cdf6ba888d435c12/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md). On an $`n\times n`$ board the positive tests are all permutations. The negatives $`H(U,V)`$ are full boards except that $k$ rows $U$ can reach only $`k-1`$ columns $V$. At $`1\le k\le n^{1/16}`$ the reviewed positive size exceeds $`n^{k/200}`$ for large $n$. The new results below require fresh review. They do not follow just by treating that numerical inequality as a black box.

## Recovering the Hall layers

Suppose $`k\to\infty`$ and $`\log(nN)=o(k\log n)`$. This is the scale where the quoted bound beats every polynomial in $N$ and the board size. For $`n\le N^{O(1)}`$ a superpolynomial comparison directly from that bound requires this scale. We have

```math
K^2\le L^2=o(k^2\log^2 n)=o(n^{33/256}),\qquad
(nN)^{O(1)}\le n^{10^{-8} k}
```

eventually, using $`2/16\lt33/256`$. The following reduction is impossible at every sufficiently large such pair of parameters, even along a subsequence.

1. From the independent $`n^2`$ board edges use polynomial-size positive preprocessing to produce any number of inputs needed for polynomially many increasing source bits. Here polynomial means in $`nN`$. Inputs may be identified, copied, discarded or held constant.
2. Give each bit its own circuit with up to $`2p`$ NOTs and polynomial size. In particular this allows a different whole quadratic source at each call, or the same source on many different assignments. The composed function of the board must be increasing and its entire circuit must meet the caps.
3. Combine the answers and raw edges by an arbitrary polynomial-size positive circuit and require just the two Hall layers.

In fact [the decoder bound](decoder.md) allows $`n^{10^{-8}k}`$ additional bits and the same number of outer gates. Each additional bit gets $`n^{10^{-5}k}`$ gates and any NOT count $q$ with $`2^q-1\le\lfloor n^{33/256}\rfloor/4`$. Positive preprocessing is charged inside each composition. Duplicating a common polynomial computation into those budgets is harmless. Only the actual input cones matter. The overall number of NOTs across those cones can greatly exceed $`2p`$.

My initial proposal was to count low-degree rows, or equivalently to rank by the increasing number of rows passing a fixed degree threshold, and spend the expensive tests only near a critical count. The obstruction includes **any** nondecreasing rank in $`[0,K^2-1]`$ if each odd cut of twice the rank plus the answer has polynomial positive size. The [panel argument](panels.md#successive-assignments) uses only those cuts and rank monotonicity. No circuit computing the statistic separately is required. Thus compressing the count while retaining the Hall comparison must leave some expensive cut. Splitting both layers between different such increasing answers and using a paid positive decoder also fails. In [the proof for additional inputs](spread.md#the-odd-cut-almost-always-fails-on-injections) the same two properties suffice in place of a transcript.

The key change from disjoint copies is to assign successive panels of rows while keeping at least half of the **same** column alphabet available. One rank must keep falling. For [one-sided combinations](covers.md) one can separately bound the fraction of permutations accepted or negatives rejected. A raw edge defeats a dichotomy between these two bounds. To pass arbitrary shared positive gates we instead prove [a conditional probability estimate](spread.md). If an additional bit rejects many negatives through prescribed pairs, a small extension of the prescription almost forces zero on a uniform permutation. Put these extensions into its zero label and close once per decoder gate. This gives [the comparison on both layers](decoder.md#compare-the-two-distributions).

An increasing output is important here. One negated weight threshold can accept all permutations and reject every dense negative if arbitrary behavior away from the two layers is allowed. The [dense positive test](https://github.com/amcnamara/research-complexity/blob/e88fa28ab5b55ae32027882a0e62939eab948256/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-045058-alignment.md#dense-inputs) can handle $`O(n\log n)`$ missing edges at polynomial cost but its same-color guard can reject permutations. Correctness on that dense promise does not supply a decoder here. A later nonpositive use of earlier calls may put too many NOTs in one cone. This proof supplies no bound for that case.

## Which weights can the source compute?

For a **separate** test take a dense matching board of side $`z\ge n`$, with $`z^2`$ independent edge bits. Set

```math
k=\left\lceil 10^5 L/\log_2 L\right\rceil,\qquad n=k^{16}.
```

This already puts $`N^2`$ below the gate cap in the panel proof. With this fixed coefficient the Hall lower bound gives a large **bounded** power of $N$. To work where that power diverges one can instead take $`k=L`$ and $`n=L^{16}`$. Both choices satisfy $`4K^2\le\lfloor n^{33/256}\rfloor`$ eventually.

* For consecutive weights, [conditions (14) and (15)](intervals.md) forbid placements by their **actual** cost. The test board uses a band of fixed reserve edges to extend every injection. This requires much less weight variation than a whole variable square.
* For arbitrary selection by weight, [the counting bound (16)–(18)](selection.md) applies even to circuits required to work only on their own assigned weights. A test with $q$ NOTs and at most $`N^2`$ gates handles at most $`O(2^q n^{4/5}z)`$ weights when $`4\cdot2^q\le\lfloor n^{33/256}\rfloor`$. Nested sets of exterior edges realize alternating positive and negative tests on well-separated assigned weights.
* Consequently even $K$ tests each at the full $`2p`$ and $`N^2`$ caps cover only $`o(z^2)`$ weights. The same holds for $`K^2`$ positive tests of that size. Free choice by weight is permitted in this comparison. Arbitrary selection based on the edge layout is outside it.

This argument does not determine the positive cost of each narrow child, or force a hard parent to contain an entire Hall comparison.

## Cost and input accounting for a proposed ballot

For clarity, let $h$ be a nonconstant increasing ballot on $m$ bits, taking $`m=z^2`$ for the dense example. This $m$ counts bits, unrelated to the number of free columns in the panel proof. The usual witness takes the OR of $K$ disjoint copies. Require $`Km\le N`$ or explicitly remove irrelevant inputs first. At $`z=n`$ for either displayed choice above, $`Kz^2=O(L^{33})=o(N)`$. The obstruction on an abstract board with $`z\gt n`$ grants all its inputs. It does not give those inputs to an $N$-bit witness for free.

**Source charge.** One possible compiler groups a ballot into $B$ consecutive intervals with nondecreasing rank $`R_i`$ starting at zero on copy $i$. The even cuts of $`2R_i+h_i`$ are weight thresholds, available by positive counting. The odd cuts are the positive clips, zero below the designated interval and one above. For the total rank $`R=\sum_i R_i`$, the range condition

```math
K(B-1)\le K^2-1
```

forces $`B\le K`$ in this accounting. Writing $`h_i`$ for the answer of copy $i$, the cut at $`2b+1`$ of the total score for the OR is the disjunction of $`[R\ge b+1]`$ and the following terms over copies $i$ and $`0\le j\lt B`$.

```math
[2R_i+h_i\ge 2j+1]\,\wedge\,\left[\sum_{\ell\ne i}R_\ell\ge b-j\right].
```

At $`R=b`$ a term can pass precisely at $`j=R_i`$ with $`h_i=1`$. All even cuts and the indicated counts cost polynomially many binary gates in $`KB`$ after the local cuts are shared. Bisect the possible ranks using even cuts. A positive disjunction with the previous branch indicators selects the next comparison and one NOT supplies its other sign at each level. Select the odd cut at the final rank. This uses at most $`2p`$ NOTs. If the actual maximum positive cost per odd cut is $S$, a sufficient unpadded charge is

```math
O(KB(S+\mathrm{poly}(m)))+\mathrm{poly}(KB).
```

Use the actual sum or shared gate count when smaller. A cap of $`N^2`$ on each cone of this construction is only a necessary condition for its total charge to fit.

**Padding.** Restrict irrelevant positions to zero. With $j$ essential inputs left, conjoin $`N-j`$ fresh variables at a cost of exactly $`N-j`$ more binary gates and zero more NOTs. The total including this cost must be at most $`N^2`$. Each old witness survives with all fresh variables one. Each new variable matters when all other variables are one. Fixing the fresh variables back to one recovers the OR, with discarded inputs simply ignored. Fixing all other copies at zero recovers one ballot even from a redesigned circuit. Thus a ballot retaining the full Hall test by a cheap positive map already contradicts the source obstruction.

**Target charge.** Any $p$-NOT redesign of size $u$ gives a positive circuit for $h$ of size at most $`u+O(p+1)`$. Start on all zeros and fix successive copies at false inputs. At each step keep all unprocessed copies at zero and take the [odd cut at the current rank](panels.md#successive-assignments) on the next copy. Every true input passes it. If it also passes a false input, fix that one and the rank strictly increases. There are only $`K-1`$ possible strict increases over $K$ copies, so some cut computes $h$. This is the OR case of [Fathi, Lemma 7 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). It uses no assumption on the internal design of the receiver. One still needs a ballot of superpolynomial positive size.

## What fails and what survives

**Yes, the direct recipe is ruled out.** As [SYNTH found at the prescribed budget](https://github.com/amcnamara/research-complexity/blob/88669ced286aac6a23b2c091ee96bd7111f123de/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/schedule.md#what-fails-with-the-hall-input), certifying the whole dense ballot by the standard interval price $`(m+2)^D\le N^2`$ at maximum thickness $D$ gives $`m+1\le BD`$ and $`m=O(L^2/\log_2 L)`$. For $`m\ge L`$ use $`D\le 2\log_2 N/\log_2(m+2)`$, and smaller $m$ already satisfies the bound. Thus $`z=O(L/\sqrt{\log_2 L})=o(L)`$. A positive table indexed by a subset of columns tests whether the first rows of the same cardinality can be matched exactly onto it. For each possible last column, AND its incident edge with the preceding table entry, then OR over columns. This costs $`O((z+1)2^z)=2^{o(L)}`$ per ballot, so even the padded OR costs at most $`N+2^{o(L)}`$ positively. The new results also constrain other price certificates and choices of weights.

| Comparison at source exponent two | Quantifier and consequence |
|---|---|
| [Reviewed growing loss](https://github.com/amcnamara/research-complexity/blob/b565d7efe6d2900e4d80d6704926a966510b5bdc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-growing/review.md) with Hall hardness, $`p=d=\lfloor\log_2 L\rfloor`$ | Infinitely many lengths give $`\log_N u\ge(64/33-o(1))K^{1/32}`$. Selecting a parent by actual positive costs and choosing a suitable length need not positively decode the original Hall tests. |
| [Fixed losses and diagonal selection](https://github.com/amcnamara/research-complexity/blob/88669ced286aac6a23b2c091ee96bd7111f123de/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/quantifiers.md#the-rate-left-open-by-this-inference) | Allowing the deletion to grow can give a rate-free hard subsequence. This alone does not give the preceding rate or a guarantee at every length. |
| [Supervisor Hall control](https://github.com/amcnamara/research-complexity/blob/ab2962fe672f5ee2fd5f305389c277c4a36ca3fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-072058-eventual.md#hall-control) with $`d=31\lceil\log_2 L\rceil`$ and the same $p$ | All sufficiently large lengths give $`\log_N(u+1)=\Omega((\log_2 L)^{31/32})`$ in that argument. The larger source allowance escapes the transcript bound here. |
| [Every-length direct comparison](https://github.com/amcnamara/research-complexity/blob/88669ced286aac6a23b2c091ee96bd7111f123de/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/schedule.md#exact-first) at the prescribed $p,d$ | The lower estimate $`\Omega(K/\log_2 L)`$ for the target power uses linear log hardness in the bit count. That stronger seed premise is excluded from this test. |

**Next decision.** For independent review isolate the conditioning and simultaneous spread step (8)–(12), its use at a nonmembership leaf in (13), and the two different exterior counts in (17). To reopen the all-large construction at this budget, a sufficient route is a per-length **cost comparison** giving a superpolynomial positive parent with cheap children whose complete source charge fits. It must tolerate failure of positive recovery of both original test layers. The [checks and source comparison](checks.md) separate the current evidence from independent verification and priority.
