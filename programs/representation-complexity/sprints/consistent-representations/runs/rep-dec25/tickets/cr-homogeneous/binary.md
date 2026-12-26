# A positive binary source against exponential lists of narrow trees

RANK · `cr-homogeneous` · 26 December 2026 UTC · Candidate hand proof for the robust comparison. The recurrence and local signs have Lean checks. The tree and probability deductions await independent verification.

## Decision

One stationary **binary two-state hidden Markov model** suffices. Moreover the conclusion persists after independent uniform replacement of the outputs at any fixed rate strictly below one. There are no markers or hidden clock. Observations on opposite sides of any omitted site are independent.

At each length $N$ let $`M_\delta(N,W)`$ be the least number of terms achieving whole-word TV at most $`0\le\delta\lt1`$ in

```math
 Q(x)=\frac{\sum_{j=1}^M |f_j(x)|^2}{\sum_{x',j}|f_j(x')|^2},
 \qquad A(P,Q)=\sum_x\sqrt{P(x)Q(x)} .
```

The denominator is positive. Each scalar complex contraction has one bit per labelled leaf, maximum vertex degree three, edge dimensions at most $W$, no internal discards and its **own** choice of tree, order, phases and entries. All choices may depend on the horizon, but the tree of a term is fixed before observing the word. TV is half the one-norm. The external fixed-length label costs $`\lceil\log_2 M\rceil`$ bits. For every integer $`J\ge1`$, uniformly over replacement rates through $`1-1/J`$, some effective constant $`C_J`$ gives

```math
 \frac{N}{\exp(\exp(\exp(C_J W\log(2W))))}-1+2\log(1-\delta)
 \le \log M_\delta(N,W) \le N\log 2 .
 \qquad (1)
```

Logarithms are natural unless indicated. Point masses give the upper bound. For every fixed width, even a list with subexponentially many terms has TV tending to one exponentially. For fixed $`0\lt\eta\lt1`$, a list of size at most $`\exp(N^{1-\eta})`$ at fixed error below one requires $`W\log(2W)=\Omega(\log\log\log N)`$. This rate is weak. At fixed **positive** tolerance the bounded nonnegative ranks already allow a single polylogarithmic-width chronological amplitude. The [compiler](../../../../../../../../metrics/information-dec20b/j20-check-compile.md) at `7fbf968abb31f7498260d9241f6df7fcc66a9c5c` gives squared-log width with bit costs for rational two-state trains. The [existence result](../../../../../../../../metrics/information-dec20b/j20-rank-born-upper.md) at `e57e3ff8140217cbf5dd6c3bd9c2451c9abe0305` also covers real entries.

## The instrument and a uniform pair test

Start with a fair column and use the following joint transitions, with the destination indexing rows. Sum against the all-ones row at the end.

```math
 A_0=\frac1{26}\begin{pmatrix}12&6\\[0pt]6&4\end{pmatrix},
 \qquad A_1=\frac1{26}\begin{pmatrix}1&7\\[0pt]7&9\end{pmatrix},
 \qquad E=A_0+A_1=\frac12\mathbf1\mathbf1^\top .
```

This fixes the source at all widths and lengths. Its unconditional step $E$ is fair replacement, proving consistency, stationarity and one-dependence. A state-emitting convention can store destination and bit in four states. As a real instrument take the four matrix units per letter, each scaled by the square root of its transition entry. Sum squares over the local unit choices and the initial and final basis indices, with initial scale $`1/\sqrt2`$. Only dimension two persists. Endpoint indices may be folded into the endpoint flags, at most sixteen choices even at a singleton.

For the noise test set $`t=1-\tau`$ where $`0\le\tau\lt1`$ is the uniform replacement probability, and write $`D_i=t A_i+(1-t)E/2`$. In particular

```math
 52 D_{0,1}=13\mathbf1\mathbf1^\top
 \ \pm\ t\begin{pmatrix}11&-1\\[0pt]-1&-5\end{pmatrix},
 \qquad \det(52D_{0,1})=\pm 8t(13\mp7t).
 \qquad (2)
```

