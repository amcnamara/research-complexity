# Rank and short cancellations under unrestricted group sums

GEOMETRY · 29 December 2026 UTC · [Test and sparse record proof](thinning.md)

There are two simultaneous requirements on **any** successful short representation. A matrix of changes on independent samples must have almost linear rank. Yet many short combinations of its rows must have very small support in expectation. An arbitrary fixed array of group functions followed by a **uniform random change of basis** almost surely fails, even against verifiers designed after seeing the basis. The exceptional fraction is smaller than $`2^{-p^{1+\delta}}`$ for some constant $`\delta\gt0`$. The basis in the question can instead be designed along with the functions. The two necessary conditions alone do not settle that case.

## Setup

Use the notation and hypotheses of [the test](thinning.md#precise-statement), including $`p=b^2`$, $`w=\log_2 p`$, fixed depth, near-linear port count and exact soundness on every name. Take $`h`$ in the good set for the circuit in that proof. Write the supplied vector as

```math
 A(Z)=L(Z)+Y(Z),\qquad Y(Z)=\sum_{g=1}^{b}F_g(Z_g)\in\mathbb F_2^q . \qquad (1)
```

Group labels in sums start at one for convenience. Each $`F_g`$ is arbitrary, including completely unrelated functions in different positions. Addition is XOR. The question is covered with $`L=0`$ and $`q=O(pw)`$. More generally allow $`q\le p^{O(1)}`$ and any fixed residual $L$ obeying the sparse recipe hypotheses and small total support bound (2) of [thinning](thinning.md#precise-statement). Constant translations are free in this description. Fix a selector value throughout the argument. Use the union over selector values only at the end.

Write $C$ for the samples on which (1) is accepted with true reports. We call this choice effective if $`\Pr(C)\ge 2^{-p^\nu}`$ for a sufficiently small constant $`\nu\gt0`$ below. Any family of $`2^{\log^{O(1)}p}`$ choices covering every sample has an effective member. In fact all ineffective members together cover a vanishing fraction.

Let $`m=bw`$, and independently draw $m$ pairs $`(Z^i,\widetilde Z^i)`$ of samples. In this note $m$ counts pairs, not source vertex width. Concatenate the $b$ group differences from each pair as columns:

```math
 D_{:,i,g}=F_g(Z_g^i)+F_g(\widetilde Z_g^i),\qquad
 D\in\mathbb F_2^{q\times mb}. \qquad (2)
```

For a binary row vector $z$ of length $q$, define the movement

```math
 \mu(z)=\sum_g\Pr[zF_g(Z_g)\ne zF_g(\widetilde Z_g)] .
```

The probability here always uses two independent copies of the **unconditioned** test. For exponents take $`T=\lfloor p^{1/8}\rfloor`$, $`H=\lfloor p^\nu\rfloor`$. The Hamming weight of a vector is denoted by $`|z|`$.

**Necessary conditions.** Let $`A_0`$ be the advice exponent $A$ of the sparse record proof and put $`R=\lfloor p/w^{A_0+2}\rfloor`$. Every effective choice has the following properties.

1. When all $`2m`$ samples are drawn independently conditional on $C$, the matrix (2) has rank greater than $R$ with probability tending to one.
2. The vectors in $`{\cal B}=\{z:1\le |z|\le T,\ \mu(z)\le p^{1/4}\}`$ span a space of dimension greater than $H$. More precisely, even after deleting any $H$ coordinates, a nonzero vector of this kind remains supported off the deleted coordinates.
3. For any $H$ fixed independent vectors in $`{\cal B}`$, with probability tending to one under the sampling of item 1, **every** one satisfies $`|zD|\le 2m p^{1/4}`$ on the same high-rank matrix.

The proof also permits errors in up to $H$ supplied positions in (1) on each sample, individually chosen to make the verifier accept. In that variant $C$ means that such a repair exists. There is no allowance for an incorrect read. The verifier must be exact for every auxiliary input. The exponents are chosen for separation of scales.

## Many samples force high rank

Write $`B=\lambda p/w^{A_0-1}`$ from [thinning](thinning.md#precise-statement). For any fixed $y$, the probability of acceptance with $`A=L+y`$ on a fresh sample is at most $`2^{-B}`$. This follows from just **one** recipe. Changing up to $H$ positions can be covered by a union over $`2^{O(Hw)}`$ fixed translations, or included in the menu directly.

First work under independent unconditioned sampling and fix the second member of every pair. If $`\mathop{\mathrm{rank}}\nolimits D\le R`$, specify up to $R$ basis columns by their indices and the group data producing them. Each column costs $`O(bw)`$ bits, since one group has $b$ table bits and two permutations and the functions are fixed. For each first member specify the sum of its $b$ difference columns by at most $R$ more bits. Adding that sum to the known second member's $Y$ gives the first member's $Y$. There is **no** need to give separate representations of the individual columns of that block.

The descriptions cost $`O(Rbw+mR)=o(mB)`$ bits in all. For any fixed description the $m$ resulting vectors $Y$ are fixed, whether or not the described columns really arise. The probability all first members accept is at most $`2^{-mB+O(mHw)}`$ by independence. Hence

```math
 \Pr[\mathop{\mathrm{rank}}\nolimits D\le R,\ Z^i\in C\text{ for all }i]
 \le 2^{-\Omega(mB)} .
```

Conditioning both members of every pair on $C$ costs a factor at most $`2^{2mp^\nu}`$. This proves item 1. In particular a shared direction used by every group still contributes just one dimension.

## Why many short combinations have to move little

The external input is [Braverman, *Poly-logarithmic independence fools AC⁰ circuits*, author PDF v7, Corollary 2, p. 1](https://www.cs.toronto.edu/~mbraverm/FoolAC0v7.pdf#page=1), [CCC 2009](https://ieeexplore.ieee.org/document/5231177/). At any fixed depth $l$, $`(\log(M/\epsilon))^{O(l^2)}`$-wise independence of unbiased bits suffices for additive error $`\epsilon`$ on AND, OR and NOT circuits of size $M$. We use the stated result without an independent audit.

Take any set $J$ of at most $H$ coordinates. Suppose all nonzero $z$ of weight at most $T$ vanishing on $J$ have $`\mu(z)\gt p^{1/4}`$. For a fresh pair, the number of changed groups for each such $z$ is a sum of independent indicators with that mean. A multiplicative Chernoff bound and a union over at most $`2^{O(Tw)}`$ vectors show that, except with probability $`2^{-\Omega(p^{1/4})}`$, **each** such sum is greater than $T$.

Fix this pair and make a fresh independent fair choice $`\xi_g`$ between its two members in each group. On the resulting sample the public pins with true reports are constants or signed choice bits. On the undeleted coordinates the vector $Y$ is an affine function of $`\xi`$ with the one-pair block of (2) as its linear part. The joint string

```math
 (\xi,Y_{\bar J})
```

is $T$-wise independent for every good pair. A nonempty subset of at most $T$ choice bits has fair parity. If even one output bit is used, the corresponding row sum involves more than $T$ choice bits, so adding at most $T$ choice bits cannot cancel it. Equivalently every such projection of the affine map has full row rank.

Guess arbitrary replacements for $`Y_J`$ and a fixed error pattern of weight at most $H$. Use the original verifier on the corresponding pins with $L$ added. It is a test on the joint string above. For this analysis only, each residual bit can be replaced by a truth table in at most $`w^a`$ choice bits, using either polarity. XOR of two bits costs constant depth. Thus the test has fixed depth and log size $`w^{O(1)}`$. This substitution adds no free operations to the physical circuit.

Take $`\epsilon=2^{-p^{2\nu}}`$ and choose $`0\lt\nu\lt1/16`$ small enough for the independence required by the corollary to be at most $T$. For instance with bound $`O((\log(M/\epsilon))^K)`$ one can take $`\nu\lt1/(32(K+1))`$. Replace $`Y_{\bar J}`$ by fresh uniform bits independent of all the choices. The acceptance probability changes by at most $`\epsilon`$ on good pairs. When averaging the replacement experiment, include all pairs. The public sample is then exactly the original product law. For each fixed replacement vector, including the guesses, the resulting certificate is a single sparse recipe. Its acceptance probability is at most $`2^{-B}`$. The guesses have at most $`2^{O(Hw)}`$ possibilities. We conclude

```math
 \Pr(C)\le 2^{-\Omega(p^{1/4})}
     +2^{O(Hw)}(2^{-B}+2^{-p^{2\nu}})\lt 2^{-p^\nu}.
```

This contradicts effectiveness. If the dimension in item 2 were at most $H$, deleting pivot positions of a basis for the span would meet every nonzero member, also a contradiction. This proves item 2. The argument permits different nonlinear functions of the same group at every coordinate. It uses no internal codomain structure of $`Z_g`$.

For item 3, under unconditioned sampling the mean of $`|zD|`$ is at most $`m p^{1/4}`$. Its independent indicators have upper tail at $`2m p^{1/4}`$ of at most $`2^{-\Omega(m p^{1/4})}`$ by the exponential moment bound. Union over $H$ vectors and pay the same conditioning factor as before. This works even when the conditioning event creates correlations across the groups within each sample.

## Most bases fail even after redesign of the verifier

Prescribe arbitrary maps $`G_g:{\cal Z}_g\to\mathbb F_2^n`$ before choosing a common uniform binary $`q\times n`$ matrix $U$. Let $`F_g=UG_g`$. For any one balanced $h$, the probability of **any** effective representation of this form at a good $h$ for its verifier is at most $`2^{-\Omega(RH)}`$. Allow the entire sound verifier, a residual satisfying the stated bounds, and the repair strategy to be chosen **after** $U$.

To prove it draw unconditioned pairs independent of $U$, and let $`D_0`$ be their concatenated matrix built from $G$ in place of $F$. If any such successful design exists, fix one for this $U$. By items 1 and 3, with probability at least $`2^{-2mp^\nu-1}`$ over the original pairs we have

```math
 \mathop{\mathrm{rank}}\nolimits D_0\gt R,\qquad
 |z_j U D_0|\le 2m p^{1/4}\quad(1\le j\le H)
```

for some independent $`z_j`$ of weight at most $T$. We used $`D=UD_0`$. The displayed event is expressed entirely in terms of the original functions, matrix and pairs.

Now condition on any $`D_0`$ of rank greater than $R$. For a fixed tuple the $H$ products $`z_j U`$ are independent uniform rows. Their images under $`D_0`$ are uniform in its row space. The log number of ambient vectors of weight at most $`2m p^{1/4}`$ on $`mb`$ positions is $`O(m p^{1/4} w)=o(R)`$. Thus a fixed tuple works with probability at most $`2^{-H(R-o(R))}`$. The tuple costs only $`O(HTw)=o(HR)`$ bits. Average and divide by $`2^{-2mp^\nu-1}`$ to get the assertion, since $`m=o(R)`$.

For $`n=q`$, conditioning on invertibility loses a factor at most four, by $`\prod_{j=1}^q(1-2^{-j})\ge 1/4`$ (use the first two factors and subtract the tail sum from one). This gives the change-of-basis statement. Taking, for example, $`\delta=\nu/3`$, even a union over $`2^{p^{1+\delta}}`$ preassigned arrays, over all $`2^{O(pw)}`$ high assignments and over all selector values leaves a failure probability at most $`2^{-p^{1+\delta}}`$. Each admissible circuit has good high assignments by the graph estimate. Consequently a typical basis cannot yield complete coverage, even if the choice among that many original arrays is made after seeing the basis for each high assignment and selector value. A single final representation still uses only the allowed number of selectors on the samples.

The order of choices matters. If the original functions can depend arbitrarily on an invertible $U$, they can absorb its inverse. Nor does item 2 say that a short combination is informative. Many such combinations can vanish identically. A change of basis preserving rank may destroy local checks, and a suitable designed basis can preserve them. Deciding whether **some** such basis achieves the requested width requires a further argument.
