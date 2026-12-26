# Signed recombinations of scalar path sums

**COINS · cr-switch · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate.** Even exponentially permissive pointwise approximation can require exponentially many scalar complex path sums. Allow arbitrary real linear combinations of their real and imaginary parts **before squaring**, with unlimited cancellation. The local coefficients may depend on the full instance. The proof does not impose an all-input norm identity. It gives a test on **arbitrary** targets as well, involving how much of their squared norm uses local functions outside a four-dimensional space. The extra rank assumption needed for a size bound fails for general trees.

## One pair

Put $`T=\{1,2,4\}`$, with nine symbols $`(x,y)\in T^2`$ per site. Use

```math
g(x,y)=1+x^2+y^2+2x^2y^2,\qquad
p(x,y)=g(x,y)/1017,\qquad
W=\mathrm{span}_{\mathbb C}\{1,x,y,xy\}\subset\mathbb C^9 .
```

Write $X$ for measurement in the nine-symbol basis, so a unit vector $v$ gives probabilities $`|v_{xy}|^2`$. Define $`\Delta=10^{-6}`$. Every unit vector in $W$ gives a law at $`\ell_1`$ distance at least $`\Delta`$ from $p$.

Indeed scale by $`\sqrt{1017}`$ and write the resulting complex polynomial as $`a+bx+cy+dxy`$, viewing the coefficients as real planar vectors. If the distance were smaller, the sum of absolute errors of the squared modulus against $g$ on the grid would be below $`1017\Delta`$. In each coordinate the three degree-two cardinal polynomials $`(t-u)(t-v)/((w-u)(w-v))`$, where $`\{u,v,w\}=T`$, have coefficients of absolute value at most three. Thus **every coefficient** of the squared modulus differs from the desired coefficient by less than $`9\cdot1017\Delta\lt 1/100`$.

Write $`A,B,C,D`$ for the four squared lengths and $`T_0,H,J,V`$ for the dot products $`a\cdot b,a\cdot d,b\cdot d,b\cdot c`$. The four squared lengths are within $`1/100`$ of $`1,1,1,2`$. From the coefficients of $`x,x^2y,xy`$, respectively, the absolute values of $`T_0,J,H+V`$ are below $`1/100`$. But $`2|V|\le B+C`$, so $`|H|\le1.02`$. The planar Gram identity gives

```math
(AB-T_0^2)D=BH^2-2T_0HJ+AJ^2 .
```

The left side is at least $`0.98\cdot1.99`$ and the right side is below $`1.1`$, a contradiction.

For any pure unit vector $v$ in the full nine-dimensional space we therefore have

```math
\Delta\le \lVert X(v)-p\rVert_1+2\sqrt{\langle v,(I-\Pi_W)v\rangle}, \qquad (18)
```

where $`\Pi_W`$ is orthogonal projection. Project and renormalize. The trace norm difference of the two pure states is twice the norm of the discarded part. Measurement is contractive. For zero projection the bound is automatic.

## Many pairs and one vector

Consider **any** unit vector $`\psi`$ on $h$ nine-dimensional sites and an arbitrary finite output register. It can be the array of values of a proposed list of amplitudes divided by its Euclidean norm over all words and outputs. In that application the following use of entropy is a mathematical rank argument. No measurement operation or information cost is added to the circuit model.

Let $P_X$ be the joint law of measuring $X$ on all sites and ignoring the output. Put

```math
D_X=D(P_X\Vert p^{\otimes h}),\qquad
d_i=\langle\psi,(I-\Pi_W)_i\psi\rangle,\qquad
\bar d=\frac1h\sum_i d_i.
```

Use natural logarithms and unhalved trace norms. Let $`s_k`$ be the mean von Neumann entropy $`S(A)`$ of the reduction to a uniformly chosen set $A$ of $k$ sites, excluding the output. It is bounded by the mean log matrix rank of the amplitude array across that grouping with outputs on the other side, by the Schmidt decomposition. In particular $`s_0=0`$.

**Claim.** For $`1\le l\le h`$,

```math
\Delta\le 2\sqrt{\bar d}
 +\sqrt{\frac{2(D_X+s_{l-1})}{h-l+1}}
 +4\sqrt{17}\left(\frac{2s_l}{l}\right)^{1/4}. \qquad (19)
```

