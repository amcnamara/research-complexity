# How many different count requirements must be bought?

**HOST · family · candidate.** In [the construction](signals.md), all count vectors in the indicated ranges are listed, and an input chooses one. Could we improve the interval length by listing only strategically chosen vectors, switching the entire system of buckets when choosing a vector, or allowing some error in the totals? Here is a price lower bound tolerating all three changes. It needs neither the signed implementation nor its consistency rule.

Use the same prime $`m=\Theta(L^2\ell^3)`$, $`L=\log_2 n`$ and $`\ell=\log_2 L`$. Fix $`\lambda\gt3/2`$, $`0\lt\delta\lt1/2`$ and constants $`C_0,C_1,C_2\gt0`$. Let $`1\le D\le C_0 L`$ be integral. Fix **one** weight $p$ between $`\delta m`$ and $`(1-\delta)m`$. Each term in a list of $N$ terms may use its **own** nonempty finite set of rows partitioning the $m$ positions into cells, with its own fixed nonnegative integer quotas $`b_U`$. Impose the following.

1. In each row the union of any at most $D$ cells has size at most $`m/\ell^\lambda`$.
2. For any two distinct positions, in a fraction at most $`C_1/D`$ of the rows they are in the same cell.
3. Whenever the term accepts at weight $p$, the word meets all its cell quotas, and the sum of quotas in each row is at least $`p-C_2D`$.

The third condition is only an implication. All other behavior and all extra signals are unrestricted. The rows can differ in size and shape, both within and across terms. The terms may be chosen after the target function is fixed. Each term may be shared across any number of uses.

**Claim.** If the list covers the true seed words at weight $p$, put $`R=\min(m,D^2\ell^\lambda)`$. Then

```math
\log_2 N=\Omega\big(R\log_2(2m/R)\big),\qquad
N\le n^A\ \Longrightarrow\space
D=O_A\left(\sqrt{L/\ell^{\lambda+1}}\right). \qquad (1)
```