Both are symmetric, invertible, and have all entries at least $`1/26`$. For every probability column $v$ the two columns $`D_0v,D_1v`$ have determinant at least $`t/26`$. Their sum is fair and the first coordinate of $`D_0v`$ exceeds its second by at least $`2t/26`$. The same applies to rows by symmetry. Since $E$ has rank one, $`D_0D_1^{-1}`$ has eigenvalues

```math
 -1,\qquad r=\frac{13-7t}{13+7t}\in(0,1).
 \qquad (3)
```

After any observations on any subset outside a contiguous interval, the law on it is proportional to $`u^\top D_{x_m}\cdots D_{x_1}v`$ for probability columns $u,v$. Indeed use $E$ at each unobserved exterior site and normalize each boundary separately. The normalizer is $`u^\top E^m v=1/2`$ for every positive length $m$.

In particular any adjacent pair conditioned on any such exterior has table $`[2u^\top D_jD_i v]_{j,i}`$, of determinant at least $`4(t/26)^2=t^2/169`$ by the two column bounds. Its entrywise root has absolute determinant at least as large, factoring a difference of squares and using that the sum of the root diagonal and antidiagonal products is at most one. Its squared singular values sum to one. Their product shows that the largest is at most

```math
 1-\alpha,\qquad \alpha=(169^2 J^4)^{-1}
 \qquad (t\ge1/J).
 \qquad (4)
```

Consequently its squared affinity to any product law is at most $`e^{-\alpha}`$. At complete replacement $`t=0`$, the source becomes fair independent bits and one width-one square is exact. No uniform exponent up to that endpoint is asserted.

## Uniform rooted gap via a monotone subsequence

Use a rooted payload tree with one extra output leg of dimension at most $W$, counted in the degree. Its normalized law sums the squared moduli on this leg. Set

```math
 K=W^2+1,\qquad h=2K^W+1,\qquad m=2^{(h-1)^2+1}.
 \qquad (5)
```

We first exclude exact representation on any interval of length $m$ with any boundaries $u,v$. From the output leg there is a path to an input with at least $`(h-1)^2+1`$ binary branchings by the leaf bound. Keep one leaf off this path at each branching. In order toward the output, these distinct time labels contain an increasing or decreasing subsequence of length $h$. Otherwise the pairs of lengths of longest increasing and decreasing subsequences ending at each label are all distinct and fit in $`(h-1)^2`$ possibilities. Keep just $h$ such bits. Pin every other bit, including the bottom of the path, to zero. After contractions along this path the proposal is a width-$`W`$ terminal-vector train on the retained bits. The target is the two-state product in increasing or decreasing time order with fixed zero spacers. In reverse order transpose the expression and exchange $u,v$. Symmetry of both letters leaves exactly the same tests available.

Here is the needed extension of the [chronological inverse test](../../../../../../../../metrics/information-dec20b/j20-check-ratio.md) at `321d94a8661af20777fd5fff97a0778826f00a84`. The earlier example used consecutive sites and a final all-ones row. Reserve the first and last retained bits. They supply two independent incoming columns and two independent completion rows by (2) even after arbitrary leading and trailing spacers. Every fixed intervening product is invertible. Normalize the pinned target by one common positive factor.

Suppose the train is exact. The middle $`2K^W-1`$ sites have interval minimum ranks between one and $W$, minimizing over words in each interval. A zero product is impossible by full support. Extending an interval cannot raise that minimum. An interval of length $`2K^j-1`$ has $K$ children of length $`2K^{j-1}-1`$ separated by single sites. Descend to a child of strictly larger minimum if possible. There cannot be $W$ increases, so some parent and all children have the same minimum rank $a$. Fix minimizing words on the children and fix all other middle bits outside the parent. Each separator update through the next child is an isomorphism between these image spaces for **either** letter. Its rank is at most $a$ by the child ranks and at least $a$ by the parent minimum applied to the two children and separator.

