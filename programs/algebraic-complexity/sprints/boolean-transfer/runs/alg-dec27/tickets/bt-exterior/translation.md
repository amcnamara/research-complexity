# Translation dimension, equality and sharpness

**Separate evidence.** This proof is outside the review of [the earlier exterior calculation at its original revision](https://github.com/amcnamara/research-complexity/blob/da7a3ee3fedc35dc327f750c27d99968164e7f29/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-exterior/exterior.md). The supervisor sent the fresh-variable doubling argument during the translation experiment. I reached the same argument independently just before receiving that message. The prior checkpoint contained the conjecture and test. I credit both routes for doubling and the supervisor for pointing out its immediate top-layer consequence. Here are the full argument, an equality criterion and an asymptotically matching example for lower layers.

## The bounds

For a scalar Boolean function $f$ write $T(f)$ for the binary linear span of all translates $`x\mapsto f(x+u)`$. Its dimension $`r(f)`$ is the rank over $`\mathbb F_2`$ of the matrix with entries $f(x+y)$. Write $P$ for the canonical multilinear polynomial and $`P_d`$ for its degree $d$ layer. Set $`\delta=\deg P`$, using zero for constants. Let $R$ denote full mixed formal derivative dimension, including the polynomial itself.

For every circuit with $g$ binary AND gates, arbitrary XOR, constants and reuse on the whole cube,

```math
 r(f)\le 2^{g+1},\qquad
 r(f)=2^{g+1}\ \Longleftrightarrow\ \delta=g+1.
 \qquad (19)
```

For every $`1\le d\le\delta`$,

```math
 R(P_d)\le(\delta-d+1)r(f)\le(h+1)2^{g+1},
 \qquad h=g+1-d .
 \qquad (20)
```

The first inequality of (20) is valid for every function regardless of its implementation. The factor $h+1$ in the last bound is asymptotically necessary even for a product of affine forms. Neither the evaluation matrix nor a small rank factorization alone is a small formal circuit for the layer. Use the [earlier determinant construction](exterior.md) for the gate count.

## Exact increase for a fresh product

The coordinate difference $`\Delta_i`$ adds a function to its translate by the unit vector at coordinate $i$. On multilinear polynomials this acts as ordinary formal differentiation. Since a unit translation is $`1+\Delta_i`$, the full translation span is also the span of all mixed derivatives of the **whole** polynomial, including order zero. Repeated differences in the same direction vanish.

Take an intermediate function $`F(z,y)=f_0(z)+y f_1(z)`$ in the backwards placeholder elimination and set $`G(z,a,b)=F(z,ab)`$ for **two fresh bits**. Then

```math
 T(G)=T(F)|_{y=ab}\ \oplus\ aT(f_1)\ \oplus\ bT(f_1),\qquad
 r(G)=r(F)+2r(f_1)\le 2r(F).
 \qquad (21)
```

To see the equality, differentiate in any subset of $z$. Using neither fresh coordinate gives the substituted derivatives without a $y$ difference. Using both gives the substituted derivatives with a $y$ difference. Using exactly one gives the two extra summands. Their fresh monomials are disjoint from each other and from the first space, whose only possible fresh monomials are one and $ab$. Substitution is injective here. Equivalently, translating a product adds the two cross terms and a constant multiple of $`f_1`$, which is already in the first space. Finally $`T(f_1)=\Delta_y T(F)`$ is contained in the kernel of the same difference on $T(F)$, giving the inequality by rank-nullity.

Affine pullback cannot increase translation dimension. A translate of a pullback by $`z\mapsto Mz+c`$ is the pullback of a translate by $Mu$. After (21) substitute the actual two affine gate inputs for $a,b$. This includes a repeated port, constants and any dependences among the older variables. Eliminate each gate once starting at the affine output, whose span has dimension at most two. This proves the upper bound in (19) without a degree hypothesis.

## Extracting a layer

Filter $T(f)$ by the subspaces $`T_j`$ of degree at most $j$, with $`T_j=0`$ for $`j\lt0`$. A mixed derivative of order $k$ has degree at most $`\delta-k`$. Project it to degree $d-k$. This is the prescribed derivative of $`P_d`$. The projection kills $`T_{d-k-1}`$, so its image has dimension at most

```math
 \dim T_{\delta-k}-\dim T_{d-k-1}
 =\sum_{j=d-k}^{\delta-k}(\dim T_j-\dim T_{j-1}).
```

Sum over $`0\le k\le d`$. The different images have distinct degrees and each graded piece enters at most $`\delta-d+1`$ times. This proves (20). For the top it gives $`R(P_\delta)\le r(f)`$. On a lower layer the rank can exceed that of all translates, as already seen in the [four-equation flat](space.md#finite-checks).

## Equality in the doubling bound

We give details since testing equality requires more than just counting the differences.

**A leading monomial.** For a function of degree $s$, choose a monomial with support $I$ of size $s$. The $`2^s`$ differences indexed by subsets of $I$ are independent. Restricting to the variables in $I$, the leading part of each such difference is exactly the remaining submonomial. Thus $`r(F)\ge2^s`$, proving one implication of (19). When equality holds, these differences form a basis. The independent linear parts obtained from order $s-1$ span an $s$-space $L$ if $`s\ge1`$. Every order $s-1$ derivative has linear part in $L$, since no combination involving a basis element of higher degree has degree at most one. The top exterior form belongs to $`\bigwedge^s L`$. Indeed contractions by $s-1$ coordinate functionals span all such contractions by multilinearity. In a basis adapted to $L$, a nonzero coefficient involving a name outside $L$ would give a contraction with that component. Consequently the top is a single nonzero wedge of a basis of $L$.

An affine pullback preserving the dimension $`2^s`$ must preserve this top degree. The map on translation spaces must be injective. The $s$ affine witnesses with independent linear parts from $L$ remain independent modulo constants, since the constant one is also in the space. Their top wedge survives. The top of the pullback is obtained by the exterior linear substitution, because any repetition in a product decreases Boolean degree.

**A difference invisible on the top cannot double the span.** Suppose $`r(F)=2^s`$ and $`\deg F=s`$. Using the selected support $I$, identify $T(F)$ with

```math
 A_s=\mathbb F_2[e_i:i\in I]/(e_i^2:i\in I)
```

as vector spaces by sending $Q$ to $`Q(\Delta)F`$. This is an isomorphism by the displayed basis argument. Any coordinate difference commutes with those operators, so in this identification it acts by multiplication by the element corresponding to its value on $F$. If $`\deg\Delta_y F\lt s-1`$ or $`\Delta_y F=0`$, this element has zero constant and zero linear part by the independence of leading parts.

Multiplication by any such element has rank **strictly below half**. Here is a direct proof. Its square vanishes, and we exhibit a kernel vector outside the image. At $s=0$ use one. Write the element at the next step as $`A+e_s B`$, where $A$ still has no constant or linear part and $B$ has no constant. In coefficient pairs the action is

```math
 (u,v)\longmapsto (Au,Bu+Av).
```

By induction take $x$ with $Ax=0$ outside the image of multiplication by $A$. If $Bx=Ay$, then $(x,y)$ is in the kernel and outside the image by its first component. If $Bx$ is outside that image, use $(Bx,0)$, since $ABx=0$ and $`B^2=0`$. This proves the strict inequality.

**Induction through the circuit.** Equality at the end forces equality at the starting affine function, at every fresh doubling and at every affine pullback. A nonconstant affine function has degree one. Suppose the preceding degree is $s$ and its translation dimension is $`2^s`$. By the strict inequality just proved, equality in (21) requires $`\deg f_1=s-1`$. The fresh degree is therefore $s+1$ and its dimension $`2^{s+1}`$. The pullback preserving that dimension also preserves the fresh degree, by the leading monomial argument. Induction gives the other implication of (19).

**A linear test.** On the original gate description, stack the $2g$ affine port forms and the final affine output, ignoring constants. Equality in (19) holds exactly when the placeholder columns have rank $g$ and the full array has row rank $2g+1$. In [the graph expansion (10)](exterior.md#project-first-to-reduce-the-price) only the all-used term can reach degree $g+1$. It requires all placeholder pivots and then $g+1$ independent residual equations. Conversely those ranks give a consistent affine indicator of codimension $g+1$ with nonzero top exterior product. This also covers zero AND gates.

## Near equality on lower layers with few extra variables

Use $`s=g+1`$, $`d=s-h`$. Take a binary matrix with $s$ rows, all $s$ unit columns, and $t$ further columns consisting of sums of two distinct unit vectors, one sum for each of $t$ **disjoint** pairs. The function is the indicator of zero under this linear map. It is a product of $s$ affine forms, costs $s-1$ AND gates and has degree $s$. There are $s+t$ input bits. We claim

```math
 R(P_d)\ge (h+1)2^s\left(1-2^{h+1}(7/8)^t\right).
 \qquad (22)
```

Work on the $s$ output bits of the linear map and let $`\delta_0`$ be their point indicator at zero. In the order $k$ derivative matrix of $`P_d`$, rows are subsets of $k$ input names and columns are subsets of $d-k$ names. Each name represents the difference in the direction of its column. The entry is

```math
 (AB\delta_0)(0)
```

for the row and column products $A,B$ of differences. This follows by taking the full order $d$ derivative at zero on the input side and commuting translation with the linear map. Overlapping names give zero as required. The span of the rows and columns can therefore be tested by taking linear combinations of these operators.

For a set of unit directions $J$ write $`D_J`$ for their product of differences. Each available pair can compress two unit differences into a linear combination of single differences, since

```math
 \Delta_i\Delta_j=\Delta_i+\Delta_j+\Delta_{i+j}
```

where $i+j$ denotes the sum of the two **unit vectors**. Call $J$ good if it contains at least $h$ whole pairs and its complement contains at least $h$ whole pairs. For every $`|J|-h\le k\le |J|`$, realize $`D_J`$ by row combinations of length $k$ by compressing $`|J|-k`$ pairs. Realize $`D_{J^c}`$ by column combinations of length $d-k$ by compressing $`h-(|J|-k)`$ pairs in its complement. There are no repeated names within either combination.

Fix $k$ and use all eligible good sets on the two sides. The resulting matrix has entry $`(D_J D_{K^c}\delta_0)(0)`$. It vanishes unless $`J\subseteq K`$ and is one on the diagonal, since summing all translates of a point indicator gives one. Ordering by cardinality gives full rank. Summing in $k$ therefore counts every good set $h+1$ times.

For a uniform random subset let $X$ count whole pairs in it. Then $`\mathbb E[2^{-X}]=(7/8)^t`$ by independence. The probability of fewer than $h$ whole pairs is at most $`2^h(7/8)^t`$. Apply the same argument to the complement and use a union bound. This proves (22) by counting, with a deterministic construction. For $h=o(s)$ take $`t=8h+\lceil\log_2(s+1)\rceil`$, eventually at most $s/2$. Since $`2(7/8)^8\lt1`$, the relative error tends to zero.

There is a useful exact check with **all** pair columns. At orders $`h\le k\le d-h`$ every set of size $`k\le j\le k+h`$ admits the necessary compressions, since $`j-k\le k`$ and $`s-j-(d-k)\le d-k`$. The same triangular argument gives at least $`\sum_{j=k}^{k+h}\binom sj`$. This is also the upper bound from the filtration, because the translation space here is every function of the $s$ independent output bits of the map. Its degree filtration agrees with theirs by restriction to the unit columns. Complementing the indices in the filtration sum gives exactly the claimed binomial interval.

## Verification

[Translate.lean](Translate.lean) checks expansion of a translated fresh product, the square-zero linear rank bound and the kernel witness induction step. In Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and trust zero, `fresh` uses `propext`. The other two report `propext`, `Classical.choice` and `Quot.sound`. Identification of the spaces and their filtrations, the equality proof and the rank estimates are hand arguments.

Run `python3 -B translate.py` in this directory. [The script](translate.py) uses [space.py](space.py) and [exterior.py](exterior.py). It checks (21) directly from the translation matrices of all 65,536 four-input truth tables. The equality test runs on all 66,067 patterns through four gates with separate fresh primary coordinates at each port and at the output. With $i$ later gates a placeholder column has $2i+1$ possible coordinates and must avoid the $`2^i`$ vectors in the span already selected for later columns. This gives the tested count $`\prod_{i=0}^{g-1}(2^{2i+1}-2^i)`$. A further 700 seeded circuits with input identifications check ranks by two representations and compare the two linear tests. There are 94 disjoint-pair bound checks and 36 exact central-rank comparisons with all pair columns.
