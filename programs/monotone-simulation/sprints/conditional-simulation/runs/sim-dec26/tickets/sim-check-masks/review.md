# Short witnesses and simultaneous positive interval outputs

**Confirmed for both assigned bounds.** The total size claim holds for every integer $`d\ge0`$. For the K3 seed at the specified width, all starts at all occurrences together cost at most $`n^{1+5\alpha/2+o(1)}`$ under the stated eventual ordinary-size assumption.

This review covers [the two bounds in bands.md](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md) at `647cfb257b1e233fb7c5604131acb93175eb324d`. The parent `sim-root-margin` was in progress. Its entire pin consists of that proof, [Masks.lean](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/Masks.lean) and [bands.py](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.py). I checked the three file hashes. The verdict excludes later work and any further rank or whole-family claim.

**Consequence for `family`.** The interval construction pays a fixed polynomial for this width even on dense seed inputs. The seed table alone gives no construction for the HALF-CLIQUE input at the root. It leaves the whole-family saving open.

## Statement checked

Identify a word with the subset of its one positions. Let $f$ be increasing on $`m\ge1`$ bits with ordinary size $s$. Every yes word contains some yes set of size at most $k$, where $`1\le k\le m`$. Charge each binary AND or OR and each unary NOT once, including input NOTs. Constants, wires and fan-out are free. Depth is unrestricted. The output circuit is one exact nonuniform DAG using only positive gates, with all $`m+1`$ outputs present at once. Define

```math
J=\lceil \mathrm{e}(k+1)\ln(2m)\rceil,\qquad
H=\sum_{i=0}^{\min(d,J)}\binom Ji,\qquad M=m+1 .
```

The requested charge is $`O(M^5(J+1)(s+1)H)`$ with an absolute constant. The required output at each $`0\le a\le m`$ is

```math
[|x|\gt a+d]\ \lor\ \bigl([|x|\ge a]\land f(x)\bigr).
```

Thus $d$ is the difference of the endpoints. In particular $`d=0`$ requires one exact weight.

## A common choice of masks

A dictionary has $J$ masks, each a subset of the $m$ positions. It separates $S$ if each position outside $S$ lies in some mask disjoint from $S$. The dictionary may depend on $S$. The entire collection must be fixed before receiving $x$.

Here is a direct averaging check. Start with all sets $S$ of size at most $k$. In a round, keep all outstanding pairs $`(S,i)`$ for which $`i\notin S`$. Choose a mask hitting as many outstanding pairs as possible, where a hit includes $i$ and avoids $S$. Remove the pairs hit. A mask given by the zero symbols of a uniform word over $`k+1`$ symbols hits each pair with probability

```math
\frac1{k+1}\left(\frac{k}{k+1}\right)^{|S|}
\ \ge\ \frac1{\mathrm{e}(k+1)} .
```

The maximizing mask therefore removes at least that fraction. Starting a round with $R$ unresolved witnesses leaves at most $`mR\exp(-J/(\mathrm{e}(k+1)))\le R/2`$ pairs after $J$ steps. At most that many witnesses lack a complete dictionary in this round. Restart with **all** outsiders of each such witness. Starting from at most $`2^m`$ candidates, $`m+1`$ rounds suffice. Pad finished rounds with empty masks. This is an existence argument with no search charge at evaluation time.

I also checked the pinned probabilistic argument by counting all arrays in Lean. For each fixed witness and outsider, at most a $`1/(2m)`$ fraction of dictionaries fail to separate the pair. Union over outsiders **first**, then take the $`(m+1)`$-fold product for that witness, then union over witnesses. At most half the arrays fail. This order avoids paying for a union over all small sets in the length of each dictionary. The quantifier is one dictionary per witness covering all its outsiders, with every dictionary included in the DAG.

## A stronger induction for the same transitions

