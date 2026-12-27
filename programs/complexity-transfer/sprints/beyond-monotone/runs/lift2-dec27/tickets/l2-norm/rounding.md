# Rounding errors once per physical wire

**Structural result.** The star law admits a bound in terms of absolute Walsh weights **within each coset of the sampled cut space**. It implies a robust truncation theorem and a bound for every fixed power moment strictly below one. It leaves the pure first moment question open.

Use [the two-address experiment](../../../../SPRINT.md) on a sufficiently large two-vertex-connected simple graph with $v$ vertices, edge set $E$ of size $m$, maximum degree at most $`\Delta`$ and edge expansion at least $`\alpha\gt0`$. Fix any odd public charge. The [star law](../l2-mass/stars.md) at `84b18df185282c0c292a9ef0d58d37215e8b0882` gives a connected spanning slope mask $D$, followed by uniform odd demands $r$. A raw row enables the incident address tuples of some $`x\in\mathbb F_2^E`$. The column enables precisely those local tuples satisfying the incident $D$ parity at demand $`r_w`$. A monotone test must accept every row. It then accepts the upward closure. Rejecting a column rejects its downward closure. All answers elsewhere are free.

Let $`P=\sum_w2^{d_w}=\Theta_\Delta(v)`$ and charge $s$ binary AND and OR gates with free constants, wires, depth and fan-out. Write $p$ for rejection mass. On rows each wire $i$ is a Boolean function $`f_i(x)`$. Write its real normalized Walsh coefficients as $`\widehat f_i(a)=\mathbb E_x f_i(x)(-1)^{a\cdot x}`$, with uniform $x$. Set

```math
u_i(a)=|\widehat f_i(a)|,\quad A=\max_i\sum_a u_i(a),\quad M=A+1,\quad \epsilon=\frac{1}{128M^2}.
```

Include inputs and constants. The following nonnegative measures are fixed **before** drawing the mask. Use ordinary unnormalized convolution on the binary frequency group, so multiplication of row functions corresponds to convolution of signed coefficients.

* For every wire $i$, use $`\lambda_i=u_i+u_i*u_i/M`$.
* For every gate $j$ computing $h$ from $f,g$, use a separate measure $`\lambda^{(j)}=u_f+u_g+u_h+u_f*u_g/M`$.

There are at most $`P+2s+2`$ measures, each of mass at most $`4M`$. The convolution terms keep contributions **before cancellation**.

## A condition on each measure

Let $`K_D`$ be the image of $`S\mapsto\delta_D(S)`$, the edge vectors of active cuts. Within a coset $C$ of $`K_D`$ let $`d(a,b)`$ be the smaller shore size for $`a+b`$. Connectivity makes this well-defined since two shores for the same cut are identical or complementary. Define

```math
R_D(\lambda)=\sum_{C:\lambda(C)\gt0}
\frac{1}{\lambda(C)}
\sum_{\substack{a,b\in C\\[0pt]d(a,b)\ge v/6}}\lambda(a)\lambda(b).
\qquad (1)
```

Equivalently, sample the first frequency with its weight and the second from the conditional law in the first frequency's coset. The result counts the mass of pairs far apart in this metric.

**Claim.** For the actual circuit, even if the demand law given $D$ changes arbitrarily among odd demands,

```math
p\le\Pr_D[\exists\lambda:\ R_D(\lambda)\gt\epsilon]
\le \sum_{\lambda}\Pr_D[R_D(\lambda)\gt\epsilon].
\qquad (2)
```

In fact the first event can be replaced by the smaller event that there is a measure for which **no** choice of centers, one in each coset, leaves total weight at most $`\epsilon`$ at distances at least $`v/6`$ from the respective centers. If (1) is small, choose a random center according to each conditional law and take a choice with cost no greater than the mean. Empty cosets allow any center. We now prove that having suitable centers for every measure prevents rejection.

## The signed sums

Fix the column. For one choice of centers $`z_C`$, associate to each $`a\in C`$ a smaller shore $`S_a`$ with cut $`a+z_C`$. Resolve ties arbitrarily. Call $a$ good if $`|S_a|\lt v/6`$. Write

```math
\sigma(a)=(-1)^{\sum_{w\in S_a}r_w},\qquad
T(f)_C=\sum_{a\in C}\sigma(a)\widehat f(a),\qquad
B(f)=\sum_C|T(f)_C|.
```

