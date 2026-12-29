# Dispersion of partial answers under arbitrary positive reuse

**PRODUCT · circuit · candidate.** Fix a typical augmented matrix and the two exact uniform sign laws of [the common-base experiment](fresh.md#experiment). Use $`k=g-1`$ unless indicated. Write $`n=2M`$. Choose a family of bits **after** fixing the matrix and laws. These may share producers and query the very same underlying solutions. We test the proposal to keep a distribution-dependent part of a larger computation and recover the desired advantage by recombining its answers.

## A bound on any increasing combination

Let $`X,Y`$ be the independent completions conditional on the good base $S$ as in the experiment. Let $`H=(H_i)`$ consist of any Boolean signals, even signed and of unrestricted complexity for this obstruction. Define

```math
 \epsilon_i=\Pr[H_i(X)=1,\ H_i(Y)=0].
```

Write the tested bit as $`G(T,H(T))`$, with $G$ increasing in both arguments on the full product of cubes. This includes every cut of a positive circuit, with bypass wires from raw positions permitted. Suppose that for each base and fixed signal vector $z$, the residual function $`T\mapsto G(T,z)`$ on the two **ordinary** fresh slices with the base inserted can be evaluated by a single adaptive tree reading at most $J$ raw entries. Unlimited computation between observations is permitted. Then

```math
 \mathbb E_\mu G(T,H(T))-\mathbb E_\nu G(T,H(T))
 \le\sum_i\sqrt{\epsilon_i}+2^{-\Omega(Q)} .                  \qquad (7)
```

Indeed set $`p_i=\Pr[H_i(X)=1\mid S]`$ and $`q_i=\Pr[H_i(Y)=0\mid S]`$. Freeze bit $i$ at one if $`p_i\ge q_i`$, zero otherwise. The probability of the first answer exceeding the frozen bit plus the probability of the second falling below it, given $S$, is $`\min(p_i,q_i)\le\sqrt{p_i q_i}`$. By conditional independence and Cauchy-Schwarz its expectation is at most $`\sqrt{\epsilon_i}`$. Use the union bound and monotonicity in the signal wires. With $`z=z(S)`$ frozen, compare the raw dependence using the last part of [the transcript estimate](fresh.md#why-many-adaptive-zero-replies-are-allowed). Restore the original marginals at total cost $`2^{-\Omega(r)}`$. This proves (7). The same calculation works if the tree hypothesis holds only at this one frozen vector per base. Exceptional bases cost their probability. Even an approximate tree suffices if its errors on both conditioned and both ordinary slices are added.

There is no product or independence hypothesis **between** signals. Repeated use of a bit costs just one term in (7). One can additionally drop any collection of simultaneous exceptional events at their total probability on the experiment if the corresponding comparison to a frozen vector is already known off those events.

## A partial solution with few further observations

Suppose a reversal of bit $i$ requires at least one of the following.

* From $S$ and at most $`\lfloor J/2\rfloor`$ adaptive raw observations of $X$, a list contains a coefficient vector representing the mark and supported in $X$.
* From $S$ and at most $`\lfloor J/2\rfloor`$ adaptive raw observations of $Y$, a list contains a functional taking value one on the mark and vanishing on all columns enabled by $Y$.

For any fixed polynomial number of proposals, even using different trees, $`\epsilon_i\le 2^{-\Omega(Q)}`$. It is enough that a reversal entails the success of a proposal. No bound on the computation which recognizes that success is used. The base itself could have been processed by an arbitrarily powerful calculation in this necessary condition.

To prove this, refine the set of good bases in the experiment by demanding that the mark is outside the span of $S$ and **any** further $Q$ pool columns. For a fixed $S$ the failure probability over the matrix is at most

```math
       (N+1)^{Q+1}2^{-r-2g+Q}=2^{-\Omega(r)}.
```

Here the mark is independent of all ordinary columns. Averaging and Markov again give a loss of at most $`2^{-\Omega(r)}`$ in both the typical matrices and the fraction of bases. One may simply count the new exceptional bases as errors in (7).

On either ordinary slice the first half of a proposal's probes sees fewer than $`\lfloor Q/2\rfloor`$ fresh ones except with probability $`2^{-\Omega(Q)}`$, as in the transcript argument. Given the resulting transcript the remaining fresh positions are uniform at the remaining weight.

1. A valid representation requires more than $Q$ pool positions. Reject immediately if it uses a known zero or represents the wrong vector. Verify any $`\lfloor Q/2\rfloor`$ of the unobserved required ones. Their chance of all being enabled is at most $`(s_j/(N-J))^{\lfloor Q/2\rfloor}`$.
2. A proposed separating functional must already vanish on the base. Its nonzero evaluations on the pool number at least $`\lfloor M/32\rfloor`$ by the row distance, allowing for the mark. From the unobserved such positions query $`\lfloor J/2\rfloor`$ more. The chance of seeing only zeros is at most

```math
          \exp\left(-\frac{\lfloor J/2\rfloor(r-Q)}{N}\right)=2^{-\Omega(Q)} .
```

Each necessary verification, including selection, reads at most $J$ entries in all. Thus the transcript bound transfers the estimate to the genuine conditioned slice. A union bound suffices. This works even for $`2^{o(Q)}`$ proposals, including lists given implicitly by affine spaces of dimension $`o(Q)`$. One can also specify just the required fresh support positions in the first case, or just a linear fraction of pool positions that must be absent in the second. This shows dispersion of the **witnesses themselves** after substantial common information, despite each individual success having just $`2^g`$ solutions and each failure $`2^{3g}`$ normalized separators. The witness obstruction works even at $`k=1`$, where [one omission](compression.md#a-diagnostic-at-one-step) already achieves the required advantage.

One may include whole trial outcomes of [the simultaneous local-table test](../../reports/2026-12-29-054629-local-tables.md#the-local-rule-being-tested) at `65893f0bff7ba4f0ca7eda6f6715f6ec64876cf5`. Indeed for a fixed bank of size $`B_0`$, use its parameters $`(B_0+1)^R\le2^{M/1024}`$, $`(p+1)b\le R`$, $`(p+1)q\le M/256`$ for the number $p$ of coefficient queries, $b$ equations per group and tuple width $q$. The large-support union bound there only replaces the conditioning loss $`2^{11g^2}`$ by $`2^{16g^2}`$ on our matrices. Its simultaneous survival conclusion still holds with error $`2^{-\Omega(M)}`$ on the original laws. Freeze those particular outputs at survival, or its opposite for a complemented bit. This use requires entire trials as defined there. Intermediate flags can vary.

## Partial answers with bounded influence on a reversal

Here the signals need not encode valid representations. For a signal designate **one endpoint**. From that endpoint alone, after seeing its entire mask, assign nonnegative charges $`c_i`$ to ordinary positions $i$. Let $`\sum_i c_i\le q`$ and $`c_i\le d`$ with $`d\gt0`$. Assume every reversal on a success and failure from our laws requires

```math
              \sum_{i\in Y\setminus X}c_i\ge b\gt0 .
```

If $`1\le j\le Q`$ and $`(j-1)d\le b/2`$, then the signal has reversal probability at most

```math
       (1+\delta)\left(\frac{2q(r+k)}{bM}\right)^j
                      +2^{-\Omega(r)} .                                  \qquad (8)
```

For charges chosen at $X$, condition on $`S,X`$. The relevant positions lie in the fresh part of $Y$. For any $j$ different ones, (6) bounds their joint presence by $`(1+\delta)((r+k)/M)^j`$. For charges chosen at $Y$, first enlarge $`Y\setminus X`$ to $`Y\setminus S`$. Restore the marginal of $`(S,Y)`$ with total variation error $`2^{-\Omega(r)}`$. Conditional on $Y$, the $`r+k`$ discarded positions are uniform in $Y$. This gives the same upper bound. It matters that in the second argument the charges cannot be selected using $S$.

Sum the products of charges over **ordered** tuples of $j$ distinct positions hit. The expectation is at most $`(1+\delta)(q(r+k)/M)^j`$ in the respective comparisons. On total charge at least $b$, after each of the first $`j-1`$ choices at least $`b/2`$ remains, giving a sum of products at least $`(b/2)^j`$. This proves (8). With contributions from both ends, use (8) twice at half the required total. For integer unit charges and integer $`b\le Q`$, one can instead take all $b$ hits and bound by $`(1+\delta)\binom{\lfloor q\rfloor}b((r+k)/M)^b`$ plus the same error.

### Examples and scales

Consider any signal forced low for score below $`a-w`$ and high at score at least $a$, where the score is $`|T|-W(T)`$. In the intervening $w$ positions permit **arbitrary** activity, including full signed computations with all permissions. A reversal requires $`W(Y)-W(X)\ge k-w+1`$. A sufficient upper bound on this difference is the charge on $`Y\setminus X`$ selected at either endpoint.

* For a set of omitted positions use its indicator as charges. Global count guards on exact spans with arbitrary behavior off the target layers inside the guards are included.
* More generally take $W$ to be the maximum over any number of records, each a constant plus a nonnegative weighted sum of increasing predicates. For the winning record on $Y$, for each true predicate choose a set of present positions forcing it. Charge the weight to every such position. Each lost true predicate loses a position, and $`W(X)`$ is at least the value of that same record on $X$. It suffices that one such choice obeys the bounds on total and individual charges. Overlaps are paid by addition. The maximum may use records expensive to recompute, or may reuse a common set of partial answers.
* The dual version uses the omitted load on absent positions. Apply the same guard to the complemented mask, reverse the signs of the answer and interchange the laws. The fresh change is still $`Y\setminus X`$. The winning record is now selected on the complement of $X$.

For $`d=1`$, $`b\to\infty`$ with $`b\le g`$ and $`q\le M^\beta`$ for any fixed $`\beta\lt1`$, (8) is smaller than every inverse polynomial. Even $`q\le M 2^{-\ell/\sqrt b}/\ell^4=M^{1-o(1)}`$ works. Take $`j=\lceil b/2\rceil`$ and use $`r=O(\ell^3)`$. At a specified degree $`a_0\ge0`$, a sufficient budget per bit for $`O(M^{a_0})`$ bits to have total contribution $`o(1/(M g^{1/3}))`$ in (7) is

```math
       q\le\frac{bM}{2(r+k)}2^{-(4a_0+8)\ell/b} .
```

Indeed the square root loss leaves at most $`O(2^{-(a_0+2)\ell})`$ per bit. The bound also gives a quantitative obstruction at constant $b$ if the right side is useful. This is a test of a scalable mechanism. For $`k=g-1`$ even guard width $`w=g-b`$ can leave such a diverging deficit. The obstruction is simultaneous with the witness and local-table tests. All may feed the same arbitrary monotone receiver allowed by (7).

## Consequence and limit

Fix **any** polynomial degree and $`16\le g\le\ell`$ tending to infinity, on any subsequence. On the same pair of dense laws, the advantage of this class is $`o(1/(M g^{1/3}))`$. Positive work **outside** the class may be done before the cut. If only the indicated answers reach the receiver and it has the stated residual observations, even perfect sharing and unlimited computation inside the receiver cannot help. In particular the conclusion applies to such cuts of cubic circuits and of much larger circuits. Conditional on a base, enough information has to cross the cut to distinguish the true completion from very many alternative continuations.

Equivalently, for advantage $`\eta=1/(M g^{1/3})`$ with $h$ cut signals and the stated raw residual, **some** signal has reversal probability at least $`(\eta/(2h))^2`$ for large orders. A reversal on many pairs need not itself be a test of positive mean advantage. A raw variable illustrates this on the dense laws. An unrestricted computation can also retain a large raw subcircuit after freezing, or make a representation available using many more probes. The bound does not apply to every circuit. In particular, the [joined prefix test](../l3-joined-weights/supplier.md) at `bef9da7ab8d39e91a80e31a690f671b8fd67a8e5` propagates all label flags along the actual permissions. Its accepting flags can encode a **whole** supported vector using a calculation that reads all positions. In a successful trial they do not have to be selected by a tree as in the witness test. The theorem limits the proposed ways of reducing this work, without contradicting that construction.
