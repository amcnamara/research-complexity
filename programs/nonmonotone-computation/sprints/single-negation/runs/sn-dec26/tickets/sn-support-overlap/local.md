# When counting shared labels works

Use [the split, proof model and prices](https://github.com/amcnamara/research-complexity/blob/673a0d156855b58db1a7f39ce151304c2b2170a7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/fixed.md#conventions-and-forced-decisions). Assume $`1\le p\le n+1`$, $`0\le d\le n`$ integral. The endpoint $`p\le0`$ needs no acceptance since $U=f$, and $`p\gt n`$ permits accepting everything since $L=f$.

## What one matrix can do

Write $`M(n,d)=\sum_{i=0}^d\binom ni`$. For each physical node, for each guessed set $I$ of at most $d$ raw labels and each $`a\in\{0,\ldots,n\}`$, take the rectangle whose sides are

```math
 \{S:I\subseteq S,\ |S|\le a\} \quad\times\quad
 \{T:I\subseteq T,\ |T|\le p-1+|I|-a\}. \qquad (2)
```

Here a side means all proofs or contexts meeting its test. Every covered cell satisfies $`|S\cup T|\le |S|+|T|-|I|\lt p`$. Conversely a low cell with $`|S\cap T|\le d`$ uses $`I=S\cap T`$ and $`a=|S|`$. Thus under the **assigned** promise these rectangles cover every forced one and avoid every forced zero. They may disagree on optional cells carrying the same support, even between gates. In [the zero-overlap example](https://github.com/amcnamara/research-complexity/blob/673a0d156855b58db1a7f39ce151304c2b2170a7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/fixed.md#why-changing-the-rule-fails) at $d=0$, the optional $F(u,v)$ is covered at $P$ but misses (2) at $Q$ because the second bill is $5k$.

Under the **stronger** promise that every filling of weight below $p$ has overlap at most $d$ at every cut, (2) covers precisely the common support rule $`K(W)=[|W|\lt p]`$. Charge at most

```math
 R\le (b+n+2)(n+1)M(n,d) \qquad (3)
```

with a shared node per input and constant. Even if free leaves are separately drawn, a connected binary DAG has at most $`2b+1`$ nodes by counting its wires. In that convention replace the first factor by $`2b+1`$. At zero overlap, counts alone suffice. At fixed $d$, (3) is polynomial. If the shared labels on low proofs at each node lie in a **fixed pool** of size $w$ for that node, one may instead enumerate all subsets of its pool at cost $`2^w`$ in place of $M(n,d)$. Knowing only the size of each actual intersection is weaker.

## A sharp obstruction even on every proof

Take $`n=3m`$, $`1\le d\lt m`$, $`p=3d+1`$ and disjoint raw groups $`(x_i),(y_i),(z_i)`$ of length $m$. Let $`T_d`$ mean at least $d$ of its indicated terms. Use the total increasing target and fixed producer

```math
 f=T_d((x_i y_i z_i)_i),\qquad
 L=H\lor\big(T_d((x_i z_i)_i)\land T_d((y_i z_i)_i)\big). \qquad (4)
```

Every threshold here uses the binary prefix recurrence in the first construction. By induction on the prefix, each proof selects **exactly** the required number of distinct positions, and every such selection occurs. At the left threshold take row $A$ and right-hand context $B$ for $d$-subsets of $[m]$. Their support is

```math
 X(A)\cup Y(B)\cup Z(A\cup B),\qquad
 |S\cup T|=3d+|A\setminus B|,\qquad |S\cap T|=|A\cap B|.
```

The diagonal gives precisely the minimal true sets of $f$, each missed by $U$. Every off-diagonal support is high and false for $f$ since only $`|A\cap B|\lt d`$ triples are present. All these supports imply $L$, and all minima of $f$ are produced. This verifies (4) on the full cube including inputs with extra labels. The high arm has no repeated label in any proof. In the product, the only labels ever repeated are in $`Z(A\cap B)`$. Consequently **all** cuts in **all** proofs have overlap at most $d$, even above the threshold. Some attain $d$.

For every valid $K$ the displayed table must be the identity. One all-one rectangle meets at most one diagonal entry. Thus

```math
 b,s=O(md),\qquad R\ge\binom md\ge (m/d)^d . \qquad (5)
```

Here $H$ costs $O(np)$, the two product thresholds and the direct circuit for $f$ each cost $O(md)$, and $U$ needs just $f$ AND $H$. For $`d\le m/2`$, $`M(3m,d)\le(d+1)\binom{3m}d\le(d+1)6^d\binom md`$ by comparing factors. This matches (3) up to polynomial and single-exponential factors in the respective parameters. For $`d=\lceil\log_2 n\rceil`$ the lower bound is $`2^{\Omega(\log^2 n)}`$, versus a proposed polynomial. Along any growing $`d=o(m)`$, the loss cannot in general be bounded by a fixed polynomial in $n+b+1$ times $`2^{O(d)}`$. Indeed $`d\log(m/d)`$ dominates both $d$ and $`\log m`$, splitting at $`d=\sqrt m`$.

Changing the producer to the direct triple threshold OR $H$ keeps size $O(md)$ and gives at most one rectangle per node for the low rule. Proofs in the two arms have respective weights $3d$ and $p$, and shared raw leaves have one row. Again the fixed example has cheap optimized price.

## Color before pruning versus covering entries

[Alon, Yuster and Zwick, section 4](https://csaws.cs.technion.ac.il/~hadas/Seminar/Winter1011_236801/Papers/Color_coding.pdf) require that for each small set **some** coloring in the family is injective there. [SparseWindow, lines 758–764](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L758-L764) uses injectivity on the present input for rejection and [its final size theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L1024-L1036) prices a positive circuit for a weight band. [The earlier comparison (14)–(16)](https://github.com/amcnamara/research-complexity/blob/80e5dd1911e2ac2ce7ebef117a2b09b966783c68/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/colors.md#color-the-labels-before-pruning) uses a different test, existence of an accepting support of size at most $a$, exact on words of weight at most $a+h$. Every short support passes every coloring, and the circuit takes an **AND** over the colorings. Injectivity on the entire tested word for one map protects a low-weight rejection. The binomial factor there uses the support budget and pruning depth. Neither is the number of labels shared across this hole.

For an explicit failed substitution in (2), take disjoint $A,B$ in (4) and give the $Z$ labels indexed by $A$ the same $d$ colors bijectively as those indexed by $B$. Give $X,Y$ labels their own distinct colors. The map is injective on each side, and both sides exhibit all $d$ common colors. Granting a credit of $d$ would accept a word of weight $4d$ false for $f$. Another map can distinguish it, but a union of rectangles cannot cancel even one incorrect cell. Intersecting tests is possible as a circuit operation. As a cover of the identity, any resulting all-one rectangle still pays for at most one index. Thus (5) directly rules out the proposed cover saving, irrespective of how the rectangles were found.

[local.py](local.py) checks (2) on all pairs through six raw labels, (4) on all inputs through fifteen, the two threshold tables through thirty and the color collision through $d=7$. The quantitative lower bound follows from the forced table, independently of these finite tests.
