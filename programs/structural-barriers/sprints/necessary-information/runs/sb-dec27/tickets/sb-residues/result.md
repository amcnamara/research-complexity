# Does a common report cost extra bits on infinitely many alphabet sizes?

**MINIMALITY · [decoder](../../../../../../OBLIGATIONS.md) · candidate.** No persistent penalty is possible through **four supplier bits**. For every fixed triple, both eventual prices reduce to finite optimizations over optimal continuous covers and bounded lists of columns. The unrestricted yes-or-no question across all larger budgets remains open. A separate one-bit gap survives arbitrary changes of multiplicities under finitely many routing restrictions. Removing those restrictions defeats that example.

## Exact scope and findings

A supplier sees a word of $t$ indices from an alphabet of size $h$ and sends a label from at most $M=2^p$ choices before learning which coordinate is queried. The observer alone gets that label, plus the coordinate and an unrestricted table of $h$ words of $b$ bits each. A single reader sees a fixed-length report, the coordinate, the actual index there and the bit number. Public deterministic maps must be exact on every legal query. Use $t,h,b\ge1$ and $p\ge0$ integral. The individual price is $bK$ for minimum maximum side size $K$ of a box cover. The common price $Q$ minimizes the ceiling of the binary logarithm of the largest common array size over coordinates. Both minima allow all supplier partitions.

| Finding | Implication |
|---|---|
| [Eight labels in four coordinates](eight.md) | $Q=bK=b\lceil 2h/3\rceil$ at every size. With the [parent regimes](../sb-array/result.md#what-the-reader-gets) this gives equality at every $h$ for $p\le3$. |
| [Optimal faces](faces.md#the-finite-comparison) | For $h\ge T$, with explicit $T=M^{O(M)}$ when $M\ge2$, formula (4) gives both optima. The onset is uniform in $t,b$. This is a structural bound, much too large for enumeration at ordinary budgets. |
| [Four supplier bits](four.md) | $Q=bK$ for all $h\ge T$. Two exact normalized projection widths are $3/4$ at $(t,M)=(4,7)$ and $9/11$ at $(6,10)$. Seven and ten are label counts used in the proof. |
| [A change on two indices](faces.md#why-a-single-optimal-vertex-can-mislead) | For $t=p=4,b=1$ and every even $h\ge6$, a width-optimal partition can cost $K+1$ bits. A switch preserves all the exceptional pairs and achieves $K$. |
| [Restricted routing](restriction.md) | For each $b$ a bounded number of restrictions on second indices forces $Q_T=bK_T+1$ on a progression. At $b=1,p=5$ this holds for $h=19d+7$, $d\ge26$. The unrestricted two-coordinate minimum has no such gap. |

## Exactly what is left to force

The [parent](../sb-array/result.md) at `853ec9cb59cd920eed4b55772bd551c810bd13a5` gave eventual periodicity and equality on a progression. Its [bounded varying-column theorem](../sb-array/local.md) locates obstructions in an arbitrary fixed array. Here one first takes an optimal profile of allowed symbol types. A type records the labels using that index. Profiles are allowed if any choice of one type per coordinate has a common label. In each binding coordinate, use the entire face minimizing maximum normalized load $\lambda$. Group the labels that have load $\lambda$ everywhere on that face and agree on every type that can occur with positive mass there.

Fix a residue modulo the common period bound in [equation (2) and the theorem](faces.md#the-finite-comparison). Write $\delta=K-\lambda h$ from the width half of (4). In each optimal profile use the following test at each binding coordinate $F$.

1. Retain **every** base list $B$ of length $r\le R$ allowed by (3), in the required residue modulo $g_F$, with maximum tight-label load at most $\lambda r+\delta$. This is an integer allowance because $g_F$ divides $h-r$. A profile with no such list at some binding coordinate is excluded by width alone.
2. For each remaining list compare the array size on the base columns of each tight group $C$ with $2^{b(\lambda r+\delta)}$. This allows the slack of the entire optimized cover. Array sizes count rows before taking bit ceilings. Separate groups can reuse report numbers by the [lifting proof](faces.md#lifting-the-separate-arrays).
3. A strict gap persists on this residue **if and only if**, in every profile surviving step 1, some binding coordinate has an offending group for every retained list. The offending group may depend on the list. Equivalently one profile having a passing list at each binding coordinate proves equality there. This includes profiles and lists that tie for the individual price.

For an offending group put $q=2^b$. The [antichain test](traces.md) requires at least $2q+2$ labels and $q+2$ incomparable traces of nonscalable types on those labels, each trace containing and excluding more than $q$ labels. The [slice tests](four.md#two-ways-to-make-the-residual-price-exact) require at least $t$ labels outside that group. Consequently a gap requires $p\ge5$ and $t+2q+2\le2^p$. If $K=\lambda h$ at a sufficiently large size, all occurring types of a minimizing layout are scalable on its binding coordinates. In step 1 the list left by deleting whole blocks then has identical sides within each tight group and must pass.

A further exclusion works for any integer $a\ge1$ with $a^t\le M\lt 1+a+\cdots+a^t$. Balanced product blocks yield $Q=b\lceil h/a\rceil$ using index offsets. A smaller width would make the iterated projection bound grow by at least $L_{i+1}\ge aL_i+1$ from $L_0=1$, exceeding $M$. Thus $p=5,t=3$ is already excluded by $a=3$. At $p=5,t=4$, $\lambda\le1/2$ by balanced halves. Equality in this last inequality also settles all sizes. Below $1/2$, (6) of [the slice argument](four.md#two-ways-to-make-the-residual-price-exact) gives outside counts at least $2,5,11,23$, so groups have size at most nine and $b\ge2$ is excluded. The first parameters still to test in increasing budget and dimension are therefore $p=5,t=4,b=1$.

**Decision.** Retire the search for persistent penalties at $p\le4$. For larger budgets the missing implication is whether admissibility and global width optimality always leave one profile passing step 3. Changing multiplicities in a single prescribed family cannot establish it. A negative result would have to exclude all such profiles on one residue. The restricted example identifies an actual barrier to the single-family argument. No conclusion about unrestricted computation follows.

## Evidence and checks

| Evidence | First delivery |
|---|---|
| [Eight-label proof](eight.md), [Lean](Eight.lean), [Python](eight.py) | `c587544a94851acc3c49a011aca6b7cdf7253584` |
| [Routing proof](restriction.md), [Lean](Remainder.lean), [Python](restriction.py) | `322bb08c0bfeb672b3b69097b8c65714b8345a64` |
| [Finite comparison](faces.md), [Lean](Base.lean), [Python](switch.py) | `6e2faeb85e587a5af291bc2d5fa237215e135fb8` |
| [Four-bit proof](four.md), [Lean](Slice.lean), [Python](slices.py) | `0de21ac1609fa962ba2e405e5415358da079ff00` |
| [Trace proof](traces.md), [Python](traces.py) | `2c27fc50f0c1c8304c46b3fb50043826653210e1` |

[Prior overlap and version audit](prior.md). These are hand proofs awaiting independent review. Lean verifies selected steps listed on each proof page. In particular the choice of optimal face, simultaneous lift and full matching reductions remain outside the formal coverage. Priority remains unresolved. Run from this directory with the repository's Lean 4.19.0 and built mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
for src in *.py; do python3 -B "$src" || exit 1; done
ticket="$PWD"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for src in "$ticket"/*.lean; do
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$src" || exit 1
done
```
