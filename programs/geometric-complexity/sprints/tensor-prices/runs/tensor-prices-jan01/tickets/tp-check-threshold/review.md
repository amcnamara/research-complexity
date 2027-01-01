# Checking the shifted Hamming thresholds

**Confirmed** for the statement assigned against `tp-shift-threshold` at [the frozen revision](https://github.com/amcnamara/research-complexity/tree/f07d6d668ddfed9452410fd8eb3082d910ce75d5/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift-threshold). The individual-bit estimate can use **six** in place of ten. The same change reduces the cost of the three count addresses.

Fix $`d,m\ge1`$, $`N=dm`$ and $`M=(m+1)^d`$. A nonconstant labeling $F$ of the block counts cuts the words into accepting rows and rejecting columns. With Hamming distance $L$, all ones $J$, $`X_e=L-eJ`$ and exact real nonnegative rank $r$, put $`C_p=\inf_{0\lt e\le1}r(X_e^{\otimes p})^{1/p}`$. The shift is common to all copies in one product. Each label costs one product of a function of the entire row tuple and a function of the entire column tuple. They may depend on the labeling. No randomness, approximation, bound on coefficient size or charge for evaluating a factor is involved.

For fixed $d$ the first line holds on every such cut. As $m$ grows the second holds simultaneously outside a fraction $`2^{-\Omega_d(M)}`$ of the labelings.

```math
\begin{aligned}
 C_1&=O_d(N+M^{1/3}), & C_2&=O_d(N+M^{1/6}\sqrt{\log(m+1)}),\\[0pt]
 C_1&=\Omega_d(N+M^{1/3}), & C_2&=\Omega_d(N+M^{1/6}).
\end{aligned}
```

I had reviewed earlier work here on powers, separation, support and grid costs and had read related papers. I had no known prior exposure to this proof. The frozen tests targeted carry boundaries and repeated words in six and seven blocks, mixed product costs, exceptional cuts, real feasibility on zero signs, unit shift and all three bit-length residues. The six-list improvement below came **after** seeing the pinned construction. The lower bound below uses the original word coordinates and a different affine rank argument.

## Lower bounds with arbitrary grouped factors

Give all $M$ cells independent fair labels. If a fixed color has size $B$, then $`\mathbb E\,2^{-B}=(3/4)^M`$. By Markov and a union bound the chance that either color has fewer than $`M/4`$ cells is at most $`2(2^{1/4}\cdot3/4)^M`$.

For fixed $d$ and large $m$, any set of at least $`M/4`$ cells contains a cell with every count strictly interior, since $`(m-1)^d/M\to1`$. Suppose an affine form vanishes on all words in the set. In that cell we may interchange a one and a zero at any prescribed pair of positions within a block. Subtraction makes the corresponding coefficients equal. The form therefore descends to an affine form of the counts. A nonzero such form has at most $`(m+1)^{d-1}`$ grid zeros, by solving for a coordinate with nonzero coefficient or taking a nonzero constant. This contradicts the size bound. Both colors thus span the full affine word space.

Let $`P,Q`$ have rows $`(1,1-2x_1,\ldots,1-2x_N)`$ for their respective words $x$. Both have full column rank. For $`N\ge3`$ and every allowed $e$,

```math
 2X_e=P\,\mathrm{diag}(N-2e,-1,\ldots,-1)\,Q^{\mathsf T}.
```

A left inverse of $P$, the inverse diagonal and a right inverse of $`Q^{\mathsf T}`$ give $`A X_e B=I_{N+1}`$ after absorbing the two. Tensor this identity with itself. Any width $k$ factorization of the grouped square would factor $`I_{(N+1)^2}`$ through $k$ coordinates, hence $`k\ge(N+1)^2`$. No splitting of a grouped factor is required. This proves both linear terms, settling the lower bounds for $`d\le3`$.

For $`d\gt3`$ pick a single fixed word per cell, with the ones first in each block. Set $`w=\lfloor M^{1/3}/8\rfloor`$ and $`D=1+N+w`$. Now $`N=o(w)`$. Suppose *some* positive shift has width at most $w$. Pad the factors on the representatives to width $w$, writing them as $`u_x,v_y`$. Form the linear span $E$ of all $`(1,x,u_x)`$ for accepting representatives. A representative $x$ is accepting exactly when

```math
 \exists u\in\mathbb R_{\ge0}^w\quad (1,x,u)\in E .
```

Indeed for any rejecting $y$ the form $`H(x,y)-e-u\cdot v_y`$, homogenized in the first coordinate, vanishes on $E$ because Hamming distance to a fixed word is affine on bits. At $`x=y`$ its value is strictly negative for every allowed $u$.

Take $D$ equations defining $E$, padding with zeros. Allow every real choice of the $`D^2`$ coefficients. For each fixed word, feasibility of $`Au=b`$, $`u\ge0`$, is determined by signs of all minors of the augmented system. A solution of minimum support size uses independent columns. Otherwise subtract a dependence, choosing its sign and the largest step preserving nonnegativity until a coordinate drops out. For any independent support the augmented rank detects consistency and ratios of minors give the coordinate signs. Empty support works exactly for zero right side. This accounts for vanishing minors as well as strict signs.

There are at most $`H_0=M2^{D+w+1}`$ polynomials of degree at most $`w+1`$, by choosing row and column subsets for each word. Pad by repetition. The [Warren–Alon bound with zeros, Theorem 10](https://arxiv.org/pdf/2105.11996v1#page=7) applies since $`2H_0\ge D^2`$. The base-two logarithm of the number of labelings represented is at most

```math
 D^2\log_2\!\left(\frac{8\exp(1)(w+1)H_0}{D^2}\right)
 \le D^2\big(\log_2(24(w+1))+\log_2 M+D+w+1\big)
 \le24w^3\le 3M/64 .
```

For large $m$, $`D\le2w`$ and each of the two separate logs is at most $w$. This single count includes all real shifts and factorizations. It gives another exponentially small exceptional fraction. In the pinned proof the repeated binary runs work even for smaller $d$. The first runs cover counts zero through $`2^{h-1}-1`$ for $`h=\lceil\log_2(m+1)\rceil`$. The last run adds $`m+1-2^{h-1}\in[1,2^{h-1}]`$, leaving no uncovered integer.

Outside these exceptional sets each $`X_e`$ has a positive entry, including at $`e=1`$, by its ordinary rank and nonnegativity. Fixing that pair in the second copy and dividing the row factors by its value recovers $`X_e`$ at no greater width. Thus $`C_1\ge w+1`$ and $`C_2\ge\sqrt{w+1}`$ for $`d\gt3`$. Combine with the linear terms by taking the larger lower bound. Conditioning on nonconstant labels preserves the exponential tail. Positivity cannot simply be assumed for every tiny cut. For the nonconstant one-bit predicate the unit shift leaves the zero table.

## Six lists for three addresses

Pad the three alphabets to $`[K]`$, $`K\ge1`$, completing the Boolean table arbitrarily. Let $`A,B,C`$ be three real cost tables, each bounded below by the indicator that its two letters differ. Then

```math
 r\big(A(a,a')+B(b,b')+C(c,c')-\eta\big)\le 6K,
 \qquad P=2^{K+1},\qquad \eta=4/P^2=4^{-K}
```

on accepting triples against rejecting triples. Primes indicate the column. The pinned `packing.md` first pays for three disagreements and then pays extra for the excess of the true costs. Here the costs go into the same products that enforce the shift.

For fixed $`(a,b)`$, encode $`s_j=2F(a,b,j)-1`$ by the pinned reverse folds

```math
 z_K=1,\qquad z_{j-1}=2^{K+1-j}+s_j z_j,\qquad z=Z(a,b)=z_0 .
```

Induction gives $`1\le z_j\le2^{K+1-j}-1`$ for $`0\le j\le K`$. Put $`U_j=[s_j=1]z_j`$ and $`V_j=[s_j=-1]z_j`$. Denote the column code by $`w=Z(a',b')`$ and its parts by primes. Subtracting the next squared difference at each fold leaves zero at the end, hence

```math
 (z-w)^2=4\sum_j (U_jV'_j+V_jU'_j).
```

For each $`j\in[K]`$, take the following row and column vectors of length six, with $`I_j=[c=j]`$ and $`B_j(t)=P^2B(b,j)-(z-t)^2+(Z(a,j)-t)^2`$.

```math
\begin{aligned}
 \ell_j&=\big([a=j],\, B_j(0),\, B_j(P),\,4(U_j-I_j),\,4V_j,\,I_j\big),\\[0pt]
 r_j&=\big(P^2A(j,a')-(Z(j,b')-w)^2,\, [b'=j](1-w/P),\, [b'=j]w/P,\\[0pt]
 &\hspace{3em} V'_j,\, U'_j,\,4V'_j+P^2C(j,c')-4\big).
\end{aligned}
```

Each side uses only its own input and the fixed index. When $`j=a'`$ the first square vanishes, and when $`j=b`$ the two squares in $`B_j`$ cancel. A mismatch pays at least $`P^2`$, enough at either endpoint. Acceptance gives $`U_j\ge I_j`$. In the last column coordinate, $`j=c'`$ forces $`V'_j\ge1`$ by rejection. Otherwise $`P^2 C(j,c')\ge4`$. All coordinates are nonnegative.

Summing the first three products over $j$ interpolates the affine function $`B_{b'}`$ at $w$. The two occurrences of $`(Z(a,b')-w)^2`$ cancel, giving $`P^2(A+B)-(z-w)^2`$ with costs evaluated at the input. In the last three products the terms $`4 I_j V'_j`$ cancel, leaving $`(z-w)^2+P^2 C-4`$ after summation. Divide the row by $`P^2`$. This also verifies the original seven-list inequality by specializing to disagreement.

Split $n$ individual bits into three groups differing in length by at most one, allowing empty groups. Use each group's full Hamming distance on its letters, and extend to unused letters by disagreement. The result for every nonconstant predicate is

```math
 C_1\le 6\cdot 2^{\lceil n/3\rceil}.
```

## One shift on the word square

Let $`q=\lceil(m+1)^{1/3}\rceil`$ and $`K=q^d`$. Write each block count as three digits in base $q$. An address consists of the $d$ digits at one position. Use as the cost of each address the **number** of unequal digits within it. For block counts $`i_b,k_b`$ write $`t_b`$ for the number of their unequal digit positions. The address costs sum to $`\sum_b t_b`$. With $`T=\sum_b(i_b-k_b)^2`$, the entries of

```math
 T-\tfrac{\eta}{3}J
 =\sum_b\big((i_b-k_b)^2-t_b/3\big)
   +\tfrac13\big(\textstyle\sum_b t_b-\eta J\big)
```

are a sum of nonnegative tables. Each block term vanishes at equality and otherwise a nonzero integer square pays for at most three differing digits. Charge $`m+1`$ row indicators per block, then use the six lists for the last table. Pull back to full words on each side separately.

Set $`S=T/m`$, $`A=L-S`$, $`\delta=\eta/(3m)`$, $`U=S-\delta J`$. We have $`r(U)\le u=d(m+1)+6K`$. For a block of counts $`i,k`$, charge a mismatch of type $`(1,0)`$ by $`(m-i)+k`$ and of type $`(0,1)`$ by $`i+(m-k)`$. The difference of their multiplicities equals $`i-k`$. The sum is $m$ times the block distance minus $`(i-k)^2`$, and distributing the two charges per orientation costs [four products per bit](https://github.com/amcnamara/research-complexity/blob/63165f85b6ba1cce0b0cc1b1bcfebb22799901d0/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift-joint/joint.md#an-explicit-small-shift-certificate). Hence $`r(A)\le4N`$ and $`r(X_\delta)\le4N+u`$.

Both $L$ and $`NJ-L`$ cost at most $`2N`$ by oriented mismatches and agreements. Thus $`W=U+(\delta/N)(NJ-L)=S-(\delta/N)L`$ costs at most $`u+2N`$. Unshifted $S$ costs only $`s=2d(h+1)`$. In each count interval $`[0,t]`$ replace the two arguments by absolute distances to $`\lfloor t/2\rfloor`$. The lost square is four times the sum of opposite positive and negative parts multiplied across sides, two products per fold. The new upper endpoint is $`\lceil t/2\rceil`$. After $h$ folds two indicators cover the final binary distance.

As a check on the mixed cost in `prices.md`, expand in one order first. Use $`e=\delta^2/(2N)\in(0,1]`$ in **both** copies.

```math
\begin{aligned}
 X_e^{\otimes2}
 &= A\otimes L+S\otimes A+\tfrac12(S\otimes U+U\otimes S)\\[0pt]
 &\quad+\tfrac{\delta}{2}(W\otimes J+J\otimes W)+e^2J\otimes J .
\end{aligned}
```

The first line equals $`L\otimes L-\frac{\delta}{2}(S\otimes J+J\otimes S)`$. The second cancels exactly those $S$ terms and inserts the required two linear losses and the constant. The pinned symmetric version has the same first line after averaging with its reversal. Charging every ordered pair of labels in the displayed expansion gives

```math
 r(X_e^{\otimes2})\le 8N^2+4Ns+2su+2(u+2N)+1 .
```

In particular the expensive list of width $u$ pairs only with the short list or a constant. Since $`K\le2^dM^{1/3}`$ and $`s=O_d(\log(m+1))=O_d(N)`$, this gives both stated upper bounds.

## Scope, sources and replay

At six blocks the ratio between these square upper and lower estimates is of order $`\sqrt{\log(m+1)}`$. At seven the typical square price already grows faster than $N$. The support calculation in the pinned `intermediate.md` concerns pricing separate lists by all their ordered pairs. It does not force that logarithm for arbitrary grouped factors. A further test would be to factor the sum of the two mixed terms jointly on the six-block cut. This yields no explicit hard family, bound on factor evaluation cost, superlinear lower bound in the limit of many copies, circuit separation or new bound for the original mixture problem.

The [earlier exact sign count](https://github.com/amcnamara/research-complexity/blob/d452e91a20db1ccc7d93b80254c51e6e1f4f829f/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/limits.md#exact-counting-for-individual-predicates) already handles arbitrary real shifts on individual predicates. The count here applies to a fixed set of orbit representatives. [Hrubeš, CCC 2024, Theorem 13](https://users.math.cas.cz/~hrubes/PDFs/HardSub.pdf#page=8) gives a finite-set separator count with an extra log of the set size in the exponent. [Hrubeš and Talebanfard, Theorem 2.1](https://users.math.cas.cz/~hrubes/PDFs/Sep.pdf#page=3) give a universal $`O(2^{n/2})`$ upper bound and a $`2^{n(1-o(1))/3}`$ existence lower bound for separating polytopes. Their [Theorem 5.1](https://users.math.cas.cz/~hrubes/PDFs/Sep.pdf#page=7) is the sign bound cited above in preprint numbering.

[Hrubeš, Theorem 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=13) places polyhedral separation complexity between $`C_1-2n-1`$ and $`C_1`$ for total predicates. Every nonconstant cut crosses a cube edge, so a positive feasible shift is at most one. Intersecting with the cube adds at most $`2n`$ inequalities for a bounded separator. Thus the individual-bit upper bound has a separating-polytope consequence of order $`2^{n/3}`$. [Hrubeš, Lemma 6](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) gives the squared-distance fold. The pinned argument specifies each side of those folds using the predicate and prices access to its code.

Priority remains open. I checked the program and historical indexes, semantic and academic searches for separating Boolean subsets, shifted Hamming rank and squared-distance folds, and primary versions and citation links. Identifiers included arXiv 2105.11996 and DOIs 10.1007/s00454-022-00419-3, 10.1016/j.ipl.2012.02.009, 10.1007/s00037-020-00196-6, 10.4230/LIPIcs.CCC.2024.13 and 10.1007/s00037-025-00269-4. The CS graph snapshot of 10 November 2026 requires included endpoints and citing year at least 2020. The July 2026 Crossref matches are preprint-limited. The local arXiv metadata with December updates through 29 December and web searches leave edition and citation gaps, including the unmatched conference identifier in the local graph.

**Verification.** All six pinned files were checked by digest. I ran the pinned `Packing.lean` and `Square.lean` and the exact Python tests from those bytes. The latter reported 2,046 sign words, 125,731 triple entries including 19,229 equal last addresses, 257 run lengths, 500 word entries and 450 square entries. In Lean the parent proves the fold, first two addresses, three disagreements and square construction conditional on the component widths.

[Six.lean](Six.lean) proves the sign encoding and the full six-list width for arbitrary costs dominating disagreement. [Lower.lean](Lower.lean) proves restriction at one positive entry and the ordinary and grouped width consequences of a supplied identity certificate. All printed axiom lists, including the parent's, use only `propext`, `Classical.choice` and `Quot.sound`. The grid encoding, span and counting arguments, probabilistic estimates, and asymptotic conclusions are mathematical proofs here, outside that formal coverage.

[stress.py](stress.py) builds the code by binary prefix signs and the two factors separately using integers. It checks all nonconstant predicates through three bits and one per length from four through nine, 276 predicates and 90,846 entries. For block length four it checks 210 and 245 word pairs at six and seven blocks respectively. These include every adjacent boundary, rotations within the same count, both distance one and distance $`N-1`$ on adjacent counts, and single-address changes. In each dimension the seven distinct tuples of component values yield 49 ordered pairs for the square identity. Three unit-shift cuts give ordinary ranks six, two and zero. These finite tests check identities and exceptional cases.

Replay from the checkout root with the pinned Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-threshold
python3 -B "$d/stress.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Six Lower
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```
