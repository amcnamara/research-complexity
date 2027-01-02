# Different observations for each proposed summary

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [capacity](separate.md) · [checks](separate.py) · [weighted counting lemma](Separate.lean)

The [earlier unread-bit argument](../cc-rational-overlap/unread.md) at `32485f8bccfcb22de24d4b112e989ebc8cfa6e1d` fixes one transcript for the whole selector. Here the selectors for different positions may collectively inspect every input bit. Even the missing digit levels can differ. The restriction is on what **one position** can inspect to select its map. The proof uses different reversible trades for different positions, on one distribution of genuine inputs.

## Claim and observation budget

Use the [registered signed grid](../../../../MODEL.md), with $s$ slots, $3s$ labels, $d$ edges, $w$ bits per unsigned field and $N=2dw$. Write
```math
        m=\lfloor s^{1/11}\rfloor,\qquad
        n=m+h+2,\qquad l=\lfloor s/(2n)\rfloor,\qquad
        B=\lfloor\log_2 m\rfloor .
```
Take $`0\le h\le m`$. Fix any band of levels $`b,\dots,b+B`$ with $`b\ge0`$ and $`b+B\le w-4s^6`$, counting from the units bit at zero. Choose in advance at most $`2^m`$ subsets of the $N$ **input** bit positions. Each subset omits at least $d/m$ positions on some one side at some one level of the band. A side is either the first or the second unsigned field at every edge. No common omitted bit is required. The locations, side and level can all differ.

Each of $L$ positions chooses one map of **cuts** into at most $K$ states by the following observations.

1. It may use signs with ties from a fixed common library of at most $`2^{l/32}`$ real polynomials of degree at most $`\lfloor l/16\rfloor`$ in the $2d$ unsigned field values.
2. It may also inspect raw input bits adaptively. On each input the positions inspected to choose this map must be contained in one of the specified subsets. Count all raw reads on which the choice depends, including shared computations. No such joint restriction is imposed across positions.