Make a positive circuit $`P(z,N)`$ on positive and proposed negative literals with $`P(z,\bar z)=f(z)`$. Propagate both polarities through the given ordinary DAG. AND and OR use a gate and its dual, and NOT exchanges the two wires. This costs at most $`2s`$ gates per copy. Only positivity in $N$ and agreement on exact signs will be used.

Fix a dictionary $`(U_j)`$. Index a table by a set $I$ of used mask indices of size at most $d$. Put

```math
W_I=\bigcup_{j\in I}U_j,\qquad
z=x\setminus W_I,\qquad r=d-|I| .
```

For each $`0\le p\le m`$ compute $`A_{I,p}=[|z|\ge p]\land P(z,N)`$. At $`r=0`$ use $`N_i=[|z\setminus\{i\}|\ge p]`$. At larger remaining depth set already cleared negative literals high. For every live $i$ use the following equivalent form of the parent's transition, indexed by the child cut $q$.

```math
N_i=\bigvee_{\substack{j\notin I,\ i\in U_j\\[0pt]0\le q\le p}}
\left([\,q+|(z\cap U_j)\setminus\{i\}|\ge p\,]\land
 A_{I\cup\{j\},q}\right).
\qquad (1)
```

An empty OR is zero. Each comparison uses a fixed threshold $`p-q`$. At the base, the omission count for a cleared bit is $`|z|`$. Thus the negative input differs from the parent's constant one only when the guard is already false.

**Acceptance at every lower cut.** Suppose $z$ contains a separated yes witness $S$. I claim $`A_{I,p}=1`$ for **every** $`p\le |z|`$. It suffices to show that each absent bit gets negative literal one. At the base this follows from the omission count. For absent live $i$, separation supplies a mask containing $i$ and missing $S$. Its index is fresh because $i$ is live. Write $`c=|z\cap U_j|`$ and choose $`q=\max(0,p-c)`$. The comparison succeeds. The child still contains $S$ and has weight $`|z|-c\ge q`$. By induction it accepts, giving $`N\ge\bar z`$ and hence acceptance. This works even when $`c\gt p`$.

**Strict loss on a false word.** If $`f(z)=0`$ and the test accepts, then $`|z|\gt p+r`$, for every dictionary. Otherwise all present bits would have to get negative literal zero. Indeed at the base their omission counts are below $p$ when $`|z|\le p`$. For a present $i$ and a passing term of (1), at least $`p-q+1`$ live ones are erased, including $i$ itself. From $`|z|\le p+r`$ the child has weight at most $`q+r-1`$. It is still false by monotonicity and must reject by induction. Thus $`N\le\bar z`$ and $P$ rejects. Overlaps are harmless because only positions still present in $z$ enter the count.

At the empty set use just $`p=a`$ in each dictionary and OR the results with $`[|x|\gt a+d]`$. The guard enforces the lower tail. The two inductions give agreement through the inclusive upper endpoint. The pinned OR over additional cuts up to $`\min(m,a+d)`$ works too. Below $a$ all guards fail, and an in-band false input has $`|x|\le p+d`$ for every such cut. If $`d\gt J`$ and all masks have been used, a separated witness leaves no absent live position, so acceptance does not require any further transition.

## Gate accounting

For each dictionary build the tables in order of decreasing $`|I|`$. Identical sets and thresholds have identical data, including $r$, regardless of the order of deletions. A child strictly increases the set size. The exact number of possible sets is $H$ even when mask contents repeat, since the keys are sets of indices.

The following charges are for **all** $p$ at one set in one dictionary.

* Sort at most $m$ selected bits by insertion, using one binary OR and one binary AND per comparator. This gives every threshold for fewer than $`M^2`$ gates. Use one table for $z$, at most $m$ omission tables at the base, or at most $`mJ`$ tables for the pairs in (1). This costs at most $`M^3(J+1)`$ gates.
* There are at most $`mJM^2`$ terms in (1) across all cuts. Accumulate them from constant zero for at most $`2mJM^2`$ AND and OR gates.
* All signed copies and lower guards cost at most $`M(2s+1)`$. No transition evaluates a fresh copy of its child.