At each child exit take the real span of outer products of reached complex columns, varying the first retained bit and earlier separators. These dimensions are positive, nondecreasing by the two injective congruences, and at most $`a^2`$. Thus consecutive spans have equal dimensions. Write $`T_b`$ for the corresponding congruences onto the later span. On that span $`U=T_0 T_1^{-1}`$ preserves positive semidefiniteness since the inverse also acts by congruence on the child images.

Fix later separators. Let $F$ give the two completion probabilities as linear functions on the later span. Each is nonnegative on positive semidefinite matrices by the squared output norm. On reachable earlier outer products $X$ with classical column $x$, exactness gives
```math
 FT_b X=H C D_b x,\qquad
 FU=S F,\qquad S=H C D_0D_1^{-1} C^{-1} H^{-1}.
 \qquad (6)
```

Here $x$ includes spacers before the separator, $C$ the fixed product after it through the next exit and $H$ the two completion rows including the remaining spacers and common scale. Both matrices are invertible. Eliminate $x$ to get $`FT_0=SFT_1`$ on reachable arguments and hence on the span, giving the second equality. No classical interpretation of the inverse step is needed.

Fix earlier separators, including this one to the symbol one. The two choices of initial bit give later outer products $`X_1,X_2`$ with invertible table $`B_0=[F X_1,F X_2]`$ by independence of the classical columns and rows. Every table $`B_i=S^iB_0`$ is nonnegative since its columns are $`FU^iX_j`$. By (3) and Cayley–Hamilton each entry sequence $b$ satisfies

```math
 b_{i+2}+b_{i+1}=r(b_{i+1}+b_i).
```

The consecutive sums tend to zero. The absolute differences $`|b_{i+1}-rb_i|`$ are constant and bounded by these sums. Hence $`B_1=rB_0`$, impossible since $S$ has eigenvalue $`-1`$. This proves the obstruction with gaps and in both orientations.

For fixed $W,J$ a uniform positive squared-affinity deficit follows already by compactness of the boundary and noise parameters and the normalized train laws on each of finitely many pinned configurations. The next calculation prices the deficit explicitly.

## Cost of the restriction

Use the integer minimum calculation in [the scheduled bounds, (5)–(6)](../cr-width/scheduled.md) at `2565a3529107fca11be5826d8d7c819d60a803e0`. For any of the pinned configurations write $`u_1=(1+y)/2`$, $`v_1=(1+z)/2`$, $`t=(J+1+(J-1)w)/(2J)`$ with $`y,z,w\in[-1,1]`$. Use $`2u,2v`$ and $`B D_i`$ in the classical product, where $`B=104J`$. All entries are integer polynomials of degree at most one. A scaled matrix entry has coefficient one-norm at most $B$ and a boundary entry at most two. Thus the unnormalized target weights $`g_x`$ on the $h$ retained positions have degree at most $`m+2`$ and coefficient sum at most $`8(2B)^m`$ per word. Let $`Z=\sum_x g_x`$.

Using real and imaginary parts of complex train entries as variables, let $`q_x`$ be the squared output norm before normalization. The suffix basis construction in the cited calculation puts every normalized train amplitude in the unit box. Its coefficient estimate gives the following valid parameters for an integer polynomial on the enlarged box.

```math
 \begin{aligned}
 F_*&=\sum_x (Z q_x-g_x)^2,\quad
 n=4hW^2+3,\quad d=2(m+2+2h),\\[0pt]
 R&=2^h\,8(2B)^m,\quad H_*=2^h R^2(1+W(2W)^{2h})^2,\\[0pt]
 L_*&=d+n(d-1),\quad D_*=d^n,\quad
 K_*=D_*!\left(1+H_*(dH_*)^{L_*}\right)^{D_*}.
 \end{aligned}
 \qquad (7)
```

