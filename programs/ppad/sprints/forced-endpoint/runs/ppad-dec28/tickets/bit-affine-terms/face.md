# Exact prices on a quadratic face of locality-two descriptions

**MASS · candidate.** The previous [wiring parity](https://github.com/amcnamara/research-complexity/blob/77d71c52ed51a82868366351b5d57d7dd562aa7a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-merged-terms/result.md) is a single affine indicator. Changing only the fixed initialization bits makes the minimum real mass exponential in the printed length $N$, even with pointwise error bounded by any fixed $`\eta\lt1/2`$. Here are the exact minima on that new face. A face means a subcube obtained by fixing printed bits. All its points are promised, with both possible answers present.

## Models

For a promised set of descriptions of one length, fix one real sum of indicators $`[Az=b]`$. Each term can use its own consistent system of affine equations over $`\mathbb F_2`$ on the entire printed string $z$. Allow all ranks, including zero, unlimited support, arbitrary signs and precision, no extra variables and no randomness. Price the sum of the absolute coefficients after collection. The **paid** price charges the constant like any other term. The **free** price permits one uncharged real constant. Require pointwise absolute error at most $`0\le\eta\le1/2`$ on both promised sides. Values outside the tested set are unrestricted reals. Minima exist by finiteness of the dictionary, feasibility by singleton indicators and compactness at bounded cost (an offset is bounded by evaluating at one promised point).

Restricting to a face pulls each system back to one system or zero. A system on the free bits extends as written. Consequently the optimum for testing only that face equals the optimum on its parameter cube. Either optimum is a lower bound for the complete promise. Even a prescribed Boolean completion cannot lower this zero-error bound.

## A face with a small circuit

Use the [mutual-edge and source conventions](../../../../../../CONTROL.md) with binary fixed-width names. In the [checked prefix construction](https://github.com/amcnamara/research-complexity/blob/77d71c52ed51a82868366351b5d57d7dd562aa7a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-merged-terms/Wiring.lean), the initialization $c$ is an arbitrary Boolean array. Choose even $`d\ge2`$, $`U=2^d`$, and $`h\ge1`$ addresses. For a $d$-bit address $a$, take

```math
c(a)=\bigoplus_{i=1}^{d/2}a_{2i-1}a_{2i}.
```

For clarity the following are the entire maps. Use $`T=U+1+2h`$ cells of three bits each, with progress, value and temporary coordinates. Put the final value coordinate first. Give the first $U$ value coordinates, in order, the names $`U,\ldots,2U-1`$. Let $`z_a`$ denote the value at index $a$ among those coordinates. Write $`(p,z,w)`$ for the input cell immediately preceding the output cell, taking $`(1,0,0)`$ before the first. In order, the successor writes

1. $`(p,p\land c(i),0)`$ in cell $`0\le i\lt U`$,
2. one reset cell $`(p,0,0)`$,
3. for each address $`a_j`$, two cells $`(p,z,p\land z_{a_j})`$ then $`(p,z\oplus w,0)`$, using the respective preceding input cells.

The predecessor retains each input cell when the next progress bit is one, and writes zeros otherwise, including at the very end. Each output reads at most two coordinates. The only varying printed bits are the $d$ low name bits of each $`U+a_j`$. They vary independently. There are no duplicate inputs to a gate and a fixed order of names can be kept even if sorted order is required, since all progress names are outside the reserved interval.

For a mutual tail $`u=P(S(u))`$, the last cell is zero. A zero progress bit forces its cell to zero and a one requires an active predecessor cell or the initial sentinel. The active cells therefore form a proper prefix and are forced in order, since every addressed cell is earlier. Each such prefix advances to the next with exactly the computed values and zeros elsewhere. The predecessor removes its last active cell. These are all mutual edges. Zero is a valid source with predecessor zero, and the full word is the only other endpoint. This is also the scope of the edge and running-value lemmas in the pinned Lean file, with the finite words zero-padded.

The answer on these $`2r=dh`$ free bits grouped by odd and even positions is

```math
f(x,y)=x\cdot y\bmod 2,\qquad x,y\in\mathbb F_2^r,\qquad t=2^r.
```

There is a uniform circuit of $r$ ANDs and $`r-1`$ XORs on the exposed bits. Taking $h=U$ gives $`m=9U+3`$ vertex bits and $`2r=\Theta(N)`$, including both maps and all their wiring. For any larger required dimension choose the largest such power of four $U$ that fits and fill unused output coordinates in both maps with zero. Mutuality forces both ends zero there, preserving the order of growth. The entire construction is deterministic and polynomial in printed length.

## Exact optima

Define three densities

```math
P=\frac{t+2}{4(t-1)},\qquad Q=\frac{t-2}{4(t+1)},\qquad B=\frac{2}{t+1}.
```

Here $P$ is a number, separate from the predecessor map above. On the face the free price is

```math
C_{\rm free}(\eta)=\frac{1-2\eta}{\max(B,P-Q)} .
\qquad (1)
```

The paid price is

```math
\begin{aligned}
C_{\rm paid}(\eta)&=\max\{(1-\eta)R_0-\eta L_0,\ (1-\eta)R_1-\eta L_1\},\\[0pt]
(R_0,L_0)&=\left(\frac{(t-1)(t+2)}{2t},\frac{(t+1)(t-2)}{2t}\right),\\[0pt]
(R_1,L_1)&=\left(\frac{(t-1)(t+6)}{2(t+2)},\frac{t+1}{2}\right).
\end{aligned}
\qquad (2)
```

At zero error and $`t\ge4`$ the minima are $`(t+1)/2`$ and $`(t-1)(t+6)/(2(t+2))`$ respectively. At $t=2$ both exact minima are one. On the earlier nonconstant parity face the two prices are just $`1-2\eta`$ and $`1-\eta`$. Use the parity indicator scaled by $`1-2\eta`$ and an offset $`\eta`$. The difference on two opposite points gives the free lower bound and evaluation at a one gives the paid bound.

## A test covering every affine system

Write $`s=(-1)^f`$. There are $`n_1=t(t-1)/2`$ red points and $`n_0=t(t+1)/2`$ blue points, by summing $s$ first over $y$. For any nonempty affine space $A$ of codimension $k$ put

```math
u=|A|/t^2=2^{-k},\qquad v=t^{-1}\sum_{z\in A}s(z).
```

The following short list is enough for all ranks.

```math
|v|\le tu,\quad -1/2\le v\le1,\quad
k=0\ \Longrightarrow\ v=1,\quad k=1\ \Longrightarrow\ v\ge0.
\qquad (3)
```

The counting bound is immediate. For $`A=a+V`$, its indicator is the average over $`\xi\in V^\perp`$ of $`(-1)^{\xi\cdot(z+a)}`$, by character cancellation. The sum of $`s(z)(-1)^{\xi\cdot z}`$ is $`t(-1)^{f(\xi)}`$, by summing over one half of the variables. Thus $v$ is the mean sign of a quadratic with zero constant on $`V^\perp`$. This gives the claims for ranks zero and one. A linear polynomial gives mean zero or one. Otherwise some translate changes the polynomial by a nonconstant affine function, since a nonzero polar form has a nonzero row. Exactly half the terms then change sign, and those terms cancel in pairs under the translation. This proves (3).

For the free price, the difference of the red and blue conditional means of $`[z\in A]`$ is

```math
\frac{2t}{t^2-1}(u-v).
```

Here $`v-u\le1-1/t`$ by $`v\le\min(1,tu)`$, and $`u-v\le3/4`$ by separating ranks zero, one and at least two. After multiplication the respective bounds are $B$ and $P-Q$. The desired approximant has red minus blue mean at least $`1-2\eta`$.

For the paid price, use the following linear functionals, specified by their values on indicators. Equivalently extend $u$ and $v$ by replacing the indicator in the sums with the argument.

```math
D_0=2u-v,\qquad D_1=\frac{2tu-(t+4)v}{t+2}.
```

Both have absolute value at most one on every term. For the upper bounds substitute $`(1,1)`$ at rank zero, use $`u=1/2,v\ge0`$ at rank one and $`u\le1/4,v\ge-1/2`$ thereafter. For the lower bounds $`D_0\ge-1`$ is immediate and $`2tu-(t+4)v\ge-(t+2)v\ge-(t+2)`$. On an arbitrary function the two functionals are exactly $`R_i`$ times its red mean minus $`L_i`$ times its blue mean. The triangle inequality gives (2) as a lower bound regardless of cancellation.

## Matching representations

The affine symmetries preserving $f$ act transitively on each colour. For two points of the same colour let $w$ be their difference. The map

```math
z\longmapsto z+(1+f(z)+f(z+w))w
```

is affine, since the expression in parentheses has degree at most one. It swaps the given points, is an involution and preserves $f$, since it interchanges a pair exactly when both colours agree.

Average the indicators of all images of a fixed flat under this finite symmetry group, with multiplicities. This costs at most one and gives the two conditional densities as its red and blue values. The flat $x=0$ yields the vector $`Z=(0,B)`$. The flat $`x_1=y_1=1`$ has size $`t^2/4`$ and sign sum $`-t/2`$, giving $`C=(P,Q)`$. These averages are actual finite sums of admissible terms in the same input variables.

With a free offset use the larger red-minus-blue difference of $-Z$ and $C$, scaling and translating to get $`(1-\eta,\eta)`$. With a paid offset use the following representations of that vector.

* If $`\eta\le Q/(P+Q)`$, take $`(1-\eta)C/P`$ and subtract $`((1-\eta)Q/P-\eta)Z/B`$. Both magnitudes are nonnegative. Their sum is the second quantity in (2).
* Otherwise set $`a=(1-2\eta)/(P-Q)`$. Take $`aC+(\eta-aQ)(1,1)`$ with nonnegative coefficients, of total cost the first quantity in (2).

This proves both optimality formulas, including the transition and the one-pair case. No bound on the number of terms in the orbit averages is needed.

## Checks and prior work

[flats.py](flats.py) enumerates all affine spaces in dimensions two, four and six by reduced bases. It checks the counts by dimension, both paid tests, the free difference bound, the involutions and the two upper constructions, using rational arithmetic. The formulas and the general argument are hand proofs.

[Cheung, Hatami, Zhao and Zilberstein, Discrete Analysis 2024, v1 Remark 4](https://arxiv.org/pdf/2409.10634v1#page=3) already give the exponential Fourier algebra norm of this quadratic. Its approximation obstruction at fixed error also follows directly by correlation with its sign. The exact prices (1) and (2) account for arbitrary real coefficients of affine indicators, the constant convention and the printed promise embedding. [Braulov, Filmus and Smal, v1, pp. 3–5](https://arxiv.org/pdf/2612.37676v1#page=3) discuss affine Hitting in the context of refutations. No clause weakening or partition condition is imposed here. Priority remains open.