We give the proof because the sites can be arbitrarily entangled and the corrections can have either sign. Two different measurements will be used in the estimates. They need not be performed simultaneously.

### How well the other sites can predict a symbol

For any $A$ and $`i\notin A`$ let

```math
b(i,A)=D(\rho_{X_i A}\Vert p\otimes\rho_A)
=D(P_{X_i}\Vert p)+I(X_i:A).
```

Here only $i$ has been measured, with $A$ kept as a quantum system. Write $U$ for the sites outside $A$. Measuring all of $U$ keeps each marginal used above. Conditional entropy subadditivity gives

```math
\begin{aligned}
\sum_{i\in U} b(i,A)
&\le D(P_{X_U}\Vert p^{\otimes |U|})+I(X_U:A)\\[0pt]
&\le D_X+ S(A). \qquad (20)
\end{aligned}
```

For the first step the cross entropy terms are additive and $`\sum_i S(X_i\mid A)\ge S(X_U\mid A)`$. For the second, discarding classical coordinates reduces relative entropy, and the mutual information of a classical label with $A$ is $`S(A)`$ minus a nonnegative mean conditional entropy. Independence of the actual outcomes is unnecessary.

### What a small entropy drop implies

Use a rank-one measurement $Z$ in dimension nine. Take the nine basis projectors and for every $`j\lt k`$ the projectors on

```math
(e_j\pm e_k)/\sqrt2,\qquad
(e_j\pm\mathrm i e_k)/\sqrt2 .
```

Divide all effects by 17. They sum to identity. For any Hermitian block array $K$ with an arbitrary second register $R$,

```math
\lVert K\rVert_1\le17\lVert(Z\otimes\mathrm{id}_R)(K)\rVert_1 . \qquad (21)
```

The outcome blocks recover each diagonal block after multiplying by 17. The two differences for a pair recover the sum and the imaginary multiple of the difference of $`K_{jk},K_{kj}`$ with the same multiplier. Thus $`2\lVert K_{jk}\rVert_1`$ is at most 17 times the sum of the four outcome norms. Add the diagonal bounds and the bounds on the two off-diagonal blocks per pair, using the triangle inequality.

Fix an ordered list of $l$ distinct sites, with underlying set $L$. At a position $i$ of this list let $`A=L\setminus\{i\}`$, and let $R$ contain all sites outside $L$ **and the output**. Measure the preceding sites with $Z$, keeping their history $u$. Conditional on $u$ of positive probability, the state on $i$, the unmeasured part of $A$ and $R$ is pure because these measurements have rank one. In this conditional state put

```math
q_u=I(Z_i:R),\qquad
\eta_u=\lVert\rho_{iR}-\rho_i\otimes\rho_R\rVert_1
\le 17\sqrt{2q_u}. \qquad (22)
```

This is (21) followed by quantum Pinsker. Here $`q_u`$ is the entropy drop of $R$ in expectation on measuring site $i$ with $Z$.

Instead of taking that next measurement, consider what one could do on the unmeasured part of $A$ to learn about $X_i$. Enlarge this purifying space by a pure ancilla as needed. Purify $`\rho_i\otimes\rho_R`$ separately on its two factors. By Uhlmann's theorem and the fidelity inequalities one can rotate the purifying space so the actual conditional purification is within trace norm $`2\sqrt{\eta_u}`$ of that ideal purification. Indeed the overlap can be at least $`1-\eta_u/2`$. In the ideal purification, measuring the purifying factor of $i$ in a Schmidt basis gives an ensemble of pure states of $i$, with average $`\rho_i`$. Use the corresponding measurement on the actual purifying space, with outcome $B$. The choice can depend on $u$.

In the ideal ensemble the distance of the joint law of $`X_i,B`$ from $p$ times its $B$ marginal is the mean of the conditional distances from $p$. Average (18) and use concavity of the square root. Replacing the ideal law and its marginal by the actual ones costs at most $`4\sqrt{\eta_u}`$ in total. Thus, with $`d_{i,u}`$ the conditional projection loss,

