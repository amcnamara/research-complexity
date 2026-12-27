# Linear time in the horizon with a smaller description factor

The quadratic term in the [first proof](setup.md) can be reduced. Keep all its conventions, including binary lists, charged access, sparsity, recursiveness, the exact answer on all pairs, and the interval of lower bounds for every computable exponent.

**Stronger upper bound.** For the prescribed $g$ take any positive integer function $u$ computable in polynomial time on unary inputs, tending to infinity, with $`u(L)=o(g(L))`$. For example take $`u(L)=\lfloor\sqrt{g(L)}\rfloor`$. There is a single oracle and inspector giving time

```math
O_{g,u}\big(2^{L g(L)}+(n+1)2^{L u(L)}\big)
```

on every empty source and outside one possible dyadic block on every other source. In particular, for **every** fixed $`\varepsilon\gt 0`$ the same inspector at the same oracle has the bound

```math
O_{g,u,\varepsilon}\big(2^{L g(L)}+(n+1)^{1+\varepsilon}\big)
```

on those inputs. Indeed, eventually $`(1+1/\varepsilon)u(L)\le g(L)`$. If $`n+1\le 2^{Lu(L)/\varepsilon}`$, the linear term with its coefficient fits in the setup. Otherwise the coefficient fits in $`(n+1)^\varepsilon`$. Finitely many remaining lengths change the constant only. No linear bound with an absolute horizon coefficient is asserted.

## Address and protection changes

Use the [same address formula](setup.md#one-summary-per-description-and-scale) with the following height in place of the maximum involving $2k$.

```math
c(L)=Lu(L),\qquad
h=\max\{a(L),k+c(L)\},\qquad
b=\lfloor h/2\rfloor,\qquad q=4(2^h+k\,2^b+i)+1 .
```

We still have $`L\le b`$ and $`i\lt 2^b`$. Now $`k+1\le h-1\le 2^{\lceil h/2\rceil}`$. The latter inequality follows at $`h=4,5`$ and by induction in increments of two. Thus the offset is strictly below $`2^h`$, with the same decoding. The address lies strictly between $`4\cdot 2^h`$ and $`8\cdot 2^h`$. Every query in the defining tree has length at most $`2^k`$. Length recursion still works. In particular the two dyadic endpoints cost a total of $`O(2^{a(L)}+(n+1)2^{c(L)})`$, including printing and preprocessing, with the same treatment of $`n=0,1`$.

Keep $`T=m^{2d}=2^K`$ and the bound $H$ on visible slots. The inequalities $`k\le h\le K`$ and $`a(L)\le K`$ suffice. The difficulty is that a summary can now depend on another whose length is only a constant factor smaller for a fixed description. The former constant number of layers no longer follows.

In the [descending marker construction](setup.md#a-chain-of-possible-first-times), avoid **all earlier** collected probes, including the current collection, whenever choosing the next marker. There are at most $m$ collections. Replace the raw availability test by

```math
2^{m-e-2}\gt m(m+H)T .
```

The right side is still polynomial in $m$ at fixed $d$. When comparing **any** two completions in the chain, all direct raw answers on the earlier selected paths agree with the later completion. This includes comparisons across intermediate changes of summary replies.

## A bound on the number of distinct visible tables

Fix the trial index $e$ and $d$. Use an integer $`B=4d(e+2)`$ as a width in logarithmic length. Choose a fixed $`L_0\ge 2`$ so large that

```math
2^{L_0}\ge 8B,\qquad u(L)\ge 2B\quad(L\ge L_0).
```

We only need existence of this threshold. It does not enter the algorithm. Call the codes of length parameter $`L\lt L_0`$ short. Per short code the bits, ordered by $k$, are nondecreasing in each completion. The visible part has at most $K+1$ entries. Thus the table of **all short codes** has at most $`(K+2)^{2^{L_0}}`$ possibilities. These codes can still query the entire accessible oracle.

For long codes assign the integer weight $`W(h)=2^{\lfloor(K-h)/B\rfloor}`$ to a visible slot at height $h$. The score is the sum of weights of true long slots. We use the estimate

```math
\sum_{\substack{\text{visible long slots}\\[0pt] k\ge z}} W(h)
\le \tfrac12 W(z)\qquad (0\le z\le K).
```

Indeed, $`h\ge k+2BL`$ for these slots, so

```math
\lfloor(K-h)/B\rfloor +2L+\lfloor(k-z)/B\rfloor
\le \lfloor(K-z)/B\rfloor .
```

There are at most $`2^L`$ codes per $L$, one slot per code and $k$. Summing the resulting ratios to $`W(z)`$ gives

```math
\sum_{L\ge L_0}2^L 2^{-2L}
\sum_{k\ge z}2^{-\lfloor(k-z)/B\rfloor}
=2^{1-L_0}\cdot 2B\le \tfrac12 .
```

In particular, the score is at most $`W(0)`$.

Compare two completions in insertion order with **the same short table** but different visible tables. Let $z$ be the least height of any changed bit. For a bit dropping from true to false, the earlier witness must query a changed summary. All its raw answers are protected and the witness queries no word longer than $`2^k`$. The changed summary has length greater than $`4\cdot 2^z`$. Thus a drop requires $`k\ge z`$, and in particular it cannot occur at height $z$ itself. At least one bit rises at height $z$, gaining $`W(z)`$. By the estimate, all drops together lose at most half this amount. The long score strictly increases.

It follows that the pair consisting of the short table and long score determines the visible table **along this chain**. Short tables can disappear and return. Comparing nonadjacent completions is essential here. The number of distinct visible tables is at most

```math
D_*=(K+2)^{2^{L_0}}(1+2^{\lfloor K/B\rfloor}).
```

## Completing the trial without knowing the threshold

In fact the appearances of each full table are consecutive. At every change the number of true bits at the least changed height increases, with earlier heights unchanged. The same protected-witness argument proves this without fixing short bits. The vector of counts by height strictly increases lexicographically whenever the full table changes. The number of constant pieces is therefore the number of distinct tables.

At a proposed $m$ satisfying the enlarged raw availability test, construct the finite chain and count its actual number $D$ of constant pieces **after** discarding the initial empty completion. Use this $D$ and $`w=\lfloor m/(16D)\rfloor`$ for the remaining [stage tests](setup.md#a-recursive-choice-of-the-oracle). Failed trials are discarded in full. The search succeeds because

```math
D\le D_*,\qquad
\log_2 D_*\le 2^{L_0}\log_2(K+2)+1+K/B
=\frac{\log_2 m}{2(e+2)}+o(\log m)
```

for fixed $`e,d,L_0`$. Thus $`D^{e+2}\le m`$ eventually, and $w$ tends to infinity. There is no need to compute a modulus of divergence for $u$. Equal full tables on a piece preserve all inspector transcripts as before. The incorrect extreme or slow middle choice, the stage recursion, and the intervals of radius $`t^{1-o(1)}`$ follow unchanged. This produces the asserted oracle.

The proof distinguishes two uses of time. Protecting old probes costs more during the finite construction of a recursive oracle. The inspector pays only for its input, its calculations and its own charged queries. Its linear coefficient above still grows with the description. Reducing that coefficient to an absolute constant while keeping this setup is a separate question.