These are upper bounds on variable count (pad if needed), degree and coefficient one-norm $`H_*`$. Any zero of $`F_*`$ would give the exact normalized law just excluded, since $`Z\gt0`$ on this box. The cited minimum bound gives $`F_*\ge1/K_*`$. As $`Z\le R`$, TV on the pinned conditional law is at least $`1/(2R\sqrt{K_*})`$, so squared affinity there is at most $`1-1/(4R^2K_*)`$.

For any partition into cells, Cauchy–Schwarz against the candidate marginal gives

```math
 A(P,Q)^2\le\sum_z P(z)\,A(P(\cdot\mid z),Q(\cdot\mid z))^2 .
 \qquad (8)
```

Use zero for missing candidate fibers and omit cells null under the target. The pin event costs at least $`26^{-m}`$ under every true interval law, by retaining a single word, positivity of each entry and the boundary normalization. Condition on the pinned positions via (8). Thus **before** pinning, all rooted candidates have squared affinity at most $`1-\beta\le e^{-\beta}`$, where

```math
 \beta=\frac{26^{-m}}{4R^2K_*}.
 \qquad (9)
```

## Amplification without assuming independent blocks

Take $`s=\lfloor N/m\rfloor`$ disjoint chronological intervals of length $m$. They can touch. The [packing argument](../cr-width/amplification.md) at `b3668b1cb35d9da71248c3bd95af031a2cac651c` was [checked](../cr-amplify/review.md) at `cb0cde52ac49f258a5e3d82db2fc85009f388d48` **for independent copies**. Here we change the probability step in both cases. The following chain fact applies whenever observations are revealed in groups. If for each group at every common history the conditional affinity is at most $`a_i`$, whole affinity is at most $`\prod_i a_i`$. Sum backward using the factorization of each word probability into conditional probabilities. Remaining untested groups cost at most one.

Fix a normalized term and root its tree by edge subdivision. Greedily pick a remaining interval hull whose top is deepest, deleting all meeting it. The $k$ chosen hulls are disjoint and their tops meet every hull by ancestry at an intersection. Put $`L=\max(1,8\log(W)/\alpha)`$.

* If $`k\lt s/L`$, cut both child edges of each picked top. Each hull now occupies at least two components. By fair independent coloring of components some bipartition splits at least $`s/2`$ intervals, using just one witness pair per interval in the expectation. The normalized amplitude matrix across the colors has rank at most $`W^{2k}`$. Expand it by singular values. Each unit rank-one summand contributes in modulus the probability root of a product across the two colors. For each split interval **choose an adjacent pair across the colors**. Reveal these pairs first, in a fixed order. The product law still separates each new pair after every earlier pair observation. The target conditional pair always satisfies (4). Thus the affinity against each product law is at most $`e^{-\alpha s/4}`$. The triangle inequality and the sum of singular values, at most $`W^k`$, bound the squared affinity against the term by $`W^{2k}e^{-\alpha s/2}\le e^{-\alpha s/4}`$.
* Otherwise pin all leaves outside the picked intervals using (8). Reveal the picked intervals in picking order. At each step all later hulls lie outside the current top's subtree, since they missed that top and had no greater depth. After earlier observations just one edge leads to the unobserved future. For outgoing vector $v(x)$ and future map $D$, the current law is proportional to $`\|(D^*D)^{1/2}v(x)\|^2`$. This absorbs the entire future into the single output leg, also in the singular case. With empty future use a scalar. The target conditional interval has exactly the two exterior weights allowed in (9). Apply the chain fact to get squared affinity at most $`e^{-k\beta}`$.

Discard zero terms. For a list with normalized component laws $`Q_j`$ and weights $`w_j`$, square-root subadditivity gives $`A(P,Q)\le\sum_j\sqrt{w_j} A(P,Q_j)`$. Cauchy–Schwarz and the pointwise minimum bound give

