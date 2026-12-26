# A single layer can cost every NOT in the score interface

**GLOBAL · native HALF-CLIQUE.** From any exact circuit with $q$ NOTs, construct one with $q+1$ NOTs whose relabelled score comparisons require **all** $q+1$ NOTs back to obtain the answer, even on just one middle layer. This holds for every such layer and even if **all** vertex permutations are available for free. The source and the constructed circuit compute exactly the same increasing bit on the whole cube. The claim concerns recovering this bit from the comparisons. The original circuit itself illustrates why raw graph access is a different model.

## Model and assertion

Use the [benchmark](../../../../../../../negation-bounds.md) with $v$ labelled vertices, $`N=\binom v2`$ bits, $`k=\lceil v/2\rceil`$, HALF-CLIQUE $F$ with threshold $k$, and one nonuniform binary AND/OR, unary NOT circuit. Charge every gate once including input negations, with free constants, wires and fan-out, arbitrary depth and sharing. Let the source have $B$ binary gates and $q$ NOTs. Put

```math
K=2^q,\quad h=\lfloor v/32\rfloor,\quad b=\lfloor N/64\rfloor,\quad
I_N=[\lceil N/3\rceil,\lfloor 2N/3\rfloor]\cap\mathbb Z .
```

Read the inputs of the NOTs in a topological order as the binary integer $R$, most significant first. Its score is $2R+F$. The [address comparison](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md) supplies every test $`[2R+F\ge d]`$ positively at cost $`B+4q+1`$ per fixed cut. In particular the first odd test $P$ accepts all yes words, including at rank zero. Ranks preserve the input order because their thresholds are positive.

Fix an integer $`0\le L\le\min(K,h^2)`$. At sufficiently large $v$ there is a circuit with

```math
p=\lceil\log_2(K+L)\rceil\quad\text{NOTs},\qquad
O\big(N^2+K(B+q+1)\big)\quad\text{total gates}
```

whose rank $T$ has the following property. On every weight $`t\in I_N`$, for each $`0\le j\le L`$ and each bit $f$, there are at least $`2^b`$ words of answer $f$ with **every vertex relabelling** of rank $j$.

The readout is given the weight for free, in any encoding, and may receive all positive tests of the scores $`2T(\pi x)+F(x)`$ for fixed vertex permutations $`\pi`$. This includes even tests of the ranks and odd tests of the answer with the rank. A constant-address comparison is a wire of the interface. No other direct access to labelled edges or internal wires is allowed. The lower bound even grants all these wires free of charge. Any circuit on them making fewer than $`2^b`$ errors on **one** such layer needs at least

```math
\lceil\log_2(L+1)\rceil\quad\text{NOTs}. \qquad (1)
```

At $`K=O(N/\log N)`$, eventually $`K\le h^2`$, so take $L=K$. Equation (1) gives $q+1=p$, attained by decoding a single column. The construction spends one bit of capacity beyond the source, staying in the same asymptotic regime. For $L=0$ there is a cheaper transformation at **unchanged** NOT count, treated below. Neither conclusion presumes existence of a small source at the proposed budget.

## One positive test on a downward closed region

Call a vertex eligible when its degree is at least $k-1$. Let $H$ be the test for at least $k+1$ eligible vertices. Let $A$ test whether the number of present edges whose two ends are eligible is at least $`\binom k2`$. If $H=0$, then $A=F$. Every clique of size $k$ requires $k$ eligible vertices. With at most that many, the edge count can reach the threshold only on a complete set of $k$.

Define a truncated degree sum and the new rank by

```math
J(x)=\min\left(L,\sum_{i=1}^{v}\max(0,\deg_x(i)-(v-1-h))\right),\qquad
T(x)=
\begin{cases}
J(x)&H=0,\\[0pt]
L+R(x)&H=1 .
\end{cases} \qquad (2)
```

The low ranks end and the high ranks begin at the **same** value $L$. Joining there is necessary for the exact capacity above. The following positive wires compute the cuts of $2T+F$.

```math
\begin{array}{ll}
d\le 2L & H\lor [2J+A\ge d],\\[0pt]
d=2L+1 & P\land (H\lor ([J\ge L]\land A)),\\[0pt]
d\ge 2L+2 & H\land [2R+F\ge d-2L].
\end{array} \qquad (3)
```

At the shared endpoint on the low side, $A=1$ implies $F=1$ and hence $P=1$. On the high side the middle wire equals $P$. Omitting $P$ would mishandle rank-zero no words on that side. All other cases follow directly from (2).

**Circuit price.** A prefix count table for $m$ bits costs at most $2m^2$ binary gates for all thresholds, updating each threshold by one AND and one OR. Use it separately on each vertex, on the eligible flags, on the $N$ eligible-edge indicators (two ANDs each), and on the $vh$ degree tests $`[\deg_x(i)\ge v-1-h+a]`$, $`1\le a\le h`$. These last bits sum to the untruncated statistic. This costs at most

```math
2v(v-1)^2+2v^2+2N+2N^2+2(vh)^2.
```

Share those tables. An odd low test at $2a+1$ is $`[J\ge a+1]\lor([J\ge a]\land A)`$. Make at most $2K$ fixed old tests and use a constant number of extra binary gates per new test. To read a rank in $p$ bits pad unused ranks above the range with false cuts. Beginning with one active root, at each level take the OR of each node flag AND its even midpoint test. This is the next rank bit. Negate it exactly once and split all active flags with both polarities. After $p$ levels OR the leaf flags AND their corresponding odd cuts. There are $`2^p\lt2(K+L)`$ leaves and only a constant number of gates per node. This proves the price and realizes the actual NOT inputs, including the case $p=0$. With a given list of permutations each additional column costs at most another copy of the positive cut table. Only one is needed to attain the upper bound.

