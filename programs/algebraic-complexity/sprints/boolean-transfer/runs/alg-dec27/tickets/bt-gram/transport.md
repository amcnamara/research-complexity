# Arbitrary corrections for linear labels

Fix a nonconstant predicate $f$ on $N$ bits. Restrict ordinary Hamming distance $H$ to **all** yes rows $X$ and **all** no columns $Y$, and call the resulting matrix $M$. Let $J$ denote all ones. Width counts nonnegative real outer products. At a negative entry set nonnegative rank to infinity.

Consider $L\ge1$ binary-linear maps $`P_i:\mathbb F_2^N\to\mathbb F_2^{d_i}`$, with alphabet sizes $`q_i=2^{d_i}`$ and $`D=\sum_i q_i`$. Write $P$ for the tuple. On the cut put

```math
 C_{xy}=\frac1L\sum_i[P_i x=P_i y],\qquad
 K=J-C,\qquad B_\epsilon=M-\epsilon K,\quad 0\lt\epsilon\le1 .
```

This includes the root lists of the [common construction](https://github.com/amcnamara/research-complexity/blob/d452e91a20db1ccc7d93b80254c51e6e1f4f829f/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/tree.md). The positive error above $M-\epsilon J$ is $\epsilon C$. To retain the entire supplied product and reach $`M-\epsilon\delta J`$ one must append precisely $`\epsilon(K-\delta J)`$. The scaling by $\epsilon$ does not change its width. Since $K\le J$ there is no feasible $\delta\gt1$.

Define

```math
 R=\min_{0\lt\eta\le1}\mathrm{rank}_+(M-\eta J),\qquad
 A=\min_{0\lt\delta\le1}\mathrm{rank}_+(K-\delta J).
```

Here $R$ allows complete redesign. The minimum $A$ counts just the additional terms using the fixed list. Both are integer minima when finite. A shared tuple on opposite sides forces $A=\infty$, since its entry of $K$ is zero. Otherwise

```math
 R\le A+\mathrm{rank}_+(M-K)\le A+4ND,\qquad
 A\le R+N\big(D+4(L-1)\big). \qquad (1)
```

The first conversion preserves $\delta$ at unit starting shift. The second takes **each** feasible $\eta$ to $`\delta=\eta/(LN)`$. Thus polynomial width of an arbitrary correction is equivalent to polynomial width at some positive shift for every polynomial-size linear label list whose fibers respect the answer. A uniform off-diagonal collision bound below one guarantees this condition for every predicate. If $B_\epsilon$ already has width $r$, direct addition also gives $R\le r+A$.

## From a correction to a new product

One-hot encoding the $L$ letters makes their Hamming distance $2LK$. To control the additive price in the original coordinates we give a direct factorization of $M-K$. Work one label at a time, starting at the zero vector and summing the images of successive input bits. At a bit with zero image pay its two oriented mismatches. Otherwise the disagreement of the two increments equals the bit mismatch. With $a,c$ the old row and column prefixes and $b,d$ their increments, pay

```math
 [a\ne c]+[b\ne d]-[a+b\ne c+d].
```

As in [the character identity, equation (3)](https://github.com/amcnamara/research-complexity/blob/d452e91a20db1ccc7d93b80254c51e6e1f4f829f/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/tree.md#four-terms-per-nonzero-binary-character), disagreement equals $2/q_i$ times the sum of bit disagreements under the nonzero binary linear functionals. For each functional the displayed gap is twice the product of the two bit disagreements. Split it by the four row bit pairs, requiring both opposite values on the column. This charges at most $4(q_i-1)$ terms. Summing cancels the prefixes and leaves $H$ minus the final label disagreement. Averaging proves the $4ND$ bound. Thus $`B_\epsilon=(1-\epsilon)M+\epsilon(M-K)`$ always has width at most $2N+4ND$. The shared tree can cost much less.

Adding $K-\delta J$ to $M-K$ proves the first inequality in (1). In particular, the [count for the exact minimum](https://github.com/amcnamara/research-complexity/blob/d452e91a20db1ccc7d93b80254c51e6e1f4f829f/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/limits.md#exact-counting-for-individual-predicates) also makes unrestricted append width exponential for most predicates, simultaneously for all lists with the stated polynomial budget.

## From a new product back to a correction

Choose a linear section $S$ of $P$ on its image by picking lifts of a basis. Extend $S$ linearly to the ambient space of tuples. Set $`z_x=SPx`$. Even without injectivity, $Pz_x=Px$ implies $f(z_x)=f(x)$ when no tuple mixes answers. Thus any product at shift $\eta$ gives the matrix $`H(z_x,z_y)-\eta`$ at the same width by selecting rows and columns with repetition.

Each bit $j$ of $z_x$ is the XOR of $L$ bits $`p_{ji}(P_i x)`$, for linear functionals $p_{ji}$ on the individual letters. For one such functional $p$ on a $q_i$-letter alphabet the slack

```math
 [a\ne b]-[p(a)\ne p(b)]
 =\sum_{v}[a=v]\,[b\ne v,\ p(b)=p(v)]
```

uses $q_i$ nonnegative terms. Now merge the projected bits by successive XORs. As above, the sum of two incoming disagreements minus the outgoing disagreement costs four terms. That telescopes using $L-1$ merges. Summing over the $N$ decoded bits yields

```math
 \mathrm{rank}_+\left(LN K-\big(H(z_x,z_y)\big)_{x,y}\right)
 \le N\big(D+4(L-1)\big).
```

Add the selected product and divide by $LN$. The result is $`K-(\eta/(LN))J`$, proving (1). All extra factors in these two constructions can use rational numbers of bit size $`O(\log(2ND))`$ before scaling by $\epsilon$, independently of any precision used by the starting exact product.

## An inexpensive nonlinear control

Let $N=2m$ and let $`f(a,b)=\bigoplus_{j=1}^m(a_j\land b_j)`$. A binary formula uses each input once. For each binary Boolean gate $g$ the quantity

```math
 [a\ne c]+[b\ne d]-[g(a,b)\ne g(c,d)]
```

is nonnegative and costs at most four terms by fixing the row pair $(a,b)$. Sum over the $N-1$ gates. The internal disagreements cancel, every input disagreement occurs once and the output disagreement is one on the cut. This gives width at most $4(N-1)$ at **unit** shift. Consequently the supplied approximation for every answer-preserving linear list admits a correction of width at most $`4(N-1)+N(D+4(L-1))`$ with final shift $`\epsilon/(LN)`$. A different way to see the polynomial scale for this predicate is [Hrubeš, 2020, Theorem 2.3](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) applied to a decision circuit on the one-hot coordinates after decoding, then restricted to valid words. Equation (1) accepts any exact factorization and retains a quantified shift.

## Checks

[Exact replay](transport.py) checks both conversions on all ordered pairs in two four-bit examples. It checks the formula costs and the weighted correction at three starting shifts. One list is injective. The other has four images, preserves the answer defined on decoded representatives and mixes the original inner-product answers. [Lean](Transport.lean) checks the local letter, XOR and gate costs, the cancellation of the decoded distance and the formula summation step. The general counting, existence of the section, splicing of products and width estimates are hand proofs. Independent review and priority are open.
