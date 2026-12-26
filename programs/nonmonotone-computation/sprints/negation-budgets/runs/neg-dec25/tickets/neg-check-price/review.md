# CHECK · The price of deleting a fixed number of NOT gates

**Confirmed in all three assigned cases, using an external sparse matching theorem.** I checked `neg-share-eliminate` at `b324db8a895f2e73ae287de5ba46b7959a931809`, specifically the comparison in [budgets.md, (13)](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/budgets.md) and the input to it from [price.md, (4)](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/price.md). The [record](../../results/neg-check-price.json) includes the frozen test, disclosure and default pin. The ten file digests match.

Fix a real $`a\gt1`$, integer $`d\ge1`$ and arbitrary nonnegative integer allowance $`p=p(N)=o(\log N)`$. At infinitely many lengths $N$ there is one total increasing bit on $N$ independent inputs with size at most $`N^a`$ at budget $`p+d`$, requiring size at least $`N^{a\,2^d-o(1)}`$ at budget $p$, for each row below. The witnesses may differ.

| Source | Target | Copies in my check |
|---|---|---|
| Exact | Exact | $`2^p`$ |
| Randomized | Randomized | $`3(2^p-1)+1`$ |
| Exact, when $`p\equiv0`$ | Randomized | One |

Both sides allow nonuniform DAGs, arbitrary depth and sharing, one output, free wires, constants and inputs. Each binary AND, binary OR and unary NOT costs one, including NOTs at inputs. Randomized means a finite input-independent law with success at least $`2/3`$ at **each input**, with both caps on **each draw**. Ignored input bits are allowed. The conclusions concern size caps at the specified budgets. If a source needs to use the full allowance, OR in copies of negated one, charging both gates each time.

**Prior exposure.** Before the 06:01:35 UTC freeze on 26 December 2026 I had reviewed six earlier claims in this run, seen program and supervisor material, and knew related inversion, sharing and sparse matching arguments. I knew of no prior reading of the precise proof. After freezing I saw supervisor references to logarithmic comparison, rounding and scalar pairing. Before opening the parent I developed the level comparison below and proved a direct extraction from sums of scores. This is a reused review session. The independent checks concern the mathematics, with no claim of independent discovery.

## Where the exponent comes from

Write $M$ for minimum exact monotone size. The substantive external input is a total increasing $m$-bit family $f$ of polynomial unrestricted size with $`\log_2 M(f)\ge c m`$ for a fixed $`c\gt0`$ and all sufficiently large $m$.

I checked [Cslib Frontier, degreeThree_lower_bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L94-L107), in the 25 December 2026 revision, and the [slot encoding](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L73-L134). The theorem gives selected degree-three bipartite hosts with $`r=\lfloor m/3\rfloor`$ vertices per shore and a $`2^{\Omega(r)}`$ monotone lower bound for deciding perfect matching on their subgraphs. Encode each left vertex with three edge slots, ignoring unused slots and leftover bits. Every input describes a subgraph, so the resulting predicate is total, increasing and in nonuniform polynomial size by ordinary bipartite matching. Wire a hypothetical monotone circuit back to the corresponding all-pairs inputs, fixing empty slots to zero. This is correct on every promised subgraph. Even polynomial overhead for input representation is absorbed. No uniform generation of the hosts or external randomized lower bound is required. A bound with log size only $`m^{\gamma+o(1)}`$ for $`\gamma\lt1`$ would give a weaker factor $`(2^d)^{\gamma+o(1)}`$ in the argument below.

### An independent level comparison

Set $`D=2^d`$, let $`m=D^\ell-1`$ and group the weights from zero to $m$ into aligned intervals of length $`D^i`$ at level $i$. On any such interval let the clipped bit agree with $f$, be zero below and one above. All clipped bits are increasing. At level zero all have polynomial monotone size. To see this, propagate both signs of each gate in the unrestricted DAG, swapping signs at a NOT. At weight $j$, replace the negative input literal at position $v$ by the positive test for at least $j$ ones outside $v$. AND the result with the weight-at-least-$j$ test and OR with the weight-above-$j$ test. Threshold tables suffice, including at both endpoints.