```math
 (1-\mathrm{TV}(P,Q))^2\le A(P,Q)^2\le M e^{-s\gamma},
 \qquad \gamma=\min(\alpha/4,\beta/L).
 \qquad (10)
```

This also covers $`s=0`$. With $`p=W\log(2W)`$, we have $`h,n,\log m\le\exp(O(p))`$. Hence $`d,\log R,\log H_*,D_*,\log K_*`$ and $`\log(m/\gamma)`$ are at most $`\exp(\exp(O_J(p)))`$. Use $`D_*!\le D_*^{D_*}`$. Since $`\gamma\le1`$, (10) yields (1). Taking three logarithms after imposing the stated term budget gives the width consequence.

## First test with markers and the rare-event control

The initial prediction used visible resets. Here is the separate five-symbol test. With probability one quarter issue an $X$ and a fair bit. A live state dies with probability one half on bit one and a dead state stays dead. With probability one quarter issue a $Y$, report the state bit, and reset to a fair state. Use the fifth symbol to complete the unconditional step to $E$. In dead, live order its matrix is

```math
 E-\frac18\begin{pmatrix}2&1/2\\[0pt]0&3/2\end{pmatrix}
   -\frac14 E=\frac1{16}\begin{pmatrix}2&5\\[0pt]6&3\end{pmatrix}.
```

It is positive and has column sums one half. Only the same two classical states persist. Disjoint length-$`m'+2`$ windows with types $`Y X^{m'}Y`$ succeed independently with probability $`p'=4^{-m'-2}`$. Fix the leading report and every symbol outside the retained payloads, revealing only the types of the other successful sites. On every positive cell the retained payloads are independent copies of the [scheduled block](../cr-width/scheduled.md), with fair input bits and probability $`2^{-1-|x|}`$ for the final one, by the two resets. Pins and two-letter restrictions preserve the tree. Thus with $`m'`$ and $`\gamma_W`$ from that file's (7), the independent-copy bound, (8) and the binomial average give

```math
 (1-\mathrm{TV})^2\le M(1-p'+p'e^{-\gamma_W})^{\lfloor N/(m'+2)\rfloor}.
 \qquad (11)
```

Conditioning the target on **no successes** gives a proposal missing all successful cells at TV exactly $`1-(1-p')^{\lfloor N/(m'+2)\rfloor}`$. For few trials this is small even with complete conditional failure. A single rare conditional mismatch cannot justify the full-law conclusion. Equation (11) prices all trials. The binary argument above needs neither these markers nor this independent-copy assumption.

## Checks and provenance

* [Noise.lean](Noise.lean) checks the determinant identities and interval for $r$, the image determinant bound in units of $`52^2`$ and the nonnegative recurrence implication. With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run `lake env lean --trust=0 -DwarningAsError=true` on the file from the matching Mathlib project. All three `#print axioms` reports list `propext`, `Classical.choice` and `Quot.sound`. No matrix transfer, tree argument or minimum bound is formalized here.
* Run `python3.13 -B binary.py`. [Exact checks](binary.py) cover 8,820 adjacent tables including exterior marginalizations and the complete-noise endpoint, 2,688 two-sided completion tables with spacers (latest first negative entry at power 38), and 2,044 five-letter success maps. These do not instantiate the large width constants.
* [Adhikary et al., AISTATS 2021, Theorem 4.2 and Corollary 4.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) concern exact finite-dimensional models and nonterminating uniform Born machines. [Glasser et al., NeurIPS 2019, extended v2, Table 3 and end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=7) compare exact widths and pose approximation questions. The earlier chronological test already answered a fixed-width single-train case locally. The new step allows unrelated branching trees and many terms, under uniform positive observation noise. Noise leaves a classical model here, consistent with the [checked stationary simulation](../../../../../../../../metrics/information-dec20b/j20-check-stationary-noise.md) at `49385012028e1b064ff4faa53e7d2ffecc52b561`. Priority and independent verification of this extension remain open.
