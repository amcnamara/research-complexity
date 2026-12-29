# Formula measurements at adaptive nodes

**PRODUCT · circuit · candidate.** Here is a version of [the coupling estimate](filter.md#abstract-comparison) for approximate records. It covers large Boolean formulas of comparisons **at each node**, possibly changing the next measurement and the side asked for a private bit. The approximation is only in an analysis of matching. Neither the measurements nor the required physical decisions use error.

## Conditional selection

Suppose a public node has four nonnegative functions of the hidden word that sum to one, each of budget at most $Q$ in the atoms of (6). The correct record gets probability at least $`1-\epsilon`$, where

```math
 \epsilon\le\frac{1}{32(1+r)2^k}.
```

Use the same $`U,m`$ as in (7). For each positive integer $b$ an allowed coupling exists with failure probability at most

```math
 2^{1-b}+4\big([4(5Q^2)^{2m}]^{2b+1}+1\big)\delta . \qquad (8)
```

To prove it, take the single-word separator of the forbidden rectangle. For a **fixed word**, sample the selectors independently according to their four probabilities. The noiseless computation that visits both children of binary gates and just the chosen child of selectors visits at most $`(1+r)2^k`$ selectors. Indeed after deleting unchosen branches there are at most $`2^k`$ leaves and at most $r$ selectors per path. Correct samples on these visited nodes suffice to preserve the result. The error probability is at most $`1/32`$.

For each full sample assignment, take the unamplified scalar $a$ of [the matrix construction](filter.md#a-matrix-for-an-adaptive-selector). It has error at most $`1/16`$ for the sampled tree. Thus $`\bar a`$, its expectation on the given word, is in $`[0,1]`$ and has pointwise error at most $`3/32`$ for the exact separator. To verify its budget, first take the selector indicators as formal variables. The maximum row sum of absolute expansion costs, charging $Q$ per occurrence, bounds the cost of $a$ by $`(5Q^2)^{2m}`$ as before. Take the expectation **after expanding**. A monomial with conflicting choices at one node vanishes. A repeated choice reduces to a single occurrence, even if the same matrix entry is used many times. The remaining distinct nodes give the product of the specified probability functions. This costs no more than the monomial charge as $`Q\ge1`$. Thus the same budget bounds $`\bar a`$. Independence concerns distinct tree nodes only, including distinct occurrences of the same measurement. A strict majority polynomial with $`2b+1`$ trials now has pointwise error at most $`2^{2b+1}(1/8)^{(2b+1)/2}\le 2^{-b}`$. The argument for (7) proves (8).

## A size bound for either reply

Suppose either hypothetical reply is computed by a De Morgan formula of at most $`F\ge1`$ leaves. The leaves may be different Boolean primitives, each of whose two indicators has atom budget $`B\ge1`$. The formula complexity measures the restriction to the hypothetical words, with repetitions charged by occurrence. Physical implementation costs are separate. For the record of the two replies in (8) one may use

```math
 \log(2Q)=O\big(\sqrt F\,(1+k+\log(2+r))\log(2FB)\big). \qquad (9)
```

The square root is the classical formula approximation scale. See [Reichardt, Theorems 1.3 and 1.5](https://arxiv.org/pdf/1005.1601) on adversary bounds and [Kabanets et al., Appendix A.1](https://arxiv.org/pdf/2002.08533) on using approximation across a layer of arbitrary functions. For clarity the following direct derivation needs no query algorithm.

First use one independent Boolean input per leaf occurrence, pushing negations to the leaves. For a true assignment $x$ and a false assignment $y$ there are real vectors $`u_x,v_y`$ on the leaf indices of this read-once function satisfying

```math
 \sum_{i:x_i\ne y_i} u_{x,i}v_{y,i}=1,
 \qquad \|u_x\|^2,\|v_y\|^2\le\sqrt F. \qquad (10)
```

At a leaf use one. At an AND of child sizes $`F_j`$ and total size $s$, concatenate the two true vectors scaled by $`(F_j/s)^{1/4}`$. On the false side choose one false child, scaling its vector reciprocally, and zero the other. The squared true norm is at most $`\sum_j F_j/\sqrt s=\sqrt s`$, and the chosen false cost at most $`\sqrt s`$. Interchange true and false at OR. Only the chosen child contributes to the cross sum and the factors cancel. This proves (10). Constant primitives can simply be substituted after the calculation.

For a nonconstant formula put $`W=\sqrt F`$. Use coefficient space with a special unit vector $e$ and unit coordinates $`(i,c)`$ for each leaf and bit. Make one fixed row for each false $y$, with special entry $`1/(4\sqrt W)`$ and entry $`[c\ne y_i]v_{y,i}`$ at $`(i,c)`$. Let $`\Lambda`$ be the orthogonal projection onto the common kernel. Let $`\Pi_z`$ retain $e$ and $`(i,z_i)`$, projecting onto those coordinates. The positive contraction

```math
 D_z=\Pi_z\Lambda\Pi_z
```

has entries of degree at most two in the independent inputs. When $z$ is true, by (10) the vector $`e-\sum_i u_{z,i}e_{i,z_i}/(4\sqrt W)`$ is in both ranges. Its squared norm is at most $`17/16`$. Hence $e$ has squared overlap at least $`16/17`$ with the one-eigenspace. When $z$ is false, the corresponding row scaled by $`4\sqrt W`$, regarded as a vector $w$, has squared norm at most $`1+16W^2`$, lies in the kernel of $`\Lambda`$ and satisfies $`\Pi_z w=e`$.

Take $`m_0=\lceil32 W\rceil`$ and the [second-kind polynomial](filter.md#bounding-the-approximation-cost-without-a-factor-for-the-number-of-leaves) $`p_{m_0}`$. Then $`e^{\mathsf T}p_{m_0}(D_z)e`$ is in $`[0,1]`$ and at least $`16/17`$ when true. When false, write $`C=\Pi_z(I-\Lambda)`$, so $`e=Cw`$ and $`CC^{\mathsf T}=\Pi_z-D_z`$. By simultaneous diagonalization, $`C^{\mathsf T}p_{m_0}(D_z)C`$ has norm at most $`1/m_0^2`$. Thus the scalar is at most $`(1+16W^2)/m_0^2\le 1/16`$. This gives a real polynomial of degree $`O(\sqrt F)`$ on the independent leaf cube.

Use a majority polynomial of odd order $`O(1+k+\log(2+r))`$ to obtain error at most $`\epsilon/2`$ for $`\epsilon=1/(32(1+r)2^k)`$. Both resulting bit probabilities lie in $`[0,1]`$. After multilinearization the degree is at most $`d_0=O(\sqrt F\,(1+k+\log(2+r)))`$. Expand each probability in the parity basis on independent leaves. Orthogonality makes every coefficient an average against a sign, hence at most one in absolute value. There are at most $`(F+1)^{d_0}`$ such terms by encoding index sets with padding, increasing $`d_0`$ to an integer if needed. Substitute the actual primitives, paying $`2B`$ per factor for the sign. This use of independent formal inputs puts no independence assumption on the real measurements. Multiply the two resulting bit probabilities to obtain each record probability. A union bound handles the error, giving (9).

A consequence of (8) and (9) is that a public formula with $F$ leaves uses a factor $`\sqrt F`$ in the logarithm of the expansion budget, up to logarithms. It can occur at each of $r$ interleaved steps. In particular it suffices to keep the following expression small compared with $`\log(1/\delta)`$.

```math
 b(1+r+k)\sqrt{2^k F}\,(1+k+\log(2+r))\log(2FB). \qquad (11)
```

This is an upper bound on a proof cost. The protocol need never reveal intermediate values of the formula, and (11) counts no gates of a new separator on the host.