```math
\Delta\le 2\sqrt{d_{i,u}}+
\lVert P_{X_i B\mid u}-p\otimes P_{B\mid u}\rVert_1
+4\sqrt{\eta_u}.
```

The whole procedure producing $`(u,B)`$ acts only on $A$ and a fresh ancilla. Its average middle term is exactly the distance for the joint outcome including $u$, hence at most $`\sqrt{2b(i,A)}`$ by data processing and Pinsker. The average of $`d_{i,u}`$ is $`d_i`$. By (22) and concavity,

```math
\Delta\le 2\sqrt{d_i}+\sqrt{2b(i,A)}
+4\sqrt{17}\left(2\mathbb E_u q_u\right)^{1/4}. \qquad (23)
```

For each position the measurement producing $B$ is used only in this comparison. Along the calculation of the entropy drops we always continue with $Z$. Summing the expected drops over the list costs at most the initial $`S(R)=S(L)`$ by purity and telescoping. Now choose the ordered list uniformly and take a uniform position. Then $i$ is uniform, and $A$ is uniform of size $`l-1`$ with $i$ uniform outside it conditionally. Average (23), apply (20) and use concavity. This proves (19).

The background facts used here are standard. See Watrous, [The Theory of Quantum Information, Theorems 3.22 and 3.33](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=29) for fidelity, and [Theorems 5.35, 5.36, 5.38 and the classical ensemble identity in Chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf#page=31) for data processing, strong subadditivity, Pinsker and the entropy drop. Logarithms have been converted to nats.

Take $`l=\lceil h/2\rceil`$ and $`c=(\Delta/100)^4=10^{-32}`$. If $`D_X\le ch`$, then

```math
\bar d\gt c\quad\text{or}\quad
\max(s_{l-1},s_l)\gt ch. \qquad (24)
```

Otherwise the right side of (19) would be at most $`2\sqrt c+\sqrt{8c}+4\sqrt{17}(4c)^{1/4}\lt\Delta`$. The constants are deliberately loose. In the second alternative at least one grouping has amplitude matrix rank greater than $`\exp(ch)`$. In the first alternative the expected number of sites outside $W$ under simultaneous orthogonal tests $`\{\Pi_W,I-\Pi_W\}`$ exceeds $`ch`$, since this expectation is $`\sum_i d_i`$. In particular using only terms with defects on $`o(h)`$ sites each cannot attain that alternative, even if their exceptional locations differ and they cancel. Indeed the subspaces defined by the exact sets of failures are mutually orthogonal.

## An actual positive slice of the switch family

Make $`3h-1`$ stretches of two data bits each and keep every independent switch in the source. Both boundaries are ones. Pin switches to identity within stretches and $M$ between stretches. As in [the coefficient expansion](link.md#the-extra-assumption-and-the-result) at `56b972c0ee379624a0b86730288326bba0043a5f` each stretch contributes $`\mathrm{diag}(1,t^2)`$. Group the stretches as

```math
x_1,y_1,u_1,\ x_2,y_2,u_2,\ \ldots,\ u_{h-1},x_h,y_h .
```

For $`x_j,y_j`$ use two binary factors $`1,2`$ for $t$, allowing $`T=\{1,2,4\}`$. For $`u_j`$ use choices $`1,\lambda`$ then $`1,2`$, where $`\lambda=2^{-16h}`$. In each case a factor $a$ is implemented by $`\mathrm{diag}(1,a^2)`$. Use a fixed data encoding for each value when duplicated. All tables use strictly positive diagonal entries.

Let $`G=\prod_j g(x_j,y_j)`$ and $P$ denote the source with these pinned switches. Expanding over the state at the separating stretches gives

```math
G\le P(x,y,u)\le G\prod_{j=1}^{h-1}(1+4u_j^2). \qquad (25)
```

Indeed setting all separating states zero gives $G$. Changing a separator to state one costs $`u_j^2`$ and multiplies each of its two incident links by at most two. The neighbors are pair stretches. These bounds need no limit or conditioning on a hidden state in the target.

Take any target with weight $Q$ between $`P/\Lambda`$ and $`\Lambda P`$, $`1\le\Lambda\le\exp(ch/8)`$. Include the exact case. **On the actual words** $`u_j=\lambda`$, normalize its amplitude array over the $`9^h`$ choices and outputs. Its measured probabilities are $Q$ divided by the sum of $Q$ on those words. By (25) their ratio to $`p^{\otimes h}`$ is at most $`\Lambda^2(1+4\lambda^2)^{h-1}`$. Hence $`D_X\le ch`$ for all sufficiently large $h$. Formula (24) applies without any path or tree hypothesis on these amplitudes.

For example, allow a signed sum of $m$ vector terms. Each term may choose up to $b$ sites of its own and use an **arbitrary vector function** of their symbols. Multiply this by one scalar function in $W$ on each other site. Complex terms and real parts cost at most a factor two in the count. Each term lies in the direct sum of the subspaces with at most $b$ failures. Its matrix rank on any grouping is at most $`9^b`$ by expanding the exceptional symbols into indicators, keeping the output on the complement side. For $`b\le ch`$, (24) therefore implies

```math
2m\cdot 9^b\gt \exp(ch). \qquad (26)
```

Thus even unrestricted signed recombination with $`b=o(h)`$ pair corrections per term needs exponentially many terms. This conclusion charges explicit terms. A compact network generating a sum over exponentially many terms need not have that cost.

## Arbitrary coherent combinations of local scalar path sums

A different restriction, on the original stretch sequence, is closer to the path proposal. Give the target $m$ complex scalar path sums, each of the form

```math
f_a(t)=\sum_{z\in\{0,1\}^{3h-1}}
c_{a,0}(z_1)\left(\prod_{j=1}^{3h-2} c_{a,j}(z_j,z_{j+1})\right)
c_{a,*}(z_{3h-1})\prod_{j=1}^{3h-1}t_j^{z_j}. \qquad (27)
```

Allow arbitrary complex coefficients for each position, each summand and each pinned switch pattern. The coefficients can absorb the link weights and need not have prescribed magnitudes or phases. All dependence on the data at fixed switches is through the displayed powers. Take any fixed real linear map of the real and imaginary parts into any vector of real outputs $F$. Count only used scalar sums. Equivalently one may use any positive semidefinite quadratic form in those real and imaginary parts for $Q$. This permits cancellation across the sums inside each square and arbitrary shared readout. A single sum itself already includes every binary path.

**Claim.** Even at the stated distortion and with arbitrary cancellation, $`2m\gt\exp(ch)`$ for sufficiently large $h$. This costs exponentially many inputs to an explicit readout, irrespective of its target tree. It is a restriction on the decomposition, with no assertion that arbitrary small circuits supply such a readout.

First, $`Q=\lVert F\rVert^2`$ has degree at most two in each separator variable. For exact equality with $P$, interpolation from $`\{\lambda,1,2\}`$ in the separators permits evaluating at all zeros. For the approximation we bound the extrapolation error. The univariate weights for evaluation at zero are

```math
w_\lambda=\frac{2}{(1-\lambda)(2-\lambda)},\qquad
w_1=\frac{-2\lambda}{1-\lambda},\qquad
w_2=\frac{\lambda}{2-\lambda}.
```

They satisfy $`1\le w_\lambda\le 1+4\lambda`$, $`|w_1|\le3\lambda`$, $`w_2\le\lambda`$. The sum of $`|w_u|(1+4u^2)`$ is at most $`1+40\lambda`$, and its first term is at least one. So using (25), the contribution in absolute value from **all** choices except the all-$`\lambda`$ choice is at most

```math
\Lambda G((1+40\lambda)^{h-1}-1)\le80h\lambda\Lambda G\le G/(4\Lambda)
```

for sufficiently large $h$, since $`\Lambda\le2^h`$ and $`\lambda=2^{-16h}`$. The leading choice contributes at least $`G/\Lambda`$. The absolute sum including that choice is at most $`2\Lambda G`$. Consequently $`Q(x,y,0)`$ lies between $`G/(2\Lambda)`$ and $`2\Lambda G`$. On normalizing the extrapolated amplitude array by the square root of its summed weight, the divergence bound needed in (24) holds since $`\log(4\Lambda^2)\le ch`$ eventually.

At all zeros, each surviving path in (27) has separating states zero. The remaining scalar sum **factors over the pairs**. For each pair it is a bilinear polynomial in $`x_j,y_j`$ including its two boundary links where present. Hence the normalized array is in $W$ at every site. Each scalar product term has rank one or zero across **every** grouping of pairs. Passing to real and imaginary parts gives at most two complex product terms per sum, using the conjugate term as well. Applying the linear map merely attaches output vectors. Now (24) forces the claimed rank and count. There is no bound on the size of the coefficients or their cancellations in this argument.

Zero separators were used only in a polynomial deduction from the permitted input values. In particular one cannot set them to zero for general amplitude tables, even when the weight is exactly $P$ on all actual inputs.

## Why this extra cost is avoidable

**Same instance with every switch.** The menu of nonzero entries of the constructed source has constant cardinality independent of $h$, even though one value varies with $h$. The [occupied-direction theorem](../cr-words/ratios.md#counting-directions-without-a-magnitude-bound) at `8b6d0ca50bb5abd4022065a69bf398527d230ee3` gives polynomial-size exact compatible real squares on the full input. Indeed every maximum path value is a product of menu entries with polynomially many count tuples. Alternatively sums of log ratios in this example occupy only a polynomial interval. Neither (27) nor small ranks on arbitrary groupings follow from small size on the chosen common tree. The exponential price in (27) includes the final wiring of the used distinct scalar sums if presented explicitly, even if intermediate arithmetic is shared. There is no comparable implication for an implicit expansion of a small circuit.

**A control on the rank step.** On $G$ alone, take the quaternion with coordinates

```math
(1-xy,\ x+y,\ xy,\ 0)
```

at each site. It has squared norm $g$. The ordered product has squared norm $G$, has four real outputs, is in $W$ at every site, and has chronological width four across pair boundaries. Multiplication by each local quaternion is linear in the old four coordinates, with constant-size tables inside a pair. The explicit real squares and their sum therefore cost $`O(h)`$ edges. Formula (24) nevertheless forces high rank on other groupings. Cutting every other site can cross linearly many edges of a chronological tree. Quaternion products across the sites do not in general factor into one scalar product per coordinate. This control concerns the separated product $G$, with no claim that it solves the coupled switch instance.

The [fixed-link theorem](link.md) prices a different rule, square matrix transport preserving norms on **every** incoming vector, including noncommuting maps. Here the coherent scalar list need only work on the given data and output vector. Conversely its coefficients must factor as specified in (27). Neither argument extracts these hypotheses from the edge budget of a general target. Compared with the [cancellation test for deterministic terms](../cr-range/trees.md#consequences-for-small-representations) at `c9647d76fff5111c99af4503c81afec4ef53f136`, (27) handles arbitrarily large cancellation at the cost of controlling the local data features.

## Prior work and verification

[De las Cuevas and Netzer, Proposition 54](https://arxiv.org/pdf/1907.03664v2#page=15) bound entanglement of purification in terms of purification rank for a given bipartite state. [De las Cuevas et al., Result 4](https://arxiv.org/pdf/1308.1914v3#page=6) give a purification construction using sums of squares. Here the classical product law by itself has a trivial product amplitude. The new restriction in (19) concerns a simultaneous local subspace test and entropy on random groupings of the **same** amplitude array. The derivation and applications are hand proofs awaiting independent review. No priority claim is made.

[Pair.lean](Pair.lean) checks the planar identity and polarization and proves the contradiction from the specified coefficient tolerances. Use the [pinned Lean command](cuts.md#verification-and-a-finite-failure-of-extension) with `Pair.lean`. All three reports at trust zero list only `propext`, `Classical.choice` and `Quot.sound`. No quantum entropy or steering step has been formalized.

Run `python3 -B pair.py` here. [The exact controls](pair.py) verify the local interpolation constants, 243 and 6,561 positive grid evaluations with two and three pairs, (25), and extrapolation including the off-leading absolute contribution bound. With two, four and six quaternion sites the rank across the alternating grouping was respectively 3, 9 and 27. Three evaluation rows span the quaternion site factors. These finite computations check the product example and algebra, with no numerical inference about the asymptotic entropy bound.
