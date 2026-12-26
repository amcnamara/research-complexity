# How many different accepting subwords must a guarded K3 cover retain?

**BAND · sim-band-separator · [family](../../../../../../OBLIGATIONS.md)**. Assume a single eventual ordinary size bound $`n^A`$ on the [fixed K3 family](../../../../../../../negation-bounds.md). The following obstruction is independent of that assumption. For a growing endpoint gap, even **polynomially many choices per upper input** fail if each choice must localize a witness to a subcube with at most $`n^{1-\delta}`$ free coordinates for some fixed $`\delta\gt0`$. The hard inputs already occur at one active weight. The bound concerns witness representations. General positive circuits can share many more witnesses.

## What a cover buys

Use the [endpoint test (5)](https://github.com/amcnamara/research-complexity/blob/cbf6506143530cb9c7d5157969d540ef378ec9d1/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-profile/layers.md#one-circuit-for-both-endpoint-tests). Write $`F(x,z)=f(x)`$, with $r$ active and $`p=n-r`$ ignored coordinates. Fix $`r\le u\le v\le p`$ and $`\Delta=v-u`$. Use the **same** ordered ignored coordinates everywhere. Put

```math
z_t=1^t0^{p-t},\qquad L(x)=(x,z_{u-|x|}),\qquad U(x)=(x,z_{v-|x|}).
```

A positive circuit uses binary AND, OR, free constants and wires, with arbitrary fan-out. Consider $`q\ge1`$ guarded pieces $`D_i=G_i\land B_i`$. All wires of the guards and answers come from one positive DAG of size $S$, counting each gate once. The OR of the pieces costs at most $`S+2q-1`$. Inputs include the actual ignored bits. No weight, active label or piece index is supplied. To realize the chain from an unordered ignored word of weight $t$, route $`[t\ge j]`$ to wire $j$ for all pieces. One shared bank costs at most $`p(p-1)`$ by updating all prefix thresholds with each incoming bit.

Exactly two requirements suffice.

* For every $x$ with $`f(x)=1`$, **some** $`D_i(L(x))=1`$.
* For every $x$ with $`f(x)=0`$, **all** $`D_i(U(x))=0`$.

Requiring one piece to work across each entire layer switches the first two quantifiers on that layer. For $`x_1\lor x_2`$, the two literal pieces succeed together and neither covers active weight one. Testing each piece on its claimed low cases also misses leakage. With $`r=u=2,\ p=v=3`$, the answer $`x_1\lor(x_2\land z_2^{\rm bit})`$, using the second ignored input, agrees with $`x_1`$ on **every** low input, yet accepts $`U(01)`$. With both requirements and no further restrictions, the OR is itself a separator. Conversely a separator is one piece with constant guard. Splitting alone changes no polynomial existence question.

## A representation condition on the pieces

Fix an active word $Y$. The lower inputs under $`U(Y)`$ have $`x\subseteq Y`$ and $`|Y|-|x|\le\Delta`$, identifying sets with their bit vectors. For each piece allow a list of boxes, chosen afresh for this $Y$. A box fixes all but at most $b$ of the $r$ coordinates to specified bits. Require that each lower yes served by the piece has **some** $`y\subseteq x`$ with $`f(y)=1`$ in one of its boxes. One can assign a low yes to just one firing piece. The choice may even depend on $Y$. Boxes can include false words. No cost or computability assumption is needed for this necessary-condition test.

There are two applications.

* For any firing piece take a proof of one, following both inputs at AND and one true input at OR, including its guard. Let $y$ be the active inputs used. The piece still fires at $`(y,z_{u-|x|})\le U(y)`$. Soundness forces $`f(y)=1`$. Thus a bound on the boxes needed for even one chosen proof per served input suffices.
* A decoder may instead justify its answer by an arbitrary accepting subword queried at that input. Positive signals allowing zero and one for each bit propagate to the common upper input. If at most $b$ positions allow **both** there, all subwords supported below are in a single box. Several independent queries can supply several boxes. This includes arbitrary target-dependent preprocessing. The cap here applies also at **yes** upper inputs.

## A family of incompatible witnesses inside K3

Use [Kardeş v1, Theorem 3.2, (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at $`\varepsilon=1`$ and all sufficiently large lengths with the prescribed seeds. Set $`w=\lfloor\sqrt{n/8}\rfloor`$, $`k=\lceil w/2\rceil`$. The root has two increasing recursive inputs with opposite endpoint values on all-zero and all-one words, and a HALF-CLIQUE input on $`\binom w2`$ edges. Set the former two blocks high and low respectively. Majority leaves exactly the graph test. Furthermore any accepting **subword** of such a word must still pass the graph test, since the low block stays low. The designated $`r\le3\binom w2\le3n/16`$ ensures ample ignored bits.

Choose integers

```math
1\le d\le\Delta,\qquad a=\lfloor w/8\rfloor,\qquad M=\lfloor w/(16d)\rfloor\ge2.
```

Take $a$ anchors, $d$ groups and a filler clique of size $`k-a-dM`$. The anchors form a clique. Join these components completely to one another. Each group has a clique of $M$ candidates and an independent set of $M$ selectors. Selector $j$ is adjacent to every candidate in its group except $j$. Isolate unused vertices. The total before isolates is $`k+dM\le w`$. Each group contributes at most $M$ vertices. A clique of size $k$ must attain every component bound, in particular using **all** anchors.

Call the resulting active word $Y$. In every group independently delete one edge from a candidate to an anchor. The pattern $`\sigma`$ of $d$ deletions specifies $`X_\sigma`$, giving $`(aM)^d`$ patterns. Each is positive. In each group omit the damaged candidate $j$ and use selector $j$. Conversely that candidate cannot be used, so every other candidate must occur. Consequently **every** accepting subword of $`X_\sigma`$ has the deleted edge low and **all** anchor edges of every other candidate in that group high. All patterns have weight $`|Y|-d`$ and

```math
L(X_\sigma)\le W=(Y,z_{u-|Y|+d})\le U(Y). \qquad (1)
```

## Counting with input-dependent choice

In one box let $`b_i`$ count its free candidate-to-anchor edges in group $i$. Consider only patterns served with an accepting subword inside this box. If all deletions in group $i$ affect one candidate, at most $a$ choices occur there. Otherwise **each** deletion seen there must be free. Its edge is low in one witness and high in a witness omitting a different candidate. No independence of the choices across groups is assumed. Projection onto the $d$ groups bounds the number served by

```math
\prod_{i=1}^d \min\{aM,\max\{a,b_i\}\}
\ \le\ \prod_{i=1}^d(a+b_i)
\ \le\ (a+b/d)^d, \qquad \sum_i b_i\le b. \qquad (2)
```

The final step is arithmetic–geometric mean. Thus at this one $Y$ the total list length $J$ across pieces satisfies

```math
J\ \ge\ \left(\frac{aM}{a+b/d}\right)^d,\qquad
b\ \ge\ ad\left(M J^{-1/d}-1\right). \qquad (3)
```

For one box covering this whole layer of patterns, every one of the $adM$ edges must be free. Allowing individual pattern choices at $`b=0`$ still needs $`M^d`$ boxes, and this is exact on these patterns. For each vector of omitted candidates use one fixed witnessing clique, retaining the high recursive block. The anchor choices no longer matter.

In fact the product bound in (2) is attainable as a **one-box maximum on the patterns** for given per-group budgets. In groups with budget at most $a$, fix the omitted candidate and allow any damaged anchor. Set its whole column low in the witness. In a group with greater budget, take any allowed set of up to that many deletion locations and leave just those edges free. Keep the undeleted edges high there. All other graph bits can stay as in $Y$. Every combination has a witness inside that box. Merely bounding pairwise Hamming distance between witnesses would fail. The words $`X_\sigma`$ themselves are at distance at most $2d$ from each other.

For $`J\le n^C`$ and $`b\le n^{1-\delta}`$ with fixed $`\delta\gt0`$, take a **constant** $`d\gt C/\min(\delta,1/2)`$. Eventually (1) applies for any diverging gap. The base in (3) is $`\Omega_d(n^{\min(\delta,1/2)})`$, a contradiction. Even at a fixed gap this gives a degree tradeoff. If $`\Delta=\Omega(\log n)`$, taking $`d=\Theta(\log n)`$ within the gap forces $`b=\Omega(n)`$ for polynomial lists.

This is a restriction on localization. On the graph slice with just these anchor edges variable, a positive circuit checks that in each group all but at most one candidate have a full column. Use AND on each column, a threshold per group, then AND across groups. The cost is $`O(d(aM+M^2))`$. So the test itself admits extensive sharing even when the number of boxes is large.

## Comparison and checks

The [earlier bucket argument, “What it covers”](https://github.com/amcnamara/research-complexity/blob/e99e9cfb103ae7bdc226f46c5208bbb336fe4fe0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/buckets.md#what-it-covers) already uses a common upper input to rule out direct exact class covers for a threshold. Here the target is the specified K3, exact decoding of $x$ is unnecessary, and a piece may have lists with ambiguous coordinates. The argument places no bound on arbitrary DAG reuse. It leaves open a sound positive repair and the weaker requirement of consistency only on upper **no** inputs.

[Packing.lean](Packing.lean) checks the prefix inference for a serving support, the single-group alternative given the two forced edge values, and the product and union counts given lists covering distinct patterns. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice`, `Quot.sound`. The graph argument, passage from boxes to the lists, real inequality and asymptotics are by hand. [packing.py](packing.py) checks every deletion pattern and every pair for $`(a,M,d)=(2,2,2),(1,3,2),(3,3,2)`$. Across the first two instances it tests all 66,046 nonempty pattern families. At budgets zero through eight the first instance has exact maxima $`4,4,4,6,8,8,9,12,16`$. It also checks both small guard examples. These checks cover finite instances only.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-separator
python3 -B "$dir/packing.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Packing.lean")
node graph/github_math.cjs "$dir/packing.md"
```
