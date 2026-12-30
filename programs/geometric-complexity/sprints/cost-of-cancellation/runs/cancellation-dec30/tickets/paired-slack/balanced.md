# Balanced splits and defects with arbitrary large entries

**Claim.** Suppose the selector sets in the prefix test realize every $\ell$-element trace on a fixed set of $4\ell-1$ labels. For each trace choose one representing split and one order tuple arbitrarily. Columns are words supported on $\ell$ of these labels. Choose one $q_B\in Q$ per column, shared across the entire test. Write $m_A$ for the payload size of the chosen row with trace $A$ and normalize by

```math
 D_A=m_A^2+1-\ell^2 .
```

Use $\mathbb E_0,\mathbb E_1$ for uniform averages over pairs with intersections of sizes zero and one respectively. If the matrix of **paired** slacks has nonnegative rank $r$, then

```math
 \frac14\le
 \mathbb E_1\frac{h_Q(w_A)-w_A\cdot q_B}{D_A}
       +r\,2^{-\Omega(\ell)} .                                      \qquad (9)
```

The same statement holds with arbitrary additional nonnegative errors included in the numerator. In particular an average of at most $1/8$ forces $`2^{\Omega(\ell)}`$ factors. There is no upper bound required on the disjoint entries or on any individual error. All splits of size $\ell$ on $4\ell-1$ labels meet the trace hypothesis. For $Q=0$ even a single arbitrary center per such split forces exponential size on any common outer lift. This extends the [sparse selector comparison](sunflowers.md) to a linear-size selector set with a different proof. The [zonotope example](prefix.md) still rules out a general lower bound from these tests.

## A rectangle inequality after capping only one side

The input is the **rectangle case** of [Braun, Fiorini, Pokutta and Steurer, v3, 16 May 2014, Lemma 4, equation (6)](https://arxiv.org/pdf/1204.0957v3#page=10), a quantitative form of Razborov's corruption bound. Use their two uniform layers above with $\epsilon=1/4$. For every rectangle $R$, writing $\mu_i$ for the corresponding probability,

```math
 \tfrac34\mu_0(R)-\mu_1(R)\le \eta,\qquad
 \eta=2^{-\ell/(256\ln 2)+O(\log\ell)} .
```

This is an external published line of work. We take the stated preprint version as input, without auditing its proof. Its function bound uses the maximum on the two layers, which need not be small for the paired table. Here is a reduction with a square root loss in the error.

First let $E=\bigcup_i U_i\times V_i$ where the $U_i$ are disjoint and the $V_i$ are disjoint. Keep each index independently with probability $`a=\sqrt{\eta}`$ for sufficiently large $\ell$. The product of the two unions on kept indices is a rectangle. A point of $E$ is covered with probability $a$, and every other point with probability at most $a^2$. Taking expectations of the rectangle inequality gives

```math
 \tfrac34\mu_0(E)-\mu_1(E)\le\eta/a+a=2\sqrt{\eta}.
```

Next let $E$ be a positive superlevel set of a nonnegative product $f(A)g(B)$ at threshold $t\gt0$. Remove columns with $g(B)=0$. Compare $f(A)$ with $t/g(B)$ by ranking both lists together, breaking equality with the row higher and assigning distinct ranks within each side. This uses at most $4\ell+1$ bits since the number of rows and columns together is at most $`2^{4\ell}`$. For each possible first differing bit, the rows with bit one and columns with bit zero form rectangles grouped by their equal preceding strings. For that bit the rectangles are disjoint on each side. The pieces for different bits are disjoint as sets of pairs. Adding their inequalities therefore bounds the excess by $2(4\ell+1)\sqrt\eta$.

Integrate in $t$ from zero to one. For each product this gives the same estimate on its value capped at one on **both** layers. Summing over products in a factorization of $X$ of width $r$, the sum of caps dominates $\min(X,1)$ and is at most $X$. Consequently

```math
 \tfrac34\mathbb E_0\min(X,1)-\mathbb E_1 X
 \le 2r(4\ell+1)\sqrt{\eta}.                                       \qquad (10)
```

The grouping is the elementary first-difference argument for comparisons. Subsampling the common prefixes in the rectangle estimate avoids any finite precision assumption on the real factors. This step only uses auxiliary randomness in a proof of a deterministic inequality.

## Apply the estimate

Take $X$ to be the numerical slack divided by $D_A$ row by row. This positive scaling preserves nonnegative rank. On disjoint pairs the original slack equals $D_A$, so the capped sum is exactly one. On a singleton pair the word has one active selector and $\ell-1$ active payload labels. The word's target slack is at most $2(\ell-1)(m_A-\ell+1)$ by taking the most expensive positions. This is at most $D_A/2$. Indeed $m_A\ge3\ell-1$ and

```math
 D_A-4(\ell-1)(m_A-\ell+1)
 =(m_A-3\ell+1)(m_A-\ell+3)+2\ell+2 .
```

Apply (10) to get (9). For a lift of the sum this applies simultaneously to every choice of the $q_B$, since every lifted support inequality uses the same underlying inequality slacks. No assumption about uniqueness of the optimizer is made. The estimate gives a necessary change in the average singleton entries. **Replacing them by the unperturbed values is the missing step** in an unconditional transfer.

At fixed $\ell$ the balanced argument does not give the linear dependence on the number of distinct selector sets in (6). Conversely the constants in the sunflower argument do not yield the linear-selector exponential here. The elementary reductions in this note are author calculations, with priority open.
