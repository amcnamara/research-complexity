# One positive coefficient and the quantifier over sources

Use the [exact and random gate models](calibration.md). All functions below are **total increasing single outputs**. Put

```math
\ell=\log_2 N,\quad L=\lfloor\ell\rfloor,\quad r=\lfloor\log_2 L\rfloor,\quad
p_c=L-r-c,\quad K_c=2^{p_c},\quad \beta_N=\ell/N .
```

For every fixed integer $c$ at all large lengths,

```math
\frac12\lt K_0\beta_N\lt2,\qquad
2^{c-1}\beta_N\lt 1/K_c\lt 2^{c+1}\beta_N . \qquad (6)
```

Use $`2^L\le N\lt2^{L+1}`$ and $`2^r\le\ell\lt2^{r+1}`$. At the upper endpoint of $`K_0\beta_N`$ the inequality is strict because $`\ell\lt2^{r+1}`$.

## Decision

Take either of these source classes.

* $`U_A(N)`$ contains the bits with ordinary circuit size at most $`N^A`$, for fixed $`A\ge1`$, with ignored inputs allowed.
* $`V_{a,k}(N)`$ requires all inputs essential and source size at most $`N^a`$ with at most $L-k$ NOTs, for fixed $`a\gt1`$ and integer $`k\ge0`$. [HOST's two allocations](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/scale.md) are of this type with $a=2$ and $k$ equal to their prescribed positive margin. This class includes many other functions.

At each large length quantify over **every bit** in the specified class. A polynomial guarantee means one exponent and one onset for that class and the fixed parameters, permitting nonuniform redesign for each bit and length. The following universal assertions are equivalent.

1. On one fixed $`V_{a,k}`$, there is a polynomial exact bound at one fixed $`p_c`$.
2. On one fixed $`V_{a,k}`$, external one-NOT laws of polynomial mean size give signed advantage at least $`\lambda\beta_N`$ for one fixed $`\lambda\gt0`$.
3. On every $`U_A`$, exact polynomial bounds hold at **each** fixed $`p_c`$.
4. On every $`U_A`$, for **each** fixed $`C\gt0`$, one internal NOT and at most $`L-r+O_C(1)`$ independent fair inputs give signed advantage at least $`C\beta_N`$ at polynomial size.

The same equivalence holds if the starting class in 1 or 2 is $`U_a`$ for one $`a\gt1`$. All coefficients and exponents are chosen before length. The output degree may depend on the requested coefficient or margin. No bound uniform in arbitrarily large coefficients is implicit. External maximum size is between internal size and external mean size in this comparison.

From item 1 use [the switch (2)](calibration.md#exact-to-internal) with $`H=2K_c`$, $w=2$ and rank width $`K_c-1`$. The signed advantage is exactly $`1/K_c`$, proving 2. Likewise 3 gives 4 by choosing $`2^{c-1}\ge C`$. Freezing the tape gives external laws. For a direct conversion from a positive coefficient to **some** exact budget, choose a possibly negative $c$ with $`2^{c+1}\le\lambda/2`$, then use [(3)](calibration.md#external-mean-to-exact) at gap at least $`\lambda\beta_N/2`$. The next construction gives the stronger transfer from 2 to 3. It also explains the change of length in these equivalences.

## Transferring the advantage directly

Fix $a,k,A$. Let $`b\ge2`$ be a sufficiently large **constant integer** and put

```math
m=\lfloor N^{1/b}\rfloor,\qquad
T=\left\lfloor\frac{2^{L-k-1}}m\right\rfloor.
```

For every large $N$ and every nonconstant $`g\in U_A(m)`$ form $F$ from the OR of $T$ private copies, then add the essentiality guard from [the earlier copy comparison](https://github.com/amcnamara/research-complexity/blob/c57e8ecd89d21cdb7e7681a17c0ed6bd29b9e0f9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/copies.md#transfer-at-individual-lengths). Explicitly OR the vote with one fresh bit AND the OR of the other $N-1$ bits. There are spare inputs because $`Tm\le N/2`$. With the guard off the vote is recovered. With it on, every other input is essential, and a spare one with all ballots low witnesses the guard. Constant $g$ needs no reduction.

**Source budget.** Use local Hamming weight on each copy as rank in $[0,m]$. Each even cut is a weight threshold. Each odd cut needs the ordinary answer on one weight only. At weight $i$ a negative literal means at least $i$ ones outside its position. Two banks of prefix and suffix threshold tables and at most $m+1$ splits per excluded position compute all missing literals at that weight in $`O(m^2)`$ gates. Propagate both signs through $g$, mask at the weight boundaries, and pay $`O(m^A+m^2)`$ per cut.

With $S$ the sum of weights and $Y$ the number of high ballots, sort all even and all odd cut outputs separately. They contain respectively $S$ and $S+Y$ ones. At the live rank $j$ test $`S+Y\ge j+1`$. This is [Fathi's common rank, Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=11), with two [binary sorting networks](https://doi.org/10.1145/1468075.1468121). The bisection decoder uses at most $L-k$ NOTs since $`Tm+1\le 2^{L-k}`$. The total charge is

```math
O\left(Tm(m^A+m^2)+Tm\log^2(2Tm)+N\right)\le N^a
```

eventually if $`1+\max(A,2)/b\lt a`$. This is where the starting exponent above one is used. We make no reduction from arbitrary polynomial sources to a linear-size source guarantee here.

**Receiver budget.** Give $F$ a one-NOT law of signed advantage $`\gamma_N\gt0`$ and mean gate cost $s$. Fix guard and spares low. As in [the sampling comparison](calibration.md#external-mean-to-exact), use $`J=\lceil 16(N+1)/\gamma_N^2\rceil`$ samples. Retain advantage at least $`\gamma_N/2`$ and total cost at most $4J(s+1)$. The vote then has a score of width at most $`2/\gamma_N`$ with positive cost $`P=O(J(s+1)+J^2)`$ per cut. This argument uses the measured empirical gap directly in (4).

Write $`w_P(g)`$ for the minimum width with positive cost at most $P$ on **each** cut. By [Fathi, Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9) for the OR quota on disjoint endpoint-preserving ballots, $`Tw_P(g)\le w_P(\text{vote})`$. Therefore

```math
w_P(g)\le\frac{2}{T\gamma_N}\le
\frac{2^{k+4}m}{N\gamma_N} . \qquad (7)
```

Here $`Tm\ge2^{L-k-2}\gt N/2^{k+3}`$ eventually. No common internal gate order across the draws or reconstruction of the source ranks is needed. The extraction pays for the full sampled vote, then $`O((w_P(g)+1)(P+1))`$ gates for decoding one bit.

For $`\gamma_N\ge\lambda\beta_N`$, choose also $`b\gt 2^{k+5+c'}/\lambda`$ for the requested fixed $c'$. Since $`\log_2 N\ge b\log_2 m`$, (7) is strictly below $`m/(2^{c'+1}\log_2 m)`$, hence below $`K_{c'}(m)`$ by (6). Integer width therefore fits **at most** $`p_{c'}(m)`$ NOTs. If $`s\le N^B`$, then $`P=O(N^{B+3}+N^6)`$ up to a constant depending on $`\lambda`$. The length change obeys $`m^b\le N\lt(m+1)^b`$. Thus the exact receiver costs at most $`O(m^{1+b\max(B+3,6)})`$ gates with fixed constants. Set $`N=m^b`$ to obtain all large $m$. This proves 3. An arbitrarily stronger coefficient in 4 can now be obtained with a different fixed exponent.

## Length quantifiers and the actual HOST decision

The inequalities hold **at individual lengths**. In item 2, one polynomial upper simultaneously for all eligible bits at infinitely many $N$ gives the corresponding upper in item 3 at infinitely many root lengths $m$ for each fixed choice of parameters. The subsequence can change. This gives no eventual upper. In the other direction, an exact lower defeating a given output power at $m$ defeats the corresponding input power throughout $`m^b\le N\lt(m+1)^b`$, once constants are absorbed.

Consequently a worst-case superpolynomial lower at a **single** fixed margin on any $`U_A`$, infinitely often, implies failure of every positive coefficient at every fixed polynomial cost infinitely often on each $`V_{a,k}`$. The same implication preserves eventual domination of every power. Conversely a superpolynomial lower for one positive coefficient, even against internal laws with the tape of item 4, forces a fixed-margin exact lower by the explicit switch, choosing $c$ once to meet that coefficient. For a specified tape cap ensure that it allows $`p_c+1`$ bits. The same conclusions hold for external or unrestricted internal laws subject to the given size and NOT costs.

These worst-case statements can use one sequence of witnesses. For the subsequence assertion pick successively larger lengths defeating cost $`N^i`$ at coefficient $1/i$. For eventual domination use successive onset lengths beyond each of which this defeat holds at every length, taking $i$ to grow stepwise. At unused lengths choose AND. This is a nonuniform selection. In particular, even if **each family** in the class separately has its own positive coefficient, degree and onset, item 2 follows. Otherwise the first diagonal would be a counterexample. These selections do not produce an explicit uniform hard family.

For the **same prescribed bit** without a universal hypothesis, success for one fixed coefficient implies an exact upper only at the margins reached by (3). Success for **every** positive coefficient gives every fixed exact margin, and conversely, by (6). A lower bound at $`p_c`$ for HOST's larger allocation would rule out, on that very family, an external one-NOT law at (1) with $`K=K_c`$ or any guarantee with the slack in (3). This would rule out item 2 by the universal transfer. A law on the easier control, or an atlas of laws on separate anchor restrictions without a single global law, supplies no such answer for the larger allocation.
