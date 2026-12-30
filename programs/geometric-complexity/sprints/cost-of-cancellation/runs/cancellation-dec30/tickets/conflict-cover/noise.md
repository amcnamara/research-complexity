# A numerical lower bound from testing the two lifts in opposite directions

**Conditional on S1, Proposition 3.5 and Lemma 5.2.** Put $`D=n(n+1)/2`$. On one fixed conflict face and projection, every pair of polynomial-size real lifts for $`C_n+Q=R`$ has a large **mean support slack at every fixed column**. This holds for both projected polytopes and for the same distribution of prices with entries in $`\{-1,0,1\}`$, chosen before the pair. The lower bound is

```math
 \Omega\!\left(\frac{n^{8/3}}{(\log n)^{2/3}}\right)
 =\Omega\!\left(\frac{D^{4/3}}{(\log D)^{2/3}}\right). \qquad (7)
```

It forces width $`\Omega((n/\log n)^{2/3})`$ in each of $`\Omega(D)`$ output coordinates. There is an inequality lower bound at the scale (7) for lifts with a normalization on the contribution of each inequality to the output. A general lift can have arbitrarily large contributions. The result bounds numerical scale without restricting coefficients, and does **not** settle the unrestricted inequality target.

## Fixed conflict face

Use the [free sum construction](flats.md) with one payload block. We specify the graph, then the two laws of sign readings per slot. All these choices precede the pair. The graph is **different** from the [parity control](parity.md).

