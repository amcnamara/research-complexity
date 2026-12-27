# Sparse pair promises for Boolean Index

**Yes for the specified regular family, conditional on the two external inputs below.** Set $`m=\lceil(\log_2 n)^3\rceil`$, $`M=2^m`$, $`0\lt\theta\lt1`$ fixed and $`\Delta=M^\theta`$. At every sufficiently large multiple of three $n$, choose one public set $A$ of $M$ rows and one public set $B$ of $M$ balanced columns. Keep each pair independently with probability $`p=\Delta/M`$ to obtain $P$.

For [the original regular family](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md) $`R(n)`$ with any one fixed ordering, the following bounds hold with high probability. They survive arbitrary deletion of up to $`M/16`$ inputs of each player.

| Exact requirements on the remaining inputs | Lower bound for every DAG | Upper bound by a tree | Logarithm of minimum DAG size |
|---|---:|---:|---:|
| Only on the remaining promised pairs | $`\Omega(\Delta/m^2)`$ | $`O(\Delta m^3)`$ | $`\theta m+O(\log m)`$ |
| On the whole remaining product | $`\Omega(M/m)`$ | $`O(Mm)`$ | $`m+O(\log m)`$ |

Thus the additive loss here is $`O(\log\log n)`$. Removal of a few **pairs** also admits a quantitative guarantee. Arbitrary removal of even a vanishing fraction of the edges at each input can destroy the leading exponent. See [the erasure calculation and counterexample](erasures.md). For general bounded arity the answer tracks the smaller of a product cost and the expected degree. Linear width gives a positive constant in the exponent, with a limitation spelled out below.

## Inputs, quantifiers and price

Use $`X=[m]^n`$, $`r=\lfloor m/2\rfloor`$ and $`Y=\{y\in(\{0,1\}^m)^n:\ |y_i|_1=r\ \forall i\}`$. Alice holds $x$, Bob holds $y$. A correct answer is any original clause occurrence false under $`z_i=y_i[x_i]`$. Every clause remains available. The formula is unsatisfiable. A rooted acyclic graph has arbitrary rectangles, two children covering the required part of each fork, and one fixed legal answer on the required part of each sink. The root contains every required pair. Overlap, enlargement and sharing are allowed. Count every physical vertex once, including sinks. There is no error on required pairs, no depth bound and no charge for local evaluation.

Draw uniform independent lists of length $M$ from $X$ and $Y$. With probability tending to one, they are sets satisfying **all** the side conditions used below. Fix such sets before drawing $P$. They work for every fixed $`\theta`$ and the general comparison is uniform over formulas, graphs and subsequent choices of deletions. For the short regular-family upper bound and deletion example use disjoint triples of the fixed family chosen in advance. No efficient uniform construction of the public sets is asserted.

The raw inputs take $`n\lceil\log_2 m\rceil`$ and $nm$ bits. With the lists public, each player needs only $m$ index bits. A literal description of the lists takes $`M(n\lceil\log_2 m\rceil+nm)`$ bits. A bitmap for the promise takes $`M^2`$ bits or one may use a list of $`O(M\Delta)`$ edges with $2m$ bits each on the degree event. The bin assignment and color maps below take at most $`M(\lceil\log_2 J\rceil+H\lceil\log_2 R\rceil)`$ more bits, using the local parameters of [the tree](selection.md). A label of the regular family takes $`\lceil\log_2(4n/3)\rceil`$ bits. For arbitrary formulas one can preselect representatives and use their indices in a public list, each specifying an actual occurrence. These descriptions and the formula are public information. Node count measures neither storage nor construction time. All logarithms in what follows are binary.

## Finite comparison

Write $`D(A,B)`$ for minimum whole-product cost on the samples, $`D_{\rm bal}=D(X,Y)`$ and $`D_j`$ for the unrestricted full product with $j$ addresses. Let $`D_P`$ denote minimum cost on the surviving promise after at most $`M/16`$ vertex deletions per side and at most $e$ additional pair deletions. Use arity at most $h$, $`1\le h\le n`$. Take

```math
\begin{aligned}
w_*&=\max(4,hm),&
K&=\left\lceil\max\{64m/p,256e/(pM)\}\right\rceil,\\[0pt]
u_h&=h(2m+\lceil\log(n+1)\rceil)+5,&
S_h&=\lfloor M/(128u_h)\rfloor,\\[0pt]
Q_s&=16(m+1)+1,& Q_f&=16(nm+1)+1 .
\end{aligned}
```