Let $L_i$ be the base-two logarithm of the maximum of $`2^{\ell^2}`$ and all the clipped monotone sizes at level $i$. Eventually $`L_0=\ell^2`$ and $`L_\ell\ge cm`$. Hence

```math
\max_{0\le i\lt\ell}\frac{L_{i+1}}{L_i}
\ge\left(\prod_{i=0}^{\ell-1}\frac{L_{i+1}}{L_i}\right)^{1/\ell}
\ge (cm/\ell^2)^{1/\ell}=D-o(1).
```

Take a maximizing step and $`K=2^{L_i}`$. The ratio exceeds one, so some actual parent $h$ at level $`i+1`$ satisfies $`M(h)\ge K^{D-o(1)}`$. Each of its $D$ children has monotone cost at most $K$. Also $`m=K^{o(1)}`$ since $`\log_2 m\le d\ell`$. The parent is nonconstant and vanishes at zero. This proves exactly the strength needed here. It avoids choosing a particular path of maximizers. In the pin's path argument the loss product contributes at most $`(e/(e+\ell))^{1+\eta}`$ with $`e=O(\log\ell)`$. Even after its floor factor $`\ell^{1+\eta/2}`$ the product tends to zero. No rate sharper than $`o(1)`$ is used in this verdict.

## Source costs on a single output

Number the children from zero. Let $z$ be the index for the input weight, clamped to the first or last child outside the parent. The score $`V=2z+h`$ has positive threshold circuits. The cut at $2j$ is a weight test or constant and the cut at $`2j+1`$ is precisely child $j$. Thus the rank $z$ is in $`[0,D-1]`$ and all cuts together cost $`O_d(K)`$, including polynomial costs in $m$.

For $t$ disjoint copies take their OR. Given scores $u,v$, replace them by

```math
2(\lfloor u/2\rfloor+\lfloor v/2\rfloor)
+\max(u\bmod 2,v\bmod 2).
```

This is increasing in both arguments. A low bit can fall only when the corresponding integer quotient rises. A cut of the combined score is therefore an OR over qualifying pairs of lower thresholds, ANDing the two child cuts for each pair. Share all child cuts. Iterating uses polynomially many gates in $t,D$ beyond the input cut circuits, because every score range has length at most $`2tD+2`$. The final parity is the desired OR, with rank at most $`W=t(D-1)`$.

Any Boolean table on this score with $w$ downward steps can be evaluated with $`\lceil\log_2(w+1)\rceil`$ NOTs. Number the runs separated by falls, so within each run the table is nondecreasing. Bisect the run indices with score thresholds. At each depth OR together the split tests ANDed with their active flags. Negate that one result, and propagate the flags using both signs. Exactly one flag is active. Use a constant or one threshold restricted to each final run. The binary overhead is polynomial in the range and unary gates are paid once per depth. A one-run table needs no NOT.

Put $`Q=2^p-1`$. In the exact case $`t=Q+1`$ gives $`W\le 2^{p+d}-1`$, so use the parity table. In the randomized case take $`t=3Q+1`$. Here

```math
3(2^{p+d}-1)-W=3\cdot2^p+2D-5\gt0.
```

My check uses just three equiprobable tables. Keep the two outer values at zero and one. On the consecutive pairs of positions $`(2j-1,2j)`$, repeat the three patterns `10`, `00`, `11` in cyclic order, choosing the initial phase uniformly. Only `10` falls and there is no fall between pairs. Each table has at most $`\lceil W/3\rceil\le 2^{p+d}-1`$ falls. Each interior position is correct in two phases. This is a finite law as requested. The pin's alternative chooses retained pairs and one common fill bit. Using one fill bit prevents extra falls and the strict integer slack above covers its rounding of the start probabilities.

