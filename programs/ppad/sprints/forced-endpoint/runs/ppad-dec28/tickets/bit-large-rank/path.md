# Constant error with high affine rank

**UNIFORM · [uniform obligation](../../../../../../OBLIGATIONS.md).** Use the [quadratic locality-two print](https://github.com/amcnamara/research-complexity/blob/ee3cc7d45d283b7540a2b898c227d09072a387fd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-mixed-menus/mixed.md#the-shared-print) of the preceding result. The present question concerns the **uniform law** on that same face. There are $`n=\Theta(N)`$ disjoint pairs of singly printed bits in a full print of length $N$. All other bits are constants. Every $`(x,y)\in\mathbb F_2^n\times\mathbb F_2^n`$ gives a promised print whose unique other endpoint has colour $`Q=x\cdot y`$. Both colours occur. The projection and promise verification are unchanged.

Use arbitrary successive affine questions on the print of combined rank at most $k$ along any path. Each ordinary question is a depth-two circuit with AND, OR and NOT gates on the print. Count unbounded AND and OR layers, allowing free complements. The ordinary questions may be completely unrelated across histories. Put $r$ for a worst-path bound on their number. At a given length allow arbitrary fixed advice, free choice of the next question from the transcript and free decoding. The only input access is by the charged replies. Error $e$ is the probability of an incorrect colour. Independent coins with a common worst-case budget are allowed throughout by fixing them first.

## Removing the dependence on the number of affine histories

Write $`\sigma=(-1)^Q`$. Up to a complement every ordinary reply is the indicator of a CNF $Z$ (a conjunction of clauses). Exchanging its two subtrees lets us call $Z$ the zero-answer event. Let $`\Delta(k,r)`$ bound

```math
\left|\mathbb E_{H}\,\sigma \prod_{i=1}^{j}Z_i\right|\space
\qquad (0\le j\le r)
```

for every nonempty affine subspace $H$ of the cube of codimension at most $k$ and **any** list of allowed zero-answer events. Use normalized uniform expectation on $H$. Then

```math
|1-2e|\le 3^r\Delta(k,r).\space
\qquad (1)
```

At a node retain an affine history $H$, a product $P$ of zero-answer indicators and the remaining signed output $f$. The affine history ignores ordinary replies. It can strictly contain the actual inputs reaching this node. If a reader is specified only for feasible histories, replace infeasible branches by leaves and truncate once the worst-path budget would be exceeded. An answer outside the actual support can be assigned arbitrarily. Rank is measured on the projected linear parts, ignoring offsets. An affine question splits $H$ into two child spaces. Average the two contributions with their **actual relative measures in** $H$, dropping empty children. The ordinary indicators stay inside the expectation. No assumption of independent answers on the actual support enters here.

For an ordinary question with signed descendants $`f_0,f_1`$ use

```math
P f=PZ f_0+P f_1-PZ f_1.
```

Each descendant gets at most one more factor. Subtree choices remain those prescribed by that particular answer. At a leaf $f$ is a constant sign. Induction using the triangle inequality proves (1). It charges at most three per ordinary level and a weighted **average** at each affine level. This avoids a factor exponential in $k$ even when the ordinary lists differ at every affine leaf. [Paths.lean](Paths.lean) checks the induction in integer units for a rational bound, with any additive mass split and any specified terminal class. The terminal estimate is a hypothesis of that check.

The product in (1) is a single CNF under an arbitrary affine law. In particular a bound of $`2^{-\Omega(n/\log n)}`$ for a polynomial-size CNF on every such $H$ of codimension at most $`\lfloor n/2\rfloor`$ would suffice for the requested range. Failure to prove this sufficient estimate would not yield a reader with low error.

## A distributional tradeoff

Suppose each zero event has the form

```math
Z=1_A\prod_{j=1}^{S}(1-1_{B_j})
```

for affine spaces $A$ and $`B_j`$, with empty or full spaces allowed. This even allows a conjunction of arbitrary affine equations per forbidden pattern. Ordinary depth-two tests of at most $S$ physical gates qualify. Put signs on wires, choose an AND root by complementing if needed, flatten AND children, and combine all singleton requirements on original literals into $A$. Each remaining child OR gives one forbidden pattern. A child with both signs at the root forces a constant. Thus even a long direct input list costs no extra forbidden patterns. The same formula covers depth one with no forbidden patterns.

For $`S\ge1`$ and any integer $`L\ge1`$ we have, with a universal constant $C$,

```math
|1-2e|\le 3^r\left(\exp(-L)+2^{k-n}\exp(C\sqrt{rSL})\right).\space
\qquad (2)
```

Here and below $`\exp`$ denotes the natural exponential. Consequently

```math
e\le 1/3\qquad\Longrightarrow\qquad\space
(r+1)\sqrt S=\Omega(n-k).\space
\qquad (3)
```

Indeed take $`L=2r+4`$ in (2). For $`k=\lfloor n/2\rfloor`$ and $`S=o(n^2)`$ this gives a growing bound, including order $`\sqrt n`$ for linear size. This concerns error under the entire uniform law. The [previous rank-pinning proof](https://github.com/amcnamara/research-complexity/blob/ee3cc7d45d283b7540a2b898c227d09072a387fd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-mixed-menus/split.md) only guaranteed a possibly tiny error at high affine rank.

To prove (2), a product from (1) has one common required affine space and at most $`M=rS`$ forbidden spaces, padding with empty ones. On the uniform cube the absolute signed mass $`|\mathbb E\,\sigma 1_F|`$ of every affine space $F$ is at most $`2^{-n}`$. Indeed, averaging first over $x$ shows that the signed mass against each character $`(-1)^{u\cdot x+v\cdot y}`$ is $`2^{-n}(-1)^{u\cdot v}`$. Multiply the independent equation indicators for $F$ to express it as an average of signed characters. Intersecting with $H$ and dividing by its probability gives the uniform conditional bound $`2^{k-n}`$. The case $M=0$ follows immediately.

Otherwise let $z$ be the fraction of forbidden spaces containing the input. Every power $`z^i`$ is a convex combination of affine indicators, by drawing $i$ indices independently with replacement and intersecting the corresponding spaces. The same holds after multiplying by the indicator of the common required space. Thus a polynomial in $z$ with coefficient sum in absolute value $W$ contributes at most $`2^{k-n}W`$. Apply the next lemma to approximate the indicator of no hits at uniform pointwise error $`\exp(-L)`$. This proves (2), without discarding points of high overlap.

## The coefficient bound for the discrete zero test

For positive integers $M,L$ there is a real polynomial in the **normalized** count $z$, equal to one at zero, of magnitude at most $`\exp(-L)`$ at all other $`z=j/M`$ for $`1\le j\le M`$. Both its degree and the logarithm of its absolute coefficient sum are $`O(\sqrt{ML})`$. The normalization matters to the coefficient sum. The degree order is classical for OR. See [Buhrman et al. and de Wolf, as stated in Sherstov, Theorem 2.7](https://web.cs.ucla.edu/~sherstov/pdf/asymmetry.pdf#page=11). Here we give an explicit derivation with the coefficient bound for use on affine indicators.

Start with $`a=\min(L,M)`$ and

```math
P_0(z)=\prod_{i=1}^{a}(1-Mz/i).
```

This vanishes on the first $a$ positive grid points. Its coefficient sum in absolute value is $`\binom{M+a}{a}`$, with logarithm at most $`a(1+\ln(1+M/a))=O(\sqrt{ML})`$. If $a=M$ stop. Otherwise for each integer $`i\ge0`$ with $`\theta_i=2^i L/M\le1`$ multiply by

```math
\frac{T_{d_i}(1+\theta_i-2z)}{T_{d_i}(1+\theta_i)},\space
\qquad d_i=\lceil 6L/\sqrt{\theta_i}\rceil ,
```

where $`T_j`$ is the Chebyshev polynomial of the first kind. Each factor has magnitude at most one on $[0,1]$. For $`z\ge\theta_i`$ the numerator has magnitude at most one. The denominator is at least $`\exp(6L)/2`$ since $`\cosh\sqrt{\theta}\le1+\theta`$ on $`0\le\theta\le1`$ by the power series. Thus each such factor contributes at most $`\exp(-5L)`$.

For $`j\gt L`$ put $`b=\lfloor\log_2(j/L)\rfloor`$. At least $b+1$ factors have this decay, while

```math
|P_0(j/M)|=\binom{j-1}{L}\le (\exp(1)j/L)^L\le \exp((1+(b+1)\ln2)L).
```

This gives the claimed pointwise bound. The sum of the $`d_i`$ is $`O(\sqrt{ML})`$ by a geometric series. In the coefficient norm the linear argument $`1+\theta_i-2z`$ costs at most four. The recurrence $`T_{j+1}=2xT_j-T_{j-1}`$ bounds the composed norm by $`9^{d_i}`$, and each denominator is at least one. Multiplying completes the proof.