The score is at most $A$ on a wire, and equals one on the constant one. Each wire has a designated score $`B_i`$ from its wire measure. Gate scores use the centers for that gate's measure and need only be used inside that gate.

**Changing centers.** For a wire scored using its own centers and again using the centers of an incident gate, the scores differ by at most $`4\epsilon`$. On the common good frequencies of any coset, the two sign systems differ by a single sign. Indeed the symmetric difference of the two chosen shores has cut the difference of the centers and size less than $`v/3`$, hence is unique. Align by this sign separately in each coset. At most $`2\epsilon`$ of the absolute coefficient weight fails one of the goodness tests. The triangle inequality gives the bound.

**Multiplication.** Use the same centers throughout a gate. With the scores in this choice,

```math
B(fg)\le B(f)B(g)+6M\epsilon. \qquad (3)
```

For a pair of cosets $C,L$, and $`a\in C,b\in L`$ with $`a,b,a+b`$ good, the sign $`\sigma(a)\sigma(b)\sigma(a+b)`$ depends only on $C,L$. The symmetric difference of the three shores has cut $`z_C+z_L+z_{C+L}`$ and size strictly below half. Denote that sign by $`\eta_{C,L}`$, choosing either sign if no such pair exists. The contribution to the product's signed sum from $C,L$ therefore agrees with $`\eta_{C,L}T(f)_C T(g)_L`$ up to twice the absolute weight of the exceptional pairs. Summed over all pairs of cosets this weight is at most

```math
\epsilon\|u_g\|_1+\epsilon\|u_f\|_1+M\epsilon\le3M\epsilon,
```

by the two operand terms and the convolution term. Taking absolute values and summing proves (3). This uses a sign per **pair** of cosets. No globally consistent multiplication law or solution of the odd equations is assumed. Exactly the same estimate holds for $`f=g=f_i`$ in the wire's own centers.

## A gap from the Boolean identity

Since $`f_i^2=f_i`$ on every row, (3) gives

```math
B_i\le B_i^2+6M\epsilon.
```

If $`B_i\le 1/2`$ then $`B_i\le12M\epsilon`$. Call this state small. The same wire scored in any incident gate then has score at most $`16M\epsilon`$.

In topological order every wire that is zero on the given column is small.

* A zero constant has score zero. For a failed tuple port at $w$, put $`q=\delta_D(\{w\})`$. Its indicator on rows obeys $`f\chi_q=-(-1)^{r_w}f`$. Thus its coefficients at $a$ and $`a+q`$ are opposite up to the demand sign and have equal magnitude. Here $q$ is nonzero. When both are good their shores differ precisely by $`\{w\}`$ since their difference has size below half. They cancel in the same signed sum. Pairs with a bad member have total coefficient weight at most $`2\epsilon`$.
* At a zero AND one operand is small. The designated output score is at most $`16M^2\epsilon+6M\epsilon+4\epsilon\lt1/2`$, by (3) and the change of centers.
* At a zero OR both operands are small. Apply linearity of $T$ to $`f+g-fg`$, then (3). The designated output score is at most $`32M\epsilon+(16M\epsilon)^2+6M\epsilon+4\epsilon\lt1/2`$.

A rejected column would make the output small although its row function is constant one. This proves (2). There is a fresh gap at every use of the Boolean identity. A repeated use needs no fresh probability estimate, and there is no factor for the height or for paths in an unfolding.

## Separating a weighted estimate from its normalization

Write $`\beta,\tau`$ for the expansion and edge containment constants proved in [the earlier Fourier argument](../l2-mass/spectrum.md) at the same revision. In particular every fixed edge vector with at least $`\beta v/6`$ ones is contained in $D$ with probability at most $`e^{-\gamma v}`$, where $`\gamma=\tau\beta/6`$. Every pair counted in (1) has such a difference. Consequently

```math
\mathbb E_D\sum_C
\sum_{\substack{a,b\in C\\[0pt]d(a,b)\ge v/6}}
\lambda(a)\lambda(b)\le16M^2 e^{-\gamma v}. \qquad (4)
```

This is a bound for the **unnormalized** sum. A small amount in (4) can be distributed over very many cosets of tiny mass. The [truncation bounds](tails.md) give sufficient conditions and a test of this distinction.
