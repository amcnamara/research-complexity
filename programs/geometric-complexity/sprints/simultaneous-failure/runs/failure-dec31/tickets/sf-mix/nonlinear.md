# Removing nonlinear variation from preassigned lifted columns

MIX · [Proof obligation](../../../../../../OBLIGATIONS.md) · [First result](sections.md) · Author proof. The unrestricted cubic decision remains **open**.

The first result holds fixed arbitrary affine readings. It allows new choices in the fibers. Here even the preimage of **each original word** can be prescribed first. One mixture per logical word eliminates all dependence of the averaged readings beyond their constant and pair coefficients, with a common small loss. For subcubic size this works simultaneously on the entire positive lift at a fixed translation. To test changing translations, apply the result instead to their differences. This forces a choice between a large space of nonlinear functions and nearly full rank of the remaining pair coefficients on most sets of labels.

## 1. One distribution per column for every prescribed reading

Write $N=n+1$ and $D=\binom N2$. Use the sign coordinates of [Section 1](sections.md#1-measuring-a-subspace-by-block-sums). A word $x$ comes from two opposite sign assignments $s$. Any function on words thus becomes an even function on the signs. Work with the uniform inner product. Write $`\chi_S(s)=\prod_{i\in S}s_i`$. These products are orthonormal by cancellation and form a basis by cardinality. Only even sets occur in an even function. Decompose each member $f$ of an arbitrary fixed list as
```math
  f=f_{\le2}+f_{>2},\qquad f_{\le2}=\widehat f(\varnothing)
            +\sum_{|e|=2}\widehat f(e)\chi_e.
```
The first part is affine on correlation coordinates. Let $H$ be the span of all the second parts, $h=\dim H$, and $P$ the orthogonal projection onto $H$. There are no bounds on the functions or their coefficients.

For a set $I$ of $t$ labels define a nonnegative function and its mean by
```math
 W_I=\sum_{\substack{S\subseteq I\\ |S|\ge4,\ |S|\ {\rm even}}}|P\chi_S|,
 \qquad \kappa_I=\mathbb E W_I .                                    \qquad (10)
```
For every probability law on assignments of signs to $I$, extend by independent fair signs on the other labels, symmetrize by global reversal, and let $d$ be its density relative to the uniform measure. Then $d$ depends only on $I$, with each Fourier coefficient of absolute value at most one. It follows that $`|Pd|\le W_I`$ pointwise. Use instead the density
```math
        d'=\frac{d-Pd+W_I}{1+\kappa_I}.
```
It is nonnegative with integral one, since $Pd$ has zero mean. For every prescribed reading,
```math
 (1+\kappa_I)\langle d',f\rangle
        =\langle d,f_{\le2}\rangle+\langle W_I,f\rangle .              \qquad (11)
```
Indeed $`P f=f_{>2}`$ and $P$ is self-adjoint. Hence each nonlinear part has the **same expectation across all columns**. For the pair readings themselves the first term retains their desired expectation. The common addition need not be small on arbitrary $f$. On a nonnegative loss bounded by $L$ it contributes at most $`L\kappa_I`$. This argument pays for one common function, even when all $`2^{t-1}`$ local sign words up to reversal are used. A separate correction for each column without the common addition would lose the row shifts.

For a uniformly chosen $t$-set, with $4\le t\le\sqrt N/4$,
```math
 \mathbb E_I\kappa_I
 \le \sum_{s=4}^t\binom ts\sqrt{\frac{h}{\binom Ns}}
 \le 32\,\frac{t^4\sqrt h}{N^2}.                                    \qquad (12)
```
The sum of the squared norms $`\|P\chi_S\|_2^2`$ is $h$ by tracing the projection. Bound mean absolute value by root mean square and use uniform sampling at each level. For the last inequality, $`\binom ts/\sqrt{\binom Ns}\le(et/\sqrt{Ns})^s\le(2t/\sqrt N)^s`$ and sum the geometric tail.

**Use of the actual budget.** Fix **one** translation before choosing $I$, and at each word choose any preimage in a positive lift of size $b$. Take all physical slack readings as the list. Thus $h\le b$, irrespective of the number of variables and equations. For $`b=o(n^3)`$ and $`t=\lfloor N^{1/16}\rfloor`$, (12) gives $`\mathbb E_I[t^2\kappa_I]=o(1)`$. This also works for any preassigned family of translations whose combined nonlinear span satisfies this estimate, in particular a constant number of them. At each logical word, average its prescribed preimages with the probabilities given by $d'$. Convexity preserves feasibility, the readings obey (11), and the same mixture works at every price. Input preimages are allowed to be unrelated from word to word. The common affine shift and positive scaling of the outputs matter when pricing the residual.

## 2. A rank requirement for recourse across all translations

Use the original $`Q,R=C_n+Q`$ of the [brief](../../../../SPRINT.md), or the resulting bodies after any common face and projection with a correlation target of the indicated size. Take an arbitrary finite generating list $`q_j`$ of $Q$. Fix arbitrary lifted slacks $`s_i(x,j)`$ for **every** sum $`p(x)+q_j`$ in a lift of $R$ with $b$ physical inequalities. If desired, set aside any part $`0\le E_i(x,j)\le s_i(x,j)`$ having nonnegative rank at most $T$ as a matrix with rows $(i,j)$ and columns $x$. The default is $T=0$. Write $`u_i=s_i-E_i`$. For any fixed $`j_0`$ use the list
```math
                 f_{ij}(x)=u_i(x,j)-u_i(x,j_0).
```
Use its $h$ and $`\kappa_I`$ from Section 1. Define $`B_I`$ to be the real matrix with rows $(i,j)$ and columns the pairs $e$ within $I$, with entries $`\widehat f_{ij}(e)`$. The following holds for **every** such split and presentation. Let $C$ be the absolute constant in [the section theorem (1)](sections.md#statement) at `36987b035852e630a809f816eae37828f314491d`. For $4\le t\le\sqrt N/4$ and $k\ge1$, if $`b+T+1\lt 2^{k/16}`$, then
```math
 \Pr_I\left[\dim\ker B_I\ge Ct(k+1)^7\right]
       \ \le\ 64\,\frac{t^6\sqrt h}{N^2}.                            \qquad (13)
```

**Proof.** Suppose the kernel is that large and $`\kappa_I\le1/(2t^2)`$. The local signs up to global reversal represent exactly $`C_{t-1}`$. Apply the section theorem in the direction space $`\ker B_I`$ in sign coordinates. Use its word distributions as the local laws in (11), one for each subset column. For the low part in (11), the external pair means are zero and the internal pair means differ by vectors in $`\ker B_I`$. Thus the full expectation of every $`f_{ij}`$ under the corresponding corrected laws is constant over the columns.

Let $`\bar u_i(B,j)`$ be the corrected expectations of $`u_i`$. Their differences from the $`j_0`$ values depend only on $i,j$. Since $`\bar u_i\ge0`$ we have
```math
         \bar u_i(B,j)=m_i(B)+e_i(j),\qquad
         m_i(B)=\min_j\bar u_i(B,j),\quad e_i(j)\ge0.
```
Averaging $E$ on the right preserves the rank bound $T$, because the distribution for a given column is the same at every $i,j$. Hence the corrected slack matrix has the split of [the translation argument (7)–(8)](recourse.md#1-a-lower-bound-across-translations-with-arbitrary-recourse) with remaining cost at most $T$.

Check the row loss on the whole target. Use the block scores of (2) pulled back to $I$. They are nonpositive on all words and attain zero. Write $r$ for the local block length, with $r(k+1)\le t$. Each loss $`-w_A`$ is affine in physical pair readings, bounded by $`(k+1)^2r`$ and has original scale $\lambda=1/r$. By (11), after division by the new scale $`\lambda/(1+\kappa_I)`$ the additional row constant is between zero and
```math
           (k+1)^2 r^2\kappa_I\le t^2\kappa_I\le 1/2.
```
The initial shift is at most $1/(2(k+1))$. Thus (8) with one constant-column term and the same [shifted rank input](sections.md#statement) gives $`b+T+1\ge2^{k/16}`$, a contradiction. The event in (13) therefore implies $`\kappa_I\gt 1/(2t^2)`$. Markov's inequality and (12) prove (13).

**Quantitative alternative.** Take $`k=\lceil24\log_2 D\rceil`$ and $`t=\lfloor N^{1/16}\rfloor`$. Suppose $`a+b+T=o(D^{3/2})`$. If a fixed positive fraction of the $t$-sets have the indicated kernel then $`h=\Omega(N^{29/8})`$ by squaring (13). This is an **ordinary dimension** of nonlinear functions across the two indices $i,j$. If $`h=O(n^3)`$, then with probability tending to one the pair coefficients have rank greater than $`\binom t2-Ct(k+1)^7=(1-o(1))\binom t2`$. In particular, after removing any paid part of cost $T$, the remaining differences cannot have only constant and higher-than-quadratic modes spanning just $`O(n^3)`$ dimensions. The same alternatives apply after the coupled padding of [the first result](recourse.md#2-one-preimage-per-mixture-at-a-common-translation) at total at most $a+2b+T$. They use no shared left factors between the two lifts.

## 3. First missing implication

The near-full pair rank alternative is essential to this argument. For the list consisting of all pair readings, $h=0$ and $`B_I`$ has full column rank for every $I$. Preserving the logical pair signal and freezing that entire list is impossible. This tests the measurement step alone. It does not assert those measurements are unavoidable as translation differences in a minimum pair.

Nor does $h\le b$ at each fixed translation give $h\le b$ for all translations together. For example, one function chosen after $I$ can be $`\chi_S`$ for four labels inside $I$, with projection contribution one in (10) on every such choice. The union of those one-dimensional examples can span $\binom N4$ different functions. This is a quantifier test, independent of any polytope. Preselecting the full list is what makes (12) apply.

A cost proof via (13) would require one paid choice with both a positive fraction of deficient restrictions and $`h=o(N^{29/8})`$, or a charge on the two lifts for violating that conjunction. This is the remaining issue for the unrestricted decision. Neither arbitrary slack choices nor independent controls on one translation pay for the joint span.

## Verification and attribution

[Envelope.lean](Envelope.lean) proves `FailureMix.dominates` for arbitrary real coefficients of absolute value at most one, and `FailureMix.envelope` for normalization, nonnegativity and (11) given the projection identities and domination. The latter permits any nonnegative reference mass. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors reported only `propext`, `Classical.choice` and `Quot.sound` on both. [Exact checks](envelope.py) verify all 336 conditional laws on the 21 five-label subsets of seven signs for two overlapping fourth-degree readings and a mixed affine and nonlinear reading. The mean common addition is $1/3$. This is a finite test of (10), (11) and the first estimate in (12) using level four. The final geometric estimate uses larger sizes. The projection argument, sampling, composition with (1) and the resulting (13) are hand proofs. To replay, use [the checks](checks.md#checks) at `36987b035852e630a809f816eae37828f314491d` with `Envelope.lean` and `envelope.py` in place of the first two sources.

The signed pair coordinates and shifted rank input are as in [the section proof](sections.md) at that same revision. For the classical Fourier basis compare [O’Donnell, Analysis of Boolean Functions, Chapter 1](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf). Orthogonality and the trace estimate here are elementary. The extra step is one positive common addition that works for every conditional density on the chosen labels, followed by a section chosen after the remaining pair coefficients. Searches of the same [index snapshots](checks.md#closest-comparisons) for Fourier projection, sign distributions and Walsh lift restrictions and a public search on low-degree moment matching did not establish priority. No additional external theorem is needed.