Thus both constructions have a common upper bound $`C K\,2^{C(p+1)}`$ per draw for a fixed $C$ depending on $d$. At $p=0$ take a single copy and the exact source even in the randomized comparison.

## Direct extraction without choosing restrictions per draw

Fix padding first. For a target circuit of size at most $u$ consider the word of inputs to NOT gates in topological order, first bit most significant. Its numerical rank $r$ is at most $Q$. Pad on the left by zeros if needed. For output bit $c$ every cut of $`2r+c`$ has monotone size at most $u$.

Indeed, compare with a proposed word by freezing NOT outputs to the complements of the proposed bits. For an even cut initialize the comparison to true, for an odd cut initialize it to the frozen output. Sweep backward over frozen NOT inputs, using OR at proposed zero and AND at proposed one. Until the first unequal bit the actual and frozen inputs agree with each other. That bit decides, and earlier equalities propagate it. If all agree, the initialization decides. Treat out-of-range cuts as constants. The freed unary gates pay for the sweep. This also proves $r$ nondecreasing via the even cuts. The sum of the $`Q+1`$ odd cuts equals $`r+c`$, even when $c$ itself is nonmonotone.

Suppose we have a **single list** of $L$ draws with at most $B$ errors at every input. Set $`G=L-B`$, $`A=\sum r`$ and $`Y=\sum(r+c)`$. Start with all copies zero. Fix a prefix of copies at no words and vary only the next block $x$. Write $`A_0`$ for the sum of ranks before varying it.

* At any yes word $`Y\ge A_0+G`$ because $`A\ge A_0`$ and the OR is one.
* If the cut $`[Y\ge A_0+G]`$ accepts any no word, fix that word in this block. The OR is still zero, hence $`Y\le A+B`$ and $`A\ge A_0+G-B`$.

Consequently some such monotone cut computes $h$ whenever $`t(G-B)\gt QL`$. Otherwise all $t$ failures would push the sum past its cap. This chooses **one prefix and one threshold for the whole list**. Computing the cut uses at most $`L(Q+1)u`$ gates for the odd tests and $`O((L(Q+1))^2)`$ for counting by binary AND and OR. Neither fan-out nor sampling requires squaring $u$.

For the exact target take $`L=G=1`$ and $`B=0`$. For the randomized target take

```math
t=3Q+1,\quad v=9t(tm+1),\quad L=9tv,\quad
B=(9Q+4)v,\quad G=(18Q+5)v .
```

The allowed error fraction is $`B/L=1/3+1/(9t)`$. Draw $L$ independent circuits from the law. By Hoeffding's inequality and a union bound, the probability of exceeding $B$ errors anywhere on the $tm$ relevant bits is at most

```math
2^{tm}\exp\big(-2L/(9t)^2\big)
=2^{tm}\exp(-2(tm+1))\lt1.
```

