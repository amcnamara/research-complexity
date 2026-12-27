# Real partition mass already grows exponentially with two addresses

**Candidate.** Use the exact three-component regular formula $`F_n`$ of [the simultaneous review](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/review.md). Let $`R_m`$ charge the maximum absolute entry of each real rank-one summand as in [the general comparison](descent.md). For $`n\ge512`$ put

```math
B=6728,\quad K=13312B,\quad q=\lfloor n/(32K)\rfloor.
```

For $`q\ge9`$ and **every** $`m\ge2`$,

```math
R_m(F_n)\ \ge\ \frac{(m/2)^3}{\max\{54\cdot2^{-n/2},\ 108\sqrt8\,\exp(-(q-4)/(128B))\}}. \qquad (1)
```

In particular the exponential lower bound holds from the first nonsingleton alphabet. Its numerical rate is small. At $`m=1`$ Bob alone can choose a violation with polynomially many disjoint unit rectangles. The unrestricted number of signed terms stays polynomial for polynomial $m$, including at $`m=2`$. This note charges magnitude.

## Restricting the alphabet or the copies

For any relation with clause labels fixing $w$ bits each, $`R_m\ge(m/r)^w R_r`$ when $`1\le r\le m`$. In each block choose an independent uniform $r$-subset of addresses, restrict Alice to these addresses and fix Bob's entries outside them by independent fair bits. Relabel the remaining entries. Each restricted partition is valid on the full smaller product. A term can only lose maximum entry. In a clause coordinate let $T$ be its row projection, $`t=|T|\ge1`$, and $k$ the number retained in $T$. Survival needs $`k\ge1`$ and the required value on every discarded address in $T$, by validity on the original rectangle. Its conditional probability is at most

```math
1[k\ge1]2^{k-t}\le k/t,
```

since $`2^{t-k}\ge1+t-k\ge t/k`$ for $`k\ge1`$. The mean of $`k/t`$ is $`r/m`$. The necessary events multiply across the clause. Sum the expected costs and take the infimum. This also applies to the number of terms over a field and the number of signed unit rectangles, without an analogous rule for internal cover states.

It remains to bound $`R_2`$. Restrict the regular input to the split input by using the same address and same table for all copies and relays of one parity bit. Use constant-one tables for all enforcer and filler variables. Keep switches and pads free. These are separate maps on the two parties. Only original split triples can fail, and a nonzero restricted summand keeps one such answer. Rank and maximum entry cannot increase. This restriction is for a lower test against a partition valid on **all** inputs. There is no promise of consistent helpers in the relation.

## Exact inherited premises

