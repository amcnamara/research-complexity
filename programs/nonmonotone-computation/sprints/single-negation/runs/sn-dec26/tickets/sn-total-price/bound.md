# Charging each list once

**RANDOM · saving · candidate.** This improves [the simultaneous bound (6)](https://github.com/amcnamara/research-complexity/blob/48d53f07b999a61fd8c664b6237402c3bf741ce0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box/proof.md#statement) for arbitrarily many prescribed lists. It also applies to sets of labelled inputs with a positive separator. The count of lists now enters only through a coefficient on the cost of a common product. The proof buys no separator on a product violating even one of the prescribed comparisons.

## Model and estimate

Let $h$ be a nonconstant increasing bit on $m$ raw inputs, $Y$ its minimal winners and $Z$ its maximal losers. Use nonuniform circuits with one exact output. Binary AND, binary OR and unary NOT cost one gate each, including input negations. Inputs, constants, wires, depth and fan-out are free. A positive circuit uses no NOTs. Write $`M=S_0(h)`$ and $`s=S_1(h)`$ for the minimum gate counts with zero and at most one NOT. Set $`a=s+1`$ and $`d=m+1`$.

Take $`t\ge1`$ prescribed lists of positive tests with weights $`w_{ij}\ge0`$. For every $`y\in Y`$, $`z\in Z`$ and every list require

```math
\begin{aligned}
f_i(x)&=\sum_j w_{ij}P_{ij}(x),\qquad g_i(y,z)=f_i(y)-f_i(z)\ge1,\\[0pt]
B_i(y,z)&=\sum_j w_{ij}(1-P_{ij}(y))P_{ij}(z),\qquad
T_i=\sum_j w_{ij}(a+S_0(P_{ij})).
\end{aligned}
```

Fix $`b\ge1`$. The exception graph has a cross edge if $`B_i\le b g_i`$ for at least one $i$. A product with no edges is eligible. Its price is the minimum positive gate count for accepting its winners and rejecting its losers, with complete freedom on other inputs subject to positivity. Let $R$ be the maximum price of a nonempty eligible product, zero if none exists. Put $`T=(1+b)\sum_i T_i`$.

For each $i$ orient its exceptions from smaller to larger $`|f_i(x)-\theta_i|`$ with $`\theta_i=(\min_Y f_i+\max_Z f_i)/2`$, breaking ties arbitrarily. Write $`N_i(p)`$ for the outgoing neighbors of $p$ in that list. A pair may have several witnesses, even in both directions. Choose nonnegative numbers $`u_{pi}`$ with

```math
\sum_i u_{pi}\le \rho,\qquad
\sum_{i:\,z\in N_i(y)}u_{yi}+
\sum_{i:\,y\in N_i(z)}u_{zi}\ge1
\quad\text{on every edge}.
\qquad (1)
```

Here the first inequality is for every vertex and we take $`1\le\rho\le t`$. All ones work with $`\rho=t`$. These numbers are for charging the edges, with no change to a list, score or strict comparison.

**Bound.** With absolute constants,

```math
M\le O\left(d^4 T+d^{11}\rho(R+1)\right)
\le O(d^{11})(T+tR).
\qquad (2)
```

Indeed $`\rho\le t\le T`$ by the unit gaps. The same proof works on arbitrary nonempty prescribed sets $`Y,Z`$ with $M$ their minimum positive separator size and any common $`a\ge1`$. The assumptions ensure $`y\not\le z`$ on each cross pair. On the complete extremal sets a positive separator computes the total bit by monotonicity.

## Separating with bounded degree on just one side

Here is the new combination step, valid for any bipartite graph on such labelled words. If every loser has at most $`D\ge1`$ neighbors, a positive separator costs

```math
O\left(Dd^4(R+1)\right).
\qquad (3)
```

We may use an integral $`D\le2^m`$ by rounding up and capping. All choices of sets below are made in the circuit description.

For a set $A$ of winners, buy a positive output $`Q_A`$ on the product of $A$ and the losers having **no neighbor** in $A$. Each costs at most $R$. With an empty first side use zero, and with just the second empty use one. Write $`A_j=\{y\in A:y_j=0\}`$. Form

```math
F_A(x)=Q_A(x)\land\bigwedge_{j=1}^{m}\big(x_j\lor Q_{A_j}(x)\big).
\qquad (4)
```

It accepts all of $A$. At a loser $z$ with no neighbor in $A$, the first factor vanishes. With just one neighbor $y$ there, some $j$ has $`y_j=1`$ and $`z_j=0`$. Then $`A_j`$ excludes that neighbor, so $`Q_{A_j}(z)=0`$. This costs at most $`dR+2m`$ gates. No promise on a query's output elsewhere has been used.

Partition all winners into $D$ bins so that each loser has at most $`8d`$ neighbors per bin. Independent uniform bin choices work with positive probability. For a fixed loser and bin the probability of at least $`8d`$ hits is at most $`\binom{D}{8d}D^{-8d}\le1/(8d)!`$, and there are at most $`2^{2m}`$ events.

Inside each bin take $`2d`$ colorings with $`4(8d)^2`$ colors so that for each loser at least one coloring is injective on its neighbors in the bin. A random coloring has collision probability at most $`1/8`$ for those neighbors. Independent repetitions and the same union bound over loser-bin pairs suffice. For one coloring OR (4) over its color classes. This accepts the bin and rejects every loser for which the coloring is injective. **AND** these outputs over the colorings, then **OR** over bins. This proves (3) including all joins. The successful coloring may depend on the loser and the bin. The circuit never computes which coloring succeeded.

## Charging the degree

We can assume $`T\lt 2^m`$. Otherwise the direct upper bound $`2(2^m-1)`$ suffices by recursively ORing the low cofactor with the selected variable AND the high cofactor, using a monotone completion for a promise.

Use two inputs from [the earlier proof](https://github.com/amcnamara/research-complexity/blob/48d53f07b999a61fd8c664b6237402c3bf741ce0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box/proof.md#two-existing-ingredients) at `48d53f0`.

1. For integers $`1\le k\le 2^{m+1}`$, if $`M\gt c_0 d(k+d)`$ there is a set $S$ of at most $`c_1 d k`$ labelled points that no positive circuit of size $k$ or less gets right. This is (8) there, the [Lipton–Young anti-checker argument](https://arxiv.org/pdf/cs/0205035#page=4) with positive majority and gate counting.
2. The [shared circuit lemma](https://github.com/amcnamara/research-complexity/blob/48d53f07b999a61fd8c664b6237402c3bf741ce0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box/neighbors.md#setup) prepares positive wires for **all** lists at total cost $`O(d^3T)`$. After preparation, at any chosen $`(p,i)`$ one correction, including its attachment, costs at most $`c_2d^3`$ further gates. At a losing center it accepts $`N_i(p)`$ and rejects every loser. Attach it by OR. At a winning center it rejects $`N_i(p)`$ and accepts every winner. Attach it by AND. The orientations and offsets are on the original sets throughout.

All three constants can be taken at least one. If $`M\le 4c_0d^2`$ we are done. Otherwise set $`k=\lfloor M/(2c_0 d)\rfloor`$ and take $S$ as above. Then $`k\ge M/(4c_0d)`$. Starting on $S$, whenever some $`(p,i)`$ with $p$ remaining has more than

```math
L=\left\lceil 4c_1c_2d^4\right\rceil
```

remaining outgoing neighbors, remove those neighbors and reserve this correction. There are at most $`c_1dk/L`$ corrections so their total cost after preparation is at most $`k/4`$. The threshold $L$ is independent of $t$.

On the remaining vertices, sum (1) over edges. The number of distinct remaining edges is at most

```math
\sum_{p,i}u_{pi}\,|N_i(p)\cap S_{\rm rem}|
\le c_1dk L\rho,
\qquad (5)
```

where $p$ also ranges only over the remaining vertices $`S_{\rm rem}`$. Now remove all losers of degree greater than $`D=\lceil4c_1 d^2 L\rho\rceil`$. At most $`k/(4d)`$ are removed. Restoring each by AND with the OR of the coordinates zero at that loser costs at most $d$ gates and preserves every winner.

Apply (3) on the remaining product with $`D=O(d^6\rho)`$, using a constant if a side has disappeared. Its eligible products all qualify for the original $R$. Attach both kinds of reserved corrections once. Every removed point is restored and a correct value can never be spoiled. We have a circuit correct on $S$ at cost at most

```math
k/2+O(d^3T+d^{10}\rho(R+1)).
```

This exceeds $k$ by hardness of $S$. The stated lower bound on $k$ proves (2). In particular the prepared sort and comparison gates do not recur inside (4).

## Cases in the intermediate range

Even with superpolynomial $t$ and $`T\lt2^m`$, a fixed polynomial independent of $t$ suffices whenever $`\rho`$ is bounded by a fixed polynomial in $m$, or $`\rho R\le T`$ up to fixed polynomial factors. For instance the latter holds when $`R\le T/t`$. If each edge has at least $r$ witnessing lists, setting $`u_{pi}=1/r`$ gives $`\rho=t/r`$. One can also use a different short cover at every center when no small global subcollection works.

For a negative test of the universal assertion, take a sequence on which $`M/(T+R)`$ grows faster than every polynomial. Then every choice in (1) needs superpolynomial $`\rho`$ and $`R\ge \Omega(M/(d^{11}\rho))`$ eventually. In particular many lists in the data are insufficient on their own. Their exceptions must also resist the fractional cover with a separate budget at each vertex.