Processing is unrestricted. Once the maps are offered, all remaining choices and payments can use the full input as in [the capacity statement](separate.md#what-one-map-can-supply). This includes deciding which positions to use. A further $a$ bits of unrestricted advice at each position can be accommodated by replacing $L$ by $`2^aL`$, when the observation budget holds for the expanded list. The maps have arbitrary internal structure and may even be identical on some inputs.

Require either of the following on the designated cuts of all the genuine examples constructed below. For a universal decomposition it would suffice to check that it has these properties on the examples.

| Required payment | Necessary inequality for all large $s$ |
|---|---|
| Guarded quadratic with one specified positive reading per ternary choice | $`L D\ge c\,3^m`$ |
| Arbitrary nonlinear, positive coverage of every disjoint pair in the positive-literal family | $`L D'\ge c\,3^m`$ |

Here $D,D'$ are the two capacities in [separate.md](separate.md) and $`c\gt0`$ is an absolute constant. In either case this requires exponentially many positions in $m$ for polylogarithmic $`h,t,\log K`$ and $a=o(m)$, beyond quasipolynomial in $N$. The conclusion is for selecting the states used in a proof of nonnegative payments. It gives no lower bound on unrestricted lifts.

## One layout with many representatives for every term

Use $l$ markers, $l$ opposite pairs for each of the $n$ variables and the remaining labels as fillers, of which there are at least $s+2$. The cuts select all markers, the true literal in every pair and no fillers. Use the repeated-copy construction in [the dense comparison proof](../cc-rational-overlap/blind.md#extra-access-to-almost-all-bit-levels) at `f6a20d21ab213853f5d30e6d08e5a158de8574c4`. We use the following author lemma from that proof.

* Choose a random permutation of physical positions and independent fair reversals of the opposite pairs. With probability tending to one there exists an integral center with unchanged comparison signs throughout the box of radius $`J=H2^{-2s^6}`$ in each field, where $`H=2^{w-6s}`$. The box is inside the allowed width. The decoded center consists of weight at least $H$ on **every** mask tight at all designated cuts, where tight means one or two hits. It has no other masks.

This uses the enlarged scale there before rounding the extra coefficients. The probability claim follows from its simultaneous contraction estimate over the signs conditional on the permutation. The fixed microscopic basis and the tight basis work with $l$ markers by [the span calculation](../cc-marginal-coupling/faces.md#all-completions) at `dcfbbe83a916dd0e71924ed84f5ec98a252b0b6c`. With an empty comparison library one may directly use $H$ times all tight columns and $H$ cancellations on every edge.

For each allowed subset fix one witness side and level $b+i$ and the graph of omitted edges there. Fix $`\Omega(s/m)`$ vertex-disjoint ordered four-cycles in this graph, using at most $l/2$ vertices in total. Indeed a graph on $3s$ vertices without a four-cycle has $`O(s^{3/2})`$ edges by counting pairs of neighbors. Deleting a cycle removes $O(s)$ edges. Since $`d/m\gg s^{3/2}`$, the greedy count suffices.

In cycle order prescribe last two vertices as fillers. The first two are respectively two markers, a marker and a specified literal, or specified literals of distinct variables in increasing variable order. These prescriptions form disjoint groups of cycles within the graph. If $u,v,f,t$ are the vertices in order then
```math
                E=[uv]-[vf]+[ft]-[tu]
```
has zero row sums and reads the product of the first two cut indicators in mask mass units. It gives the constant, single literal or literal product as prescribed. Each group has size at least $`\gamma m^8`$ for an absolute $`\gamma\gt0`$ simultaneously in all graphs, for some layout with the comparison property. In fact conditional on the reversals the permutation is still uniform. For a specified group, at each cycle exposure at least half of every prescribed nonfiller class and a constant fraction of fillers remain. Thus the conditional probability of the prescription is at least $`c_1/m^2`$. The number of successes dominates a binomial with that probability by successive coupling. Its mean is $`\Omega(s/m^3)=\Omega(m^8)`$. A lower tail bound and union over $`O(n^2)2^m`$ prescriptions prove the assertion. Here and below one can use the elementary binomial bound $`2\exp(-\eta^2\mu/3)`$ outside relative error $`\eta\in(0,1)`$ about mean $`\mu`$. It follows by applying Markov to the exponential with parameter $`\log(1\pm\eta)`$ and using $`1+x\le e^x`$.

## Labelled source and target sets

For each choice $v$ as in [the capacity proof](separate.md), realize $`g(j_v)`$ by one constant trade, a negative trade per active literal and a positive trade per pair of active literals. This uses $`g(j)=1-j+\binom j2`$. Let $`C_v`$ be such a sum of trades on fixed edge-disjoint cycles, written into first fields. Choose them using arbitrary disjoint physical vertices of the prescribed types, which are available since $`l\gg n^2`$. It has entries bounded by one. Its placement need have no relation to the omitted edges.

Let $`\mathcal U_R`$ consist of all integral perturbations of the **two** fields of maximum norm at most $R$, whose decoded row sums and designated loss polynomial are zero. Choose a polynomially bounded $R$ with
```math
                  |\mathcal U_{R+2m}|\le2|\mathcal U_R|.
```
Otherwise after $`s^4`$ increments of $2m$ starting at zero, growth exceeds $`2^{s^4}`$, whereas the containing cube has only $`(4ms^4+1)^{2d}`$ points.

Let $P$ range over integer arrays with an independent common cancellation at each edge in $`\{0,\ldots,2^{B+1}-1\}`$, added to both fields there. Write $`Y_*`$ for the field center. The source for choice $v$ has labelled points
```math
            Y_*+2^b(U+P+2^B C_v),\qquad U\in\mathcal U_R .
```
The common target uses $`Y_*+2^b(U'+P)`$ with $`U'\in\mathcal U_{R+2m}`$. Count pairs of labels $(U,P)$ or $(U',P)$ even when two names coincide. The target has at most twice as many labels as one source. All names are within $`2^{w-4s^6}\mathrm{poly}(s)\lt J`$ per field of the center, so comparisons agree. All have its mass and singleton profile. The designated means are strictly between one and two, since tight masks of both hit counts occur at each assignment. In particular all those cuts are reduced in [the paid test](payment.md#what-is-selected).

Every source is genuine. Put weight $`2^{b+B}`$ on a mask with one copy of each active literal, completed by fillers. This gives exactly the required change in designated readings. The remaining decoded perturbation is in the tight span, of maximum norm at most $`2^{w-4s^6}\mathrm{poly}(s)`$. By the cited span calculation, correction coefficients on a tight basis have magnitude at most $d!$ times this bound, less than $H$. The reserve pays them all. The target argument omits the extra mask. These constructions are nonuniform existence proofs and charge no computational premise to the selectors.
## Switches invisible to one position at a time

Put $`\eta=m^{-3}`$. For a fixed source label, an allowed subset and a prescribed cycle, either signed change $`\pm2^{b+i}E`$ can be made by flipping four bits on its specified side **if** those bits have the four required values. On the second side the required changes reverse. For fixed $U,v$ and uniform $P$, the four bits are independent fair bits since adding the random padding is uniform modulo $`2^{B+1}`$ in units of $`2^b`$. This holds despite any carries from the fixed offsets. The success probability for a given direction is $1/16$. Cycles of the same graph are disjoint.

Keep source labels for which in **every** group of every allowed graph, in both directions, the number of successful cycles lies in $`(1\pm\eta)M`$ where $M$ denotes that group's size divided by 16. Each failure probability is at most $`2\exp(-\Omega(m^2))`$, sufficient after the union bound. In particular at least half the labels remain for each $v$.

Fix one position and one retained source label. Run the selector of the position and take the first allowed subset containing its raw read path, with the ordering fixed in advance. Use this subset's graph and level $b+i$. For every term of $`C_v`$ choose uniformly a set of
```math
                              q=2^{B-i}\le m
```
successful cycles in its group with direction **subtracting** that term. Choose independently across groups. Make these flips. Within a graph all cycles used are disjoint, so every change is simultaneous and the net change has zero row sums and designated reading $`-2^{b+B}g(j_v)`$. Write the signed field changes as $`2^b Z`$. Then
```math
                    U'=U+2^B C_v+Z
```
is in $`\mathcal U_{R+2m}`$, since $`\|Z\|_\infty\le 2^i`$. Keep $P$ as a label. This gives a target with unchanged comparison signs and every raw bit queried by the position unchanged. Induction on the adaptive queries gives exactly the same path, hence the same first containing subset, level, graph and offered map.

Consider the mass received by any one target label, sending unit mass from each retained source label for this $v$ and position. If it receives anything, its graph is fixed by its own path. In each group used, the number of available reverse cycles at the target is at most $`(1+\eta)M+q`$ since at most $q$ of the cycles changed in that group. A choice of reverse cycle sets determines the entire source label by subtraction, with $P$ unchanged. Every incoming weight has denominator the product of the forward binomial counts on the source. The ratio of the reverse count to the minimum forward count for a group is at most
```math
              \left(\frac{(1+\eta)M+q}{(1-\eta)M-q}\right)^q
                         \le \exp(8q\eta)
```
by the falling products, since $`M=\Omega(m^8)`$ and $`q\le m`$. There are $`O(m^2)`$ groups used. Thus every target receives at most an absolute constant $C$. This argument works separately for every position. No switch needs to preserve a second position's observations.

## Summing the payments

For a particular map $f$ on the layout, give it weight $`w_v(f)`$ equal to one if it can serve the specified positive path for $v$, zero otherwise. Allow all choices after the map is offered, so this function depends only on $f,v$ for the fixed layout. For the nonlinear alternative use just the positive-literal family and let $`w_v(f)`$ count the disjoint words the map could serve, even with separate choices for every word. The [capacity bounds](separate.md) give $`\sum_v w_v(f)\le D`$ or $D'$ respectively. A position can serve all the uses allowed by its weight at no extra cost for this argument.

For each $v$ and each position sum its weights on retained source labels. By the switches this sum is at most $C$ times its weight sum on **all** target labels. This follows by sending the weight with the mass, since the position has the same map at both ends. Sum these inequalities over positions and choices. If $T$ denotes the number of labels in one untrimmed source, coverage requires weight at least $`(T/2)3^m`$ on the left in either model. In the second case this counts all disjoint pairs. On the right the common target of size at most $2T$ costs at most $2T C L$ times the corresponding capacity. This proves the claim with $c=1/(4C)$.

The comparison can also be used with a different per-map capacity on the same family, provided serving a required test is necessary at **every** genuine name in the source. The restrictions on individual observation sets are essential here. A supplied layout and unrestricted field access reveal all coefficients of the designated profile by evaluating the constant, singleton and pair differences, including each signed coefficient of interest by pairing with a control. They allow the required count to be selected directly on this family. The argument leaves open wider separations of missing levels, unbounded families of adaptive paths without the specified containing sets, and proofs that can discharge the strict tests without paying for the designated readings.
## Verification boundary

[separate.py](separate.py) checks 6,561 character entries and 3,240 orthogonal pairs exactly modulo three, and all 65,536 column families for the four-variable rectangle bound. It exercises 2,736 bit flips and their inverses on the trade offsets with disjoint observation omissions, adjacent levels and opposite field sides. It aggregates all $`16^{64}`$ padding patterns of one group by counts, checking mass conservation and maximal reverse load for one, two and three simultaneous switches. These are reduced checks, with groups supplied and no claim that a small random layout meets the asymptotic bounds.

[Separate.lean](Separate.lean) verifies the coefficient identity, separation of the count readings, combination of the two answers, weighted source-to-target inequality and scale identity. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The dimension arguments, layout existence, box, observation comparison and overall application are manual. The comparison-box and span dependencies are cited author results. Independent review and priority remain open.
