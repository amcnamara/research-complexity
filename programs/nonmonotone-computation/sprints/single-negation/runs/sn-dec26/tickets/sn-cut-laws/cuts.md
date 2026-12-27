# Exact pair targets at the balanced total

For the [full pair test](https://github.com/amcnamara/research-complexity/blob/22c5bf153de7e9fbc2ca281463b10081fc9a1485/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-real-support/result.md#statement) write

```math
Q=\binom N2,\qquad
b_N=\frac12+\frac{\lfloor N^2/4\rfloor}{N(N-1)},\qquad
M=2Qb_N=Q+\lfloor N^2/4\rfloor .
```

At each length $`N\ge2`$ fix positive real weights $`w_1,\ldots,w_t`$ summing to one and real targets $`p_e^+,p_e^-\in[0,1]`$ on all unordered pairs with sum $M$ over both signs and all pairs. The weights and targets precede the source. The list of $t$ positive vectors may depend on the source. Repetitions are legal. Draw one whole vector with those probabilities independently of the raw word and pair.

A source gives one increasing bit on the entire cube by $`f(v)=H(v,\neg G(v))`$, with positive $H,G$ of joint binary size $B$ and one shared NOT. Set $`A=H(\cdot,0)`$, $`D=H(\cdot,1)`$. A pivot has $`A=0,D=1`$. On a test of $`e=\{i,k\}`$, replace precisely those two bits by the zero indicators of their own signals in the vector. The original guard must retain its value with probability at least $`p_e^+`$ at every pivot with $`G=0`$, at least $`p_e^-`$ at every pivot with $`G=1`$. We charge each physical binary AND or OR once, including all producers. Allow arbitrary nonuniform redesign, depth and sharing, with free inputs, constants, wires and fan-out.

A cut row colors the positions $+$ and $-$ in parts differing by at most one. Its table $`c_e^\sigma`$ is one exactly when at least one endpoint has color $`\sigma`$. A cut solution assigns one such row to each list position $j$ with

```math
\sum_j w_j c_{ej}^\sigma=p_e^\sigma\quad\text{for all }e,\sigma.
\qquad (1)
```

## When the cuts exist

Use the [individual replies](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/transfer.md#from-independent-choices-to-balanced-choices) with the following sign convention. A **positive** endpoint uses $`D(v\setminus\{i\})`$, so it can only delete at a pivot. A **negative** endpoint uses $`A(v\cup\{i\})`$, so it can only insert there. An actual single deletion leaves $`D=1`$ and an actual single insertion leaves $`A=0`$, by the zero-indicator rule. Each intermediate word is therefore a comparable pivot and keeps the guard since $`G=\neg f`$ on pivots and both functions are increasing.

At a low guard pivot, a positive endpoint leaves at most one insertion. The image is below the word after that insertion alone, so the guard stays zero. At a high guard pivot, a negative endpoint leaves at most one deletion. The image is above the word after that deletion alone, so the guard stays one. Thus (1) suffices on every test, for at most $NB$ binary gates per vector by separately copying the continuation once per position.

## Equality for a sampled row

Take an arbitrary seed source on $n$ bits and apply the [counted-input construction](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md). Fix a seed word $x$. Take one [common block](https://github.com/amcnamara/research-complexity/blob/22c5bf153de7e9fbc2ca281463b10081fc9a1485/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-real-support/block.md) for a fixed list on the lifted source. It samples one projection of $x$ per signed raw pair, independently across signed pairs and **the same for every draw in the list**. Write $`\lambda_e,\mu_e`$ for the positive and negative projections. At each endpoint a positive mark means signal one at $`\lambda_e(x)`$, a negative mark means signal zero at $`\mu_e(x)`$. Actual coverage is OR of the two marks for that sign.

We strengthen [the realized charge (3)–(6)](https://github.com/amcnamara/research-complexity/blob/22c5bf153de7e9fbc2ca281463b10081fc9a1485/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-real-support/block.md#a-realized-charge) using the slack suggested by the [supervisor's stability comparison](https://github.com/amcnamara/research-complexity/blob/77469559ec350e727812844e7f4d445a8af7c65a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-004346-balance.md#stability-of-the-signed-count). Use the very same good event in the proof, including the local estimates before summing. The final numerical ceiling alone would permit non-cut tables.

For one vector choose the preferred sign at each position from the **true** marking probabilities at $x$ before sampling, as in the block proof. Write $u,v$ for the two part sizes and $C$ for the actual covered count over both signs. The ideal preferred table has $`Q+uv`$ ones. Let $`Z_i`$ count realized minority marks at position $i$ and $`X_i`$ missing preferred marks there against opposite-part partners. Sum these to $Z,X$. Let $L$ count ideal ones lost and $J$ ideal zeros gained in the actual table. Then

```math
C+X\le Q+uv+Z,\qquad C+L=Q+uv+J,\qquad J\le Z .
\qquad (2)
```

Indeed every missing preferred cross mark loses a distinct ideal unit unless rescued by a minority mark. Rescues and gains use separate minority marks.

For label length $`1280\le\ell\le N/3`$ and the parent's conditional comparison bound at most $`1/2048`$, the good event has failure probability at most $`2tN^2 e^{-\ell/256}`$ over the list. At each position $`Z_i\le\min(s,3N/64)`$, where $s$ counts partners with minority probability above $`e^{-\ell/256}`$. When both parts have size at least $`N/4`$ and $`s\gt0`$, [equations (2) and (4) there](https://github.com/amcnamara/research-complexity/blob/22c5bf153de7e9fbc2ca281463b10081fc9a1485/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-real-support/block.md#slack-before-the-draw) give

```math
X_i\ge\frac{15}{256}\min(\ell s/2,N)\ge\frac54 Z_i.
\qquad (3)
```

Use $`15\ell/512\ge5/4`$ or $`(5/4)(3/64)=15/256`$. When $`s=0`$, $`Z_i=0`$ suffices. Thus $`C\le Q+uv-X/5\le M`$. If one part is smaller, $`C\le Q+3N^2/16+3N^2/64\lt M`$ at these lengths.

**Rigidity.** If $`C=M`$ then $`uv=\lfloor N^2/4\rfloor`$, hence the parts are balanced, including for odd $N$. Now $`X=Z=0`$ and (2) gives $`J=L=0`$. The actual signed table agrees entrywise with a cut. We need no claim that every individual preferred endpoint is marked on same-color pairs.

## Weak comparisons suffice

On the lifted source, a seed pivot projects to a pivot of the same guard value. The positive projection has the pair absent and inserting both forces guard one. The negative projection has the pair present and deleting both forces guard zero. This holds [even if the test changes the decoded data](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md#pivots-and-pair-changes). For each vector $`T^j`$ let

```math
\begin{aligned}
U_{ej}(x)&=T_i^j(\lambda_e(x))\lor T_k^j(\lambda_e(x)),\\[0pt]
W_{ej}(x)&=\neg T_i^j(\mu_e(x))\lor\neg T_k^j(\mu_e(x)),\\[0pt]
R(x)&=\bigwedge_e\left[\sum_j w_j U_{ej}(x)\ge p_e^+\right].
\end{aligned}
\qquad (4)
```

Here $`U,W`$ are the actual coverage bits. Only $U$ enters the positive circuit.

* A low seed pivot passes every comparison in (4) on every block. A draw with zero positive coverage necessarily fails the corresponding low test.
* At a high seed pivot we have $`\sum_j w_j W_{ej}\ge p_e^-`$ on every pair for the analogous reason. Suppose a good block also accepts. The sum of all weighted coverages is at least $M$ by the targets and at most $M$ by the row bounds. Every individual target is therefore met at equality. Since **all weights are positive**, every row attains $M$. Rigidity gives a solution of (1) with the prescribed weights.

Thus at any length with **no cut solution**, every good block rejects at a high seed pivot. The coloring in this argument can depend on the seed and sampled block. Existence for even one accepting good high block would suffice to contradict infeasibility, which depends only on the prescribed data. There is no test of a coloring in the circuit.

## Lengths and cost

Suppose $`t\le N^d`$ eventually for a fixed $d$. Choose

```math
\ell=\lceil256(d+5)\ln N\rceil,\qquad
h=16384\ell,\qquad
r=\lceil8\ell^2(\ell+2)\ln N\rceil .
```

For the reduction use any obstructed $N$ at which the law hypothesis holds with

```math
1280\le\ell\le N/3,\qquad
(n+2r)h^2\le N,\qquad
\frac{(\ell-1)(\ell+N/h)}{N-3}+\frac{\ell}{h-2}\le\frac1{2048},
\qquad 2tN^2 e^{-\ell/256}\le\frac14 .
\qquad (5)
```

The [source and price](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md#source) use $N$ raw positions, every one tested. With $x$ now decoded inside it and $K,L$ the two positive controls there, its guard and continuation are $`K\lor(G(x)\land L)`$ and $`A(x)\lor K\lor(D(x)\land L\land z)`$. Its answer $`A(x)\lor K\lor(f(x)\land L)`$ is increasing on the entire raw cube. The binary size is at most $`B'=2B+N+2Q(r+2)+6`$, plus a single NOT. Here $B$ counts seed binary gates.

The [integer threshold and carry construction](https://github.com/amcnamara/research-complexity/blob/22c5bf153de7e9fbc2ca281463b10081fc9a1485/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-real-support/threshold.md) works for each weak real comparison in (4). For a nonconstant test the largest rejecting Boolean sum is strictly below the least accepting sum. Separate these finite sets and use the parent nonnegative integer representation. This costs $`C(t)=O(t^2\log^3(2t))`$ binary gates, including all carries, even when an accepting sum equals the target. A constant test costs zero. No approximation or common precision for different pairs is needed.

Take the AND of $`n+1`$ independent blocks. All low pivots pass. By (5) any fixed high pivot passes all blocks with probability at most $`4^{-(n+1)}`$. A union bound over $`2^n`$ words fixes a single choice correct on all pivots. Projections use constants and seed wires. Discard the negative projections and feed the result once to all uses in the seed continuation. At nonpivots either value gives the answer. For vector prices $`V_j`$ on the lifted source and seed continuation price $a$, this gives

```math
S_0(f)\le a+(n+1)Q\left(\sum_j V_j+t+C(t)+1\right).
\qquad (6)
```

The last unit per comparison pays for the final ANDs. No sharing between different projections is assumed.

All conditions in (5) hold eventually for $`n\le\sqrt N`$, with no restriction on $B$. Indeed $`h=O_d(\log N)`$, $`r=O_d(\log^4 N)`$ and the conditional bound is at most $`2\ell^2/N+4\ell/h`$ for large $N$. Therefore the following suffice for universal deletion.

* The vector law has one polynomial maximum price bound in $`N+B'+1`$ on sufficiently large tested lengths.
* For every sufficiently large $m$ some **tested obstructed** $N$ lies in $`[m,m^c]`$ for a fixed $c$. Take $`m=n^2`$, increasing the lower cutoff by a constant if needed.

In particular, eventual infeasibility on all lengths, or on all powers of two, is enough. An unbounded but arbitrarily sparse sequence by itself gives only (5)–(6) by this argument. Conversely exact polynomial deletion always supplies the list, by repeating the positive answer broadcast at every position. A low pivot can then suffer only deletions and a high pivot only insertions, so success is one. Finite exceptional seed lengths can be covered by monotone DNF.

[Tight.lean](Tight.lean) checks (3) from the local inputs, the row ceiling and equality implication from (2) and the two summed bounds, and the real finite-sum deduction of (1) from passing both signs and row rigidity. The sampling, construction and gate bounds are hand arguments. The parent estimates and this transfer await independent review.
