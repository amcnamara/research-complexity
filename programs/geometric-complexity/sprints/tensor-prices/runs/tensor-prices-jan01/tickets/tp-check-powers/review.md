# Exact powers of shifted Hamming tables

All four claims are confirmed under their stated hypotheses. I checked **tp-shift** at `24184a290dc9911adb3e249d473a5a0cf85c59d6`, specifically the [block argument](https://github.com/amcnamara/research-complexity/blob/24184a290dc9911adb3e249d473a5a0cf85c59d6/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift/blocks.md), [comparison](https://github.com/amcnamara/research-complexity/blob/24184a290dc9911adb3e249d473a5a0cf85c59d6/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift/comparison.md) and [first inequality in (6)](https://github.com/amcnamara/research-complexity/blob/24184a290dc9911adb3e249d473a5a0cf85c59d6/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift/finite.md). The [review record](../../results/tp-check-powers.json) includes the frozen test, exposure and hashes of the eleven pinned files. From earlier reviews I knew the sprint context, the proposed direction and titles announcing block and asymptotic bounds. I had not seen the proof or code before freezing. My tests targeted overdraw at the endpoint, odd majority, a possible extra asymptotic label for the constant matrix and the last partial block. The symmetric map below was developed after reading the pin.

Let $r$ be the smallest number of nonnegative real outer products in an exact sum and let $`r_j(Y)=r(Y^{\otimes j})`$, with $`r_0(Y)=1`$. Each side sees its entire tuple. Coefficients can be arbitrary functions on that side. Only the number of shared labels is charged. A nonnegative matrix on either side acts on the corresponding factors and cannot increase this count. Tensoring decompositions gives submultiplicativity. Scaling by a positive scalar, transposing and permuting indices preserve the count.

## 1. Common row images — confirmed

Take finite nonnegative $`M,U,V`$ with $`A=UM\ge B=VM`$, a positive integer $b$ and $`0\le b\delta\le1`$. The pin assigns each negative word to one predecessor. I split it equally over **all** its predecessors to test the available coefficients.

Write $`P_T`$ for the word with $B$ on $`T\subseteq[b]`$ and $A$ elsewhere. In $`Q_{T,i}`$ replace the factor at $`i\notin T`$ by $`A-B`$. With $`k=|T|`$ inside the sum,

```math
(A-\delta B)^{\otimes b}=
\sum_{T:\,|T|\ \mathrm{even}}\delta^k
\left[
\left(1-\frac{(b-k)\delta}{k+1}\right)P_T+
\frac{\delta}{k+1}\sum_{i\notin T}Q_{T,i}
\right].
```

The reserve is nonnegative even at $`b\delta=1`$. Expanding the replacements restores the full coefficient of each even word. Each odd word of length $b$ with $j$ marked positions receives $j$ contributions of $`-\delta^j/j`$. No division by a matrix entry occurs. This covers zero entries, $`\delta=0`$ and $`b=1`$.

Sum the weighted tensor products of $`U,V`$ for the first terms into **one** nonnegative row map on $`M^{\otimes b}`$. For each fixed $i$ put that position first on both axes. Every replacement then has the same first factor $`A-B`$, and its tail uses a row map on $`M^{\otimes(b-1)}`$. Sum these weighted maps before applying the tail decomposition, then undo the common permutation. This pays for one list of right factors per group and gives

```math
r_b(A-\delta B)\le r_b(M)+b\,r(A-B)\,r_{b-1}(M).
```

This proof allows rectangular maps. The pinned [formal count](https://github.com/amcnamara/research-complexity/blob/24184a290dc9911adb3e249d473a5a0cf85c59d6/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift/group.md) uses one row type. To use it here, pad $M$ and $`A,B`$ onto disjoint parts of a common row set by zeros and extend the maps by zero outside their source-to-target block. Positive powers only acquire zero rows, removable by restriction and restorable for free. The empty power is unchanged.

## 2. Monotonicity at every power — confirmed

Let $L$ be the full accepting-by-rejecting distance table of a nonconstant predicate on $`N\ge3`$ bits. Write $`X_e=L-eJ`$ with $J$ all ones. For $`e'\lt e\le1`$ and every positive integer $p$ the conclusion is $`r_p(X_{e'})\le r_p(X_e)`$.

In sign coordinates $`2L(x,y)=N-x\cdot y`$. If either class has zero in its convex hull, put it on the row side. Repeat a zero-mean distribution on each row of $P$. Then $`PL=dJ`$ for $`d=N/2\gt1`$. Whenever such a stochastic $P$ exists,

```math
X_{e'}=\left(I+\frac{e-e'}{d-e}P\right)X_e.
```

Otherwise neither side contains antipodes, so the full partition must be $`W,-W`$. If $z$ is the point of the convex hull of $W$ nearest zero, differentiating squared distance along segments gives $`z\cdot x\ge\lVert z\rVert^2\gt0`$ on $W$. The opposite sign holds on the other class. Average the separator over flips of irrelevant bits, orient coordinates and normalize. Thus $`W=\{x:v\cdot x\gt0\}`$, with nonnegative weights summing to one, no ties, and positive weights exactly at relevant bits. A weight above one half decides the predicate. The uniform winning law then gives the preceding formula with $`d=(N+1)/2`$. Equality to one half would create a tie.

We are left with $`\max_i v_i\lt1/2`$. For each relevant bit $i$ some winner loses on flipping it. That winner and the negative of its losing neighbor average to the unit vector in direction $i$. Mix these pairs with weights $`v_i`$ to get a law $`\mu`$ of mean $v$. Independently set sign $i$ to positive with probability $`v_i/(1-v_i)`$, keeping it otherwise. Winners stay winners and the mean increases coordinatewise to $`2v`$. Call the resulting law $`\nu`$.

Index columns by negatives of the losing words. Now $`2X_e=H_c`$, where $`H_c(x,y)=c+x\cdot y`$ and $`c=N-2e`$. For $`N=3`$, every pair of weights sums to more than one half, giving majority. Subtract the all-positive row from the three other rows $`(1,x)`$ to see independence. Their Gram matrix with diagonal form $`(c,1,1,1)`$ has rank four since $`c\ge1`$. Ordinary rank multiplies by tensoring bases, so the dimension bound forces $`r_p(X_e)=4^p`$.

### One symmetric map for the full gap

For $`N\ge4`$ take $`c\ge2`$, $`h=2(e-e')\gt0`$, $`s_x=v\cdot x\in(0,1]`$ and $`q=v\cdot v`$. Choose the unique positive $a$ satisfying $`c(1+a)^2+qa^2=c+h`$. The left side increases continuously from $c$ to infinity. Set

```math
R=\sqrt{(c+h)/c},\qquad B=\frac{a}{cR},\qquad D=\frac{aB}{R+1+a}.
```

Then $`0\le D\le B\le a/2`$. Factoring $`R^2-(1+a)^2=qa^2/c`$ gives $`1-Dq=(1+a)/R`$, hence

```math
a(1-Dq)=cB(1+a),\qquad cB^2=D(2-Dq).
```

Write $`m_x=a-Bs_x`$, $`\ell_x=a-Ds_x`$. Since $`a/2\le m_x\le\ell_x\le a`$, the following row is nonnegative, of mass $`1+m_x`$ and moment $`x+\ell_x v`$.

```math
U_x=\delta_x+(2m_x-\ell_x)\mu+(\ell_x-m_x)\nu .
```

Here $`\delta_x`$ is the unit atom at $x$. Multiplication yields

```math
(UH_cU^\top)_{xy}
=c(1+m_x)(1+m_y)+x\cdot y+\ell_x s_y+\ell_y s_x+q\ell_x\ell_y
=c+h+x\cdot y.
```

The two identities cancel the linear and mixed terms in the scores. Tensor the same map on both sides at every position. This works even for zeros at the endpoint.

I also checked the [pinned asymmetric step](https://github.com/amcnamara/research-complexity/blob/24184a290dc9911adb3e249d473a5a0cf85c59d6/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift/moments.md) in its own notation, where $`h=2ca+qa^2`$ and $`s=v\cdot y`$. The ratio of added mass to moment coefficient in the second map is $`(c-s)/(c+h-as)`$. It lies between $`(c-1)/(c+h)\ge1/(2+h)`$ and one since $`c\ge2`$ and $`h\ge as`$. The first ratio is at least one half and at most one. For $`h\le1/(\max_i v_i)-2`$ both lie in the available interval, by raising signs to any target mean between $v$ and the all-positive vector. The denominator of the second mass cancels in the product. The allowed increment has a positive upper endpoint independent of $c$, so finitely many steps suffice.

## 3. Infimum and right limit — confirmed

For the same predicates,

```math
\inf_{0\lt e\le1}\rho(X_e)
=\lim_{e\downarrow0}\rho(X_e)
=\rho(L)\le2N,\qquad
\rho(Y)=\lim_{p\to\infty} r_p(Y)^{1/p}.
```

For nonzero $Y$ the ranks are positive and the logarithms subadditive. Dividing a long power into fixed blocks and a bounded remainder proves that the root limit is the infimum of the positive-order roots. For zero $Y$ the limit is zero. Part 2 gives the lower bound by comparison with shift zero, and monotonicity identifies the right limit with the infimum.

Stacking a constant row may cost an extra label in the exponential base. Instead use the two laws above, including for three-bit majority, and write $`s_y=v\cdot y`$. Form nonnegative matrices $`D_+,D_-`$ whose rows are respectively $`4\mu/N,2\nu/N`$. The signed law $`2\mu-\nu`$ has mass one and zero mean. Thus $`(D_+-D_-)L=J`$, and in the reindexed columns $`(D_+ L)_{xy}=2+2s_y/N\le3`$. For the earlier constant-average cases simply use $`D_+=P/d`$, $`D_-=0`$. This also checks the needed budget independently of the signed law in the pin.

Set $`A=(I+eD_-)L`$, $`B=D_+L/3`$. We have $`B\le J\le L\le A`$ and $`A-3eB=X_e`$. Let $m$ be the smaller side size, which bounds $`r(A-B)`$ by row or column splitting. A positive entry of $L$ gives $`r_{b-1}(L)\le r_b(L)`$ by restriction in the last coordinate. Part 1 with $`M=L`$ therefore gives

```math
\rho(X_e)\le r_b(X_e)^{1/b}
\le (1+bm)^{1/b}\,r_b(L)^{1/b}
\quad\text{for every }0\lt e\le1/(3b).
```

Given a tolerance, first choose one finite $b$ making the last expression close enough to $`\rho(L)`$. For any shift in this interval the power limit on the left uses only that shift. Finally, the two orientations of each bit disagreement give $`2N`$ indicator products for $L$.

## 4. Finite bound at a single shift — confirmed

Now an extra label is affordable. Stack a single all-ones row under $L$ to get $M$. Extend the disagreement factors by zeros and add one product for the new row, so $`r(M)\le2N+1`$. Take $`A=L`$ by selection and $`B=J`$ by repeating that last row. Fix $`0\lt e\le1/N`$ once. At every length $`1\le b\le N`$, Part 1 gives

```math
r_b(X_e)\le (2N+1)^b\left(1+\frac{bm}{2N+1}\right)
\le (2N+1)^b 2^N
```

since $`m\le2^{N-1}`$. Use as many full blocks as possible and one more block only for a positive remainder. In particular $`p=N+1`$ needs blocks of lengths $N$ and one. Multiplication and a root give, for every $`p\ge1`$,

```math
r_p(X_e)^{1/p}\le(2N+1)2^{(N/p)\lceil p/N\rceil}.
```

## Coverage and decision

I replayed the pinned [block](https://github.com/amcnamara/research-complexity/blob/24184a290dc9911adb3e249d473a5a0cf85c59d6/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift/verification.md), [group](https://github.com/amcnamara/research-complexity/blob/24184a290dc9911adb3e249d473a5a0cf85c59d6/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift/group.md) and [map](https://github.com/amcnamara/research-complexity/blob/24184a290dc9911adb3e249d473a5a0cf85c59d6/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift/moments.md) Lean checks, and both pinned scripts (58,590 blocks and 1,408 entries). [Congruence.lean](Congruence.lean) independently proves `parameters` and `symmetricStep` for arbitrary positive increments given symmetry, score bounds and two laws with the stated pairings. The geometric construction, rectangular reduction, rank interpretation, limits and partial blocks above are hand proofs. With Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` the printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`.

[adverse.py](adverse.py) checks 6,138 formal coefficients through length ten, including zero and endpoint shifts, and scalar evaluations with zeros and unequal ratios. It verifies 1,280 entries of the symmetric products by exact rational arithmetic at $`e=1`$, including maximum weight $`1000000/2000001`$, gaps $`0\lt h\lt10^{-10}`$ and $`h\gt10^{20}`$, plus the three-bit cases and remainders for $`3\le N\le17`$. These tests check identities and budgets. They do not compute minimum ranks. Replay from the checkout root with the pinned sibling mathlib.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-powers
python3 -B "$d/adverse.py"
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
(cd lean && ~/.elan/bin/lean -j2 --trust=0 -DwarningAsError=true "../$d/Congruence.lean")
```

[Hrubeš, Theorem 2.3 and discussion on pages 6–7](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) compares circuit size to the minimum shifted **one-copy** rank and allows a decrease of at most one. Part 2 rules out decreases here. The general positive rank-one perturbations in [Open Problem 2](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=34) remain outside this check. The [earlier threshold bound](https://github.com/amcnamara/research-complexity/blob/24184a290dc9911adb3e249d473a5a0cf85c59d6/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-review-eight/review.md) uses circuit parameters and a restricted shift interval. [Chee, Le and Ta, v3, Theorem 3.7](https://arxiv.org/pdf/2308.07187v3#page=10) characterize asymptotic rank spectrally. No external theorem about these prices is a premise here.

Priority is open. I checked the shared index for shifted Hamming tables and nearby terminology, including semantic search, the local academic graph and web sources. The S2AG computer science snapshot (10 November 2026), Crossref (July 2026) and arXiv metadata (through 29 December 2026) have incomplete coverage. I checked the Hrubeš journal identifier and the Chee–Le–Ta preprint and conference identifiers. I used v3 for the theorem and did not reconcile the conference text line by line.

**Transfer decision.** The infimum of asymptotic ranks cannot give a superlinear lower bound here. A successor would need to control one-copy cost or charge for constructing the shared factors. The proof supplies no such simulation, no decision procedure and no verdict on other claims in the parent directory.