All constants may depend on the fixed parameters. It is enough to cover even a fixed positive fraction of the test set below. This gives the matching scale for [the masked construction](signals.md#assembly-and-one-price). It also applies to a window of $`D+1`$ weights whose terms have quotas summing to the starting weight and serve interior weights within $D$ of it. One cannot count an implicit set of exponentially many proof trees as separately bought gates. The price consequence is for a polynomial list of term outputs or a representation giving such a list.

## A common distribution of yes inputs

Fix a single true image $S$, for instance the identity image of size $`k=o(m)`$. Take $`M=2\lfloor\delta m/4\rfloor`$ free positions outside it, and pin $`p-M/2`$ ones including $S$ among the others, all remaining bits zero. These choices fit since $`p-M/2\ge k`$ and $`p+M/2\le m`$ eventually. Take the free bits independently fair and finally condition them to have weight $`M/2`$. Conditioning costs at most $`M+1`$ by the binomial mode. All outcomes are genuine seed yes words. **The same law tests every term**, even when their partitions differ.

## Rank of sampled and trimmed rows

Fix one term. In each row discard the $D$ largest cells from the analysis, retaining the original quota constraints for the rest. There must be more than $D$ nonempty cells by condition 1 for large lengths. The discarded set has size at most $`m/\ell^\lambda`$ and every remaining cell has size at most $`m/(D\ell^\lambda)`$.

Sample $D$ rows independently and uniformly with replacement. For distinct positions $`v,w`$, let $`p_{vw}`$ be their probability of appearing together in a retained cell of one sample. Let $`Z_{vw}`$ count such appearances. Then

```math
\begin{aligned}
\sum_{v\ne w} p_{vw}
&\le m^2/(D\ell^\lambda),\\[0pt]
\mathbb E Z_{vw}^2
&=Dp_{vw}+D(D-1)p_{vw}^2
\le(1+C_1)Dp_{vw}.
\end{aligned}
```

The first inequality counts ordered pairs within retained cells, the second uses condition 2. Fix a sample with $`\sum_{v\ne w}Z_{vw}^2\le(1+C_1)m^2/\ell^\lambda`$. This choice depends on the term and may be made before seeing any input. Sampling only $D$ rows will also keep the quota slack inexpensive.

Form the incidence matrix of retained cells in these rows, with a column per position and repetitions allowed. On **any** subset of at least $`M/2`$ free columns let $G$ be their Gram matrix. The original discard bound and the global squared sum give

```math
\begin{aligned}
\mathop{\mathrm{tr}}\nolimits G
&\ge D(M/2-m/\ell^\lambda)=\Omega_\delta(Dm),\\[0pt]
\mathop{\mathrm{tr}}\nolimits(G^2)
&\le mD^2+(1+C_1)m^2/\ell^\lambda .
\end{aligned}
```

Cauchy–Schwarz on the nonzero eigenvalues bounds the real column rank below by the square of the first expression divided by the second, hence by $`\Omega(R)`$. This works without a union bound over subsets.

## From rank to price

Take $`s=\lfloor c_0 R\rfloor`$ with $`c_0\gt0`$ small enough that every remaining set of at least $`M/2`$ columns contains $s$ independent ones, and $`s\le M/16`$. Greedily remove

```math
b=2\lfloor M/(4s)\rfloor
```

disjoint groups of $s$ independent columns. Each group may span a different subspace. There are enough columns at every step, $b$ is even and $`b=\Theta(m/R)`$.

For clarity the point probability estimate we need is the independent-group case of [Ferber, Jain and Zhao, Theorem 1.11, p. 5](https://arxiv.org/pdf/1808.07222#page=5). Condition on all free bits outside the groups before imposing the weight condition. After subtracting the deterministic contributions, any one vector of exact cell counts has probability at most

```math
\left(2^{-b}\binom{b}{b/2}\right)^s
\le (b+1)^{-s/2}. \qquad (2)
```

Here is the argument for these integer columns. Integrate over the unit torus of the row dimension. Orthogonality of the characters gives the atom as the integral of the target phase times the product of the characteristic functions of the $b$ groups. Take absolute values and apply Hölder with exponents $b$. For each group the integral of its absolute characteristic function to power $b$ equals the probability that two independent sums of $`b/2`$ copies of this group agree. Column independence makes this coincidence equivalent to equality of the multiplicities of each column. Each multiplicity is binomial with $`b/2`$ fair trials, independently within a group. The probability is therefore the left side of (2), by the binomial convolution. Taking the product of the $b$ roots gives the same bound. The second inequality follows by induction in steps of two using the ratio $`(b+1)/(b+2)`$ and $`(b+1)(b+3)\le(b+2)^2`$. The proof uses only the group ranks, and works without an ambient dimension factor.

At weight $p$ the total number of surplus ones relative to the quotas in any row is at most $`C_2D`$ on acceptance. All recorded cell counts in that row can therefore be specified by a list of at most $`\lceil C_2D\rceil`$ cell names with padding and repetitions, added to the fixed quotas. Empty cells can be ignored. If some empty cell needs a positive count or total demand exceeds $p$, the term cannot accept. There are at most $m$ nonempty cells per row, so the number of candidate vectors in the sample is at most $`(m+1)^{D\lceil C_2D\rceil}`$. No enumeration of proofs is used.

Union over these vectors and condition on the weight. By (2) each term has acceptance probability at most

```math
(M+1)(m+1)^{D\lceil C_2D\rceil}(b+1)^{-s/2}.
```

The base-two logarithm of the first two factors is $`O(D^2\ell)=o(R)`$ uniformly. Indeed $`D^2\ell/(D^2\ell^\lambda)=o(1)`$ and $`D^2\ell/m=O(1/\ell^2)`$. The last factor has logarithm $`-\Omega(R\log_2(2m/R))`$. Summing this bound over the list proves the first assertion in (1). A polynomial list first forces $`R=O_A(L)`$, and therefore $`\log_2(2m/R)=\Omega(\ell)`$ and $`R=D^2\ell^\lambda`$. Substituting back yields the claimed bound on $D$.

## Scope and controls

The rows in [the construction](signals.md#counts-within-each-requirement) obey conditions 1 and 2. At a positive starting weight they have no slack, and each of their within-interval alternatives has slack at most $D$. Their price exponent for profiles matches (1) at the claimed scale since $`R=\Theta(L/\ell)`$ there. The bound remains if different terms use different sets of rows, or a designer omits unrealized profiles. The conjunction may also impose arbitrary extra tests. What matters is that it entails the quota tests with these properties. Arbitrary ORs of mixed branches need not entail them. In particular the need for simultaneous coverage by such a list is a genuine additional condition.

The weaker idea of simply counting different realized vectors for a fixed partition would not by itself handle choosing the partitions separately. Counting the probability of a **single** term on one common distribution is what pays for those choices.

[Price.lean](Price.lean) verifies the cleared second moment bound, the rank dichotomy given the two trace inequalities and the abstract packing step, using `propext` and `Quot.sound`. The incidence calculation, spectral inequality, Fourier argument and price interpretation are hand proofs. [The finite test](price.py) checks the exact second moment on 155 samples with replacement, the trace controls for 495 retained matrices, and the point and conditioning bounds on 819 independent-group choices. Nine attain the unconditioned upper bound. Run `python3 -B price.py`.