Use the sampling event of [the two-sided count](sampling.md) and the box event (3) of [the recovery lemma](recovery.md). Let $d$ be maximum surviving column degree. Let $q$ labels suffice on the whole sampled product and set $`J=\max(1,\lceil d/m\rceil)`$, $`H=4m`$, $`R=64m^2`$ (color count). Then

```math
\begin{aligned}
D_P &\ge \min\left\{S_h+1,\ \left\lfloor\frac{M}{64w_*K}\right\rfloor+1,\space
\max\left(\frac{D(A,B)}{Q_s^2},\frac{D_{\rm bal}}{Q_f^2}\right)\right\},\\[0pt]
D_P &\le \min\{D(A,B),\ 2JHRq-1\}. \qquad (1)
\end{aligned}
```

Indeed if the graph size is below both integer cutoffs, trim at most four failure boxes per fork and at most $hm$ per sink. The smaller sides are removed once globally. Large boxes use disjoint charges to erased pairs. The same physical graph works on a full product with both sides at least $`7M/8`$. It is small enough to extend the first player's sides and then the second player's sides by short predicate codes. These codes force both extended root sides to have density above $`3/4`$. Joint address permutations preserve all answers. Majority routing into inverse images costs at most $`Q_s^2`$ times as much to retrieve the sample and $`Q_f^2`$ times as much to retrieve the full balanced product. This proves the maximum in (1).

For the upper bound restrict a whole-product graph, or use [the four messages](selection.md). Alice gives a bin, Bob an injective map for that local neighbor list, Alice the color and Bob a valid label. Binary refinement of the transcript tree pays for Bob's last split as well. If the whole remaining product is required, (1) holds **without the box cutoff** in the lower bound since the large product is given already. Replace the tree upper bound by $`2Mq-1`$.

For the untrimmed random promise, with failure probability at most $`4M\exp(-\Delta/8)`$ every degree lies in $`[\Delta/2,2\Delta]`$ by Chernoff. Thus $P$ is non-Cartesian eventually, since it has both projections full and $`2\Delta\lt M`$. Even a rectangular root only required to cover $P$ must then contain the product. The promise savings come from the weaker local requirements. The tree actually covers the whole product at every fork but its labels may fail outside $P$. If one keeps full local requirements and only weakens root coverage, this full-projection instance gives no saving. After deletions the second row of the table explicitly requires the entire remaining product, including any isolated inputs.

## Applying the two-address input

