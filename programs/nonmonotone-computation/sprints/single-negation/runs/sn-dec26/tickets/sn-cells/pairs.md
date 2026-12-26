# Which internal wires suffice for the masks?

**Unconditional result for a restricted class.** The threshold tests here can be arbitrary signed affine comparisons of the raw bits, and the masks can inspect the entire source. On one explicit family we get an exact tradeoff for certificates of their decisions. We also get an exponential lower bound on the number of row masks when each uses a fixed, incomplete collection of complementary inputs. The source has a linear positive rewrite, which shows where these restrictions matter.

## The family

Use $`m,b\ge2`$ and an array of $`mb`$ independent pairs $`(x_{ij},y_{ij})`$. Define

```math
\begin{aligned}
G&=\bigvee_i\bigwedge_j x_{ij},\\[0pt]
C&=\bigwedge_{ij}(x_{ij}\lor y_{ij}),\qquad
E=\bigvee_{ij}(x_{ij}\land y_{ij}),\\[0pt]
f&=E\lor(C\land\neg G).
\end{aligned}
```

The branches are $E$ and $`E\lor C`$. The set where they differ consists exactly of the words with one bit high in each pair. Call these valid words. There $y$ is the bitwise complement of $x$, and the answer is one exactly when no row of $x$ is full. A true word stays true under increases since any strict increase from a valid word gives a double pair. There are $`5mb`$ gates, including the NOT.

