# Weak count signals multiply interactive learning cost by inverse squared bias

**VALUE · j20-value-weak · 20 December 2026 · starting `03654920b`.** For the separated hidden-count family and inverse polynomial bias $`\alpha`$ tending to zero, the optimal total number of reply bits is

```math
\Theta_d(n^2\log n/\alpha^2)
```

even with arbitrarily interleaved access to groups of $n$ independent observations. The proof uses a comparison of local probabilities at **three** biases. It keeps the cost of learning a reusable law separate from the cost of storing or sampling that law.

## Task, prior evidence and test

Use the family of [`1779787cb` (2)–(4)](j20-value-hidden-count.md#a-hidden-family-with-exact-low-order-agreement). Each observation is a full word on $`dn`$ labeled bits in $n$ hidden blocks, for fixed $`d\ge2`$. There is no informative count reading. Each block has a known prefix of $`d-1`$ bits and one last bit assigned by an unknown permutation $i$ from the separated collection. The word density relative to uniform $U$ is $`1+\alpha v_i`$, with $`v_i`$ the parity sign of the number of all-one blocks minus the low-order correction in that record. The common count histogram may be given. Write $J$ for the collection size. We use

```math
\log_2 J=\Theta_d(n\log n),\quad
|v_i|\le2,\quad \mathbb E_U v_i=0,\quad
|\mathbb E_U v_i v_j|\le 2^{-a n}\quad(i\ne j)
```

for some fixed $`a\gt0`$ and all sufficiently large $n$. Distinct laws have TV greater than $`\alpha/4`$. The correction is retained exactly.

All observers share the parameter, and each holds $n$ fresh independent observations. The referee sees only answers and independent randomness. Questions and scheduling are free functions of prior answers and coins. Observers may retain their local data, be visited any number of times and use private coins. All signaling costs reply bits, including any choice to stop. The task is identification with success at least $`3/4`$ for every parameter, or fitting a law within TV $`\alpha/8`$ at that confidence. By separation the latter also identifies the parameter. The main budget is total worst-case reply length. The lower bound will also hold in expectation on the uniform prior.

[`03654920b` (2),(4)](j20-value-total-interleaved.md) gave the fixed-bias bound by controlling high moments on every large subfamily and charging the first exceptional prefix. The prospective test was whether variance could replace the maximum log likelihood for weak signals. A first obstruction was a single fully specified row of probability $`2^{-dn}`$. The all-zero word has likelihood $`1+\alpha(1+o(1))`$ for every parameter, already too large for a one-sided likelihood allowance of $`(2^{dn})^{O(\alpha^2/n)}`$. The argument below charges such upward changes against the doubled-bias law.

## A local interpolation bound

Let $`u_i`$ be any centered functions in $`[-1,1]`$ under a finite reference $U$, with $`|\mathbb E_U u_i u_j|\le2^{-a n}`$ for distinct parameters. Write

```math
P_{i,s}=(1+s u_i) U,\qquad
R_{i,s}=P_{i,s}^{\otimes n},\qquad Q=U^{\otimes n}.
```

The parameter family and alphabet may depend on $n$. We prove that for any local event $E$, $`q=Q(E)\gt0`$, there are at most $`2^{C n}`$ exceptional indices. For every other index and all $`0\le z\le z_0`$,

```math
R_{i,z}(E)^2
\le \exp(C z^2 2^{-c n})\,q^{1-Cz^2/n}\,R_{i,2z}(E). \qquad (1)
```

Here $`C,c,z_0\gt0`$ depend only on $a$, and $n$ is sufficiently large. Zero-probability events are harmless. The exception set can depend on the event and is chosen independently of $z$. The controlling quantities are the bounded single-record scores and their centered inner products, invariant under relabeling of the observations. The local operation is an arbitrary event on **all** $n$ records. The exponent loss in (1) is proportional to the squared bias.

### Expansion by active coordinates

Fix $i$ temporarily and write $`Z(s)=R_{i,s}(E)`$. At each coordinate independently choose the tilted law $`(1+u_i)U`$ with probability $s$, or the base law $U$ otherwise. This realizes $`P_{i,s}`$. The flags are auxiliary proof variables and are not observed. Let $F$ be the set of tilted coordinates. In the joint law of the words $X$ and flags **conditional on $E$** put

```math
W=\sum_{j\notin F} u_i(X_j),\qquad
V=\sum_{j\notin F} u_i(X_j)^2 .
```

For $`0\le s\lt1`$ direct expansion gives the following identities.

```math
\begin{aligned}
(1-s)Z'(s)/Z(s)&=\mathbb E W,\\[0pt]
(1-s)^2 Z''(s)/Z(s)&=\mathbb E(W^2-V),\\[0pt]
(1-s)^2(\ln Z(s))''&=\mathrm{Var}(W)-\mathbb E V . \qquad (2)
\end{aligned}
```

Indeed differentiating the product density once replaces the factor at one coordinate by $`u_i`$. In the flag expansion requiring that coordinate to be untilted and multiplying by its score does the same with an extra factor $`1-s`$. The second derivative uses ordered distinct coordinates, giving the second identity. This avoids controlling the supremum of an entire product of scores.

### Conditioning without losing many coordinates

Take $`b=\min(a/16,1/16)`$ and $`T=2^{bn}`$. First use the base law $`Q(\cdot\mid E)`$ for a **fixed** set $F$, with no tilting. Reveal $`X_F`$. Except on conditional mass at most $`T^{-1/4}`$, the fiber event has probability $`q_F\ge q T^{-1/4}`$ under the remaining base product. Indeed the mass of a fiber is its unconditional probability times $`q_F/q`$.

In each retained fiber split the remaining event into pieces as follows. This is the density-restoring partition argument of [Göös, Pitassi and Watson, FOCS 2017, Lemma 5](https://ieee-focs.org/FOCS-2017-Papers/3464a132.pdf#page=4), with a product probability reference. Stop and discard the residual set when its base probability is less than $`q_F T^{-1/4}`$. Otherwise let $D$ denote the current residual set and $`w\ge q T^{-1/2}`$ its base probability. Pick a maximal nonempty set $I$ of remaining coordinates with some pattern $y$ satisfying

```math
\Pr_U(X_I=y\mid D)\gt T^{|I|}\,U^{\otimes I}(y).
```

The probability on the left uses the base product on the remaining positions. Split off the piece $`D\cap\{X_I=y\}`$ and repeat on its complement within $D$. When no such set exists take all of $D$ as one piece with $`I=\varnothing`$. The space is finite. We use two properties of each piece.

1. The selected coordinates are fixed and $`|I|\le 2\log_2(1/q)/(bn)`$. Indeed if nonempty, $`T^{|I|}w\le1`$ by the unconditional pattern probability. Thus $`|I|\le\log_T(1/q)+1/2`$, and the half is absorbed since $`|I|\ge1`$.
2. For every subset $L$ of the remaining free coordinates, its conditional density on the piece relative to $`U^{\otimes L}`$ is at most $`T^{|L|}`$. A violating pattern together with the chosen one would contradict maximality of $I$. No independence on the piece is assumed.

The combined discarded probability under $`Q(\cdot\mid E)`$ is at most $`2T^{-1/4}`$ for each $F$. The pieces, including the revealed $`X_F`$, depend on the reference and the event, independently of $i$.

### Cancellation on the free coordinates

Take one such piece and one free singleton or pair $L$. Its marginal density $f$ has squared $L^2$ norm at most $`T^2`$. Put $`u_{i,L}=\prod_{j\in L}u_i(X_j)`$. Under the corresponding base product these functions have norm at most one, and pairwise absolute inner products at most $`2^{-a n}`$ for distinct indices. For all but $`2T^4`$ indices,

```math
|\langle f,u_{i,L}\rangle|\le 1/T .
```

In fact on $h$ violating indices take the sum of the functions signed by these inner products. Cauchy–Schwarz would give $`h^2/T^2\le T^2(h+h^2 2^{-an})`$. The choice of $b$ absorbs the last term.

Each piece has at most $`n^2`$ singleton or pair tests. For fixed $F$, sum the base conditional probability of pieces violating at least one test for $i$ over all $i$. It is at most $`2n^2 T^4`$. Hence outside at most $`2n^2 T^{4+1/4}`$ indices this probability is at most $`T^{-1/4}`$. Union over the $`2^n`$ flag sets. This is the promised exception count $`2^{O_a(n)}`$. In particular no union over an alphabet of revealed row values was taken.

Fix a nonexceptional $i$. For each fixed $F$ the bad base probability, including discards, is at most $`3 T^{-1/4}`$. In the actual conditional expansion in (2) it is at most

```math
3T^{-1/4}\left(\frac{1+s}{1-s}\right)^n . \qquad (3)
```

To verify this, on $F$ multiply by at most $`2^{|F|}`$ for the tilted rows and average with weights $`s^{|F|}(1-s)^{n-|F|}`$. Divide by $`Z(s)/q\ge(1-s)^n`$. Choose $`z_0\gt0`$ small enough that (3) is exponentially small uniformly on $`[0,2z_0]`$. The union over flags affected only the **number of exceptional indices**.

### Recovering the variance

Given $F$, its revealed values and a good piece, the expansion weights are constant relative to the restricted base law since only the revealed coordinates were tilted. The fixed coordinates $I$ contribute a constant to $W$ on the piece. All free singletons have absolute mean at most $`T^{-1}`$ and distinct free pairs have absolute product mean at most $`T^{-1}`$. Consequently

```math
\mathrm{Var}(W\mid\text{piece})\ge
\mathbb E(V\mid\text{piece})-|I|-n^2/T-n^2/T^2 .
```

Indeed the free squared terms match, the ordered cross terms cost at most $`n^2/T`$, the squared free mean at most $`n^2/T^2`$, and each fixed square is at most one. On bad pieces lose at most $n$. Total variance bounds the unconditional variance from below by the average conditional variance. By (2) and (3), for natural logarithms,

```math
(\ln Z(s))''\ge-C\left(\frac{\ln(1/q)}{n}+2^{-cn}\right),\qquad 0\le s\le 2z_0 .
```

Add half this positive curvature allowance times $`s^2`$ to $`\ln Z(s)`$ to obtain a convex function. The midpoint bound at $`0,z,2z`$, with $`Z(0)=q`$, is exactly (1).

## Composition along an interleaved transcript

Let $B$ be the worst-case number of reply bits. Fix all independent random tapes and pad to depth $B$ with dummy bits. For a prefix $v$, let $`p_{i,s}(v)`$ and $`q_v`$ denote the probabilities of that prefix under bias $s$ and under the base product respectively. The event of the prefix is a rectangle since each observer's input must satisfy its own list of answer restrictions along that fixed path. Different observers have independent inputs given $i$ at each of the three biases. The law at twice the bias is an auxiliary probability measure on the **same** tree. The protocol need not work correctly under it.

Call an index regular up to $v$ if no local event on its path has met an exception in (1). At most $B$ factors have been queried. Define $`\lambda=Cz^2/n`$, $`D=\exp(CB z^2 2^{-cn})`$. Multiplying (1) on a regular prefix gives

```math
p_{i,z}(v)^2\le D\,q_v^{1-\lambda}p_{i,2z}(v). \qquad (4)
```

At a fixed depth, take sets $`S_v`$ of regular indices with at most $L$ members per node. Then

```math
\begin{aligned}
\frac1J\sum_v\sum_{i\in S_v} p_{i,z}(v)
&\le \sqrt{D}
\left(\frac1J\sum_v |S_v|q_v^{1-\lambda}\right)^{1/2}
\left(\frac1J\sum_v\sum_{i\in S_v}p_{i,2z}(v)\right)^{1/2}\\[0pt]
&\le \sqrt{D(L/J)\,2^{B\lambda}} . \qquad (5)
\end{aligned}
```

The last factor of the first line is at most one by summing over all indices and all prefixes at this depth. The base probabilities sum to one over at most $`2^B`$ nodes. These two facts allow Cauchy–Schwarz to handle rare positive deviations without a worst-case likelihood factor at every step.

For each of the first $B$ depths let $`S_v`$ contain the regular indices that can have a first exceptional event on the next answer. On each child edge only one observer's event changes, so $`L=2\cdot2^{Cn}`$ suffices. Bound the probability of taking such an edge by that of reaching its regular parent. At depth $B$ at most one regular index can succeed per leaf by separation. Summing (5) and restoring coins yields

```math
\Pr(\text{success under uniform prior})
\le (B+1)\sqrt{D\,2^{Cn+1+B\lambda}/J}. \qquad (6)
```

This is the first-exception method of [`03654920b`](j20-value-total-interleaved.md#charge-the-first-violation-to-the-parent-transcript) with a new interpolation and cost exponent. It uses no bound on revisits or on the size of the finite observer pool.

## Applying the bound and matching it

Use $`u_i=v_i/2`$, $`z=2\alpha`$ so the target law of a single word is exactly $`(1+\alpha v_i)U`$. Write $`H=\log_2 J`$. Since $`\alpha`$ tends to zero and is at least inverse polynomial, for all large $n$ the interpolation applies, and

```math
B\le\frac{nH}{16 C\alpha^2}
\quad\Longrightarrow\quad
B\lambda\le H/4,\quad D=1+o(1),\quad \log(B+1)=o(H).
```

The right side of (6) tends to zero. This proves $`\Omega_d(n^2\log n/\alpha^2)`$ total reply bits even for arbitrary interleaving. A bound of the same order on expected cost under the prior follows by truncating at four times the expectation, losing at most $`1/4`$ success.

Conversely forward the first word of each of $`O_d(n\log n/\alpha^2)`$ independent groups. Use the full-word fit of [`1779787cb` (1)](j20-value-hidden-count.md#upper-bound-by-ordering-count-densities) at TV $`\alpha/8`$. This is nonadaptive, uses $`dn`$ reply bits per group and achieves the stated total. For identification one can alternatively compare the finite candidates on their pairwise separation events. The total bound is for the separated family, and the fit upper bound also works with arbitrary unknown histograms. A larger polynomial pool can be used when the inverse bias has a larger fixed polynomial degree. Restricting to too few groups could rule out the target accuracy even with unlimited messages.

The number of **observations actually forwarded** is of optimal unrestricted order by the sample lower bound of `1779787cb`. Each available group contains $n$ words, so the direct upper bound may leave many words unused. The referee uses exponential time in the construction. For inverse polynomial bias a stored partition and a learned rational histogram use $`O_d(n\log n+n\log(1/\alpha))`$ bits. Uniform filling on the sampled count levels takes expected polynomial bit work. All later adaptive readings of one draw inherit the TV guarantee. Thus the squared loss occurs for total communication and sample count even though representation precision changes only logarithmically.

### Why a small relative bias premise alone does not suffice

[Dagan and Shamir, COLT 2018, Theorem 4 and equation (1)](https://proceedings.mlr.press/v75/dagan18a/dagan18a.pdf#page=7) require both a shrinking relative bias and a bound on a sum over subsets of hypotheses. Even when the first premise holds, the pair terms of the second already fail here. For the uniform center the Gram matrix of the centered densities $`\alpha v_i`$ has rank at most $`2^{dn}`$, trace $`\Omega(J\alpha^2)`$ and entries bounded by $`4\alpha^2`$. The trace bound follows since the underlying signs have modulus one and the correction is uniformly exponentially small. Cauchy–Schwarz on eigenvalues gives sum of squared entries at least $`\Omega(J^2\alpha^4/2^{dn})`$. Removing the diagonal leaves the same order as a lower bound since $`J\gg2^{dn}`$. Dividing by the entry bound yields

```math
\sum_{i\lt j}|\mathbb E_U[\alpha v_i\,\alpha v_j]|
\ge \Omega(J^2\alpha^2/2^{dn}).
```

Even divided by group size and the square of any allowed relative bias at most one, this exceeds the required $`1/n`$ in their condition. More generally, for any common center with relative bias at most one, pairwise TV separation forces all but at most one centered likelihood to have second norm $`\Omega(\alpha)`$. The same rank argument with the weaker entry bound one gives pair sum $`\Omega(J^2\alpha^4/2^{dn})`$, still too large. This checks applicability of that theorem only. It is not a novelty assertion.

## Checks and limits

[Python](j20-value-weak.py) checks 2,298 flag identities including scores with zeros, 913 density-restoring pieces and 16,384 scalar prefix comparisons. [Lean](j20-value-weak.lean) checks the derivative cancellation, fixed-part variance, conditional centering, number of fixed coordinates, interpolation and rectangle multiplication at trust zero with standard axioms. The full analytic, probabilistic and asymptotic arguments are by hand. Independent review and priority are open. The proof requires groups no larger than the prescribed $n$ here and uses the exponential single-word correlation bound. No repeated observations of a shared word or computation-time hardness are assumed.
