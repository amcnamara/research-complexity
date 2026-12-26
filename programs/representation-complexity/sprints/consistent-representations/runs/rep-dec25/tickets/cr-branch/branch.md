# Exact compatible squares at branching joins

TIMING · `rep-dec25/cr-branch` · 26 December 2026 UTC · [simulation](../../../../../../OBLIGATIONS.md) · candidate

**Claim.** A nonnegative binary tree tensor network of bond at most $r$ on $`n\ge2`$ Boolean leaves has an exact sum of compatible real squares with total expanded edge count

```math
\big[nr(1+B)\big]^{O(r^2)} . \qquad (1)
```

In each local table, require the ratio of largest to smallest **positive** entry to be at most $`2^B`$, with $`B\ge0`$ integral. At a leaf this condition can be imposed separately at each observed value. Zeros are arbitrary. Real mantissas have no precision requirement. Thus fixed bond and polynomial-bit rational inputs give polynomial size, including on trees of unrestricted branching depth. One bit takes a single table root. This answers the assigned restriction positively.

Use [Loconte, Mengel and Vergari, AAAI 2025, Definitions 1–4 and `6](https://ojs.aaai.org/index.php/AAAI/article/download/34100/36255#page=6), also [v3](https://arxiv.org/pdf/2408.11778v3#page=6). The network sums the products of the vertex entries over the hidden edge labels. A degree-two root and degree-three internal vertices give $`m=2n-1`$ vertices. The output is one vector of real signed functions on **one** possibly redesigned tree, for all inputs at once. We count explicit self-products and sum edges even with separate compilation. We make no claim about bit cost of real arithmetic, inference or learning. The general polynomial-size circuit question remains open.

The [word construction](../cr-words/words.md) at `eda58162255407edd832231d67d923a100fa4992` motivated using a finite rounded message with a separate exact one. In that path rule the next ratio is a linear average. Here the observations are **products** of two changing ratios. For the scalar product $`xy`$, the negative term $`-(1-xy)^2`$ cannot be compensated as a polynomial on all reals by a constant and fixed multiples of the two quadratic child deficits. Set $`x=y`$ and let them grow. The repair below increases the child powers, keeps the propagation coefficients constant and needs no backward message. The proof is self-contained.

## Balance before increasing powers

Divide each internal table by its largest entry, and each leaf table at each bit value by its own largest entry. Use divisor one for an all-zero table. The removed factors form a constant times a product of singleton functions. Restore their square roots in every amplitude by scaling its singleton tables and a root weight. We work with the normalized network.

The depth reduction for structured circuits in [Zhang et al., Theorem 5.1](https://arxiv.org/pdf/2411.12256v2#page=8) is a close precedent. Here is the needed direct contraction argument to keep track of both exposed bonds and entry sizes. On the current tree of $s$ vertices allow any leaf edge and any edge joining two degree-two vertices. For $`s\ge3`$ with $u$ degree-three vertices there are $`u+2`$ leaves and $`s-2u-2`$ degree-two vertices. The latter form chains on at most $`2u+1`$ edges of the tree with these chains suppressed. Thus there are at least $`u+2`$ eligible edges and also at least $`s-3u-1`$ by adding the leaf edges to the lower bound on degree-two pairs. The maximum is at least $`s/4`$. For $`s=2`$ the one edge works. Greedily take a maximal matching of eligible edges. Each selection removes at most five candidates. Simultaneous contractions reduce the vertex count by at least $`s/20`$. Each newly formed cluster has at most two exterior bonds since the two degrees sum to at most four. This gives binary contraction depth at most $`\lceil\log_{20/19}m\rceil`$.

A cluster stores its partial contraction indexed by its exterior labels. Suppress all pieces containing no observed bit by evaluating them as constants. A merge with just one observed side acts linearly on its message. Compose these linear maps into the lower observed merge or leaf. An unmerged degree-three singleton was a constant. Thus every retained outgoing vector has dimension at most $`R=r^2`$, the root has dimension one and the new full binary tree has depth $`D=O(\log n)`$. A retained vector still describes a cluster of original vertices, including the constants absorbed above it. The exact recurrence at an internal node $v$ with children $L,R'$ is

```math
g_{vi}=\sum_{j,k} T_{ijk}g_{Lj}g_{R'k},\qquad T_{ijk}\ge0 .
```

The matrices absorbed into the recurrence need no special rounding bound. Every positive **message coordinate** is between $`2^{-mB}`$ and $`r^m`$, since it sums at most $`r^m`$ products of at most $m$ original entries. The same proof applies directly on a supplied shallow tree with its actual maximum message dimension.

## A local certificate

A node at depth $d$ from the root uses the following parameters, common to that depth.

```math
p_d=2^{d+1},\qquad A_d=\left\lceil R^{1/p_d}\right\rceil,\qquad
h_0=1,\quad h_{d+1}=h_d/(8A_d).
```

The product of the first $d$ values of $A$ is at most $`2^d R`$ because $`\sum_{j\ge0}1/p_j=1`$. Thus $`h_d\ge 1/(16^d R)`$. Only polynomial relative resolution is needed.

Set $`M=8m\,16^D R`$. At leaves take $`f=g`$. Internally apply $T$ to the child $f$ vectors to get $s$, then round each positive coordinate in $`[2^k,2^{k+1})`$ up to a multiple of $`2^k/M`$, retaining exact grid points. Keep zero. In fact all we need is

```math
s_i\le f_i\le (1+1/M)s_i,\qquad s_i=\sum_{j,k}T_{ijk} f_{Lj}f_{R'k}. \qquad (2)
```

At each node $`g\le f\le (1+1/M)^m g\le 2g`$ coordinatewise, by charging one factor per internal node below and including that node. The rounded vector is a deterministic finite label. Each coordinate has at most $`H=O(Mm(1+B+\log_2 r))`$ possibilities, including zero and the at most two unrounded leaf values per coordinate per site. Thus there are at most $`H^R`$ labels at a node.

Define $`z_i=g_i/f_i`$ for $`f_i\gt0`$ and **one** when $`f_i=0`$. Put

```math
X_{vi}=(1-z_i)/h_d,\qquad E_v=1-\sum_i X_{vi}^{p_d}.
```

The key property at each internal node is the polynomial identity

```math
E_v=\tfrac14(E_L+E_{R'})+\text{sum of local weighted squares}. \qquad (3)
```

The weights are nonnegative and depend only on the two child labels, the source and the position. The squared functions are polynomials in the two exact child messages after fixing those labels.

### Proof of (3)

Write $`p=p_d,\ h=h_d,\ A=A_d`$, and write $`x_j,y_k`$ for the scaled child errors. At a positive row $i$ use

```math
w_{ijk}=T_{ijk}f_{Lj}f_{R'k}/f_i,\quad
s'_i=\sum_{j,k}w_{ijk},\quad d_i=A(1-s'_i)/h,\quad
\ell=h/(64A),\quad \rho=A^{-p}.
```

By (2), $`0\le d_i\le A/(Mh)\le 1/8`$ since $`h/(8A)=h_{d+1}\ge1/M`$. Set all row weights and $`d_i,s'_i`$ to zero for a zero row. Since $`g=f z`$ even at zero, substitution gives

```math
u_i=A X_{vi}=d_i+\sum_{j,k}w_{ijk}
\left(x_j/8+y_k/8-\ell x_j y_k\right). \qquad (4)
```

The zero row also satisfies (4). View this as a weighted mean with observation one of weight $`d_i`$, and for each pair observations $`x_j,y_k,-x_jy_k`$ of weights $`w_{ijk}/8,w_{ijk}/8,\ell w_{ijk}`$. Complete the mass to one with observation zero. This is possible since $`d_i+(1/4+\ell)s'_i\le 1/8+1/4+1/64`$.

For observations $t$ with weights $a$ of total one and mean $u$, the gap $`G_p=\sum a t^p-u^p`$ is an explicit sum of weighted squares. Indeed,

```math
G_1=0,\qquad G_{2q}=\sum a(t^q-u^q)^2+2u^q G_q .
```

When $`q=1`$ the last term vanishes. At all further doublings $q$ is even, so multiplying the previous amplitudes by $`\sqrt2 u^{q/2}`$ suffices. Each resulting amplitude has degree at most $`p/2`$ in the observations and mean. Write $`G_{pi}`$ for this gap in row $i$. For $`a=x_j^p,b=y_k^p`$, add the weighted squares from the identity

```math
(a+b)/8+\ell ab+
(a-1)^2/16+(b-1)^2/16+(\ell/2)(a-b)^2
=1/8+(1/16+\ell/2)(a^2+b^2).
```

Here the sign in (4) really is negative. Raising its observation to the even power gives the positive product $`ab`$. Denote the sum of the last three squares on the left by $`C(a,b)`$. Put $`c=1/16+\ell/2`$. We have proved

```math
G_{pi}+\sum_{j,k}w_{ijk}C(x_j^p,y_k^p)
=d_i+s'_i/8+c\sum_{j,k}w_{ijk}(x_j^{2p}+y_k^{2p})-u_i^p .
```

Multiply by $`\rho`$ and sum in $i$. Define $`b_0=\rho\sum_i(d_i+s'_i/8)`$, $`L_j=\rho c\sum_{i,k}w_{ijk}`$ and $`R_k=\rho c\sum_{i,j}w_{ijk}`$. Then $`b_0\le1/4`$ and every $`L_j,R_k\le c\lt 1/4`$, since $`\rho R\le1`$. Complete the local list with

```math
(1/2-b_0)+\sum_j(1/4-L_j)(x_j^p)^2+\sum_k(1/4-R_k)(y_k^p)^2 .
```

The constant is a square as well. Adding these terms gives exactly (3), using $`p_{d+1}=2p`$ and $`\rho u_i^p=X_{vi}^{p}`$. In particular there is no hidden product of two recursively generated lists.

## The single shared witness

At a leaf $`E_v=1`$. Unroll (3), using the multiplier $`2^{-d}`$ on the amplitudes at depth $d$, also for the constant leaf terms. For $`Q=f_{\rm root}`$ and the scalar root ratio $z$ we get

```math
P=Q z=\tfrac{Q}{2}\big(z^2+E_{\rm root}\big).
```

If $`Q=0`$ then $`P=0`$ and the whole list is multiplied by zero. Hence one list indexed by nodes, rows, pairs and doubling levels suffices. Absorb the global factor $`\sqrt{Q/2}`$ at the root and the square roots of local weights at their corresponding nodes. Use zero for unused slots. There are $`J=O(n R^3(D+1))`$ ordinary real amplitudes. Every assignment uses these same circuits with exactly the same splits.

For an explicit cost let $`K=2^{D+1}`$ and $`W=H^R(K+1)^R`$. The following construction costs $`O(nW^3)`$ edges per amplitude.

1. At each subtree below the selected local square, and at other required subtrees, store the indicator of each rounded label times every monomial of total degree at most $K$ in its exact message. The empty monomial supplies the indicator. At most $W$ entries are needed. Leaves are arbitrary real singleton tables. At an internal node substitute its bilinear update into each monomial. This gives a polynomial of degree at most $K$ in **each** child separately. Sum products of child entries only for pairs of labels that give the desired parent label. The coefficient of any pair of child monomials is a real constant. Thus each parent entry is a linear combination of at most $`W^2`$ products, with the child entries shared. No call to a power gate or table on a whole scope is needed.
2. At the chosen join compute the signed local amplitude masked by its outgoing label. After fixing the child labels the variables $`x_j,y_k`$ are affine in the respective exact messages, with zero rows interpreted as constants. Each observation and its mean has degree at most one in each child. Hence the gap amplitudes have degree at most $`p/2`$ in each child. The other amplitudes have degree at most $p$. The same basis suffices. At a chosen leaf use its indicator. The extra root ratio amplitude is a linear form after fixing its label.
3. Above the selected position carry that one masked amplitude, multiplying by sibling indicators and summing over consistent pairs. At the root weight by the square root of the rounded output factor. This works because exactly one label per subtree is active on each assignment. Evaluating the output does not require reading any external label. Pad identically zero entries with zero-weight sums on the prescribed scope.

Use the memoized compatible `Multiply` for each self-product and the final sum. Even without sharing across squares the total is at most

```math
O\big(J(n^2 W^6+1)\big).
```

All intermediate products between child amplitudes in step 1 are on disjoint scopes. Self-products are materialized by pairing gates, with both children following the same split and singleton products compiled into tables. Mixed sum and product pairs distribute through the sum as in the [scope audit](../cr-scope/scope.md) at `53fe687748feab72029df70c98ab5ecc5ab58c3d`. Since $`16^D,K`$ are polynomial in $n$, this proves (1). It also applies on a supplied logarithmic-depth tree using $R$ equal to its actual largest outgoing dimension, giving exponent $`O(R)`$ in the same type of bound.

## Controls, credit and verification

* [The real product rule](../cr-build/lift.md) at `920affd4871ad26e48b977431fb8a757bc85bc3e` can face repeated overlapping sums that increase the log order additively on both branches. The new list adds local terms once per node even on fully overlapping supports. The [full-span obstruction](../cr-build/defect.md) at `9c79bbde58e6ae68cf9070860b9518946ee1fc87` and [signed translation obstruction](../cr-build/labels.md) at `9710b9a50d7d03281abdee22ad5db5d66bb278a7` concern linear use of the raw choices. The powers and label selection here can depend nonlinearly on them.
* [The branching phase rule](../cr-joint/tree.md) at `bc12278a56a5aae5db7c9d7782b2d949dc588582` targets fixed local angles for all positive values on a support. As a control, copy one hidden trit by equality tensors to the leaves and allow all three states there. Each pair of the three full labelings differs on a connected set. Vary the weights and let the third contribution tend to zero. Two unit complex path directions must then be orthogonal over the reals for each pair, impossible for three directions in a plane. The present construction handles this support even with position-dependent zeros and weights in the stated range, using multiple outputs chosen for the supplied tables. This small control itself needs only three path squares.
* [Lean](Join.lean) checks (4) on a nonzero row from its transport and mass equations, the dyadic gap recursion including the square multiplier, the mixed-term identity and row combination, the final join algebra after summing rows, and the scalar root conversion. The six printed reports at trust zero on Lean 4.19.0 list only `propext`, `Classical.choice` and `Quot.sound`. The finite ranges, nonnegativity estimates, tree reduction, circuit realization and asymptotics are hand arguments.
* [Exact Python](branch.py) tests 400 joins with 104 zero rows and parent powers two through 32. It also compiles two four-bit examples with independently varying child errors, using sparse polynomials in the exact messages. In this replay each local label pair and terminal label receives separate slots, so weights can stay rational after the final unary scaling is paired. Splitting these disjoint cases costs at most $`H^{3R}`$ extra slots, still within (1). Each of the two examples checks every explicit square and the final sum on all 16 assignments.

| Zero inputs | Root labels | Distinct tested error pairs | Squares | Shared amplitude edges | Shared compiled edges with sum | Separate compiled edges with sum |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 9 | 672 | 5,282 | 31,150 | 194,560 |
| 8 | 3 | 6 | 336 | 3,180 | 21,026 | 97,280 |

These counts test the accounting. They give no practical size recommendation. The full proof is a candidate awaiting independent review. No priority claim.

From the repository root set `T` to this ticket directory and run

```sh
python3 -B "$T/branch.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Join.lean")
node graph/github_math.cjs "$T/branch.md"
```