For $`L=100000(2^{32784})^3`$ and positive multiples of three with $`\lfloor\sqrt{(n-6)/288}\rfloor\ge L`$, invoke [the regular-family estimate](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#L111-L131) as checked in [the conditional review](https://github.com/amcnamara/research-complexity/blob/a0606070193a14fb94d1edb1813b1e0a8b80bc05/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-regular/review.md). Its exact model permits every false clause, unrestricted overlaps and reuse. The imported statement is

```math
\log D_2(R(n))\gt n/(576\cdot4\cdot8640\,L^2)-2 .
```

Its two external inputs are the specified shear graph spectral bound and McGuire's fixed-range polynomial calculus lifting and Tseitin results. See [the dependency record](evidence.md). The large numerical threshold matters. Only the eventual conclusion is used.

For $`m\ge4`$, by [padding each table separately](sampling.md#why-balanced-columns-suffice),

```math
D_2\le D_r\le D_{\rm bal}\le D_m.
```

Consequently $`D_{\rm bal}/Q_f^2\gt M`$ for all sufficiently large admissible lengths. With $`h=3`$ the first cutoff in (1) is of order $`M/m`$, while the second for $`e=0`$ is of order $`\Delta/m^2`$. For the upper bound, $`O(m)`$ preselected disjoint triples cover the whole sampled product with high probability, so take $`q=O(m)`$ by [the regular-family packing](selection.md#a-simpler-bound-on-the-specified-regular-family). Using $`d\le2\Delta`$ proves both rows of the table. In particular allowing a fresh DAG on the promise, with any merge pattern, does not circumvent the lower bound.

## Comparison for any fixed arity

For fixed $h$ let $`D_0`$ be the cost on the product after the allowed vertex deletions. Let $`D_P`$ use those same vertices and no further pair losses. With high probability the following statements hold simultaneously for every unsatisfiable CNF of arity at most $h$.

```math
\begin{aligned}
\log D_0 &= \log D(A,B)+O_h(\log m)\\[0pt]
         &= \min\{\log D_{\rm bal},m\}+O_h(\log n),\\[0pt]
\log D_P &= \min\{\log D(A,B),\theta m\}+O_h(\log m)\\[0pt]
         &= \min\{\log D_{\rm bal},\theta m\}+O_h(\log n). \qquad (2)
\end{aligned}
```

For the first comparison, $`D(A,B)\le2Mq-1`$ where $`q=m^{O_h(1)}`$ by [the simultaneous list estimate](selection.md#a-shorter-universal-list-on-random-samples). Hence either $`D_0\gt S_h=\Omega_h(M/m)`$ or the sample routing bound gives $`D(A,B)\le Q_s^2D_0`$. Restriction gives the opposite direction. Using the full routing price instead, $`D_0\ge\min\{S_h+1,D_{\rm bal}/Q_f^2\}`$, and restriction gives $`D_0\le D_{\rm bal}`$. For the promise apply (1) with $`K=\lceil64m/p\rceil`$ and the same list. The two cutoffs together cost at most a polynomial factor in $m$ below $`\Delta`$. This gives the third line, and substituting the first two gives the fourth. For additive $`O_h(\log n)`$ throughout it would already suffice to take the trivial $`q\le(2n+1)^h`$.

In particular the requested accuracy for any given sequence at fixed $`\theta`$ is equivalent to $`\log D_{\rm bal}\ge\theta m-O_h(\log n)`$ along that sequence. The uniform comparison itself needs **no** width theorem. Here is what the available general width input adds.

Use minimum binary subcube DAG width for clause search, counting the largest number of fixed bits in any one subcube including sinks. Suppose this width is at least $`\gamma n`$ for fixed $`\gamma\gt0`$. Under [the full-range criterion](https://github.com/amcnamara/research-complexity/blob/48b9a1ba46f191c0d22847420851adaa68f4d7a7/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/bound.md) and [its review](https://github.com/amcnamara/research-complexity/blob/03f6e3e4c6cff3a5b20beb0ceb7a1d7673028173/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-range/review.md), let $`C=192K_{\rm sp}`$ with $`K_{\rm sp}\ge1`$ the spread constant there. Take $`a=\lfloor m/(16C)\rfloor`$. Eventually $`1\le a\le\gamma n`$ and

```math
C(\log(2n)+a+a)2^{a/a}\le \lfloor m/2\rfloor=r .
```

The criterion with both parameters $a$ therefore gives $`\log D_{\rm bal}\ge\log D_r\gt a`$. Thus $`\log D_P\ge \min\{\theta,1/(16C)\}m-O_h(\log n)`$, with the tree upper bound $`\theta m+O_h(\log m)`$ in logarithmic units. This matches the question's precision for $`\theta\le1/(16C)`$. For larger $`\theta`$ a stronger product lower bound is the missing implication from linear width alone. The two-address result for $`R(n)`$ cannot simply be substituted for an arbitrary family.

## Simultaneity and scope

The failure estimates for the two lists, the legal labels, [the erasure example](erasures.md), the large boxes and the degrees are summable over lengths in the stated regime. Thus good sets exist at every sufficiently large length. One may also draw at all lengths and obtain eventual success almost surely by the first Borel–Cantelli lemma.

Even a common coupling for the main table and (2) is possible. Put one independent uniform rank on each pair and use the pairs of rank at most $p$. At each length apply the degree and box estimates at rates $`2^{j-m}`$ for integers $`\lfloor\sqrt m\rfloor\le j\le m-\lfloor\sqrt m\rfloor`$. The extra factor of at most $m$ in failure probability is harmless. For intervening rates bracket by the two adjacent promises. Cost is monotone under adding required pairs for every fixed surviving vertex set, and the endpoint log degrees differ by one. This gives the displayed logarithmic comparisons for every fixed interior exponent eventually.

This answers the sparse-pair question for the specified samples. It leaves the characterization of arbitrary externally supplied projections independent, gives no conversion to a circuit game and makes no assertion about a complexity class separation. [Evidence and replay](evidence.md) separate the new hand argument, the formal fragment, prior results and open scope.
