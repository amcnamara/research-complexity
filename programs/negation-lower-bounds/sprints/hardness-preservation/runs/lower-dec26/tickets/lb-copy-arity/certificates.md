# Density certificates for gates and for disjoint classes

Use the [design and lengths (10)](host.md) and $`k=\lfloor n/10^7\rfloor`$. The following gives the simultaneous good frame needed in the descent. We use two different kinds of certificates. The first works along a list of arbitrary depth by removing tables. The second incurs a density loss per use and will be used only a bounded number of times.

## Statement

Work first on one side with its own frame fixed, before the other frame is drawn. Let $X$ be the table with reference law $`\nu`$. A word on this side and the fresh frame specify a cell of tables. Density means fraction in the cell, with its uniform conditional law. Set $K$ to the corresponding $`K_+`$ or $`K_-`$ of (10) and $`B=B(K)`$. Write

```math
M=2^{Bn},\qquad
\theta=2^{-1200 Bn},\qquad
\eta=2^{-2000 Bn},\qquad
\lambda=2^{-1300 Bn}.
\qquad (11)
```

Supply $`2^{o(n)}`$ real scores on the tables in a fixed order. These scores and all functions below may depend on the fixed frame. The following preparation uses no fresh frame.

1. Starting with every table eligible, at each score remove some of the currently eligible tables. Call the nested sets immediately before and after score $i$ respectively $`E_i`$ and $`E'_i`$. This is a restriction in the proof, with no change to score evaluation.
2. After determining these sets one can supply $`2^{o(n)}`$ families of table sets. Within **one** family the sets must be disjoint, with no limit on their finite number. They can depend on the eligible sets.

Except with probability $`o(1)`$ over the fresh frame all the following hold.

* Every word's cell has final eligible density at least $`1/2`$.
* **Score.** For every table in $`E'_i`$ in a word's cell one can fix at most $k$ coordinates of that word so that on **all** extensions the fraction of the cell in $`E_i`$ with at least as good a score is at least $`\lambda`$. Prefer high scores on the positive side and low on the negative.
* **Disjoint sets.** For any supplied set with density $`p\ge 2\eta`$ in a word's cell there are at most $k$ coordinates of the word such that every extension has density at least $`p\,2^{-50n}`$ in that **same** set.

Once this is proved on each side, fix a pair of frames satisfying both conclusions. Independence and a union bound suffice. In particular there is no need for one side to predict a center chosen using the other frame.

## Proof

We recall the inputs from the [ordered prefix argument](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/prefix.md) and spell out the density and disjoint-set changes.

First, for a particular score, apply [ordered removal](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/prefix.md#removing-inputs-before-seeing-the-cell) with parameters $`M,\theta`$ to the current set in order of preference, breaking ties arbitrarily. It removes $`\nu`$-mass at most $`1/M`$ and except on reference cell probability at most

```math
2^{1+\sigma}e^\zeta M^{1-\alpha}\theta^\sigma
```

each remaining member has prefix density at least $`\theta`$ in the **old** set. Here $`\sigma=1-\alpha-\beta`$. The parameters $`(\alpha,\beta,\zeta)`$ are $`(0,1/2,n\ln 2)`$ for positive and $`(1/2,1/2-1/300,0)`$ for negative. These use [the two reference laws and kernels](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/tables.md#frames-cells-and-the-available-estimates). In brief, a steep score on the ordered set is scaled to give normalized conditional load at most $M$ per table, removing exactly the downweighted tables. For any survivor at least half of the load in the cell then comes from its prefix. The conditional product moment at exponent $`1+\sigma`$ bounds the probability of a smaller prefix as displayed. We use the proof with the original positive mask law, since changing the permutation that multiplies a uniform mask does not change that law.

There are fewer than $`2^{45n}`$ words on each side and each fixed word's cell law is dominated by $`K^n`$ times the reference law. Since $`\sigma\ge1/300`$, the total failure probability per score is at most $`4\cdot 2^{(46+\log_2 K-3B)n}`$. The final removed mass is at most $`2^{o(n)}/M`$. Averaging its fraction in a reference cell recovers that mass. Markov's inequality and the same word and density factors give the first conclusion and leave all the prefix estimates valid with probability $`1-o(1)`$.

Second, for each table set $S$, use the [nonnegative expansion with its mass factor](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/tables.md#keeping-the-mass-factor). At a fixed frame its cell densities as a function of the word are a sum of nonnegative weights on partial assignments consistent with the word. Let $`R_S`$ be the sum of **all** weights of width greater than $k$, even those inconsistent with the tested word. In the norm over the fresh frame we have

```math
\|R_S\|_2\le\Delta\sqrt{\nu(S)},\qquad
\Delta=(2\sqrt K)^n T(K)^{-(k+1)}\le 2^{-4999 B n}.
\qquad (12)
```

Indeed at each node take a minimum of conditional averages and the excesses over that minimum. A specified free coordinate costs at most $`\sqrt K`$ in norm. For a fixed coordinate, summing the norms over its local symbols costs at most $`\sqrt K\sqrt{|I|^3\delta}\le\sqrt K/T(K)`$ by (10) and the one-node bounds in [the host calculation](host.md#table-estimates-retained). Apply in the indicated order, still integrating the unprocessed tables, starting from squared norm $`\nu(S)`$. There are at most $`2^n`$ coordinate domains. The renaming of the enlarged pigeon indices, fixed by the frame, costs no additional mass. Finally $`(k+1)10^7\ge n`$, giving (12).

For a disjoint family $`\mathcal S`$ the probability that even one $`R_S`$ exceeds $`\eta`$ is at most

```math
\sum_{S\in\mathcal S}\frac{\Delta^2\nu(S)}{\eta^2} \le\Delta^2/\eta^2 .
```

We need no union bound over the parts of a partition beyond this sum. Aggregate the narrow coefficients with identical partial assignments after renaming. At most $`(16!+1)^n\le 2^{46n}`$ remain. If density $`p\ge2\eta`$, at least $`p/2`$ comes from these narrow terms. A consistent term of weight at least $`p\,2^{-50n}`$ persists under every extension of its assignment. This proves the third conclusion, including uniformity over the subexponential number of families.

For the scores add a disjoint family at each level of a dyadic tree on the ordered eligible tables. The tree has $`O(n)`$ levels because the local alphabets and all lengths are fixed constants. Every prefix is a disjoint union of at most one interval per level. Outside the same type of exceptional event its total broad weight in the sum of these expansions is at most $`O(n)\eta\le\theta/2`$. Combining equal narrow coefficients again gives a term of weight at least $`\theta\,2^{-50n}\ge\lambda`$ on any prefix guaranteed by removal. This proves the score conclusion. It is crucial that a survivor supplies a prefix in $`E_i`$, while using that same score from a **later** gate ensures survival in $`E'_i`$.
