# One extension family for all three patterns

## The observations

Use the [synthetic sparse-board protocol](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/boards.md#what-is-observed-and-charged). At most $n$ addresses among $`M=4^n`$ are marked. Membership probes are the only access to the marks. Deterministic preparation prints two questions before either answer. Each asks for positivity of the literal right charge, with the [exterior, agreement, radius and actual face promises](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#geometry-and-signs) on every placement. Both signs and weights may be completely redesigned. Charge the two full prints, headers, address wires and any supplied full faces. A valid supplied face can always be checked by its address and three labels. Threshold bits must work with **any** such face. Preparation pays for supplying them, with no outside information via the choices. Only the two bits are returned. Decoding can use the entire setup and probe again. All physical gates and observed data may be shared.

Let $`q_0`$ bound membership probes at either padded face address, including setup, supply, validity, labels, orientation and half. Invalid addresses contribute zero and each actual address has one padding. Let $Q$ cover the probes in preparation on the empty input and all four clocked empty-input continuation branches together. Write $`H_i(X)`$ for the unsigned number of full faces, including both halves and all cancellations. Bound both by $H$. For $`q_0,Q=2^{o(n)}`$ and $`\ln H=O(n^{3/5})`$, the [common restriction argument](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tradeoff.md#from-observations-to-a-fixed-cube) applies. With $`\epsilon=nq_0/(M-n)`$, a uniform top set $A$ of $n$ addresses fails with probability at most

```math
 nQ/M+\frac{\epsilon}{1-\epsilon}\mathbb E(H_1(A)+H_2(A))=o(1).
```

Indeed avoid the setup and branch probes. For each nonzero inspection leaf, conditional on containing its required positives, the top set meets a required negative with probability at most $`\epsilon`$. Thus the expected number of leaves spoiled this way is at most $`\epsilon/(1-\epsilon)`$ times the expected number firing. Sum over the actual two inspections on the **same** top set. On success the decoder is one fixed table. Both normalized scores $`2d_i-1`$, for right charges $`d_i`$, are integer sums of at most $`H_i(A)`$ signed membership monomials, since left charges are $`1-d_i`$ and the surviving negative tests are automatic.

Keep any such cube. Write $`\|\cdot\|_{\rm coef}`$ for the sum of absolute multilinear coefficients in $`[U\subseteq X]`$. Products take unions and fixing coordinates only deletes or merges terms. Constant decoding fails exact parity. A projection or XOR up to complements costs $`H^2\ge3^n`$ by applying the [single-score test](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tradeoff.md#normalizing-before-multiplying) to an individual score or their product. Orient every remaining table so the exceptional pair is $`(+,+)`$. Denote the resulting scores by $f,g$ and the exceptional parity by $`\chi=+1`$. In the even-accepting orientation $`\chi=(-1)^{|X|}`$. For the other orientation interchange parity classes throughout. Thus $`f,g\ge1`$ on the exceptional class. On its complement the positive tests among $`f,g,fg`$ pick out respectively $`(+,-),(-,+),(-,-)`$, exactly one per input.

## Bases, samples and quantifiers

Fix **any** base $`X\subset A`$ and reserve $`V\subset A\setminus X`$ of size $q$. The family consists of $`X\cup Y`$ with $`Y\subseteq V`$ and $`|Y|\le m`$. In the [repair argument](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/layers.md#finding-many-negative-odd-answers-together), $`q=\Theta(n)`$, $`m=\lfloor c n/\lfloor n^{11/40}\rfloor\rfloor=\Theta(n^{29/40})`$, with a small positive constant $c$. There $X$ included all the fixed marks and one chosen set from a disjoint pool. Its signed sample was already large on **every** extension of that one base. The results below are deterministic on each good cube. They hold simultaneously for every such $X,V$, including all choices by that sample, or by a different sample chosen after seeing the scores. A sample used to select a family can be arbitrary. Sampling **within** the family is specified below.

Arrange any $`mb\le q`$ of the reserved addresses into $m$ disjoint groups of size $`b\ge2`$. Independently in each group choose no mark with probability one half, and otherwise choose one of its addresses uniformly. Denote this probability law by $\mu$. This is an analytic test with no additional observation by either board. The chosen inputs all belong to the stated family. Even the partition can depend on the entire pair of scores.

## Squared tests of arbitrary coefficients

Give a function $p$ group degree at most $t$ if it is a sum of functions each depending on at most $t$ groups. Equivalently it is the restriction of an ordinary membership polynomial of degree at most $t$, since within one group the empty indicator is one minus the sum of the marked indicators. Put $`z=1/(2b-1)`$. For any real score $F$ on the reserved bits,

```math
 \boxed{\quad |\mathbb E_\mu\chi F p^2|
    \le \|F\|_{\rm coef}\, z^{m-2t}\mathbb E_\mu p^2 .\quad}    \qquad (1)
```

There is no bound on the coefficients of $p$. The exponent pays twice its **group degree**, even when there are many possible addresses in a group.

Work in the real inner product of one group with its given probabilities. Let $D$ fix constants and act by $z$ on their orthogonal complement. Let $C$ multiply by the parity of the group. The normalized constant and the centered unit vector given by its parity are swapped by $C$. On the remaining subspace, functions vanish at the empty outcome and $C$ acts as minus the identity. Consequently $`DCD`$ has norm $z$. If a monomial requires a particular mark in this group, parity times its indicator acts instead as minus the orthogonal projection onto that atom. The atom's unit vector has squared constant component $`1/(2b)`$. After applying $D$ on both sides the norm is

```math
 \frac1{2b}+\left(1-\frac1{2b}\right)z^2=z .
```

Two different required marks in the same group give zero. Thus with $`T=D^{\otimes m}`$, for every monomial $u$ the operator $`T M_{\chi u} T`$ has norm at most $`z^m`$, by tensoring and ignoring the overall sign at the base. Here $`M_h`$ means multiplication by $h$. Applying the operator to $`T^{-1}p`$ on both sides gives (1), since $`\|T^{-1}p\|_2\le z^{-t}\|p\|_2`$ in the product basis of constants and centered functions. Sum with the absolute coefficients of $F$.

## Simultaneous consequences

Allow also a nonnegative weight $W$ with coefficient norm $K$, possibly chosen from the scores or a signed observation. Set $`\rho=\mathbb E_\mu Wp^2/\mathbb E_\mu p^2\gt0`$. For a single choice of $`X,V`$, groups, $W$ and $p$, suppose

```math
 H^2 K z^{m-2t}\le \rho/4 .                                 \qquad (2)
```

Then all three rejecting patterns occur **within the same weighted support**. For each $`F=f,g,fg`$, its own positive rejecting cell carries between $`3/8`$ and $`5/8`$ of the total $`Wp^2 |F|`$ weight under $\mu$. Indeed $`\chi F`$ is negative there and positive everywhere else by exactness. Apply (1) to $`WF`$ and use $`|F|\ge1`$. The same holds for any individual test $`F=f^a g^d`$ with nonnegative integer exponents after replacing $`H^2`$ by $`H^{a+d}`$. Its distinguished cell is $`((-1)^d,(-1)^a)`$, with the direction of the sign comparison reversed if both powers are even.

In particular take $`W=1`$ and

```math
 t=\left\lfloor\frac12\left(m-\frac{\ln(4H^2)}{\ln(2b-1)}\right)\right\rfloor\ge0 .
```

On **each** of the three sets of rejecting inputs, vanishing of $p$ implies vanishing on the whole grouped domain. Each pattern therefore requires at least

```math
 \sum_{j=0}^t\binom mj b^j
```

distinct inputs there, the dimension of this function space. Each centered group has dimension $b$. This counts all three patterns in the same family, without requiring them on the same input. In the repair regime take $`b=\lfloor q/m\rfloor`$. Then $`t=m/2-O(n^{3/5}/\ln n)`$.

One can remove the grouping for the vanishing conclusion. If a multilinear polynomial of degree at most $t$ is nonzero on the full family, a restriction to the bits of one of its nonzero monomials remains nonzero. Choose a partition putting those bits in separate groups. Equation (2) with $`W=1`$ applies there. Hence each color separately determines all such polynomials on the full family, requiring at least $`\sum_{j\le t}\binom qj`$ points. The assertion for every partition preceded this application. It does not choose a new base for each color.

For comparison the constant test $`p=1`$ only needs the product of the scalar parity correlations. With fixed large signed samples on the base, the extra freedom in (1) matters. The squared test may be fitted to **all** the extension words after their coefficients and cancellations are known.
