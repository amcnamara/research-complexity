# Finite positive bands from separate recounts

**Confirmed for the assigned implication.** With the hypotheses below, each requested interval has a zero-NOT circuit of size at most $`Ts+T(T-1)`$. It is exact on every graph in the interval. The circuit may depend on the interval. No label is required outside it.

I verified the 22 default manifest hashes by `git show` at `c01083864c2ef47f01b1296ad5b4d947a06001d7` for `sim-band-interior`. The subject is the finite part of [result.md (27)](https://github.com/amcnamara/research-complexity/blob/c01083864c2ef47f01b1296ad5b4d947a06001d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/result.md#finite-answer) with [order.md (1)–(3)](https://github.com/amcnamara/research-complexity/blob/c01083864c2ef47f01b1296ad5b4d947a06001d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/order.md), [transfer.md (7), (9)–(11) and extraction](https://github.com/amcnamara/research-complexity/blob/c01083864c2ef47f01b1296ad5b4d947a06001d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/transfer.md) and [placement.md (12)–(13)](https://github.com/amcnamara/research-complexity/blob/c01083864c2ef47f01b1296ad5b4d947a06001d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/placement.md). I use the explicit insertion price only. This check excludes the growth schedule, optional edges, shared predicates and later extensions.

**Exposure.** I had substantial exposure to transcript cuts, ranks, padding, graph restrictions and sampling in this run. My [earlier placement check](https://github.com/amcnamara/research-complexity/blob/83b59c75f1a4cebc720e5c96b62d2c6c568c294c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-enabled/review.md) verified the simultaneous graph maps and left this implication open. I may have seen hints or statements of this implication. I froze my test and exposure before the source disclosure for this review. I tested arbitrary key deletions, looked for false comparisons across layers and checked whether the entire prefix loss could be charged to one answer class. I also tested concentration on dependent pairs and the final gate count.

## Statement and available coordinates

Take the K3 family of [Kardeş v1, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at parameter one and sufficiently large $n$. Write $`v=\lfloor\sqrt{n/8}\rfloor`$ and $`Q=\binom v2`$. Throughout, $`\mathrm{HC}_a`$ asks for a clique of size $`\lceil a/2\rceil`$ on labelled edge inputs. Fix a globally exact circuit of size $s$ with binary AND and OR, unary NOT including input inversions, unrestricted depth, free constants, wires and fan-out. Fix one topological order of the NOTs. The distinct attained keys are their input vectors followed by the answer $f$, in lexicographic order. Let $r$ count strict answer drops through the current key in this full list.

Pin both non-graph branches to opposite votes, using fixed words of combined weight $c$. The answer is now $`y(G)=\mathrm{HC}_v(G)`$. The active length is at most $`3Q\le3n/16`$, leaving $`D\ge13n/16`$ ignored bits. Fix one order on them and write $`r_G(t)`$ for the global rank with the first $t$ high and the rest low. For every graph and every integer $`w\in[n/3,2n/3]`$, the reference count $`t_w(G)=w-c-|G|`$ belongs to $`[0,D]`$ since $`c+|G|\le3Q`$ and $`w\le D`$.

Fix $`h\ge1`$ distinct such weights. Recount drops on each layer of this same cylinder using all ignored fillings. Denote the number by $`d_w`$. Set

```math
R=\sum_w d_w,\qquad D_y=\max_{G:\,y(G)=y}\big(r_G(D)-r_G(0)\big),\qquad
\Delta=\min(D_0,D_1).
```

For integers $`j\ge1`$ and $`u\ge2`$ let $`L=\lceil\sqrt j\rceil`$, $`80Lu\le v`$ and $`m=\binom u2`$ (the parent's $N$). Fix any $`[l,l+\ell-1]\subseteq[0,m]`$ of $`1\le\ell\le m+1`$ consecutive integer weights. The required hypothesis and parameters are

```math
\Gamma=jh-R-(j\ell-1)\Delta\gt0,\qquad
\gamma=\frac{\Gamma}{j(h+R)},\qquad
T=\left\lceil\frac{8(m+1)}{\gamma^2}\right\rceil .\qquad (27)
```

If either label is absent from this interval at order $u$, a free constant suffices. This covers $`u=2`$. In the rest of the proof both classes occur.

## Retained scores and the cost of moving them

Each adjacent label change raises $`S=2r+f`$ by one, and equal labels leave it unchanged. Hence a lower threshold on $S$ selects a suffix. For a nontrivial suffix, freeze every NOT output to the complement of its input in the first accepted key. In that frozen circuit start with one if the required answer bit is zero, and with the frozen answer otherwise. Sweep the address in reverse. Combine the current bit with the corresponding frozen NOT input by OR at a required zero and AND at a required one. At the first differing address coordinate in forward order, the frozen input is exact because all preceding NOT outputs agree. It determines the comparison, and all earlier coordinates pass that value. Full agreement gives the required answer comparison. Empty and full suffixes use constants.

With $q$ NOTs the frozen part has at most $`s-q`$ gates. Its internal wires remain shared and the sweep uses at most $q$ binary gates. This works even for a NOT feeding another NOT or a raw input serving as output. In particular every score threshold is positive on the full cube. So are rank thresholds, since $`r\ge b`$ is $`S\ge2b`$. Thus every prefix rank chain is nondecreasing.

For one weight retain its keys in order, including any ties in score. Start with a virtual zero answer. Mark the destination score at each change. An even marker is a drop and an odd marker is a rise. Let $`E_w(r)`$ and $`O_w(r,f)`$ count the respective markers at most $S$. Markers are strictly increasing, as a change requires a larger score. A later tied key can never contribute an extra marker at the same score. Through any retained key the number of rises minus drops is exactly its bit. Hence

```math
E_w(r)=\text{drops so far on this layer},\qquad
O_w(r,f)=E_w(r)+f .
```

There are $`d_w`$ even markers and at most $`d_w+1`$ odd ones, including a possible initial rise. For fixed $f$ a rank increase of $a$ crosses at most $a$ markers of each parity, even off the layer. In particular, an odd threshold at rank $b$ requires $`r\gt b`$ on a no. A comparison of local counts **between** layers would fail. For example, in the global score list $`(1,2,2)`$ retain the first two keys on one layer and only the last on another. Their last scores agree and their drop counts differ.

For fixed $G$, assign each integer rank level between its endpoint ranks to the unique prefix step that first crosses it. When all reference counts shift by $a$, any particular step is crossed at most $a$ times because the starts are distinct integers. The same argument uses the lower endpoints for a downward shift. By the marker bound, the total change of the chosen counts in one direction is therefore at most $`aD_{y(G)}`$. Every weight can have its own marker list. Only the underlying rank chain is shared.

Let $`P(G)=\sum_w E_w(r_G(t_w(G)))`$. Then $`0\le P(G)\le R`$ and the reference odd sum is $`P(G)+h\,y(G)`$. These reference values are used only for comparison in the proof.

## One edge between consecutive stages

The placement note, Lean file and Python probe match the earlier placement pin byte for byte. I rechecked the interface as follows. Assign each copy to its own cell of an $`L\times L`$ grid. Separate row and column parts choose one cell, with their cross edge present precisely for enabled cells. For each of the $u$ names use left and right membership parts, each with one zero option. Their one options carry the selected row and column respectively. Constant edges require identical membership for the two parts of a name and agreement with the appropriate selector. For names $`x\lt y`$, only the edge between the left one of $x$ at row $a$ and the right one of $y$ at column $b$ carries that cell's data bit for this pair. The opposite orientation is unrestricted. Unused cells are disabled. No equality constraint reuses a data edge.

Count the membership bits exactly, with zeros to $`H=2^p`$ leaves where $`p=\lceil\log_2 u\rceil`$. At level $a$ each of $`H/2^a`$ sums needs $a$ full adders, each represented by a part of at most eight consistent input and output records. Shared wire names must agree, starting carries are zero, the final carry at each sum is retained, and the root value is fixed to $`\lceil u/2\rceil`$. Each local sum plus twice the carry out equals the three input bits added together. Thus a transversal enforces that count and every admissible membership assignment extends. There are $`2H-p-2\lt4u`$ adder parts. If the core has $b$ parts and $z$ vertices,

```math
b\le z\le 2L(u+1)+2u+8(2H-p-2)\le40Lu\le v/2 .
```

Join a clique of $`\lceil v/2\rceil-b`$ vertices to the core and isolate the remaining vertices. A qualifying clique must take all joined vertices and one vertex from every part since parts are independent and isolates cannot participate. It picks exactly the required names in a single enabled graph. Conversely each qualifying graph can supply exactly that many names and extend to a clique.

Thus enabling copies zero through $i$ yields a graph $`G_i`$ with

```math
y(G_i)=\bigvee_{a=0}^{i}\mathrm{HC}_u(x_a),\qquad
|G_i|=C+i+\sum_{a=0}^{j-1}|x_a| .
```

Here $C$ includes the first enable. All data edges, even those of disabled copies, occur once in fixed positions. Each next enable changes a single zero to one. These are free wires and constants. The count records are host vertices and involve no evaluated adder gates.

## Charging the smaller drift for the two prefix shifts

Take any tuple of $j$ ordered pairs of band words, each pair a yes and a no for $`\mathrm{HC}_u`$. At stage $i$ fill earlier copies with their no words and later copies with their yes words. Substituting either current word gives graphs $`Y_i,N_i`$ with answers one and zero. Repeated words are allowed. The data in $`N_i`$ and $`Y_{i+1}`$ are identical.

For each weight the reference count for $`N_i`$ is one higher than for $`Y_{i+1}`$. Lower it to the latter count. Then all even tests for that weight compare in the correct direction on the two inputs by positivity. The total lost on the no side is at most $`D_0`$ by the unit shift bound. Instead one can raise the yes prefix, paying at most $`D_1`$. Both counts are legal by the middle-third reserve. In particular,

```math
P(N_i)-P(Y_{i+1})\le\Delta .
```

For the actual odd tests leave the current word free. Put $`p_*=l`$ if $`D_0\le D_1`$ and $`p_*=l+\ell-1`$ otherwise. Fix the ignored count for stage $i$ and weight $w$ to

```math
w-c-C-i-\sum_{a\ne i}|x_a|-p_* .
```

This is legal by considering any word of weight $`p_*`$ in the current slot, irrespective of label. It uses neither member of the current pair. Each test is a single global suffix circuit after free substitutions. Its ignored count differs from the reference for current word $x$ by $`|x|-p_*`$, constant across weights.

Write $`U_i,V_i`$ for the actual sums of all odd tests at the yes and no words. With the low endpoint, positivity gives $`U_i\ge P(Y_i)+h`$ and the no shift gives $`V_i\le P(N_i)+(\ell-1)\Delta`$. With the high endpoint the no sum can only decrease and the yes sum loses at most $`(\ell-1)\Delta`$. Neither case bounds the other label's drift by the minimum. Combining gives

```math
\begin{aligned}
\sum_i(U_i-V_i)
&\ge j\big(h-(\ell-1)\Delta\big)+P(Y_0)-P(N_{j-1})
 +\sum_{i=0}^{j-2}\big(P(Y_{i+1})-P(N_i)\big)\\[0pt]
&\ge jh-R-\big(j(\ell-1)+j-1\big)\Delta=\Gamma .
\end{aligned}
```

Only the references have to support the intermediate comparisons. For $`j=1`$ the bridge sum is empty. For $`\ell=1`$ there is no loss at the current word. Zero drift on either label removes both charges.

## From a tuple estimate to one circuit

For every choice of stage, layer and odd marker, the other positions specify a test of size at most $s$. Denote this choice of indices by $k$ and its stage by $`i(k)`$. The number of choices is positive and at most $`j(h+R)`$. For a tuple $X$ of pairs let $`a_k(X)`$ be the resulting circuit and $`d(a,p)`$ the yes output minus the no output of test $a$ on pair $p$.

Fix an arbitrary probability law on pairs, allowing any dependence within a pair. Draw $X$ independently across stages from that law and take one more independent pair $Z$. Swapping $Z$ with $`X_{i(k)}`$ preserves the joint law and leaves $`a_k(X)`$ fixed. Thus

```math
\sum_k\mathbb E\,d(a_k(X),Z)
=\sum_k\mathbb E\,d(a_k(X),X_{i(k)})\ge\Gamma .
```

Averaging fixes an index and the other words with expected gap at least $`\gamma`$ on a fresh pair. This holds for every law with the tests drawn from the same finite set.

The pinned update multiplies pair weights by $`(1-\theta)^d`$ for $`\theta=\gamma/2`$, $`d\in\{-1,0,1\}`$. Here $`0\lt\gamma\le1`$ and a positive average implies $`\Pr[d=-1]\le1/2`$. The mean multiplier is $`1-\theta\mathbb E d+\theta^2\Pr[d=-1]/(1-\theta)\le1-\gamma^2/4`$.

I also checked a different update formally. Put $`a=1+\gamma/2`$. On the same three gaps,

```math
a^{-d}\le1+\gamma^2/4-(\gamma/2)d .
```

For the only reciprocal case multiply through by $a$, leaving slack $`\gamma^3/8`$. The weighted mean therefore has the same upper bound. For either update start each ordered pair at unit weight and choose a test for the normalized weights at each round. At the specified ceiling $T$, the final total is at most

```math
2^{2m}\exp(-T\gamma^2/4)\le\exp(2m-2(m+1))\lt1.
```

Every pair has strictly positive cumulative gap since otherwise its own final weight would be at least one. Use the minimum number of accepting tests over yes words as a fixed threshold between one and $T$. Inserting vote $i$ into the sorted earlier bits takes $`i-1`$ comparators, each giving OR and AND. The threshold is one output wire. The sum of gate counts is at most $`Ts+2\sum_{i=1}^T(i-1)=Ts+T(T-1)`$. The circuit needs no separate computation of graph weight, rank or pair probabilities. Every choice is fixed nonuniformly and all randomness has been eliminated.

## Attempts to break the bound

[stress.py](stress.py) reconstructed 66,728 nonempty suffixes of 41,185 two-input circuits through three gates, including constant sources and shared wires. It checked 86,870 nonempty retained lists from all answer words of lengths one through eight, including 55,862 with tied scores. The checks compare each marker count with a fresh scan and test both slopes at off-list scores.

A separate toy test used two three-bit ballots, the first bit as the vote, one enable and 200 ignored bits. Its rank is a monotone integer function of the data, enable and ignored weight. Thirteen extra pins extend the unrestricted order to realize both labels at every rank by taking a maximum or minimum with their weight. Such ranks can be recorded in unary by feeding their positive thresholds to NOT gates and ignoring their outputs. The tests concern the transfer inequalities only. They provide no evidence that K3 satisfies the surplus premise.

For both examples below take the interval $`[1,2]`$ and repeat the same pair in both positions, a yes with only the vote high and a no with both other bits high. Weights are the listed offsets from $`95+c`$. Columns of values follow $`Y_0,N_0,Y_1,N_1`$.

| Endpoint | $`(D_0,D_1)`$ | Offsets | Reference even sums | Actual odd sums |
| --- | --- | --- | --- | --- |
| Low | $`(1,13)`$ | $`(-8,-4,-3)`$ | $`(0,1,0,2)`$ | $`(3,2,3,3)`$ |
| High | $`(13,1)`$ | $`(-3,-2,2)`$ | $`(0,2,1,2)`$ | $`(2,2,3,2)`$ |

Here $`h=3`$, $`R=2`$, $`\Gamma=1`$ and the actual gap sum is one. The end loss is two, the two current-word shifts cost one each and the bridge costs one. Omitting the one-step bridge charge would predict two. Across 6,510 tuples the unadjusted bridge reversed 1,459 times. All corrected estimates held, with six tight positive cases. I checked test selection for 508 laws including point masses and weights skewed by a factor up to $`10^{80}`$. A separate three-bit majority test with negative individual pair gaps and $`\gamma=3/10`$ checked the pinned multiplier by integer arithmetic. It used 356 votes, threshold 237 and 126,380 binary gates for insertion.

## Verification and replay

* [Markers.lean](Markers.lean) proves strict marker rank order for each parity, the retained readout identity and marker count bounds. Use previous score zero in `ordered`, `retained` and `lengths`.
* [Averaging.lean](Averaging.lean) proves `weighted` by swapping a tuple entry with a fresh pair. It assumes the gap budget for every tuple and invariance of each chosen test under changing its own pair. The budget follows since the number of indices times $`\gamma`$ is at most $`\Gamma`$.
* [Separation.lean](Separation.lean) proves `separate` from that weighted guarantee, the three allowed gaps, the cardinality bound and the lower bound on $T$. It constructs an existential list of exactly $T$ tests with positive total gap on every pair.

The pinned Lean files cover threshold slopes and staggered shifts, the two choices of side, telescoping, adder and placement arithmetic and selected local tests. I replayed these and the new proofs in Lean 4.19.0 at trust zero with fatal warnings. The printed axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`. The circuit interpretation, the graph realization, application of these lemmas to the prefixes, and the threshold wiring remain hand proofs. There is no end-to-end formalization.

The parent Python probes reproduced 49,140 local comparisons, 1,555,848 shifts, 46,848 transfer inequalities, 32,764 count trees and 14,040 size cases. Run the following from the checkout root with the sibling Mathlib project built at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The [Lean runner](check-lean.sh) checks that revision and the three relevant parent Lean hashes.

```sh
set -eu
tickets=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets
rev=c01083864c2ef47f01b1296ad5b4d947a06001d7
dir="$PWD/$tickets/sim-check-recounts"
tmp=$(mktemp -d)
trap 'rm -f "$tmp/order.py" "$tmp/transfer.py" "$tmp/placement.py" && rmdir "$tmp"' EXIT
for file in order transfer placement
do
    git show "$rev:$tickets/sim-band-interior/$file.py" > "$tmp/$file.py"
    python3 -B "$tmp/$file.py"
done
python3 -B "$dir/stress.py"
sh "$dir/check-lean.sh" ../math
project=$(cd ../math && pwd)
LEAN_PATH=$(printf '%s:' "$project"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH
for file in Markers Averaging
do
    (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$dir/$file.lean")
done
```

## Attribution and remaining decision

I checked the [older comparison on the opposed cylinder](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/cylinder.md#fixed-inputs-and-cuts) and the [previous one-padding extraction](https://github.com/amcnamara/research-complexity/blob/ee229cfda766d6b5f10630000506730fa223fc6d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md#a-single-fixed-padding-and-exact-extraction) at the exact cited revisions. The latter has one list on a weight window. In the finite argument here each weight gets its own list. The common global rank controls movements even when those lists differ.

[Kardeş v1, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) supplies the branch layout and active input budget. [Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) uses alternating pairs for disjoint OR copies, with increasing transitions. [Fathi, Lemma 7, pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) uses transcript positions for frozen comparisons. [Lemma 12, Theorem 13 and the separation argument on p. 12](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12) give coupled comparisons, listed transcripts and minimax separation. I used the indexed primary text for Fathi because the live PDF was unavailable. The [Freund–Schapire boosting analysis, Theorem 6](https://www.schapire.net/papers/FreundSc95.pdf#page=14) is related to the multiplicative update. The finite rounding proof above derives its own constants for ternary pair gaps.

After freezing, I searched the program index, history and public matches for recounts, ignored coordinates, transcript cuts and inversion complexity. I checked titles, references and citations including the arXiv and DOI records for Kardeş and Sheshadri and both Zenodo identifiers for Fathi. Coverage was partial, including S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and Crossref to arXiv through July 2026. Some local results and vectors were stale. The S2AG match on Sheshadri had an unrelated title, so I excluded those neighbors and checked the v2 paper directly. Several identifiers lacked S2AG matches. Priority is open.

**Decision for `partition`.** Accept the finite transfer with its common source, order, cylinder and positive surplus. No premise failed in this implication. A separate source argument would have to establish the required joint bounds on the recounts and one label's drift for a single exact circuit. This check supplies no such source.