The strict margin is $`t(G-B)-QL=tv`$. With one fewer block even exact one-third error would tie the rank cap in this test. The pin obtains its own strict margin by [rounding into rank intervals](https://github.com/amcnamara/research-complexity/blob/8a3f769a31d621bcd1869125fb84b309f1337f4e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-coins/proof.md#two-positive-sums-per-answer). For its sample size $`(18Q+9)v`$ and interval width $`(6Q+1)v`$, the end of $`3Q+1`$ intervals exceeds the rank cap by $v$. My extraction uses the sum directly, without reconstructing that rank. Either way

```math
K^{D-o(1)}\le M(h)\le (u+1)\,\mathrm{poly}(tm,Q+1).
```

## Choosing the length last

For each $K$ above, choose the smallest integer $`N\ge K^{1/a}`$ with $`C K\,2^{C(p(N)+1)}\le N^a`$. For every fixed $`\xi\gt0`$, the candidate $`\lceil K^{1/a+\xi}\rceil`$ eventually qualifies. Its overhead is $`K^{o(1)}`$, whereas the power slack is at least $`K^{a\xi}`$. Thus $`N=K^{1/a+o(1)}`$ even for noncomputable or oscillating allowances. We did not choose a different length at each level. The number $tm$ of live bits is $`K^{o(1)}\lt N`$, so using ignored bits is legal. The target lower bound after fixing those bits gives

```math
u\ge K^{D-o(1)}=N^{a\,2^d-o(1)} .
```

Here the loss from subtracting one is negligible. The chosen lengths are unbounded since $`K\ge 2^{\ell^2}`$. Passing to a strictly increasing subsequence gives the claimed quantifier. This leaves open polynomial elimination of one NOT on arbitrary increasing outputs, and the result gives no eventual lower bound at every length or exact-source versus randomized-target comparison for positive $p$.

## Verification and provenance

* **Formal coverage.** I replayed the pinned [Rank.lean](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/Rank.lean) on Lean 4.19.0. Its `block`, `odd_cut` and `room` check OR restrictions, extraction from a supplied rank, and the source width inequality. My [PriceCut.lean](PriceCut.lean) checks `oneCut`, `exactCut`, `gap` and `sampleCut` for the summed rank and score under the stated cap and yes and no inequalities. The printed axioms for each are subsets of `propext`, `Classical.choice` and `Quot.sound`. Neither file verifies sampling, transcript construction, interpolation, gate counts, asymptotics or the full theorem.
* **External status.** The sparse matching theorem is a public formal result used as an external input. I inspected its statement and the pinned [HOST build record](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md), which reports a successful target build with Lean 4.38.0-rc2 and the usual three axioms for `degreeThree_lower_bound`. I did not rebuild that dependency or independently audit its proof. The host conversion and the deductions above are hand arguments.
* **Finite controls.** [controls.py](controls.py) checked all 168 increasing truth tables on four bits and 1,680 coarser odd cuts, 32,768 triples of scores, and three rotations at 179,856 score positions across 48 budget pairs. It checked the strict sample margin and the one-fewer-block tie. These are identity checks, with no empirical estimate of circuit minima.

From the repository root, replay the formal and finite checks with the project Lean toolchain.

```sh
set -eo pipefail
base=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets
rev=b324db8a895f2e73ae287de5ba46b7959a931809
python3 -B "$base/neg-check-price/controls.py"
git show "$rev:$base/neg-share-eliminate/Rank.lean" | (cd lean && "$HOME/.elan/bin/lean" --stdin)
(cd lean && "$HOME/.elan/bin/lean" "../$base/neg-check-price/PriceCut.lean")
```

### Closest comparisons

[Fathi, v1, Theorem 30, pp. 21–22](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) splits a matching weight interval to force a multiplicative gap in positive size. The reviewed argument compares **logarithms** with a growing floor, which controls the power of the baseline even when the selected split is far from a leaf. In the same paper, Lemma 7 treats transcript cuts, Theorem 9 and Proposition 11 treat disjoint voting and rank addition, Theorem 17 treats randomized votes and Theorem 47 pairs layers. The [earlier scalar construction](https://github.com/amcnamara/research-complexity/blob/8a3f769a31d621bcd1869125fb84b309f1337f4e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-coins/examples.md#a-scalar-construction-from-positive-cuts) applies pairing to score positions. [Kardeş, v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) give the clipped-interval simulation and fixed savings at logarithmic budgets. [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) provides a related deterministic OR reduction. My argument above derives the needed inequalities directly.

I searched local and program records, the public index, the academic graph and web sources for negation-limited circuits, removal of one gate and rank comparisons. I verified the Kardeş and Fathi PDF digests against the [source manifest](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv). The graph spans S2AG CS on 10 November 2026, Crossref-to-arXiv links through July 2026 and arXiv metadata through 25 December 2026. Citation coverage was sparse, including missing graph matches for recent manuscripts. I found only partial access to Cruz and the [Sung–Tanaka comparison](https://doi.org/10.1016/S0020-0190%2801%2900264-2). **Priority remains open.** This verdict concerns the specified size comparison only.