Use [Pelleriti and Pokutta, arXiv 2612.35578v1, Lemmas 5.1–5.2](https://arxiv.org/pdf/2612.35578v1#page=22) with $L=12$, $`l=\lfloor n/192\rfloor`$, $m=12l$, $`d=\lfloor l/(1024\cdot12^2)\rfloor`$. Work at sufficiently large $n$ that $`d\ge1`$. There is a binary matrix $B$ of $m$ rows on $3l$ variables, three ones in each row, with every set of at most $2d$ rows linearly independent over the binary field. Consequently the signs of $By$ for uniform $y$ are $2d$-wise uniform, by surjectivity on each such set. Use the sign $`(-1)^b`$ for bit $b$.

Choose a shift $`u_0`$ so that every $`u_0+Bx`$ differs from every $By$ in at least $`m/8`$ coordinates. The at most $`2^{m/4}`$ possible differences before shifting have Hamming balls of radius $`\lfloor m/8\rfloor`$ covering less than the whole cube, by $`1/4+H_2(1/8)\lt1`$ for binary entropy $`H_2`$. Write $`\phi(x)`$ for the signs of $`u_0+Bx`$ and $`\psi(y)`$ for the signs of $By$. Both have the same bounded independence.

Take one clique of eight local assignments per row of $B$. Connect inconsistent assignments on shared variables. This gives the graph $H$ of order $8m$, with $t=n-8m$ selectors, hence $t$ slots of eight coordinates per equation. Write $`P,A,T`$ as in [the first note](flats.md). The primary price is $-1$ on conflicts and zero elsewhere. It costs one equation to restrict either lift. Assume $a$ inequalities for the lift of $A$ and $b$ for $T$, including the case of inherited lifts. As before $T=P+A$.

In each slot, allow any mask of at most $`m/16`$ equations. Give masked coordinates score zero. For a sign vector $s$, the score vector $`w_i(s)`$ in slot $i$ gives assignment $`\sigma`$ of unmasked equation $j$ score

```math
 s_j\,(-1)^{\sum_{k\ \mathrm{in\ equation}\ j}\sigma_k}.
```

A low slot uses $`\phi(x)`$ and a high slot uses $`\psi(y)`$. A local independent set gives a consistent partial assignment and extends to some global assignment. Therefore a low slot scores at most $`7m/8`$, even if omitted cliques hide disagreements. In a high slot the assignment $y$ attains at least $`15m/16`$. This is the only target gap we use.

## Prices, columns and the external premise

Let $U$ concatenate independent low slots $`U_i=w_i(\phi(x_i))`$ and put

```math
 W=\mathbb E h_A(U).
```

Since $`\mathbb E U=0`$, this equals the mean slack at **any** fixed point of $A$ and is nonnegative. The mean slack on $T$ is between $W$ and $W+m$. These identities hold even for columns inside tied faces.

Fix one slot $i$ and fix every other low slot temporarily. Use $x$ for $`x_i`$. Set $`0\lt\theta\le1/64`$, $`\rho=1-\theta`$ and $`\lambda=\rho^2`$. Replace the chosen slot by $`\lambda w_i(\psi(y))`$ to form a price $`Z(y)`$. This damping of the high row is essential to the cancellation below. Then

```math
 h_P(Z)-h_P(U)\ge \lambda\,15m/16-7m/8\ge m/32 .
```

**External preprint S1.** [Proposition 3.5, pp. 15–16](https://arxiv.org/pdf/2612.35578v1#page=16), 21 December 2026, is used in its nonnegative-rank form. For the two $2d$-wise uniform strings, $`0\lt\rho\lt1`$ and the product of uniform inputs, define $`\chi_S(s)=\prod_{j\in S}s_j`$ and

```math
 K(x,y)=\sum_{|S|\le d}\rho^{2|S|}\chi_S(\phi(x))\chi_S(\psi(y)).
```

For **any** matrix $M$ with entries in $`[0,L]`$ the stated result after scaling gives

```math
 \mathbb E K M\ge -L\epsilon\,\mathrm{rank}_+(M),
 \qquad \epsilon=c_2\exp(-c_1 d\theta^{3/2}), \qquad (8)
```

for absolute positive constants. The zero case is immediate. This is stronger for our purpose than the rank conclusion for their specific shifted slack. The kernel can have negative entries. I checked the statement and assumptions, without auditing its proof or claimed formalization.

By orthogonality of the characters of degree at most $d$ under each law, either one-sided average of $K$ is one. Furthermore,

```math
 \mathbb E_x K(x,y) U(x)= Z(y),\qquad
 \mathbb E_y K(x,y) Z(y)=U(x)-(1-\lambda^2)\iota_i U_i(x).
```

The constant outside slots are unchanged. Only singleton characters survive against the selected sign entries.

Choose $`q(U)\in F_A(U)`$ **once for the whole low menu**, used for every comparison slot. For each tested $Z$ choose $`r(Z)=p(Z)+q'(Z)\in F_T(Z)`$ with both components optimal. For all ties any fixed choice works. Give every column a single feasible lift across all rows. By LP duality as in [the first note](flats.md#the-numerical-slack-on-all-slots), these matrices have nonnegative ranks at most $b$ and $a$, respectively, including with unbounded fibers.

```math
 \begin{aligned}
 M_+(x,y)&=h_T(U)-U\cdot r(Z)\\[0pt]
 &=h_P(U)-U\cdot p(Z)+h_A(U)-U\cdot q'(Z),\\[0pt]
 M_-(x,y)&=h_A(Z)-Z\cdot q(U).
 \end{aligned}
```

The second table is transposed for the pairing. The first uses the actual **sum** of numerical slacks. Both use the same list of objectives in the two lifts. No rank inequality subtracting one slack matrix from another is assumed.

## One low optimizer pays for all slots

Write $`q_i`$ for the slot part of $`q(U)`$. The moment identities give the exact cancellations

```math
 \begin{aligned}
 \mathbb E K M_+ &= \mathbb E h_T(U)-\mathbb E h_T(Z),\\[0pt]
 \mathbb E K M_- &= \mathbb E h_A(Z)-\mathbb E h_A(U)
       +(1-\lambda^2)\mathbb E [U_i\cdot q_i],\\[0pt]
 \mathbb E K(M_++M_-) &=
 \mathbb E[h_P(U)-h_P(Z)]+(1-\lambda^2)\mathbb E[U_i\cdot q_i].
 \end{aligned}
```

No low-degree expansion of either support function is used. The two row constants average exactly. Without reversing the second table the negative supports would remain, and without damping the high slot an additional high-optimizer error would remain.

Here is a uniform bound on the entries needed in (8). Translate $`A,T`$ together to put $0$ in $A$, leaving $W$ and the slacks unchanged. For any $`q\in A`$, $`U\cdot q`$ is a linear combination of $mt$ pairwise orthogonal random signs, with zero coefficients allowed. Each coefficient has magnitude at most $`\mathbb E|U\cdot q|\le2W`$ by multiplying by its sign and averaging, then using mean zero and $`(U\cdot q)_+\le h_A(U)`$. At every tested $U$ or $Z$ each sign is replaced by a scalar of magnitude at most one. So the absolute score of $q$ is at most $2mtW$. Scores on $P$ have magnitude at most $m$. We may use $L=2m+4mtW$ in both tables, uniformly even before conditioning on the outside prices.

Use (8), average back over the outside prices and sum over $i$. The same optimizer is used at every occurrence of $U$, so $`\sum_i U_i\cdot q_i=h_A(U)`$ pointwise. Individual terms may be negative. With $s=a+b$ we obtain

```math
 \frac{mt}{32}\ \le\ (1-\lambda^2)W+t(2m+4mtW)\epsilon s . \qquad (9)
```

Choose $`\theta=\min(1/64,mt/(256W))`$, taking the first value for $W=0$. Then $`1-\lambda^2\le4\theta`$, and rearrangement gives

```math
 a+b\ \ge\ \frac{\exp(c_1 d\theta^{3/2})}{128c_2(1+2tW)}. \qquad (10)
```

Thus even $`W=O(D)`$ forces exponential total lift size. For polynomial $a+b$, if $`W\ge n^3`$ the desired lower bound already holds. Otherwise $`d=\Theta(n)`$ gives $`\theta=O((\log n/n)^{2/3})`$ and (7) follows. The constants may depend on the fixed polynomial budget. This test is valid for every choice of masks, after arbitrary redesign.

## Which costs this forces

**Many large coordinates.** In each slot order the cliques by the sum of their eight coordinate widths in $A$. Mask the largest $`\lfloor m/16\rfloor`$ in every slot. Since the prices have absolute entries at most one, $W$ is bounded by the sum of unmasked widths. To see the claimed count across slots one must also prevent concentration in a few slots. The same proof works on any subset of at least $`t/2`$ slots, setting all other prices to zero and using the number of retained slots in (9)–(10). Keep the half rounded up with smallest *next* clique widths. Their unmasked sum is at least (7), so the largest next width among them is $`\Omega((n/\log n)^{2/3})`$. At least half the slots rounded down have next width at least that large. Every masked clique in those slots has a coordinate of at least one eighth this order. This gives $`\Omega(D)`$ different coordinates. The result passes to $T$ by width additivity and to the original outputs by face inclusion and coordinate selection.

**Positive lift with a normalization.** On the unmasked law choose a fixed lifted maximizer on $T$ per price. Denote the $b$ inequality slacks of these points by $`Y_j(U)`$. Write the readout on the projected conflict face as

```math
 r(U)=r_0+\sum_{j=1}^b v_j Y_j(U).
```

Such an affine readout from slacks always exists. A difference direction respecting all equations and annihilating all inequality rows gives a line through each feasible point, hence projects to zero by boundedness. Factor the linear part through the slack map on the equation space and extend linearly. There is **no** automatic bound on the coefficients. For every such readout,

```math
 W\le \mathbb E h_T(U)=\sum_j\mathbb E[(U\cdot v_j)(Y_j-\mathbb E Y_j)]
 \le \sqrt{8}\sum_j\lVert v_j\rVert_2\,\sqrt{\mathrm{Var}(Y_j)}. \qquad (11)
```

Indeed each sign multiplies eight signed coordinates, so pairwise orthogonality and Cauchy–Schwarz give $`\mathbb E(U\cdot v)^2\le8\lVert v\rVert_2^2`$. This estimate uses one lift per selected column. It is invariant under individual positive rescalings of the inequalities with the inverse changes to their readout vectors.

Consequently if the negative lift is polynomial and some choice above has $`\lVert v_j\rVert_2\sqrt{\mathrm{Var}(Y_j)}\le C`$ for every inequality, with $`C\ge1`$, then $`b=\Omega(n^{8/3}/(C(\log n)^{2/3}))`$. For this conclusion first dispose of $`b\ge n^3`$, else both budgets are polynomial. For constant $C$ this beats the face-count scale in that restricted model. Signed coefficients, arbitrary equations and real lifts remain allowed. No such conclusion about arbitrary inequality counts follows from (11).

**Adverse scale test.** Add $`[-M,M]^{8mt}`$ in the retained coordinates to both sides, embedded by the transpose of the projection. It lies entirely in the zero-price space of the primary exposure. The addition costs $16mt$ inequalities per term and adds $8mtM$ to the unmasked mean with no change in the difference. Already a cube alone has this mean at that cost, so a high mean cannot be turned into a size bound without a hypothesis. Even polynomial $M$ suffices to exceed (7), with logarithmic bits per nonzero bound. Removing a whole common term must come with a bound on the remaining representations. Equations (9)–(11) apply again to every new pair meeting their premises.

## Verification and dependency boundary

[Noise.lean](Noise.lean) proves the averaging identity under marginal and score-moment hypotheses, the cancellation, the aggregation with signed slot scores, the margin and the scalar trade step. Use the [pinned command](flats.md#checks) with this filename. Lean 4.19.0 lists only `propext`, `Classical.choice` and `Quot.sound`. The external kernel inequality, construction, LP transfer, mask choice, norm and asymptotic estimates remain outside those formal checks.

Run `python3 -B noise.py` here. The exact control uses two slots of length three, two parity laws and a polytope coupling the slots at two scales. It compares 1,024 paired entries with 256 negative kernel weights and 32 tied low row occurrences. Sixteen slot contributions were negative. This checks the identities with different tie choices, not the preprint or the asymptotic bound.

The local sign test adapts S1 §§5–6 and Appendix B. Their single-table rank bound does not itself assert a cost for two supplied lifts. The step here uses their **arbitrary matrix** estimate twice, then sums the losses on the same low optimizer. This is a conditional author result. Priority and independent verification remain open.