Multiply by $`MH`$ for the dictionaries and sets. One more threshold table and even the parent's separate output unions and guards take at most $`M^2+M^3+2M`$ extra gates. Together these charges are below $`12M^4(J+1)(s+1)H`$, within the requested bound with an absolute constant. An overlarge cutoff is wired low. No step loops over $d$ once it exceeds both $J$ and $m$.

## All occurrences of the fixed K3 seed

Use the [fixed K3 conventions](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/negation-bounds.md) with $`\varepsilon=1`$, fixed admissible seed parameters and all ignored bits. Assume $`C(F_n)\le n^A`$ eventually for one fixed $A$. For [Kardeş v1, Section 3](https://arxiv.org/pdf/2612.00464v1#page=6), each accepting polynomial supplies its image as a yes set of size at most $`k=\Theta(\sqrt m)`$. Supersets need no new polynomial. The bound above therefore applies even when the actual word is dense.

**Ordinary size at the required length.** I rechecked the [local seed restriction](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md#a-separate-restriction-for-every-small-tree), also used in my [earlier transfer review](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-transfer/review.md). Only $`s=m^{O_A(1)}`$ is needed. Here is why it follows.

At every sufficiently large graph order $v$, fixing the two recursive children of $`F_{8v^2}`$ to opposite endpoints leaves native HALF-CLIQUE. The seed rejects the zero word, and eventually the identity polynomial certifies the all-one word. These values propagate through majorities. For the desired seed, hardwire its actual parameters in an ordinary verifier of size polynomial in $m$. Check the coefficient ranges, evaluations, number of distinct images and membership in the given support. Even tables for arithmetic on a constant number of field elements have polynomial Boolean size in $m$.

Use a multipartite consistency graph for this verifier. Its parts list valid local assignments of each gate, binary choices for the data and witness bits, an output-one demand and a singleton anchor. Join compatible records across parts, requiring the edge to the anchor for a high data choice to be the corresponding input bit. This permits exactly accepted subwords. For $u$ vertices and $p$ parts a $p$-clique is equivalent to seed acceptance. Add $u$ mutually adjacent vertices joined to the old graph, then $`2p`$ isolates. The new threshold $`u+p`$ realizes this test at $`v=2(u+p)=m^{O(1)}`$, with $`v\to\infty`$ because the input parts are present. Thus $`s\le(8v^2)^A`$ eventually. This fixes the desired seed in the auxiliary graph regardless of the auxiliary K3 seed. Direct restriction at the current length alone gives only $`n^A`$, which would leave an extra exponent.

**Checking the coefficient.** Write $`L=\log_2 n`$, $`\lambda=\log_2 m`$, $`\tau=\log_2\lambda`$. The least prime at or above $`L^2(\log_2 L)^3`$ lies within a factor two by Bertrand's postulate for large $n$. Hence

```math
m=\Theta(L^2\lambda^3),\quad
\lambda=\Theta(\log_2 L),\quad
J=\Theta(L\lambda^{5/2}).
```

For each fixed $`\alpha\gt0`$ let $`d=\lfloor\alpha L/\tau\rfloor`$. Eventually $`d\ge1`$ and $`d/J\to0`$. Bound the sum by comparing successive terms backwards. The ratio is at most $`\rho=d/(J-d+1)=o(1)`$. Comparing factors for the lower bound and using $`d!\ge(d/\mathrm e)^d`$ for the upper gives

```math
(J/d)^d\le\binom Jd\le H\le\frac{\binom Jd}{1-\rho}
\le\frac{(\mathrm e J/d)^d}{1-\rho}.
```

In particular

```math
\log_2 H=d\left(\tfrac52\tau+\log_2\tau+O_\alpha(1)\right)+o(1)
=\left(\tfrac52\alpha+o(1)\right)L .
```

Here $`J/d=\Theta_\alpha(\lambda^{5/2}\tau)`$ and $`\log_2\tau=o(\tau)`$. All polynomial factors in $m$, $J$ and $s$ contribute $`o(L)`$ to the logarithm. For $`Q=\binom{\lfloor\sqrt{n/8}\rfloor}{2}`$ and $`j=\lfloor\log_2(Q/m)\rfloor`$, [equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) uses $`2(2^j-1)\le2Q/m\le n`$ seed occurrences. Buying the entire table independently at each occurrence proves $`n^{1+5\alpha/2+o(1)}`$. Nothing must be shared across different seed inputs.

## Checks, limits and attribution

My first test challenged the witness quantifiers, the subset cost and the length exponent. This session had already seen sign substitutions, interval selection and the ordinary seed restriction. The complete exposure and first test are in the frozen review record.

* [Witness.lean](Witness.lean) proves the two inductions, clipping, the set count and valid child indices for actual finite masks. [Cover.lean](Cover.lean) proves the finite-array count including the ceiling in $J$. Its `allStarts` theorem supplies one family for all words, starts and widths, given the increasing bit, short witnesses and a positive signed extension correct on exact literals. It does not claim a single DAG for all widths. The gate compilation and costs, the K3 restriction and the asymptotics are hand proofs.
* The pinned parent replay passed on 197 increasing functions, 7,555,588 states and both parent Lean theorems. The independent Lean files and the parent's file were checked at Lean 4.19.0 with trust zero and warnings fatal. The independent files use Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All reported axiom lists are confined to `propext`, `Classical.choice` and `Quot.sound`.
* [replay.py](replay.py) materializes binary gates with earlier wire indices and evaluates truth tables in parallel. Three signed Shannon expansions test different behaviors on inconsistent literals. Across 84 builds it checked 259,044 function, input and start cases for each output rule, including empty, repeated and overlapping masks and $`d=10^9`$. Some test books are deliberately shorter than $J$. The largest test DAG has 23,387 gates counting both rules. One child wire had 20 uses. The script also checks 28 tiny greedy covers and 18 prime-length examples with a representative $`k=\lfloor\sqrt m\rfloor`$.
* Two mutations failed as predicted. Counting the tested bit in (1) permits a false positive for constant zero on $`11`$ with the single mask $`01`$, $`p=d=1`$. Ignoring all other erased bits loses a true answer for the low bit on $`011`$ with mask $`110`$, $`p=2`$, $`d=1`$. Each is a local failure at a single root under a signed circuit with the correct exact-sign values.

Replay from the repository root, supplying a built project at the pinned Mathlib revision.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-masks
sh "$dir/check-lean.sh" ../math
python3 -B "$dir/replay.py"
```

[Kardeş v1, 30 November 2026, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) gives the short-interval sign substitution. [Aldridge, Johnson and Scarlett, v4, 14 May 2026, proof of Theorem 2.3](https://arxiv.org/pdf/1902.06002v4#page=45) uses the fixed-set separation probability for Bernoulli tests. The [earlier restart](https://github.com/amcnamara/research-complexity/blob/e99e9cfb103ae7bdc226f46c5208bbb336fe4fe0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/restart.md) protects a sparse input. The [shared deletion tables](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/scale.md#a-genuine-retained-upper-bound-for-the-control) and [their K3 use](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/result.md#proof-of-the-transfer) index individual coordinates. The assigned proof preserves a short witness while charging other live ones removed by each mask. No external hardness theorem is needed.

Priority remains open. I checked the program index, semantic candidates, recent primary texts and offline citations under arXiv and DOI identifiers. The index included arXiv updates through 25 December 2026, S2AG CS from 10 November and July Crossref links. Older local vectors were stale and the Kardeş citation record was incomplete.