Use the notation of [the real mass review, low marginals and split observations](https://github.com/amcnamara/research-complexity/blob/9be732e5f333c13f0c58b59e65ed0907d9ecb39b/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-sixteen/review.md#split-observations-and-the-two-charges). We need only its **raw** signed law $`\mu`$ of total weight one on the count chain, optional link and interval pyramid. For every fixed set $J$ of at most $q$ raw names, with variation defined as the sum of absolute cell weights,

```math
\|\mu_J\|_1\le108\exp(104|J|/K),\qquad \sum_{x\text{ forcing a specified raw violation}}|\mu_J(x)|\le54\cdot2^{-n/2} . \qquad (2)
```

The second estimate requires that $J$ include the raw source. The cited proof gives the first through $`8q`$, and for the second gives zero on two components and $`54\exp(416q/K)2^{4q-n}`$ on the chain through $`4q`$. Its high-order completion is unused.

Each raw bit $`x_i`$ gives two split bits $`(u_i,u_i\oplus x_i)`$ with independent fair masks $`u_i`$. For a raw violation of arity $r$ the formula forbids all $`2^r`$ words of length $`2r`$ with those parities. For $`r=1`$ it uses both values of a private pad, sampled fairly. For $`2\le r\le4`$ a word has $`a=2r-2`$ blocks, first and last whole pairs and singleton positions between. Internal switches $`s_1,\ldots,s_{a-1}`$ have fixed ends $`s_0=1,s_a=0`$. The triple at block $j$ fails if the block matches the word and the switches fall from one to zero there.

Give both bits of a pair dependency set $`\{i\}`$ and each switch or pad the raw names of its word. Write $`D(S)`$ for the union for a set $S$ of split bits. The individual dependency sets are nonempty, of individual size at most four, and each raw name occurs in at most $`2+21\cdot16\cdot5=1682`$ individual sets, as counted in the review. For a triple $A$, write $A$ also for its three positions. Then $`D(A)`$ contains all names of its raw violation and has size at most four.

## A different completion of the switches

Given the raw assignment and masks, use private independent choices for different words. When both endpoint blocks disagree, choose uniformly among the $a$ **nondecreasing** internal strings (zeros then ones). Only endpoint falls are possible. Otherwise use a single fall at the first mismatch, defaulting to the first block for a full match. Thus a split failure always forces its raw violation. Denote the resulting signed law on the split bits by $`\nu`$.

Write $`\chi_S(z)=(-1)^{\sum_{i\in S}z_i}`$. For a set $W$ of switches and pads let

```math
h_{W,x}(u)=\mathbb E[\chi_W\mid x,u].
```

The expectation here is over auxiliary coins only. Any nonempty character within one word takes both values on the nondecreasing strings, since successive strings differ in one position. Its conditional absolute mean there is at most $`1-2/a\le2/3`$. Given $x$, both endpoint blocks disagree with probability at least $`1/4`$ since they have independent masks and each can match with probability at most $`1/2`$. Thus this word's mean square is at most $`3/4+(1/4)(2/3)^2=31/36`$. A pad has mean zero. Select a maximal family of positions in $W$ with disjoint raw sets. Each selected set meets at most $B$ positions, including itself. Conditional means multiply by word before averaging masks. Bound unselected words by one and use independence of the selected **whole words**, including all their tested switches. This gives

```math
\mathbb E_u |h_{W,x}(u)|^2\le(31/36)^{|W|/B}. \qquad (3)
```

Use one signed law $`\nu'`$ obtained by keeping $`\nu(\chi_S)`$ for $`|D(S)|\le q`$ and setting every other character moment to zero. This defines a unique vector on the Boolean cube with total weight one. Truncation is after the split and before any assignment of consistent copies.

## Testing every rank-one term

Number the two addresses by zero and one. Independently for each parity pair choose a fair member to be active. Every switch and pad is active. Write $C$ for the active positions. Test on uniform address bits $a$ and on Bob tables

```math
b_i[t]=y_i\oplus (1[i\in C]t)
```

with independent uniform bits $`y_i`$ and independent $C$. Thus $`z=y\oplus(a\cap C)`$ in set notation. This is a product test between the parties supported on legal inputs, with uniform decoded word. No new input or public randomness is part of the model.

For a function $g$ on the decoded cube let $`\widehat g(S)=\mathbb E_z g(z)\chi_S(z)`$ under the uniform law. For a row frequency $R$ put

```math
N_R(g)^2=\mathbb E_C\sum_{S:S\cap C=R}|\widehat g(S)|^2. \qquad (4)
```

For a rank-one term $M$ of maximum absolute entry one,

```math
|\mathbb E M(a,b)g(z)|\le\max_R N_R(g).
```

In fact, write $`M=f(a)d(C,y)`$ on the test with both factors bounded by one. Expansion gives $`\sum_S \widehat g(S)\mathbb E_C[\widehat f(S\cap C)\widehat d_C(S)]`$. Cauchy–Schwarz over $`(C,S)`$ and Parseval on $y$ remove $`\widehat d_C`$. Group the other square by $R$ and use Parseval on $a$. Different $S$ may coincide on Alice's side. Equation (4) charges all such contributions to their common row.

Take $`g_0(z)=2^{d_0}\nu'(z)`$ where $`d_0`$ is the number of split bits, so $`\widehat g_0(S)=\nu'(\chi_S)`$. For a feasible $R$, let $I$ be the raw pairs it hits, one member per hit, and $W$ its switch and pad part. Put $`J=I\cup D(W)=D(R)`$.

Fix $C$ containing $R$, an event of probability $`2^{-|I|}`$. Among the $S$ with $`S\cap C=R`$, the parity of the number of tested members in each pair ranges bijectively over all masks $`\eta`$ on raw names. The active member is prescribed and the passive member is free. At fixed $x$, averaging the character over the split construction gives

```math
(-1)^{\sum_{i:\text{second bit of pair }i\in S} x_i} \mathbb E_u[\chi_\eta(u)h_{W,x}(u)]. \qquad (5)
```

This is zero if $`\eta`$ tests a name outside $`D(W)`$. Indeed $h$ ignores its mask. A pair outside $J$ can only occur as a singleton in $S$, so every surviving $S$ has $`D(S)=J`$. Consequently $`N_R(g_0)=0`$ for $`|J|>q`$. Otherwise integrate (5) over the **same** marginal $`\mu_J`$ for the entire row. The signs can depend on $`\eta`$ but do not affect a Euclidean norm at fixed $x$. The triangle inequality, Parseval on $u$, (2) and (3) give

```math
N_R(g_0)\le 108\exp\left(\frac{|J|}{128B}\right) 2^{-|I|/2}(31/36)^{|W|/(2B)} \le 108\exp\left(-\frac{|J|}{128B}\right). \qquad (6)
```

Here $`|J|\le |I|+4|W|`$, $`104/K=1/(128B)`$ and $`5/72>1/16`$.

## Charge the label even across the cutoff

For a term with violation $A$ replace $`g_0`$ by $`g=1_A g_0`$ in the pairing since $M$ is zero elsewhere. Let $`U=D(A)`$. Distinguish two ranges of $R$.

* If $`|J\cup U|\le q`$, then throughout that row $`\widehat g(S)=\nu(1_A\chi_S)`$. Indeed expand $`1_A`$ on the three positions of $A$. Any additional singleton outside $`J\cup U`$ remains an unsupported mask in every shifted character and gives zero even before truncation. All other shifts use only $`J\cup U`$. In (5) replace $h$ by the conditional mean of $`1_A\chi_W`$ at fixed $`x,u`$. This function is bounded by one and zero unless the raw source fails. Parseval and the second part of (2) give $`N_R(g)\le54\cdot2^{-n/2}`$.
* Otherwise expand $`1_A`$ into its eight characters with absolute coefficients $`1/8`$. A shift by $`F\subseteq A`$ sends $S$ to $`S\triangle F`$ and its row to $`R'=R\triangle(F\cap C)`$. There are at most eight possible rows, each satisfying $`|D(R')|>q-4`$ since $`D(R')\cup U=J\cup U`$ and $`|U|\le4`$. For each shift, bound the square in (4) by summing the **unconditional** squares $`N_{R'}(g_0)^2`$ over these rows, dropping the condition on the shift destination. This costs at most $`\sqrt8`$ in norm. The triangle inequality and (6) give $`N_R(g)\le108\sqrt8\exp(-(q-4)/(128B))`$.

Since $`\mathbb E g_0=1`$, summing the estimates with each term's maximum absolute entry restored proves (1). The law, cutoff and table distribution are fixed before testing the competing partition. The argument allows arbitrary functions of each party's entire input. It supplies no lower bound on the number of terms with unrestricted magnitude.

[Integer replay](binary.py) checks all local nonempty switch characters through arity four. It also uses a signed four-name example with two overlapping words, all sixteen choices of the active members and all six triple labels. The row sums are computed by a full Walsh transform, including shifts that move across the cutoff. This is a finite stress test of the calculation. [Lean](Rows.lean) verifies the finite grouped Cauchy–Schwarz estimate and the sum over possible destinations of a shift, given the row budgets. The Fourier identities, switch law, prior marginal estimates and their application remain written arguments.