**Unchanged count at $L=0$.** There is a direct implementation of (2). Replace each wire entering a NOT by its AND with $H$ and AND the final answer with $`H\lor A`$. On $H=1$ the source is unchanged. On $H=0$ all negations now output one. This dominates the original answer before the last mask, by positivity of the network in the replaced NOT outputs. Since $A=F$ there, the masked answer is exact. All surviving NOT inputs are zero on this region. The overhead is the test tables, $q$ ANDs and two output gates. One may repeatedly remove any NOT whose output can be fixed to a constant while keeping the exact function, retaining the other masks. The zero property survives, irrespective of the resulting gate order. Thus the zero property is compatible with having no NOT removable by a constant substitution. No claim of minimum total size is made.

## Realizing all the scores at every middle weight

Write $w=v-k$. Fix $k$ core vertices and $w$ independent outside vertices. Among the core distinguish $h$ special vertices and two reserved ones. The other $`a=k-h-2`$ are ordinary. Put in all core edges, omitting a single edge between two ordinary vertices just when $f=0$. The reserved vertices take no outside neighbours.

Split $j$ as a sum of $h$ integers $`c_i\in[0,h]`$, possible since $`j\le h^2`$. Give special vertex $i$ exactly $`w-h+c_i`$ outside neighbours. For each ordinary vertex allow any subset of the first $w-h$ outside vertices containing the first one. Every outside degree is at most $k-2$. Every core degree is at least $k-1$, including the two ends of the possibly missing edge. Thus $H=0$ and $F=f$. Only the special vertices contribute positive excess, with contributions $`c_i`$. Both facts persist under all relabellings.

There are $`a(w-h)`$ ordinary slots. After the $a$ mandatory ones, reserve $b$ disjoint pairs, choosing exactly one high in each by an arbitrary $b$-bit string. Fill any desired number of the rest. For all $j,f$ this realizes every integral weight between

```math
\binom k2+hw+a+b\quad\text{and}\quad
\binom k2-1+(k-2)(w-h)-b. \qquad (4)
```

The left bound uses the largest mandatory count and the right the smallest possible capacity. Divided by $N$, these bounds tend to $`19/64`$ and $`45/64`$, respectively. Thus they enclose $I_N$ eventually. The pairs fit since $`a(w-h)/N\to225/512`$ and $`2b/N\to1/32`$. Different strings give distinct words even after fixing the additional slots. This proves the claimed multiplicity.

## Why no choice of permutations removes these drops

For fixed $t$ the words just constructed present a chain of scores $`0,1,2,\ldots,2L+1`$ in **every** column, with corresponding answers $`0,1,0,1,\ldots,0,1`$. Each row has at least $`2^b`$ copies with precisely the same interface. Fewer errors than that force the correct alternating answer on every row. The underlying graphs need not form a chain. Their comparison wires do.

Use [Markov's inversion bound](https://doi.org/10.1145/320941.320945) in the necessary direction. In topological order the prefix of the readout's NOT inputs is nondecreasing as an integer along the chain. When the previous prefix agrees all earlier negated wires agree and the next input cannot decrease. When the previous prefix increases, appending either bit preserves strict order. With a fixed final prefix the answer cannot decrease. Each of the $L$ drops therefore forces a strict increase of the prefix, proving $`2^{\#\mathrm{NOTs}}\ge L+1`$. This proof works even if permutations and cuts are redundant, and allows unlimited depth and sharing. Compare [the earlier prefix test](https://github.com/amcnamara/research-complexity/blob/c38d91549e678574373b0ba6d9a93d47dd9224eb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/prefix.md) on a different, internal interface.

The full table also supports variable-address queries implemented positively from complementary threshold encodings. With a one-sided complemented binary address, OR over the table, enabling each test if the supplied complemented bits dominate its fixed encoding. This includes the requested test and only stronger tests. Supplied complementary pairs can use the same construction on valid addresses. Unspecified behaviour at invalid encodings that can leak raw graph data falls outside this interface.

An order statistic of these ranks returns $j$ on each such row. Even any combination having positive score cuts on the interface and permitting exact recovery by $q$ NOTs would contradict (1) at $L=K$. The reversal packing at each middle weight is already at least $`2^b`$ using just rank-zero yes and rank-one no words for any order statistic. The [published sufficient condition](https://github.com/amcnamara/research-complexity/blob/eda394fd4efce3579e68a6d8605f5a42f3726c7c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/reversals.md) allows $`2^{\lfloor N/128\rfloor}`$, so **zero** middle weights qualify for this construction. An argument allowed to choose a different transcript can discard (2) completely.

## Checks

Run `python3 -B chain.py` here. [Finite replay](chain.py) checks (4) and pair capacity at 99,937 orders, 1,152 concrete graphs before and after permutation, the eligibility rule on 33,856 small graphs, and 863,598 cut cases. The concrete graphs use orders 64 through 129 at six selected values and three weights per order. No large HC circuits are constructed. From the root use

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/Chain.lean)
```

[Chain.lean](Chain.lean) proves the prefix invariants, the alternation count given the conditional monotonicity of each new wire, and (3). Lean 4.19.0 reports subsets of `propext`, `Classical.choice` and `Quot.sound`. The realization by gates, graph construction and asymptotic bounds are hand proofs. This is a candidate deduction. Independent review and priority remain open.