Apply [the padding (8)](price.md#1-avoiding-every-listed-support) with $`d=mb`$. This gives $`6mb`$ raw bits and $`9mb+2`$ gates. The new branches differ only when the old ones do and $`I=1,J=0`$. There the guard is still $G$. In the lower bound we allow fewer than $`2^{mb}`$ distinct correction words across all cells, with no bound on weights. One common fixing of the padding, with exactly one bit high in every padding pair, removes every correction. All masks, all cells and the order of their quantifiers are preserved on that restriction.

In this note $b$ is the number of entries in a data row. A **row mask** means a $`P_i`$ and a **column mask** means a $`Q_j`$ in the [cell conditions](statement.md#two-universal-assertions). Distinguish these from rows and columns of data. Fix the padding as above and parameterize valid words by the first bits $x$. Comparisons of parameters below are on $x$ alone. Distinct valid raw words are incomparable.

## Certificates chosen at the input

Assume the following two guarantees on every such fixing of the padding.

* For each true parameter there is a passing row mask and a choice of at most $p$ of its zero positions. The mask continues to pass under every increase of the parameter keeping these zeros.
* For each false parameter there is a failing column mask and a choice of at most $q$ of its one positions. The mask continues to fail under every decrease keeping these ones.

Only one chosen mask of the relevant kind needs the certificate. Both it and the protected positions can depend on the entire parameter. There are no bounds on how many positive gates the masks may use or on how many masks are offered.

**Claim.** Cells with these guarantees exist exactly when

```math
p\ge m-1\quad\text{or}\quad
q\ge b\quad\text{or}\quad
(p\ge m-2\ \text{and}\ q\ge b-1).
\qquad (15)
```

For sufficiency one row mask and at most $`\max\{m,3\}`$ column masks suffice, with joint size $`O(mb)`$, no lists and nonnegative integer tests of total weight at most $`2b`$ per cell.

**Necessity.** Fix the correction-free restriction. We may suppose $`q\le b-1`$. At the all-one parameter choose a failing column mask $Q$ and its protected set $W$ of ones. The **same** $Q$ fails on every parameter containing $W$. The parameter with precisely $W$ present is true since no row can be full. Choose a passing row mask $P$ there and its protected set $Z$ of zeros. The whole box

```math
W\subseteq x,\qquad x\cap Z=\varnothing
```

lies in one cell. On it the corresponding test must equal $G$. After the substitution $`y_{ij}=1-x_{ij}`$ and fixing the padding, its score is affine in $x$, even for signed raw weights.

The set $Z$ disables at most $p$ rows. If $`q\le b-2`$, every other row has at least two free positions. If $`q=b-1`$, at most one other row has fewer than two. Whenever (15) fails there are thus two enabled rows with at least two free positions each. In these rows put all other entries to one. In every remaining row keep only $W$ present. On the four free bits the guard is the OR of two disjoint two-bit ANDs. It accepts the words `1100` and `0011` and rejects `1010` and `0101`. The two pairs have equal coordinate sums, contradicting the strict gap required by an affine test. This applies with either consistent tie convention.

**Sufficiency.** Write $`D_i=\bigvee_j y_{ij}`$ and $`R_i=\bigwedge_j x_{ij}`$. Empty conjunctions are one. These constructions work on the entire padded disagreement set, even with padding pairs outside the one-hot restriction.

1. For $`p\ge m-1`$ use $`P=\bigwedge_{i\lt m}D_i`$, $`Q=0`$. Preserve one hole in each earlier row. The only possible full row in this cell is the last, so use its AND as threshold.
2. For $`q\ge b`$ use $`P=1`$ and one column mask $`Q_i=D_i`$ per row. A failure certifies a full row by its $b$ bits. Use a constant-one threshold there.
3. In the mixed case take $`P=\bigwedge_{i\ge3}D_i`$. Use the three column masks
   $`Q_0=R_1\lor R_2`$, $`Q_1=\bigvee_{j\lt b}y_{1j}`$ and $`Q_2=\bigvee_{j\lt b}y_{2j}`$.
   Failure of $`Q_0`$ persists under all decreases. A full first or second row supplies failure of the respective other mask with $`b-1`$ protected ones. Every false parameter is covered. In the first cell use the constant-zero test. On failure of $`Q_1`$, inside $P$, the guard is $`x_{1b}\lor R_2`$, tested by giving $`x_{1b}`$ weight $b$ and each entry of row two weight one at cutoff $b$. Exchange the rows for the last cell.

For each case, the data row ANDs, ORs, shortened ORs and final mask combinations use at most $`6mb`$ binary gates even with separate copies of shortened rows. The only tests requiring a nonconstant cutoff have just been priced in total weight. A positive prefix table on at most $`2b`$ repeated wires costs at most $`8b^2`$ ordinary binary gates if implemented. No gate in a formula expansion needs to be paid repeatedly at fan-out.

## Fixed wiring and number of choices

On the valid slice, every positive **gate** of this supplied source and its two frozen circuits is increasing in $x$ or constant. In fact each input pair is combined first by its AND or OR in the validity checks. The guard tree uses only first bits, and the padding is fixed. The raw $y$ inputs are different. Give every mask unrestricted positive use of all these gate outputs, all first bits, the padding and even arbitrary increasing functions of the parameter. Let a row mask additionally read a fixed set of at most $p$ opposite inputs $`y_{ij}`$. Count such inputs through the entire fan-in cone, allowing unrestricted sharing. At any pass, protecting the zero positions read this way suffices because the other arguments can only increase. The dual statement holds at a failure of a column mask with $q$ opposite inputs. Thus (15) is necessary even with full inspection and all the additional increasing information. It is also sufficient with unrestricted counts. Replace every row mask in the constructions that takes a conjunction of $`D_i`$ by its separate choices of one opposite bit in each required row, one mask per choice. Column masks already respect the fixed bound.

Here is a stronger consequence for $a$ row masks under this fixed bound $p$. Column masks still need only the **input-dependent** guarantee above, with $`q\lt b`$. Then

```math
2a\ge
\exp\left(\frac{(\max\{mb-p-q-m,0\})^2}{2mb^2}\right).
\qquad (16)
```

Again choose $Q,W$ at the all-one parameter after removing the correction words. In each data row independently, choose two distinct holes uniformly outside $W$, or the sole available hole if only one remains. Put all other entries to one. The resulting parameter $X$ is true and all larger parameters fail $Q$.

Fix one row mask. If it passes at $X$, there cannot be two rows where **both** chosen holes are untouched by its opposite inputs. Otherwise all ways of filling any subset of these four positions stay in this cell. The same four-bit contradiction applies, keeping all other rows at $X$.

Write $`h_i`$ for the number of positions available for holes in row $i$, and $`d_i`$ for the number of those untouched by this mask. For $`h_i\ge2`$, the probability that both holes are untouched is

```math
r_i=\frac{d_i(d_i-1)}{h_i(h_i-1)}
\ge\frac{(\max\{d_i-1,0\})^2}{b^2}.
```

Take $`r_i=0`$ when $`h_i=1`$, retaining the inequality. We have $`\sum_i d_i\ge mb-p-q`$. By Cauchy–Schwarz the expected number $`\mu=\sum_i r_i`$ of these rows is at least $`(\max\{mb-p-q-m,0\})^2/(mb^2)`$. For their actual number $Z$, independence across rows gives

```math
\Pr[Z\le1]\le 2\mathbb E 2^{-Z}
=2\prod_i(1-r_i/2)\le 2e^{-\mu/2}.
```

A union bound over the passing masks proves (16). For $`m=b`$ and polynomially many masks this forces some row mask to use at least $`m^2-O(m^{3/2}\sqrt{\log m})`$ opposite inputs. For any fixed avoided fraction and $`q\lt m`$, the number of masks must be exponential in $m$. With no bound on those inputs, the single mask $`\bigwedge_i D_i`$ already gives the positive answer on the valid slice. Clipping it with $C,E$ and the padding gives the full positive answer.

The quantifiers here concern masks in a fixed source with all its internal positive gates exposed. Compare the [disjoint-row argument](https://github.com/amcnamara/research-complexity/blob/72dbeff567e57ba43efa514aa87ff751c368de2d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/mixed.md) and [complementary inputs at branch queries](https://github.com/amcnamara/research-complexity/blob/da08f7a5d370e49c377a3eacdde43fb6e835b2a1/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-literals/access.md), which compare varying target descriptions. Here no comparison between different target descriptions is required. Redesigning the source first to expose the positive answer removes this obstruction.
